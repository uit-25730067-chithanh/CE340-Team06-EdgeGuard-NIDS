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
