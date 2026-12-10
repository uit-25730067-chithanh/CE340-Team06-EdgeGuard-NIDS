# Quản Trị Tài Liệu Học Thuật (Academic Documentation SSOT)

Thư mục lưu trữ toàn bộ tài liệu học thuật dạng Markdown đóng vai trò là **Nguồn chân lý duy nhất (Single Source of Truth - SSOT)** cho đồ án môn học **CE340 (Trí tuệ nhân tạo cho hệ thống nhúng)**. Mọi biểu mẫu Office (.docx, .xlsx, .pptx) nộp giảng viên hoặc tải lên Google Drive đều được biên dịch tự động từ các tệp Markdown tại đây.

---

## 1. Nguyên Tắc Cấu Trúc Phẳng (Flat Architecture)

Để tối ưu hóa trải nghiệm quản trị, tránh phân mảnh và không sinh thư mục con lồng nhau không cần thiết, toàn bộ tài liệu học thuật được tổ chức theo cấu trúc phẳng trực tiếp trong `docs/academic/`:

```text
docs/academic/
├── README.md                      # Chỉ dẫn trung tâm, quy ước đặt tên & ma trận phân vai
├── 1-de-cuong-chi-tiet.md         # Đề cương chi tiết hoàn chỉnh (SSOT Markdown)
├── 1_de_cuong_chi_tiet.docx       # Đề cương chi tiết bản Word chính thức (982 KB)
├── 2-ke-hoach-thuc-hien.md        # Kế hoạch thực hiện 7 tuần chuẩn bị (SSOT Markdown)
├── 2-ke-hoach-thuc-hien.xlsx      # Bảng kế hoạch thực hiện 7 tuần biểu mẫu Excel
├── 3.1-bao-cao-tuan-1.md          # Báo cáo tiến độ Tuần 1 (Hoàn thành nghiệm thu)
├── 3.2-bao-cao-tuan-2.md          # Báo cáo tiến độ Tuần 2 (Hoàn thành nghiệm thu)
├── 3.3-bao-cao-tuan-3.md          # Báo cáo tiến độ Tuần 3 (Hoàn thành nghiệm thu)
├── 3.4-bao-cao-tuan-4.md          # Báo cáo tiến độ Tuần 4 (Hoàn thành nghiệm thu)
├── 3.5-bao-cao-tuan-5.md          # Báo cáo tiến độ Tuần 5 (Hoàn thành nghiệm thu)
├── 3.6-bao-cao-tuan-6.md          # Báo cáo tiến độ Tuần 6 (Hoàn thành nghiệm thu)
├── 3.7-bao-cao-tuan-7.md          # Báo cáo tiến độ Tuần 7 (PR #54)
└── 4-bao-cao-do-an.md             # Bản nháp đầy đủ 5 chương báo cáo đồ án (PR #43)
```

> [!NOTE]
> **Hiện Trạng Thực Thi (Execution Status):**  
> Đã hoàn thành Đề cương chi tiết ([`1-de-cuong-chi-tiet.md`](./1-de-cuong-chi-tiet.md) & [`1_de_cuong_chi_tiet.docx`](./1_de_cuong_chi_tiet.docx)), Kế hoạch thực hiện ([`2-ke-hoach-thuc-hien.md`](./2-ke-hoach-thuc-hien.md) & [`2-ke-hoach-thuc-hien.xlsx`](./2-ke-hoach-thuc-hien.xlsx)), cùng 7 Báo cáo tiến độ tuần ([Tuần 1](./3.1-bao-cao-tuan-1.md), [Tuần 2](./3.2-bao-cao-tuan-2.md), [Tuần 3](./3.3-bao-cao-tuan-3.md), [Tuần 4](./3.4-bao-cao-tuan-4.md), [Tuần 5](./3.5-bao-cao-tuan-5.md), [Tuần 6](./3.6-bao-cao-tuan-6.md), [Tuần 7](./3.7-bao-cao-tuan-7.md), kèm bản `.docx` tại `../weekly-reports/`). Bản nháp đầy đủ 5 chương của báo cáo đồ án ([`4-bao-cao-do-an.md`](./4-bao-cao-do-an.md)) đã hoàn thiện trong PR #43 với đầy đủ số liệu Phase 07, kiểm thử `nmap` thật qua Wi-Fi và đo xả pin (PR #46), sẵn sàng biên dịch sang `docs/CE340_Bao_cao_do_an.docx`. Bộ slide bảo vệ dự kiến xuất sang `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` từ mẫu [`5_mau_slide_bao_cao.pptx`](../templates/5_mau_slide_bao_cao.pptx) bằng `python-pptx`.

---

## 2. Ma Trận Ánh Xạ Biểu Mẫu & Phân Công Trách Nhiệm

