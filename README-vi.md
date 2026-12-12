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

**EdgeGuard NIDS** là hệ thống AI biên phát hiện xâm nhập mạng cục bộ (On-Device Network Intrusion Detection System) giúp bảo vệ máy tính cá nhân khi kết nối Wi-Fi công cộng (như tại quán cà phê) bằng cách kiểm tra siêu dữ liệu gói tin ngay trên card mạng và cô lập hành vi quét cổng theo thời gian thực, hoàn toàn ngoại tuyến và không phụ thuộc đám mây.

---

## Tổng Quan Đề Tài

- **Bài toán thực tế:** Khi sử dụng Wi-Fi dùng chung, thiết bị dễ bị các máy cùng mạng dò quét cổng (`nmap` TCP SYN/Connect) mà người dùng không có quyền quản trị router. Việc gửi lưu lượng lên máy chủ đám mây để phân tích gây độ trễ mạng, rò rỉ dữ liệu riêng tư và mất tác dụng khi ngoại tuyến.
- **Giải pháp EdgeGuard NIDS:** Thu thập tiêu đề gói tin tầng L3/L4 trực tiếp trên card mạng máy trạm, gom luồng 2 chiều theo khóa 5-tuple, trích xuất 15 đặc trưng thống kê gọn nhẹ và suy luận mô hình 1D-CNN (`EdgeCNN`) lượng tử hóa INT8 bằng ONNX Runtime CPU đơn luồng trong ứng dụng khay hệ thống đa nền tảng (macOS & Windows).
- **Điểm sáng kỹ thuật:**
  - **100% Ngoại tuyến & Bảo mật cục bộ:** Chỉ đọc siêu dữ liệu tiêu đề gói tin (IP, Port, kích thước tải tầng 4, khoảng cách gói IAT, cửa sổ TCP khởi tạo chiều về), không lưu hay truyền tải payload người dùng.
  - **Tinh tuyển đặc trưng khớp phần cứng thật:** Loại bỏ `syn_flag_cnt` và `ack_flag_cnt` khỏi đầu vào mô hình (`MODEL_FEATURE_NAMES`, 13 chiều) để triệt tiêu sai lệch cờ giữa dữ liệu CIC-IDS2017 và socket thật mà vẫn giữ nguyên 99.00% recall.
  - **Mô hình siêu nhỏ & Đáp ứng thời gian thực:** Tệp ONNX INT8 chỉ `15.61 KB` (`7,868` bytes trọng số), độ trễ trung bình `20.37 us` (`0.02 ms`, đạt chuẩn SLA `< 2.0 ms`), thông lượng toàn pipeline `36,390.1 flows/s` và RAM tiêu thụ tăng thêm `6.50 MB` (`<= 10.0 MB` SLA).
  - **Tường lửa chủ động & Chống sập socket:** Giao diện PySide6 song ngữ Việt/Anh kèm radar 3 trạng thái (`SECURE` / `MONITORING` / `ALERT`), bộ lọc chống nhiễu theo cổng phân biệt, đóng băng luồng lành tính, cô lập IP qua `pfctl` (macOS) / `netsh` (Windows) và chế độ mô phỏng không cần quyền root.

---

## Kiến Trúc Hệ Thống

```text
+----------------------------------------------------------------------------------+
|                       LUỒNG XỬ LÝ AI BIÊN EDGEGUARD NIDS                         |
+----------------------------------------------------------------------------------+
|  [ Card Mạng / Wi-Fi ]   Tiêu đề gói tin L3/L4 thô (BPF: tcp or udp)             |
|           │                                                                      |
|           ▼                                                                      |
|  [ PacketSniffer + RingBuffer ]  Giải phóng socket an toàn, bộ đệm vòng 1.000 gói|
|           │                                                                      |
|           ▼                                                                      |
|  [ FlowExtractor ]               Luồng 5-tuple → 15 đặc trưng → log1p (13 chiều) |
|           │                                                                      |
|           ▼                                                                      |
|  [ InferenceEngine ]             1D-CNN INT8 ONNX (ORT CPU đơn luồng tuần tự)    |
|           │                                                                      |
|           ▼                                                                      |
|  [ TrayApp + AppController ]     Cổng debounce → Radar 3 cấp → pfctl / netsh     |
+----------------------------------------------------------------------------------+
```

