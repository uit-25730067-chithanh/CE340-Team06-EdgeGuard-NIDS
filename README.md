# EdgeGuard NIDS

[English](README.md) | [Tiếng Việt](README-vi.md)

[![Course](https://img.shields.io/badge/UIT-CE340-blue.svg)](https://www.uit.edu.vn)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![ONNX Runtime](https://img.shields.io/badge/Inference-INT8%20ONNX%20CPU-teal.svg)](models/README.md)
[![Tests](https://img.shields.io/badge/pytest-267%20passed-brightgreen.svg)](tests/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

<p align="center">
  <img src="docs/cover.png" alt="EdgeGuard NIDS Cover" width="100%" />
</p>

**EdgeGuard NIDS** is an offline, on-device Edge AI Network Intrusion Detection System designed to protect personal laptops on public Wi-Fi hotspots (such as cafe networks) by inspecting live packet metadata locally and blocking port-scanning reconnaissance in real time with zero cloud dependencies.

---

## Executive Overview

- **Problem Statement:** Devices connected to shared public Wi-Fi LANs are exposed to lateral reconnaissance (`nmap` TCP SYN/Connect port scans) without router-level visibility or admin control. Sending traffic telemetry to cloud APIs introduces latency, privacy leakage, and internet dependency.
- **Core Solution:** EdgeGuard NIDS sniffs L3/L4 packet headers directly on the host NIC, aggregates bidirectional 5-tuple network flows, extracts a compact 15-feature statistical representation, and executes an INT8-quantized 1D-CNN (`EdgeCNN`) via single-threaded ONNX Runtime CPU inference inside a cross-platform Desktop System Tray application (macOS & Windows).
- **Engineering Highlights:**
  - **100% Offline & Zero-Cloud Privacy:** Inspects only L3/L4 header metadata (IPs, ports, payload sizes, inter-arrival times, initial backward TCP window); packet payloads are never stored or transmitted.
  - **Domain-Aligned Feature Selection:** Drops `syn_flag_cnt` and `ack_flag_cnt` from the 15-D extracted space (`MODEL_FEATURE_NAMES`, 13 inputs) to eliminate CIC-IDS2017 vs. live-socket flag discrepancy while maintaining 99.00% recall.
  - **Tiny Footprint & Real-Time SLA:** 15.61 KB INT8 ONNX model (`7,868` bytes of weights), `20.37 us` mean inference latency (`0.02 ms`, `< 2.0 ms` SLA), `36,390.1 flows/s` end-to-end throughput, and `6.50 MB` dynamic engine RAM delta (`<= 10.0 MB` SLA).
  - **Interactive Host Firewall & Resiliency:** PySide6 system tray UI (EN/VI bilingual) with 3-state radar (`SECURE` / `MONITORING` / `ALERT`), port-deduplicated debouncing, benign flow freezing, `pfctl` (macOS) / `netsh` (Windows) host isolation, and zero-privilege simulation mode.

---

## System Architecture

```text
+----------------------------------------------------------------------------------+
|                        EDGEGUARD NIDS ON-DEVICE PIPELINE                         |
+----------------------------------------------------------------------------------+
|  [ Host NIC / Wi-Fi ]  Raw L3/L4 Packet Headers (BPF: tcp or udp)                |
|           │                                                                      |
|           ▼                                                                      |
|  [ PacketSniffer + RingBuffer ]  Lock-free teardown, auto-reconnect (cap: 1000)  |
|           │                                                                      |
|           ▼                                                                      |
|  [ FlowExtractor ]               5-tuple flows → 15 CIC stats → log1p (13 inputs)|
|           │                                                                      |
|           ▼                                                                      |
|  [ InferenceEngine ]             1D-CNN INT8 ONNX (single-thread ORT CPU)       |
|           │                                                                      |
|           ▼                                                                      |
|  [ TrayApp + AppController ]     Debounce gate → 3-State Radar → pfctl / netsh   |
+----------------------------------------------------------------------------------+
```

Detailed technical specifications are documented in [`docs/edge-nids-architecture.md`](docs/edge-nids-architecture.md), [`models/README.md`](models/README.md), and [`data/README.md`](data/README.md).

---

## Live Application Previews & Video Demo

- **Real-World Wi-Fi Demo Video (2K, 2m01s):** [Watch Experiment Demo (Windows 11 `nmap` scan → macOS EdgeGuard alert & IP isolation)](https://aceteam-uit.vercel.app/l/u4a0B4) ([link details](demo/Link_video_demo.txt))

| Desktop Tray Popup (`SECURE`) | Live Wi-Fi `nmap` Intrusion Alert | Firewall IP Isolation & Forensic Logs |
| :---: | :---: | :---: |
| <img src="docs/screenshots/01_popup_network_secure.png" width="260" alt="Secure Radar Popup" /> | <img src="docs/screenshots/09_live_nmap_alert_block_button.png" width="260" alt="Live Alert Popup" /> | <img src="docs/screenshots/12_live_blocked_ips_active.png" width="260" alt="Blocked IPs Firewall Tab" /> |

Full annotated screenshot gallery (15 live captures across macOS and Windows 11): [`docs/screenshots/`](docs/screenshots/README.md).

---

## Empirical Benchmark Results

All metrics below are measured directly on hardware and stored under [`reports/`](reports/README.md) (`1,000` interleaved runs on macOS M1 Pro, single-thread `ORT_SEQUENTIAL` batch=1; accuracy evaluated on 400 holdout + 108,611 unseen CIC-IDS2017 flows).

| Metric | Baseline (`edgeguard_fp32.onnx`) | Optimized (`edgeguard_int8.onnx`) | Target Budget / Impact |
| :--- | :---: | :---: | :---: |
| **ONNX File Size / Weights** | `31.66 KB` (`30,408 B`) | **`15.61 KB` (`7,868 B`)** | **`-50.69%` file / `3.86x` weight compression** |
| **Inference Latency (Mean / Median)** | `10.96 us` / `10.54 us` | **`20.37 us` / `19.58 us`** | **`0.020 ms` (well below `2.0 ms` SLA)** |
| **Pipeline Throughput (incl. `log1p`)** | `42,123.0 flows/s` | **`36,390.1 flows/s`** | **`> 45x` target (`> 800 flows/s`)** |
| **Dynamic Engine RAM Delta** | `6.12 MB` | **`6.50 MB`** | **`<= 10.0 MB` SLA verified** |
| **Holdout Accuracy / Recall / F1 (400 flows)** | `98.50%` / `99.00%` / `0.9851` | **`98.50%` / `99.00%` / `0.9851`** | **`100%` label agreement vs. FP32** |
| **Unseen CIC-IDS2017 Flows (108,611 flows)** | `98.70%` Recall / `1.03%` FPR | **`98.70%` Recall / `1.03%` FPR** | **`99.97%` label agreement vs. FP32** |
| **Live Wi-Fi `nmap` Test (macOS `en0`)** | 137 PortScan flows (`0.97%` 1-core CPU) | **24/24 ports filtered via `pfctl`** | **10 alerts triggered, `1.56%` 1-core CPU** |

---

## Quickstart & Standalone Releases

Pre-built standalone binaries (`EdgeGuard-macOS.dmg` and `EdgeGuard-Windows.exe` + `checksums.sha256`) are published on [GitHub Releases](https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/releases). See [`release/Install_Guide.txt`](release/Install_Guide.txt) for installation details.

### Run from Source (Python 3.10+)

```bash
# 1. Clone repository and create virtual environment
git clone https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS.git
cd CE340-Team06-EdgeGuard-NIDS
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install runtime dependencies (or requirements-dev.txt for training/charts)
pip install -r requirements.txt

# 3. Run Desktop Tray GUI in zero-privilege simulation mode
python3 main.py --gui --mode int8 --simulate

# 4. Run live NIC monitoring (requires BPF permissions or elevated privileges)
sudo python3 main.py --gui --mode int8 --interface en0

# 5. Execute automated unit & integration test suite (267 passed, 2 skipped, 1 xfailed)
python3 -m pytest tests -rs
```

To enable non-root live packet capture on macOS via `/dev/bpf*`, run `sudo bash scripts/setup_macos_bpf_perms.sh`. To reproduce latency and RAM benchmarks locally: `python3 scripts/measure_latency.py`.

---

## Repository Structure

```text
CE340-Team06-EdgeGuard-NIDS/
├── assets/                 # Tray & UI vector/icon assets (SVG, PNG, ICO)
├── data/                   # CIC-IDS2017 sample & 15-D processed flow dataset
├── demo/                   # Real-world Wi-Fi attack/block video demo link
├── docs/                   # Technical architecture specs & 15 live screenshots
├── models/                 # Pre-trained FP32 (31.66 KB) & INT8 (15.61 KB) ONNX models
├── notebooks/              # Reproducible EDA, ablation, training, quantization & benchmark notebooks
├── release/                # End-user installation guide for standalone builds
├── reports/                # Empirical telemetry JSON/CSV benchmarks & 300 DPI figures
├── scripts/                # Training, PTQ INT8 quantization, latency & packaging scripts
├── src/                    # Core NIDS engine (capture, features, inference, firewall, GUI)
├── tests/                  # Automated unit, E2E replay, quantization & UI test suite
├── main.py                 # Application entrypoint (--gui / --cli / --simulate)
├── pytest.ini              # Test discovery & root Python path configuration
├── requirements.txt        # Lightweight runtime dependencies
└── requirements-dev.txt    # Offline ML training & plotting dependencies
```

---

## Contributors & Attribution

- **Institution:** University of Information Technology - VNU-HCM (UIT), Course **CE340 - AI for Embedded Systems**
- **Instructor:** MSc. Phan Dinh Duy
- **Authors (Team 06):**
  - `25730067` **Dang Chi Thanh** - System Architecture, Packet Sniffing, PySide6 Tray UI & Packaging (`25730067@ms.uit.edu.vn`)
  - `25730013` **Bui Thi My Cam** - ML Engineering, Feature Ablation, 1D-CNN Training & INT8 Quantization (`25730013@ms.uit.edu.vn`)

---

## License

Distributed under the [MIT License](LICENSE).
