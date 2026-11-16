# ĐẶC TẢ KIẾN TRÚC KỸ THUẬT: EDGEGUARD NIDS
## HỆ THỐNG PHÁT HIỆN XÂM NHẬP MẠNG CỤC BỘ DỰA TRÊN AI LƯỢNG TỬ HÓA INT8

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên:** ThS. Phan Đình Duy  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`) (Nhóm 6 - CE340.G12.LT.TTNT)  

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
|  [ Flow Extractor Module ]   (15 CIC-IDS2017 Statistical Features + Log1p Norm)   |
|             │                                                                     |
|             ▼                                                                     |
|  [ ONNX Runtime CPU Engine ] (1D-CNN FP32: 31.66 KB / INT8 QDQ: 16.07 KB)       |
|             │                                                                     |
|             ▼                                                                     |
|  [ Threat Decider & UI ]     (System Tray Indicator: Green 🟢 / Red Alert 🚨)     |
+-----------------------------------------------------------------------------------+
```

---

## 2. CÁC MODULE THÀNH PHẦN

### 2.1. Module Bắt Gói Tin & Bộ Đệm Vòng (Packet Sniffer & Ring Buffer)
- **Vị trí file:** `draft/edgeguard-app/src/capture/sniffer.py` và `draft/edgeguard-app/src/capture/buffer.py`
- **Bộ đệm vòng an toàn đa luồng (Thread-safe Ring Buffer):**
  - Dung lượng cố định `maxsize = 1000` gói tin.
  - Chính sách xử lý tràn: Drop-oldest (loại bỏ gói tin cũ nhất khi bộ đệm đạt ngưỡng 1.000 gói tin).
  - Chiếm dụng bộ nhớ RAM: < 2.0 MB (thực tế đo đạc chỉ ~0.44 MB cho 1.000 gói tin).
- **Chức năng bắt gói tin:** Lắng nghe lưu lượng qua card mạng bằng Berkeley Packet Filter (`tcp or udp`), tách các thông tin header:
  - Địa chỉ IP nguồn (`src_ip`) và IP đích (`dst_ip`).
  - Cổng nguồn (`src_port`) và cổng đích (`dst_port`).
  - Giao thức mạng (`TCP` / `UDP`).
  - Độ dài gói tin (`length`) và mốc thời gian (`timestamp`).
  - Cờ TCP (`SYN`, `ACK`, `FIN`, `RST`) và kích thước cửa sổ nhận (`tcp_window`).
  - Độ trễ bóc tách header: < 0.10 ms/gói tin (thực nghiệm đạt ~0.006 ms/gói tin).
- **Cơ chế mô phỏng không đặc quyền (Zero-Privilege Simulation):** Tích hợp bộ phát luồng gói tin mô phỏng `simulate_traffic_stream` và `simulate_attack_stream` giúp kiểm thử tự động tại bàn mà không yêu cầu quyền root/admin (`sudo`).

