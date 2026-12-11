---
title: "CE340 Final - EdgeGuard NIDS Academic Reporting & Google Drive Sync Plan"
description: "Kế hoạch quản trị tài liệu học thuật, báo cáo tiến độ tuần và đồng bộ Google Drive Nhóm 6 chạy song song với quá trình hiện thực kỹ thuật đồ án CE340"
status: planned
priority: P1
effort: "~30h (Nhóm 2 thành viên: Đặng Chí Thanh & Bùi Thị Mỷ Cẩm)"
branch: feat/academic-reporting-and-drive-sync
tags: [ce340, academic-reporting, google-drive, weekly-report, proposal, thesis, slide, demo]
created: 2026-11-04
updated: 2026-11-04
sprints: "4 sprints | Bắt đầu: 21/10/2026 | Nghiệm thu cuối kỳ: 16/12/2026"
---

# Plan: CE340 Final - EdgeGuard NIDS Academic Reporting & Google Drive Sync

> **Môn học:** CE340 - Trí tuệ Nhân tạo cho Hệ thống Nhúng (CE340.G12.LT.TTNT)  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy (Khoa Kỹ thuật Máy tính - UIT)  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài Google Drive:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  
> **Kế hoạch kỹ thuật song song:** [plans/edgeguard-nids-full-submit/plan.md](../edgeguard-nids-full-submit/plan.md)  
> **Nguồn tri thức trực tiếp (SSOT):** Bài giảng Buổi 3 (`buoi_3_lecture.md`)  

---

## 🎯 Mục Tiêu & Cơ Chế Hai Luồng Song Song (Dual-Track Mechanism)

Đồ án được phân định thành **2 luồng song song độc lập** nhằm đảm bảo tính chuyên biệt và không gây chồng chéo nhiệm vụ:

1. **Luồng Kỹ Thuật (Track 1 - Technical Execution):**
   - Quản trị tại: `plans/edgeguard-nids-full-submit/` (12 Phase từ 00 đến 11).
   - Trọng tâm: Thu thập dữ liệu CIC-IDS2017, trích xuất đặc trưng, huấn luyện 1D-CNN, lượng tử hóa INT8 ONNX, lập trình Scapy Socket Sniffer, giao diện khay hệ thống Tray UI, đo đạc benchmark thực nghiệm và kiểm thử tự động pytest.
2. **Luồng Học Thuật & Báo Cáo Định Kỳ (Track 2 - Academic Reporting - Plan Này):**
   - Quản trị tại: `plans/edgeguard-nids-academic-reporting-and-drive-sync/` (5 Phase từ 01 đến 05).
   - Trọng tâm: Soạn thảo Markdown SSOT, kiểm định nghiêm ngặt (Review Gate), chạy script tự động đổ dữ liệu vào các biểu mẫu Office của ThS. Phan Đình Duy (`.docx`, `.xlsx`, `.pptx`), đồng bộ thư mục [Nhóm 6 trên Google Drive](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz) đúng thời hạn từng tuần.

---

## 📚 Căn Cứ Học Thuật Từ Bài Giảng Trực Tiếp (Live Lecture SSOT Buổi 3)

Kế hoạch này được xây dựng bám sát 100% các chỉ đạo và quy định của ThS. Phan Đình Duy ghi chép tại `buoi_3_lecture.md`:

1. **Quy trình 4 giai đoạn chuẩn mực:** Đăng ký nhóm & đề tài (Tuần 1 - 3) -> Lập đề cương & kế hoạch chi tiết (Tuần 3) -> Báo cáo tuần định kỳ (Thứ Bảy hàng tuần) -> Báo cáo cuối kỳ và bảo vệ (09/12 & 16/12).
2. **Quy chuẩn Nghiên cứu tổng quan (Literature Review):**
   - Tối thiểu **4 tài liệu tham khảo**: Trong đó có ít nhất **2 bài báo quốc tế công bố trong vòng 3 đến 5 năm gần đây** (tính mới) kết hợp với các nghiên cứu/đồ án trong nước.
   - Thao tác trích dẫn chuẩn khoa học: Sử dụng Insert Citation của MS Word hoặc Zotero/EndNote, trích xuất đầy đủ Tác giả, Tiêu đề, Tạp chí/Hội nghị, Năm, Tập/Trang; hiển thị định dạng `[1]`, `[2]` trong văn bản và tự động sinh danh mục tài liệu tham khảo ở cuối.
   - Phương pháp phân tích: Tìm khoảng trống (Gap) -> Xác định bài toán tối ưu trên phần cứng nhúng biên thay vì chạy trên server mạnh.
