"""EdgeGuard NIDS - Persistent User Settings Manager.

Cross-platform configuration persistence for macOS, Linux, and Windows.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Dict

DEFAULT_SETTINGS: Dict[str, Any] = {
    "interface": "en0",
    "threshold": 3,
    "auto_block": False,
    "desktop_notify": True,
    "language": "vi",
    "launch_login": True,
}


def get_user_home_dir() -> Path:
    """Resolve active user home directory even when executed under sudo."""
    sudo_user = os.environ.get("SUDO_USER")
    if sudo_user and sys.platform != "win32":
        try:
            import pwd
            return Path(pwd.getpwnam(sudo_user).pw_dir)
        except Exception:
            pass
    return Path.home()


def get_settings_path() -> Path:
    """Resolve canonical platform settings JSON file path."""
    home = get_user_home_dir()
    if sys.platform == "darwin":
        base_dir = home / "Library" / "Application Support" / "EdgeGuard"
    elif sys.platform == "win32":
        app_data = os.environ.get("APPDATA")
        base_dir = Path(app_data) / "EdgeGuard" if app_data else home / "AppData" / "Roaming" / "EdgeGuard"
    else:
        base_dir = home / ".config" / "edgeguard"

    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / "settings.json"


def sanitize_settings(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Validate and sanitize user settings against safety schemas."""
    clean = dict(DEFAULT_SETTINGS)
    if not isinstance(raw, dict):
        return clean

    # Language whitelist
    lang = str(raw.get("language", "vi")).lower().strip()
    clean["language"] = lang if lang in ("vi", "en") else "vi"

    # Threshold bounds (1 to 20 syn flows)
    try:
        clean["threshold"] = max(1, min(20, int(raw.get("threshold", 3))))
    except (ValueError, TypeError):
        clean["threshold"] = 3

    # Network interface name sanitization
    iface = str(raw.get("interface", "en0")).strip()
    if iface and re.match(r"^[a-zA-Z0-9_.-]+$", iface):
        clean["interface"] = iface
    else:
        clean["interface"] = "en0"

    # Booleans
    for key in ("auto_block", "desktop_notify", "launch_login"):
        if key in raw:
            clean[key] = bool(raw[key])

    return clean


def load_user_settings() -> Dict[str, Any]:
    """Load and validate persisted configuration from disk with safe fallback."""
    path = get_settings_path()
    if not path.is_file():
        return dict(DEFAULT_SETTINGS)

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return sanitize_settings(data)
    except Exception:
        return dict(DEFAULT_SETTINGS)


def save_user_settings(settings: Dict[str, Any]) -> bool:
    """Atomically write sanitized settings dictionary to disk."""
    path = get_settings_path()
    clean = sanitize_settings(settings)
    tmp_path = path.with_suffix(".tmp")

    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(clean, f, indent=2, ensure_ascii=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
        return True
    except Exception:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except Exception:
                pass
        return False