Chi tiết thiết kế kiến trúc được mô tả tại [`docs/edge-nids-architecture.md`](docs/edge-nids-architecture.md), [`models/README.md`](models/README.md) và [`data/README.md`](data/README.md).

---

## Giao Diện & Video Demo Thực Tế

- **Video Demo Thử Nghiệm Qua Wi-Fi (2K, 2 phút 01 giây):** [Xem Video Demo Thực Nghiệm (Windows 11 quét `nmap` → macOS EdgeGuard cảnh báo & cô lập IP)](https://aceteam-uit.vercel.app/l/u4a0B4) ([chi tiết đường dẫn](demo/Link_video_demo.txt))

| Cửa sổ Popup (`SECURE`) | Cảnh báo quét `nmap` qua Wi-Fi | Cô lập IP tường lửa & Nhật ký luồng |
| :---: | :---: | :---: |
| <img src="docs/screenshots/01_popup_network_secure.png" width="260" alt="Secure Radar Popup" /> | <img src="docs/screenshots/09_live_nmap_alert_block_button.png" width="260" alt="Live Alert Popup" /> | <img src="docs/screenshots/12_live_blocked_ips_active.png" width="260" alt="Blocked IPs Firewall Tab" /> |

Xem đầy đủ 15 ảnh chụp màn hình kiểm thử thực tế trên macOS và Windows 11 tại [`docs/screenshots/`](docs/screenshots/README.md).

---

## Kết Quả Thực Nghiệm Đối Sánh

Toàn bộ số liệu được đo trực tiếp trên phần cứng thật và lưu log tại [`reports/`](reports/README.md) (`1,000` vòng đo xen kẽ trên macOS M1 Pro, ONNX Runtime CPU đơn luồng `ORT_SEQUENTIAL`, batch=1; độ chính xác đo trên 400 mẫu holdout và 108,611 luồng CIC-IDS2017 chưa dùng).

| Chỉ số đo đạc | Mô hình gốc (`edgeguard_fp32.onnx`) | Tối ưu INT8 (`edgeguard_int8.onnx`) | Mục tiêu / Chênh lệch |
| :--- | :---: | :---: | :---: |
| **Dung lượng tệp / Trọng số** | `31.66 KB` (`30,408 B`) | **`15.61 KB` (`7,868 B`)** | **Giảm `50.69%` tệp / nén `3.86x` trọng số** |
| **Độ trễ suy luận (Mean / Median)** | `10.96 us` / `10.54 us` | **`20.37 us` / `19.58 us`** | **`0.020 ms` (đạt chuẩn `< 2.0 ms`)** |
| **Thông lượng Pipeline (gồm `log1p`)** | `42,123.0 flows/s` | **`36,390.1 flows/s`** | **Vượt `> 45x` ngưỡng (`> 800 flows/s`)** |
| **RAM lõi suy luận tăng thêm (Delta RSS)** | `6.12 MB` | **`6.50 MB`** | **Đạt ngưỡng `<= 10.0 MB`** |
| **Holdout Accuracy / Recall / F1 (400 mẫu)** | `98.50%` / `99.00%` / `0.9851` | **`98.50%` / `99.00%` / `0.9851`** | **Đồng thuận nhãn `100%` với FP32** |
| **Tập mở rộng (108,611 luồng CIC)** | Recall `98.70%` / FPR `1.03%` | **Recall `98.70%` / FPR `1.03%`** | **Đồng thuận nhãn `99.97%` với FP32** |
| **Kiểm thử quét `nmap` thật (macOS `en0`)** | 137 luồng PortScan (`0.97%` 1 lõi CPU) | **Chặn `24/24` cổng bằng `pfctl`** | **Phát hiện 10 cảnh báo, `1.56%` 1 lõi CPU** |

---

## Hướng Dẫn Cài Đặt & Chạy Thử

Bản cài đặt độc lập (`EdgeGuard-macOS.dmg`, `EdgeGuard-Windows.exe` và `checksums.sha256`) được phát hành tại [GitHub Releases](https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/releases). Xem thêm [`release/Install_Guide.txt`](release/Install_Guide.txt).

### Chạy từ mã nguồn (Python 3.10+)

```bash
# 1. Tải mã nguồn và khởi tạo môi trường ảo
git clone https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS.git
cd CE340-Team06-EdgeGuard-NIDS
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Cài đặt thư viện thực thi (hoặc requirements-dev.txt nếu huấn luyện/vẽ biểu đồ)
pip install -r requirements.txt

# 3. Khởi chạy Desktop Tray GUI ở chế độ mô phỏng (không cần quyền root)
python3 main.py --gui --mode int8 --simulate

# 4. Giám sát lưu lượng thật trên card mạng
sudo python3 main.py --gui --mode int8 --interface en0

# 5. Chạy toàn bộ kiểm thử tự động (267 passed, 2 skipped, 1 xfailed)
python3 -m pytest tests -rs
```

Trên macOS, có thể cấp quyền đọc thiết bị `/dev/bpf*` không cần sudo bằng lệnh `sudo bash scripts/setup_macos_bpf_perms.sh`. Để tái lập benchmark độ trễ và RAM trên máy: `python3 scripts/measure_latency.py`.

---

## Bố Cục Thư Mục

```text
CE340-Team06-EdgeGuard-NIDS/
├── assets/                 # Biểu tượng khay hệ thống và giao diện (SVG, PNG, ICO)
├── data/                   # Dữ liệu mẫu và tập 15 đặc trưng CIC-IDS2017 đã chuẩn hóa
├── demo/                   # Đường dẫn video demo quét & chặn mạng qua Wi-Fi
├── docs/                   # Đặc tả kiến trúc kỹ thuật và 15 ảnh chụp thực nghiệm
├── models/                 # Mô hình ONNX FP32 (31.66 KB) và INT8 (15.61 KB)
├── notebooks/              # Các notebook EDA, ablation, huấn luyện, lượng tử hóa & benchmark
├── release/                # Hướng dẫn cài đặt bản đóng gói độc lập
├── reports/                # Log benchmark JSON/CSV và các biểu đồ 300 DPI
├── scripts/                # Script huấn luyện, lượng tử hóa INT8, đo độ trễ và đóng gói app
├── src/                    # Mã nguồn cốt lõi (capture, features, engine, firewall, UI)
├── tests/                  # Bộ kiểm thử tự động (unit, E2E replay, quantization, GUI)
├── main.py                 # Điểm khởi chạy ứng dụng (--gui / --cli / --simulate)
├── pytest.ini              # Cấu hình pytest ở thư mục gốc
├── requirements.txt        # Thư viện thực thi gọn nhẹ trên thiết bị biên
└── requirements-dev.txt    # Thư viện huấn luyện mô hình & vẽ biểu đồ offline
```

---

## Nhóm Thực Hiện

- **Đơn vị:** Trường Đại học Công nghệ Thông tin - ĐHQG-HCM (UIT), Học phần **CE340 - Trí tuệ nhân tạo cho hệ thống nhúng**
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Thành viên (Nhóm 06):**
  - `25730067` **Đặng Chí Thanh** - Kiến trúc hệ thống, bắt gói tin, giao diện PySide6 & đóng gói ứng dụng (`25730067@ms.uit.edu.vn`)
  - `25730013` **Bùi Thị Mỷ Cẩm** - Kỹ nghệ đặc trưng, nghiên cứu loại trừ, huấn luyện 1D-CNN & lượng tử hóa INT8 (`25730013@ms.uit.edu.vn`)

---

## Giấy Phép

Dự án được phát hành theo giấy phép [MIT License](LICENSE).