3. **Mục tiêu 2 cấp độ:**
   - Mục tiêu chung: 4-5 dòng mô tả bài toán và ứng dụng thực tế.
   - Mục tiêu cụ thể: 3-4 gạch đầu dòng định lượng rõ: FPS, độ chính xác >90%, độ trễ suy luận, giới hạn tài nguyên.
4. **Giới hạn đề tài (Scope):** Thầy khẳng định Scope là "vòng kim cô" bảo vệ sinh viên khi nghiệm thu; hội đồng phản biện chỉ chấm điểm dựa trên những gì nhóm cam kết trong Scope.
5. **Chu trình Embedded AI 5 bước:**
   - Bước 1: Xác định bài toán & phần cứng đích (PC không GPU / Raspberry Pi / Docker giả lập).
   - Bước 2: Thu thập & tiền xử lý dữ liệu.
   - Bước 3: Huấn luyện mô hình Core (1D-CNN).
   - Bước 4: Tối ưu hóa mô hình (Model Optimization) - **Điểm nhấn quan trọng nhất**: Lượng tử hóa INT8 (float32 -> int8 nén kích thước 4x), Pruning, Distillation.
   - Bước 5: Triển khai & kiểm thử thực nghiệm định lượng.
6. **Hồ sơ nghiệm thu cuối kỳ:**
   - Nộp cả bản Word và bản PDF của báo cáo cuối kỳ (quy định nghiêm ngặt: **từ 30 đến 70 trang**, cấu trúc 5 chương).
   - Slide PowerPoint 16:9: Thuyết trình cô đọng đúng **10 phút** + 5-10 phút thảo luận.
   - Video demo: Bắt buộc từ **2 đến 5 phút** (phao cứu sinh khi demo trực tiếp gặp trục trặc).
   - Source code & Dataset: Tuyệt đối không upload dataset lớn nhiều GB lên Drive để tránh làm tràn dung lượng đồng bộ của giảng viên.
   - Đánh giá cuối kỳ: Báo cáo đồ án cuối kỳ kết hợp một bài thi trắc nghiệm online (thay cho thi tập trung tại lớp).

---

## 🏛️ Kiến Trúc Quản Trị Tài Liệu (Markdown-First SSOT)

Để đảm bảo kỷ luật tài liệu, chống sai lệch số liệu kỹ thuật và dễ dàng kiểm tra lịch sử Git:

```text
[1. Markdown SSOT]           ──> [2. Review Gate]             ──> [3. Automated Office Fill] ──> [4. Google Drive Sync]
  docs/academic/ (Flat SSOT)      Đối chiếu log thực nghiệm        Script Python tự động            Upload vào folder
                                  Rà soát Black typography         (python-docx, openpyxl,          Nhóm 6 trên Drive
                                   Loại trừ raw LaTeX & em dash      python-pptx)                    cho ThS. Phan Đình Duy
```

* **5 Biểu mẫu gốc của Giảng viên:** Lưu trữ tại `docs/templates/`:
  1. `1_mau_de_cuong_chi_tiet.docx` (25 KB)
  2. `2_ke_hoach_thuc_hien.xlsx` (78 KB)
  3. `3_mau_bao_cao_tuan.docx` (15 KB)
  4. `4_mau_bao_cao_do_an.docx` (31 KB)
  5. `5_mau_slide_bao_cao.pptx` (1.4 MB)
* **Phân định rõ Cấu trúc (Plan) và Thực thi (Execution):**
  - Giai đoạn hiện tại: Chốt cấu trúc phẳng tại `docs/academic/README.md` và mở Pull Request phê duyệt cấu trúc.
  - Bản thảo nháp nội dung Đề cương chi tiết và Kế hoạch 7 tuần được lưu tạm tại `tmp/draft_proposal/` để tham khảo khi bước vào Phase 01.
  - Khi bắt đầu thực thi từng Phase: Soạn thảo Markdown chính thức tại cấu trúc phẳng `docs/academic/`, chạy review nghiệm thu rồi mới sinh file Office để tải lên Google Drive. Tuyệt đối không khởi tạo tệp rỗng hay stub giả mạo.