### 2.2. Module Quản Lý Luồng & Trích Xuất Đặc Trưng (Flow Extractor)
- **Vị trí file:** `draft/edgeguard-app/src/features/flow_extractor.py`
- **Nguyên lý:** Quản lý luồng mạng 2 chiều (Bidirectional Flow) theo khóa 5-tuple: `(src_ip, src_port, dst_ip, dst_port, proto)`.
- **15 Đặc trưng luồng mạng tối ưu cho thiết bị biên (CIC-IDS2017 Edge-Optimized Subset):**
  1. `flow_duration`: Thời gian tồn tại của luồng (microseconds).
  2. `tot_fwd_pkts`: Tổng số gói tin chiều thuận (Client -> Server).
  3. `tot_bwd_pkts`: Tổng số gói tin chiều nghịch (Server -> Client).
  4. `totlen_fwd_pkts`: Tổng byte tải trọng chiều thuận.
  5. `totlen_bwd_pkts`: Tổng byte tải trọng chiều nghịch.
  6. `fwd_pkt_len_mean`: Chiều dài trung bình gói tin thuận.
  7. `bwd_pkt_len_mean`: Chiều dài trung bình gói tin nghịch.
  8. `flow_byts_s`: Tốc độ byte trên giây (Throughput B/s).
  9. `flow_pkts_s`: Tốc độ gói tin trên giây (Packets/s).
  10. `flow_iat_mean`: Khoảng thời gian giữa các gói tin trung bình (Inter-Arrival Time).
  11. `flow_iat_std`: Độ lệch chuẩn của IAT.
  12. `syn_flag_cnt`: Số lượng cờ SYN trong luồng.
  13. `ack_flag_cnt`: Số lượng cờ ACK trong luồng.
  14. `down_up_ratio`: Tỷ số giữa số gói tin tải về và tải lên (`bwd / fwd`).
  15. `init_bwd_win_byts`: Kích thước cửa sổ TCP khởi tạo chiều nghịch (Initial Window Bytes Backward).
- **Chuẩn hóa On-Device:** Áp dụng biến đổi logarit tự nhiên `log1p(x) = ln(1 + x)` cho giá trị không âm để co giãn thang đo số liệu, triệt tiêu ảnh hưởng của giá trị ngoại lai mà không cần lưu trữ bảng min-max cồng kềnh. Giá trị âm hợp lệ duy nhất là -1 (`init_bwd_win_byts` chưa thấy cửa sổ TCP chiều về); giá trị < -1 là lỗi đo và bị cắt về -1 (`NEGATIVE_FLOOR`, sửa 16/11/2026). Trước bản sửa, hàm giữ nguyên số âm nên 10 luồng CIC lỗi đi vào mô hình với giá trị tới -1.93e8; train và holdout không có giá trị như vậy nên mô hình huấn luyện lại không đổi.
- **Ngữ nghĩa khớp CIC-IDS2017 (sửa 14/11/2026):** độ dài gói là payload tầng 4 (không tính header IP/TCP/UDP và byte đệm Ethernet, `PacketSniffer.l4_payload_len`); `down_up_ratio` dùng phép chia lấy phần nguyên như CICFlowMeter. Hai lệch này từng làm recall holdout giảm còn 0.585 và 0.96.
- **Tối ưu hóa tài nguyên:** 15 đặc trưng trên được tinh tuyển từ 80 đặc trưng gốc của bộ dữ liệu quốc tế CIC-IDS2017 thông qua kỹ thuật Feature Importance và Ablation Study (Phase 02). Việc lược bỏ các đặc trưng tính toán phức tạp (như min, max, std gói thuận và IAT min/max) và bổ sung `init_bwd_win_byts` giúp tăng tốc trích xuất 6.5x trên vi xử lý nhúng mà vẫn giữ nguyên năng lực nhận diện tấn công PortScan.

### 2.3. Bộ Suy Luận ONNX Runtime CPU (Inference Engine)
- **Vị trí file:** `draft/edgeguard-app/src/engine/inference_engine.py` (kế hoạch Phase 05: wrapper suy luận tích hợp) và `draft/edgeguard-app/models/` (quản trị tệp trọng số ONNX; hiện tại suy luận FP32 được kiểm chứng trực tiếp qua `onnxruntime` tại `draft/edgeguard-app/tests/test_inference.py`)
- **Mô hình AI cơ sở (Phase 03):** Mạng nơ-ron tích chập 1 chiều `EdgeCNN` (2 lớp `Conv1d` 16 kênh + `Linear(208, 32)` + `Linear(32, 2)`, tổng 7,602 tham số) nhận vector đầu vào `flow_features` định dạng `float32[batch, 13]` (15 đặc trưng sau chuẩn hóa `FlowExtractor.normalize_vector`, bỏ `syn_flag_cnt` và `ack_flag_cnt` vì giá trị cờ trong CIC-IDS2017 không khớp cách `FlowExtractor` đếm cờ trên gói tin thật) và xuất phân bố xác suất Softmax `probabilities` định dạng `float32[batch, 2]` (`BENIGN` vs `ATTACK_PORTSCAN`).
- **Tệp mô hình trên đĩa:**
  - Mô hình cơ sở FP32: `draft/edgeguard-app/models/edgeguard_fp32.onnx` (dung lượng thực nghiệm: 31.66 KB, ONNX opset 17, kiểm thử 10/10 tests passed tại `draft/edgeguard-app/tests/test_inference.py`, trạng thái Phase 03: `passed`).
  - Mô hình tối ưu INT8: `draft/edgeguard-app/models/edgeguard_int8.onnx` (16.07 KB file, 7,877 B trọng số, kiểm thử 17/17 tests passed tại `draft/edgeguard-app/tests/test_quantization.py` và `test_quantization_pipeline.py`, trạng thái Phase 04: `passed`).
