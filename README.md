# EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

<p align="center">
  <img src="./docs/cover.png" alt="EdgeGuard NIDS Cover Banner" width="100%" style="border-radius: 8px;" />
</p>

<p align="center">
  <a href="https://www.uit.edu.vn/"><img src="https://img.shields.io/badge/UIT-CE340-blue.svg" alt="UIT CE340" /></a>
  <a href="https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS"><img src="https://img.shields.io/badge/GitHub-CE340--Team06--EdgeGuard--NIDS-181717.svg?logo=github" alt="GitHub Repo" /></a>
  <img src="https://img.shields.io/badge/Semester-HK5%20(2026--2027)-green.svg" alt="Semester" />
  <img src="https://img.shields.io/badge/Instructor-ThS.%20Phan%20%C4%90%C3%ACnh%20Duy-orange.svg" alt="Instructor" />
  <img src="https://img.shields.io/badge/Team-Thanh%20%26%20C%E1%BA%A9m-purple.svg" alt="Team" />
  <img src="https://img.shields.io/badge/Edge%20AI-ONNX%20INT8-success.svg" alt="Edge AI" />
  <img src="https://img.shields.io/badge/Tests-273%20passed%2C%202%20skipped%2C%201%20xfailed-brightgreen.svg" alt="Tests" />
  <img src="https://img.shields.io/badge/Phases-9%2F12%20Passed%20(Phase%2009%20Done)-blue.svg" alt="Phases" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey.svg" alt="License" /></a>
