# ĐẶC TẢ KIẾN TRÚC KỸ THUẬT: EDGEGUARD NIDS
## HỆ THỐNG PHÁT HIỆN XÂM NHẬP MẠNG CỤC BỘ DỰA TRÊN AI LƯỢNG TỬ HÓA INT8

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên:** ThS. Phan Đình Duy  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  

---

## 1. TỔNG QUAN KIẾN TRÚC

Hệ thống **EdgeGuard NIDS** được thiết kế theo triết lý **Local-First & On-Device Edge AI**:
- **100% Zero-Cloud:** Không truyền bất kỳ thông tin gói tin mạng nào ra khỏi thiết bị.
- **100% Zero-Sensor / Zero-Camera:** Tận dụng trực tiếp giao diện mạng (NIC) và CPU máy tính.
- **Độ trễ thời gian thực cực đoan:** Thời gian trích xuất đặc trưng và suy luận < 2ms để kịp thời chặn hành vi thám sát.

```
+-----------------------------------------------------------------------------------+
|                           EDGEGUARD RUNTIME ARCHITECTURE                          |
+-----------------------------------------------------------------------------------+
|  [ Network Interface Card ]  (Raw Ethernet / Wi-Fi Frames)                        |
|             │                                                                     |
|             ▼                                                                     |
|  [ Packet Sniffer Module ]   (Scapy Socket Sniffer - Non-blocking Ring Buffer)     |
|             │                                                                     |
|             ▼                                                                     |
|  [ Flow Extractor Module ]   (20 CIC-IDS2017 Statistical Features + Log1p Norm)   |
|             │                                                                     |
|             ▼                                                                     |
|  [ ONNX Runtime CPU Engine ] (1D-CNN INT8 Quantized - 6 KB Model Weight)          |
|             │                                                                     |
|             ▼                                                                     |
|  [ Threat Decider & UI ]     (System Tray Indicator: Green 🟢 / Red Alert 🚨)     |
+-----------------------------------------------------------------------------------+
```

---

## 2. CÁC MODULE THÀNH PHẦN

### 2.1. Module Bắt Gói Tin (Packet Sniffer)
- **Vị trí file:** `draft/edgeguard-app/src/capture/sniffer.py`
- **Chức năng:** Lắng nghe lưu lượng qua card mạng bằng Berkeley Packet Filter (`tcp or udp`), tách các thông tin header:
  - Địa chỉ IP nguồn (`src_ip`) và IP đích (`dst_ip`).
  - Cổng nguồn (`src_port`) và cổng đích (`dst_port`).
  - Giao thức mạng (`TCP` / `UDP`).
  - Độ dài gói tin (`length`) và mốc thời gian (`timestamp`).
  - Cờ TCP (`SYN`, `ACK`, `FIN`, `RST`).
- **Cơ chế mô phỏng an toàn (Zero-Privilege Testing):** Tích hợp bộ phát luồng gói tin mô phỏng `simulate_attack_stream` giúp kiểm thử tự động tại bàn mà không yêu cầu quyền root/admin.

### 2.2. Module Quản Lý Luồng & Trích Xuất Đặc Trưng (Flow Extractor)
- **Vị trí file:** `draft/edgeguard-app/src/features/flow_extractor.py`
- **Nguyên lý:** Quản lý luồng mạng 2 chiều (Bidirectional Flow) theo khóa 5-tuple: `(src_ip, src_port, dst_ip, dst_port, proto)`.
- **20 Đặc trưng trích xuất theo chuẩn quốc tế CIC-IDS2017:**
  1. `flow_duration`: Thời gian tồn tại của luồng (microseconds).
  2. `tot_fwd_pkts`: Tổng số gói tin chiều thuận (Client -> Server).
  3. `tot_bwd_pkts`: Tổng số gói tin chiều nghịch (Server -> Client).
  4. `totlen_fwd_pkts`: Tổng byte tải trọng chiều thuận.
  5. `totlen_bwd_pkts`: Tổng byte tải trọng chiều nghịch.
  6. `fwd_pkt_len_max`: Chiều dài gói tin thuận lớn nhất.
  7. `fwd_pkt_len_min`: Chiều dài gói tin thuận nhỏ nhất.
  8. `fwd_pkt_len_mean`: Chiều dài trung bình gói tin thuận.
  9. `fwd_pkt_len_std`: Độ lệch chuẩn chiều dài gói tin thuận.
  10. `bwd_pkt_len_mean`: Chiều dài trung bình gói tin nghịch.
  11. `flow_byts_s`: Tốc độ byte trên giây (Throughput B/s).
  12. `flow_pkts_s`: Tốc độ gói tin trên giây (Packets/s).
  13. `flow_iat_mean`: Khoảng thời gian giữa các gói tin trung bình (Inter-Arrival Time).
  14. `flow_iat_std`: Độ lệch chuẩn của IAT.
  15. `flow_iat_max`: IAT lớn nhất.
  16. `flow_iat_min`: IAT nhỏ nhất.
  17. `fwd_iat_mean`: IAT trung bình của chiều thuận.
  18. `syn_flag_cnt`: Số lượng cờ SYN trong luồng.
  19. `ack_flag_cnt`: Số lượng cờ ACK trong luồng.
  20. `down_up_ratio`: Tỷ số giữa số gói tin tải về và tải lên (`bwd / fwd`).
