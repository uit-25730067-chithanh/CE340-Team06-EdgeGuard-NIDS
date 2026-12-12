---
title: "Kiến Trúc Bộ Slide Thuyết Trình Đồ Án CE340 (10 Phút, Theo Từng Màn Hình)"
description: "Kế hoạch 5 phase thiết kế, đồng bộ minh chứng thực nghiệm, nhúng video demo và kiểm định bộ slide CE340_Slide_bao_cao.pptx chuẩn 10 phút báo cáo."
status: completed
priority: P1
effort: 8h
branch: main
tags: [docs, presentation, slides, ce340, phase-10]
blockedBy: []
blocks: [edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit]
created: 2026-12-04
---

# Kế Hoạch Thiết Kế Bộ Slide Thuyết Trình Đồ Án CE340 (EdgeGuard NIDS)

## 1. Tổng Quan & Đối Chiếu Quy Chuẩn Thời Lượng

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM.
- **GVHD:** ThS. Phan Đình Duy.
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`).
- **Quy chuẩn thời lượng (đã xác nhận từ `buoi_3_lecture.md` và PR #41 Vòng 6):** **10 phút báo cáo** + **5 - 10 phút hỏi đáp**.
- **Rà soát tài liệu "15 phút" sau `git pull origin main`:** Các tài liệu kế hoạch hiện hành (`plans/20261201-cam-report-and-slides/plan.md`, `phase-10-presentation-slides-and-demo.md`, `phase-04-presentation-slides-and-demo-video.md`, `draft/edgeguard-app/slides/README.md`) đã được cập nhật về đúng chuẩn **10 phút báo cáo**. Chỉ còn dòng lịch sử cũ trong `docs/progress-log.md` (dòng 102, ghi nhận nhật ký bất biến của PR #41 trước khi Vòng 6 hiệu chỉnh tại dòng 84).
- **Quy mô hợp lý cho 10 phút:** **15 màn hình (slides) trình bày chính** (~40 giây/slide = 600 giây) + **3 màn hình Phụ lục dự phòng** cho phần Q&A (tổng 18 slide trong tệp `.pptx`, phần trình chiếu chính đúng 15 slide thay vì 22 slide).

## 2. Bản Đồ 15 Màn Hình Chính + 3 Màn Hình Phụ Lục

| Slide | Vai Trò & Tiêu Đề Màn Hình | Loại | Người Nói | Thời Lượng | Minh Chứng / Hình Ảnh Gắn Kèm |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **01** | Trang Chào Mừng & Bìa Đồ Án | Khung bắt buộc | Thanh | 20s | Thông tin trường, môn học, đề tài, GVHD |
| **02** | Giới Thiệu Thành Viên Nhóm & Mục Lục | Khung bắt buộc | Thanh | 30s | Bảng thành viên 50%-50% + Lộ trình 5 chương |
| **03** | 1. Tổng Quan: Bài Toán Wi-Fi Công Cộng & Mục Tiêu | Nội dung | Thanh | 40s | Bảng 4 chỉ số ràng buộc chung sống |
| **04** | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu | Nội dung | Thanh | 40s | Edge vs Cloud, 1D-CNN, Bảng định vị [3]-[5] |
| **05** | 3.1 Kiến Trúc Tổng Thể 5 Tầng (Zero-Sensor) | Nội dung | Thanh | 45s | Sơ đồ khối vector native 5 tầng (`Tầng 1 -> Tầng 5`) |
| **06** | 3.2 Thiết Kế Phần Cứng & Đường Đi Gói Tin | Nội dung | Thanh | 45s | Bảng Máy 1 & 2 + chuỗi đường đi gói tin vector native |
| **07** | 3.3 Pipeline Phần Mềm & Chống Báo Nhầm | Nội dung | Thanh | 45s | Lưu đồ 4 bước vector native + `report_false_alerts.png` |
| **08** | 3.4 Mô Hình 1D-CNN & Nghịch Lý INT8 | Nội dung | Cẩm | 50s | Bảng cấu trúc 1D-CNN + `report_model_size.png` + thẻ nút ONNX |
| **09** | 4.1 Độ Chính Xác & Kiểm Định Mở Rộng | Nội dung | Cẩm | 40s | `phase03_training_and_confusion.png` + `phase07_extended_accuracy_ci.png` |
| **10** | 4.2 Hiệu Năng Thiết Bị Thật & Năng Lượng | Nội dung | Cẩm | 45s | `report_embedded_budget.png` + 4 KPI thực nghiệm |
| **11** | 4.3 Kết Quả Triển Khai Thực Địa Qua Wi-Fi | Nội dung | Cẩm | 40s | Luồng 4 ảnh chụp thật `docs/screenshots/{01,02,09,11}` |
| **12** | 4.4 Video Demo Thực Nghiệm (Qua Wi-Fi) | Demo gần cuối | Cẩm (Clip: Thanh) | 90s | Clip/Link `demo/Link_video_demo.txt` + `08_windows_nmap...png` & `12_live_blocked_ips_active.png` |
| **13** | 5. Tổng Kết, Bài Học & Hướng Phát Triển | Khung bắt buộc | Cẩm | 40s | Bảng đối chiếu Đạt / Hạn chế + 3 bài học & 4 hướng mở rộng |
| **14** | Tài Liệu Tham Khảo (IEEE) | Khung bắt buộc | Cẩm | 15s | Danh sách `[1]-[13]` 2 cột chuẩn IEEE khớp báo cáo |
| **15** | Cảm Ơn Thầy Cô & Các Bạn - Hỏi Đáp (Q&A) | Khung bắt buộc | Cẩm | 15s | Lời cảm ơn + Link Repo/Demo |
| **16-18** | Phụ Lục Dự Phòng Q&A (Không tính vào 10 phút) | Backup | Cả nhóm | Q&A | 15 đặc trưng, `report_rtt_sweep.png` + RTT 5 seed, Pin & `273` Tests |

## 3. Phân Chia Các Phase Thực Thi

| Phase | Tên Phase | Phạm Vi & Đầu Ra Chính | Trạng Thái |
| :---: | :--- | :--- | :---: |
| **01** | [Khung Sườn Biểu Mẫu & Các Trang Bắt Buộc](./phase-01-frame-and-mandatory-slides.md) | Phân tích `5_mau_slide_bao_cao.pptx`, khóa layout khung (Bìa, Thành viên/Mục lục, Tổng kết, Tham khảo, Cảm ơn, Phụ lục) | Completed |
| **02** | [Kiến Trúc Nội Dung 10 Phút & Phân Rã Từng Màn Hình](./phase-02-content-storyboard-10min.md) | Chốt kịch bản chữ telegraphic, thời lượng từng giây, phân vai 50%-50% và vị trí Video Demo gần cuối | Completed |
| **03** | [Hệ Thống Thị Giác, Màu Sắc & Ánh Xạ Minh Chứng](./phase-03-visual-system-and-evidence-assets.md) | Khóa bảng màu `#1C305E`/`#0071FF`/`#41855B`/`#DE8F05`, font `Arial`, tỷ lệ ảnh & nguồn JSON từng slide | Completed |
| **04** | [Biên Soạn Markdown SSOT & Script Sinh PPTX](./phase-04-automated-pptx-build-and-video-embed.md) | Thêm `python-pptx` vào `requirements-dev.txt`, viết `5-slide-bao-cao.md`, `generate_slides_pptx.py` xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` | Completed |
| **05** | [Kiểm Định Kỹ Thuật, Thẩm Định Trực Quan & Diễn Tập](./phase-05-qa-audit-and-10min-rehearsal.md) | Kiểm tra sai số so với `4-bao-cao-do-an.md` & JSON, audit tràn khung, test phát video & diễn tập đúng `10:21` (bảo vệ Đợt 1 ngày `09/12/2026`) | Completed |

## 4. Liên Kết & Phụ Thuộc

- **Kế hoạch liên quan:** [plans/20261201-cam-report-and-slides/plan.md](../20261201-cam-report-and-slides/plan.md), [phase-10-presentation-slides-and-demo.md](../edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md).
- **Kỹ năng áp dụng:** `uit:powerpoint-slides`, `ak-plan`, `uit:project-audit` (đóng gói nộp bài Phase 11).
- **Biên giới xuất PDF:** Giữ nguyên quy chế CE340 - nếu cần xuất PDF nộp bài `CE340_Slide_bao_cao.pdf`, thành viên nhóm tự thực hiện bằng Microsoft PowerPoint/Keynote.
