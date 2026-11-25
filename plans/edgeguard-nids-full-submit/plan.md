---
title: "CE340 Final - EdgeGuard NIDS Full Implementation to Submit"
description: "Kế hoạch triển khai toàn diện đồ án Hệ thống AI Biên phát hiện xâm nhập mạng cục bộ tại card mạng từ mã nguồn đến đóng gói nộp bài"
status: in-progress
priority: P1
effort: "~50h (Nhóm 2 thành viên: Đặng Chí Thanh & Bùi Thị Mỷ Cẩm)"
branch: main
tags: [ce340, edge-ai, nids, onnx, int8, scapy, 1d-cnn, academic, submit]
created: 2026-10-22
updated: 2026-11-11
sprints: "4 sprints (Ánh xạ 7 tuần học thuật) | Bắt đầu: 21/10/2026 | Nghiệm thu cuối kỳ: 16/12/2026"
---

# Plan: CE340 Final - EdgeGuard NIDS Full Submit

> **Môn học:** CE340 - Trí tuệ Nhân tạo cho Hệ thống Nhúng (CE340.G12.LT.TTNT)  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy (Khoa Kỹ thuật Máy tính - UIT)  
> **Nhóm thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)  

## 🎯 Mục Tiêu Đồ Án

Xây dựng hệ thống học máy biên hoàn chỉnh (On-Device Edge AI) bảo vệ máy tính cá nhân khi kết nối Wi-Fi công cộng:
1. **Thu thập & Tiền xử lý:** Trích xuất vector 15 đặc trưng luồng mạng tối ưu cho thiết bị biên (CIC-IDS2017 Edge Subset) và chuẩn hóa log1p.
2. **Mô hình hóa & Lượng tử hóa:** Huấn luyện 1D-CNN Baseline FP32 và nén lượng tử hóa INT8 (Post-Training Dynamic Quantization, `QUInt8`) trên ONNX Runtime CPU.
3. **Ứng dụng Biên Thực Thi:** Module bắt gói tin Scapy Socket Sniffer kết hợp khay hệ thống Desktop System Tray cảnh báo trực quan thời gian thực.
4. **Sản phẩm học thuật:** Báo cáo khoa học Word (.docx ≥ 20 trang), Slide thuyết trình (PPTX 16:9), Video demo 5 phút và Bộ đóng gói nghiệm thu chuẩn UIT `25730067_25730013.zip`.

---

## 📅 Sprint Timeline (Đồng bộ Kế hoạch 7 Tuần Học Thuật SSOT)

