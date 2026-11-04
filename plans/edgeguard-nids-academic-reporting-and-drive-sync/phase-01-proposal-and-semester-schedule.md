---
phase: "01"
title: "Đề Cương Chi Tiết & Bảng Kế Hoạch 10 Tuần Đồ Án (Tuần 3)"
status: in-progress
priority: P0
effort: "6h"
sprint: "Sprint 1 (22/10/2026 - 28/10/2026) & Sprint 2 (29/10/2026 - 11/11/2026)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: []
---

# Phase 01: Đề Cương Chi Tiết & Bảng Kế Hoạch 10 Tuần Đồ Án (Tuần 3)

> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Kế hoạch kỹ thuật song song:** [Phase 00 & Phase 01 của Technical Plan](../edgeguard-nids-full-submit/plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (Nhóm 6 - 50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 01 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Khởi tạo và chuẩn hóa bản thảo Markdown Đề cương chi tiết `docs/proposal/proposal.md` và Kế hoạch 10 tuần `docs/proposal/plan-schedule.md`.<br>- Vẽ sơ đồ khối giải pháp kiến trúc tổng thể đưa vào đề cương.<br>- Viết script Python `scripts/generate_proposal_docx.py` và `scripts/update_schedule_xlsx.py` để tự động hóa đổ dữ liệu sang Office. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Tổng hợp và trích dẫn 2 bài báo quốc tế (CIC-IDS2017, TinyML NIDS) và 2 nghiên cứu trong nước về phát hiện xâm nhập bằng Deep Learning.<br>- Xác định định lượng các mốc tuần cho quá trình huấn luyện 1D-CNN, lượng tử hóa INT8 và benchmark thực nghiệm.<br>- Rà soát tính chính xác của các chỉ số tài nguyên biên (RAM ≤ 10MB, latency < 2ms/flow). | 50% |

---

## 2. BỐI CẢNH & YÊU CẦU TỪ GIẢNG VIÊN

* ThS. Phan Đình Duy yêu cầu toàn bộ các nhóm hoàn thiện và nộp 2 tệp đầu tiên vào thư mục nhóm trên Google Drive:
  1. `1. Mẫu Đề cương chi tiết CITD CE340.docx`: Trình bày tổng quan, tính cấp thiết, phương pháp, 5 nội dung chính, giới hạn đề tài, kết quả mong đợi và bảng tiến độ thực hiện.
  2. `2. Kế hoạch thực hiện đồ án, chuyên đề.xlsx`: Bảng phân bổ 10 tuần, thiết lập các mốc báo cáo và cột đánh giá mức độ hoàn thành.
* Thầy sẽ đọc trực tiếp đề cương trên Google Drive để góp ý riêng cho từng nhóm nhằm định hình phạm vi nghiên cứu phù hợp với thời lượng môn học.

---

## 3. CÁC BƯỚC THỰC HIỆN CHI TIẾT

### Bước 1: Soạn thảo bản thảo Markdown SSOT
- Đề cương chi tiết: [`docs/proposal/proposal.md`](../../docs/proposal/proposal.md)
- Kế hoạch 10 tuần: [`docs/proposal/plan-schedule.md`](../../docs/proposal/plan-schedule.md)

### Bước 2: Review Gate & Nghiệm thu nội dung Markdown
- Kiểm tra tính chặt chẽ của các đề mục, không có lỗi ngữ pháp lớn, tuyệt đối không dùng dấu gạch nối dài em dash hay raw LaTeX `$`.
- Xác nhận các thông tin định danh: Nhóm 6, MSSV 25730067 (Thanh), MSSV 25730013 (Cẩm), GVHD ThS. Phan Đình Duy.

### Bước 3: Hiện thực Script Python đổ dữ liệu vào file Office gốc
- Tận dụng `python-docx` để đọc mẫu `docs/templates/1_mau_de_cuong_chi_tiet.docx`, thay thế các trường thông tin và lưu ra `docs/formal-artifacts/Đề cương chi tiết CITD CE340 - Nhóm 6.docx`.
- Tận dụng `openpyxl` để đọc mẫu `docs/templates/2_ke_hoach_thuc_hien.xlsx`, cập nhật thông tin nhóm, 10 dòng tuần và lưu ra `docs/formal-artifacts/Kế hoạch thực hiện đồ án, chuyên đề - Nhóm 6.xlsx`.

### Bước 4: Đồng bộ lên Google Drive Nhóm 6
- Tải 2 tệp hoàn chỉnh từ `docs/formal-artifacts/` lên thư mục [Nhóm 6 trên Google Drive](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz).

---

## 4. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Tải và lưu trữ 5 file biểu mẫu gốc của ThS. Phan Đình Duy vào `docs/templates/`.
- [x] Soạn thảo bản thảo Markdown Đề cương chi tiết tại `docs/proposal/proposal.md`.
- [x] Soạn thảo bản thảo Markdown Kế hoạch 10 tuần tại `docs/proposal/plan-schedule.md`.
- [ ] User rà soát và phê duyệt nội dung bản thảo Markdown.
- [ ] Viết và chạy script `scripts/generate_proposal_docx.py`.
- [ ] Viết và chạy script `scripts/update_schedule_xlsx.py`.
- [ ] Xác minh 2 tệp Office trong `docs/formal-artifacts/` mở được bình thường, không vỡ bảng.
- [ ] Tải 2 file lên thư mục Google Drive Nhóm 6 và kiểm tra tính toàn vẹn.
