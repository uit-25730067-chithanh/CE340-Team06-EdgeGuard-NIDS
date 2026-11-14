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

### 2. Train Baseline FP32 / Quantize INT8 Models
```bash
python3 scripts/train_baseline_fp32.py
```
Artifacts:
- `models/edgeguard_fp32.onnx` (Baseline FP32 1D-CNN model, 13 input features, 31.66 KB, verified in Phase 03)
- `models/edgeguard_int8.onnx` (Dynamic Quantized INT8 model, planned for Phase 04)

### 3. Run Application

*(Desktop Tray UI mode will be finalized in Phase 06)*

#### Simulation Mode (0 VNĐ Test at desk without root)
```bash
python3 main.py --mode int8 --simulate
```

#### Latency Benchmark Mode
```bash
python3 main.py --mode int8 --benchmark
python3 main.py --mode fp32 --benchmark
```

#### Live Sniffing Mode (Requires Root / Admin)
```bash
sudo python3 main.py --mode int8
```

### 4. Run Unit Tests
```bash
pytest
```
Runs the full verification suite (45 tests total through Phase 03, including 10 single-thread CPU ONNX inference tests in `tests/test_inference.py` and 6 training tests in `tests/test_train_baseline.py`).

---

## 🧩 Architecture

```
draft/edgeguard-app/
├── src/
│   ├── capture/          # Socket sniffer & packet listener (Scapy)
│   ├── features/         # 15 CIC-IDS2017 network flow feature extractor
│   ├── engine/           # ONNX Runtime CPU execution wrapper (Planned - Phase 05)
│   └── ui/               # System tray status indicator & alert UI (Planned - Phase 06)
├── models/               # ONNX model weights (edgeguard_fp32.onnx) & architecture specs
├── scripts/              # Training (train_baseline_fp32.py), ablation & validation scripts
├── tests/                # Automated pytest unit verification suite
├── main.py               # Application entry point (To be finalized in Phase 06)
├── requirements.txt      # Dependency specification
└── README.md             # This guide
```
