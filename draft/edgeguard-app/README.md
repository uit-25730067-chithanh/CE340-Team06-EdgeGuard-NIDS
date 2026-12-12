# EdgeGuard NIDS - Desktop Application

> On-Device Real-time Network Intrusion Detection System running on Quantized INT8 ONNX Runtime CPU.  
> 100% Zero-Cloud, Zero-Camera, Zero-Sensor.

---

## 🚀 Quickstart

### 1. Requirements & Setup
```bash
cd draft/edgeguard-app
pip install -r requirements.txt
```

### 2. Trained ONNX Models
Model artifacts available in `models/`:
- `models/edgeguard_fp32.onnx`: Baseline FP32 1D-CNN model (31.66 KB, mean latency 10.96 µs/flow across 1,000 interleaved runs).
- `models/edgeguard_int8.onnx`: Dynamic Quantized INT8 model (15.61 KB, mean latency 20.37 µs/flow, 50.69% file reduction, 3.86x weight compression).

### 3. Run Application

#### Desktop System Tray GUI (Simulation Mode - 0 VND Test without Root)
```bash
python3 main.py --gui --mode int8 --simulate
# Or run convenience helper script:
./run_gui.sh
```

#### Desktop System Tray GUI (Live Sniffing Mode)
```bash
# macOS Option A (Non-Root via BPF Setup Helper - Recommended):
../../setup_macos_bpf_perms.sh
python3 main.py --gui --mode int8 --interface en0

# macOS Option B (Direct sudo elevation):
sudo python3 main.py --gui --mode int8 --interface en0

# Windows (Command Prompt as Administrator with Npcap installed):
python main.py --gui --mode int8 --interface Wi-Fi
```

#### Headless Console Daemon (CLI Mode)
```bash
python3 main.py --cli --mode int8 --simulate --duration 10
```

#### Latency Benchmark & Empirical Profiling
```bash
python3 ../../scripts/measure_latency.py
python3 scripts/run_feature_ablation.py
```

### 4. Run Automated Unit Tests
```bash
python3 -m pytest tests -rs
```
Runs the full verification suite on Python 3.12 (279 collected items in 33 test modules: 276 passed, 2 skipped, 1 xfailed on Unix; 272 passed, 3 skipped, 1 xfailed on Windows with full dataset - 100% pass rate of runnable tests covering engine, sniffer, network resilience watcher, flow buffer, 15-dim feature extractor, firewall blocker, PySide6 Qt GUI widgets, notification, demo replay, extended evaluation, RTT experiment, battery drain, slide PPTX verification, weekly DOCX verification, final report DOCX verification, and packaging).

---

## 🧩 Architecture

```
draft/edgeguard-app/
├── assets/               # Application icons (PNG, ICO) & vector artwork
├── models/               # Quantized ONNX weights (FP32 & INT8)
├── src/
│   ├── capture/          # Scapy sniffer, dynamic interface watcher, packet utils & ring buffer
│   ├── features/         # 15 CIC-IDS2017 network flow feature extractor
│   ├── engine/           # ONNX Runtime CPU inference engine
│   └── ui/               # System tray status, popup dashboard & forensic log
├── scripts/              # Packaging (build_desktop_app.py) & ablation scripts
├── tests/                # Automated pytest unit verification suite (279 test items, 33 modules)
├── main.py               # Main dual-mode application entry point (GUI/CLI)
├── run_gui.sh            # One-click desktop GUI launcher script
├── requirements.txt      # Python dependencies specification
└── README.md             # This guide
```

---

## 📎 Related Artifacts
- [Verification Screenshots (`docs/screenshots/README.md`)](../../docs/screenshots/README.md) - 15 UI and live Wi-Fi `nmap` + `--live-firewall` captures.
- [Empirical Reports & Figures (`reports/README.md`)](./reports/README.md) - Phase 04/07 JSON logs, ablation, and 300 DPI figures.
- [Demo Video Link (`demo/Link_video_demo.txt`)](../../demo/Link_video_demo.txt) - Final voiced 2K 60fps live Wi-Fi `nmap` + firewall demo (2:01).
