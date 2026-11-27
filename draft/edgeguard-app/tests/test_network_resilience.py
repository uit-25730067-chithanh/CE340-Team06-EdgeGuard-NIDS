"""EdgeGuard NIDS - Test Suite for Network Resilience and Socket Hardening.

Verifies Dynamic Interface Watcher, Carrier Loss handling, Deadlock-Free
reconnection, socket FD release, and memory stability across 50 reconnect cycles.
Course: CE340 - AI for Embedded Systems, UIT. Lead: Dang Chi Thanh (25730067).
"""

import concurrent.futures, gc, os, socket, subprocess, sys, threading, time
from pathlib import Path
from unittest.mock import patch
import psutil, pytest

from src.capture.interfaces import DynamicInterfaceWatcher, NetworkInterfaceInfo
from src.capture.sniffer import PacketSniffer


def test_dynamic_interface_watcher_lifecycle():
    """Verify watcher starts, reports status, and stops without lingering threads."""
    watcher = DynamicInterfaceWatcher(poll_interval=0.05)
    assert not watcher.is_running
    watcher.start(); assert watcher.is_running
    time.sleep(0.08); watcher.stop(timeout=1.0)
    assert not watcher.is_running


def test_dynamic_interface_watcher_context_manager():
    """Verify watcher context manager cleanly starts and stops."""
    with DynamicInterfaceWatcher(poll_interval=0.05) as watcher:
        assert watcher.is_running
    assert not watcher.is_running


def test_dynamic_interface_watcher_psutil_exception_resilience():
    """Verify watcher check_interfaces survives psutil or socket exceptions gracefully."""
    watcher = DynamicInterfaceWatcher(poll_interval=0.05)
    with patch("src.capture.interfaces.detect_network_interfaces", side_effect=OSError("Network down")):
        assert watcher.check_interfaces() == []


def test_dynamic_interface_watcher_detects_carrier_loss_and_restoration():
    """Verify watcher detects carrier loss and recovery via callback events."""
    events = []
    watcher = DynamicInterfaceWatcher(watched_interface="en0", poll_interval=0.05,
                                      callback=lambda e, i: events.append((e, i.device, i.is_up)))
    up = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="192.168.1.50", is_up=True, is_default=True)
    down = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="192.168.1.50", is_up=False, is_default=True)

    with patch("src.capture.interfaces.detect_network_interfaces") as mock_detect:
        mock_detect.return_value = [up]; watcher.check_interfaces()
        assert len(events) == 0

        mock_detect.return_value = [down]; watcher.check_interfaces()
        assert len(events) == 1 and events[-1] == ("carrier_lost", "en0", False)

        mock_detect.return_value = [up]; watcher.check_interfaces()
        assert len(events) == 2 and events[-1] == ("carrier_restored", "en0", True)


def test_dynamic_interface_watcher_detects_ip_change():
    """Verify watcher fires ip_changed when DHCP renews or network changes."""
    events = []
    watcher = DynamicInterfaceWatcher(watched_interface="en0", callback=lambda e, i: events.append((e, i.ip)))
    if1 = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="192.168.1.50", is_up=True, is_default=True)
    if2 = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="10.0.0.99", is_up=True, is_default=True)

    with patch("src.capture.interfaces.detect_network_interfaces") as mock_detect:
        mock_detect.return_value = [if1]; watcher.check_interfaces()
        mock_detect.return_value = [if2]; watcher.check_interfaces()

    assert len(events) == 1 and events[0] == ("ip_changed", "10.0.0.99")


def test_dynamic_interface_watcher_async_integration_with_sniffer():
    """Verify background watcher thread triggers sniffer carrier recovery asynchronously."""
    sniffer = PacketSniffer(interface="en0", simulate=True)
    sniffer.start()
    events = []

    def on_event(evt: str, info: NetworkInterfaceInfo) -> None:
        events.append(evt)
        if evt == "carrier_lost": sniffer.handle_carrier_loss()
        elif evt == "carrier_restored": sniffer.handle_carrier_restored()

    watcher = DynamicInterfaceWatcher(watched_interface="en0", poll_interval=0.03, callback=on_event)
    up = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="192.168.1.50", is_up=True, is_default=True)
    down = NetworkInterfaceInfo(device="en0", name="Wi-Fi", ip="192.168.1.50", is_up=False, is_default=True)

    with patch("src.capture.interfaces.detect_network_interfaces", side_effect=[[up], [down], [up], [up]]):
        watcher.start()
        time.sleep(0.12)
        watcher.stop(timeout=1.0)

    assert "carrier_lost" in events
    assert "carrier_restored" in events
    assert not sniffer.carrier_lost
    sniffer.stop()


