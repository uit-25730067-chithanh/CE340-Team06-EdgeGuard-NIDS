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

### 📌 Tuần 3 (29/10 - 04/11/2026): Thuyết Minh Đề Tài Chi Tiết & Chuẩn Hóa Đặc Trưng (Sprint 2 - Phần 1)
* **Mục tiêu:** Nộp bản Thuyết minh đề tài chi tiết theo mẫu của ThS. Phan Đình Duy, hoàn thiện khảo sát dữ liệu (Phase 01) và bắt đầu pipeline trích xuất 15 đặc trưng luồng mạng tối ưu cho thiết bị biên (Phase 02).
* **Công việc triển khai:**
  - [x] Hoàn thiện bản Thuyết minh đề tài chi tiết tại `docs/topic-proposal.md`.
  - [x] Đặc tả 15 đặc trưng luồng mạng tối ưu cho thiết bị biên trong `docs/edge-nids-architecture.md`.
  - [x] Thiết lập kế hoạch 12 Phase tại `plans/edgeguard-nids-full-submit/`.
  - [x] Hoàn thành khảo sát dữ liệu CIC-IDS2017 & gán nhãn cân bằng 2,000 mẫu (Phase 01 - Đã merge PR #2).
  - [x] Xây dựng module trích xuất đặc trưng và chuẩn hóa log1p (Phase 02 - Đã hoàn thành PR #10 & #13).
* **Phân công:** Thanh (Kiến trúc & Thuyết minh) | Cẩm (Khảo sát dữ liệu & Kỹ nghệ đặc trưng).
* **Đánh giá:** Hoàn thành nghiệm thu Phase 00, Phase 01 và Phase 02. Đang tiến hành Phase 03.

---

### 📌 Tuần 4 (05/11 - 11/11/2026): Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32) (Sprint 2 - Phần 2)
* **Mục tiêu:** Huấn luyện mô hình 1D-CNN Baseline FP32 (Phase 03) và xuất mô hình ONNX Runtime CPU.
* **Kế hoạch triển khai dự kiến:**
  - [x] Huấn luyện mô hình cơ sở 1D-CNN đạt Accuracy ≥ 98% trên nhãn PortScan/Benign (PR #17: Accuracy 98.75%, F1 0.9876).
  - [x] Xuất mô hình sang chuẩn ONNX `models/edgeguard_fp32.onnx` (dung lượng 35.66 KB, độ trễ 0.034 ms/luồng).
  - [ ] Hoàn thiện bộ unit test suy luận ONNX tại `tests/test_inference.py`.
* **Phân công:** Cẩm (Huấn luyện & Xuất ONNX) | Thanh (Kiểm thử nạp mô hình & Đánh giá suy luận).

---

### 📌 Tuần 5 (12/11 - 18/11/2026): Lượng Tử Hóa INT8 ONNX Runtime CPU (Sprint 3 - Phần 1)
* **Mục tiêu:** Áp dụng kỹ thuật lượng tử hóa động sau huấn luyện (PTQ) nén mô hình sang INT8 ONNX (Phase 04).
* **Kế hoạch triển khai dự kiến:**
  - [ ] Áp dụng `quantize_dynamic` với kiểu dữ liệu `QUInt8`, kiểm soát suy giảm Accuracy < 1.0%.
  - [ ] Xuất file mô hình tối ưu `models/edgeguard_int8.onnx` (mục tiêu dung lượng < 100 KB).
  - [ ] Kiểm thử suy luận đối chứng FP32 vs INT8 tại `tests/test_quantization.py`.
* **Phân công:** Cẩm (Lượng tử hóa INT8) | Thanh (Kiểm thử suy luận đối chứng).

---

### 📌 Tuần 6 (19/11 - 25/11/2026): Module Bắt Gói Tin Scapy & Ứng Dụng Khay Hệ Thống (Sprint 3 - Phần 2)
* **Mục tiêu:** Module bắt gói tin thời gian thực Scapy (Phase 05 - Đã xong sớm PR #11) và ứng dụng Desktop khay hệ thống (Phase 06).
* **Kế hoạch triển khai dự kiến:**
  - [x] Xây dựng `src/capture/sniffer.py` hỗ trợ bắt gói tin thời gian thực và mô phỏng luồng an toàn (PR #11 - Hoàn thành sớm).
  - [x] Hoàn thiện `src/features/flow_extractor.py` quản lý luồng 5-tuple và trích xuất vector 15 chiều (15-D) (PR #10).
  - [ ] Hoàn thiện `src/ui/tray_app.py` hiển thị trạng thái Xanh (Secure) và Đỏ (Alert).
* **Phân công:** Thanh (Code Sniffer & Desktop UI) | Cẩm (Kiểm thử chức năng phân loại).

---

### 📌 Tuần 6 (19/11 - 25/11/2026): Đo Đạc Thực Nghiệm Đối Chứng & Test Suite 7 Tầng (Sprint 3 - Phần 2)
* **Mục tiêu:** Đo đạc đối chứng định lượng 4 chỉ số (Phase 07) và thiết lập test suite tự động 7 tầng (Phase 08).
* **Kế hoạch triển khai dự kiến:**
  - [ ] Thực hiện đo đạc benchmark thực tế trên CPU (Latency < 2.0ms, RAM ≤ 10MB, CPU < 1.5%).
  - [ ] Lập bảng ma trận đối chứng Baseline FP32 vs Optimized INT8.
  - [x] Viết bộ unit tests tự động với pytest (`draft/edgeguard-app/tests/`) (29/29 tests passed).
  - [x] Xây dựng bộ công cụ kiểm định tự động `verify_final.py` (7/7 tầng passed).
* **Phân công:** Thanh (Đo đạc hiệu năng & Tooling) | Cẩm (Thống kê số liệu & Ma trận đối chứng).

---

### 📌 Tuần 7 - 8 (26/11 - 09/12/2026): Báo Cáo Học Thuật Nghiệm Thu Chuẩn Word UIT (Sprint 4 - Phần 1)
* **Mục tiêu:** Soạn thảo báo cáo học thuật hoàn chỉnh ≥ 20 trang theo quy cách học thuật UIT (Phase 09).
* **Kế hoạch triển khai dự kiến:**
  - [ ] Biên soạn đầy đủ 5 chương nội dung học thuật từ cơ sở lý thuyết đến thực nghiệm.
  - [ ] Trình bày bảng biểu chuẩn Deep Navy, công thức OMML và định dạng Times New Roman 13pt.
* **Phân công:** Cả nhóm cùng thực hiện.

---

### 📌 Tuần 8 - 9 (10/12 - 16/12/2026): Slide Thuyết Trình, Video Demo & Gói Nộp Bài (Sprint 4 - Phần 2)
* **Mục tiêu:** Hoàn thiện Slide PPTX 16:9, video demo 5 phút và đóng gói nghiệm thu `submit/25730067_25730013.zip` (Phase 10 & 11).
* **Kế hoạch triển khai dự kiến:**
  - [ ] Thiết kế slide thuyết trình bảo vệ đề tài tỉ lệ 16:9 chuẩn nhận diện UIT.
  - [ ] Quay video demo 5 phút đối chứng trực quan FP32 vs INT8.
  - [ ] Chạy script `build_submit_package.py` tự động đóng gói 5 thành phần chuẩn (`docs/`, `release/`, `code/`, `demo/`, `SUBMIT.md`) và tính toán SHA256 checksum (không sinh file dummy/stub).
* **Phân công:** Thanh & Cẩm phối hợp hoàn thiện.
