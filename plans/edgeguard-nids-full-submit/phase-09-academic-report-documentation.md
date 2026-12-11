---
phase: "09"
title: "Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT"
status: passed
priority: P1
effort: "10h"
sprint: "Sprint 4 (01/12/2026 - 08/12/2026 | Tuần 7)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["08"]
---

# Phase 09: Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 08: Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo](./phase-08-automated-testing-and-verification.md)  
> **Kế hoạch chi tiết (dàn ý, hình, lịch):** [`plans/20261201-cam-report-and-slides/plan.md`](../20261201-cam-report-and-slides/plan.md)  
> **Phase tiếp theo:** [Phase 10: Thiết Kế Slide Thuyết Trình & Video Demo 5 Phút](./phase-10-presentation-slides-and-demo.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 09 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Viết hoặc duyệt mục 3.2 (đường đi gói tin từ card mạng qua Npcap/BPF), phần sniffer và giao diện của mục 3.3, mục 4.2 (kết quả triển khai, ảnh chụp, gói cài đặt).<br>- Bổ sung thông số phần cứng và ảnh chụp trên máy Mac; review toàn văn trước khi nộp. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Soạn toàn văn 5 chương theo biểu mẫu `docs/templates/4_mau_bao_cao_do_an.docx` (phân công Tuần 7 trong `docs/academic/2-ke-hoach-thuc-hien.md`).<br>- Sinh hình và sơ đồ từ JSON (`make_report_figures.py`, `make_report_diagrams.py`), viết script điền biểu mẫu Word, đối chiếu mọi số liệu với `reports/*.json`. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Quy chuẩn báo cáo học thuật UIT (Academic Document Standards)
Theo quy chế làm việc tối cao `.agents/rules/work-rules.md`, báo cáo nghiệm thu đồ án môn CE340 phải tuân thủ nghiêm ngặt các quy tắc:
1. **100% Black Typography:** Toàn bộ thân bài, tiêu đề các cấp, số liệu bảng biểu đều sử dụng màu chữ đen (`#000000`), không sử dụng các màu sắc rực rỡ thiếu tính học thuật.
2. **Quy chuẩn Font & Đoạn văn:** Font chữ chuẩn Times New Roman, cỡ chữ 13pt (hoặc 11.5pt đối với bài tập/bảng biểu), giãn dòng 1.3, thụt đầu dòng 0.35 inch, căn đều hai bên (Justified).
3. **Mục lục tự động (Native Word TOC):** Nằm tại Section 2 riêng biệt, sử dụng trường động Word `{ TOC \o "1-2" \h \z \u }` có dot-leader.
4. **Tuyệt đối cấm Agent tự ý xuất / chuyển đổi sang PDF:** Việc xuất bản PDF là trách nhiệm và công việc độc quyền của **USER**. Sản phẩm bàn giao của Agent chỉ bao gồm tệp Markdown (`.md`), sơ đồ vector và tệp Word (`.docx`).

### 2.2. Mục tiêu kỹ thuật
- Dung lượng báo cáo: **30 - 70 trang** theo biểu mẫu (mục tiêu khoảng 40 - 45 trang).
- Tích hợp đầy đủ các số liệu benchmark thực nghiệm thu được từ Phase 07.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
docs/
├── academic/4-bao-cao-do-an.md          # Bản nguồn Markdown của báo cáo
└── CE340_Bao_cao_do_an.docx             # Tệp Word chính thức (build_submit_package.py tìm đúng đường dẫn này)
draft/edgeguard-app/
├── scripts/make_report_figures.py       # Biểu đồ sinh từ reports/*.json
├── scripts/make_report_diagrams.py      # Sơ đồ kiến trúc, phần cứng, lưu đồ
└── reports/figures/                     # Hình dùng trong báo cáo
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Khởi Tạo Khung Tài Liệu & Định Dạng UIT
Sử dụng script Python với thư viện `python-docx` để sinh cấu trúc tài liệu Word tự động:
```bash
cd draft/edgeguard-app
python3 -c "
import docx
doc = docx.Document()
print('python-docx engine initialized successfully!')
"
```

### Bước 2: Kiểm Tra Số Trang & Quy Cách Định Dạng
```bash
python3 -c "
import os
report_path = '../../docs/CE340_Bao_cao_do_an.docx'
if os.path.exists(report_path):
    print(f'Báo cáo đã tạo: {report_path} ({os.path.getsize(report_path)/1024:.1f} KB)')
else:
    print('Báo cáo đang trong giai đoạn soạn thảo...')
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Lập đề cương chi tiết 5 chương của báo cáo học thuật đồ án CE340 và bổ sung Mục 1.5 bảng tỷ lệ đóng góp thành viên 50% - 50% theo dặn dò Buổi 7 (`docs/academic/4-bao-cao-do-an.md`).
- [x] Bảo toàn 100% 2 trang bìa có viền khung của biểu mẫu cập nhật (`docs/templates/4_mau_bao_cao_do_an.docx`), giữ `KHOA KHOA HỌC MÁY TÍNH`, chèn logo UIT (`docs/academic/assets/uit-logo.png`) và dòng `CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO` (Bold, 14pt).
- [x] Bảo toàn Mục lục tự động (`TOC \o "1-4"`), Danh mục hình vẽ (`TOC \c "Hình"`), Danh mục bảng (`TOC \c "Bảng"`), Caption `STYLEREF 1 \s` + `SEQ`, `<w:updateFields w:val="true"/>`, `w:suff="space"` cho `Heading1..4`, trích dẫn IEEE `[1]..[15]` dạng số mũ liên kết bookmark `ref_n`, hệ thống footnote Word đồng bộ tự động theo `[n]` (`word/footnotes.xml`, `22` mục) và IEEE Bibliography XML (`customXml/item1.xml`).
- [x] Chuẩn hóa typography 100% Black (`#000000`), Times New Roman 13pt, canh đều hai bên (`Normal` Justify), bảng biểu nền trắng tiêu đề xám đậm trung tính `#CCCCCC` chữ đen đậm.
- [x] Biên dịch `docs/CE340_Bao_cao_do_an.docx` (`2.2 MB`) qua `scripts/generate_report_docx.py`, kiểm định 100% độ phủ Markdown, OpenXML audit PASS và `test_report_docx.py` (`3/3 passed`).
- [x] Nhúng 14 hình vẽ (đã chọn lọc theo quy chuẩn Buổi 7), sơ đồ kiến trúc, biểu đồ benchmark từ `reports/figures/` và ảnh thực địa `docs/screenshots/`.
- [x] Tuân thủ quy định: Không chạy bất kỳ script nào để convert sang PDF (trách nhiệm độc quyền của User trên Microsoft Word sau khi nhấn Update Field).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng cam kết | Kết quả thực chứng | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ dài & cấu trúc** | 30 - 70 trang, đủ 5 chương + Mục 1.5 | 10 sections chuẩn biểu mẫu (không có `LỜI CẢM ƠN`), kèm `Bảng 3.3` (15 đặc trưng) và `Phụ lục A`, 14 hình, 17 bảng (`1` viết tắt + `15` đánh số + `1` phụ lục), Chương 2 ~6-7 trang | ✅ PASSED |
| **Quy chuẩn Font & Lề** | Times New Roman 13pt, Normal Justify, giữ nguyên lề biểu mẫu | Left 3.5cm, Right 2.0cm, Top 3.0cm, Bottom 3.5cm, `Normal` `jc="both"` | ✅ PASSED |
| **Màu chữ văn bản** | 100% Black (`#000000`) | Tuân thủ 100% thân bài, tiêu đề, caption, ô dữ liệu bảng | ✅ PASSED |
| **Trích dẫn & Danh mục động** | IEEE Insert Citation + Footnote + TOC/LOF/LOT động | 15 nguồn IEEE đúng thứ tự `[1]..[15]` (`^[n]` hyperlink tới bookmark `ref_n` + `<b:Corporate>` trong `customXml/item1.xml`), `22` footnote Word (`word/footnotes.xml`) đồng bộ tự động theo từng `[n]` trên trang, 14 `SEQ Hình`, 15 `SEQ Bảng`, danh mục cached sẵn trong `TOC`/`LOF`/`LOT`, `updateFields=true` | ✅ PASSED |
| **Không xuất PDF** | Chỉ bàn giao `.docx` và `.md` | Tuyệt đối không sinh file PDF tự động | ✅ PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Dàn ý chính thức theo biểu mẫu giảng viên nằm ở mục 3 của `plans/20261201-cam-report-and-slides/plan.md` (Chương 1 Tổng quan, 2 Cơ sở lý thuyết, 3 Phân tích và thiết kế hệ thống, 4 Kết quả thực nghiệm, 5 Kết luận). Khung dưới đây là bản dự kiến ban đầu, giữ lại để đối chiếu:
```text
BÁO CÁO NGHIỆM THU ĐỒ ÁN CE340: EDGEGUARD NIDS
  Trang bìa: Đại học Quốc gia TP.HCM - Trường ĐH CNTT - Khoa Kỹ thuật Máy tính
  Mục lục: Native Word TOC (Chương 1 - Chương 5)
  Chương 1: GIỚI THIỆU & TÍNH CẤP THIẾT CỦA BÀI TOÁN AI BIÊN
    1.1. Bối cảnh an ninh mạng Wi-Fi công cộng
    1.2. Tại sao phải là Edge AI On-Device thay vì Cloud AI?
    1.3. Mục tiêu nghiên cứu và đóng góp kỹ thuật
  Chương 2: THU THẬP & KỸ NGHỆ ĐẶC TRƯNG LUỒNG MẠNG
    2.1. Phân tích tập dữ liệu quốc tế CIC-IDS2017
    2.2. Nghiên cứu đối chứng triệt tiêu đặc trưng (Ablation 80-D vs 15-D)
    2.3. Chuẩn hóa phi tuyến Log1p On-Device
  Chương 3: THIẾT KẾ & TỐI ƯU HÓA MÔ HÌNH HỌC SÂU BIÊN
    3.1. Kiến trúc mạng nơ-ron 1D-CNN
    3.2. Kỹ thuật Lượng tử hóa sau huấn luyện (INT8 Post-Training Quantization)
    3.3. Thực thi đơn luồng trên ONNX Runtime CPU
  Chương 4: KẾT QUẢ THỰC NGHIỆM & ĐỐI CHỨNG ĐỊNH LƯỢNG
    4.1. Môi trường và kịch bản thử nghiệm tại bàn
    4.2. Ma trận đối chứng định lượng (Baseline FP32 vs Optimized INT8)
    4.3. Phân tích độ trễ, bộ nhớ RAM và tải vi xử lý CPU
  Chương 5: KẾT LUẬN & HƯỚNG PHÁT TRIỂN
    5.1. Tổng kết kết quả đạt được
    5.2. Hạn chế và hướng mở rộng trên phần cứng nhúng thực
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🔲 **KẾ HOẠCH BÀN GIAO (Sprint 4 - 01/12/2026 - 08/12/2026):**
> 1. **Mục tiêu phase:** Biên soạn cuốn báo cáo học thuật đồ án CE340 chuẩn Word (.docx 30 - 70 trang, `docs/CE340_Bao_cao_do_an.docx`), Times New Roman 13pt, 100% màu chữ đen (#000000), nhúng biểu đồ và số liệu thực nghiệm.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Kích hoạt Phase 09 khi bước sang Sprint 4 sau khi Phase 08 hoàn thành; tuân thủ nghiêm ngặt quy chế không xuất file PDF trước khi chuyển giao sang Phase 10.
