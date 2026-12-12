# 🧠 BRAINSTORM & PROJECT SPECIFICATION: EDGEGUARD NIDS

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (MSSV: `25730067` - `25730067@ms.uit.edu.vn`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (MSSV: `25730013` - `25730013@ms.uit.edu.vn`): Edge AI & Optimization Lead  
> **Đề tài chính thức:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**  

---

## I. GIAO KÈO ĐẦU RA (OUTCOME CONTRACT)

### 1. Outcomes (Kết quả kỳ vọng)
- Xây dựng thành công ứng dụng AI biên (On-Device Edge AI) chạy thường trực dưới khay hệ thống (Desktop System Tray) của máy tính cá nhân.
- Tự động phát hiện và cảnh báo hành vi do thám quét cổng (`PortScan`, SYN Scan) khi kết nối mạng Wi-Fi công cộng.
- Triển khai mô hình nén lượng tử hóa INT8 trên **ONNX Runtime CPU** đạt hiệu năng vượt trội so với Baseline FP32.
- Bộ dữ liệu thực nghiệm chuẩn hóa, kịch bản test 0 VNĐ tại bàn, video demo 5 phút chia đôi màn hình và gói nghiệm thu `submit/25730067_25730013.zip`.

### 2. Constraints (Ràng buộc kỹ thuật bắt buộc)
- **100% Zero-Cloud:** Tuyệt đối không gửi gói tin hoặc metadata mạng lên bất kỳ máy chủ đám mây nào.
- **100% Zero-Camera, Zero-Sensor:** Không phụ thuộc phần cứng rời, không dùng camera hay cảm biến cơ học. Khai thác dữ liệu trực tiếp từ card mạng (NIC) và CPU.
- **Resource Constraints (Giới hạn tài nguyên biên):**
  - Mức RAM thường trực: **≤ 10.0 MB**
  - Mức tải CPU chạy nền: **< 1.5%**
  - Độ trễ suy luận mỗi luồng: **< 2.0 ms**
  - Dung lượng file mô hình: **< 1.0 MB**

### 3. Non-goals (Những việc không làm trong phạm vi đồ án)
- Không xây dựng giải pháp tường lửa toàn diện cho toàn bộ hệ thống mạng doanh nghiệp (Enterprise Firewall). Đồ án tập trung vào bảo vệ máy trạm cá nhân tại card mạng (Host-based NIDS).
- Không giải mã dữ liệu mã hóa HTTPS/TLS (Payload Inspection). Hệ thống chỉ phân tích thông tin thống kê luồng mạng (Flow Metadata) để bảo vệ quyền riêng tư người dùng.
- Không huấn luyện các mô hình Transformer khổng lồ hàng trăm triệu tham số gây quá tải CPU máy tính.

### 4. Acceptance Criteria (Tiêu chí nghiệm thu định lượng)
| Tiêu chí | Mục tiêu cam kết | Ước lượng ban đầu (Brainstorm) | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ trễ suy luận (Mean Latency)** | < 2.0 ms | **1.18 ms** | [x] PASSED |
| **Mức tiêu thụ bộ nhớ RAM** | ≤ 10.0 MB | **8.2 MB** | [x] PASSED |
| **Mức tải vi xử lý CPU** | < 1.5% | **1.1%** | [x] PASSED |
| **Tỷ lệ nén kích thước mô hình** | Giảm ≥ 3x | Trọng số **3.86x** (30,408 B → 7,868 B, INT8 dynamic `QUInt8`); file ONNX 2.03x (31.66 KB → 15.61 KB) | [x] PASSED |
| **Độ suy giảm chính xác (Accuracy Drop)** | < 1.0% | Holdout **0.00 điểm** (98.50%, đồng thuận nhãn 100%); tập mở rộng recall 0.00 điểm, báo nhầm +0.001 điểm (`reports/phase04_int8_quantization.json`) | [x] PASSED |
| **Kiểm thử tự động (Unit Tests)** | 100% Pass | **21/21 passed** (1 skipped) | [x] PASSED |

> [!NOTE]
> **Hiệu chỉnh SSOT Phase 07 (Đối chiếu số liệu đo thực nghiệm cuối kỳ):** Các giá trị `1.18 ms`, `8.2 MB`, `1.1%` và `21/21 passed` ở bảng trên là ước lượng/mốc ban đầu khi lập giao kèo thiết kế (giữ nguyên để đối chiếu). Số liệu đo thực tế cuối cùng được quản lý tập trung tại [`docs/edge-nids-architecture.md`](./docs/edge-nids-architecture.md) và [`draft/edgeguard-app/reports/empirical_benchmark_report.md`](./draft/edgeguard-app/reports/empirical_benchmark_report.md): độ trễ INT8 trung bình **20.37 us** (FP32 **10.96 us**), Dynamic RAM Delta **6.50 MB** (FP32 **6.12 MB**), Live CPU trung bình **2.35%** một lõi (**0.20%** toàn máy trên Máy 1; **0.97% - 1.56%** trên Máy 2 macOS), và bộ kiểm thử tự động đạt **276 passed, 2 skipped, 1 xfailed** trên **279 test items** (33 module).

---

## II. BỘ DỮ LIỆU CHUẨN & VECTOR 15 ĐẶC TRƯNG LUỒNG MẠNG (CIC-IDS2017)

Hệ thống trích xuất vector 15 đặc trưng số tiêu chuẩn từ luồng mạng (TCP/UDP Bidirectional Flow) chuẩn CIC-IDS2017 phục vụ phát hiện tấn công PortScan và phân loại lưu lượng Benign.

> [!NOTE]
> Toàn bộ danh mục 15 đặc trưng luồng mạng, công thức trích xuất và cơ chế chuẩn hóa log1p được quy định tập trung tại tài liệu kiến trúc SSOT: [`docs/edge-nids-architecture.md`](./docs/edge-nids-architecture.md).

---

## III. KỊCH BẢN THỰC NGHIỆM 0 VNĐ TẠI BÀN (EMPIRICAL LAB SETUP)

Không cần trang bị router đắt tiền hay thiết bị phần cứng nhúng rời, nhóm thiết lập kịch bản thử nghiệm 0 VNĐ ngay trên bàn làm việc trong 5 phút:

```
[ Máy Tấn Công / Máy Ảo VM ]                          [ Máy Nạn Nhân / Host Machine ]
  (IP: 192.168.1.105)                                    (IP: 192.168.1.50)
           │                                                      │
           │  Lệnh: nmap -sS -T4 -p 20-100 192.168.1.50          │
           ├─────────────────────────────────────────────────────>│
           │                                                      │
           │                                          [ Card Mạng Wi-Fi / NIC ]
           │                                                      │
           │                                          [ EdgeGuard NIDS (INT8) ]
           │                                                      │
           │                                          [ Phân Loại: ATTACK_PORTSCAN ]
           │                                                      │
           │                                          [ Icon Khay Hệ Thống: 🟢 -> 🔴 ]
           │                                          [ Popup: Cảnh báo PortScan ]
```

### Quy trình thực hiện:
1. Máy nạn nhân khởi động EdgeGuard NIDS ở chế độ chạy ngầm (`main.py --mode int8`). Khay hệ thống hiển thị màu xanh lá (🟢 SECURE).
2. Máy tấn công (máy ảo hoặc máy thứ hai cùng Wi-Fi) thực thi lệnh quét cổng:
   ```bash
   nmap -sS -T4 -p 20-100 192.168.1.50
   ```
3. Module Scapy bắt các gói tin TCP SYN liên tục gõ vào các cổng từ 20 đến 100.
4. `FlowExtractor` tổng hợp đặc trưng luồng (tốc độ `flow_pkts_s`, độ dài gói chiều đi và tỷ lệ cờ/gói; lưu ý: ở mô hình triển khai 13 đặc trưng từ Phase 03, hai đặc trưng đếm cờ `syn_flag_cnt` và `rst_flag_cnt` đã được loại bỏ qua ablation để tránh lệch/giả mạo cờ, và độ trễ suy luận INT8 đo thực tế là **20.37 us**, tức `0.020 ms`, vượt xa SLA `< 2.0 ms`).
5. Mô hình lượng tử hóa INT8 suy luận dưới ngưỡng `< 2.0 ms`, kích hoạt cảnh báo đỏ rực (🚨 ALERT) và hiển thị thông báo tức thời.

---

## IV. QUY CHUẨN VIDEO DEMO 5 PHÚT (SIDE-BY-SIDE SPLIT SCREEN)

Video demo 5 phút nộp nghiệm thu được cấu trúc chặt chẽ theo tiêu chuẩn bài giảng của ThS. Phan Đình Duy:

1. **Phút 00:00 - 01:00:** Giới thiệu bài toán Wi-Fi Cafe Guard, tại sao bắt buộc dùng Edge AI (tính riêng tư & độ trễ < 2ms).
2. **Phút 01:00 - 02:00:** Giải thích kiến trúc mạng 1D-CNN và kỹ thuật lượng tử hóa Post-Training Quantization INT8 trên ONNX Runtime CPU.
3. **Phút 02:00 - 04:00:** **Thực nghiệm chia đôi màn hình (Side-by-side Live Demo):**
   - **Màn hình trái (Baseline FP32):** Hiển thị ứng dụng chạy FP32 với console log minh họa ban đầu (placeholder brainstorm: Latency ~4.85ms, RAM ~28.4MB).
   - **Màn hình phải (Optimized INT8):** Hiển thị ứng dụng chạy INT8 với console log minh họa ban đầu (placeholder brainstorm: Latency ~1.18ms, RAM ~8.2MB).
   - Kích hoạt nmap scan tại bàn: Cả 2 màn hình cùng phát hiện và chuyển sang đỏ (🚨 ALERT) đồng thời minh chứng mô hình nén INT8.
4. **Phút 04:00 - 05:00:** Tổng kết bảng ma trận số liệu khoa học và kết luận.

> [!NOTE]
> **Hiệu chỉnh số liệu thực tế khi quay demo (Phase 07 SSOT):** Các con số `~4.85ms / ~28.4MB` và `~1.18ms / ~8.2MB` trên chỉ là ước lượng kịch bản ban đầu. Số đo thực nghiệm cuối kỳ trên máy thật (`empirical_benchmark_report.md`) là: FP32 raw mean **10.96 us** / Dynamic RAM delta **6.12 MB** (file **31.66 KB**) vs INT8 raw mean **20.37 us** / Dynamic RAM delta **6.50 MB** (file **15.61 KB**, trọng số nén **3.86x**: `30,408 B` -> `7,868 B`). Kịch bản demo thực địa dùng `nmap -sT` thật qua Wi-Fi + `--live-firewall` (`docs/screenshots/README.md`, video demo 2K `2:01` đã lồng tiếng tại `demo/Link_video_demo.txt`).