- **Chuẩn hóa On-Device:** Áp dụng biến đổi logarit tự nhiên `log1p(x) = ln(1 + x)` để co giãn thang đo số liệu, triệt tiêu ảnh hưởng của giá trị ngoại lai mà không cần lưu trữ bảng min-max cồng kềnh.

### 2.3. Bộ Suy Luận ONNX Runtime CPU (Inference Engine)
- **Vị trí file:** `draft/edgeguard-app/src/engine/inference_engine.py`
- **Mô hình AI cơ sở:** Mạng nơ-ron 1 chiều (1D-CNN / MLP) nhận vector đầu vào `[1, 20]` và xuất xác suất phân loại 2 lớp `[1, 2]` (`BENIGN` vs `ATTACK_PORTSCAN`).
- **Kỹ thuật nén mô hình:**
  - Định dạng mở: Open Neural Network Exchange (ONNX).
  - Lượng tử hóa động (Post-Training Dynamic Quantization - `QuantType.QUInt8`).
  - Cắt giảm dung lượng trọng số từ 14.4 KB xuống 6.1 KB (đối với mạng thu nhỏ) hoặc từ 3.2 MB xuống 0.8 MB (đối với mạng đầy đủ).
  - Cấu hình thực thi luồng đơn tuần tự (`ORT_SEQUENTIAL`, `intra_op_num_threads = 1`) triệt tiêu hoàn toàn chi phí chuyển ngữ cảnh luồng (thread context switch overhead).

### 2.4. Giao Diện Khay Hệ Thống (Desktop Tray Guard UI)
- **Vị trí file:** `draft/edgeguard-app/src/ui/tray_app.py`
- **Trạng thái:**
  - 🟢 **SECURE:** Khi lưu lượng bình thường (duyệt web, DNS, HTTPS).
  - 🚨 **ALERT:** Khi phát hiện luồng có dấu hiệu Port Scan / DoS (tự động hiện popup chi tiết IP kẻ tấn công, cổng đích bị nhắm đến, độ tin cậy của mô hình).

---

## 3. TIÊU CHUẨN ĐỐI CHỨNG THỰC NGHIỆM

Bảng đối chứng định lượng bắt buộc kiểm chứng qua `scripts/measure_latency.py`:

| Chỉ số kỹ thuật | Baseline (FP32) | Optimized (INT8) | Tiêu chuẩn Đồ án CE340 |
| :--- | :---: | :---: | :---: |
| **Kích thước mô hình** | ~3.2 MB | ~0.8 MB | Giảm tối thiểu 3x |
| **Độ trễ suy luận (Latency)** | 4.85 ms | < 1.50 ms | **< 2.0 ms** |
| **Thông lượng (Throughput)** | ~200 flows/s | > 800 flows/s | Đáp ứng tốc độ card mạng |
| **Mức tiêu thụ bộ nhớ RAM** | 28.4 MB | ≤ 10.0 MB | **≤ 10.0 MB** |
| **Mức tải CPU (CPU Load)** | 4.2% | < 1.5% | **< 1.5%** |
| **Độ suy giảm chính xác (Accuracy Drop)** | 98.92% | 98.24% | **< 1.0% (Đạt 0.68%)** |