Nhóm hoạt động theo cơ chế phối hợp chéo linh hoạt (50% - 50% Flexible Pairing):

| STT | Biểu mẫu gốc (`docs/templates/`) | Tệp Markdown SSOT dự kiến | Phụ trách chính | Phối hợp / Review | Mục tiêu & Sản phẩm đầu ra |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `1_mau_de_cuong_chi_tiet.docx` | **1-de-cuong-chi-tiet.md** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Đề cương chi tiết 7 mục chuẩn UIT: Scope đề tài, tối thiểu 4 tài liệu tham khảo IEEE, mục tiêu 2 cấp độ và sơ đồ kiến trúc. |
| **2** | `2_ke_hoach_thuc_hien.xlsx` | **2-ke-hoach-thuc-hien.md** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Kế hoạch thực hiện 7 tuần, phân bổ công việc theo tuần và đồng bộ trạng thái nghiệm thu. |
| **3** | `3_mau_bao_cao_tuan.docx` | **3-mau-bao-cao-tuan.md** | **Bùi Thị Mỷ Cẩm** | Đặng Chí Thanh | Báo cáo tiến độ tuần định kỳ nộp thứ Bảy hàng tuần lên Google Drive Nhóm 6, kèm log thực nghiệm. |
| **4** | `4_mau_bao_cao_do_an.docx` | **4-bao-cao-do-an.md** | **Bùi Thị Mỷ Cẩm** (Lead) | Đặng Chí Thanh (Co-lead) | Cuốn báo cáo đồ án 5 chương chuẩn UIT (độ dài 30 - 70 trang), 100% Black typography, số liệu khớp Phase 07. |
| **5** | `5_mau_slide_bao_cao.pptx` | **5-slide-bao-cao.md** | **Bùi Thị Mỷ Cẩm** (Lead) | Đặng Chí Thanh (Co-lead) | Kịch bản Slide 16:9 thuyết trình 10 phút bảo vệ, cấu trúc 5 phần cô đọng, công thức và hình vẽ minh họa. |

---

## 3. Quy Ước Đặt Tên Đặc Biệt Cho Mục 3 (Báo Cáo Tuần)

Do kế hoạch đồ án môn học kéo dài **7 tuần** (kèm đợt nghiệm thu Tuần 8-9), tệp số 3 được quản lý linh hoạt như sau:
* Khi bước vào Phase 02, tệp biểu mẫu **3-mau-bao-cao-tuan.md** sẽ được khởi tạo chứa cấu trúc báo cáo tuần theo quy định của ThS. Phan Đình Duy.
* Khi thực hiện báo cáo từng tuần, thành viên phụ trách (bạn Cẩm) nhân bản tệp mẫu thành các tệp cụ thể theo quy ước số thứ tự:
  - `3.1-bao-cao-tuan-1`: Báo cáo tiến độ Tuần 1
  - `3.2-bao-cao-tuan-2`: Báo cáo tiến độ Tuần 2
  - `3.3-bao-cao-tuan-3`: Báo cáo tiến độ Tuần 3
  - ...
  - `3.7-bao-cao-tuan-7`: Báo cáo tiến độ Tuần 7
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
   - Mọi chỉnh sửa nội dung tài liệu bắt buộc tạo nhánh tính năng và mở Pull Request chuẩn mực để thành viên còn lại review chéo, xác minh tính nhất quán số liệu kỹ thuật trước khi merge vào `main`.

---

## 5. Quy Chuẩn Học Thuật & Kỹ Thuật Định Dạng Office (Academic Standards & Office Formatting)

Quy chuẩn định dạng tài liệu và cấu trúc SSOT tại thư mục này được xây dựng dựa trên sự đối chiếu trực tiếp từ các quy định thể thức văn bản học thuật và tiêu chuẩn kỹ thuật số:

### 5.1. Căn Cứ Thể Thức & Quy Định Đồ Án

1. **Nghị định 30/2020/NĐ-CP của Chính phủ & Quy định Trình bày Đồ án UIT:**
   - **Hình học trang & Căn lề:** Khổ giấy A4 tiêu chuẩn, lề Trái 3.0cm (gáy sách binding margin để đóng bìa dập ghim theo Nghị định 30/2020/NĐ-CP), lề Trên 2.0cm, lề Dưới 2.0cm, lề Phải 2.0cm.
   - **Thứ bậc Typography:** Font chữ Times New Roman, thân bài 13pt, dãn dòng 1.3, thụt đầu dòng đoạn văn 0.35 inch (1.27cm), căn đều hai bên (Justified), 100% màu chữ Đen Pitch Black (`#000000`) nhằm đảm bảo tính trang trọng khi in ấn.
   - **Cấu trúc bìa & Mục lục:** Trang bìa viền khung đơn Navy `#0C2340`, bảng mục lục tự động Native Word TOC `{ TOC \o "1-2" \h \z \u }` có dot-leader, chú thích cuối trang đặt trong cấu trúc OpenXML chuẩn (`word/footnotes.xml`).
