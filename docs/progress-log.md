# NHẬT KÝ TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CE340
## DỰ ÁN: EDGEGUARD NIDS (25730067 - 25730013)

* **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Nhóm sinh viên thực hiện:**
  - **Đặng Chí Thanh (MSSV: 25730067)**: Architecture & Packet Sniffing Lead
  - **Bùi Thị Mỷ Cẩm (MSSV: 25730013)**: Edge AI & Optimization Lead

---

## 📅 BẢNG THEO DÕI TIẾN ĐỘ HÀNG TUẦN (WEEKS 1 - 7 & NGHIỆM THU)

### 📌 Tuần 1 (21/10 - 28/10/2026): Khởi Động Đề Tài, Khảo Sát & Đăng Ký Nhóm
* **Khoảng thời gian:** Thứ Tư 21/10/2026 (Kickoff Buổi 1) đến Thứ Tư 28/10/2026 (Buổi 2 Moodle).
* **Mục tiêu:** Khảo sát ngân hàng 10 đề tài Edge AI On-Device, thống nhất đề tài chính thức EdgeGuard NIDS, lập nhóm 2 thành viên, nộp tóm tắt 100 từ lên Moodle và khởi tạo kho lưu trữ GitHub.
* **Công việc đã hoàn thành:**
  - [x] Khảo sát 10 đề tài Edge AI On-Device (không camera, không cảm biến rời) tại `tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`.
  - [x] Thống nhất đề tài chính thức: **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**.
  - [x] Phân công vai trò nhóm (50% - 50%): Đặng Chí Thanh (System Architecture Lead) & Bùi Thị Mỷ Cẩm (Edge AI & Optimization Lead).
  - [x] Soạn thảo bản tóm tắt đề tài 100 từ nộp Moodle Tuần 2 tại `docs/topic-proposal.md`.
  - [x] Khởi tạo kho mã nguồn GitHub (commit đầu tiên ngày 26/10/2026): `README.md`, `AGENTS.md`, `BRAINSTORM.md`, khung đo độ trễ `scripts/measure_latency.py`, `.gitignore`.
  - [x] Soạn và hoàn thiện Báo cáo tiến độ Tuần 1 tại `docs/academic/3.1-bao-cao-tuan-1.md`.
* **Phân công:** Thanh (Khảo sát, Kiến trúc & Khởi tạo Git) | Cẩm (Khảo sát, Thống nhất đề tài & Kế hoạch dữ liệu).
* **Đánh giá:** Hoàn thành xuất sắc 100% mục tiêu Tuần 1 (Milestone M1 đạt đúng hạn).

---

