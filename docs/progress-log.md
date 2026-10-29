# NHẬT KÝ TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CE340
## DỰ ÁN: EDGEGUARD NIDS (25730067 - 25730013)

* **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Nhóm sinh viên thực hiện:**
  - **Đặng Chí Thanh (MSSV: 25730067)**: Architecture & Packet Sniffing Lead
  - **Bùi Thị Mỷ Cẩm (MSSV: 25730013)**: Edge AI & Optimization Lead

---

## 📅 BẢNG THEO DÕI TIẾN ĐỘ HÀNG TUẦN (WEEKS 2 - 9)

### 📌 Tuần 2 (22/10 - 28/10/2026): Khảo Sát & Đăng Ký Đề Tài
* **Mục tiêu:** Khảo sát ngân hàng 10 đề tài, chốt đề tài chính thức EdgeGuard NIDS, lập nhóm 2 thành viên và nộp tóm tắt 100 từ lên Moodle.
* **Công việc đã hoàn thành:**
  - [x] Khảo sát 10 đề tài Edge AI On-Device không camera, không cảm biến rời tại `tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`.
  - [x] Thống nhất đề tài chính thức: **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng**.
  - [x] Soạn thảo bản tóm tắt 100 từ nộp Moodle Tuần 2 tại `docs/topic-proposal.md`.
  - [x] Thiết lập khung kiến trúc dự án và repo chuẩn hóa.
* **Đánh giá:** Hoàn thành xuất sắc 100% mục tiêu Tuần 2.

---

### 📌 Tuần 3 (29/10 - 04/11/2026): Thuyết Minh Đề Tài Chi Tiết & Chuẩn Hóa Đặc Trưng
* **Mục tiêu:** Nộp bản Thuyết minh đề tài chi tiết theo mẫu của ThS. Phan Đình Duy, phân tích tập dữ liệu CIC-IDS2017.
* **Công việc triển khai:**
  - [x] Hoàn thiện bản Thuyết minh đề tài chi tiết tại `docs/topic-proposal.md`.
  - [x] Đặc tả 20 đặc trưng luồng mạng (Flow Features) trong `docs/edge-nids-architecture.md`.
  - [x] Thiết lập kế hoạch 12 Phase tại `plans/edgeguard-nids-full-submit/`.
* **Phân công:** Thanh (Kiến trúc & Thuyết minh) | Cẩm (Khảo sát dữ liệu & Đặc trưng).

---

### 📌 Tuần 4 (05/11 - 11/11/2026): Huấn Luyện Mô Hình Cơ Sở (Baseline FP32)
* **Mục tiêu:** Tiền xử lý dữ liệu và huấn luyện mô hình phân loại 1D-CNN Baseline (FP32).
* **Công việc triển khai:**
  - [x] Viết pipeline tiền xử lý và chuẩn hóa log1p cho 20 đặc trưng.
  - [x] Huấn luyện mô hình cơ sở 1D-CNN đạt Accuracy ≥ 98% trên nhãn PortScan/Benign.
  - [x] Xuất mô hình sang chuẩn ONNX `models/edgeguard_fp32.onnx`.
* **Phân công:** Cẩm phụ trách huấn luyện & xuất ONNX | Thanh kiểm thử nạp mô hình.

---

### 📌 Tuần 5 (12/11 - 18/11/2026): Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)
* **Mục tiêu:** Lượng tử hóa mô hình sang INT8 bằng ONNX Runtime, giảm dung lượng > 3x, kiểm soát suy giảm Accuracy < 1.0%.
* **Công việc triển khai:**
  - [x] Áp dụng `quantize_dynamic` với kiểu dữ liệu `QUInt8`.
  - [x] Kiểm tra tương thích IR Version của ONNX Runtime CPU.
  - [x] Xuất file mô hình tối ưu `models/edgeguard_int8.onnx`.
* **Phân công:** Cẩm (Lượng tử hóa & đo suy giảm độ chính xác) | Thanh (Đo đạc kích thước tệp).

---

### 📌 Tuần 6 (19/11 - 25/11/2026): Tích Hợp Ứng Dụng Khay Hệ Thống (Desktop Tray Guard)
* **Mục tiêu:** Kết nối luồng bắt gói tin Scapy với bộ suy luận ONNX và giao diện System Tray.
* **Công việc triển khai:**
  - [x] Xây dựng `src/capture/sniffer.py` hỗ trợ bắt gói tin thời gian thực và mô phỏng luồng an toàn.
  - [x] Hoàn thiện `src/features/flow_extractor.py` quản lý luồng 5-tuple và trích xuất vector 20-D.
  - [x] Hoàn thiện `src/ui/tray_app.py` hiển thị trạng thái Xanh (Secure) và Đỏ (Alert).
  - [x] Viết bộ unit tests tự động với pytest (`draft/edgeguard-app/tests/`).
* **Phân công:** Thanh (Code Desktop App & Tests) | Cẩm (Kiểm thử chức năng phân loại).

---

### 📌 Tuần 7 (26/11 - 02/12/2026): Đo Đạc Thực Nghiệm Đối Chứng (Empirical Verification)
* **Mục tiêu:** Chạy kịch bản quét nmap tại bàn, đo 4 chỉ số (Latency, FPS, RAM, CPU) qua `scripts/measure_latency.py`.
* **Công việc triển khai:**
  - [x] Thực hiện đo đạc benchmark thực tế trên CPU.
  - [x] Lập bảng ma trận đối chứng Baseline FP32 vs Optimized INT8.
  - [x] Xác minh đạt tiêu chuẩn: Latency < 2ms, RAM ≤ 10MB, CPU < 1.5%.
* **Phân công:** Cả nhóm cùng thực hiện.

---

### 📌 Tuần 8 - 9 (03/12 - 16/12/2026): Video Demo & Nghiệm Thu Đồ Án
* **Mục tiêu:** Quay video demo 5 phút chia đôi màn hình, hoàn thiện slide báo cáo và đóng gói `submit/25730067_25730013.zip`.
* **Công việc triển khai:**
  - [x] Chuẩn bị kịch bản video demo chia đôi màn hình đối chứng FP32 vs INT8 kèm console log.
  - [x] Viết script tự động đóng gói `build_submit_package.py`.
  - [x] Kiểm thử 6 tầng với `verify_final.py`.
* **Phân công:** Thanh & Cẩm phối hợp hoàn thiện.