| Sprint | Thời gian (Khớp tuần) | Mục tiêu trọng tâm |
| :--- | :--- | :--- |
| **Sprint 1** | 21/10 - 04/11 (Tuần 1 & 2) | Setup môi trường biên, Scapy, ONNX, kiểm định `verify_final.py` (Phase 00 Passed ✅); Khảo sát tập dữ liệu CIC-IDS2017 & gán nhãn PortScan/Benign 2,000 mẫu (Phase 01 Passed ✅). |
| **Sprint 2** | 05/11 - 18/11 (Tuần 3 & 4) | Kỹ nghệ 15 đặc trưng luồng mạng biên & chuẩn hóa log1p (Phase 02 Passed ✅ - Tuần 3: 05/11 - 11/11), Huấn luyện 1D-CNN Baseline FP32 & kiểm thử suy luận ONNX CPU (Phase 03 Passed ✅ - hoàn thành sớm 11/11). |
| **Sprint 3** | 19/11 - 02/12 (Tuần 5 & 6) | Lượng tử hóa INT8 ONNX CPU (Phase 04 Passed ✅ làm sớm 16/11 - lịch gốc Tuần 5: 19/11 - 25/11), Bắt gói tin Scapy & Ring Buffer (Phase 05 Passed ✅ làm sớm - Tuần 6), Ứng dụng Desktop khay hệ thống Tray UI (Phase 06 - Tuần 6: 26/11 - 02/12). |
| **Sprint 4** | 03/12 - 16/12 (Tuần 7 & Nghiệm thu) | Đo đạc thực nghiệm đối chứng 4 chỉ số (Phase 07 Đang thực hiện 🟡 - Thanh hoàn tất hạ tầng PR #30 (Merged) & tái đo 1,000 runs, Cẩm đang triển khai tập mở rộng 108,611 luồng & baseline tree; lịch gốc Tuần 7: 03/12 - 09/12), Bộ test suite pytest tự động & kiểm định 7 tầng (Phase 08 Đang thực hiện 🟡 - Thanh hoàn tất hạ tầng kiểm định & 150 tests PR #33, Cẩm hoàn tất 33 passed/1 skipped AI cốt lõi và tiếp tục mở rộng cùng Phase 07), Báo cáo Word UIT (.docx) (Phase 09), Slide PPTX & Video demo (Phase 10 Đang thực hiện 🟡 - Thanh hoàn tất hạ tầng PR #32, đang chờ quay video demo & Cẩm hoàn thiện Slide), Đóng gói hồ sơ nghiệm thu cuối kỳ (Phase 11 Đang thực hiện 🟡 - Thanh hoàn tất kiểm định ZIP/macOS RC1 52.97 MB PR #33, chờ hồ sơ Word/Slide/Cẩm ký duyệt). |

---

## ⚠️ Ràng Buộc Kỹ Thuật (Constraints)

- **100% Zero-Cloud:** Xử lý và suy luận hoàn toàn cục bộ trên CPU máy trạm; cấm gửi metadata hay payload gói tin lên Internet.
- **Tài nguyên biên khắt khe:** RAM thường trực ≤ 10.0 MB, CPU background < 1.5%, độ trễ suy luận < 2.0 ms/flow.
- **Tiêu chuẩn học thuật UIT:** Tuyệt đối không dùng LaTeX raw dollar delimiters (`$`); báo cáo Word chuẩn Times New Roman 13pt; code phân tầng dưới 200 dòng/file.

---

## 📋 Lộ Trình 12 Phase Triển Khai (12-Phase Implementation Roadmap)

| # | Phase | Người phụ trách chính | Sprint | Trạng thái | Tiêu chí nghiệm thu (Gate) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| 00 | [Environment & Baseline Setup](./phase-00-env-and-repo-scaffold.md) | **Thanh** & **Cẩm** | Sprint 1 | `passed` ✅ | ONNX Runtime CPU, Scapy, pytest sẵn sàng, `verify_final.py` pass 100% |
| 01 | [Dataset Acquisition & Profiling](./phase-01-dataset-acquisition-and-profiling.md) | **Cẩm** (lead) + **Thanh** | Sprint 1 | `passed` ✅ | 2,000 mẫu CIC-IDS2017 PortScan/Benign cân bằng, phân bố nhãn minh bạch |
| 02 | [Feature Engineering & Pipeline](./phase-02-feature-engineering-and-pipeline.md) | **Thanh** (lead) + **Cẩm** | Sprint 2 | `passed` ✅ | Trích xuất đủ 15 đặc trưng luồng biên, chuẩn hóa log1p, lưu `features_15_dim.csv`, ablation report |
| 03 | [Baseline Model Training (FP32)](./phase-03-baseline-model-training-fp32.md) | **Cẩm** (lead) + **Thanh** | Sprint 2 | `passed` ✅ | 1D-CNN 13 đặc trưng đạt Accuracy 98.50%, F1 0.9851, xuất file `edgeguard_fp32.onnx` (31.66 KB), `test_inference.py` pass 100% |
| 04 | [INT8 Quantization & ONNX Export](./phase-04-int8-quantization-and-onnx-export.md) | **Cẩm** (lead) + **Thanh** | Sprint 3 | `passed` ✅ | Dynamic INT8 (`QUInt8`): trọng số giảm 3.86x (7,868 B), accuracy holdout 98.50% không đổi, đồng thuận nhãn với FP32 99.97% trên tập mở rộng, `test_quantization.py` pass 100% |
| 05 | [Scapy Sniffer & Engine](./phase-05-scapy-sniffer-and-engine.md) | **Thanh** (lead) + **Cẩm** | Sprint 3 | `passed` ✅ | Bắt gói tin socket, Ring Buffer Drop-Oldest, Zero-Privilege; Gia cố PR #29 DynamicInterfaceWatcher, tự phục hồi không deadlock, helper BPF macOS |
| 06 | [Desktop Tray UI Application](./phase-06-desktop-tray-ui-application.md) | **Thanh** (lead) + **Cẩm** | Sprint 3 | `passed` ✅ | Ứng dụng khay hệ thống PySide6 phong cách WARP, 4 tab cài đặt, bắt gói không đặc quyền BPF fallback, kịch bản thử tấn công, SLA RAM <= 35MB |
| 07 | [Empirical Benchmarking & Ablation](./phase-07-empirical-benchmarking-ablation.md) | **Thanh** & **Cẩm** | Sprint 4 | `in-progress` 🟡 | Thanh hoàn tất hạ tầng benchmark 1,000 runs & stress profiling; Cẩm đang triển khai đánh giá tập mở rộng 108,611 luồng, baseline tree & notebook 05 |
| 08 | [Automated Testing & Verification](./phase-08-automated-testing-and-verification.md) | **Thanh** (lead) + **Cẩm** | Sprint 4 | `in-progress` 🟡 | Thanh hoàn tất hạ tầng kiểm định 7 tầng & 150 tests hệ thống (tổng 183 passed, 1 skipped, 0 ResourceWarning); Cẩm hoàn tất 33 passed/1 skipped AI cốt lõi, tiếp tục đồng bộ cùng Phase 07 |
| 09 | [Academic Report Documentation (Word UIT)](./phase-09-academic-report-documentation.md) | **Thanh** (lead) + **Cẩm** | Sprint 4 | `not-started` 🔲 | Báo cáo Word ≥ 20 trang chuẩn UIT, Times New Roman 13pt, Black typography |
| 10 | [Presentation Slides & Demo Video](./phase-10-presentation-slides-and-demo.md) | **Cẩm** (lead) + **Thanh** | Sprint 4 | `in-progress` 🟡 | Bộ Slide 16:9 chuẩn UIT (Cẩm), kịch bản & hạ tầng replay PR #32 (Thanh đã xong), quay video demo 5 phút & tạo Slide đang thực hiện |
| 11 | [Submit Packaging & Audit](./phase-11-submit-packaging-and-audit.md) | **Thanh** (lead) + **Cẩm** | Sprint 4 | `in-progress` 🟡 | Thanh hoàn tất `build_submit_package.py` Layer 6, test mount/chạy thử macOS DMG `v1.0.0-rc1` (52.97 MB) & CI Windows EXE workflow; chờ đủ Word/Slide trước khi Cẩm thẩm định & chốt nộp |
