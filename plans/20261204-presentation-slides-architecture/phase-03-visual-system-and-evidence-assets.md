---
phase: "03"
title: "Hệ Thống Thị Giác, Màu Sắc & Ánh Xạ Minh Chứng"
status: completed
effort: "1.5h"
owner: "Bùi Thị Mỷ Cẩm & Đặng Chí Thanh"
---

# Phase 03: Hệ Thống Thị Giác, Màu Sắc & Ánh Xạ Minh Chứng

## 1. Bảng Màu Chuẩn Hóa (Kế Thừa Template `5_mau_slide_bao_cao.pptx`)

Sử dụng hệ màu nhất quán từ `ppt/theme/theme1.xml` của biểu mẫu giảng viên kết hợp quy chuẩn chống mù màu và độ tương phản WCAG AA (`≥ 4.5:1`):

| Vai Trò Ngữ Nghĩa | Mã Hex (Không `#` trong code) | Áp Dụng Trên Slide |
| :--- | :---: | :--- |
| **Nền chính nội dung** | `FFFFFF` / `F8FAFC` | Nền trang nội dung sáng, thẻ tóm tắt |
| **Chữ chính (Deep Slate)** | `2A2F4F` | Toàn bộ văn bản chính, bullet, bảng |
| **Tiêu đề / Header (UIT Navy)** | `1C305E` | Nền slide bìa/kết thúc, thanh tiêu đề, header bảng |
| **Nhấn Tích Cực / FP32 (Blue)** | `0071FF` | Đường/cột baseline FP32, thông số chính, thẻ kiến trúc |
| **Nhấn Kết Quả / SECURE (Green)** | `41855B` | Trạng thái ĐẠT, `NETWORK SECURE`, kết quả INT8 nhỏ gọn |
| **Cảnh Báo Nhẹ / INT8 (Amber/Orange)** | `DE8F05` | So sánh đối chứng INT8, lưu ý giới hạn / trade-off |
| **Báo Động / Tấn Công (Coral Red)** | `EC7171` | Trạng thái `INTRUSION ALERT`, luồng `PortScan`, điểm chưa đạt |
| **Nền Thẻ Phụ & Đường Kẻ** | `F4F8FC` / `D0D7E2` | Nền card thông tin, đường viền bảng và dòng xen kẽ |

*Lưu ý kỹ thuật:* Không dùng đồng thời Xanh lá - Đỏ làm cặp đối xứng duy nhất trên biểu đồ tự vẽ; ưu tiên cặp Xanh dương (`0071FF`) - Cam (`DE8F05`) hoặc có nhãn chữ kèm biểu tượng (`Đạt` / `Chưa đạt`).

## 2. Quy Chuẩn Typography & Bố Cục Màn Hình (13.333 × 7.5 in)

- **Phông chữ:** `Arial` (khớp 100% `majorFont` và `minorFont` trong biểu mẫu `5_mau_slide_bao_cao.pptx`).
- **Thang kích thước chữ:**
  - Tiêu đề Bìa: `32 - 36 pt` Bold | Phụ đề Bìa: `18 pt`.
  - Tiêu đề Slide nội dung: `22 - 24 pt` Bold (ngắn gọn dưới 55 ký tự, nằm trên 1 dòng).
  - Tiêu đề Thẻ / Cột: `16 - 18 pt` Bold.
  - Nội dung chính / Bullet: `14 - 16 pt` Regular (tối đa 4-5 dòng/khối, không viết đoạn văn).
  - Bảng biểu: Header `13 pt` Bold (chữ trắng trên nền `1C305E`), Ô dữ liệu `12 pt` (số liệu căn phải).
  - Chú thích ảnh & Nguồn JSON chân trang: `10 - 11 pt` (tuyệt đối không nhỏ hơn `10 pt`).
- **Kỷ luật khoảng trống & phân bố:**
  - Lề an toàn `0.5 in` bốn phía; khoảng cách tối thiểu giữa các khối `≥ 0.15 in`.
  - Không đặt đường kẻ trang trí màu dưới tiêu đề (tránh dấu vết slide sinh máy móc).
  - Luôn luân phiên bố cục: không dùng cùng 1 kiểu layout cho 3 slide liên tiếp.
  - Tối đa **2 accent card** nổi bật trên mỗi slide.
  - Slide có số liệu thực nghiệm bắt buộc ghi tên tệp nguồn ở chân trang (ví dụ: `Nguồn: reports/empirical_benchmark_metrics.json`).

## 3. Bảng Ánh Xạ 1-1 Toàn Bộ Tài Nguyên Minh Chứng (Figures & Screenshots)