- **Kỹ thuật nén mô hình (Phase 04, `draft/edgeguard-app/scripts/quantize_int8.py` cùng các module `int8_dataset.py`, `int8_runtime.py`, `int8_evaluation.py`):**
  - Định dạng mở: Open Neural Network Exchange (ONNX), IR 8, chỉ dùng toán tử chuẩn `ai.onnx` opset 17.
  - Lượng tử hóa tĩnh sau huấn luyện (Post-Training Static Quantization), định dạng QDQ: activation `QUInt8`, weight `QInt8`, hiệu chỉnh MinMax trên 1,600 mẫu train; nút Softmax giữ FP32 để xác suất cộng lại bằng 1.
  - Không dùng lượng tử hóa động (`quantize_dynamic`): scale kích hoạt tính theo từng batch nên kết quả của một luồng phụ thuộc các luồng chạy chung. Trước khi sửa `normalize_vector`, 10 luồng CIC lỗi làm recall trên tập mở rộng tụt từ 0.9870 (batch 1) xuống 0.8937 (batch 64) và 0.2115 (batch 4096). Sau bản sửa dynamic đạt mọi tiêu chí nhưng số báo nhầm vẫn đổi theo batch, chạy chậm hơn static QDQ khoảng 43% và báo nhầm nhiều hơn; bản static dùng scale cố định nên cho cùng kết quả ở mọi batch.
  - Cắt giảm dung lượng trọng số từ 30,408 B (FP32) xuống 7,877 B (giảm 3.86x); file ONNX chỉ giảm 1.97x (31.66 KB xuống 16.07 KB) vì các nút QuantizeLinear/DequantizeLinear và tham số scale, zero point.
  - Cấu hình thực thi luồng đơn tuần tự (`ORT_SEQUENTIAL`, `intra_op_num_threads = 1`, `inter_op_num_threads = 1`) triệt tiêu hoàn toàn chi phí chuyển ngữ cảnh luồng (thread context switch overhead) trên phần cứng biên giới hạn lõi.
  - **Kiểm soát dữ liệu nhiễu streaming:** Đã kiểm chứng chuẩn hóa an toàn qua `FlowExtractor.normalize_vector` trước khi suy luận nhằm lọc triệt để `NaN`, `±Inf` và giá trị ngoại lai cực lớn (kiểm thử trong `tests/test_inference.py`).
  - **Quản lý vòng đời phiên suy luận (Lifecycle Management):** Khởi tạo `onnxruntime.InferenceSession` một lần duy nhất tại hàm khởi tạo dịch vụ hoặc luồng Consumer để tránh cấp phát lại bộ nhớ, duy trì dung lượng RAM thường trực < 10.0 MB.

### 2.4. Giao Diện Khay Hệ Thống (Desktop Tray Guard UI)
- **Vị trí file:** `draft/edgeguard-app/src/ui/tray_app.py`
- **Trạng thái:**
  - 🟢 **SECURE:** Khi lưu lượng bình thường (duyệt web, DNS, HTTPS).
  - 🚨 **ALERT:** Khi phát hiện luồng có dấu hiệu Port Scan / DoS (tự động hiện popup chi tiết IP kẻ tấn công, cổng đích bị nhắm đến, độ tin cậy của mô hình).

