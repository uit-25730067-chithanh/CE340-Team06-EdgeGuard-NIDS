# Quản Trị Tài Liệu Học Thuật (Academic Documentation SSOT)

Thư mục lưu trữ toàn bộ tài liệu học thuật dạng Markdown đóng vai trò là **Nguồn chân lý duy nhất (Single Source of Truth - SSOT)** cho đồ án môn học **CE340 (Trí tuệ nhân tạo cho hệ thống nhúng)**. Mọi biểu mẫu Office (.docx, .xlsx, .pptx) nộp giảng viên hoặc tải lên Google Drive đều được biên dịch tự động từ các tệp Markdown tại đây.

---

## 1. Nguyên Tắc Cấu Trúc Phẳng (Flat Architecture)

Để tối ưu hóa trải nghiệm quản trị, tránh phân mảnh và không sinh thư mục con lồng nhau không cần thiết, toàn bộ tài liệu học thuật được tổ chức theo cấu trúc phẳng trực tiếp trong `docs/academic/`:

```text
docs/academic/
├── README.md                      # Chỉ dẫn trung tâm, quy ước đặt tên & ma trận phân vai
├── 1-de-cuong-chi-tiet.md         # Ánh xạ từ docs/templates/1_mau_de_cuong_chi_tiet.docx
├── 2-ke-hoach-thuc-hien.md        # Ánh xạ từ docs/templates/2_ke_hoach_thuc_hien.xlsx
├── 3-mau-bao-cao-tuan.md          # Biểu mẫu gốc Báo cáo tuần (docs/templates/3_mau_bao_cao_tuan.docx)
├── 4-bao-cao-do-an.md             # Ánh xạ từ docs/templates/4_mau_bao_cao_do_an.docx (30 - 70 trang)
└── 5-slide-bao-cao.md             # Ánh xạ từ docs/templates/5_mau_slide_bao_cao.pptx (16:9 bảo vệ 10 phút)
```

> [!NOTE]
> **Nguyên tắc Khởi tạo Cấu trúc (Structure Scaffolding Policy):**  
> Ở giai đoạn này, PR chỉ khởi tạo duy nhất tệp `README.md` để chốt quy ước kiến trúc phẳng và ma trận phân vai SSOT. Nhóm kiên quyết **không khởi tạo tệp rỗng (empty stub) hay tệp giả mạo**. Các tệp Markdown nội dung sẽ được tạo kèm dữ liệu thật trong từng Phase thực thi tương ứng bám sát lộ trình tại `plans/edgeguard-nids-academic-reporting-and-drive-sync/`.

---

## 2. Ma Trận Ánh Xạ Biểu Mẫu & Phân Công Trách Nhiệm

Nhóm hoạt động theo cơ chế phối hợp chéo linh hoạt (50% - 50% Flexible Pairing):

| STT | Biểu mẫu gốc (`docs/templates/`) | Tệp Markdown SSOT dự kiến | Phụ trách chính | Phối hợp / Review | Mục tiêu & Sản phẩm đầu ra |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `1_mau_de_cuong_chi_tiet.docx` | **1-de-cuong-chi-tiet.md** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Đề cương chi tiết 7 mục chuẩn UIT: Scope đề tài, tối thiểu 4 tài liệu tham khảo IEEE, mục tiêu 2 cấp độ và sơ đồ kiến trúc. |
| **2** | `2_ke_hoach_thuc_hien.xlsx` | **2-ke-hoach-thuc-hien.md** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Kế hoạch thực hiện 10 tuần, phân bổ công việc theo tuần và đồng bộ trạng thái nghiệm thu. |
| **3** | `3_mau_bao_cao_tuan.docx` | **3-mau-bao-cao-tuan.md** | **Bùi Thị Mỷ Cẩm** | Đặng Chí Thanh | Báo cáo tiến độ tuần định kỳ nộp thứ Bảy hàng tuần lên Google Drive Nhóm 6, kèm log thực nghiệm. |
| **4** | `4_mau_bao_cao_do_an.docx` | **4-bao-cao-do-an.md** | **Đặng Chí Thanh** (Lead) | Bùi Thị Mỷ Cẩm (Co-lead) | Cuốn báo cáo đồ án 5 chương chuẩn UIT (độ dài 30 - 70 trang), 100% Black typography, số liệu khớp Phase 07. |
| **5** | `5_mau_slide_bao_cao.pptx` | **5-slide-bao-cao.md** | **Bùi Thị Mỷ Cẩm** (Lead) | Đặng Chí Thanh (Co-lead) | Kịch bản Slide 16:9 thuyết trình 10 phút bảo vệ, cấu trúc 5 phần cô đọng, công thức và hình vẽ minh họa. |

