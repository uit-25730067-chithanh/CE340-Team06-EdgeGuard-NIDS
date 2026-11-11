---
phase: "01"
title: "Đề Cương Chi Tiết & Bảng Kế Hoạch 7 Tuần Đồ Án (Tuần 3)"
status: passed
priority: P0
effort: "6h"
sprint: "Sprint 1 & Sprint 2 (21/10/2026 - 10/11/2026 | Tuần 1 - 3)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: []
---

# Phase 01: Đề Cương Chi Tiết & Bảng Kế Hoạch 7 Tuần Đồ Án (Tuần 3)

> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Kế hoạch kỹ thuật song song:** [Phase 00 & Phase 01 của Technical Plan](../edgeguard-nids-full-submit/plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  
> **Căn cứ bài giảng trực tiếp:** `buoi_3_lecture.md` (Mục 2, 3, 4)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 01 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Soạn thảo cấu trúc Đề cương chi tiết và Kế hoạch 7 tuần.<br>- Xây dựng sơ đồ khối kiến trúc hệ thống 5 tầng (Traffic -> Scapy -> 15 đặc trưng -> ONNX INT8 -> Tray UI).<br>- Viết script Python `scripts/generate_proposal_docx.py` và `scripts/update_schedule_xlsx.py` để tự động hóa đổ dữ liệu sang Office. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Tổng hợp và trích dẫn tối thiểu 4 tài liệu tham khảo: 2 bài báo quốc tế (CIC-IDS2017, TinyML NIDS công bố trong 3-5 năm gần đây) và 2 nghiên cứu trong nước.<br>- Chuẩn hóa mục tiêu 2 cấp độ: Mục tiêu chung (4-5 dòng) và mục tiêu cụ thể định lượng (F1 ≥ 95.0%, latency < 1.5ms/flow, RAM ≤ 10MB) bám sát các ngưỡng kỹ thuật trong `src/config.py` và `architecture.md`.<br>- Xác lập "vòng kim cô" Giới hạn đề tài (Scope): Card mạng Wi-Fi, CPU máy tính không GPU, phát hiện PortScan/SYN Scan. | 50% |

---

## 2. BỐI CẢNH & QUY CHUẨN TỪ THS. PHAN ĐÌNH DUY (BUỔI 3)

1. **Hai tài liệu khởi đầu bắt buộc:**
   - `1. Mẫu Đề cương chi tiết CITD CE340.docx`: Trình bày tổng quan, 4 tài liệu tham khảo, tính cấp thiết, mục tiêu 2 cấp độ, phương pháp, 5 nội dung chính, Scope giới hạn, kết quả mong đợi và bảng tiến độ thực hiện.
   - `2. Kế hoạch thực hiện đồ án, chuyên đề.xlsx`: Bảng phân bổ 7 tuần, có cột SV tự đánh giá và GV đánh giá để theo dõi tiến độ hằng tuần, chống dồn việc chạy deadline tuần cuối.
2. **Quy chuẩn trích dẫn khoa học (Insert Citation):** Sử dụng tính năng trích dẫn Insert Citation của MS Word hoặc Zotero/EndNote với đủ thông tin Tác giả, Tiêu đề, Tạp chí, Năm, Tập/Trang; hiển thị dạng `[1]`, `[2]` trong văn bản và xuất danh mục tài liệu tham khảo tự động ở cuối.
3. **Ý nghĩa của Scope (Giới hạn đề tài):** Thầy nhấn mạnh Scope là "vòng kim cô" bảo vệ nhóm khi bảo vệ đồ án; hội đồng phản biện chỉ chấm điểm dựa trên những gì đã cam kết trong Scope.

---

## 3. CÁC BƯỚC THỰC HIỆN CHI TIẾT

> **Lưu ý phân định Cấu trúc vs Thực thi:** Ở giai đoạn hiện tại (Sprint 1), nhóm mới chốt Cấu trúc kế hoạch (Planning). Khi Phase 01 chính thức bắt đầu thực thi, nhóm sẽ thực hiện tuần tự các bước sau:

### Bước 1: Khởi tạo bản thảo Markdown SSOT từ nháp
- Lấy bản thảo nháp từ `tmp/draft_proposal/` chuyển vào cấu trúc phẳng `docs/academic/`:
  + `docs/academic/1-de-cuong-chi-tiet.md`
  + `docs/academic/2-ke-hoach-thuc-hien.md`
- Bổ sung đầy đủ 4 trích dẫn khoa học IEEE và sơ đồ khối kiến trúc giải pháp.

### Bước 2: Review Gate & Nghiệm thu nội dung Markdown
- Kiểm tra tính chặt chẽ của các đề mục, không có lỗi ngữ pháp lớn, tuyệt đối không dùng dấu gạch nối dài em dash hay raw LaTeX `$`.
- Xác nhận các thông tin định danh: Nhóm sinh viên Đặng Chí Thanh (MSSV `25730067`) và Bùi Thị Mỷ Cẩm (MSSV `25730013`), GVHD ThS. Phan Đình Duy (Lớp CE340.G12.LT.TTNT, thư mục Google Drive Nhóm 6).

### Bước 3: Hiện thực Script Python đổ dữ liệu vào file Office gốc
- Tận dụng `python-docx` để đọc mẫu `docs/templates/1_mau_de_cuong_chi_tiet.docx`, thay thế các trường thông tin và lưu ra `docs/formal-artifacts/Đề cương chi tiết CITD CE340 - Nhóm 6.docx`.
- Tận dụng `openpyxl` để đọc mẫu `docs/templates/2_ke_hoach_thuc_hien.xlsx`, cập nhật thông tin nhóm, 7 dòng tuần và lưu ra `docs/formal-artifacts/Kế hoạch thực hiện đồ án, chuyên đề - Nhóm 6.xlsx`.

### Bước 4: Đồng bộ lên Google Drive Nhóm 6
- Tải 2 tệp hoàn chỉnh từ `docs/formal-artifacts/` lên thư mục [Nhóm 6 trên Google Drive](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz).

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Tải và lưu trữ 5 file biểu mẫu gốc của ThS. Phan Đình Duy vào `docs/templates/`.
- [x] Lập cấu trúc Kế hoạch Báo cáo song song và mở Pull Request phê duyệt kế hoạch.
- [x] Phê duyệt kế hoạch và kích hoạt Phase 01.
- [x] Soạn thảo và nghiệm thu bản thảo Markdown tại `docs/academic/`.
- [x] Đồng bộ tệp Đề cương chi tiết `1_de_cuong_chi_tiet.docx` chuẩn layout Google Drive.
- [x] Đồng bộ bảng kế hoạch thực hiện `2_ke_hoach_thuc_hien.xlsx`.
- [x] Xác minh 2 tệp Office trong `docs/academic/` mở được bình thường, không vỡ bảng.
- [x] Tải 2 file lên thư mục Google Drive Nhóm 6 và kiểm tra tính toàn vẹn.

