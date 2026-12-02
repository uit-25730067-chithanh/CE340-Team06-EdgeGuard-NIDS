"""Unit tests for EdgeGuard NIDS Settings Manager.

Verifies persistence, schema sanitization, atomic writes, and error recovery.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import json
import sys
from pathlib import Path
from unittest.mock import patch
import pytest

from src.settings_manager import (
    DEFAULT_SETTINGS,
    get_settings_path,
    get_user_home_dir,
    load_user_settings,
    sanitize_settings,
    save_user_settings,
)


def test_default_settings_schema():
    """Verify default settings contain required keys and values."""
    assert DEFAULT_SETTINGS["interface"] == "en0"
    assert DEFAULT_SETTINGS["threshold"] == 3
    assert DEFAULT_SETTINGS["language"] == "vi"
    assert DEFAULT_SETTINGS["auto_block"] is False
    assert DEFAULT_SETTINGS["desktop_notify"] is True


def test_sanitize_settings_valid_and_bounds():
    """Verify bounds enforcement and string sanitization."""
    raw = {
        "interface": "en1",
        "threshold": "5",
        "language": "en",
        "auto_block": False,
        "desktop_notify": True,
    }
    clean = sanitize_settings(raw)
    assert clean["interface"] == "en1"
    assert clean["threshold"] == 5
    assert clean["language"] == "en"
    assert clean["auto_block"] is False
    assert clean["desktop_notify"] is True

    # Out of bound threshold clamped
    assert sanitize_settings({"threshold": 99})["threshold"] == 20
    assert sanitize_settings({"threshold": -5})["threshold"] == 1

    # Disallowed language falls back to vi
    assert sanitize_settings({"language": "fr"})["language"] == "vi"

    # Malformed interface string sanitized
    assert sanitize_settings({"interface": "rm -rf /"})["interface"] == "en0"


def test_save_and_load_roundtrip(tmp_path: Path):
    """Verify saving settings persists atomically to disk and reloads identically."""
    test_file = tmp_path / "settings.json"
    with patch("src.settings_manager.get_settings_path", return_value=test_file):
        test_data = {
            "interface": "en1",
            "threshold": 4,
            "language": "en",
            "auto_block": False,
            "desktop_notify": False,
        }
        assert save_user_settings(test_data) is True
        assert test_file.exists()

        loaded = load_user_settings()
        assert loaded["interface"] == "en1"
        assert loaded["threshold"] == 4
        assert loaded["language"] == "en"
        assert loaded["auto_block"] is False
        assert loaded["desktop_notify"] is False


def test_corrupted_json_fallback_to_defaults(tmp_path: Path):
    """Verify corrupted JSON file does not crash and safely falls back to defaults."""
    test_file = tmp_path / "settings.json"
    test_file.write_text("{ incomplete json ...", encoding="utf-8")

    with patch("src.settings_manager.get_settings_path", return_value=test_file):
        loaded = load_user_settings()
        assert loaded == DEFAULT_SETTINGS


def test_missing_file_returns_defaults(tmp_path: Path):
    """Verify non-existent file path safely returns defaults."""
    test_file = tmp_path / "non_existent_settings.json"
    with patch("src.settings_manager.get_settings_path", return_value=test_file):
        loaded = load_user_settings()
        assert loaded == DEFAULT_SETTINGS


@pytest.mark.skipif(sys.platform == "win32", reason="pwd module is only available on Unix")
def test_sudo_user_resolution():
    """Verify SUDO_USER environment variable correctly redirects user home."""
    with patch.dict("os.environ", {"SUDO_USER": "testuser"}):
        with patch("pwd.getpwnam") as mock_pwd:
            mock_pwd.return_value.pw_dir = "/Users/testuser"
            home = get_user_home_dir()
            assert str(home) == "/Users/testuser"


def test_tray_app_set_interface():
    """Verify dynamic sniffer re-binding when switching network interfaces."""
    from src.ui.tray_app import TrayApp
    app = TrayApp(interface="en0", simulate=True)
    app.start()
    assert app.is_running is True
    assert app.interface == "en0"

    app.set_interface("en1")
    assert app.interface == "en1"
    assert app.sniffer.interface == "en1"
    assert app.is_running is True

    app.stop()
    assert app.is_running is False


def test_app_controller_hydrates_persisted_settings(tmp_path: Path):
    """Verify AppController loads, applies, and updates persisted settings."""
    import os
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    try:
        from PySide6.QtWidgets import QApplication
        _ = QApplication.instance() or QApplication([])
        from src.ui.gui.app_controller import AppController
        from src.ui.gui.i18n import get_language
    except (ImportError, OSError):
        pytest.skip("PySide6 runtime not available in this Python environment")

    test_file = tmp_path / "settings.json"
    with patch("src.settings_manager.get_settings_path", return_value=test_file):
        save_user_settings({
            "interface": "en5",
            "threshold": 5,
            "language": "en",
            "auto_block": False,
            "desktop_notify": False,
        })

        controller = AppController(mode="int8", simulate=True, interface=None)
        assert controller.interface == "en5"
        assert controller.auto_block is False
        assert controller.desktop_notify is False
        assert controller.tray_app.threshold == 5
        assert get_language() == "en"

        # Update setting and verify persistence
        controller._on_settings_saved({"threshold": 4, "interface": "en6"})
        assert controller.interface == "en6"
        assert controller.tray_app.threshold == 4

        loaded = load_user_settings()
        assert loaded["threshold"] == 4
        assert loaded["interface"] == "en6"
        controller.stop()
