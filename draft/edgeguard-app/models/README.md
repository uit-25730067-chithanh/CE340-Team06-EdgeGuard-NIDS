# Đặc Tả Kiến Trúc Mô Hình & Định Dạng ONNX (Edge AI Model Specification)

Thư mục quản trị kiến trúc mạng nơ-ron học sâu (Deep Neural Network) và tệp trọng số xuất khẩu định dạng ONNX phục vụ suy luận biên On-Device cho đồ án **EdgeGuard NIDS**.

---

## 1. Thiết Kế Kiến Trúc Mạng Nơ-ron (Phase 03)

Mô hình phân loại luồng mạng độc hại sử dụng kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) kết hợp các lớp tuyến tính (MLP) tinh gọn:

* **Đầu vào (Input Tensor):** `[batch_size, 15]`, kiểu `float32`, chứa 15 đặc trưng luồng mạng đã được chuẩn hóa phi tuyến On-Device bằng hàm `log1p(x)`.
* **Cấu trúc tầng ẩn:**
  - Tầng 1: Tuyến tính / Conv1D (Hidden Dim: 64) kèm hàm kích hoạt ReLU.
  - Tầng 2: Tuyến tính (Hidden Dim: 32) kèm hàm kích hoạt ReLU.
  - Tầng 3 (Output Head): Tuyến tính (Dim: 2) kèm Softmax xuất phân bố xác suất 2 lớp.
* **Đầu ra (Output Tensor):** `[batch_size, 2]`, kiểu `float32`, thể hiện xác suất của 2 lớp:
  - Lớp 0: `BENIGN` (Lưu lượng thông thường)
  - Lớp 1: `ATTACK_PORTSCAN` (Hành vi do thám quét cổng độc hại)

---

## 2. Kỹ Thuật Lượng Tử Hóa Sau Huấn Luyện (PTQ INT8 - Phase 04)

Nhằm tối ưu hóa tốc độ thực thi trên CPU máy trạm không có card đồ họa chuyên dụng:
* **Phương pháp nén:** Áp dụng dynamic quantization (lượng tử hóa động các trọng số tuyến tính sang định dạng `QUInt8`).
* **Định dạng triển khai:** Chuẩn mở ONNX (Open Neural Network Exchange), tương thích hoàn toàn với runtime CPU `onnxruntime`.
* **Chỉ tiêu kỹ thuật & kết quả thực nghiệm:**
  - Dung lượng mô hình FP32 cơ sở: **35.66 KB** (8.626 tham số, Accuracy 98.75%, F1 0.9876).
  - Dung lượng mô hình INT8 tối ưu: **~9 - 12 KB** (mục tiêu nén ~3-4 lần).
  - Độ trễ suy luận thực tế trên CPU: **0.034 ms / luồng** (< 2.0 ms mục tiêu).

---

## 3. Quản Trị Tệp Trọng Số (Model Artifacts Governance)

* Các tệp mô hình nhị phân (`edgeguard_fp32.onnx`, `edgeguard_int8.onnx`) sẽ được huấn luyện, lượng tử hóa và xuất vào thư mục này trong **Phase 03** và **Phase 04**.
* Theo quy chế repo học phần CE340, các tệp mô hình nhị phân kích thước > 50MB bị nghiêm cấm commit lên Git. Mô hình tinh gọn của đồ án EdgeGuard NIDS (< 100 KB) hoàn toàn đáp ứng ngưỡng lưu trữ an toàn.