2. **Quy chuẩn kỹ thuật cấu trúc OpenXML (ECMA-376 / ISO/IEC 29500):**
   - **Bảo toàn Run & Layout biểu mẫu:** Giữ nguyên vẹn cấu trúc file mẫu Word, định dạng style, trường bảng và nội dung hướng dẫn có sẵn trong `docs/templates/1_mau_de_cuong_chi_tiet.docx`, `3_mau_bao_cao_tuan.docx`, `4_mau_bao_cao_do_an.docx`, chỉ cập nhật nội dung thực tế vào đúng vị trí.
   - **Bảo vệ bảng biểu chống vỡ trang (Anti-Split Row Protection):** Bắt buộc nhúng thuộc tính `<w:cantSplit/>` vào mọi dòng bảng (`<w:trPr>`) để ngăn tình trạng ô bảng bị bẻ đôi sang trang kế tiếp; nhúng `<w:tblHeader/>` tại dòng đầu để tự động lặp lại tiêu đề khi bảng dài.
   - **Bảo toàn công thức bảng tính:** Giữ nguyên các ô công thức tính toán, tỷ lệ phần trăm và cấu trúc sheet của `docs/templates/2_ke_hoach_thuc_hien.xlsx`.
3. **Quy chuẩn Slide thuyết trình & Hồ sơ nghiệm thu:**
   - Slide báo cáo chuẩn tỷ lệ 16:9 widescreen, cấu trúc 13 slide cô đọng cho 10 phút thuyết trình bảo vệ đề tài.
   - Kiểm toán tính toàn vẹn 5 thành phần gói nộp bài chuẩn UIT (`docs/`, `release/`, `code/`, `demo/`, `SUBMIT.md`) và tuyệt đối không sinh file giả mạo/dummy.
4. **Quy định chuyển đổi định dạng PDF:**
   - Việc xuất hoặc chuyển đổi sang file PDF là công việc và trách nhiệm độc quyền của sinh viên thực hiện trực tiếp trên ứng dụng Microsoft Word nhằm kiểm tra bố cục ngắt trang trước khi nộp. Không sử dụng các công cụ tự động chuyển đổi PDF không kiểm soát để tránh rủi ro vỡ layout OpenXML.

### 5.2. Ma Trận Hướng Dẫn Kỹ Thuật Định Dạng Khi Xuất Bản Sang Office (.docx / .pptx)

| Thành phần văn bản | Cú pháp Markdown nguồn | Quy chuẩn khi render sang Office (.docx / .pptx) | Căn cứ quy chuẩn |
| :--- | :--- | :--- | :--- |
| **Đoạn văn thân bài** | Đoạn văn thuần, xuống dòng kép | Times New Roman 13pt, dãn dòng 1.3, thụt đầu dòng 0.35 inch, canh đều Justified, màu `#000000`. | Nghị định 30/2020/NĐ-CP & Quy định UIT |
| **Bảng biểu kỹ thuật** | Bảng Markdown GFM tiêu chuẩn | Header Deep Navy `#1F3864` chữ trắng, thân bảng xen kẽ `#FFFFFF` và `#F4F8FC`, cột số liệu căn phải, nhúng `<w:cantSplit/>`. | Chuẩn OpenXML ECMA-376 |
| **Công thức & Chỉ số** | Ký tự Unicode (`≤`, `≥`, `≠`, `≈`, `×`, `→`) hoặc inline code | Giữ nguyên ký tự Unicode hoặc chuyển thành đối tượng công thức bản địa OMML. Tuyệt đối không dùng ký pháp raw LaTeX dollar (`$`). | Quy định văn phong UIT |
| **Trích dẫn tài liệu** | Ký hiệu số trong ngoặc vuông `[1]`, `[2]` | Nhúng vào trường trích dẫn Word hoặc danh mục tài liệu tham khảo chuẩn IEEE ở cuối tài liệu. | Chuẩn IEEE & Bài giảng Buổi 3 |
| **Báo cáo tuần** | Tệp **3.X-bao-cao-tuan-X.md** | Đổ dữ liệu vào biểu mẫu `docs/templates/3_mau_bao_cao_tuan.docx`, giữ nguyên cấu trúc bảng công việc của thầy. | Biểu mẫu ThS. Phan Đình Duy |
| **Kế hoạch 7 tuần** | Tệp **2-ke-hoach-thuc-hien.md** | Đổ dữ liệu vào file Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`, bảo toàn các cột công thức và đánh giá. | Biểu mẫu ThS. Phan Đình Duy |