---

## 3. Quy Ước Đặt Tên Đặc Biệt Cho Mục 3 (Báo Cáo Tuần)

Do môn học kéo dài **10 tuần**, tệp số 3 được quản lý linh hoạt như sau:
* Khi bước vào Phase 02, tệp biểu mẫu **3-mau-bao-cao-tuan.md** sẽ được khởi tạo chứa cấu trúc báo cáo tuần theo quy định của ThS. Phan Đình Duy.
* Khi thực hiện báo cáo từng tuần, thành viên phụ trách (bạn Cẩm) nhân bản tệp mẫu thành các tệp cụ thể theo quy ước số thứ tự:
  - `3.1-bao-cao-tuan-1`: Báo cáo tiến độ Tuần 1
  - `3.2-bao-cao-tuan-2`: Báo cáo tiến độ Tuần 2
  - `3.3-bao-cao-tuan-3`: Báo cáo tiến độ Tuần 3
  - ...
  - `3.10-bao-cao-tuan-10`: Báo cáo tiến độ Tuần 10
* Quy ước này vừa giữ nguyên cấu trúc phẳng trong thư mục `docs/academic/`, vừa giúp tra cứu tiến độ từng tuần mạch lạc và dễ dàng rà soát lịch sử Git commit.

---

## 4. Tiêu Chuẩn Học Thuật & Kỷ Luật Tài Liệu

Mọi tệp tài liệu trong thư mục này bắt buộc tuân thủ:
1. **Quy chuẩn văn phong UIT (Anti-AI Hallmarks):**
   - Tuyệt đối không dùng dấu gạch ngang dài em-dash, chỉ sử dụng dấu gạch nối chuẩn (`-`) hoặc dấu hai chấm (`:`).
   - Tuyệt đối không dùng ký pháp LaTeX thô, sử dụng ký tự Unicode toán học chuẩn (`≤`, `≥`, `≠`, `≈`, `×`, `→`) hoặc khối inline code `f(x)`.
2. **Quy tắc trích dẫn chuẩn khoa học (Literature Review):**
   - Tối thiểu 4 tài liệu tham khảo: trong đó có ít nhất 2 bài báo quốc tế IEEE/ACM công bố trong 3-5 năm gần đây và 2 công trình nghiên cứu/đồ án trong nước.
   - Trích dẫn dạng `[1]`, `[2]` trong nội dung văn bản.
3. **Quy trình Review Pull Request:**
   - Mọi chỉnh sửa nội dung tài liệu bắt buộc tạo nhánh tính năng và mở Pull Request qua skill `uu:git-split-push`.
   - Thành viên còn lại thực hiện review chéo, xác minh tính nhất quán số liệu kỹ thuật trước khi merge vào `main`.

---

## 5. Căn Cứ Kỹ Năng & Quy Chuẩn Chuyển Đổi Office (Grounded Skills & Conversion Rules)

Quy chuẩn định dạng tài liệu và cấu trúc SSOT tại thư mục này được xây dựng dựa trên sự đối chiếu và kế thừa trực tiếp từ các bộ kỹ năng chuyên môn trong hệ thống (UIT Kit và AgentKit):

### 5.1. Nền Tảng Kỹ Năng Tham Chiếu Trực Tiếp

1. **`uit:academic-report` (UIT Kit - `.agents/skills/academic-report/`):**
   - **Hình học trang & Căn lề:** Khổ giấy A4 tiêu chuẩn, lề Trái 3.0cm (gáy sách binding margin theo Nghị định 30/2020/NĐ-CP), lề Trên 2.0cm, lề Dưới 2.0cm, lề Phải 2.0cm.
   - **Thứ bậc Typography:** Font chữ Times New Roman, thân bài 13pt, dãn dòng 1.3, thụt đầu dòng 0.35 inch (1.27cm), căn đều hai bên (Justified), 100% màu chữ Đen Pitch Black (`#000000`).
   - **Cấu trúc OpenXML học thuật:** Bìa khung viền đơn Navy `#0C2340`, bảng mục lục tự động Native Word TOC `{ TOC \o "1-2" \h \z \u }`, hệ thống chú thích cuối trang nhúng trong `word/footnotes.xml`.
