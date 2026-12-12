---
phase: "02"
title: "Hệ Thống Báo Cáo Tiến Độ Tuần Định Kỳ (Tuần 4 - Tuần 7)"
status: passed
priority: P1
effort: "8h"
sprint: "Sprint 2 & Sprint 3 (11/11/2026 - 08/12/2026)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: ["01"]
---

# Phase 02: Hệ Thống Báo Cáo Tiến Độ Tuần Định Kỳ (Tuần 4 - Tuần 7)

> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Kế hoạch kỹ thuật song song:** [Phase 02 đến Phase 08 của Technical Plan](../edgeguard-nids-full-submit/plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Trách nhiệm chính trong Phase 02 | Mốc thời gian phụ trách |
| :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | - Soạn thảo báo cáo Tuần 6 (Hiện thực Scapy Sniffer & Ring Buffer).<br>- Soạn thảo báo cáo Tuần 7 (Ứng dụng Desktop Tray UI & Benchmark đối chứng).<br>- Duy trì và cập nhật script Python `generate_weekly_docx.py`. | Tuần 6 & Tuần 7 |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | - Soạn thảo báo cáo Tuần 4 (Trích xuất đặc trưng luồng mạng & chuẩn hóa log1p).<br>- Soạn thảo báo cáo Tuần 5 (Huấn luyện 1D-CNN Baseline & Lượng tử hóa INT8 ONNX).<br>- Cập nhật tiến độ tự đánh giá và tỷ lệ hoàn thành trên file Excel tracking. | Tuần 4 & Tuần 5 |

---

## 2. QUY TRÌNH NỘP BÁO CÁO TUẦN VÀO THỨ BẢY HÀNG TUẦN

Theo chỉ đạo của ThS. Phan Đình Duy tại Buổi 3: "Thứ bảy tuần sau các bạn sẽ gửi cho thầy báo cáo nội dung của phần đó... Báo cáo đó thầy có thể là đọc hay không đọc thì tùy thầy nhưng mà nó là một cái kênh để thầy nhắc nhở các bạn... và nếu cần thì thầy sẽ can thiệp hỗ trợ các bạn nếu cần."

Quy trình chuẩn hóa gồm 4 bước:
1. **Tổng hợp dữ liệu kỹ thuật từ Track 1:** Lấy log đo đạc thực tế, hình ảnh minh họa từ sprint tương ứng.
2. **Soạn thảo Markdown tại `docs/academic/` (Cấu trúc phẳng):** Tuân thủ 4 mục bắt buộc trong biểu mẫu của thầy:
   - Biểu mẫu gốc: `docs/templates/3_mau_bao_cao_tuan.docx` và các bản Markdown chuẩn `docs/academic/3.X-bao-cao-tuan-X.md` (`3.1-bao-cao-tuan-1.md` đến `3.7-bao-cao-tuan-7.md`).
   - Mục 1: Nội dung công việc trong tuần.
   - Mục 2: Phân công thực hiện (Ai làm gì, tỷ lệ đóng góp).
   - Mục 3: Báo cáo quá trình thực hiện (kèm ảnh chụp màn hình terminal/giao diện hoặc biểu đồ bằng cú pháp ảnh Markdown chuẩn trỏ tới tệp trong `docs/screenshots/` / `draft/edgeguard-app/reports/figures/` hoặc `[[Hình n.k: chú thích | đường_dẫn]]`, bảng số liệu thực nghiệm).
   - Mục 4: Dự kiến công việc tuần tiếp theo.
3. **Sinh file Word bằng script Python:** Chạy `python scripts/generate_weekly_docx.py <tuần>` để đổ nội dung (bao gồm bảng đa cột và hình ảnh) vào `docs/templates/3_mau_bao_cao_tuan.docx`, xuất ra `docs/weekly-reports/3.<tuần>-bao-cao-tuan-<tuần>.docx`.
4. **Cập nhật File Excel Tracking:** Mở file Excel kế hoạch của nhóm, điền ngày báo cáo thực tế và cột SV tự đánh giá ("100% Hoàn thành").
5. **Tải lên thư mục Nhóm 6 trên Google Drive:** Đưa file Word tuần và file Excel đã cập nhật lên Drive trước 23:59 thứ Bảy hàng tuần.

---

## 3. DANH MỤC CÁC BÁO CÁO TUẦN

| Tuần | Kỳ báo cáo | Nội dung báo cáo trọng tâm | Tệp Markdown SSOT | Tệp Office nộp Drive | Hạn nộp (thứ Bảy tuần sau) |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **04** | 11/11 - 17/11/2026 | Huấn luyện mô hình 1D-CNN Baseline FP32 & Lượng tử hóa INT8 | `docs/academic/3.4-bao-cao-tuan-4.md` | `Báo cáo tuần 4 - Nhóm 6.docx` | 21/11/2026 (ký: 14/11/2026) |
| **05** | 18/11 - 24/11/2026 | Huấn luyện 1D-CNN Baseline FP32 & Lượng tử hóa INT8 | `docs/academic/3.5-bao-cao-tuan-5.md` | `Báo cáo tuần 5 - Nhóm 6.docx` | 28/11/2026 (ký & PR #34: 28/11/2026) |
| **06** | 25/11 - 01/12/2026 | Hiện thực Scapy Sniffer, Ring Buffer và Desktop Tray UI | `docs/academic/3.6-bao-cao-tuan-6.md` | `Báo cáo tuần 6 - Nhóm 6.docx` | 05/12/2026 (ký: 01/12/2026; PR #39: 03/12/2026) |
| **07** | 02/12 - 08/12/2026 | Đo đạc thực nghiệm đối chứng định lượng & Bộ test suite | `docs/academic/3.7-bao-cao-tuan-7.md` | `Báo cáo tuần 7 - Nhóm 6.docx` | 12/12/2026 (hạn cuối kỳ 08/12; ký PR #55: 10/12/2026) |

> *Ghi chú thống nhất mốc ngày:* Bảng trên dùng quy tắc "thứ Bảy tuần sau" sau khi kỳ báo cáo kết thúc (`21/11`, `28/11`, `05/12`, `12/12/2026`, khớp đúng với câu trích dẫn từ Buổi 3 ở mục 2 và ngày ký Tuần 5 `28/11`, Tuần 6 `01/12`), tách biệt rõ với cột "Ngày báo cáo" trong [2-ke-hoach-thuc-hien.md](../../docs/academic/2-ke-hoach-thuc-hien.md) (`14/11`, `21/11`, `28/11`, `05/12` - mốc thứ Bảy nằm trong chính tuần đó).

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Hiện thực script `scripts/generate_weekly_docx.py` (chạy `python scripts/generate_weekly_docx.py <tuần>`, xuất `docs/weekly-reports/3.<tuần>-bao-cao-tuan-<tuần>.docx`).
- [x] Soạn thảo và nộp Báo cáo Tuần 4 (`docs/academic/3.4-bao-cao-tuan-4.md` & `docs/weekly-reports/3.4-bao-cao-tuan-4.docx`) + Cập nhật Excel.
- [x] Soạn thảo và nộp Báo cáo Tuần 5 (`docs/academic/3.5-bao-cao-tuan-5.md` & `docs/weekly-reports/3.5-bao-cao-tuan-5.docx`) + Cập nhật Excel.
- [x] Soạn thảo và nộp Báo cáo Tuần 6 (`docs/academic/3.6-bao-cao-tuan-6.md` & `docs/weekly-reports/3.6-bao-cao-tuan-6.docx`).
- [x] Soạn thảo Báo cáo Tuần 7 (`docs/academic/3.7-bao-cao-tuan-7.md` & `docs/weekly-reports/3.7-bao-cao-tuan-7.docx`, khởi tạo ở PR #54, bổ sung ảnh/bảng và xuất lại `.docx` ở PR #55).
- [x] Nộp Báo cáo Tuần 1 - 7 (`.docx`) + Cập nhật Excel lên thư mục Google Drive Nhóm 6.
