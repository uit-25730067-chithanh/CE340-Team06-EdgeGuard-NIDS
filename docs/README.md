# CE340 Course Project Workspace (30%)

Không gian làm việc và tài liệu cho **Đồ án môn học (Hệ thống AI nhúng - CE340)**.

---

## 📌 Tổng Quan Đồ Án Môn Học

* **Trọng số:** **30% tổng kết môn học** (thay thế cho hình thức thi giữa kỳ và thực hành lab truyền thống).
* **Quy mô:** Thực hiện theo nhóm từ 3 đến 5 sinh viên (hoặc theo đề tài được giảng viên chấp thuận).
* **Mục tiêu:** Xây dựng một hệ thống Edge AI hoàn chỉnh: Thu thập dữ liệu → Huấn luyện/Tối ưu hóa mô hình (Quantization, Pruning, Distillation) → Triển khai suy luận trên thiết bị biên/giả lập → Đánh giá hiệu năng thực nghiệm (Latency, FPS, Memory, Power).

---

## 📂 Cấu Trúc Thư Mục Đồ Án

```
project/
├── docs/                               # Hồ sơ đồ án, thuyết minh và báo cáo
│   ├── README.md                       # Tài liệu hướng dẫn này
│   ├── thuyet-minh-de-tai-template.md  # Mẫu thuyết minh đề tài (Deadline: Hết Tuần 3)
│   ├── nhat-ky-tien-do-tuan.md         # Báo cáo tiến độ thực hiện hàng tuần
│   └── slide-bao-cao-cuoi-ky.pptx      # Slide thuyết trình trước lớp (Tuần 8/9)
├── models/                             # Pipeline AI & Tối ưu hóa mô hình
│   ├── train/                          # Script huấn luyện hoặc fine-tune mô hình
│   ├── optimize/                       # Script lượng tử hóa (INT8/FP16), pruning, distillation
│   └── export/                         # Script xuất định dạng ONNX / TFLite
├── edge/                               # Triển khai suy luận trên thiết bị biên
│   ├── app/                            # Mã nguồn ứng dụng suy luận chính (Camera/Inference loop)
│   └── config/                         # File cấu hình phần cứng / ngưỡng nhận diện
└── benchmarks/                         # Đo đạc và kiểm chứng thực nghiệm
    ├── measure_latency.py              # Script đo độ trễ suy luận (ms) & FPS
    └── benchmark_results.md            # Bảng so sánh trước và sau khi tối ưu mô hình
```

---

## ⏱️ Các Mốc Thời Gian Trọng Tâm

* **Hết Tuần 2 (28/10):** Đăng ký nhóm sinh viên và tên đề tài sơ lược.
* **Cuối Tuần 3 (04/11):** Nộp file **Thuyết minh đề tài** và kế hoạch triển khai chi tiết.
* **Tuần 3 - Tuần 7:** Triển khai kỹ thuật, nén mô hình, tích hợp phần cứng và cập nhật nhật ký tiến độ tuần.
* **Tuần 8 - Tuần 9 (09/12, 16/12):** Báo cáo và nghiệm thu đồ án trước lớp.