---

## 3. MỤC TIÊU KỸ THUẬT & TIÊU CHUẨN ĐỐI CHỨNG THỰC NGHIỆM (TARGET CONSTRAINTS)

Bảng đối chứng A/B giữa Baseline FP32 (Phase 03) và INT8 static QDQ (Phase 04), đo ngày 16/11/2026 bằng `draft/edgeguard-app/scripts/quantize_int8.py` trên Windows, ORT 1.31.1, luồng đơn (`ORT_SEQUENTIAL`, `intra_op=1`, `inter_op=1`), batch 1. Các chỉ số toàn pipeline (thông lượng, CPU nền, RAM tổng tiến trình) vẫn nghiệm thu bằng `scripts/measure_latency.py` tại Phase 07:

| Chỉ số kỹ thuật | Baseline (FP32 - Phase 03) | Tối ưu (INT8 QDQ - Phase 04) | Tiêu chuẩn Đồ án CE340 | Trạng thái Nghiệm thu |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước mô hình** | **31.66 KB** file, 30,408 B trọng số (7,602 tham số) | **16.07 KB** file, **7,877 B** trọng số | < 100 KB (trọng số giảm tối thiểu 3x) | ✅ Trọng số giảm 3.86x (file 1.97x) |
| **Độ trễ suy luận (Latency)** | **0.0234 ms/flow** median, p95 0.0533 | **0.0282 ms/flow** median, p95 0.0634 | **< 2.0 ms** | ✅ Cả hai đạt; INT8 chậm hơn FP32 khoảng 20% |
| **Chất lượng phân loại (holdout 400 mẫu)** | **98.50% Accuracy**, **99.00% Recall**, **F1 = 0.9851** | **98.50% Accuracy**, **99.00% Recall**, **F1 = 0.9851**; đồng thuận nhãn 99.50% | **≥ 98.0% / Độ sụt giảm < 1.0%** | ✅ Không suy giảm |
| **Tập mở rộng (108,611 luồng CIC chưa dùng)** | Recall **0.9870**, báo nhầm **1.03%** | Recall **0.9859**, báo nhầm **0.96%**; đồng thuận nhãn 99.90% | Recall giảm < 1.0 điểm, báo nhầm tăng < 0.5 điểm | ✅ |
| **Thông lượng (Throughput)** | Dự kiến > 200 flows/s | Mục tiêu > 800 flows/s | Đáp ứng tốc độ card mạng | [TBD - Phase 07] |
| **Mức tiêu thụ bộ nhớ RAM** | Delta ORT Session + Batching 5.49 MB (Python+ORT tối thiểu ~46.6 MB; tổng tiến trình `[TBD - Phase 07]`) | Delta ORT Session + Batching 5.82 MB | **≤ 10.0 MB** | ✅ Delta session / [TBD - Phase 07] tổng tiến trình |
| **Mức tải CPU (CPU Load)** | Dự kiến < 5.0% | Mục tiêu < 1.5% | **< 1.5%** | [TBD - Phase 07] |

> [!NOTE]
> Số liệu FP32 và INT8 ở bảng trên lấy từ `draft/edgeguard-app/reports/phase04_int8_quantization.json` (độ trễ đo xen kẽ 5,000 lượt trong cùng một lần chạy). Với mô hình 7,602 tham số, lợi ích đo được của INT8 là dung lượng trọng số, không phải tốc độ. Toàn bộ phép đo tài nguyên hệ thống hoàn chỉnh sẽ được thực thi bằng `scripts/measure_latency.py` trong Phase 07. Tuyệt đối tuân thủ chính sách Zero-Synthetic Benchmark của môn học CE340.
