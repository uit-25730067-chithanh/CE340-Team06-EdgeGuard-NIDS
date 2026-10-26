# NHẬT KÝ TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN MÔN HỌC CE340

Tài liệu theo dõi tiến độ hàng tuần của nhóm phục vụ các buổi học trực tuyến đồng bộ trên MS Teams cùng Thầy **Phan Đình Duy**.

---

## 📅 BẢNG THEO DÕI TIẾN ĐỘ THEO TUẦN

### Tuần 3 (29/10 - 04/11/2026): Thống Nhất Nhóm & Thuyết Minh Đề Tài
* **Mục tiêu tuần:** Hoàn thành việc lập nhóm, xác định đề tài và viết Thuyết minh đề tài chi tiết.
* **Công việc đã làm:**
  * [ ] Đăng ký danh sách thành viên và tên đề tài trên link biểu mẫu của giảng viên.
  * [ ] Thảo luận kiến trúc hệ thống và lựa chọn mô hình AI cơ sở.
  * [ ] Hoàn thiện file `project/docs/thuyet-minh-de-tai.md`.
* **Khó khăn / Câu hỏi cần hỏi Thầy:** [Ghi lại thắc mắc để trao đổi trên MS Teams]
* **Đánh giá tiến độ:** [Đúng hạn / Chậm tiến độ]

---

### Tuần 4 (05/11 - 11/11/2026): Thu Thập Dữ Liệu & Huấn Luyện Mô Hình Baseline
* **Mục tiêu tuần:** Có tập dataset sẵn sàng và huấn luyện xong mô hình gốc (FP32).
* **Công việc đã làm:**
  * [ ] Thu thập dữ liệu / tiền xử lý tập dataset mẫu.
  * [ ] Thiết lập pipeline huấn luyện (PyTorch / TensorFlow).
  * [ ] Đánh giá độ chính xác của mô hình baseline trên tập validation.
* **Kết quả đạt được:** [Ghi lại độ chính xác, kích thước mô hình ban đầu]
* **Khó khăn / Câu hỏi cần hỏi Thầy:** [Nêu nếu có]

---

### Tuần 5 (12/11 - 18/11/2026): Tối Ưu Hóa Mô Hình (Quantization & Pruning)
* **Mục tiêu tuần:** Thực hiện nén mô hình sang định dạng chạy được trên thiết bị biên.
* **Công việc đã làm:**
  * [ ] Áp dụng kỹ thuật Lượng tử hóa (Post-Training Quantization INT8 / FP16).
  * [ ] Thử nghiệm cắt tỉa mô hình (Pruning) nếu kích thước còn lớn.
  * [ ] Xuất mô hình sang định dạng ONNX hoặc TFLite.
* **Kết quả đạt được:** [Kích thước mô hình giảm từ X MB xuống Y MB]

---

### Tuần 6 (19/11 - 25/11/2026): Tích Hợp Lên Môi Trường Thiết Bị Biên
* **Mục tiêu tuần:** Mô hình chạy được trực tiếp trên phần cứng (hoặc mô phỏng CPU-only).
* **Công việc đã làm:**
  * [ ] Cài đặt runtime (TFLite Runtime / ONNX Runtime) trên môi trường mục tiêu.
  * [ ] Viết vòng lặp đọc camera / cảm biến và đưa vào mô hình suy luận.
  * [ ] Hiển thị kết quả nhận diện trên màn hình hoặc gửi tín hiệu điều khiển.
* **Kết quả đạt được:** [Hệ thống chạy mượt mà, không gặp lỗi bộ nhớ]

---

### Tuần 7 (26/11 - 02/12/2026): Đo Đạc Benchmark & Tinh Chỉnh
* **Mục tiêu tuần:** Lấy đầy đủ số liệu thực nghiệm để đưa vào báo cáo nghiệm thu.
* **Công việc đã làm:**
  * [ ] Chạy script `project/benchmarks/measure_latency.py`.
  * [ ] Lập bảng so sánh trước và sau khi tối ưu: Kích thước, Độ chính xác, FPS, Độ trễ (ms).
  * [ ] Hoàn thiện sản phẩm và chuẩn bị slide thuyết trình.

---

### Tuần 8 - Tuần 9 (03/12 - 16/12/2026): Nghiệm Thu & Báo Cáo Trước Lớp
* **Mục tiêu tuần:** Thuyết trình đồ án, demo sản phẩm và trả lời câu hỏi của Thầy Duy.
* **Công việc đã làm:**
  * [ ] Quay video demo dự phòng (phòng trường hợp kết nối phần cứng bị lỗi trong buổi live).
  * [ ] Báo cáo trước lớp theo lịch phân công của giảng viên.
