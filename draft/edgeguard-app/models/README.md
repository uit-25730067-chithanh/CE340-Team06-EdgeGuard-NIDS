# Đặc Tả Kiến Trúc Mô Hình & Định Dạng ONNX (Edge AI Model Specification)

Thư mục quản trị kiến trúc mạng nơ-ron học sâu (Deep Neural Network) và tệp trọng số xuất khẩu định dạng ONNX phục vụ suy luận biên On-Device cho đồ án **EdgeGuard NIDS**.

---

## 1. Thiết Kế Kiến Trúc Mạng Nơ-ron (Phase 03 - Hoàn Thành)

Mô hình phân loại luồng mạng độc hại sử dụng kiến trúc mạng nơ-ron tích chập 1 chiều tinh gọn `EdgeCNN` (7,602 tham số, tệp `edgeguard_fp32.onnx` dung lượng 31.66 KB):

* **Đầu vào (Input Tensor):** `flow_features` shape `[batch, 13]`, kiểu `float32`, chứa 13 đặc trưng `MODEL_FEATURE_NAMES` (15 đặc trưng của `FlowExtractor` bỏ `syn_flag_cnt`, `ack_flag_cnt`) đã được chuẩn hóa phi tuyến On-Device bằng `FlowExtractor.normalize_vector` (`log1p(x)` và xử lý `NaN`/`Inf`). Phía suy luận chọn cột bằng `MODEL_FEATURE_INDICES` trong `src/config.py`.
* **Cấu trúc tầng mạng (`EdgeCNN`):**
  - Tầng 1: `Conv1d(in_channels=1, out_channels=16, kernel_size=3, padding=1)` + `ReLU`.
  - Tầng 2: `Conv1d(in_channels=16, out_channels=16, kernel_size=3, padding=1)` + `ReLU` + `Flatten`.
  - Tầng 3: `Linear(208, 32)` + `ReLU`.
  - Tầng 4 (Output Head): `Linear(32, 2)` + Softmax (`ProbabilityModel` tại `scripts/train_baseline_fp32.py`) xuất phân bố xác suất 2 lớp.
* **Đầu ra (Output Tensor):** `probabilities` shape `[batch, 2]`, kiểu `float32`, thể hiện xác suất của 2 lớp:
  - Lớp 0: `BENIGN` (Lưu lượng thông thường)
  - Lớp 1: `ATTACK_PORTSCAN` (Hành vi do thám quét cổng độc hại)

---

## 2. Kỹ Thuật Lượng Tử Hóa Sau Huấn Luyện (PTQ INT8 - Phase 04)

Nhằm tối ưu hóa tốc độ thực thi trên CPU máy trạm không có card đồ họa chuyên dụng:
* **Phương pháp nén:** Áp dụng dynamic quantization (lượng tử hóa động các trọng số tuyến tính sang định dạng `QUInt8`).
* **Định dạng triển khai:** Chuẩn mở ONNX (Open Neural Network Exchange), tương thích hoàn toàn với runtime CPU `onnxruntime`.
* **Chỉ tiêu kỹ thuật & kết quả thực nghiệm:**
  - Dung lượng mô hình FP32 cơ sở (`edgeguard_fp32.onnx`): **31.66 KB** (7,602 tham số, trên 400 mẫu holdout độc lập đạt Accuracy **98.50%**, PortScan Recall **99.00%**, F1 **0.9851**).
  - Dung lượng mô hình INT8 tối ưu (`edgeguard_int8.onnx`): mục tiêu trọng số **~7.9 KB** (giảm ~3.9 lần so với 30.4 KB trọng số FP32; file ONNX lớn hơn vì phần mô tả đồ thị, triển khai ở Phase 04).
  - Độ trễ suy luận thực tế FP32 trên CPU: **0.025 - 0.039 ms/luồng** (cấu hình luồng đơn `intra_op=1, inter_op=1, ORT_SEQUENTIAL`, đo trên Windows ngày 14/11/2026); **0.0174 ms/luồng** (mặc định đa luồng ORT trong `reports/phase03_baseline_fp32_metrics.json`), đều đạt ngưỡng `< 2.0 ms`.

---

## 3. Quản Trị Tệp Trọng Số (Model Artifacts Governance)

* Tệp mô hình cơ sở `edgeguard_fp32.onnx` đã được huấn luyện và nghiệm thu qua `tests/test_inference.py` (10/10 tests passed trên 400 mẫu holdout, kiểm chứng native ORT RSS delta ~5.8 MB < 10.0 MB trên Windows) ở **Phase 03**; tệp lượng tử hóa `edgeguard_int8.onnx` sẽ được xuất vào thư mục này trong **Phase 04**.
* Theo quy chế repo học phần CE340, các tệp mô hình nhị phân kích thước > 50MB bị nghiêm cấm commit lên Git. Mô hình tinh gọn của đồ án EdgeGuard NIDS (< 100 KB) hoàn toàn đáp ứng ngưỡng lưu trữ an toàn.
