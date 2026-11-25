"""Unit tests for Desktop Notification Dispatcher and Edge AI OOD Clamping.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
Note: OS audio/subprocess dispatch is boundary-mocked; env gating, IP sanitization,
debounce state, and FlowExtractor.normalize_vector run directly without mocks.
"""

import sys
from unittest.mock import MagicMock, patch
import numpy as np
import pytest

from src.features.flow_extractor import NEGATIVE_FLOOR, FlowExtractor
import src.ui.notification as notif_mod
from src.ui.state import AlertEvent


@pytest.fixture(autouse=True)
def _reset_notification_state():
    """Ensure notification module debounce caches stay isolated across tests."""
    notif_mod._ip_last_notified.clear()
    notif_mod._active_sound_procs.clear()
    notif_mod._last_dispatch_time = 0.0
    yield
    notif_mod._ip_last_notified.clear()
    notif_mod._active_sound_procs.clear()


def test_is_os_notification_enabled_env_flags(monkeypatch):
    """Verify notification gate uses explicit env vars and headless CI defaults cleanly."""
    for val in ("0", "false", "no", "off"):
        monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", val)
        assert notif_mod._is_os_notification_enabled() is False

    for val in ("1", "true", "yes", "on"):
        monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", val)
        assert notif_mod._is_os_notification_enabled() is True

    monkeypatch.delenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", raising=False)
    monkeypatch.setenv("CI", "true")
    assert notif_mod._is_os_notification_enabled() is False
    monkeypatch.delenv("CI", raising=False)
    assert notif_mod._is_os_notification_enabled() is True


def test_sanitize_ip_injection_defense():
    """Verify IP sanitization rejects script injection and invalid formats."""
    assert notif_mod._sanitize_ip("192.168.1.100") == "192.168.1.100"
    assert notif_mod._sanitize_ip("10.0.0.1") == "10.0.0.1"
    assert notif_mod._sanitize_ip("192.168.1.1; rm -rf /") == "0.0.0.0"
    assert notif_mod._sanitize_ip("bad_host_input") == "0.0.0.0"
    assert notif_mod._sanitize_ip("") == "0.0.0.0"


def test_send_direct_notification_windows_audio(monkeypatch):
    """Verify native Windows audio triggers winsound.MessageBeep."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "1")
    monkeypatch.setattr("platform.system", lambda: "Windows")
    mock_winsound = MagicMock()
    with patch.dict(sys.modules, {"winsound": mock_winsound}):
        notif_mod.send_direct_notification("Test Alert", "Port scan detected")
        mock_winsound.MessageBeep.assert_called_once_with(mock_winsound.MB_ICONEXCLAMATION)


def test_send_direct_notification_darwin_afplay(monkeypatch):
    """Verify native macOS audio invokes afplay only with non-empty sound name and reaps."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "1")
    monkeypatch.setattr("platform.system", lambda: "Darwin")
    monkeypatch.setattr("os.path.exists", lambda path: True)
    fake_proc = MagicMock()
    fake_proc.poll.return_value = None
    with patch("subprocess.Popen", return_value=fake_proc) as mock_popen:
        notif_mod.send_direct_notification("Test Alert", "Port scan detected", sound="")
        mock_popen.assert_not_called()

        notif_mod.send_direct_notification("Test Alert", "Port scan detected", sound="Ping")
        mock_popen.assert_called_once()
        args = mock_popen.call_args[0][0]
        assert args[0] == "/usr/bin/afplay"
        assert "Ping.aiff" in args[1]
        assert len(notif_mod._active_sound_procs) == 1

    fake_proc.poll.return_value = 0
    notif_mod._reap_sound_procs(wait_all=False)
    assert len(notif_mod._active_sound_procs) == 0


def test_send_os_notification_event_dispatch(monkeypatch):
    """Verify _send_os_notification formats sanitized IP and invokes platform alert."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "1")
    monkeypatch.setattr("platform.system", lambda: "Linux")
    monkeypatch.setenv("DISPLAY", ":0")
    event = AlertEvent(timestamp=100.0, src_ip="192.168.1.50; rm -rf", dst_ip="192.168.1.1", flow_count=7)
    with patch("subprocess.run") as mock_run:
        notif_mod._send_os_notification(event)
        mock_run.assert_called_once()
        args = mock_run.call_args[0][0]
        assert args[0] == "notify-send"
        assert "0.0.0.0" in args[2] and "7" in args[2]


def test_send_direct_notification_disabled_silent(monkeypatch):
    """Verify notifications remain completely silent and spawn zero processes when disabled."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "0")
    with patch("subprocess.Popen") as mock_popen, patch("subprocess.run") as mock_run:
        notif_mod.send_direct_notification("Test Alert", "Port scan detected")
        mock_popen.assert_not_called()
        mock_run.assert_not_called()


def test_dispatch_desktop_notification_debounce(monkeypatch):
    """Verify 3.0s per-IP debouncing drops high-frequency duplicate notifications."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "1")
    monkeypatch.setattr("src.ui.notification._ensure_worker_started", lambda: None)
    event1 = AlertEvent(timestamp=100.0, src_ip="192.168.1.99", dst_ip="192.168.1.1", flow_count=5)
    event2 = AlertEvent(timestamp=101.0, src_ip="192.168.1.99", dst_ip="192.168.1.1", flow_count=10)

    with patch("src.ui.notification._notification_queue.put_nowait") as mock_put:
        notif_mod.dispatch_desktop_notification(event1)
        notif_mod.dispatch_desktop_notification(event2)
        assert mock_put.call_count == 1


def test_normalize_vector_inplace_and_ood_clamping():
    """Verify NEGATIVE_FLOOR clamping guards anomalous CIC/Scapy values safely."""
    raw = np.array([-1.93e8, 0.0, 10.0, -5.0, 100.0], dtype=np.float32)
    raw_orig = raw.copy()
    normalized = FlowExtractor.normalize_vector(raw)

    assert np.array_equal(raw, raw_orig)
    assert normalized is not raw
    assert normalized[0] == NEGATIVE_FLOOR
    assert normalized[1] == 0.0
    assert abs(normalized[2] - np.log1p(10.0)) < 1e-5
    assert normalized[3] == NEGATIVE_FLOOR
    assert normalized.min() >= NEGATIVE_FLOOR
    assert not np.isnan(normalized).any()
    assert not np.isinf(normalized).any()