### 📌 Tuần 2 (29/10 - 04/11/2026): Khung Dự Án 12 Phase, Môi Trường & Tập Dữ Liệu CIC-IDS2017
* **Khoảng thời gian:** Thứ Năm 29/10/2026 đến Thứ Tư 04/11/2026 (Buổi 3 MS Teams).
* **Mục tiêu:** Thiết lập kiến trúc Clean Architecture, kế hoạch 12 Phase, bộ kiểm định tự động CI/CD (Phase 00) và thu thập, làm sạch tập dữ liệu chuẩn CIC-IDS2017 2,000 mẫu (Phase 01).
* **Công việc đã hoàn thành:**
  - [x] Thiết lập cấu trúc 12 Phase tại `plans/edgeguard-nids-full-submit/`, viết `src/config.py`, bộ test môi trường (6 tests), bộ kiểm định 6 tầng `verify_final.py`, script đóng gói `build_submit_package.py` và GitHub Actions CI (PR #1 - Hoàn thành 29/10/2026, nghiệm thu 02/11/2026, Hoàn tất Phase 00).
  - [x] Thu thập tập dữ liệu quốc tế CIC-IDS2017 Friday PortScan từ mirror Hugging Face (286,467 luồng gốc).
  - [x] Lọc và trích xuất 2,000 mẫu cân bằng (1,000 Benign, 1,000 PortScan) với 15 đặc trưng biên, kiểm toán 5/5 tiêu chí passed (0 NaN, 0 Inf, dung lượng 0.16 MB) qua PR #2 (Hoàn thành và nghiệm thu 04/11/2026, Hoàn tất Phase 01).
  - [x] Phát hiện hiện tượng bất thường trong dữ liệu: Toàn bộ mẫu PortScan có `syn_flag_cnt = 0` và `init_bwd_win_byts` có 585 giá trị âm (-1) cần xử lý riêng khi chuẩn hóa.
  - [x] Soạn thảo Báo cáo tiến độ Tuần 2 tại `docs/academic/3.2-bao-cao-tuan-2.md`.
* **Phân công:** Thanh (Lead Phase 00, Tooling CI & PR #1) | Cẩm (Lead Phase 01, Xử lý dữ liệu CIC-IDS2017 & PR #2).
* **Đánh giá:** Hoàn thành xuất sắc 100% mục tiêu Tuần 2 (Milestone M2 đạt đúng hạn ngày 04/11/2026).

---

### 📌 Tuần 3 (05/11 - 11/11/2026): Hồ Sơ Học Thuật, Kỹ Nghệ Đặc Trưng, Sniffer Bắt Gói & Huấn Luyện 1D-CNN
* **Khoảng thời gian:** Thứ Năm 05/11/2026 đến Thứ Tư 11/11/2026 (Buổi 4 Moodle).
* **Mục tiêu:** Hoàn thiện toàn bộ hồ sơ học thuật nộp Google Drive (Đề cương chi tiết, Kế hoạch 7 tuần, Báo cáo Tuần 1-2-3); triển khai module trích xuất 15 đặc trưng và Ablation Study (Phase 02); hoàn thành sớm module bắt gói Scapy (Phase 05); huấn luyện và nghiệm thu mô hình cơ sở 1D-CNN Baseline FP32 (Phase 03).
* **Công việc đã hoàn thành:**
  - [x] Khắc phục cú pháp Mermaid Gantt Chart và chuẩn hóa cổng kiểm định Milestone CI Gate (PR #3 - Hoàn thành 04/11, nghiệm thu 05/11/2026).
  - [x] Thiết lập quy chuẩn báo cáo học thuật, đồng bộ Google Drive và định danh repo Nhóm 6 (PR #4, #5, #6 - Hoàn thành 05-07/11/2026).
  - [x] Soạn thảo Đề cương chi tiết đồ án (7 mục chuẩn UIT) tại `docs/academic/1-de-cuong-chi-tiet.md` (PR #7 - Hoàn thành 07/11/2026).
  - [x] Xây dựng Kế hoạch thực hiện 7 tuần chi tiết đồng bộ bảng tính Excel `docs/academic/2-ke-hoach-thuc-hien.xlsx` (PR #8 - Hoàn thành 07/11/2026).
  - [x] Tích hợp Báo cáo tiến độ Tuần 1 và Tuần 2 vào repo và tải lên Google Drive Nhóm 6 (PR #9 - Hoàn thành 07/11/2026).
  - [x] Xây dựng module trích xuất 15 đặc trưng luồng mạng On-Device và chuẩn hóa `log1p` tại `src/features/flow_extractor.py`, 7/7 tests passed, độ trễ trích xuất ~0.03 ms/luồng (PR #10 - Hoàn thành 08/11/2026, nghiệm thu 10/11/2026).
  - [x] Hoàn thành sớm Phase 05: Module Scapy Raw Socket Sniffer và Ring Buffer không chặn 1,000 gói tại `src/capture/sniffer.py`, 8/8 tests passed, tốc độ bóc tách ~0.02 ms/gói (PR #11 - Hoàn thành sớm 08/11/2026, nghiệm thu 10/11/2026).
  - [x] Rà soát và thay thế toàn bộ tài liệu tham khảo bằng 6 công trình có mã định danh DOI đối chiếu chuẩn IEEE/ScitePress (PR #12 - Hoàn thành 10/11/2026).
  - [x] Thực hiện nghiên cứu Feature Ablation Study (78-D vs 15-D vs 13-D, Random Forest F1 đạt 0.9955) và kiểm thử độ bền cờ TCP Stress Test (PR #13 - Hoàn thành 10/11/2026). Hoàn tất nghiệm thu Phase 02.
  - [x] Đồng bộ tệp Word Đề cương chi tiết `1_de_cuong_chi_tiet.docx` theo layout chuẩn Google Drive (PR #14 - Hoàn thành 10/11/2026).
  - [x] Xử lý triệt để Code-to-Doc Drift trên 45 tệp, chuẩn hóa không gian 15 đặc trưng và nâng cấp `verify_final.py` lên 7 tầng kiểm định (PR #15 - Hoàn thành 10/11/2026).
  - [x] Huấn luyện mạng nơ-ron tích chập 1 chiều (1D-CNN) Baseline FP32: Accuracy đạt **98.75%**, F1-score đạt **0.9876** (vượt chỉ tiêu ≥ 98.0%); xuất mô hình ONNX `edgeguard_fp32.onnx` kích thước **35.66 KB** (nhỏ hơn chỉ tiêu < 100 KB), độ trễ suy luận **0.034 ms/luồng** trên CPU (PR #17 - Hoàn thành 11/11/2026, hoàn thành sớm trước hạn M4 6 ngày).
  - [x] Biên soạn Báo cáo tiến độ Tuần 3 tại PR #16 (nhánh docs/cam-weekly-report-week-03, tệp 3.3-bao-cao-tuan-3.md, hoàn thành 11/11/2026).
  - [x] Điều chỉnh tiến trình 4 Sprint đồng bộ với kế hoạch học thuật 7 tuần (PR #18 - Hoàn thành 11/11/2026).
  - [x] Hoàn thiện bộ kiểm thử suy luận On-Device `tests/test_inference.py` (10/10 tests passed, cấu hình luồng đơn `intra_op=1, inter_op=1, ORT_SEQUENTIAL`, độ trễ đơn luồng `0.0073 ms/flow`, Accuracy `98.75%`, PortScan Recall `99.50%`, F1 `0.9876` trên 400 mẫu holdout độc lập CIC-IDS2017, native ORT RSS delta `~6.33 MB < 10.0 MB`; toàn suite `45/45` tests passed) và nghiệm thu đóng Phase 03 đạt PASSED (PR #19 - Thanh & Cẩm).
* **Phân công:** Thanh (Lead Đề cương, Kế hoạch, Flow Extractor, Scapy Sniffer, CI Drift Sync & Test Suy luận ONNX) | Cẩm (Lead Ablation Study, DOI References, Huấn luyện 1D-CNN Baseline FP32 & Báo cáo Tuần 3).
* **Đánh giá:** Hoàn thành xuất sắc 100% mục tiêu Tuần 3 (Milestone M3 đạt đúng hạn; Phase 00, 01, 02, 03, 05 passed; sẵn sàng kích hoạt Phase 04 lượng tử hóa INT8).

---

### 📌 Tuần 4 (12/11 - 18/11/2026): Nghiệm Thu FP32 & Lượng Tử Hóa INT8 ONNX Runtime CPU
* **Khoảng thời gian:** Thứ Năm 12/11/2026 đến Thứ Tư 18/11/2026 (Buổi 5 MS Teams).
* **Mục tiêu:** Hoàn tất nghiệm thu mô hình 1D-CNN Baseline FP32 (Phase 03 - đã hoàn thành sớm 11/11/2026); triển khai lượng tử hóa động Post-Training Dynamic Quantization (INT8 `QUInt8`) trên ONNX Runtime CPU (Phase 04) và chuẩn bị kiểm thử đối chứng FP32 vs INT8.
* **Kế hoạch triển khai:**
  - [x] Hoàn tất nghiệm thu mô hình `models/edgeguard_fp32.onnx` và kiểm thử suy luận đơn luồng trên CPU (hoàn thành sớm 11/11/2026 - PR #17 & PR #19, Phase 03 PASSED ✅).
  - [x] Cập nhật ngày 13/11/2026: Hợp nhất PR #16, #17, #18, #19; nâng bộ kiểm thử tự động lên 45/45 tests passed 100%; đồng bộ toàn diện cổng thông tin README.md và kích hoạt quy chế Mandatory README Progress Sync Gate trong AGENTS.md.
  - [x] Cập nhật ngày 14/11/2026: chốt đầu vào mô hình 13 đặc trưng (bỏ `syn_flag_cnt`, `ack_flag_cnt` vì cột cờ TCP trong CIC-IDS2017 không khớp cách `FlowExtractor` đếm cờ), huấn luyện lại `models/edgeguard_fp32.onnx` (7,602 tham số, 31.66 KB, Accuracy 98.50%, F1 0.9851, recall 0.99 không đổi khi thay cờ TCP), cập nhật bộ kiểm thử lên 47/47 tests passed (`scripts/compare_feature_sets.py`, `reports/phase03_feature_set_comparison.json`).
  - [x] Rà soát pipeline 14/11/2026: sửa `PacketSniffer` truyền độ dài payload tầng 4 thay cho độ dài gói IP (trước khi sửa recall holdout chỉ còn 0.585, luồng `nmap -sS` P(PortScan) ≈ 0.005) và `FlowExtractor` tính `down_up_ratio` bằng phép chia nguyên như CICFlowMeter; thêm `tests/test_live_pipeline_regression.py`; bộ kiểm thử đạt 52/52; CI cài đủ thư viện dev để chạy toàn bộ test; cập nhật plan Phase 04/06/07 theo rủi ro đã kiểm chứng.
  - [ ] Triển khai script lượng tử hóa động `scripts/quantize_int8.py` áp dụng `quantize_dynamic` kiểu `QUInt8` (Phase 04).
  - [ ] Xuất file mô hình tối ưu `models/edgeguard_int8.onnx` (mục tiêu dung lượng < 100 KB, F1 suy giảm < 1.0%).
  - [ ] Viết test suite kiểm thử suy luận đối chứng FP32 vs INT8 tại `tests/test_quantization.py`.
  - [ ] Soạn thảo Báo cáo tiến độ Tuần 4 và báo cáo tình hình trực tiếp với ThS. Phan Đình Duy tại Buổi 5 MS Teams (18/11/2026).
* **Phân công:** Cẩm (Lead Lượng tử hóa INT8 ONNX, Đo suy giảm F1 & Viết test quantization) | Thanh (Kiểm thử nạp mô hình, Đo RAM/CPU runtime & Báo cáo tiến độ).

---

### 📌 Tuần 5 (19/11 - 25/11/2026): Tích Hợp Pipeline E2E & Ứng Dụng Khay Hệ Thống Desktop
* **Khoảng thời gian:** Thứ Năm 19/11/2026 đến Thứ Tư 25/11/2026 (Buổi 6 Moodle).
* **Mục tiêu:** Tích hợp chuỗi xử lý đầu cuối E2E (PacketSniffer -> Ring Buffer -> Flow Extractor -> ONNX INT8 Engine) và hoàn thiện ứng dụng khay hệ thống Desktop System Tray UI (Phase 06).
* **Kế hoạch triển khai:**
  - [ ] Hoàn thiện `src/ui/tray_app.py` hiển thị icon khay hệ thống: 🟢 Xanh lá (Hệ thống an toàn) và 🔴 Đỏ (Cảnh báo quét cổng).
  - [ ] Tích hợp cơ chế thông báo popup native khi phát hiện đợt quét cổng (PortScan).
  - [ ] Kết nối hoàn chỉnh E2E pipeline: Sniffer thu nhận gói -> FlowExtractor trích xuất 15 chiều -> ONNX INT8 phân loại -> Tray UI phát cảnh báo.
  - [ ] Kiểm thử tích hợp E2E trên luồng dữ liệu giả lập và lưu lượng Wi-Fi thực tế không đặc quyền (Zero-Privilege).
  - [ ] Soạn thảo Báo cáo tiến độ Tuần 5 nộp Google Drive Nhóm 6.
* **Phân công:** Thanh (Lead Desktop Tray UI, Tích hợp E2E & Native Popup) | Cẩm (Kiểm thử chức năng phân loại & Đánh giá độ nhạy luồng).

---

### 📌 Tuần 6 (26/11 - 02/12/2026): Đo Đạc Thực Nghiệm Đối Chứng & Kiểm Định Tự Động 7 Tầng
* **Khoảng thời gian:** Thứ Năm 26/11/2026 đến Thứ Tư 02/12/2026 (Buổi 7 MS Teams).
* **Mục tiêu:** Đo đạc đối chứng định lượng 4 chỉ số cốt lõi (Latency, RAM, CPU, Throughput) giữa FP32 và INT8 (Phase 07); thiết lập kịch bản quét cổng nmap thực tế; hoàn thiện bộ test suite tự động 7 tầng (Phase 08).
* **Kế hoạch triển khai:**
  - [ ] Chạy đo đạc thực nghiệm đối chứng bằng script `scripts/measure_latency.py`:
    1. Độ trễ suy luận trung bình (Mean Latency < 2.0 ms/luồng trên CPU).
    2. Mức tiêu thụ bộ nhớ RAM thường trực (RAM resident ≤ 10.0 MB).
    3. Mức tải vi xử lý (CPU Utilization < 1.5% ở trạng thái nền).
    4. Băng thông thông lượng (Throughput ≥ 500 luồng/giây).
  - [ ] Lập bảng ma trận đối chứng Baseline FP32 vs Optimized INT8 và xuất báo cáo CSV.
  - [ ] Thiết lập kịch bản quét cổng thực tế tại bàn bằng công cụ `nmap` (`nmap -sS`, `nmap -sT`) đo độ nhạy phát hiện on-device.
  - [ ] Chạy bộ kiểm thử tự động pytest (hiện có 52/52 tests đã đạt, bổ sung thêm test Phase 04/06/07) và công cụ kiểm định 7 tầng `verify_final.py` pass 100%.
  - [ ] Soạn thảo Báo cáo tiến độ Tuần 6 nộp Google Drive Nhóm 6.
* **Phân công:** Thanh (Lead Đo đạc hiệu năng CPU/RAM, Script kịch bản nmap & Tooling) | Cẩm (Lead Thống kê ma trận số liệu, Kiểm thử suy luận & Báo cáo benchmark).

---

### 📌 Tuần 7 (03/12 - 08/12/2026): Báo Cáo Học Thuật Word UIT, Slide 16:9 & Đóng Gói Nghiệm Thu
* **Khoảng thời gian:** Thứ Năm 03/12/2026 đến Thứ Ba 08/12/2026 (Hạn chót hoàn tất đồ án nộp Drive).
* **Mục tiêu:** Soạn thảo toàn văn Báo cáo đồ án môn học Word (30 - 70 trang) chuẩn UIT (Phase 09); thiết kế Slide PowerPoint 16:9 và quay Video Demo 5 phút (Phase 10); chạy script đóng gói hồ sơ nghiệm thu chính thức `submit/25730067_25730013.zip` (Phase 11).
* **Kế hoạch triển khai:**
  - [ ] Biên soạn toàn văn Báo cáo học thuật 5 chương (Word .docx ≥ 20 trang) chuẩn định dạng UIT: Phông Times New Roman 13pt, dãn dòng 1.3, bảng biểu Deep Navy, công thức OMML, Black typography (Phase 09).
  - [ ] Thiết kế bộ Slide báo cáo 18-20 trang tỷ lệ 16:9 chuẩn nhận diện UIT bằng công cụ `uit:powerpoint-slides` (Phase 10).
  - [ ] Thu âm và dựng Video Demo thời lượng 5 phút chia đôi màn hình: Máy tấn công chạy `nmap` và máy nạn nhân hiển thị popup cảnh báo tức thời.
  - [ ] Chạy script `build_submit_package.py` tự động đóng gói 5 thành phần chuẩn (`docs/`, `release/`, `code/`, `demo/`, `SUBMIT.md`) và tính toán SHA256 checksum, đảm bảo dung lượng < 50MB (Phase 11).
  - [ ] Nộp toàn bộ sản phẩm lên Google Drive Nhóm 6 **trước ngày 08/12/2026**.
* **Phân công:** Thanh (Lead Báo cáo Word kỹ thuật, Video Demo & Script đóng gói) | Cẩm (Lead Báo cáo Word mô hình/dữ liệu, Slide 16:9 & Kiểm toán hồ sơ).

---

### 📌 Nghiệm Thu & Báo Cáo Trước Lớp (09/12 - 16/12/2026)
* **Khoảng thời gian:** Thứ Tư 09/12/2026 đến Thứ Tư 16/12/2026.
* **Mục tiêu:** Thuyết trình bảo vệ đồ án trước lớp theo lịch phân công của GVHD ThS. Phan Đình Duy (Đợt 1 ngày 09/12 hoặc Đợt 2 ngày 16/12); demo trực tiếp phát hiện xâm nhập On-Device; tiếp thu phản biện và hoàn tất nghiệm thu môn học.
* **Kế hoạch triển khai:**
  - [ ] Báo cáo đồ án đợt 1 trước lớp (Buổi 8 MS Teams - 09/12/2026).
  - [ ] Tiếp thu góp ý chuyên môn từ ThS. Phan Đình Duy và hoàn thiện hiệu chỉnh (nếu có).
  - [ ] Báo cáo đồ án đợt 2 / Nghiệm thu chính thức (Buổi 9 MS Teams - 16/12/2026).
* **Phân công:** Cả hai thành viên cùng tham gia thuyết trình, demo sản phẩm và trả lời chất vấn phản biện.
