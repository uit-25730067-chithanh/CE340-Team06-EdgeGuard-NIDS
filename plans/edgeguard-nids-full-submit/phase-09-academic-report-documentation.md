---
phase: "09"
title: "Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT"
status: not-started
priority: P1
effort: "10h"
sprint: "Sprint 4 (03/12/2026 - 09/12/2026 | Tuần 7)"
owner: "Đặng Chí Thanh (lead) & Bùi Thị Mỷ Cẩm"
dependencies: ["08"]
---

# Phase 09: Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 08: Kiểm Thử Tự Động (Pytest) & Bộ Kiểm Định 7 Tầng Repo](./phase-08-automated-testing-and-verification.md)  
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
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Thiết lập khung tài liệu học thuật theo tiêu chuẩn xuất bản UIT bằng kỹ năng `uit:academic-report`.<br>- Cấu hình bìa trang chuẩn học thuật: Khung viền đơn thanh lịch (1pt Deep Navy `#0C2340`), header đại học 3 cấp, bảng thông tin sinh viên và GVHD ThS. Phan Đình Duy.<br>- Biên soạn Chương 1 (Tổng quan & Tính cấp thiết của Edge AI) và Chương 2 (Kiến trúc hệ thống 5 tầng, Scapy Sniffer & Ring Buffer). | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Biên soạn Chương 3 (Tối ưu hóa mô hình AI: Lượng tử hóa INT8 trên ONNX Runtime CPU) và Chương 4 (Thực nghiệm đối chứng định lượng: Latency, RAM, CPU, Throughput).<br>- Chèn các bảng số liệu benchmark và biểu đồ trực quan (`feature_importance_top15.png`, `confusion_matrix_15_features.png`).<br>- Soạn thảo kết luận, hướng phát triển tương lai và danh mục tài liệu tham khảo chính thống. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Quy chuẩn báo cáo học thuật UIT (Academic Document Standards)
Theo quy chế làm việc tối cao `.agents/rules/work-rules.md`, báo cáo nghiệm thu đồ án môn CE340 phải tuân thủ nghiêm ngặt các quy tắc:
1. **100% Black Typography:** Toàn bộ thân bài, tiêu đề các cấp, số liệu bảng biểu đều sử dụng màu chữ đen (`#000000`), không sử dụng các màu sắc rực rỡ thiếu tính học thuật.
2. **Quy chuẩn Font & Đoạn văn:** Font chữ chuẩn Times New Roman, cỡ chữ 13pt (hoặc 11.5pt đối với bài tập/bảng biểu), giãn dòng 1.3, thụt đầu dòng 0.35 inch, căn đều hai bên (Justified).
3. **Mục lục tự động (Native Word TOC):** Nằm tại Section 2 riêng biệt, sử dụng trường động Word `{ TOC \o "1-2" \h \z \u }` có dot-leader.
4. **Tuyệt đối cấm Agent tự ý xuất / chuyển đổi sang PDF:** Việc xuất bản PDF là trách nhiệm và công việc độc quyền của **USER**. Sản phẩm bàn giao của Agent chỉ bao gồm tệp Markdown (`.md`), sơ đồ vector và tệp Word (`.docx`).

### 2.2. Mục tiêu kỹ thuật
- Dung lượng báo cáo: **≥ 20 trang** nội dung kỹ thuật chuyên sâu.
- Tích hợp đầy đủ các số liệu benchmark thực nghiệm thu được từ Phase 07.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
└── reports/
    ├── EdgeGuard_NIDS_Final_Report.docx # Tệp báo cáo Word chính thức
    ├── figures/                         # Hình ảnh và biểu đồ minh họa
    │   ├── cover_banner_report.png
    │   ├── feature_importance_top15.png
    │   ├── confusion_matrix_15_features.png
    │   └── feature_extraction_latency_comparison.png
    └── bibliography.bib                 # Danh mục tài liệu trích dẫn IEEE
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
report_path = 'reports/EdgeGuard_NIDS_Final_Report.docx'
if os.path.exists(report_path):
    print(f'Báo cáo đã tạo: {report_path} ({os.path.getsize(report_path)/1024:.1f} KB)')
else:
    print('Báo cáo đang trong giai đoạn soạn thảo...')
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [ ] Lập đề cương chi tiết 5 chương của báo cáo học thuật đồ án CE340.
- [ ] Thiết lập trang bìa chuẩn UIT không chèn ảnh logo, viền đơn Navy thanh lịch.
- [ ] Tích hợp mục lục tự động Native Word TOC với dot-leader.
- [ ] Cấu hình typography 100% Black (#000000), Times New Roman 13pt.
- [ ] Hoàn thiện nội dung chi tiết 20 trang kèm trích dẫn tài liệu IEEE.
- [ ] Nhúng toàn bộ 4 biểu đồ benchmark thực nghiệm từ `reports/figures/`.
- [ ] Tuân thủ quy định: Không chạy bất kỳ script nào để convert sang PDF (trách nhiệm của User).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng cam kết | Kết quả dự kiến | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ dài báo cáo** | ≥ 20 trang | **≥ 20 trang** | 🔲 PENDING |
| **Quy chuẩn Font chữ** | Times New Roman 13pt, giãn dòng 1.3 | Tuân thủ 100% trong template | 🔲 PENDING |
| **Màu chữ văn bản** | 100% Black (`#000000`) | Tuân thủ 100% | 🔲 PENDING |
| **Bảng số liệu thực nghiệm** | Đầy đủ 4 chỉ số (Latency, RAM, CPU, Throughput) | Dữ liệu đo đạc thực từ Phase 07 | 🔲 PENDING |
| **Không xuất PDF** | Chỉ bàn giao `.docx` và `.md` | Tuyệt đối không sinh file PDF | 🔲 PENDING |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Cấu trúc đề cương 5 chương của báo cáo học thuật chuẩn UIT:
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

> 🔲 **KẾ HOẠCH BÀN GIAO (Sprint 4 - 03/12/2026 - 10/12/2026):**
> 1. **Mục tiêu phase:** Biên soạn cuốn báo cáo học thuật đồ án CE340 chuẩn Word (.docx ≥ 20 trang), Times New Roman 13pt, 100% màu chữ đen (#000000), nhúng biểu đồ và số liệu thực nghiệm.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Kích hoạt Phase 09 khi bước sang Sprint 4 sau khi Phase 08 hoàn thành; tuân thủ nghiêm ngặt quy chế không xuất file PDF trước khi chuyển giao sang Phase 10.
