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
|  [ ONNX Runtime CPU Engine ] (1D-CNN FP32: 31.66 KB / INT8 dynamic: 15.61 KB)   |
|             │                                                                     |
|             ▼                                                                     |
|  [ Threat Decider & UI ]     (System Tray Indicator: Green 🟢 / Red Alert 🚨)     |
+-----------------------------------------------------------------------------------+
```

---

## 2. CÁC MODULE THÀNH PHẦN

### 2.1. Module Bắt Gói Tin & Bộ Đệm Vòng (Packet Sniffer & Ring Buffer)
- **Vị trí file:** `draft/edgeguard-app/src/capture/sniffer.py`, `draft/edgeguard-app/src/capture/buffer.py`, `draft/edgeguard-app/src/capture/interfaces.py`, `draft/edgeguard-app/src/capture/packet_utils.py`, `scripts/setup_macos_bpf_perms.sh`.
- **Bộ đệm vòng an toàn đa luồng (Thread-safe Ring Buffer):**
  - Dung lượng cố định `maxsize = 1000` gói tin.
  - Chính sách xử lý tràn: Drop-oldest (loại bỏ gói tin cũ nhất khi bộ đệm đạt ngưỡng 1.000 gói tin).
  - Chiếm dụng bộ nhớ RAM: < 2.0 MB (thực tế đo đạc chỉ ~0.44 MB cho 1.000 gói tin).
- **Chức năng bắt gói tin:** Lắng nghe lưu lượng qua card mạng bằng Berkeley Packet Filter (`tcp or udp`), tách các thông tin header:
  - Địa chỉ IP nguồn (`src_ip`) và IP đích (`dst_ip`).
  - Cổng nguồn (`src_port`) và cổng đích (`dst_port`).
  - Giao thức mạng (`TCP` / `UDP`).
  - Độ dài tải trọng tầng 4 (`PacketSniffer.l4_payload_len`, không tính header IP/TCP/UDP và byte đệm Ethernet) và mốc thời gian (`timestamp`). Phương thức này bóc tách chính xác tải trọng tầng 4, loại bỏ hoàn toàn header IP/TCP/UDP và padding Ethernet nhằm đồng bộ với đặc tả chuẩn CIC-IDS2017 (CICFlowMeter).
  - Cờ TCP (`SYN`, `ACK`, `FIN`, `RST`) và kích thước cửa sổ nhận (`tcp_window`).
  - Độ trễ bóc tách header: < 0.10 ms/gói tin (thực nghiệm đạt ~0.006 ms/gói tin).
- **Cơ chế Giám sát Động & Thích ứng Mạng (Dynamic Interface Watcher):**
  - Lớp `DynamicInterfaceWatcher` (`src/capture/interfaces.py`) chạy ngầm định kỳ quét các giao diện mạng vật lý qua `psutil.net_if_stats()` và `psutil.net_if_addrs()`.
  - Tự động phát hiện và phát sự kiện resilience: mất mạng/ngắt cáp (`carrier_lost`), phục hồi kết nối (`carrier_restored`), và thay đổi địa chỉ IP (`ip_changed`).
- **Gia cố Socket & Tự phục hồi không Deadlock (Resilient Socket Teardown & Deadlock-Free Reconnect):**
  - Khi phát hiện carrier loss hoặc giao diện bị hạ (Interface Down), `PacketSniffer` lập tức ngắt socket và giải phóng 100% file descriptor/socket thông qua `_teardown_sniffer_socket` (đóng `s`, `_socket`, `ins`, `outs`).
  - Kiến trúc đồng bộ sử dụng `threading.RLock()` và tách thao tác giải phóng luồng/socket ra ngoài phạm vi giữ khóa (lock-free socket teardown), loại trừ hoàn toàn nguy cơ deadlock khi gọi lồng nhau hoặc kích hoạt từ callback luồng giao diện.
  - Khi kết nối mạng phục hồi, phương thức `reconnect()` tự động khởi tạo lại AsyncSniffer hoặc chuyển tiếp mượt mà sang chế độ mô phỏng mà không làm gián đoạn tiến trình.
- **Trợ thủ phân quyền BPF không cần Root trên macOS (`setup_macos_bpf_perms.sh`):**
  - Cung cấp script shell tự động cấp quyền đọc ghi thiết bị `/dev/bpf*` cho nhóm `admin`/`staff` (`chmod 660`, `chgrp admin`), kiểm tra chặt chẽ biểu thức đường dẫn `/dev/bpf[0-9]*` để phòng vệ leo thang đặc quyền, cho phép ứng dụng EdgeGuard NIDS bắt gói trực tiếp trên macOS mà không cần chạy toàn bộ ứng dụng bằng sudo.
- **Cơ chế mô phỏng không đặc quyền & Chống sập BPF (Zero-Privilege Fallback):** Tích hợp bộ phát luồng gói tin mô phỏng `simulate_traffic_stream`, `simulate_attack_stream` và `generate_simulated_packets` giúp kiểm thử tại bàn mà không yêu cầu quyền root/admin (`sudo`). Đặc biệt, `PacketSniffer` trang bị cơ chế tự động phát hiện luồng bắt gói ngầm bị hệ điều hành từ chối quyền BPF (`Permission denied: /dev/bpf*` sau 80ms khởi chạy `AsyncSniffer`), tự động kích hoạt chế độ mô phỏng nền liên tục (`_simulate_loop`) và cung cấp phương thức `inject_attack_burst(src_ip, ports)` cho phép bơm gói tin tấn công SYN tức thì để kiểm thử phòng thủ biên. Phát luồng gói tin 2 chiều đối xứng (SYN probe + RST/ACK reply cho PortScan; Client request + Server reply cho Benign) đảm bảo luồng mạng đạt tối thiểu 2 gói tin để FlowExtractor trích xuất đầy đủ 15 đặc trưng luồng trước khi đưa vào mô hình học sâu.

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

### 2.3. Bộ Suy Luận ONNX Runtime CPU (Inference Engine) & Benchmark Harness
- **Vị trí file:** `draft/edgeguard-app/src/engine/inference_engine.py`, `draft/edgeguard-app/src/engine/benchmark.py`, `draft/edgeguard-app/scripts/measure_latency.py` và `draft/edgeguard-app/models/`
- **Đóng gói InferenceEngine:** Lớp suy luận ONNX Runtime CPU luồng đơn tuần tự (`intra_op_num_threads = 1`, `inter_op_num_threads = 1`, `execution_mode = ORT_SEQUENTIAL`, `CPUExecutionProvider`, `ORT_ENABLE_ALL`). Hỗ trợ nạp động linh hoạt cả hai mô hình INT8 (`edgeguard_int8.onnx`) và FP32 (`edgeguard_fp32.onnx`), bắt lỗi `FileNotFoundError` an toàn. Cơ chế đa hình đầu vào tự động chuẩn hóa vector 15 chiều, 13 chiều, đối tượng `FlowRecord`, hoặc danh sách `List[FlowRecord]`. Các hàm `predict()` và `predict_flow()` có chốt chặn kích thước nghiêm ngặt (ném `ValueError` nếu `batch > 1`) chống nuốt dữ liệu luồng; xử lý đa luồng bắt buộc gọi qua `predict_batch()`.
- **Hạ tầng đo đạc thực nghiệm (Benchmark Harness):** Module `draft/edgeguard-app/src/engine/benchmark.py` và CLI độc lập `draft/edgeguard-app/scripts/measure_latency.py` đo đạc chính xác các chỉ số nhúng: Độ trễ suy luận đơn dòng (Single-sample Latency in microseconds qua `time.perf_counter_ns()`), Thông lượng hai tầng (Raw Inference Throughput ~69k - 152k fps và End-to-End Pipeline Throughput ~24.7k fps có tính chi phí `log1p`), và Bộ nhớ RAM tiêu thụ (Đo cô lập tiến trình con chống CWE-94 qua `sys.argv`, Delta RSS ~6.5 MB do footprint C++ runtime). Xuất báo cáo cấu trúc JSON và Markdown phục vụ nghiệm thu, giải trình hiện tượng Nghịch lý Median (The Median Paradox) khi mô hình TinyML 31 KB nằm gọn trong L1 cache.
- **Mô hình AI cơ sở (Phase 03):** Mạng nơ-ron tích chập 1 chiều `EdgeCNN` (2 lớp `Conv1d` 16 kênh + `Linear(208, 32)` + `Linear(32, 2)`, tổng 7,602 tham số) nhận vector đầu vào `flow_features` định dạng `float32[batch, 13]` (15 đặc trưng sau chuẩn hóa `FlowExtractor.normalize_vector`, bỏ `syn_flag_cnt` và `ack_flag_cnt` vì giá trị cờ trong CIC-IDS2017 không khớp cách `FlowExtractor` đếm cờ trên gói tin thật) và xuất phân bố xác suất Softmax `probabilities` định dạng `float32[batch, 2]` (`BENIGN` vs `ATTACK_PORTSCAN`).
- **Tệp mô hình trên đĩa:**
  - Mô hình cơ sở FP32: `draft/edgeguard-app/models/edgeguard_fp32.onnx` (dung lượng thực nghiệm: 31.66 KB, ONNX opset 17, kiểm thử 10/10 tests passed tại `draft/edgeguard-app/tests/test_inference.py`, trạng thái Phase 03: `passed`).
  - Mô hình tối ưu INT8: `draft/edgeguard-app/models/edgeguard_int8.onnx` (15.61 KB file, 7,868 B trọng số, kiểm thử 18/18 tests passed tại `draft/edgeguard-app/tests/test_quantization.py` và `test_quantization_pipeline.py`, trạng thái Phase 04: `passed`).
- **Kỹ thuật nén mô hình (Phase 04, `draft/edgeguard-app/scripts/quantize_int8.py` cùng các module `int8_dataset.py`, `int8_runtime.py`, `int8_evaluation.py`):**
  - Định dạng mở: Open Neural Network Exchange (ONNX), IR 8, chỉ dùng toán tử chuẩn `ai.onnx` opset 17 (`DynamicQuantizeLinear`, `ConvInteger`, `MatMulInteger`).
  - Lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization, `quantize_dynamic`): trọng số Conv và Gemm lưu `uint8` có zero point, scale của activation tính lúc chạy; bias và Softmax giữ FP32; không cần dữ liệu hiệu chỉnh.
  - Đã so sánh với 2 phương án static (QOperator, QDQ, hiệu chỉnh MinMax trên 1,600 mẫu train): cả 3 đạt mọi tiêu chí, khác biệt nhỏ. Chọn dynamic vì bám FP32 sát nhất (đồng thuận nhãn 99.97% trên tập mở rộng so với 99.90%), xác suất gần mịn như FP32 (102,423 so với 437 mức), không phụ thuộc dữ liệu hiệu chỉnh và khớp đề cương. Đánh đổi: chậm hơn FP32 khoảng 1.5 - 1.7 lần và hơn bản static; scale tính theo batch nên engine nên suy luận từng luồng; nhạy với đầu vào cực lớn (trước khi sửa `normalize_vector`, 10 luồng CIC lỗi làm recall tụt từ 0.9870 ở batch 1 xuống 0.2115 ở batch 4096).
  - Cắt giảm dung lượng trọng số từ 30,408 B (FP32) xuống 7,868 B (giảm 3.86x); file ONNX chỉ giảm 2.03x (31.66 KB xuống 15.61 KB) vì các nút lượng tử hóa và tham số scale, zero point.
  - Cấu hình thực thi luồng đơn tuần tự (`ORT_SEQUENTIAL`, `intra_op_num_threads = 1`, `inter_op_num_threads = 1`) triệt tiêu hoàn toàn chi phí chuyển ngữ cảnh luồng (thread context switch overhead) trên phần cứng biên giới hạn lõi.
  - **Kiểm soát dữ liệu nhiễu streaming:** Đã kiểm chứng chuẩn hóa an toàn qua `FlowExtractor.normalize_vector` trước khi suy luận nhằm lọc triệt để `NaN`, `±Inf` và giá trị ngoại lai cực lớn (kiểm thử trong `tests/test_inference.py`).
  - **Quản lý vòng đời phiên suy luận (Lifecycle Management):** Khởi tạo `onnxruntime.InferenceSession` một lần duy nhất tại hàm khởi tạo dịch vụ hoặc luồng Consumer để tránh cấp phát lại bộ nhớ, duy trì dung lượng RAM thường trực < 10.0 MB.

### 2.4. Giao Diện Khay Hệ Thống & Máy Trạng Thái An Ninh (Desktop Tray Guard UI)
- **Vị trí file:** `draft/edgeguard-app/src/ui/gui/` (`tray_icon.py`, `popup_window.py`, `settings_window.py`, `forensic_view.py`, `about_view.py`, `app_controller.py`), `src/ui/tray_app.py`, `state.py`, `banner.py`, `notification.py` và điểm khởi chạy `draft/edgeguard-app/main.py`.
- **Ngôn ngữ thiết kế Cloudflare WARP tối giản:**
  - `PopupWindow`: Cửa sổ tiện ích không viền bo góc 14px neo Menu Bar/Taskbar kèm mũi tên neo dynamic offset, hiệu ứng nở hoa (blossom animation), đóng mở dạng toggle trên tray icon, nút Tạm dừng bảo vệ bo cong 8px đổi trạng thái SECURE <-> PAUSED, nút `⚡ Thử Tấn Công` kích hoạt rà quét on-demand.
  - `SettingsWindow`: Cửa sổ cài đặt 720x540px (kích thước tối thiểu 580x480px) bố cục thoáng đãng gồm 4 tab chuẩn WARP: Cài đặt chung (General), Nhật ký DNS & Luồng mạng (DNS Logs), Đóng góp ý kiến (Feedback), Nâng cao (Advanced). Quản lý lịch sử luồng mạng (`flow_history` 500 bản ghi) tự động đồng bộ sang bảng DNS Logs khi mở cài đặt.
- **Máy trạng thái an ninh 3 cấp độ (Security State Machine):**
  - 🟢 **SECURE:** Lưu lượng mạng bình thường, an toàn (duyệt web, DNS, HTTPS).
  - 🟡 **MONITORING:** Đang lắng nghe gói tin trên card mạng, trích xuất đặc trưng luồng và gom cửa sổ giám sát.
  - 🔴 **ALERT:** Phát hiện hành vi xâm nhập hoặc quét cổng vượt ngưỡng rủi ro (kích hoạt cảnh báo console telemetry, phát âm thanh chuông Ping và desktop notification).
- **Bộ lọc Debounce, Rule-based Gate & Tối ưu Biên:**
  - Không kích hoạt cảnh báo chỉ dựa trên 1 luồng đơn lẻ (triệt tiêu 1.03% False Positive tự nhiên của mô hình học sâu).
  - Lọc cổng phân biệt (Port Deduplication): Yêu cầu tối thiểu 2 cổng đích phân biệt (hoặc 2 máy trạm đích trong subnet sweep) để loại trừ các kết nối thử lại (retry) tới cùng 1 cổng web HTTPS/DNS.
  - Hỗ trợ kiến trúc Dual-Window: Cửa sổ ngắn `window_sec` (3.0s) phát hiện thám sát dồn dập (Burst Reconnaissance) và lộ trình cửa sổ dài (Stealth Reconnaissance) cho quét cổng chậm.
  - Đóng băng luồng an toàn (Benign Flow Freezing): Tự động ngừng tái suy luận trên các kết nối Benign đã tích lũy ≥ 10 gói tin, triệt tiêu gánh nặng CPU O(N²) trên các luồng truyền tải dữ liệu lớn.
  - Thu hồi bộ nhớ chủ động: Dọn dẹp đồng bộ bộ nhớ đệm `_flow_pushed_len` và giới hạn lịch sử IP, đảm bảo RAM NIDS Dynamic Delta RSS luôn ≤ 10.0 MB.
  - Bắn thông báo nổi bất đồng bộ: Thực thi qua daemon thread độc lập và khử khuẩn địa chỉ IP bằng `ipaddress` nhằm chống tấn công chèn lệnh (Command Injection).
- **Tích hợp Pipeline trọn gói (End-to-End Pipeline):**
  `PacketSniffer` (Scapy/Socket/Simulation) -> `RingBuffer` (Drop-Oldest maxsize=1000) -> `FlowExtractor` (15 đặc trưng) -> `normalize_vector` (13 chiều chọn lọc) -> `InferenceEngine` (ONNX Runtime CPU INT8/FP32) -> `TrayApp` (State Machine & Notification) -> `AppController` (PySide6 GUI & Firewall).
- **Hỗ trợ tham số dòng lệnh CLI (`main.py`):**
  - `--gui`: Khởi chạy giao diện đồ họa Desktop System Tray GUI (mặc định khi khởi động ứng dụng đóng gói).
  - `--mode [int8|fp32]`: Chọn loại mô hình lượng tử hóa INT8 hoặc FP32 gốc.
  - `--simulate`: Chế độ mô phỏng lưu lượng phát lại (không yêu cầu quyền root raw socket).
  - `--interface <name>`: Chọn card mạng Wi-Fi thực tế để lắng nghe.
  - `--duration <sec>`: Thời gian chạy giám sát trước khi tự động dừng an toàn.
  - `--threshold <int>`: Ngưỡng luồng tấn công kích hoạt cảnh báo debounce.
  - `--window <float>`: Cửa sổ thời gian gom luồng cảnh báo.

### 2.5. Cấu Hình Tài Nguyên & Đóng Gói Phân Phối Đa Nền Tảng (Configuration & Distribution)
- **Vị trí file:** `draft/edgeguard-app/src/config.py`, `scripts/build_desktop_app.py`, `.github/workflows/release.yml`.
- **Cấu hình hệ thống nhúng & Quản lý tài nguyên (`draft/edgeguard-app/src/config.py`):**
  - Quản lý tập trung 15 đặc trưng luồng mạng, trần tài nguyên SLA (RAM delta <= 10.0 MB, Latency < 1.5 ms), và ngưỡng an ninh (mặc định 3 luồng PortScan / cửa sổ 3.0s).
  - Hàm phân giải tài nguyên `get_resource_path(subpath)` hỗ trợ cơ chế 4 tầng: (1) Thư mục PyInstaller `sys._MEIPASS` khi đóng gói; (2) Thư mục chứa binary `sys.executable`; (3) Thư mục `_internal`; (4) Thư mục gốc `draft/edgeguard-app/` khi phát triển trực tiếp.
- **Phân phối nhị phân độc lập:**
  - macOS: Gói đĩa ảo `EdgeGuard-macOS.dmg` tạo bởi `hdiutil`, tích hợp symlink kéo-thả vào `/Applications`.
  - Windows: Tệp thực thi nguyên khối `EdgeGuard-Windows.exe` (--onefile) tương thích driver Npcap.

---

## 3. MỤC TIÊU KỸ THUẬT & TIÊU CHUẨN ĐỐI CHỨNG THỰC NGHIỆM (TARGET CONSTRAINTS)

Bảng đối chứng A/B giữa Baseline FP32 (Phase 03) và INT8 dynamic `QUInt8` (Phase 04), đo ngày 16/11/2026 bằng `draft/edgeguard-app/scripts/quantize_int8.py` trên Windows, ORT 1.31.1, luồng đơn (`ORT_SEQUENTIAL`, `intra_op=1`, `inter_op=1`), batch 1. Các chỉ số toàn pipeline (thông lượng, CPU nền, RAM tổng tiến trình) vẫn nghiệm thu bằng `scripts/measure_latency.py` tại Phase 07:

| Chỉ số kỹ thuật | Baseline (FP32 - Phase 03) | Tối ưu (INT8 dynamic - Phase 04) | Tiêu chuẩn Đồ án CE340 | Trạng thái Nghiệm thu |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước mô hình** | **31.66 KB** file, 30,408 B trọng số (7,602 tham số) | **15.61 KB** file, **7,868 B** trọng số | < 100 KB (trọng số giảm tối thiểu 3x) | ✅ Trọng số giảm 3.86x (file 2.03x) |
| **Độ trễ suy luận (Latency)** | **0.0156 ms/flow** median, p95 0.0337 | **0.0268 ms/flow** median, p95 0.0556 | **< 2.0 ms** | ✅ Cả hai đạt; INT8 chậm hơn FP32 khoảng 1.7 lần |
| **Chất lượng phân loại (holdout 400 mẫu)** | **98.50% Accuracy**, **99.00% Recall**, **F1 = 0.9851** | **98.50% Accuracy**, **99.00% Recall**, **F1 = 0.9851**; đồng thuận nhãn 100% | **≥ 98.0% / Độ sụt giảm < 1.0%** | ✅ Không suy giảm |
| **Tập mở rộng (108,611 luồng CIC chưa dùng)** | Recall **0.9870**, báo nhầm **1.03%** | Recall **0.9870**, báo nhầm **1.03%**; đồng thuận nhãn 99.97% | Recall giảm < 1.0 điểm, báo nhầm tăng < 0.5 điểm | ✅ |
| **Thông lượng (Throughput)** | Raw 91,240.9 fps / toàn pipeline 42,123.0 fps (máy 2) | Raw 49,092 fps (49,091.8) / toàn pipeline 36,390.1 fps (máy 2) | > 800 flows/s | ✅ Đạt (vượt > 45x mục tiêu) |
| **Mức tiêu thụ bộ nhớ RAM** | Delta lõi AI 6.12 MB (máy 2) / 5.55 - 5.66 MB (máy 1); Delta ORT Phase 04: 5.49 MB | Delta lõi AI 6.50 MB (máy 2) / 5.66 - 6.09 MB (máy 1); tổng RSS tiến trình CLI 86.32 MB (máy 1) | **≤ 10.0 MB** (lõi AI) | ✅ Lõi AI đạt ≤ 10.0 MB trên Windows/macOS (vượt 10 MB ở 5 lần CI Linux từ 24/11 đến 11/12/2026, 10.54 - 10.68 MB); RSS tiến trình CLI 86.32 MB |
| **Mức tải CPU & Năng lượng** | Không tách đo riêng (suy luận 10.96 us/flow) | Live CPU 2.35% (1 lõi) / 0.20% (toàn máy 12 luồng) ở ~38 flows/s; xả pin +94.2 đến +387.6 mW | **< 1.5%** | ⚠️ Chưa đạt < 1.5% nếu tính 1 lõi (2.35%); đạt nếu tính toàn máy (0.20%); đã đo xả pin thực tế |

> [!NOTE]
> - Chuẩn hóa tiền xử lý: `PacketSniffer.l4_payload_len` bóc tách tải trọng tầng 4 (loại bỏ header IP/TCP/UDP và Ethernet padding) để đồng bộ tuyệt đối với đặc tả trích xuất CIC-IDS2017.
> - Số liệu đối chứng trên lấy từ các tệp đo thực nghiệm trong `draft/edgeguard-app/reports/`: `phase04_int8_quantization.json`, [`empirical_benchmark_metrics.json`](../draft/edgeguard-app/reports/empirical_benchmark_metrics.json), [`phase07_latency_memory.json`](../draft/edgeguard-app/reports/phase07_latency_memory.json), [`phase07_live_cpu.json`](../draft/edgeguard-app/reports/phase07_live_cpu.json) và [`phase07_battery_drain.json`](../draft/edgeguard-app/reports/phase07_battery_drain.json). Tuyệt đối tuân thủ chính sách Zero-Synthetic Benchmark của môn học CE340.