---

## 📋 Lộ Trình 5 Phase Báo Cáo Học Thuật (5-Phase Academic Roadmap)

| # | Phase | Phụ trách chính | Mốc thời gian | Tệp biểu mẫu | Tiêu chí nghiệm thu (Gate) |
| :---: | :--- | :--- | :---: | :--- | :--- |
| **01** | [Proposal & 7-Week Schedule](./phase-01-proposal-and-semester-schedule.md) | Thanh & Cẩm | **Tuần 3** | File 1 (`.docx`) & File 2 (`.xlsx`) | `passed` ✅: Hoàn thiện bản thảo Markdown, xuất 2 tệp Office và đồng bộ Google Drive |
| **02** | [Weekly Progress Reports (Tuần 4 - 7)](./phase-02-weekly-progress-reports.md) | Thanh & Cẩm | **Thứ Bảy hàng tuần** | File 3 (`.docx`) & File 2 (`.xlsx`) | `in-progress` ⏳: Đã hoàn thành soạn thảo & biên dịch Tuần 4 - 7 (PR #20, #34, #39, #54 & #55), chuẩn bị hoàn tất nộp Drive |
| **03** | [Final Thesis Report (30 - 70 trang)](./phase-03-final-thesis-report-uit.md) | Thanh & Cẩm | **Tuần 7** (trước 08/12) | File 4 (`.docx` & `.pdf`) | `in-progress` ⏳: bản nháp Markdown 5 chương (PR #43); báo cáo 5 chương chuẩn UIT từ 30 đến 70 trang, 100% Black typography, số liệu khớp Phase 07 |
| **04** | [Presentation Slides & Demo Video](./phase-04-presentation-slides-and-demo-video.md) | Cẩm (lead) + Thanh | **Tuần 7** (trước 08/12; báo cáo 09/12 hoặc 16/12) | `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` & `EdgeGuard_Demo_1080p.mp4` | `in-progress` ⏳: Kịch bản demo 5 phút & hạ tầng replay hoàn tất (PR #32), đã quay bản nháp demo thực tế chưa lồng tiếng tại [`demo/Link_video_demo.txt`](../../demo/Link_video_demo.txt) ([Video Demo](https://aceteam-uit.vercel.app/l/u4a0B4)); slide 16:9 & lồng tiếng video hoàn thiện trước bảo vệ |
| **05** | [Packaging, Drive Archive & Defense Audit](./phase-05-final-submission-and-defense-audit.md) | Thanh & Cẩm | **Tuần 7 - 9** (nộp 08/12; báo cáo 09/12 hoặc 16/12) | ZIP package & Drive SSOT | Kiểm toán gói nén `25730067_25730013.zip` (<5MB) kèm SHA256, đồng bộ toàn bộ tài liệu lên Drive |

---

## ⚠️ Ràng Buộc & Quy Chuẩn Bắt Buộc

1. **Quy định ThS. Phan Đình Duy (Transcript & Lecture Buổi 3):**
   - Đề cương chi tiết và Kế hoạch thực hiện phải nộp ngay trong Tuần 3 để thầy đọc và góp ý riêng.
   - Báo cáo đồ án bắt buộc trong khoảng **từ 30 đến 70 trang** (không viết quá dài >100 trang, không viết dưới 30 trang).
   - Nộp cả file Word và file PDF của báo cáo cuối kỳ để phòng ngừa nhảy định dạng.
   - Không nộp source code kèm dataset nặng lên Google Drive làm tràn bộ nhớ của thầy; chỉ nộp báo cáo, slide, video và file tracking.
2. **Quy chế nội bộ (.agents/rules/work-rules.md):**
   - Tuyệt đối không dùng dấu gạch nối dài em dash: Chỉ dùng `-` hoặc `:`.
   - Tuyệt đối không dùng raw LaTeX dollar delimiters; dùng Unicode toán học (`≤`, `≥`, `≠`, `≈`, `×`, `→`) và code span `f(x)`.
   - Nghiêm cấm Agent tự ý convert sang PDF; việc chuyển đổi sang PDF là công việc độc quyền của User.

