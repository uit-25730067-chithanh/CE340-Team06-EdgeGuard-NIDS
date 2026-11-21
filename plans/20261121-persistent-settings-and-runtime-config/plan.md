# EdgeGuard NIDS: Persistent Settings & Dynamic Runtime Reconfiguration Plan

Status: Completed
Date: 2026-11-21
Course: CE340 - Trí tuệ nhân tạo cho hệ thống nhúng (UIT)
Team: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)

---

## 1. Executive Summary

This plan resolves the configuration persistence defect where user preferences (Network Interface, Language, Detection Threshold, Auto-Block, and Desktop Notifications) revert to hardcoded defaults upon restarting the application.

It establishes an atomic, cross-platform persistence layer (`settings_manager.py`), hydrates the UI on startup, enables seamless live sniffer re-binding when changing interfaces, and honors operational flags (`auto_block`, `desktop_notify`).

---

## 2. Red Team & Multi-Persona Review Summary (ak-predict & ak-plan)

| Persona / Lens | Evaluated Risk | Resolution in Plan |
| :--- | :--- | :--- |
| **Architect** | Excessive coupling between UI and storage | Standalone `settings_manager.py` using standard library only (`json`, `pathlib`). Zero Qt dependency. |
| **Security Adversary** | Running under `sudo` saves to `/var/root` instead of user profile | Resolve `$SUDO_USER` home directory dynamically on macOS/Linux. |
| **Failure Mode** | Corrupted / partial JSON on sudden power-off or crash | Atomic writes via `settings.json.tmp` and `os.replace`. Defensive fallback to `DEFAULT_SETTINGS`. |
| **Performance** | Sniffer switch causing thread locks or packet drops | Re-bind sniffer with clean stop/start sequence, 0.5s join timeout. |
| **Devil's Advocate** | File length violation on 199-line `app_controller.py` | Refactor inline handlers to keep `app_controller.py` strictly < 195 lines. |

---

## 3. Phase Breakdown

- [x] [Phase 01: Settings Storage Manager & i18n Bootstrapping](file:///Users/tcdtist/dev/uit/ce340/assignments/final_exam/plans/20261121-persistent-settings-and-runtime-config/phase-01-settings-storage-and-i18n.md)
  * Implemented `src/settings_manager.py` (116 lines).
  * Supported macOS, Linux, Windows and `$SUDO_USER` path detection.
  * Atomic writes with temporary file replacement.
  * Integrated into `src/ui/gui/i18n.py`.
  * Unit tests in `tests/test_settings_manager.py`.
- [x] [Phase 02: Runtime Controller & Dynamic Sniffer Re-binding](file:///Users/tcdtist/dev/uit/ce340/assignments/final_exam/plans/20261121-persistent-settings-and-runtime-config/phase-02-runtime-controller-and-sniffer-switch.md)
  * Implemented `TrayApp.set_interface(new_iface)`.
  * Wired `AppController` startup hydration and save signals.
  * Passed `initial_settings` to `SettingsWindow`.
  * Obeyed `auto_block` and `desktop_notify` flags.
  * Comprehensive bilingual i18n dynamic localization across all views and dialogs.
  * End-to-end regression test suite (133 passed, 1 skipped, 0 failures).

---

## 4. Verification Evidence & Definition of Done

1. Unit Test Suite: 100% pass across all tests: `pytest tests/` (133 passed, 1 skipped).
2. File Length Compliance: `wc -l` confirms all modified files remain strictly < 200 lines (`app_controller.py`: 192, `tray_app.py`: 195, `settings_general_view.py`: 188, `forensic_view.py`: 182, `forensic_window.py`: 173, `i18n.py`: 170).
3. Live Persistence & Localization Test: Verified persistence across restarts and instantaneous bilingual switching without app reload.