</p>

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Đề tài chính thức:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**  
> **Sinh viên thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`) (Nhóm 6 - CE340.G12.LT.TTNT)  

## 👥 Bảng Phân Công Thành Viên Nhóm (Team Allocation - Nhóm 6)

| STT | Họ và Tên | MSSV | Email UIT | Vai trò chính trong dự án | Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Architecture & Packet Sniffing Lead**: Thiết kế kiến trúc hệ thống, module bắt gói tin Scapy, ứng dụng Desktop khay hệ thống, tooling đo đạc & packaging | **50%** |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Edge AI & Optimization Lead**: Xử lý dữ liệu CIC-IDS2017, huấn luyện mô hình 1D-CNN, lượng tử hóa sau huấn luyện INT8, đánh giá suy giảm độ chính xác | **50%** |

## 🎯 Tổng Quan Dự Án & Tài Liệu Cốt Lõi (SSOT Documents)

Mọi đặc tả kỹ thuật, kế hoạch và giao kèo thiết kế được quản lý tập trung theo nguyên tắc Nguồn chân lý duy nhất (Single Source of Truth - "Point, do not paraphrase"):

* 📄 **Bản đề xuất đề tài:** [`docs/topic-proposal.md`](./docs/topic-proposal.md) - Thuyết minh chi tiết nộp Moodle Tuần 2-3 (ThS. Phan Đình Duy duyệt).
* 🏗️ **Kiến trúc hệ thống & Benchmark SSOT:** [`docs/edge-nids-architecture.md`](./docs/edge-nids-architecture.md) - Chi tiết kỹ thuật Scapy Sniffer, 15 đặc trưng mạng chuẩn hóa log1p, lượng tử hóa INT8 ONNX và [Ma trận đối chứng thực nghiệm (Empirical Benchmark Matrix)](./docs/edge-nids-architecture.md#3-tiêu-chuẩn-đối-chứng-thực-nghiệm).
* 🤝 **Giao kèo đầu ra & Ràng buộc thiết kế:** [`BRAINSTORM.md`](./BRAINSTORM.md) - Ràng buộc 100% On-Device CPU, Zero-Cloud, kịch bản thực nghiệm 0 VNĐ.
* 📅 **Nhật ký tiến độ nhóm:** [`docs/progress-log.md`](./docs/progress-log.md) - Biên bản họp hàng tuần và tiến trình thực thi 4 Sprint.

## 🗺️ Kế Hoạch & Tiến Độ 12 Phase (Plans & Progress)

Dự án được phân chia thành 12 phase nghiêm ngặt trải qua 4 Sprint:
* 📋 **Bản đồ lộ trình tổng thể:** [`plans/plan.md`](./plans/plan.md)
* 📝 **Kế hoạch chi tiết 12 phase:** [`plans/edgeguard-nids-full-submit/plan.md`](./plans/edgeguard-nids-full-submit/plan.md)
* 📅 **Tiến độ hiện tại (Ngày 10/12/2026):** Phase 00 - 06, 08, 09 (Hoàn tất & Nghiệm thu ✅) | Phase 07 (In-Progress ⏳ - Live CPU 2.35% một lõi chưa đạt < 1.5% SLA) | Phase 09 (đã hoàn thiện [`4-bao-cao-do-an.md`](./docs/academic/4-bao-cao-do-an.md) theo dặn dò Buổi 7 kèm Mục 1.5 và biên dịch [`CE340_Bao_cao_do_an.docx`](./docs/CE340_Bao_cao_do_an.docx) từ biểu mẫu cập nhật bằng `scripts/generate_report_docx.py`) | Phase 10 (hoàn thiện bộ slide 18 trang & kịch bản 10:21 đã bảo vệ đợt 1 ngày 09/12 tại [`draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`](./draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx), link Video 2K [`demo/Link_video_demo.txt`](./demo/Link_video_demo.txt)) | Phase 11 (đóng gói ZIP chuẩn bị nộp 🔲) | PR #1 - #54 (trừ PR #31)
* ⚡ **Phase 07 Empirical Benchmark & Stress Profiling:** Hạ tầng `BenchmarkHarness` đo đạc 1,000 runs xen kẽ (Interleaved A/B) xác nhận: Raw Latency FP32 mean 10.96 µs vs INT8 mean 20.37 µs; P95 FP32 14.09 µs vs INT8 25.71 µs (< 2,000 µs SLA nhúng); Pipeline Throughput FP32 42,123.0 fps vs INT8 36,390.1 fps; Dynamic RAM delta FP32 6.12 MB vs INT8 6.50 MB (<= 10.0 MB SLA; trên Linux CI test RSS vượt 10 MB ở 5 lần chạy từ 24/11 đến 11/12/2026, 10.54 - 10.68 MB, sát ngưỡng), tích hợp mục OOD Defense trong `BenchmarkReporter`. Động cơ chịu tải dồn dập `StressProfiler` (10,000 pkts/s target, 7,329.0 pkts/s thực đạt): mẫu CPU idle 0.00% (tiến trình benchmark đang ngủ 0.2 s, không phải vòng bắt gói), peak stress 5.80% (<= 25.0%), drop-oldest 62.54% không sập, RAM delta 0.08 MB, xuất JSON chuẩn RFC 8259.
* 🎯 **Phase 07 Đánh giá mở rộng (phân hệ Edge AI):** `scripts/evaluate_extended.py` đánh giá trên 108,611 luồng CIC chưa dùng kèm khoảng tin cậy Wilson 95% (`reports/phase07_extended_evaluation.json`, mục 6 của `empirical_benchmark_report.md`): ở luật argmax như Phase 04, tỷ lệ báo nhầm 1D-CNN FP32 1.03% [0.97, 1.10], cây quyết định sâu 3 3.45% [3.34, 3.56], ngưỡng `fwd_pkt_len_mean <= 5.25` 10.05%; precision của 1D-CNN chỉ 0.45 do lớp lệch khoảng 117:1. Trên holdout 400 mẫu, 1D-CNN 98.50% và cây 97.75% có khoảng tin cậy chồng lấn. Ở ngưỡng triển khai 0.70 của `InferenceEngine`, báo nhầm giảm còn 0.85% nhưng INT8 bỏ sót 20/922 luồng PortScan so với 13 của FP32 (McNemar p = 0.27, chưa có ý nghĩa thống kê). Thí nghiệm bổ sung tăng cường RTT (`scripts/rtt_augmentation_experiment.py`, `reports/rtt_augmentation_experiment.json`, không đổi mô hình triển khai, 5 seed huấn luyện FP32 trong bộ nhớ): tăng cường nhẹ (1 bản sao, RTT tới 15 ms) đạt báo nhầm TB 1.24% (gốc 1.11%), 4/5 seed phát hiện dò cổng đóng tới 30 ms; tăng cường mạnh (3 bản sao, tới 40 ms) đẩy báo nhầm lên 1.77%. Đo mức xả pin trên máy 1 (`scripts/measure_battery_drain.py`, `reports/phase07_battery_drain.json`; 4 lượt 44 phút xen kẽ không chạy và có chạy `main.py --cli --simulate --mode int8`, rút sạc, máy rảnh): EdgeGuard tốn thêm 94 - 388 mW (1.2 - 4.7%) trên nền khoảng 8.3 W tùy cách tính (trung vị, theo dung lượng pin, trung bình công suất xả), lượt có EdgeGuard xả nhiều hơn ở 2/2 cặp lượt theo cả 3 cách. Notebook `05_latency_memory_benchmark.ipynb` đo độ trễ 5 đợt x 2,000 lượt (INT8/FP32 khoảng 1.7 lần ở trung vị) và RSS tăng thêm (FP32 khoảng 5.6 MB, INT8 khoảng 5.9 đến 6.0 MB qua các lần chạy), biểu đồ 300 DPI tại `reports/figures/`. Tiêu chí CPU đo trên chính ứng dụng (`scripts/measure_live_cpu.py`, `main.py --cli --simulate --mode int8`, 78.1 gói/s, khoảng 38 luồng/s được phân loại, 60 s, Windows 11): trung bình 2.35% một lõi, **không đạt** ngưỡng < 1.5% nếu tính theo một lõi; tính trên toàn máy 0.20%. CPU tăng theo số luồng được phân loại mỗi giây (khoảng 0.6 ms mỗi luồng); số 1.25% trước đây đo khi bộ mô phỏng dùng lại 20 luồng không bao giờ kết thúc nên phần lớn lưu lượng không được phân loại (`reports/phase07_live_cpu.json`).
* 🧮 **Phase 04 INT8 Quantization & Export:** Mô hình lượng tử hóa động (`dynamic_quint8`) `edgeguard_int8.onnx` (15.61 KB, trọng số 7,868 B, nén 3.86x trọng số và giảm 50.69% dung lượng tệp so với FP32 31.66 KB), holdout accuracy 98.50% (F1 0.9851), trên 108,611 luồng CIC mở rộng đạt đồng thuận nhãn 99.97% với FP32.
* 🛡️ **Phase 06 Tray Guard:** Ứng dụng khay hệ thống PySide6 Desktop GUI (`src/ui/gui/`), cửa sổ Pop-up 340x460px với Radar sóng tỏa động, cửa sổ Cài Đặt `SettingsWindow` 720x540px (min 580x480px), cửa sổ Forensic Log 820x500px hiển thị 15 đặc trưng & xuất CSV, `FirewallBlocker` bảo vệ Gateway/DNS, vector SVG, 3 trạng thái an ninh (`SECURE`, `MONITORING`, `ALERT`) + Paused, 15 ảnh chụp thật tiếng Anh tại [`docs/screenshots/README.md`](./docs/screenshots/README.md), đáp ứng SLA RAM <= 10.0 MB delta & phản hồi cảnh báo < 50 ms.
* 🩹 **Sửa chuẩn hóa (16/11/2026):** `FlowExtractor.normalize_vector` kẹp sàn < -1 về `NEGATIVE_FLOOR = -1.0` tại chỗ bằng `np.maximum(arr, NEGATIVE_FLOOR, out=arr)` (10 luồng CIC lỗi từng có giá trị tới -1.93e8; train/holdout không có giá trị < -1).
<<<<<<< HEAD
* 📊 **Hiện trạng dữ liệu & kiểm thử:** Đã nghiệm thu 9/12 phase (Phase 00 - 06, 08, 09 đã passed; Phase 07 đang In-Progress tối ưu Live CPU < 1.5% một lõi; Phase 10 đã bảo vệ đợt 1 ngày 09/12, Phase 11 chuẩn bị đóng gói nộp; PR #1 - #54, trừ PR #31). Bộ kiểm thử tự động trên Python 3.12 có **276 test items (273 passed, 2 skipped, 1 xfailed)** qua 32 module (gồm 3 tests kiểm định slide PPTX tại `test_slides_pptx.py` và 3 tests kiểm định báo cáo Word tại `test_report_docx.py`). Số test skipped tùy môi trường: con số 273 passed, 2 skipped là của Unix; trên Windows 11 (Python 3.12.10) đo 07/12/2026 trước khi thêm 3 test Word là 269 passed, 3 skipped, 1 xfailed (2 test chỉ chạy trên Unix và 1 test SIGINT GUI bị bỏ qua theo PR #49); khi thiếu CSV CIC-IDS2017 gốc có thêm 2 test cần tập mở rộng. Công cụ `verify_final.py` đạt 7/7 tầng PASSED.
=======
* 📊 **Hiện trạng dữ liệu & kiểm thử:** Đã nghiệm thu 8/12 phase (Phase 00 - 06, 08 đã passed; Phase 07 đang In-Progress tối ưu Live CPU < 1.5% một lõi; Phase 09, 10 đang thực hiện, Phase 11 kế hoạch; PR #1 - #52, #54, #55, trừ PR #31). Bộ kiểm thử tự động trên Python 3.12 có **276 test items (273 passed, 2 skipped, 1 xfailed)** qua 32 module (gồm 3 tests kiểm định slide PPTX tại `test_slides_pptx.py` và 3 tests trình sinh báo cáo tuần tại `test_weekly_docx.py` kiểm định Tuần 1 - 7 kèm XML căn giữa ô và chống vỡ trang). Số test skipped tùy môi trường: con số 273 passed, 2 skipped là của Unix; trên Windows 11 (Python 3.12.10) đo 09/12/2026 trên nhánh chính là 269 passed, 3 skipped, 1 xfailed (2 test chỉ chạy trên Unix và 1 test SIGINT GUI bị bỏ qua theo PR #49); khi thiếu CSV CIC-IDS2017 gốc có thêm 2 test cần tập mở rộng. Công cụ `verify_final.py` đạt 7/7 tầng PASSED trên CI (Ubuntu) và trên Windows.
>>>>>>> origin/main

```mermaid
gantt
    title LỘ TRÌNH 12 PHASE ĐỒ ÁN CE340 (EDGEGUARD NIDS)
    dateFormat  YYYY-MM-DD
    section Sprint 1: Setup & Data
    Phase 00 - Environment & Baseline Setup               :done, p0, 2026-10-21, 2026-10-28
    Phase 01 - Dataset Acquisition & Profiling            :done, p1, 2026-10-29, 2026-11-04
    section Sprint 2: Feature & Baseline Model
    Phase 02 - Feature Engineering & Pipeline             :done, p2, 2026-11-05, 2026-11-11
    Phase 03 - Baseline Model Training (FP32)             :done, p3, 2026-11-08, 2026-11-14
    section Sprint 3: INT8 & Live Capture
    Phase 04 - INT8 Quantization & ONNX Export            :done, p4, 2026-11-15, 2026-11-16
    Phase 05 - Scapy Sniffer & Engine (Hoàn thành sớm)    :done, p5, 2026-11-08, 2026-11-10
    Phase 06 - Desktop System Tray App (Merged PR #25-28) :done, p6, 2026-11-18, 2026-11-20
    Network Resilience & BPF Hardening (Phase 05 PR #29)  :done, p5h, 2026-11-21, 2026-11-23
    section Sprint 4: Verification & Report
    Phase 07 - Empirical Benchmarking & Profiling (PR #30):active, p7, 2026-11-24, 2026-12-08
    Phase 08 - Test Suite & 7-Layer Verification          :done, p8, 2026-11-24, 2026-11-25
    Phase 09 - Academic Report (Word UIT)                 :done, p9, 2026-12-01, 2026-12-09
    Phase 10 - Presentation Slides & Demo Video           :active, p10, 2026-11-24, 2026-12-09
    Phase 11 - Final Packaging & Submission Audit         :p11, 2026-11-24, 2026-12-09
```

### 📌 Tóm Tắt Các Mốc Pull Request Gần Đây (Recent PRs)

| PR | Tiêu đề & Nội dung trọng tâm | Trạng thái | Đóng góp kỹ thuật chính |
| :---: | :--- | :---: | :--- |
| **#55** | Update Weekly Report Generator for Media Support and Synchronize Weekly Schedules | `Merged` ✅ | Mở rộng `generate_weekly_docx.py` / `weekly_docx_lib.py` hỗ trợ chèn ảnh (`inline_shapes`), bảng tỷ lệ cố định `w:tblLayout="fixed"`, căn giữa dọc `w:vAlign="center"` và giữ khối `keep_with_next` cùng 3 tests `test_weekly_docx.py` (Tuần 1 - 7); bảo toàn đề cương gốc `05/11/2026`, bổ sung bảng/biểu đồ minh họa kèm ghi chú cập nhật `10/12/2026` cho Tuần `3.1..3.6`, đồng bộ hạn nộp thứ Bảy tuần sau (`phase-02`), tiến độ `2-ke-hoach-thuc-hien.md`/`.xlsx`, nâng cấp Tuần 7 và đăng ký `SIGINT` sớm ở `main.py` (`verify_final.py` `7/7` tầng). |
| **#54** | Add Week 7 Progress Report | `Merged` ✅ | Báo cáo tiến độ Tuần 7 (`docs/academic/3.7-bao-cao-tuan-7.md` và bản `.docx` theo mẫu UIT, 5 trang): kiểm thử `nmap` thật qua Wi-Fi và chặn IP bằng tường lửa thật, đo xả pin, bản nháp báo cáo đồ án Markdown, slide và video demo, kiểm định trên Windows; đối chiếu kế hoạch Tuần 7. |
| **#53** | Compile Final Academic Report Word Document From Updated Buoi 7 Template | `Open` 🟡 | Thanh & Cẩm đồng tác giả và phản biện chéo: cập nhật biểu mẫu Buổi 7 (`KHOA KHOA HỌC MÁY TÍNH`, chèn logo UIT trên 2 bìa kèm `CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO`, khớp 10 sections không có `LỜI CẢM ƠN`), bổ sung Mục 1.5 đóng góp 50%-50%, Bảng 3.3 đặc tả 15 đặc trưng và Phụ lục A, đối chiếu cooldown `15 s` + `912/902` + `276` tests + bổ sung số đo CPU Máy 1 (`2,35%` vs `2,35%`), CPU Máy 2 (`0,97%` vs `1,56%`), Energy Impact Máy 2 (`10,06` vs `11,24`) & Wi-Fi RTT (`median 5,00 ms`), đánh số lại 15 nguồn IEEE chuẩn thứ tự xuất hiện (`[1]..[15]`) dạng số mũ nhảy link (`ref_n`), bổ sung hệ thống footnote chân trang tự động theo từng `[n]` (`22` footnote trong `word/footnotes.xml`), đổi header bảng xám đậm trung tính `#CCCCCC` chữ đen, sửa khoảng cách đánh số `Heading1..4` (`w:suff=space`), thu gọn giãn dòng danh sách, dọn văn phong và biên dịch `docs/CE340_Bao_cao_do_an.docx` kèm 3 tests `test_report_docx.py` (**273 passed, 2 skipped, 1 xfailed**). |
| **#52** | Refine All 18 Defense Slides With Slidesgo Emerald Frames, Single-Card Shadows, and Checkpoints | `Merged` ✅ | Đại tu 18 slide theo khung Slidesgo màu ứng dụng (`#10B981`, `#18181B`, `#F5F6F7`), thẻ đơn bóng đổ mềm `<a:outerShdw>`, phông `Aptos`, 4 hoạt cảnh vector nền trong suốt, nội dung checkpoint ngắn gọn, sửa kẹt phím `Back` & thay video nhúng lỗi bằng lộ trình demo 5 bước + link 2K, viết lại kịch bản `10:21` tại `script.md`. |
| **#51** | Clarify Holdout vs Extended Accuracy and False Alert Wording in Slides 07 and 09 | `Merged` ✅ | Tách rõ accuracy holdout (`98,50%` trên `400` mẫu) với recall mở rộng (`98,70%`) và báo nhầm (`1,03%` trên `107.689` luồng) ở Slide 09; làm rõ phép đo `60/70` vs `0/35` ở Slide 07 và đồng bộ RAM `16 GB`. |
| **#50** | Embed the Demo Video in Slide 12 and Ground Slide Figures in Source Files | `Merged` ✅ | Slide 12 hỗ trợ nhúng video demo 2:01 (`*.mp4` không commit; khi trình chiếu trực tiếp trên máy dùng bản gốc 2K 60 fps không nén, không có tệp cục bộ thì dùng ảnh kèm link), bỏ số RTT router không có tệp nguồn, ghi cách đếm 137 luồng, số test Unix và Windows ở Slide 18, chữ Slide 1 và chú thích dễ đọc hơn; thời lượng trình bày khoảng 10:51 |
| **#48** | Build 10-Minute UIT Defense Slide Deck, Spoken Script, and Real UI Showcase | `Merged` ✅ | Kế hoạch 5 phase (`plans/20261204-presentation-slides-architecture/`), kịch bản SSOT `docs/academic/5-slide-bao-cao.md` & `draft/edgeguard-app/slides/script.md`, bộ sinh `python-pptx` xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (15 slide chính 10p + 3 phụ lục Q&A, transition + animation OOXML, poster & link Video Demo gần cuối), 3 tests `test_slides_pptx.py` (**270 passed, 2 skipped, 1 xfailed**). |
| **#49** | Skip SIGINT GUI Test on Windows and Report Windows Test Result | `Merged` ✅ | Bỏ qua `test_gui_exits_cleanly_on_sigint` trên Windows (`Popen.send_signal` không hỗ trợ SIGINT) để `verify_final.py` đạt 7/7 trên Windows; ghi kết quả Windows (266 đạt, 3 bỏ qua, 1 xfail) ở mục 4.3.6 báo cáo |
| **#44** | Preserve Explicit Network Interface Flag and Extend Block Button Hold Window | `Merged` ✅ | Sửa `--interface` mặc định thành `None`, giữ nút `Block IP Now` 30s, sửa treo `Blocking...` bằng Qt `Signal`, sửa bố cục dọc `ThreatBanner`, xử lý `SIGINT` thoát GUI sạch, thêm tab `IP Đã Chặn` (`BlockedIpsView`), **267 passed, 2 skipped, 1 xfailed**. |
| **#46** | Measure Battery Drain With and Without EdgeGuard on Machine 1 | `Merged` ✅ | Đo mức xả pin máy 1, 4 lượt 44 phút xen kẽ (`scripts/measure_battery_drain.py`, `reports/phase07_battery_drain.json`): EdgeGuard tốn thêm 94 - 388 mW (1.2 - 4.7%) trên nền khoảng 8.3 W tùy cách tính, cao hơn ở 2/2 cặp lượt; 6 unit tests mới (**256 passed, 2 skipped, 1 xfailed**). |
| **#45** | Fill Progress Log Gaps for PR 34 and PR 35 and Remove Unsourced CPU Figure | `Merged` ✅ | Bổ sung mục nhật ký cho PR #34, #35; bỏ số CPU "đo lại 2,29%" không có tệp nguồn ở báo cáo tuần 6 và kế hoạch Phase 07; ghi test RSS vượt 10 MB ở 2/59 lần chạy CI Linux; sửa sprint Phase 07, 08. |
| **#43** | Draft the Final Report in Markdown With Figures From Measured Data | `Merged` ✅ | Bản nháp đầy đủ 5 chương báo cáo đồ án (`docs/academic/4-bao-cao-do-an.md`), 3 sơ đồ Graphviz và 4 biểu đồ 300 DPI từ số liệu JSON thực nghiệm (`make_report_diagrams.py`, `make_report_figures.py`), cập nhật **15 ảnh** chụp thực nghiệm (`docs/screenshots/README.md`), bản nháp demo (`demo/Link_video_demo.txt`) & kiểm định **267 passed, 2 skipped, 1 xfailed**. |
| **#41** | Plan the Final Report and Slides Around Embedded Constraints | `Merged` ✅ | Lập kế hoạch chi tiết báo cáo Word 30 - 70 trang (`docs/CE340_Bao_cao_do_an.docx`) và slide 16:9 (`docs/CE340_Slide_bao_cao.pptx`, khoảng 13 - 15 slide sau khi chốt 10 phút báo cáo ngày 02/12) xoay quanh luận điểm laptop là thiết bị biên (7.602 tham số, 30,4 KB FP32 thô / 31,66 KB ONNX, 7,9 KB INT8, đồ thị 33 nút), lịch 02/12 - 08/12. |
| **#39** | Add Week 6 Progress Report | `Merged` ✅ | Báo cáo tiến độ Tuần 6 (`docs/academic/3.6-bao-cao-tuan-6.md` và bản `.docx` theo mẫu UIT): kiểm thử luồng phân loại đầu cuối và sửa thời điểm phân loại, đánh giá mở rộng kèm khoảng tin cậy Wilson, đo CPU trên chính ứng dụng (Phase 07 còn tiêu chí CPU một lõi), thí nghiệm tăng cường RTT, kiểm định 7 tầng trên Windows; công cụ sinh `.docx` nhận nhãn `Tên đồ án:`. |
| **#40** | Analyze RTT Augmentation Trade-off Without Changing the Deployed Model | `Merged` ✅ | Thí nghiệm bổ sung huấn luyện lại 1D-CNN FP32 trong bộ nhớ có tăng cường RTT cho luồng PortScan ngắn, 3 cấu hình x 5 seed (`scripts/rtt_augmentation_experiment.py`, `reports/rtt_augmentation_experiment.json`): tăng cường nhẹ báo nhầm TB 1.24% (gốc 1.11%), 4/5 seed phát hiện dò cổng đóng tới 30 ms; không thay mô hình trong `models/`; 4 unit tests mới (**250 passed, 2 skipped, 1 xfailed**). |
| **#38** | Classify Flows at Connection End and Ignore Outbound Traffic for Alerts | `Merged` ✅ | Phân loại luồng khi kết nối đóng (`FIN`/`RST`) hoặc hết hạn timeout, lọc lưu lượng outbound khỏi cảnh báo (`protected_ips`), sửa bộ mô phỏng gửi `FIN`, 0/35 cảnh báo nhầm, đo lại Live CPU (2.35% một lõi), tách cờ TCP dạng chuỗi (`URG` không còn khớp nhầm `RST`), bảng Forensic hiển thị luồng outbound là ngoại lệ, **246 passed, 2 skipped, 1 xfailed**. |
| **#37** | Ground Benchmark Report in Measurements and Close Phases 07 and 08 | `Merged` ✅ | Đối chiếu từng số của `empirical_benchmark_report.md` với JSON (bỏ dòng RSS viết cứng, sửa nhãn độ trễ về < 2.0 ms và dấu chênh lệch RAM), đo CPU trên chính ứng dụng bằng `scripts/measure_live_cpu.py`, kiểm thử luồng phân loại đầu cuối qua `TrayApp` thật, sửa `verify_final.py` đọc UTF-8 trên Windows (**225 passed, 2 skipped, 2 xfailed**). |
| **#42** | Add Executed Notebooks for Feature Selection and 1D-CNN Training | `Merged` ✅ | Notebook 02 và 03 đã thực thi, kiểm chứng lại kết quả Phase 02 và Phase 03 bằng chính hàm của script, bảng chi phí phần cứng theo số chiều đầu vào, 3 biểu đồ báo cáo tại `reports/figures/` (**206 passed, 2 skipped**). |
| **#36** | Evaluate Models on Extended CIC Set with Wilson Intervals and Simple Baselines | `Merged` ✅ | Đánh giá 1D-CNN FP32/INT8 và 2 mốc so sánh trên 108,611 luồng CIC mở rộng kèm khoảng tin cậy Wilson 95% và kiểm định McNemar, Notebook 05 đo độ trễ/RSS 5 x 2,000 lượt, biểu đồ 300 DPI, 24 unit tests mới (**206 passed, 2 skipped**). |
| **#34** | Add Week 5 Progress Report | `Merged` ✅ | Báo cáo tiến độ Tuần 5 (`docs/academic/3.5-bao-cao-tuan-5.md`) và bản `.docx` theo mẫu UIT (`docs/weekly-reports/3.5-bao-cao-tuan-5.docx`). |
| **#35** | Sync SSOT Markdown Documentation and Fix Windows Test Portability | `Merged` ✅ | Đồng bộ `README.md` và `docs/progress-log.md` sau PR #33, đánh dấu bỏ qua trên Windows 2 test chỉ chạy được trên Unix (`bash`, module `pwd`). |
| **#33** | Execute Final Software Quality Gate, Full 7-Layer Verification, and Release Candidate Build | `Merged` ✅ | Chốt chặn kiểm định phân hệ phần mềm của Thanh: nâng cấp `verify_final.py` 7 tầng chặt chẽ hơn, cách ly `conftest.py` & `notification.py` không `ResourceWarning`, build & mount test thành công `EdgeGuard-macOS-v1.0.0-rc1.dmg` (52.97 MB), gom báo cáo tuần thật trong `build_submit_package.py`, tái đo 1,000 runs benchmark & bảo đảm toàn vẹn chất lượng phần mềm (**183 passed, 1 skipped**; 150 Thanh / 34 Cẩm). |
| **#32** | Establish Automated Attack Replay Engine and Cafe Traffic Simulation for 1080p Demo | `Merged` ✅ | Xây dựng bộ điều phối kịch bản diễn tập 4 phân cảnh (`run_demo_recording_scenario.py`), giả lập lưu lượng Wi-Fi Cafe chân thực (`simulate_cafe_traffic.py`), mở rộng UDP 49152, hướng dẫn quay video 1080p 60fps và kịch bản 5 phút, giải quyết toàn bộ góp ý CI review, 170/170 tests pass. |
| **#30** | Implement High-Load Stress Profiling, Latency Percentiles, and Benchmark Matrix Synthesis | `Merged` ✅ | Nâng cấp đo đạc phân vị xen kẽ (12.39 us), kiểm thử dồn dập 10,000 pkts/s (CPU 2.50%, RAM delta 0.06 MB), mô phỏng Concurrent Producer-Consumer chứng minh drop-oldest, xuất JSON RFC 8259, 155/155 tests pass. |
| **#29** | Implement Dynamic Interface Watcher, Socket Hardening, and Non-Root BPF Helper | `Merged` ✅ | Thiết kế `DynamicInterfaceWatcher`, gia cố `PacketSniffer` chống carrier loss không deadlock, script cấp quyền BPF macOS, 146/146 tests pass. |
| **#28** | Implement Warp-Style Desktop GUI, Zero-Privilege Sniffer, Persistent Settings, and Bilingual Localization | `Merged` ✅ | Hiện thực hóa giao diện WARP GUI, cài đặt đa ngôn ngữ Anh-Việt, zero-privilege fallback, 133/133 tests pass. |
| **#27** | Implement Multi-Platform Standalone Packaging and Automated GitHub Actions Release Pipeline | `Merged` ✅ | Đóng gói tự động đa nền tảng macOS (.dmg) và Windows (.exe), GitHub Actions CI/CD release workflow. |
| **#25** | Implement Desktop System Tray Guard and Real-Time NIDS Pipeline | `Merged` ✅ | Hiện thực hóa ứng dụng khay hệ thống PySide6 Desktop GUI, tích hợp toàn bộ pipeline thời gian thực, máy trạng thái 3 cấp, bộ lọc debounce và module tường lửa, 118/118 tests pass. |
| **#26** | Implement Single-Thread ONNX CPU Inference Engine and Empirical Benchmark Harness | `Merged` ✅ | Đóng gói `InferenceEngine` ONNX CPU tuần tự luồng đơn, xây dựng `BenchmarkHarness` đối chứng A/B 1,000 runs, xuất JSON chuẩn RFC 8259, 87/87 tests pass. |
| **#24** | Add PR 23 Entry to Progress Log and Sync Expected PR Count | `Merged` ✅ | Bổ sung entry PR #23 vào nhật ký tiến độ học thuật và đồng bộ script kiểm định tự động `verify_progress_log.py` lên mốc 23 PRs. |
| **#23** | Quantize Baseline to Dynamic INT8 and Fix Negative Feature Normalization | `Merged` ✅ | Lượng tử hóa mô hình sang INT8 dynamic ONNX (`edgeguard_int8.onnx`, 15.61 KB, giảm 50.69% ROM), sửa chuẩn hóa số âm, nghiệm thu Phase 04. |
| **#22** | Standardize Progress Log Schema and Implement Dedicated Verification Suite | `Merged` ✅ | Chuyển đổi toàn diện nhật ký tiến độ sang mô hình Event Log đảo ngược thời gian và xây dựng script kiểm định `verify_progress_log.py`. |
| **#21** | Retrain Baseline on 13 Features, Fix Live Feature Skew, and Add Week 4 Report | `Merged` ✅ | Huấn luyện lại mô hình 1D-CNN trên 13 đặc trưng cốt lõi (loại bỏ cờ TCP chống giả mạo), bổ sung báo cáo tuần 4. |
| **#20** | Update Sprint Progress, Sync Live Test Baseline, and Enforce README Sync Gate | `Merged` ✅ | Đồng bộ tiến độ Sprint, chuẩn hóa baseline kiểm thử thực nghiệm và thiết lập quy chế đồng bộ README. |
| **#19** | Implement ONNX CPU Inference Test Suite and Close Phase 03 Baseline Model Training | `Merged` ✅ | Bộ kiểm thử suy luận CPU `test_inference.py` (10/10 tests), đạt 45/45 unit tests passed, nghiệm thu đóng Phase 03 FP32 Baseline. |
| **#18** | Reconcile 7-Week Academic Schedule, Align Phase 03 Empirical Model Metrics and Audit Documentation Integrity | `Merged` ✅ | Đồng bộ lịch học thuật 7 tuần, chuẩn hóa thông số mô hình 1D-CNN (35.66 KB, F1 0.9876, Latency 0.0073 ms đơn luồng) trên toàn bộ tài liệu SSOT. |
| **#17** | Train 1D-CNN Baseline FP32 and Export ONNX Model for Phase 03 | `Merged` ✅ | Huấn luyện mô hình 1D-CNN cơ sở trên 2,000 mẫu CIC-IDS2017, xuất file `edgeguard_fp32.onnx` kích thước 35.66 KB, F1 đạt 0.9876. |
| **#16** | Add Week 3 Progress Report | `Merged` ✅ | Báo cáo tiến độ Tuần 3 (`3.3-bao-cao-tuan-3.md`), tổng kết Phase 01, 02, 05 và đề cương chi tiết nộp Google Drive. |
| **#15** | Reconcile Progress Drift and Synchronize 15-Dim Feature Specs Across Plans and Readme | `Merged` ✅ | Xử lý Code-to-Doc Drift, chuẩn hóa không gian 15 đặc trưng và nâng cấp `verify_final.py` lên 7 tầng kiểm định. |
---

## 📂 Cấu Trúc Dự Án (Repository Layout)

```
CE340-Team06-EdgeGuard-NIDS/
├── docs/                               # Tài liệu học vụ & kỹ thuật SSOT (Academic, Templates, Proposal, Arch, Log)
├── plans/                              # Kế hoạch triển khai 12 phase (plan.md & phase-00..11)
├── draft/                              # Không gian phát triển mã nguồn (Sandbox)
│   └── edgeguard-app/                  # [WORKFLOW CWD] Ứng dụng Desktop EdgeGuard NIDS
│       ├── src/                        # Capture (Scapy), Features (15 dims), Engine (ONNX), UI
│       ├── models/                     # Trọng số ONNX: edgeguard_fp32.onnx (31.66 KB, Phase 03) & edgeguard_int8.onnx (15.61 KB, Phase 04)
│       ├── scripts/                    # Huấn luyện FP32 (train_baseline_fp32.py), lượng tử hóa INT8 (quantize_int8.py) & Ablation Study
│       ├── tests/                      # Automated test suite (pytest)
│       ├── main.py                     # Entry point khởi chạy ứng dụng
│       └── requirements.txt            # Thư viện phụ thuộc
├── scripts/                            # Scripts kiểm định và đo đạc thực nghiệm đối chứng
│   └── measure_latency.py              # Benchmark 4 chỉ số (FPS, Latency, RAM, CPU)
├── submit/                             # Gói nghiệm thu cuối kỳ (.zip) và hướng dẫn nộp
├── verify_final.py                     # Script kiểm định tự động 7 tầng của repo
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── pytest.ini                          # Cấu hình test suite tự động
├── requirements.txt                    # Root dependencies manifest
├── AGENTS.md                           # Chỉ dẫn vận hành AI & quy tắc [WORKFLOW CWD]
├── BRAINSTORM.md                       # Giao kèo đầu ra & tiêu chuẩn thiết kế
├── LICENSE                             # Giấy phép MIT
└── README.md                           # Cổng thông tin tổng quan đồ án (File này)
```

## ⚡ Hướng Dẫn Vận Hành Nhanh (Quickstart)

### 1. Cài Đặt Môi Trường
```bash
pip install -r requirements.txt
```

### 2. Chạy Kiểm Thử Tự Động (Python 3.12 - 270 Passed, 2 Skipped, 1 Xfailed)
```bash
python3 -m pytest draft/edgeguard-app/tests -rs
# Hoặc chạy trong thư mục draft/edgeguard-app/:
python3 -m pytest tests -rs
```

### 3. Đo Đạc Benchmark Thực Nghiệm Đối Chứng (FP32 vs INT8)
```bash
python3 scripts/measure_latency.py
```

### 4. Chạy Thử Ứng Dụng Desktop EdgeGuard
```bash
cd draft/edgeguard-app
# Chạy giao diện đồ họa Desktop Tray GUI (Mô phỏng 0 VNĐ):
python3 main.py --gui --mode int8 --simulate # hoặc ./run_gui.sh
# Chạy giao diện đồ họa bắt gói tin thật (cần root / admin):
sudo python3 main.py --gui --mode int8 --interface en0
# Chạy chế độ console daemon không đồ họa (CLI Mode):
python3 main.py --cli --mode int8 --simulate --duration 5
```

### 5. Kiểm Định 7 Tầng Toàn Diện & Đóng Gói Nghiệm Thu
```bash
python3 verify_final.py          # Kiểm định toàn diện repo (7 tầng)
python3 build_submit_package.py  # Đóng gói file nộp bài chuẩn UIT
```

### 6. Tải Bản Cài Đặt Độc Lập Đa Nền Tảng (GitHub Releases)
Người dùng và hội đồng thẩm định có thể tải trực tiếp bản cài đặt thực thi độc lập (Standalone Installer) tại [GitHub Releases](https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/releases):
* **macOS:** `EdgeGuard-macOS.dmg` (Kéo-thả `EdgeGuard.app` vào `/Applications`. Nếu Gatekeeper hiển thị cảnh báo, mở Terminal chạy `xattr -cr /Applications/EdgeGuard.app`).
* **Windows:** `EdgeGuard-Windows.exe` (Chạy trực tiếp không cần cài đặt Python. Yêu cầu cài trước driver **Npcap** ở chế độ WinPcap compatible mode và nhấp chuột phải chọn "Run as administrator").
* **Mã băm kiểm tra:** `checksums.sha256` đi kèm mỗi bản phát hành trên GitHub Releases (`build_submit_package.py` cũng in SHA-256 ra stdout khi tạo ZIP).
* Hướng dẫn chi tiết: [`release/Install_Guide.txt`](./release/Install_Guide.txt).

---

## 📦 Hướng Dẫn Nộp Bài (Submission Guidelines)

Gói nghiệm thu chính thức của nhóm được đóng gói tự động thành `submit/25730067_25730013.zip` tuân thủ cấu trúc 5 thành phần chuẩn đã duyệt:
* 📄 **`docs/`:** Biểu mẫu học vụ CITD (`CE340_De_cuong_chi_tiet.docx`, `CE340_Ke_hoach_thuc_hien.xlsx`, `CE340_Bao_cao_do_an.docx/.pdf`, `CE340_Slide_bao_cao.pptx/.pdf`) và tiến độ tuần trong `bao_cao_tuan/`.
* 💻 **`release/`:** Hướng dẫn cài đặt (`release/Install_Guide.txt`) và liên kết tải bộ cài đặt độc lập đa nền tảng từ [GitHub Releases](https://github.com/uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS/releases) (`EdgeGuard-macOS.dmg`, `EdgeGuard-Windows.exe`).
* 🧠 **`code/`:** Mô hình AI tối ưu INT8 ONNX (`edgeguard_int8.onnx`), baseline FP32, mã nguồn thực thi `src/` và `requirements.txt`.
* 🎥 **`demo/`:** Liên kết video minh chứng thực nghiệm (`Link_video_demo.txt`) và kịch bản thuyết minh ngắn (`demo_script_short.md`).
* 📋 **`SUBMIT.md`:** Hồ sơ tổng quan nghiệm thu đề tài.

**Quy tắc Git Clean:** Thư mục `submit/` trên Git **CHỈ ĐƯỢC CHỨA DUY NHẤT** [`submit/README.md`](./submit/README.md). Tệp nén `.zip` được sinh on-demand qua `build_submit_package.py`, script chỉ copy tệp thật khi tồn tại, tuyệt đối không sinh file dummy/stub rác.
* 📋 **Quy cách & Kế hoạch:** [`submit/README.md`](./submit/README.md) | [Phase 11: Final Packaging & Submission Audit](./plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md) (`python3 build_submit_package.py`)

