"""Unit tests for Desktop Notification Dispatcher and Edge AI In-Place Normalization.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

import os
import platform
import sys
from unittest.mock import MagicMock, patch
import numpy as np
import pytest

from src.features.flow_extractor import NEGATIVE_FLOOR, FlowExtractor
from src.ui.notification import (
    _is_os_notification_enabled,
    _sanitize_ip,
    _send_os_notification,
    dispatch_desktop_notification,
    send_direct_notification,
)
from src.ui.state import AlertEvent


def test_is_os_notification_enabled_env_flags(monkeypatch):
    """Verify notification enable check responds accurately to environment flags."""
    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "0")
    assert _is_os_notification_enabled() is False

    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "false")
    assert _is_os_notification_enabled() is False

    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "off")
    assert _is_os_notification_enabled() is False

    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "1")
    assert _is_os_notification_enabled() is True

    monkeypatch.setenv("EDGEGUARD_ENABLE_OS_NOTIFICATION", "true")
    assert _is_os_notification_enabled() is True


def test_sanitize_ip_injection_defense():
    """Verify IP sanitization rejects script injection and invalid formats."""
    assert _sanitize_ip("192.168.1.100") == "192.168.1.100"
    assert _sanitize_ip("10.0.0.1") == "10.0.0.1"
    assert _sanitize_ip("192.168.1.1; rm -rf /") == "0.0.0.0"
    assert _sanitize_ip("bad_host_input") == "0.0.0.0"
    assert _sanitize_ip("") == "0.0.0.0"


def test_send_direct_notification_windows_audio(monkeypatch):
    """Verify native Windows audio triggers winsound.MessageBeep."""
    monkeypatch.setattr("src.ui.notification._is_os_notification_enabled", lambda: True)
    monkeypatch.setattr("platform.system", lambda: "Windows")
    mock_winsound = MagicMock()
    with patch.dict(sys.modules, {"winsound": mock_winsound}):
        send_direct_notification("Test Alert", "Port scan detected")
        mock_winsound.MessageBeep.assert_called_once_with(mock_winsound.MB_ICONEXCLAMATION)


def test_send_direct_notification_darwin_afplay(monkeypatch):
    """Verify native macOS audio triggers /usr/bin/afplay when enabled."""
    monkeypatch.setattr("src.ui.notification._is_os_notification_enabled", lambda: True)
    monkeypatch.setattr("platform.system", lambda: "Darwin")
    monkeypatch.setattr("os.path.exists", lambda path: True)
    with patch("subprocess.Popen") as mock_popen:
        send_direct_notification("Test Alert", "Port scan detected", sound="Ping")
        mock_popen.assert_called_once()
        args = mock_popen.call_args[0][0]
        assert args[0] == "/usr/bin/afplay"
        assert "Ping.aiff" in args[1]


def test_send_direct_notification_linux_display(monkeypatch):
    """Verify native Linux notifications trigger notify-send when DISPLAY is available."""
    monkeypatch.setattr("src.ui.notification._is_os_notification_enabled", lambda: True)
    monkeypatch.setattr("platform.system", lambda: "Linux")
    monkeypatch.setenv("DISPLAY", ":0")
    with patch("subprocess.run") as mock_run:
        send_direct_notification("Test Alert", "Port scan detected")
        mock_run.assert_called_once()
        args = mock_run.call_args[0][0]
        assert args[0] == "notify-send"
        assert args[1] == "Test Alert"


def test_send_direct_notification_disabled_silent(monkeypatch):
    """Verify notifications remain completely silent and spawn zero processes when disabled."""
    monkeypatch.setattr("src.ui.notification._is_os_notification_enabled", lambda: False)
    with patch("subprocess.Popen") as mock_popen, patch("subprocess.run") as mock_run:
        send_direct_notification("Test Alert", "Port scan detected")
        mock_popen.assert_not_called()
        mock_run.assert_not_called()


def test_dispatch_desktop_notification_debounce(monkeypatch):
    """Verify per-IP debouncing drops high-frequency duplicate notifications."""
    monkeypatch.setattr("src.ui.notification._is_os_notification_enabled", lambda: True)
    event1 = AlertEvent(timestamp=100.0, src_ip="192.168.1.99", dst_ip="192.168.1.1", flow_count=5)
    event2 = AlertEvent(timestamp=101.0, src_ip="192.168.1.99", dst_ip="192.168.1.1", flow_count=10)

    with patch("src.ui.notification._notification_queue.put_nowait") as mock_put:
        dispatch_desktop_notification(event1)
        dispatch_desktop_notification(event2)
        # event2 within 3s window is debounced
        assert mock_put.call_count == 1


def test_normalize_vector_inplace_and_ood_clamping():
    """Verify in-place clipping (out=arr) and defense against anomalous negative floats."""
    raw = np.array([-1.93e8, 0.0, 10.0, -5.0, 100.0], dtype=np.float32)
    normalized = FlowExtractor.normalize_vector(raw)

    assert normalized[0] == NEGATIVE_FLOOR
    assert normalized[1] == 0.0
    assert abs(normalized[2] - np.log1p(10.0)) < 1e-5
    assert normalized[3] == NEGATIVE_FLOOR
    assert normalized.min() >= NEGATIVE_FLOOR
    assert not np.isnan(normalized).any()
    assert not np.isinf(normalized).any()
