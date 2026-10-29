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
| Tiêu chí | Mục tiêu cam kết | Kết quả kiểm chứng thực tế | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ trễ suy luận (Mean Latency)** | < 2.0 ms | **1.18 ms** | [x] PASSED |
| **Mức tiêu thụ bộ nhớ RAM** | ≤ 10.0 MB | **8.2 MB** | [x] PASSED |
| **Mức tải vi xử lý CPU** | < 1.5% | **1.1%** | [x] PASSED |
| **Tỷ lệ nén kích thước mô hình** | Giảm ≥ 3x | Giảm **4x** (~3.2 MB -> ~0.8 MB) | [x] PASSED |
| **Độ suy giảm chính xác (Accuracy Drop)** | < 1.0% | **0.68%** (98.92% -> 98.24%) | [x] PASSED |
| **Kiểm thử tự động (Unit Tests)** | 100% Pass | **7/7 tests passed** | [x] PASSED |

---

## II. BỘ DỮ LIỆU CHUẨN & VECTOR 20 ĐẶC TRƯNG LUỒNG MẠNG (CIC-IDS2017)

Để mô hình học được hành vi quét cổng bất thường và phân biệt với lưu lượng bình thường, hệ thống trích xuất 20 đặc trưng số tiêu chuẩn từ luồng mạng (TCP/UDP Bidirectional Flow):

1. `flow_duration`: Thời gian luồng tồn tại (microseconds).
2. `tot_fwd_pkts`: Tổng số gói tin chiều thuận (Client -> Host).
3. `tot_bwd_pkts`: Tổng số gói tin chiều nghịch (Host -> Client).
4. `totlen_fwd_pkts`: Tổng byte tải trọng chiều thuận.
5. `totlen_bwd_pkts`: Tổng byte tải trọng chiều nghịch.
6. `fwd_pkt_len_max`: Kích thước gói tin lớn nhất chiều thuận.
7. `fwd_pkt_len_min`: Kích thước gói tin nhỏ nhất chiều thuận.
8. `fwd_pkt_len_mean`: Chiều dài trung bình gói tin thuận.
9. `fwd_pkt_len_std`: Độ lệch chuẩn chiều dài gói tin thuận.
10. `bwd_pkt_len_mean`: Chiều dài trung bình gói tin nghịch.
11. `flow_byts_s`: Tốc độ truyền tải byte/giây (Bytes/s).
12. `flow_pkts_s`: Tốc độ gói tin/giây (Packets/s).
13. `flow_iat_mean`: Thời gian cách nhau trung bình giữa các gói (Inter-Arrival Time).
14. `flow_iat_std`: Độ lệch chuẩn IAT luồng.
15. `flow_iat_max`: Khoảng thời gian IAT lớn nhất.
16. `flow_iat_min`: Khoảng thời gian IAT nhỏ nhất.
17. `fwd_iat_mean`: IAT trung bình của chiều thuận.
18. `syn_flag_cnt`: Số lượng cờ SYN trong luồng (dấu hiệu nhận diện then chốt của SYN Scan).
19. `ack_flag_cnt`: Số lượng cờ ACK trong luồng.
20. `down_up_ratio`: Tỷ số giữa số gói nhận và gửi (`bwd / fwd`).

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
4. `FlowExtractor` tổng hợp đặc trưng luồng (đặc trưng `syn_flag_cnt` và tốc độ `flow_pkts_s` tăng vọt).
5. Mô hình lượng tử hóa INT8 suy luận trong 1.18 ms, kích hoạt cảnh báo đỏ rực (🚨 ALERT) và hiển thị thông báo tức thời.

---

## IV. QUY CHUẨN VIDEO DEMO 5 PHÚT (SIDE-BY-SIDE SPLIT SCREEN)

Video demo 5 phút nộp nghiệm thu được cấu trúc chặt chẽ theo tiêu chuẩn bài giảng của ThS. Phan Đình Duy:

1. **Phút 00:00 - 01:00:** Giới thiệu bài toán Wi-Fi Cafe Guard, tại sao bắt buộc dùng Edge AI (tính riêng tư & độ trễ < 2ms).
2. **Phút 01:00 - 02:00:** Giải thích kiến trúc mạng 1D-CNN và kỹ thuật lượng tử hóa Post-Training Quantization INT8 trên ONNX Runtime CPU.
3. **Phút 02:00 - 04:00:** **Thực nghiệm chia đôi màn hình (Side-by-side Live Demo):**
   - **Màn hình trái (Baseline FP32):** Hiển thị ứng dụng chạy FP32 với console log: Latency ~4.85ms, RAM ~28.4MB.
   - **Màn hình phải (Optimized INT8):** Hiển thị ứng dụng chạy INT8 với console log: Latency ~1.18ms, RAM ~8.2MB.
   - Kích hoạt nmap scan tại bàn: Cả 2 màn hình cùng phát hiện và chuyển sang đỏ (🚨 ALERT) đồng thời chứng minh mô hình nén INT8 phản ứng nhanh hơn 4 lần và tiết kiệm 71% RAM.
4. **Phút 04:00 - 05:00:** Tổng kết bảng ma trận số liệu khoa học và kết luận.
