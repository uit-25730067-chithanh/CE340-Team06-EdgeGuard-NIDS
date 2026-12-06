---
phase: "08"
title: "Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo"
status: passed
priority: P0
effort: "5h"
sprint: "Sprint 4 (02/12/2026 - 08/12/2026 | Tuần 7)"
owner: "Đặng Chí Thanh (lead) & Bùi Thị Mỷ Cẩm"
dependencies: ["07"]
---

# Phase 08: Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 07: Đo Đạc Thực Nghiệm Đối Chứng & Ma Trận Benchmark](./phase-07-empirical-benchmarking-ablation.md)  
> **Phase tiếp theo:** [Phase 09: Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT](./phase-09-academic-report-documentation.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 08 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực và tối ưu hóa công cụ kiểm định tĩnh 7 tầng `verify_final.py`.<br>- Xây dựng thuật toán quét liên kết nội bộ Markdown (Markdown Relative Link Audit) để phát hiện và ngăn chặn triệt để liên kết gãy (Broken 404 Links).<br>- Tích hợp Layer 7 (Milestone SSOT & Physical Artifact Grounding Gate) chống khai báo ảo tiến độ.<br>- Giám sát tính toàn vẹn của thư mục `submit/`, tự động dọn sạch tệp `.zip` tạm thời sau mỗi lần chạy kiểm tra.<br>- Tác giả 161 unit tests qua 20 module kiểm thử hạ tầng (kiến trúc, bắt gói tin, khay hệ thống, chịu tải, thông báo đa nền tảng, CLI đóng gói, replay engine, giao diện `--interface`/`Blocked IPs`). | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Tác giả 108 unit tests qua 10 module AI/Lượng tử hóa/Đánh giá mở rộng/Kiểm thử luồng phân loại/Tăng cường RTT/Đo mức xả pin (`test_feature_ablation.py`, `test_live_pipeline_regression.py`, `test_train_baseline.py`, `test_quantization.py`, `test_quantization_pipeline.py`, `test_phase07_evaluation.py`, `test_phase07_live_cpu.py`, `test_flow_classification_e2e.py`, `test_rtt_augmentation_experiment.py`, `test_battery_drain.py`) và 1 test mục 6 trong `test_benchmark_reporter.py`; đồng tác giả các bản cập nhật kiểm thử dữ liệu/đặc trưng/suy luận.<br>- Đã tích hợp kiểm thử đánh giá mở rộng trên 108,611 luồng CIC-IDS2017 (Phase 07) và ký duyệt nghiệm thu test suite (01/12/2026). | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Kiểm thử đa tầng theo chuẩn SE104 & CS315
Nhằm loại bỏ hoàn toàn các lỗi ngớ ngẩn (như quên đặt MSSV, sai tên giảng viên, đường dẫn markdown trỏ vào file không tồn tại, hay mô hình lỗi không nạp được), kho lưu trữ CE340 áp dụng mô hình kiểm định tự động **7 Tầng Độc Lập**:
1. **Layer 1 (Cấu trúc thư mục):** Kiểm tra sự tồn tại của 13 thư mục cốt lõi.
2. **Layer 2 (Tệp tin bắt buộc):** Kiểm tra 45 tệp tin học vụ, mã nguồn, kịch bản demo và benchmark.
3. **Layer 3 (Định danh nhóm & Giảng viên):** Kiểm tra MSSV `25730067`, `25730013` và tên giảng viên `"Phan Đình Duy"`.
4. **Layer 4 (Tính toàn vẹn liên kết Markdown):** Quét 100% link tương đối, giải phóng đường dẫn trên đĩa.
5. **Layer 5 (Thực thi Unit Test):** Chạy lệnh `python3 -m pytest draft/edgeguard-app/tests -rs -W error::ResourceWarning` kiểm tra exit code 0 và 0 `ResourceWarning`.
6. **Layer 6 (Đóng gói nộp bài):** Thử nghiệm đóng gói zip, kiểm tra cấu trúc root folder và dọn sạch file tạm.
7. **Layer 7 (Milestone SSOT & Physical Artifact Grounding Gate):** Đối soát trạng thái hoàn thành các milestone với file thực tế trên đĩa và kiểm tra cú pháp Mermaid Gantt.

### 2.2. Mục tiêu kỹ thuật
- Tỷ lệ vượt qua của toàn bộ 7 tầng: **100% Passed**.
- Tỷ lệ vượt qua của bộ test suite (Python 3.12): **270 unit tests passed, 2 skipped, 1 xfailed** trên **273 mục kiểm thử** qua **31 module** trên Unix (cập nhật sau PR #48; trên Windows 269 passed, 3 skipped, 1 xfailed vì thêm 1 test SIGINT GUI bị bỏ qua theo PR #49; 2 test skipped là 2 test chỉ chạy trên Unix; 1 xfailed là giới hạn RTT của mô hình trong `test_flow_classification_e2e.py`, đánh dấu `strict`). Mốc nghiệm thu PR #33: 183 passed, 1 skipped trên 184 mục.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── verify_final.py                          # Script kiểm định 7 tầng toàn diện (45 required files, 7 milestones đã đóng)
├── pytest.ini                               # Cấu hình testpaths = draft/edgeguard-app/tests (không ẩn ResourceWarning)
└── draft/edgeguard-app/
    └── tests/
        ├── test_battery_drain.py            # Đo mức xả pin trên máy 1 có/không chạy EdgeGuard
        ├── test_benchmark_harness.py        # Đo đạc độ trễ, thông lượng và RAM RSS delta
        ├── test_benchmark_reporter.py       # Xuất báo cáo RFC 8259, markdown và kẹp sàn giá trị âm
        ├── test_benchmark_stress.py         # Kiểm thử chịu tải 5,000 - 10,000 pkts/s, CPU SLA
        ├── test_dataset_integrity.py        # Tính toàn vẹn và phân bố nhãn CIC-IDS2017
        ├── test_demo_recording_engine.py    # Điều phối kịch bản 4 phân cảnh, UDP trigger listener
        ├── test_demo_recording_resilience.py# Chống lỗi socket, headless audio, teardown an toàn
        ├── test_environment.py             # Môi trường biên Python 3.12, ONNX Runtime CPU
        ├── test_feature_ablation.py         # Phân tích độ suy giảm đặc trưng 15-D -> 13-D
        ├── test_feature_extraction.py       # Trích xuất 15 đặc trưng luồng & chuẩn hóa log1p
        ├── test_firewall.py                 # Tường lửa route add ... -blackhole (macOS) và netsh (Windows), whitelist Gateway
        ├── test_flow_classification_e2e.py  # Kiểm thử luồng phân loại đầu cuối qua TrayApp thật
        ├── test_gui_app.py                  # Giao diện PySide6 khay hệ thống, radar sóng tỏa, Blocked IPs
        ├── test_inference.py                # Suy luận mô hình FP32 & INT8 ONNX CPU
        ├── test_inference_engine.py         # Động cơ suy luận thời gian thực, quản lý bộ nhớ
        ├── test_live_pipeline_regression.py # Hồi quy tích hợp luồng bắt gói -> đặc trưng -> suy luận
        ├── test_network_resilience.py       # Giám sát card mạng động, chống đứt cáp / mất sóng Wi-Fi
        ├── test_notification.py             # Hệ thống thông báo đa nền tảng, Windows winsound, OOD clipping
        ├── test_packaging_cli.py            # Kiểm thử tham số đóng gói CLI và quy tắc loại trừ nhị phân
        ├── test_phase07_evaluation.py       # Đánh giá tập mở rộng 108,611 luồng kèm Wilson CI & McNemar
        ├── test_phase07_live_cpu.py         # Đo CPU trực tiếp trên ứng dụng và đối chiếu báo cáo Phase 07
        ├── test_quantization.py             # Lượng tử hóa động QUInt8, kiểm tra sai số holdout
        ├── test_quantization_pipeline.py    # Kiểm tra tính nhất quán pipeline lượng tử hóa
        ├── test_rtt_augmentation_experiment.py # Thí nghiệm đánh đổi tăng cường RTT trên 1D-CNN FP32
        ├── test_settings_manager.py         # Quản trị cấu hình JSON, sudo resolution
        ├── test_sniffer_buffer.py           # Ring Buffer đa luồng drop-oldest, chống tràn RAM
        ├── test_sniffer_headers.py          # Bóc tách tiêu đề TCP/IP, tính độ trễ xử lý gói tin
        ├── test_train_baseline.py           # Huấn luyện 1D-CNN baseline FP32 tái lập
        ├── test_tray_app.py                 # Máy trạng thái an ninh 3 màu, debounce cảnh báo
        └── test_ui_enhancements.py          # Phát hiện interface, đa ngôn ngữ Anh-Việt, xuất CSV
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Thực Thi Bộ Unit Tests Pytest (Python 3.12)
```bash
python3 -m pytest draft/edgeguard-app/tests -rs
```

### Bước 2: Thực Thi Bộ Kiểm Định 7 Tầng Toàn Dự Án
```bash
python3 verify_final.py
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

### A. Phân hệ Hạ tầng Kiểm định 7 Tầng & Architecture Test Suite (Đặng Chí Thanh - 50% - PR #33, #44)
- [x] Cấu hình `pytest.ini` định tuyến `draft/edgeguard-app/tests` và `conftest.py` cách ly thông báo OS sạch sẽ (không che giấu `ResourceWarning`).
- [x] Tác giả 161 unit tests (20 module) chuyên trách kiến trúc, hệ thống, thông báo, đóng gói, bắt gói tin, khay hệ thống, replay engine, chịu tải dồn dập và giao diện `--interface`/`Blocked IPs`.
- [x] Hiện thực và tối ưu hóa bộ công cụ kiểm định tĩnh 7 tầng `verify_final.py` (Layer 1 - Layer 7: Cấu trúc, Tệp bắt buộc, Metadata nhóm, Relative Links, Pytest `-W error::ResourceWarning`, Packaging ZIP, Milestone Grounding).
- [x] Xây dựng thuật toán quét liên kết tương đối Markdown (Markdown Relative Link Audit), loại bỏ triệt để 404 broken links.
- [x] Tích hợp Layer 7 đối soát trạng thái Gantt trong `README.md` với tiến độ SSOT `plan.md` và tệp vật lý trên đĩa (bắt buộc đầy đủ slide/notebook khi đóng Phase 07/08/10).
- [x] Xây dựng các bộ kiểm thử độc lập: `test_notification.py` (8 tests) và `test_packaging_cli.py` (5 tests) kiểm toán an toàn đa nền tảng và tệp nhị phân trong `.gitignore`.
- [x] Chạy `verify_final.py` đạt 100% Passed ở toàn bộ 7 tầng kiểm định.

### B. Phân hệ Kiểm thử Mô hình AI & Tối ưu hóa Biên (Bùi Thị Mỷ Cẩm - 50% - Đã nghiệm thu ✅)
- [x] Tác giả 34 unit tests (33 passed, 1 skipped) cho 5 module AI/Lượng tử hóa (`test_feature_ablation.py`, `test_live_pipeline_regression.py`, `test_train_baseline.py`, `test_quantization.py`, `test_quantization_pipeline.py`) và đồng tác giả các bản cập nhật kiểm thử dữ liệu/đặc trưng/suy luận (mốc PR #33; Phase 07 thêm 23 tests trong `test_phase07_evaluation.py`, 5 tests trong `test_phase07_live_cpu.py`, 4 tests trong `test_rtt_augmentation_experiment.py` và 6 tests trong `test_battery_drain.py`; kiểm thử luồng phân loại đầu cuối thêm 36 tests trong `test_flow_classification_e2e.py`, nâng phân hệ lên 108 tests + 1 test trong `test_benchmark_reporter.py`).
- [x] Tích hợp kiểm thử đánh giá mở rộng trên toàn bộ 108,611 luồng CIC-IDS2017 và kiểm toán khoảng tin cậy Wilson 95% (đồng bộ nghiệm thu cùng Phase 07): `tests/test_phase07_evaluation.py` (23 tests: Wilson đối chiếu SciPy, McNemar, tính lại kết quả từ mô hình và CSV gốc, đối chiếu mục 6 của báo cáo benchmark).
- [x] Kiểm thử luồng phân loại đầu cuối (kế hoạch Tuần 6): `scripts/flow_replay_lib.py` phát lại gói wire qua `TrayApp` thật theo nhịp 50 ms, `scripts/evaluate_flow_classification.py` ghi `reports/flow_classification_e2e.json`, `tests/test_flow_classification_e2e.py` (36 tests). Quét cổng ở RTT 1 ms bị phát hiện trong 0.1 s. Đã sửa lỗi cảnh báo nhầm do phân loại giữa chừng: `TrayApp` phân loại khi luồng kết thúc (FIN/RST) hoặc hết hạn và chỉ ghi nhận mối đe dọa từ luồng do máy khác khởi tạo (0/35 cấu hình bình thường có cảnh báo, trước khi sửa có tới 10/10 lần). Còn lại giới hạn mô hình đánh dấu `xfail(strict=True)`: dò cổng đóng không được phát hiện khi RTT từ khoảng 6 ms trở lên.
- [x] Kiểm thử thí nghiệm tăng cường RTT (PR #40): `tests/test_rtt_augmentation_experiment.py` (4 tests kiểm tra tính lại đặc trưng thời gian, chỉ tăng cường PortScan ngắn, nhất quán JSON và không ghi đè `models/`).
- [x] Thẩm định và ký duyệt nghiệm thu toàn bộ test suite (ký duyệt 01/12/2026 tại 256 passed, 2 skipped, 1 xfailed trên 259 mục; cập nhật sau PR #44 và PR #46 lên **267 passed, 2 skipped, 1 xfailed** trên **270 mục** qua **30 module**, Python 3.12); `verify_final.py` 7/7 tầng PASSED. Sửa `verify_final.py` đọc output của bước con bằng UTF-8: trước đó trên Windows tầng 5 crash (`res.stdout` là `None` do giải mã cp1252) dù pytest đã pass.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tầng kiểm định | Nội dung kiểm tra | Tiêu chuẩn chấp thuận | Đánh giá |
| :--- | :--- | :---: | :---: |
| **Layer 1: Directory Structure** | 13 thư mục kiến trúc | 100% tồn tại | ✅ PASSED |
| **Layer 2: Required Files** | 45 tệp tài liệu, code, model, demo, benchmark | 100% tồn tại | ✅ PASSED |
| **Layer 3: Student IDs & Team** | MSSV 25730067, 25730013, GV Duy | Xuất hiện trên 6 tệp chính + progress log | ✅ PASSED |
| **Layer 4: Markdown Links** | Liên kết nội bộ tương đối | 0 broken link (404) | ✅ PASSED |
| **Layer 5: Test Suite (Pytest)** | Unit tests tự động (Python 3.12) | 270 passed, 2 skipped, 1 xfailed trên 273 mục (31 module, Unix; Windows 269 / 3 / 1), exit code 0; mốc PR #33: 183 passed, 1 skipped | ✅ PASSED (Phân hệ Thanh & Cẩm) |
| **Layer 6: Package Integrity** | Đóng gói zip root `25730067_25730013/` | Bao gồm báo cáo tuần thật, dọn sạch sau test | ✅ PASSED |
| **Layer 7: Milestone SSOT** | Đối soát tiến độ và cú pháp Mermaid Gantt | 7/7 milestone đã đóng khớp đĩa thực tế | ✅ PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kết quả thực tế khi thực thi `python3 verify_final.py`:
```text
=================================================================
                    FINAL VERIFICATION SUMMARY
=================================================================
  Layer 1: Directory Structure         : [PASSED]
  Layer 2: Required Files Presence     : [PASSED]
  Layer 3: Student IDs & Metadata      : [PASSED]
  Layer 4: Markdown Links Integrity    : [PASSED]
  Layer 5: Test Suite Execution        : [PASSED]
  Layer 6: Packaging & Zip Archive     : [PASSED]
  Layer 7: Milestone SSOT & Artifacts  : [PASSED]
=================================================================
  🎉 100% CHECKS PASSED! REPOSITORY IS 100% READY FOR SUBMISSION!
=================================================================
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO (PHASE SPECIFICATION & HANDOFF NOTES)

> ✅ **NGHIỆM THU PHASE 08 (PASSED):**
> 1. **Phân hệ Đặng Chí Thanh (50%):** Hoàn tất 100% hạ tầng kiểm định 7 tầng `verify_final.py`, 161 tests kiến trúc/hệ thống/GUI qua 20 module, cách ly `conftest.py`, và kiểm thử độc lập cho thông báo đa nền tảng và CLI đóng gói.
> 2. **Phân hệ Bùi Thị Mỷ Cẩm (50%):** Hoàn thành 33 passed, 1 skipped (34 items) cho 5 module AI/Lượng tử hóa cốt lõi tại mốc PR #33 (183 tests); Phase 07 bổ sung 23 tests đánh giá mở rộng, 5 tests đo CPU ứng dụng, 4 tests tăng cường RTT và 6 tests đo mức xả pin, kiểm thử luồng phân loại đầu cuối bổ sung 36 tests (kiểm tra luồng outbound được thêm vào test bảng điều tra có sẵn, không tăng số mục), cộng 1 test trong `test_benchmark_reporter.py` (tổng 109); toàn bộ hiện có **270 mục kiểm thử (267 passed, 2 skipped, 1 xfailed)** qua 30 module; ký duyệt test suite ngày 01/12/2026. 7 tầng kiểm định đạt chuẩn nghiệm thu PASSED.
