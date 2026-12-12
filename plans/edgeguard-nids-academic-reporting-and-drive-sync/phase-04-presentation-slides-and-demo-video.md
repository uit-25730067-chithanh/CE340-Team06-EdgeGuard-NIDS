---
phase: "04"
title: "Slide Thuyết Trình 10 Phút & Video Demo Thực Nghiệm 2 - 5 Phút"
status: passed
priority: P1
effort: "8h"
sprint: "Sprint 4 (01/12/2026 - 08/12/2026 | báo cáo trên lớp 09/12 hoặc 16/12)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["03"]
---

# Phase 04: Slide Thuyết Trình 10 Phút & Video Demo Thực Nghiệm 2 - 5 Phút

> **[SYNCED -> SSOT]:** Tiến độ và đặc tả chi tiết của bộ slide 18 trang (`10:21`) cùng Video Demo 2K `2:01` được quản lý tập trung tại [Phase 10 của Technical Plan](../edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md) và [`plans/20261204-presentation-slides-architecture/plan.md`](../20261204-presentation-slides-architecture/plan.md).
> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Trách nhiệm chính trong Phase 04 | Tỷ trọng đóng góp |
| :--- | :--- | :---: |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | - Thiết kế bộ Slide thuyết trình chuẩn 16:9 bám sát cấu trúc của tệp `docs/templates/5_mau_slide_bao_cao.pptx`.<br>- Tối ưu hóa các slide lý thuyết, dữ liệu và mô hình 1D-CNN INT8, sử dụng biểu đồ trực quan, hạn chế tối đa chữ dài.<br>- Đảm bảo thời lượng thuyết trình cô đọng trong đúng 10 phút. | 50% |
| **Đặng Chí Thanh** (`25730067`) | - Lên kịch bản chi tiết và quay Video demo thực nghiệm từ 2 đến 5 phút chất lượng cao 1080p.<br>- Bố cục video chia đôi màn hình đối chứng: Một bên là terminal quét cổng mạng (`nmap -sS` / attack script), bên còn lại là khay hệ thống EdgeGuard NIDS chuyển trạng thái tức thời sang 🔴 ALERT.<br>- Soạn kịch bản trả lời hỏi đáp bảo vệ đề tài (5 - 10 phút thảo luận). | 50% |

---

## 2. QUY CHUẨN THUYẾT TRÌNH TỪ GIẢNG VIÊN (TRANSCRIPT BUỔI 3)

* **Thời lượng báo cáo:** Mỗi nhóm có đúng **10 phút báo cáo** và 5 - 10 phút hỏi đáp, thảo luận. Tránh tình trạng nói lý thuyết quá nhiều dẫn đến thiếu thời gian trình bày kết quả thực nghiệm.
* **Quy chuẩn Slide PPTX:**
  - Định dạng màn hình rộng 16:9.
  - Cấu trúc bám sát mẫu của thầy: Trang tiêu đề -> Tổng quan -> Cơ sở lý thuyết -> Thiết kế hệ thống (Kiến trúc, phần cứng, phần mềm) -> Kết quả thực nghiệm (Môi trường, đánh giá, so sánh đối chứng) -> Kết luận & Hướng phát triển -> Q&A.
* **Quy chuẩn Video demo (Bắt buộc):**
  - Thời lượng: **Từ 2 đến 5 phút**.
  - Mục đích: ThS. Phan Đình Duy lưu ý sinh viên cần chuẩn bị video demo sẵn để phòng trường hợp thiết bị gặp sự cố kỹ thuật khi demo trực tiếp trên lớp.
  - Nội dung video: Nêu rõ kịch bản demo, cấu hình thiết bị (CPU, RAM), chạy luồng lưu lượng bình thường và kích hoạt kịch bản quét cổng mạng để minh chứng khả năng nhận diện On-Device.

---

## 3. CÁC BƯỚC TRIỂN KHAI

### Bước 1: Biên soạn Bộ Slide PowerPoint Chuẩn UIT
Biên soạn kịch bản slide Markdown tại `docs/academic/5-slide-bao-cao.md`. Sử dụng công cụ `uit:powerpoint-slides` hoặc script `python-pptx` để đổ dữ liệu từ Markdown vào tệp mẫu `docs/templates/5_mau_slide_bao_cao.pptx`, lưu ra `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (khớp `build_submit_package.py` và `plans/20261201-cam-report-and-slides/plan.md`).

### Bước 2: Quay và Biên Tập Video Demo 2 - 5 Phút
- Đã hoàn thành quay thật qua Wi-Fi (`2210x1440`, dài `2:01`, đã lồng tiếng và tải lên Google Drive ngày `06/12/2026`), đường dẫn lưu tại [`demo/Link_video_demo.txt`](../../demo/Link_video_demo.txt) ([Video Demo](https://aceteam-uit.vercel.app/l/u4a0B4)).

### Bước 3: Đồng bộ lên Google Drive Nhóm 6
- Tải tệp Slide `.pptx` và Video demo `.mp4` lên thư mục Nhóm 6 trước ngày báo cáo chính thức.

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Hoàn thiện bộ slide 16:9 với `15` slide chính cô đọng (`10 phút`) + `3` slide Phụ lục Q&A tại `docs/academic/5-slide-bao-cao.md`.
- [x] Soạn kịch bản và tài liệu kỹ thuật quay video demo chia đôi màn hình 1080p 60fps ([reports/demo_script_5min.md](../../draft/edgeguard-app/reports/demo_script_5min.md), [reports/video/README.md](../../draft/edgeguard-app/reports/video/README.md)).
- [x] Hoàn thiện và tải lên Google Drive video demo 2K (`2210x1440`, `2:01`, đã lồng tiếng ngày `06/12/2026`, lưu liên kết tại [`demo/Link_video_demo.txt`](../../demo/Link_video_demo.txt) -> [Video Demo](https://aceteam-uit.vercel.app/l/u4a0B4)).
- [x] Xuất file `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (`scripts/generate_slides_pptx.py`, khớp `build_submit_package.py`).
- [x] Tải slide `.pptx`/`.pdf` và video demo hoàn chỉnh (`5.1 Video demo báo cáo.mp4`) lên thư mục Google Drive Nhóm 6.
- [x] Đăng ký và hoàn thành báo cáo Đợt 1 ngày `09/12/2026` trước GVHD ThS. Phan Đình Duy.
