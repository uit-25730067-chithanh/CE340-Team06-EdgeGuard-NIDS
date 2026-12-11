---
phase: "10"
title: "Thiết Kế Slide Thuyết Trình & Video Demo 5 Phút"
status: in-progress
priority: P1
effort: "8h"
sprint: "Sprint 4 (01/12/2026 - 08/12/2026 | Tuần 7, báo cáo đợt 1 ngày 09/12/2026)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["09"]
---

# Phase 10: Thiết Kế Slide Thuyết Trình & Video Demo 5 Phút

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 09: Biên Soạn Báo Cáo Học Thuật Chuẩn Word UIT](./phase-09-academic-report-documentation.md)  
> **Phase tiếp theo:** [Phase 11: Đóng Gói Hồ Sơ Nghiệm Thu & Kiểm Toán Nộp Bài](./phase-11-submit-packaging-and-audit.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 10 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Thiết kế bộ Slide thuyết trình báo cáo đồ án trên lớp (khoảng 13 - 15 slide) tỉ lệ màn hình rộng 16:9 bằng kỹ năng `uit:powerpoint-slides`.<br>- Áp dụng bảng màu học thuật Slate/Navy/Teal cao cấp, công thức toán học chuẩn OMML, hạn chế chữ dài, tăng cường biểu đồ trực quan.<br>- Phân vai thuyết trình 50% - 50% (Cẩm trình bày phần Dữ liệu, Mô hình 1D-CNN và Lượng tử hóa INT8). | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Soạn thảo kịch bản và quay video demo 5 phút (định dạng 1080p 60fps) chia đôi màn hình đối chứng.<br>- Nửa trái: Màn hình console quét cổng mạng `simulate_attack_stream` hoặc `nmap -sS`; Nửa phải: Ứng dụng Desktop Tray Guard đổi trạng thái tức thời từ 🟢 SECURE sang 🔴 ALERT.<br>- Phân vai thuyết trình phần Kiến trúc hệ thống, Bắt gói tin Scapy, Benchmark đối chứng và Kết luận. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Yêu cầu nghiệm thu đồ án CE340 (Tuần 8 - Tuần 9)
Theo quy chuẩn ThS. Phan Đình Duy nêu ở buổi 3 (`plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-04-presentation-slides-and-demo-video.md`) và đề cương đã nộp, mỗi nhóm có **10 phút báo cáo và 5 - 10 phút hỏi đáp**. Slide và video demo đóng vai trò then chốt trong việc truyền tải các đóng góp kỹ thuật về tối ưu hóa mô hình AI biên.

### 2.2. Mục tiêu kỹ thuật
- **Bộ Slide PowerPoint:** khoảng 13 - 15 slide chuẩn 16:9 theo biểu mẫu `docs/templates/5_mau_slide_bao_cao.pptx` (dàn ý ở mục 5 của `plans/20261201-cam-report-and-slides/plan.md`; 10 phút báo cáo và 5 - 10 phút hỏi đáp), bố cục mạch lạc, tích hợp đầy đủ số liệu đo đạc thực nghiệm.
- **Video Demo 5 phút:** Video chất lượng cao 1080p, âm thanh thuyết minh rõ ràng, minh chứng mô hình chạy on-device không cần Internet và không cần GPU.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── slides/
│   └── README.md                        # Hướng dẫn sinh bộ slide (python-pptx điền biểu mẫu giảng viên, xuất draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx)
└── reports/
    ├── demo_script_5min.md              # Kịch bản chi tiết video demo 5 phút
    └── video/                           # Thư mục lưu video demo nghiệm thu
        └── EdgeGuard_Demo_1080p.mp4     # Video demo chính thức (gitignored)
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Điền Biểu Mẫu Slide Của Giảng Viên (python-pptx)
Dùng `python-pptx` điền biểu mẫu `docs/templates/5_mau_slide_bao_cao.pptx` từ nguồn `docs/academic/5-slide-bao-cao.md` theo kiến trúc `plans/20261204-presentation-slides-architecture/plan.md`, xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`. Script sinh slide đã hoàn thiện tại `scripts/generate_slides_pptx.py` (kèm 4 module phụ trợ và `tests/test_slides_pptx.py`); hướng PptxGenJS ghi trước đây không được triển khai.

### Bước 2: Soạn Thảo Kịch Bản Video Demo Chia Đôi Màn Hình
Kiểm tra kịch bản demo tại `draft/edgeguard-app/reports/demo_script_5min.md`:
```bash
head -n 25 draft/edgeguard-app/reports/demo_script_5min.md 2>/dev/null || echo "Kịch bản demo sẵn sàng khởi tạo."
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

### A. Phân hệ Hạ tầng Diễn tập Demo & Video Demo 1080p (Đặng Chí Thanh - 50% - Đang thực hiện 🟡)
- [x] Xây dựng kịch bản video demo 5 phút chi tiết theo từng mốc giây (Timeline 00:00 - 05:00) ([demo_script_5min.md](../../draft/edgeguard-app/reports/demo_script_5min.md)) *(PR #32 - Merged)*.
- [x] Lập trình bộ điều phối diễn tập và giả lập luồng mạng Wi-Fi Cafe ([run_demo_recording_scenario.py](../../draft/edgeguard-app/scripts/run_demo_recording_scenario.py), [simulate_cafe_traffic.py](../../draft/edgeguard-app/scripts/simulate_cafe_traffic.py)) *(PR #32 - Merged)*.
- [x] Soạn thảo hướng dẫn kỹ thuật ghi hình chia đôi màn hình 1080p 60fps ([README.md](../../draft/edgeguard-app/reports/video/README.md)) *(PR #32 - Merged)*.
- [x] Cấu hình an toàn tệp video lớn trong `.gitignore` (đã cấu hình `*.mp4`, `*.mov`).
- [x] Lập trình 15 unit tests chuyên trách replay engine và phòng vệ đa nền tảng (`test_demo_recording_engine.py`, `test_demo_recording_resilience.py`) *(PR #32 - Merged)*.
- [x] Hoàn thiện và tải lên Google Drive video demo `2:01` độ phân giải 2K (`2210x1440`, đã lồng tiếng) minh chứng quét `nmap` thật qua Wi-Fi + chặn IP, lưu liên kết tại [`demo/Link_video_demo.txt`](../../demo/Link_video_demo.txt) ([Video Demo](https://aceteam-uit.vercel.app/l/u4a0B4)).

### B. Phân hệ Bộ Slide Thuyết trình 16:9 (Bùi Thị Mỷ Cẩm & Đặng Chí Thanh - 50% - Hoàn thiện bản PPTX ✅)
- [x] Lập dàn ý chi tiết bộ slide thuyết trình bảo vệ đồ án CE340 (`plans/20261204-presentation-slides-architecture/plan.md`, chốt 10 phút báo cáo: `15` slide chính + `3` Phụ lục Q&A).
- [x] Biên soạn SSOT Markdown (`docs/academic/5-slide-bao-cao.md`) và script `scripts/generate_slides_pptx.py` (kèm OpenXML transition + entrance animations) xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.
- [x] Nhúng bảng đối chứng benchmark (`FP32` vs `INT8`), biểu đồ ablation, ảnh chụp thực địa và lộ trình demo 5 bước + link 2K tại Slide 12 (PR #52, bảo vệ Đợt 1 ngày `09/12/2026`).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng cam kết | Kết quả thực chứng | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Quy mô bộ Slide** | `15` slide chính (`10 phút`) | `15` slide chính + `3` phụ lục Q&A (`18` slide); tổng thời lượng kịch bản sau PR #52 là `10:21` (`621s` gồm `2:01` video) | ✅ PASS |
| **Tỷ lệ khung hình** | Chuẩn 16:9 Widescreen | `13.333 × 7.5` inches (`5_mau_slide_bao_cao.pptx`) | ✅ PASS |
| **Thời lượng video demo** | 2:00 - 5:00 phút | `2:01` (`121s`, tải Drive ngày `06/12/2026`) | ✅ PASS |
| **Độ phân giải video** | Tối thiểu 1080p Full HD | `2210x1440` (2K @ 60fps) | ✅ PASS |
| **Tỷ lệ phân vai nhóm** | 50% - 50% | Thanh `245s`, Cẩm `255s`, Video Demo `121s` (`621s` / `10:21`, bảo vệ Đợt 1 `09/12/2026`) | ✅ PASS |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Dàn ý chính thức nằm ở mục 5 của `plans/20261201-cam-report-and-slides/plan.md`. Dàn ý 18 slide dưới đây là bản dự kiến ban đầu, giữ lại để đối chiếu:
```text
CẤU TRÚC 18 SLIDE THUYẾT TRÌNH BẢO VỆ ĐỒ ÁN CE340
  Slide 01: Trang bìa (EdgeGuard NIDS - CE340 - GVHD ThS. Phan Đình Duy)
  Slide 02: Bối cảnh an ninh mạng Wi-Fi công cộng & Thách thức do thám
  Slide 03: Vấn đề cốt lõi: Tại sao phải dùng Edge AI thay vì Cloud AI?
  Slide 04: Mục tiêu đề tài & Giao kèo đầu ra (Outcome Contract)
  Slide 05: Kiến trúc tổng quan hệ thống 5 tầng (Local-First Architecture)
  Slide 06: Thu thập dữ liệu & Đặc tả 15 đặc trưng luồng mạng (CIC-IDS2017)
  Slide 07: Nghiên cứu đối chứng triệt tiêu đặc trưng (Ablation 80-D vs 15-D)
  Slide 08: Kỹ thuật chuẩn hóa phi tuyến On-Device Log1p
  Slide 09: Thiết kế mạng nơ-ron học sâu 1D-CNN Baseline (FP32)
  Slide 10: Kỹ thuật lượng tử hóa sau huấn luyện (Post-Training Quantization INT8)
  Slide 11: Module bắt gói tin Scapy & Bộ đệm vòng Ring Buffer
  Slide 12: Ứng dụng khay hệ thống Desktop System Tray Guard UI
  Slide 13: Ma trận thực nghiệm đối chứng định lượng (Latency, RAM, CPU)
  Slide 14: Video Demo trực quan (Chia đôi màn hình thời gian thực)
  Slide 15: Phân tích tiêu thụ tài nguyên và so sánh với ngưỡng môn học
  Slide 16: Các bài học kỹ thuật & Thách thức đã vượt qua
  Slide 17: Kết luận và Định hướng mở rộng trên phần cứng nhúng
  Slide 18: Lời cảm ơn & Phiên hỏi đáp (Q&A)
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🔲 **KẾ HOẠCH BÀN GIAO (08/12/2026):**
> 1. **Mục tiêu phase:** Hoàn thành bộ slide thuyết trình khoảng 13 - 15 slide 16:9 và video demo 5 phút chia đôi màn hình trước thềm buổi báo cáo nghiệm thu trước lớp.
> 2. **Chỉ dẫn cho Agent tiếp theo:** Sau khi hoàn thành Phase 10, tiến hành kích hoạt **Phase 11: Đóng Gói Hồ Sơ Nghiệm Thu & Kiểm Toán Nộp Bài**, chạy script `build_submit_package.py` xuất tệp zip cuối cùng `submit/25730067_25730013.zip` và hoàn tất hồ sơ nộp bài.