2. **`ak-document-skills` (AgentKit - `.gemini/config/skills/ak-document-skills/`):**
   - **Bảo toàn Run & Schema OpenXML (`ak-docx`):** Giữ nguyên vẹn cấu trúc file mẫu Word, định dạng style, trường merge và bình luận có sẵn trong `docs/templates/1_mau_de_cuong_chi_tiet.docx`, `3_mau_bao_cao_tuan.docx`, `4_mau_bao_cao_do_an.docx`.
   - **Bảo vệ bảng biểu chống vỡ trang:** Bắt buộc nhúng thuộc tính `<w:cantSplit/>` vào mọi dòng bảng (`<w:trPr>`) để chống hiện tượng ô bảng bị bẻ đôi sang trang kế tiếp; nhúng `<w:tblHeader/>` tại dòng đầu để tự động lặp lại tiêu đề khi bảng dài.
   - **Bảo toàn công thức bảng tính (`ak-xlsx`):** Giữ nguyên các ô công thức tính toán, tỷ lệ phần trăm và cấu trúc sheet của `docs/templates/2_ke_hoach_thuc_hien.xlsx`.
3. **`uit:powerpoint-slides` & `uit:project-audit`:**
   - Slide báo cáo chuẩn tỷ lệ 16:9 widescreen, bảng màu Slate/Navy/Teal, cấu trúc 13 slide cô đọng cho 10 phút thuyết trình bảo vệ.
   - Kiểm toán tính toàn vẹn 5 thành phần gói nộp bài chuẩn UIT (`docs/`, `release/`, `code/`, `demo/`, `SUBMIT.md`) và tuyệt đối không sinh file giả mạo/dummy.
4. **Quy chế vận hành học phần (`.agents/rules/work-rules.md`):**
   - **Biên giới chuyển đổi PDF (Bắt buộc):** Việc xuất hoặc chuyển đổi sang file PDF là công việc và trách nhiệm độc quyền của **USER**. Agent tuyệt đối không tự ý chạy công cụ chuyển đổi sang PDF để tránh rủi ro vỡ layout OpenXML.

### 5.2. Ma Trận Hướng Dẫn Kỹ Thuật Chuyển Đổi Markdown Sang Office Cho Đồ Án CE340

| Thành phần văn bản | Cú pháp Markdown nguồn | Quy chuẩn khi render sang Office (.docx / .pptx) | Tham chiếu kỹ năng |
| :--- | :--- | :--- | :--- |
| **Đoạn văn thân bài** | Đoạn văn thuần, xuống dòng kép | Times New Roman 13pt, dãn dòng 1.3, thụt đầu dòng 0.35 inch, canh đều Justified, màu `#000000`. | `uit:academic-report` |
| **Bảng biểu kỹ thuật** | Bảng Markdown GFM tiêu chuẩn | Header Deep Navy `#1F3864` chữ trắng, thân bảng xen kẽ `#FFFFFF` và `#F4F8FC`, cột số liệu căn phải, nhúng `<w:cantSplit/>`. | `uit:academic-report` / `ak-docx` |
| **Công thức & Chỉ số** | Ký tự Unicode (`≤`, `≥`, `≠`, `≈`, `×`, `→`) hoặc inline code | Giữ nguyên ký tự Unicode hoặc chuyển thành đối tượng công thức bản địa OMML. Tuyệt đối không dùng ký pháp raw LaTeX dollar (`$`). | `uit:academic-report` / `work-rules.md` |
| **Trích dẫn tài liệu** | Ký hiệu số trong ngoặc vuông `[1]`, `[2]` | Nhúng vào trường trích dẫn Word hoặc danh mục tài liệu tham khảo chuẩn IEEE ở cuối tài liệu. | `uit:academic-report` / Buổi 3 Lecture SSOT |
| **Báo cáo tuần** | Tệp **3.X-bao-cao-tuan-X.md** | Đổ dữ liệu vào biểu mẫu `docs/templates/3_mau_bao_cao_tuan.docx`, giữ nguyên cấu trúc bảng công việc của thầy. | `ak-docx` / `docs/templates/` |
| **Kế hoạch 10 tuần** | Tệp **2-ke-hoach-thuc-hien.md** | Đổ dữ liệu vào file Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`, bảo toàn các cột công thức và đánh giá. | `ak-xlsx` / `docs/templates/` |