def test_sniffer_carrier_loss_and_socket_teardown():
    """Verify carrier loss safely tears down capture socket and flags state."""
    sniffer = PacketSniffer(interface="en0", simulate=True)
    sniffer.start(); assert sniffer.is_running and not sniffer.carrier_lost
    real_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sniffer._sniffer = type("DummyLiveSniffer", (), {"s": real_sock, "running": False})()
    sniffer.handle_carrier_loss()
    assert sniffer.carrier_lost and sniffer._sniffer is None and real_sock.fileno() == -1
    sniffer.stop(); assert not sniffer.is_running and not sniffer.carrier_lost


def test_sniffer_auto_reconnect_resilience():
    """Verify sniffer reconnects safely when carrier is restored."""
    sniffer = PacketSniffer(interface="en0", simulate=True)
    sniffer.start(); sniffer.handle_carrier_loss()
    assert sniffer.carrier_lost and sniffer.reconnect() is True
    assert not sniffer.carrier_lost and sniffer.is_running
    stats = sniffer.get_stats()
    assert stats["is_running"] is True and stats["carrier_lost"] is False
    sniffer.stop()


def test_sniffer_socket_fd_release():
    """Verify _teardown_sniffer_socket releases all 4 real OS socket descriptors."""
    sniffer = PacketSniffer(interface="en0", simulate=True)
    socks = [socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(4)]
    dummy = type("DummySniffer", (), {"s": socks[0], "_socket": socks[1], "ins": socks[2], "outs": socks[3], "running": False})()
    sniffer._teardown_sniffer_socket(dummy)
    for s in socks:
        assert s.fileno() == -1
        with pytest.raises(OSError): s.getsockname()


def test_sniffer_rapid_start_stop_no_deadlock():
    """Verify high-frequency start/stop/reconnect calls across threads without deadlock."""
    sniffer = PacketSniffer(interface="en0", simulate=True)

    def worker(action: str) -> None:
        for _ in range(10):
            if action == "toggle":
                sniffer.start(); time.sleep(0.005); sniffer.stop()
            elif action == "carrier":
                sniffer.handle_carrier_loss(); time.sleep(0.005); sniffer.handle_carrier_restored()
            elif action == "reconnect":
                sniffer.reconnect(); time.sleep(0.005)

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        futures = [executor.submit(worker, a) for a in ["toggle", "toggle", "carrier", "carrier", "reconnect", "reconnect"]]
        concurrent.futures.wait(futures, timeout=5.0)
        for f in futures: assert f.exception() is None

    sniffer.stop(); assert not sniffer.is_running


def test_sniffer_reconnect_50_cycles_memory_stability():
    """Verify 50 reconnect cycles maintain thread control-loop stability (< 5.0 MB RSS delta)."""
    gc.collect()
    proc = psutil.Process()
    initial_rss = proc.memory_info().rss

    sniffer = PacketSniffer(interface="en0", simulate=True)
    sniffer.start()
    for _ in range(50):
        sniffer.handle_carrier_loss(); sniffer.handle_carrier_restored()

    sniffer.stop(); gc.collect()
    final_rss = proc.memory_info().rss
    rss_delta_mb = (final_rss - initial_rss) / (1024 * 1024)
    assert rss_delta_mb < 5.0, f"Memory leak detected: RSS grew by {rss_delta_mb:.2f} MB"


def test_sniffer_50_cycles_real_socket_fd_cleanup():
    """Verify 50 consecutive socket teardowns release 100% OS file descriptors without FD leak."""
    sniffer = PacketSniffer(interface="en0", simulate=True)
    proc = psutil.Process()
    initial_fds = proc.num_fds() if hasattr(proc, "num_fds") else 0
    for _ in range(50):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        dummy = type("DummySniffer", (), {"s": s, "_socket": None, "ins": None, "outs": None})()
        sniffer._teardown_sniffer_socket(dummy)
        assert s.fileno() == -1
    if hasattr(proc, "num_fds"):
        assert proc.num_fds() <= initial_fds + 1


@pytest.mark.skipif(sys.platform == "win32", reason="macOS BPF setup script requires bash on Unix/macOS")
def test_setup_macos_bpf_perms_script_syntax_and_safety():
    """Verify BPF setup shell script syntax, regex scoping, and LaunchDaemon character device check."""
    repo_root = Path(__file__).resolve().parent.parent.parent.parent
    script_path = repo_root / "scripts" / "setup_macos_bpf_perms.sh"
    assert script_path.is_file(), f"Script missing at {script_path}"

    res = subprocess.run(["bash", "-n", str(script_path)], capture_output=True, text=True)
    assert res.returncode == 0, f"Bash syntax check failed: {res.stderr}"

    content = script_path.read_text(encoding="utf-8")
    assert "/dev/bpf[0-9]*" in content and "admin" in content and "660" in content
    assert 'name "bpf[0-9]*"' in content
    assert "chmod 660 /dev/bpf*" not in content and "chgrp admin /dev/bpf*" not in content
    assert '[ -c "$dev" ]' in content
