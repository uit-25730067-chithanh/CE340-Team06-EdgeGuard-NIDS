---
phase: "03"
title: "Biên Soạn & Nghiệm Thu Báo Cáo Đồ Án Chính Thức (30 - 70 Trang)"
status: superseded
priority: P0
effort: "12h"
sprint: "Sprint 4 (01/12/2026 - 08/12/2026)"
owner: "Bùi Thị Mỷ Cẩm (soạn toàn văn) & Đặng Chí Thanh"
dependencies: ["02"]
---

# Phase 03: Biên Soạn & Nghiệm Thu Báo Cáo Đồ Án Chính Thức (30 - 70 Trang)

> **[ARCHIVED / SUPERSEDED -> SSOT]:** Khung dàn ý, phân công và tiêu chí nghiệm thu của phase này đã được thay thế và hợp nhất về [Phase 09 của Technical Plan](../edgeguard-nids-full-submit/phase-09-academic-report-documentation.md) và [`plans/20261201-cam-report-and-slides/plan.md`](../20261201-cam-report-and-slides/plan.md). Tệp đầu ra chính thức duy nhất là `docs/CE340_Bao_cao_do_an.docx` (biên dịch từ `docs/academic/4-bao-cao-do-an.md`).
> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 03 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Khởi tạo cấu trúc tài liệu Word từ `docs/templates/4_mau_bao_cao_do_an.docx`.<br>- Biên soạn Chương 1 (Tổng quan về đề tài), Chương 3 (Phân tích và thiết kế hệ thống: Kiến trúc 5 tầng, Scapy Sniffer, Ring Buffer, Desktop Tray UI).<br>- Cấu hình Native Word TOC, canh chỉnh thụt đầu dòng 0.35 inch, giãn dòng 1.3, font Times New Roman 13pt. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Biên soạn Chương 2 (Cơ sở lý thuyết: Mạng 1D-CNN, Lượng tử hóa INT8, ONNX Runtime CPU, CIC-IDS2017).<br>- Biên soạn Chương 4 (Kết quả thực nghiệm: Biểu đồ đối chứng 4 chỉ số Latency, RAM, CPU, Accuracy, ma trận nhầm lẫn).<br>- Biên soạn Chương 5 (Kết luận và hướng phát triển) và Danh mục tài liệu tham khảo chuẩn IEEE. | 50% |

---

## 2. QUY CHUẨN BÁO CÁO TỪ GIẢNG VIÊN & KHOA (TRANSCRIPT BUỔI 3)

* **Dung lượng quy định:** Bắt buộc từ **30 trang đến 70 trang** (ThS. Phan Đình Duy nhấn mạnh: "Ít nhất 30 trang, nhiều nhất là 70 trang... chắt lọc lại, đọc lại, sửa lại theo ý của mình").
* **Định dạng bàn giao:** Bắt buộc nộp cả **file Word (.docx)** và **file PDF (.pdf)** vào thư mục Nhóm 6 trên Google Drive để tránh bị nhảy trang, vỡ định dạng khi mở trên các máy tính khác nhau.
* **Cấu trúc 5 chương chuẩn:**
  1. Trang bìa, Bìa lót, Lời cảm ơn, Nhận xét GVHD, Tóm tắt đề tài.
  2. Mục lục, Danh mục hình vẽ, Danh mục bảng biểu.
  3. **Chương 1:** Tổng quan về đề tài (Tính cấp thiết, mục tiêu, phạm vi, giải pháp, cấu trúc báo cáo).
  4. **Chương 2:** Cơ sở lý thuyết (Kiến trúc Edge AI, tối ưu hóa mạng nơ-ron, giao thức mạng, khoảng 5-8 trang).
  5. **Chương 3:** Phân tích và thiết kế hệ thống (Kiến trúc chi tiết, tiền xử lý đặc trưng, 1D-CNN INT8, Scapy Sniffer, Tray UI - phần trọng tâm nhất).
  6. **Chương 4:** Kết quả thực nghiệm (Môi trường triển khai, biểu đồ đo lường benchmark định lượng, so sánh đối chứng FP32 vs INT8).
  7. **Chương 5:** Kết luận và hướng phát triển (Đánh giá hoàn thành mục tiêu, hạn chế, hướng mở rộng).
  8. Tài liệu tham khảo & Phụ lục.

---

## 3. BIÊN GIỚI XUẤT FILE & PHÂN ĐỊNH TRÁCH NHIỆM

* **Trách nhiệm của Agent:**
  - Soạn thảo nội dung bản thảo Markdown hoàn chỉnh tại `docs/academic/4-bao-cao-do-an.md`.
  - Biên dịch trực tiếp sang tệp Word chính thức `docs/CE340_Bao_cao_do_an.docx` theo biểu mẫu `docs/templates/4_mau_bao_cao_do_an.docx` (không còn sử dụng đường dẫn cũ `docs/formal-artifacts/`).
  - Nhúng đầy đủ sơ đồ vector, hình ảnh minh chứng thực tế từ `reports/figures/` và `docs/screenshots/`.
* **Trách nhiệm độc quyền của User:**
  - Mở file Word trên Microsoft Word để kiểm tra bố cục trang cuối cùng.
  - Thực hiện xuất/chuyển đổi sang file PDF (`Báo cáo đồ án môn học - Nhóm 6.pdf`). Tuyệt đối cấm Agent tự ý chạy các công cụ chuyển đổi sang PDF.
  - Tải cả 2 file (.docx và .pdf) lên thư mục Nhóm 6 trên Google Drive trước thời hạn báo cáo.

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Soạn thảo bản thảo Markdown chi tiết 5 chương của báo cáo đồ án tại `docs/academic/4-bao-cao-do-an.md` (PR #43 & PR #53).
- [x] Rà soát số liệu thực nghiệm khớp 100% với log đo đạc thực tế tại Phase 07 Technical Plan.
- [x] Sinh file Word chính thức (`docs/CE340_Bao_cao_do_an.docx`) đạt dung lượng 30 - 70 trang theo biểu mẫu cập nhật Buổi 7 (PR #53).
- [x] Kiểm tra mục lục động Native Word TOC/LOF/LOT, trích dẫn IEEE XML và footnote chân trang trực tiếp trên Word.
- [x] Bàn giao file Word cho User kiểm tra và chuyển đổi thủ công sang `CE340_Bao_cao_do_an.pdf`.
- [x] Xác nhận đã nộp cả 2 file Word và PDF (`4. Báo cáo đồ án - Nhóm 6.docx/.pdf`) lên Google Drive Nhóm 6.
