# Quản Trị Tài Liệu Học Thuật (Academic Documentation SSOT)

Thư mục lưu trữ toàn bộ tài liệu học thuật dạng Markdown đóng vai trò là **Nguồn chân lý duy nhất (Single Source of Truth - SSOT)** cho đồ án môn học **CE340 (Trí tuệ nhân tạo cho hệ thống nhúng)**. Mọi biểu mẫu Office (`.docx`, `.xlsx`, `.pptx`) nộp giảng viên hoặc tải lên Google Drive đều được biên dịch tự động từ các tệp Markdown tại đây.

---

## 1. Nguyên Tắc Cấu Trúc Phẳng (Flat Architecture)

Toàn bộ tài liệu học thuật được tổ chức phẳng trực tiếp trong `docs/academic/`, thống nhất xuyên suốt thông số kiến trúc cuối kỳ (`15` đặc trưng trích xuất -> `13` chiều đầu vào `[1, 13]`, `EdgeCNN` `7.602` tham số, FP32 `31,66 KB` -> INT8 `15,61 KB`, ngưỡng `3` luồng/`3,0s`, `3` trạng thái khay hệ thống + `FirewallBlocker`, `18` slide và Video Demo 2K `2:01`):

```text
docs/academic/
├── README.md                      # Chỉ dẫn trung tâm, quy ước đặt tên & ma trận phân vai
├── 1-de-cuong-chi-tiet.md         # Đề cương chi tiết đã ký ngày 05/11/2026 (bảo toàn nguyên bản)
├── 1_de_cuong_chi_tiet.docx       # Đề cương chi tiết bản Word UIT đã ký ngày 05/11/2026
├── 2-ke-hoach-thuc-hien.md        # Kế hoạch thực hiện 7 tuần (SSOT Markdown)
├── 2-ke-hoach-thuc-hien.xlsx      # Bảng kế hoạch thực hiện 7 tuần biểu mẫu Excel
├── 3.1-bao-cao-tuan-1.md          # Báo cáo tiến độ Tuần 1 (nguyên bản + 3.1-bao-cao-tuan-1.docx)
├── 3.2-bao-cao-tuan-2.md          # Báo cáo tiến độ Tuần 2 (nguyên bản + 3.2-bao-cao-tuan-2.docx)
├── 3.3-bao-cao-tuan-3.md          # Báo cáo tiến độ Tuần 3 (nguyên bản + 3.3-bao-cao-tuan-3.docx)
├── 3.4-bao-cao-tuan-4.md          # Báo cáo tiến độ Tuần 4 (nguyên bản + 3.4-bao-cao-tuan-4.docx)
├── 3.5-bao-cao-tuan-5.md          # Báo cáo tiến độ Tuần 5 (nguyên bản + 3.5-bao-cao-tuan-5.docx)
├── 3.6-bao-cao-tuan-6.md          # Báo cáo tiến độ Tuần 6 (nguyên bản + 3.6-bao-cao-tuan-6.docx)
├── 3.7-bao-cao-tuan-7.md          # Báo cáo tiến độ Tuần 7 (PR #54, kèm hình/bảng & 3.7-bao-cao-tuan-7.docx tại PR #55)
├── 4-bao-cao-do-an.md             # Báo cáo đồ án 5 chương toàn văn (đang hoàn thiện ở PR #53)
└── 5-slide-bao-cao.md             # Đặc tả 18 slide bảo vệ (15 chính + 3 phụ lục Q&A, PR #52)
```

> [!NOTE]
> **Hiện Trạng Thực Thi (Execution Status):**  
> Giữ nguyên bản đã ký của Đề cương chi tiết ([`1-de-cuong-chi-tiet.md`](./1-de-cuong-chi-tiet.md) & [`1_de_cuong_chi_tiet.docx`](./1_de_cuong_chi_tiet.docx), ký ngày `05/11/2026`) và nội dung đã nộp của các báo cáo Tuần 1 - 6 ([`3.1`](./3.1-bao-cao-tuan-1.md) đến [`3.6`](./3.6-bao-cao-tuan-6.md)); riêng bản cập nhật đồng bộ hồ sơ nằm ở [`docs/topic-proposal.md`](../topic-proposal.md) (không mang chữ ký). Kế hoạch thực hiện ([`2-ke-hoach-thuc-hien.md`](./2-ke-hoach-thuc-hien.md) & [`2-ke-hoach-thuc-hien.xlsx`](./2-ke-hoach-thuc-hien.xlsx)) cùng Báo cáo Tuần 7 ([`3.7-bao-cao-tuan-7.md`](./3.7-bao-cao-tuan-7.md)) và toàn bộ `../weekly-reports/3.1..3.7-bao-cao-tuan-*.docx` đã được đồng bộ bằng `scripts/generate_weekly_docx.py`. Cuốn Báo cáo đồ án 5 chương ([`4-bao-cao-do-an.md`](./4-bao-cao-do-an.md)) đang được hoàn thiện trên PR #53, và bộ Slide thuyết trình `18` trang đã hoàn thiện tại `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (PR #52).

