# Phase 01: Settings Storage Manager & i18n Bootstrapping

Status: Completed
Owner: Dang Chi Thanh (25730067)
Target Files:
- `draft/edgeguard-app/src/settings_manager.py` (New module, 116 lines)
- `draft/edgeguard-app/src/ui/gui/i18n.py` (Refactored boot language resolution, 175 lines)
- `draft/edgeguard-app/tests/test_settings_manager.py` (Unit tests, 162 lines)

---

## 1. Objectives & Context

Build an atomic, cross-platform persistence layer for EdgeGuard NIDS runtime preferences:
1. Support macOS (`~/Library/Application Support/EdgeGuard/settings.json`), Linux, and Windows.
2. Support `sudo` execution by resolving `$SUDO_USER` home directory instead of `/var/root`.
3. Atomic file writes (write temp + `os.replace`) to prevent corrupted JSON on crash/power-loss.
4. Schema validation and defensive fallback to default settings on corrupt JSON or missing fields.

---

## 2. Technical Specification

### A. Settings Schema & Defaults
```python
DEFAULT_SETTINGS = {
    "interface": "en0",
    "threshold": 3,
    "auto_block": True,
    "desktop_notify": True,
    "language": "vi",
    "launch_login": True,
}
```

### B. Validation Rules
- `language`: Whitelist `["vi", "en"]`.
- `threshold`: Integer clamp between 1 and 20.
- `interface`: Sanitized string `^[a-zA-Z0-9_.-]+$`. Fallback to `"en0"`.
- `auto_block`, `desktop_notify`, `launch_login`: Coerced to `bool`.

### C. Atomic Write Pattern
```python
def save_user_settings(settings: dict) -> bool:
    # 1. Validate and merge with defaults
    # 2. Write to settings.json.tmp
    # 3. os.replace(tmp, target)
```

---

## 3. Verification Commands & Acceptance Criteria

```bash
cd draft/edgeguard-app
pytest tests/test_settings_manager.py -v
```

- [x] `test_default_settings_when_file_missing`: Returns default dictionary cleanly.
- [x] `test_save_and_load_roundtrip`: Persists values and reloads identically.
- [x] `test_atomic_write_corrupt_recovery`: Malformed JSON triggers fallback to defaults without exception.
- [x] `test_sudo_user_home_resolution`: Resolves user directory when `$SUDO_USER` is simulated.
