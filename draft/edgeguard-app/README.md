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

### 2. Generate / Re-quantize Models
```bash
python3 scripts/train_baseline_fp32.py
```
This generates:
- `models/edgeguard_fp32.onnx` (Baseline FP32 model)
- `models/edgeguard_int8.onnx` (Dynamic Quantized INT8 model)

### 3. Run Application

*(Chế độ ứng dụng Desktop Tray UI sẽ hoàn thiện tại Phase 06)*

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

---

## 🧩 Architecture

```
draft/edgeguard-app/
├── src/
│   ├── capture/          # Socket sniffer & packet listener (Scapy)
│   ├── features/         # 15 CIC-IDS2017 network flow feature extractor
│   ├── engine/           # ONNX Runtime CPU execution wrapper (FP32 vs INT8)
│   └── ui/               # System tray status indicator & visual alert dashboard
├── models/               # Model weights & ONNX quantization scripts
├── tests/                # Automated pytest unit verification suite
├── main.py               # Application entry point (Hoàn thiện tại Phase 06)
├── requirements.txt      # Dependency specification
└── README.md             # This guide
```
