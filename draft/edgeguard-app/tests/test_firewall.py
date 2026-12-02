"""Unit tests for EdgeGuard NIDS FirewallBlocker module.

Validates IP sanitization, cross-platform firewall commands, privilege safety,
and dry-run isolation.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

from unittest.mock import MagicMock, patch
import pytest

from src.ui.firewall_blocker import FirewallBlocker


def test_ip_validation_and_injection_defense():
    """Verify IP address sanitization rejects command injection and malformed inputs."""
    assert FirewallBlocker.validate_ip("192.168.1.50") == "192.168.1.50"
    assert FirewallBlocker.validate_ip(" 10.0.0.1 ") == "10.0.0.1"

    # Reject loopback and unspecified
    with pytest.raises(ValueError, match="Blocking loopback/unspecified IP"):
        FirewallBlocker.validate_ip("127.0.0.1")
    with pytest.raises(ValueError, match="Blocking loopback/unspecified IP"):
        FirewallBlocker.validate_ip("0.0.0.0")

    # Reject shell injection attempts (CWE-78)
    with pytest.raises(ValueError, match="Invalid IP address format"):
        FirewallBlocker.validate_ip("192.168.1.1; rm -rf /")
    with pytest.raises(ValueError, match="Invalid IP address format"):
        FirewallBlocker.validate_ip("$(reboot)")


def test_dry_run_mode_lifecycle():
    """Verify dry_run mode records and releases blocks without root privileges."""
    blocker = FirewallBlocker(dry_run=True)
    target_ip = "192.168.1.105"

    assert not blocker.is_blocked(target_ip)
    assert blocker.block_ip(target_ip) is True
    assert blocker.is_blocked(target_ip) is True
    assert blocker.get_blocked_ips() == [target_ip]

    # Re-blocking already blocked IP is idempotent
    assert blocker.block_ip(target_ip) is True

    # Unblocking
    assert blocker.unblock_ip(target_ip) is True
    assert not blocker.is_blocked(target_ip)
    assert blocker.get_blocked_ips() == []


@patch("subprocess.run")
def test_macos_route_firewall_commands(mock_run):
    """Verify macOS route blackhole command construction and execution."""
    mock_run.return_value = MagicMock(returncode=0)
    blocker = FirewallBlocker(dry_run=False)
    blocker.os_type = "darwin"
    blocker._is_privileged = True

    # Test block
    res = blocker.block_ip("172.16.0.4")
    assert res is True
    mock_run.assert_called_with(
        ["route", "add", "172.16.0.4", "127.0.0.1", "-blackhole"],
        capture_output=True, text=True, check=False, timeout=2.0
    )

    # Test IPv6 block
    assert blocker.block_ip("2001:db8::1") is True
    mock_run.assert_called_with(
        ["route", "add", "-inet6", "2001:db8::1", "::1", "-blackhole"],
        capture_output=True, text=True, check=False, timeout=2.0
    )

    # Test unblock
    res_unblock = blocker.unblock_ip("172.16.0.4")
    assert res_unblock is True
    mock_run.assert_called_with(
        ["route", "delete", "172.16.0.4"],
        capture_output=True, text=True, check=False, timeout=2.0
    )


@patch("subprocess.run")
def test_windows_netsh_firewall_commands(mock_run):
    """Verify Windows netsh advfirewall command construction and execution."""
    mock_run.return_value = MagicMock(returncode=0)
    blocker = FirewallBlocker(dry_run=False)
    blocker.os_type = "windows"
    blocker._is_privileged = True

    assert blocker.block_ip("192.168.1.200") is True
    mock_run.assert_called_with(
        ["netsh", "advfirewall", "firewall", "add", "rule",
         "name=EdgeGuard_Block_192.168.1.200", "dir=in", "action=block", "remoteip=192.168.1.200"],
        capture_output=True, text=True, check=False, timeout=2.0
    )


@patch("subprocess.run")
def test_firewall_command_failure_handling(mock_run):
    """Verify graceful handling when system firewall command returns non-zero code."""
    mock_run.return_value = MagicMock(returncode=1, stderr="Permission denied")
    blocker = FirewallBlocker(dry_run=False)
    blocker.os_type = "darwin"
    blocker._is_privileged = True

    assert blocker.block_ip("10.10.10.10") is False
    assert not blocker.is_blocked("10.10.10.10")


def test_clear_all_blocks():
    """Verify clearing all active blocks at shutdown."""
    blocker = FirewallBlocker(dry_run=True)
    blocker.block_ip("10.0.0.2")
    blocker.block_ip("10.0.0.3")
    assert len(blocker.get_blocked_ips()) == 2

    cleared = blocker.clear_all()
    assert cleared == 2
    assert len(blocker.get_blocked_ips()) == 0


def test_firewall_unprivileged_returns_false():
    """Verify unprivileged user running non-dry-run returns False without pretending success."""
    blocker = FirewallBlocker(dry_run=False)
    blocker._is_privileged = False
    assert blocker.block_ip("10.0.0.99") is False
    assert not blocker.is_blocked("10.0.0.99")


def test_firewall_gateway_and_dns_whitelist_protection():
    """Verify attempting to block gateway or DNS is strictly prohibited to prevent self-DoS."""
    with pytest.raises(ValueError, match="Blocking essential gateway or DNS resolver"):
        FirewallBlocker.validate_ip("192.168.1.1")
    with pytest.raises(ValueError, match="Blocking essential gateway or DNS resolver"):
        FirewallBlocker.validate_ip("8.8.8.8")


def test_firewall_detected_gateway_and_host_protection():
    """Verify dynamically detected gateway (e.g. 10.0.0.1 in cafe Wi-Fi) is strictly protected."""
    blocker = FirewallBlocker(dry_run=True, protected_ips={"10.0.0.1", "172.20.10.1"})
    assert "10.0.0.1" in blocker.protected_ips
    with pytest.raises(ValueError, match="Blocking essential gateway or DNS resolver"):
        blocker.block_ip("10.0.0.1")
    with pytest.raises(ValueError, match="Blocking essential gateway or DNS resolver"):
        blocker.block_ip("172.20.10.1")


@patch("subprocess.run")
@patch("platform.system", return_value="Windows")
def test_windows_gateway_detection(mock_platform, mock_run):
    """Verify Windows default gateway detection via route print 0.0.0.0 regex."""
    mock_run.return_value = MagicMock(
        returncode=0,
        stdout="Active Routes:\nNetwork Destination Netmask Gateway Interface Metric\n0.0.0.0 0.0.0.0 192.168.1.254 192.168.1.15 25\n"
    )
    ips = FirewallBlocker._detect_system_protected_ips()
    assert "192.168.1.254" in ips


@patch("subprocess.run")
@patch("platform.system", return_value="Darwin")
def test_darwin_syncs_existing_blackhole_routes_and_handles_file_exists(mock_platform, mock_run):
    """Verify macOS FirewallBlocker restores active blackhole routes on startup and treats File exists as blocked."""
    netstat_out = "127.0.0.1 127.0.0.1 UH lo0\n192.168.1.132 127.0.0.1 UGHSB lo0\n"
    mock_run.side_effect = [
        MagicMock(returncode=0, stdout="", stderr=""),  # route -n get default
        MagicMock(returncode=0, stdout=netstat_out, stderr=""),  # netstat -rn -f inet
        MagicMock(returncode=1, stdout="", stderr="route: writing to routing socket: File exists\n"),  # route add
    ]
    blocker = FirewallBlocker(dry_run=False)
    blocker._is_privileged = True
    assert blocker.is_blocked("192.168.1.132")
    assert blocker.block_ip("10.0.0.77") is True
    assert blocker.is_blocked("10.0.0.77")


def test_firewall_persists_blocked_ips_across_restarts(tmp_path):
    """Verify blocked IPs and history persist to JSON across FirewallBlocker restarts."""
    hist_file = tmp_path / "blocked_ips.json"
    b1 = FirewallBlocker(dry_run=True, history_path=hist_file)
    assert b1.block_ip("192.168.1.132", reason="PortScan") is True

    b2 = FirewallBlocker(dry_run=True, history_path=hist_file)
    assert b2.is_blocked("192.168.1.132") is True
    assert len(b2.get_block_history()) == 1
    assert b2.get_block_history()[0]["status"] == "active"

    assert b2.unblock_ip("192.168.1.132") is True
    b3 = FirewallBlocker(dry_run=True, history_path=hist_file)
    assert b3.is_blocked("192.168.1.132") is False
    assert b3.get_block_history()[0]["status"] == "unblocked"


