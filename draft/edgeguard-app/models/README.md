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

## 2. Kỹ Thuật Lượng Tử Hóa Sau Huấn Luyện (PTQ INT8 - Phase 04 Hoàn Thành)

Mô hình `edgeguard_int8.onnx` được tạo bằng `scripts/quantize_int8.py` (chạy lại cho ra đúng sha256 bên dưới):
* **Phương pháp nén:** Lượng tử hóa tĩnh (static) định dạng QDQ: activation `QUInt8`, weight `QInt8`, hiệu chỉnh MinMax trên 1,600 mẫu train (không dùng holdout). Nút Softmax giữ FP32 để xác suất đầu ra cộng lại bằng 1.
* **Vì sao không dùng dynamic `QUInt8`:** scale kích hoạt tính theo từng batch, nên kết quả của một luồng phụ thuộc các luồng chạy chung. Trước khi `normalize_vector` cắt giá trị < -1 về -1 (sửa 16/11/2026), 10 luồng CIC lỗi làm recall của dynamic tụt từ 0.9870 (batch 1) xuống 0.8937 (batch 64) và 0.2115 (batch 4096). Sau bản sửa dynamic đạt mọi tiêu chí, nhưng số báo nhầm vẫn đổi theo batch (1,088 đến 1,114), chạy chậm hơn static QDQ khoảng 43% và báo nhầm nhiều hơn (1,114 so với 1,029). Bản static cho cùng kết quả ở mọi batch.
* **Bản sửa `normalize_vector` không đổi mô hình:** train và holdout không có giá trị < -1, nên huấn luyện lại FP32 và lượng tử hóa lại đều ra tệp trùng từng byte với sha256 bên dưới.
* **Định dạng triển khai:** ONNX IR 8, chỉ toán tử chuẩn `ai.onnx` opset 17 (không cần domain `com.microsoft`), nạp bằng `CPUExecutionProvider`.
* **Kết quả thực nghiệm (16/11/2026, Windows, ORT 1.31.1, luồng đơn, batch 1):**

| Chỉ số | `edgeguard_fp32.onnx` | `edgeguard_int8.onnx` |
| :--- | :---: | :---: |
| Kích thước file | 31.66 KB | 16.07 KB (giảm 1.97x) |
| Trọng số (tổng initializer) | 30,408 B | 7,877 B (giảm 3.86x) |
| Holdout 400 mẫu: Accuracy / Recall / F1 | 98.50% / 99.00% / 0.9851 | 98.50% / 99.00% / 0.9851 |
| Tập mở rộng 108,611 luồng: Recall / báo nhầm | 0.9870 / 1.03% | 0.9859 / 0.96% |
| Đồng thuận nhãn với FP32 (holdout / mở rộng) | 100% / 100% | 99.50% / 99.90% |
| Độ trễ median (p95), đo xen kẽ 5,000 lượt | 0.0234 ms (0.0533) | 0.0282 ms (0.0634) |
| Native ORT RSS delta | 5.49 MB | 5.82 MB |

* **Lưu ý khi dùng:** INT8 không nhanh hơn FP32 với mô hình nhỏ này (thêm nút QuantizeLinear/DequantizeLinear); xác suất INT8 thô hơn FP32 (141 so với 384 mức trên holdout), nên cảnh báo theo argmax hoặc ngưỡng 0.5.

---

## 3. Quản Trị Tệp Trọng Số (Model Artifacts Governance)

* Tệp mô hình cơ sở `edgeguard_fp32.onnx` đã được huấn luyện và nghiệm thu qua `tests/test_inference.py` (10/10 tests passed trên 400 mẫu holdout, kiểm chứng native ORT RSS delta ~5.8 MB < 10.0 MB trên Windows) ở **Phase 03**.
* Tệp lượng tử hóa `edgeguard_int8.onnx` được nghiệm thu qua `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` (17/17 tests passed) ở **Phase 04**, sha256 `5834dfc90aa69aa4b855bee8b95aedeb63991fe58f332e2c1f52a81a8e588a2c`. Số đo đầy đủ của 3 phương án nằm ở `reports/phase04_int8_quantization.json`.
* Theo quy chế repo học phần CE340, các tệp mô hình nhị phân kích thước > 50MB bị nghiêm cấm commit lên Git. Mô hình tinh gọn của đồ án EdgeGuard NIDS (< 100 KB) hoàn toàn đáp ứng ngưỡng lưu trữ an toàn.