---

## 2. Ma Trận Ánh Xạ Biểu Mẫu, Script Biên Dịch & Phân Công

Nhóm hoạt động theo cơ chế phối hợp chéo linh hoạt (50% - 50% Flexible Cross-Functional Pairing):

| STT | Biểu mẫu gốc (`docs/templates/`) | Tệp Markdown SSOT & Script biên dịch | Phụ trách | Mục tiêu & Sản phẩm đầu ra |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `1_mau_de_cuong_chi_tiet.docx` | `1-de-cuong-chi-tiet.md` & `1_de_cuong_chi_tiet.docx` (bản ký `05/11/2026`) | **Thanh** & **Cẩm** | Đề cương chi tiết 7 mục chuẩn UIT bảo toàn nguyên trạng bản đã ký. |
| **2** | `2_ke_hoach_thuc_hien.xlsx` | `2-ke-hoach-thuc-hien.md` (cập nhật đồng bộ Excel) | **Thanh** & **Cẩm** | Kế hoạch thực hiện 7 tuần và trạng thái nghiệm thu cập nhật đến `10/12/2026`. |
| **3** | `3_mau_bao_cao_tuan.docx` | `3.1..3.7-bao-cao-tuan-*.md` + `scripts/generate_weekly_docx.py` | **Cẩm** & **Thanh** | Báo cáo tiến độ tuần nộp Drive (`3.1..3.6` giữ nội dung nguyên bản, `3.7` kèm hình/bảng, dựng `.docx` chuẩn XML tại `docs/weekly-reports/`). |
| **4** | `4_mau_bao_cao_do_an.docx` | `4-bao-cao-do-an.md` (biên dịch `.docx` ở PR #53) | **Cẩm** & **Thanh** | Cuốn báo cáo đồ án 5 chương chuẩn UIT (độ dài `30 - 70` trang). |
| **5** | `5_mau_slide_bao_cao.pptx` | `5-slide-bao-cao.md` + `scripts/generate_slides_pptx.py` | **Cẩm** & **Thanh** | Bộ `18` Slide 16:9 (`15` chính + `3` phụ lục Q&A), bài nói `10:21` và Video Demo 2K `2:01`. |

---

## 3. Quy Ước Đặt Tên Cho Mục 3 (Báo Cáo Tuần)

Do đồ án kéo dài **7 tuần** (kèm đợt nghiệm thu Tuần 8-9), báo cáo từng tuần dùng định dạng chung của [`3.1-bao-cao-tuan-1.md`](./3.1-bao-cao-tuan-1.md) trở đi (`## 1..4` kèm bảng thành viên, bảng tổng hợp hoặc gạch đầu dòng chuẩn biểu mẫu và hình minh họa cho báo cáo tuần 7) và được biên dịch hàng loạt qua `python3 scripts/generate_weekly_docx.py <tuần>`:
- Tuần 1 đến Tuần 6 (`3.1-bao-cao-tuan-1.md` .. `3.6-bao-cao-tuan-6.md`): Bảo toàn nội dung bản đã ký/nộp trong kỳ, chỉ biên dịch lại `.docx` bằng `generate_weekly_docx.py` để thống nhất định dạng bảng/ô (`w:vAlign="center"`, `w:tblLayout="fixed"`).
- Tuần 7 (`3.7-bao-cao-tuan-7.md`): Khởi tạo trên PR #54, bổ sung hình chụp/bảng thực nghiệm Wi-Fi, đo xả pin và xuất `.docx` bằng `generate_weekly_docx.py` trên PR #55.

---

## 4. Tiêu Chuẩn Học Thuật & Kỷ Luật Tài Liệu

Mọi tệp tài liệu trong thư mục này bắt buộc tuân thủ:
1. **Quy chuẩn văn phong UIT (Anti-AI Hallmarks):**
   - Tuyệt đối không dùng dấu gạch ngang dài em-dash, chỉ sử dụng dấu gạch nối chuẩn (`-`) hoặc dấu hai chấm (`:`).
   - Tuyệt đối không dùng ký pháp LaTeX thô (`$`), sử dụng ký tự Unicode toán học chuẩn (`≤`, `≥`, `≠`, `≈`, `×`, `→`) hoặc khối inline code `f(x)`.
2. **Quy tắc trích dẫn chuẩn khoa học (Literature Review):**
   - Tối thiểu 4 tài liệu tham khảo (Đề cương giữ 6 công trình IEEE/MDPI nền tảng; Báo cáo tổng kết đồ án mở rộng đầy đủ 15 nguồn IEEE kèm trường `CITATION` gốc trong XML Word).
   - Trích dẫn dạng `[1]`, `[2]` trong nội dung văn bản.
3. **Quy trình Review Pull Request:**
   - Mọi chỉnh sửa nội dung tài liệu bắt buộc tạo nhánh tính năng và mở Pull Request để thành viên còn lại review chéo, kiểm tra `doc_scout.py` và `verify_final.py` (`7/7` tầng) trước khi merge vào `main`.

---

## 5. Quy Chuẩn Học Thuật & Kỹ Thuật Định Dạng Office

### 5.1. Căn Cứ Thể Thức & Quy Định Đồ Án

1. **Hình học trang & Typography (Nghị định 30/2020/NĐ-CP & Biểu mẫu UIT):**
   - **Báo cáo đồ án (`4_mau_bao_cao_do_an.docx`):** Khổ giấy A4, bảo toàn 10 sections theo biểu mẫu Buổi 7, lề chuẩn `Left 3.5cm, Right 2.0cm, Top 3.0cm, Bottom 3.5cm`, viền bìa `thinThickSmallGap`, phông `Times New Roman`, thân bài `Normal` căn đều hai bên (`Justified`), 100% màu chữ Đen (`#000000`).
   - **Đề cương (`1_mau_de_cuong_chi_tiet.docx`) & Báo cáo tuần (`3_mau_bao_cao_tuan.docx`):** Bảo toàn bảng đầu trang, khung chữ ký, lề và kiểu chữ `Times New Roman` từ biểu mẫu của ThS. Phan Đình Duy.
   - **Chống vỡ trang bảng (`OpenXML`):** Nhúng `<w:cantSplit/>` cho từng dòng bảng dữ liệu và `<w:tblHeader/>` cho dòng tiêu đề bảng.
2. **Quy chuẩn Slide thuyết trình & Hồ sơ nghiệm thu:**
   - Slide báo cáo tỷ lệ 16:9 widescreen, cấu trúc **18 slide** (`15` slide trình bày trong `~10` phút + `3` slide phụ lục Q&A), Video Demo 2K `2:01`.
   - Kiểm toán toàn vẹn gói nộp `submit/25730067_25730013.zip` qua `verify_final.py` và `build_submit_package.py`.
3. **Quy định xuất tệp PDF:**
   - Việc chuyển đổi sang định dạng PDF là nhiệm vụ độc quyền của sinh viên trên Microsoft Word sau khi kiểm tra ngắt trang thực tế; các script biên dịch chỉ xuất `.docx` / `.xlsx` / `.pptx`.

### 5.2. Ma Trận Hướng Dẫn Kỹ Thuật Khi Xuất Bản Sang Office

| Thành phần văn bản | Cú pháp Markdown nguồn | Quy chuẩn khi render sang Office (`.docx` / `.pptx`) | Căn cứ quy chuẩn |
| :--- | :--- | :--- | :--- |
| **Đoạn văn thân bài** | Đoạn văn thuần, xuống dòng kép | Times New Roman, canh đều Justified (báo cáo đồ án) hoặc chuẩn biểu mẫu, màu `#000000`. | Nghị định 30/2020/NĐ-CP & Quy định UIT |
| **Bảng biểu kỹ thuật** | Bảng Markdown GFM (`---:` cho số liệu) | Header xám/xanh đậm chữ đậm, tự co giãn độ rộng cột theo nội dung, nhúng `<w:cantSplit/>`. | Chuẩn OpenXML ECMA-376 |
| **Hình ảnh minh họa** | Cú pháp ảnh Markdown hoặc thẻ `[[Hình ...]]` | Tự co giãn tỷ lệ vừa khổ giấy, căn giữa, kèm chú thích in nghiêng gắn `keep_with_next`. | `weekly_docx_lib.py` & `report_docx_blocks.py` |
| **Công thức & Chỉ số** | Ký tự Unicode (`≤`, `≥`, `≠`, `×`, `→`) hoặc inline code | Giữ nguyên ký tự Unicode; tuyệt đối không dùng ký pháp raw LaTeX dollar (`$`). | Quy định văn phong UIT |
| **Báo cáo tuần & Đề cương** | Tệp Markdown đề cương / báo cáo tuần | Đổ vào `1_mau_de_cuong_chi_tiet.docx` / `3_mau_bao_cao_tuan.docx`, chạy verify 100% nội dung. | Biểu mẫu ThS. Phan Đình Duy |
| **Kế hoạch 7 tuần** | `2-ke-hoach-thuc-hien.md` | Đồng bộ nội dung và tỷ lệ phần trăm vào `2-ke-hoach-thuc-hien.xlsx`. | Biểu mẫu ThS. Phan Đình Duy |
