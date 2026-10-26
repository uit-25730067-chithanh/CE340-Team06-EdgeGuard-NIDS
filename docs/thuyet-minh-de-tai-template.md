# BẢN THUYẾT MINH ĐỀ TÀI ĐỒ ÁN MÔN HỌC CE340
## HỌC KỲ 1 - NĂM HỌC 2026-2027

* **Môn học:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Khoa:** Kỹ thuật Máy tính - Trường Đại học Công nghệ Thông tin (UIT)

---

## 1. THÔNG TIN CHUNG

* **Tên đề tài:** [Điền tên đề tài, ví dụ: Xây dựng hệ thống phát hiện bất thường mặt đường và đánh dấu vị trí thời gian thực trên thiết bị biên]
* **Mã lớp:** CE340.G12.LT.TTNT
* **Danh sách thành viên nhóm:**

| STT | Họ và Tên | MSSV | Email UIT | Vai trò trong nhóm |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [Trưởng nhóm] | [MSSV] | [email]@gm.uit.edu.vn | Điều phối, kiến trúc hệ thống, báo cáo |
| 2 | [Thành viên 2] | [MSSV] | [email]@gm.uit.edu.vn | Huấn luyện mô hình, chuẩn bị dữ liệu |
| 3 | [Thành viên 3] | [MSSV] | [email]@gm.uit.edu.vn | Tối ưu hóa mô hình (Quantization/Pruning) |
| 4 | [Thành viên 4 (nếu có)] | [MSSV] | [email]@gm.uit.edu.vn | Triển khai phần cứng / Edge Runtime |
| 5 | [Thành viên 5 (nếu có)] | [MSSV] | [email]@gm.uit.edu.vn | Đo benchmark, kiểm thử thực nghiệm |

---

## 2. TÍNH CẤP THIẾT VÀ LÝ DO CHỌN ĐỀ TÀI

* **Bối cảnh thực tế:** [Mô tả bài toán thực tế cần giải quyết, ví dụ: Tai nạn giao thông do ổ gà, nhu cầu điểm danh tự động không tiếp xúc, cảnh báo biển báo,...]
* **Tại sao cần giải pháp Edge AI thay vì Cloud AI?**
  * *Độ trễ thời gian thực:* Phải xử lý tại chỗ trong thời gian dưới [ví dụ: 100ms] để kịp thời can thiệp/phản hồi.
  * *Tiết kiệm băng thông & chi phí:* Giảm tải việc stream liên tục video độ phân giải cao lên máy chủ đám mây.
  * *Tính sẵn sàng & Bảo mật:* Hoạt động ổn định ngay cả khi mất kết nối Internet, dữ liệu hình ảnh nhạy cảm được bảo mật cục bộ.

---

## 3. MỤC TIÊU VÀ SẢN PHẨM DỰ KIẾN

### 3.1. Mục tiêu kỹ thuật
1. Thu thập hoặc xây dựng tập dữ liệu đặc thù cho bài toán với tối thiểu [X] ảnh/mẫu.
2. Huấn luyện mô hình cơ sở (Baseline Model) đạt độ chính xác [ví dụ: mAP >= 80% hoặc Accuracy >= 90%].
3. Áp dụng kỹ thuật tối ưu hóa mô hình (Post-Training Quantization INT8 / Pruning) giúp giảm kích thước mô hình tối thiểu 3 lần và tăng tốc độ suy luận.
4. Triển khai và chạy thực tế trên môi trường thiết bị biên mục tiêu đạt tốc độ tối thiểu [X] FPS.

### 3.2. Sản phẩm bàn giao
* **Phần mềm:** Mã nguồn huấn luyện, script tối ưu hóa và ứng dụng suy luận trên thiết bị biên.
* **Mô hình:** File mô hình trước tối ưu (FP32) và sau tối ưu (TFLite INT8 / ONNX).
* **Báo cáo:** Báo cáo tổng kết đồ án, bảng số liệu benchmark chi tiết và video demo thực nghiệm.

---

## 4. KIẾN TRÚC HỆ THỐNG VÀ NỀN TẢNG THỰC THI

### 4.1. Nền tảng phần cứng dự kiến
* [ ] **Phần cứng nhúng thật:** Raspberry Pi 4/5 / NVIDIA Jetson Nano / ESP32-CAM / STM32
* [ ] **Nền tảng giả lập biên (Edge Simulator):** Laptop CPU-only (không dùng GPU coi như thiết bị biên) / Smartphone Android-iOS / Môi trường Container bị giới hạn tài nguyên (1 vCPU, 512MB RAM).

### 4.2. Khung phần mềm & Công cụ sử dụng
* **Ngôn ngữ lập trình:** Python 3.10+ / C++
* **Framework AI:** PyTorch / TensorFlow Lite / ONNX Runtime / OpenCV
* **Công cụ tối ưu hóa:** TFLite Converter (Post-training Quantization), Torch Pruning, OpenVINO (nếu có)

---

## 5. KẾ HOẠCH TRIỂN KHAI CHI TIẾT THEO TUẦN

| Tuần | Mốc thời gian | Nội dung công việc cụ thể | Người phụ trách | Kết quả đầu ra |
| :---: | :---: | :--- | :--- | :--- |
| **Tuần 3** | 04/11/2026 | Hoàn thiện bản thuyết minh đề tài, khảo sát dữ liệu | Cả nhóm | Nộp bản thuyết minh được duyệt |
| **Tuần 4** | 11/11/2026 | Thu thập, gán nhãn dữ liệu và xây dựng mô hình baseline | [Tên SV] | Dataset hoàn chỉnh, model baseline |
| **Tuần 5** | 18/11/2026 | Áp dụng kỹ thuật tối ưu (Quantization INT8, Pruning) | [Tên SV] | Mô hình TFLite INT8 đã nén |
| **Tuần 6** | 25/11/2026 | Tích hợp lên thiết bị biên / mô phỏng, xử lý luồng camera | [Tên SV] | Ứng dụng chạy suy luận thời gian thực |
| **Tuần 7** | 02/12/2026 | Đo đạc benchmark (FPS, Latency, Memory) và tinh chỉnh | [Tên SV] | Bảng kết quả benchmark thực nghiệm |
| **Tuần 8** | 09/12/2026 | Viết báo cáo tổng kết, quay video demo, làm slide | Cả nhóm | Slide và tài liệu báo cáo hoàn chỉnh |
| **Tuần 9** | 16/12/2026 | Thuyết trình và chấm điểm đồ án trước lớp | Cả nhóm | Báo cáo nghiệm thu hoàn tất |

---

## 6. XÁC NHẬN CỦA GIẢNG VIÊN VÀ NHÓM

* **Ngày nộp thuyết minh:** [Ngày/Tháng/2026]
* **Ý kiến nhận xét của Giảng viên:** ............................................................................
