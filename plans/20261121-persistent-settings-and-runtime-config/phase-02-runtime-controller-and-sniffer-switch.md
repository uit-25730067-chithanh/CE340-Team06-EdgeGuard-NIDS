# Phase 02: Runtime Controller & Dynamic Sniffer Re-binding

Status: Completed
Owner: Dang Chi Thanh (25730067)
Target Files:
- `draft/edgeguard-app/src/ui/tray_app.py` (Added `set_interface` method, 195 lines)
- `draft/edgeguard-app/src/ui/gui/app_controller.py` (Wired settings load/save/initial_settings, 192 lines)
- `draft/edgeguard-app/main.py` (Bootstrapping with saved settings, 152 lines)
- `draft/edgeguard-app/tests/test_settings_manager.py` (Integration tests, 162 lines)

---

## 1. Objectives & Context

Integrate `settings_manager` into the runtime lifecycle:
1. Bootstrapping: `main.py` and `AppController.__init__` load saved configuration on startup.
2. Form Hydration: `SettingsWindow` initializes with current saved configuration values.
3. Live Sniffer Re-binding: When changing interface from Wi-Fi (`en0`) to LAN (`en1`), restart sniffer live without crashing.
4. Feature Flags: Obey `auto_block` (trigger `firewall.block_ip` on ALERT) and `desktop_notify` (suppress alerts if disabled).
5. File Length Enforcement: Ensure `app_controller.py` (< 200 lines) and `tray_app.py` (< 200 lines) strictly comply.

---

## 2. Technical Specification

### A. Dynamic Interface Switching in `tray_app.py`
```python
def set_interface(self, new_iface: str) -> None:
    if new_iface == self.interface:
        return
    was_running = self._running
    if was_running:
        self.sniffer.stop()
    self.interface = new_iface
    self.sniffer = PacketSniffer(interface=new_iface, simulate=self.simulate)
    if was_running:
        self.sniffer.start()
```

### B. Controller Integration in `app_controller.py`
- On startup:
  ```python
  self.settings = load_user_settings()
  set_language(self.settings.get("language", "vi"))
  self.auto_block = bool(self.settings.get("auto_block", True))
  self.desktop_notify = bool(self.settings.get("desktop_notify", True))
  ```
- On settings changed:
  ```python
  def _on_settings_saved(self, data: dict) -> None:
      self.settings.update(data)
      save_user_settings(self.settings)
      if "interface" in data and data["interface"] != self.interface:
          self.interface = data["interface"]
          self.tray_app.set_interface(self.interface)
      if "threshold" in data:
          self.tray_app.threshold = int(data["threshold"])
          self.tray_app.tracker.syn_alert_threshold = int(data["threshold"])
      if "auto_block" in data:
          self.auto_block = bool(data["auto_block"])
      if "desktop_notify" in data:
          self.desktop_notify = bool(data["desktop_notify"])
  ```
- On `open_settings`:
  ```python
  self.settings_win = SettingsWindow(..., initial_settings=self.settings)
  ```

---

## 3. Verification Commands & Acceptance Criteria

```bash
cd draft/edgeguard-app
pytest tests/ -v
```

- [x] `test_tray_app_set_interface`: Verifies sniffer stops and rebinds to new interface.
- [x] `test_app_controller_hydrates_persisted_settings`: Verifies controller loads saved config.
- [x] `test_app_controller_saves_on_event`: Verifies `_on_settings_saved` flushes to disk.
- [x] All 128 unit tests pass without regression.
- [x] Line counts for `app_controller.py` (192) and `tray_app.py` (195) strictly < 200 lines.