| Slide | Tệp Hình Ảnh / Biểu Đồ Đính Kèm | Nguồn Dữ Liệu Xác Thực | Bố Cục Đề Xuất |
| :---: | :--- | :--- | :--- |
| **05** | `draft/edgeguard-app/reports/figures/report_architecture.png` | `docs/edge-nids-architecture.md` | Trái chữ (35%) - Phải sơ đồ (65%) |
| **06** | `draft/edgeguard-app/reports/figures/report_hardware_path.png` | `docs/academic/4-bao-cao-do-an.md` (Mục 3.2) | Trên bảng phần cứng - Dưới sơ đồ gói tin |
| **07** | `draft/edgeguard-app/reports/figures/report_flow_decision.png`<br>`draft/edgeguard-app/reports/figures/report_false_alerts.png` | `reports/flow_classification_e2e.json`<br>`reports/flow_classification_e2e_before_fix.json` | Hai cột ngang: Trái lưu đồ - Phải biểu đồ báo nhầm |
| **08** | `draft/edgeguard-app/reports/figures/report_model_size.png`<br>(Phụ lục thêm `phase02_ablation_f1.png`) | `reports/empirical_benchmark_metrics.json`<br>`reports/phase02_ablation.json` | Trái bảng thông số 1D-CNN - Phải biểu đồ nén & nút đồ thị |
| **09** | `draft/edgeguard-app/reports/figures/phase03_training_and_confusion.png`<br>`draft/edgeguard-app/reports/figures/phase07_extended_accuracy_ci.png` | `reports/phase07_extended_evaluation.json` | Trên bảng 4 mô hình - Dưới 2 biểu đồ song song |
| **10** | `draft/edgeguard-app/reports/figures/report_embedded_budget.png`<br>`draft/edgeguard-app/reports/figures/phase07_latency_distribution.png` | `reports/empirical_benchmark_metrics.json`<br>`reports/phase07_latency_memory.json`<br>`reports/phase07_battery_drain.json` | Trái 2 biểu đồ xếp dọc - Phải thẻ số đo & xả pin |
| **11** | `docs/screenshots/01_popup_network_secure.png`<br>`docs/screenshots/09_live_nmap_alert_block_button.png`<br>`docs/screenshots/12_live_blocked_ips_active.png`<br>`draft/edgeguard-app/reports/figures/report_rtt_sweep.png` | `reports/real_nmap_test_macos.json`<br>`reports/scan_open_ports_rtt.json` | Trái lưới 3 ảnh UI thật - Phải đồ thị giới hạn RTT |
| **12** | Video `demo/Link_video_demo.txt` (cắt clip 60-90s hoặc nhúng MP4)<br>Ảnh đối chứng: `docs/screenshots/08_windows_nmap_filtered_terminal.png` & `15_live_forensic_threats_only.png` | `demo/Link_video_demo.txt`<br>`reports/real_nmap_test_macos.json` | Khung Video 70% bên trái - Kịch bản 3 bước 30% bên phải |
| **16** | `draft/edgeguard-app/reports/figures/feature_importance_top15.png`<br>`draft/edgeguard-app/reports/figures/phase02_input_dim_cost.png` | `reports/phase02_ablation.json` | Phụ lục A: Bảng 15 đặc trưng + 2 biểu đồ |
| **17** | Dữ liệu Bảng 4.3 (RTT Augmentation) | `reports/rtt_augmentation_experiment.json` | Phụ lục B: Bảng 3 cấu hình × 5 seed + McNemar |
| **18** | Dữ liệu Đo pin & Kiểm định 7 tầng | `reports/phase07_battery_drain.json` & `verify_final.py` | Phụ lục C: 2 thẻ song song (Pin + 270 unit tests) |

## 4. Quy Tắc Chống Méo Ảnh

Trong script `python-pptx`, khi chèn bất kỳ ảnh `.png` nào, bắt buộc đọc kích thước gốc `(W_px, H_px)` bằng `PIL.Image`, tính tỷ lệ `ratio = W_px / H_px`, và chỉ truyền **1 chiều** (`width` hoặc `height`) hoặc tính chiều còn lại chính xác theo `height = width / ratio` để không bao giờ làm biến dạng sơ đồ hoặc ảnh chụp màn hình.

## 5. Checklist Hoàn Thành Phase 03

- [x] Xác minh tồn tại 100% đường dẫn ảnh trong bảng ánh xạ trên máy cục bộ trước khi viết script.
- [x] Chốt bảng màu và font thống nhất với `5_mau_slide_bao_cao.pptx`.
- [x] Xác nhận không có 3 slide liên tiếp trùng kiểu bố cục (layout diversity).
