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
* **Phương pháp nén:** Lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization, `quantize_dynamic`): trọng số Conv và Gemm lưu `uint8` có zero point (per-tensor), scale của activation tính lúc chạy bằng `DynamicQuantizeLinear`; bias và Softmax giữ FP32. Không cần dữ liệu hiệu chỉnh.
* **Vì sao chọn dynamic thay vì 2 phương án static (QOperator, QDQ):** cả 3 đều đạt mọi tiêu chí và khác biệt nhỏ. Bản dynamic bám FP32 sát nhất (đồng thuận nhãn 100% trên holdout, 99.97% trên tập mở rộng, so với 99.50% và 99.90% của static), xác suất gần mịn như FP32 (102,423 so với 437 mức của static trên tập mở rộng), không phụ thuộc dữ liệu hiệu chỉnh và khớp đề cương đã duyệt. Thí nghiệm so sánh ở `notebooks/04_post_training_quantization_int8.ipynb` (mục 7).
* **Đánh đổi cần biết:** chậm hơn FP32 khoảng 1.5 - 1.7 lần và chậm hơn bản static (vẫn xa ngưỡng 1.5 ms); scale kích hoạt tính theo từng batch nên số báo nhầm trên tập mở rộng dao động 1,088 đến 1,114 khi đổi kích thước batch, engine nên suy luận từng luồng; nhạy với đầu vào cực lớn: trước khi `normalize_vector` cắt giá trị < -1 về -1 (sửa 16/11/2026), 10 luồng CIC lỗi làm recall tụt từ 0.9870 (batch 1) xuống 0.2115 (batch 4096). Test `test_int8_corrupt_flow_does_not_change_other_flows_in_batch` canh chừng lỗi này.
* **Định dạng triển khai:** ONNX IR 8, chỉ toán tử chuẩn `ai.onnx` opset 17 (`DynamicQuantizeLinear`, `ConvInteger`, `MatMulInteger`), nạp bằng `CPUExecutionProvider`.
* **Kết quả thực nghiệm (16/11/2026, Windows, ORT 1.31.1, luồng đơn, batch 1):**

| Chỉ số | `edgeguard_fp32.onnx` | `edgeguard_int8.onnx` |
| :--- | :---: | :---: |
| Kích thước file | 31.66 KB | 15.61 KB (giảm 2.03x) |
| Trọng số (tổng initializer) | 30,408 B | 7,868 B (giảm 3.86x) |
| Holdout 400 mẫu: Accuracy / Recall / F1 | 98.50% / 99.00% / 0.9851 | 98.50% / 99.00% / 0.9851 |
| Tập mở rộng 108,611 luồng: Recall / báo nhầm | 0.9870 / 1.03% (1,113 luồng) | 0.9870 / 1.03% (1,114 luồng) |
| Đồng thuận nhãn với FP32 (holdout / mở rộng) | 100% / 100% | 100% / 99.97% |
| Số mức P(PortScan) (holdout / mở rộng) | 384 / 107,572 | 378 / 102,423 |
| Độ trễ median (p95), đo xen kẽ 5,000 lượt | 0.0156 ms (0.0337) | 0.0268 ms (0.0556) |
| Native ORT RSS delta | 5.49 MB | 6.05 MB |

* **Lưu ý khi dùng:** INT8 không nhanh hơn FP32 với mô hình nhỏ này (thêm bước lượng tử hóa activation lúc chạy); gọi mô hình từng luồng một để kết quả không phụ thuộc các luồng khác; chọn ngưỡng cảnh báo trên đầu ra của chính `edgeguard_int8.onnx`.

---

## 3. Quản Trị Tệp Trọng Số (Model Artifacts Governance)

* Tệp mô hình cơ sở `edgeguard_fp32.onnx` đã được huấn luyện và nghiệm thu qua `tests/test_inference.py` (10/10 tests passed trên 400 mẫu holdout, kiểm chứng native ORT RSS delta ~5.8 MB < 10.0 MB trên Windows) ở **Phase 03**.
* Tệp lượng tử hóa `edgeguard_int8.onnx` được nghiệm thu qua `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` (18/18 tests passed) ở **Phase 04**, sha256 `766ac504598153b655748654c10ab1afcd6306c290ea174a06434c479f1d6ddd`. Số đo đầy đủ của 3 phương án nằm ở `reports/phase04_int8_quantization.json`.
* Theo quy chế repo học phần CE340, các tệp mô hình nhị phân kích thước > 50MB bị nghiêm cấm commit lên Git. Mô hình tinh gọn của đồ án EdgeGuard NIDS (< 100 KB) hoàn toàn đáp ứng ngưỡng lưu trữ an toàn.
