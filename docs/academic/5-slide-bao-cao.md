# Kịch Bản Slide Bảo Vệ Đồ Án Cuối Kỳ CE340 (10 Phút)

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Thời lượng báo cáo:** `10 phút` (`600 giây`: Thanh `295s` + Cẩm `270s` + chung `35s`) + `5 - 10 phút` hỏi đáp
- **Tệp đích:** `docs/CE340_Slide_bao_cao.pptx` (16:9, `13.333 × 7.5 in`, sinh từ `docs/templates/5_mau_slide_bao_cao.pptx`)

---

## Slide 01 | Trang Chào Mừng & Bìa Đồ Án
- **Thời lượng:** 20s (0:00 - 0:20) | **Người nói:** Cẩm & Thanh | **Layout:** `Tiêu đề`
- **Tiêu đề chính:** EDGEGUARD NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng
- **Phụ đề:** Học phần: CE340.G12.LT.TTNT - Trí tuệ nhân tạo cho hệ thống nhúng
- **Thông tin nhóm:** GVHD: ThS. Phan Đình Duy | Đặng Chí Thanh (25730067) | Bùi Thị Mỷ Cẩm (25730013) | Nhóm 6 - 12/2026
- **Speaker Notes:** Kính chào Thầy Phan Đình Duy và các bạn. Nhóm 6 xin trình bày đồ án CE340: EdgeGuard NIDS, hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

---

## Slide 02 | Giới Thiệu Thành Viên & Lộ Trình Trình Bày
- **Thời lượng:** 30s (0:20 - 0:50) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (2 cột Thành viên & Mục lục)
- **Tiêu đề:** Giới thiệu Nhóm 6 & Lộ trình 10 phút
- **Cột trái (Thành viên & Luận điểm cốt lõi):**
  - **Đặng Chí Thanh (`25730067`, 50%):** Kiến trúc 5 tầng, bắt gói Scapy (Npcap/BPF), Tray UI & Video Demo.
  - **Bùi Thị Mỷ Cẩm (`25730013`, 50%):** Dữ liệu CIC-IDS2017, 1D-CNN, lượng tử hóa INT8, Benchmark & Đo xả pin.
  - **Thông điệp cốt lõi:** Ở quán cà phê không thể gắn bo mạch rời vào router của quán; laptop cá nhân là thiết bị nhúng với card Wi-Fi = Cảm biến, CPU đơn luồng = Xử lý, Tray/Firewall = Chấp hành (0 VNĐ).
- **Cột phải (Mục lục 5 phần):**
  - **1. Tổng quan & Mục tiêu (40s)**
  - **2. Cơ sở lý thuyết & Định vị (40s)**
  - **3. Thiết kế Hệ thống (3p05s)**
  - **4. Thực nghiệm & Demo (3p35s)**
  - **5. Tổng kết, Tham khảo & Q&A (1p10s)**
- **Speaker Notes:** Nhóm gồm 2 thành viên chia đều 50%-50%. Điểm xuất phát của đề tài là tại quán cà phê, người dùng không thể gắn Raspberry Pi vào router, nên chính laptop phải đóng vai trò thiết bị biên.

---

## Slide 03 | 1. Tổng Quan: Bài Toán Wi-Fi Công Cộng & Mục Tiêu Nhúng
- **Thời lượng:** 40s (0:50 - 1:30) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (2 thẻ + 4 KPI)
- **Tiêu đề:** 1. Tổng quan: Wi-Fi công cộng & Ngân sách chung sống
- **Cột trái (Khoảng trống bảo vệ đầu cuối):**
  - Wi-Fi thiếu Client Isolation; `nmap -sS/-sT` dò SSH, SMB, dev ports trong vài giây.
  - VPN / AdGuard chỉ mã hóa/lọc lưu lượng ra Internet, không giám sát quét cổng nội bộ.
  - Firewall mặc định chặn theo luật tĩnh; Snort/Suricata nặng; Cloud AI lộ gói tin riêng tư và tăng độ trễ.
- **Cột phải (4 Ràng buộc Nhúng trên Thiết bị Dùng chung):**
  - Độ trễ suy luận `< 2,0 ms` / luồng (đề cương `< 1,5 ms`).
  - RAM lõi AI `≤ 10,0 MB`; CPU chạy nền `< 1,5%`.
  - Nén trọng số INT8 `3 - 4x`, suy giảm độ chính xác `< 1%`, popup `< 3,0 s`, `100%` ngoại tuyến.
- **Nguồn chân trang:** `Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)`
- **Speaker Notes:** Khác thiết bị nhúng chuyên dụng, laptop phải chạy đồng thời với trình duyệt và công việc của người dùng. Do đó ngân sách chung sống về độ trễ, RAM và CPU là tiêu chí cốt lõi.

---

## Slide 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu
- **Thời lượng:** 40s (1:30 - 2:10) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (Trái lý thuyết, Phải bảng định vị)
- **Tiêu đề:** 2. Cơ sở lý thuyết & Định vị nghiên cứu
- **Cột trái:** Luồng 5-tuple & `nmap` (`2-4` gói, cờ `RST`), `1D-CNN` chia sẻ trọng số, lượng tử hóa INT8 (`q = round(x/s) + z`), ONNX Runtime tuần tự (`intra_op = 1`).
- **Cột phải (Bảng định vị):** Qazi [3] (`98,96%`, không thiết bị biên); Im & Lee [4] (nRF52840, `20,44 KB` flash); Realguard [5] (Raspberry Pi gateway, `99,57%`); **EdgeGuard** (Laptop CPU không GPU, 1D-CNN INT8 quét cổng TCP `-sS/-sT`, Holdout `98,50%`, `7.868 B`, `20-52 µs`).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)`
- **Speaker Notes:** Kế thừa 1D-CNN từ Qazi và hướng triển khai gọn nhẹ của Realguard, nhóm dịch chuyển điểm suy luận từ gateway xuống trực tiếp máy cá nhân cần bảo vệ.

---

## Slide 05 | 3.1 Kiến Trúc Tổng Thể 5 Tầng (Zero-Sensor)
- **Thời lượng:** 45s (2:10 - 2:55) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (Trái 5 tầng, Phải sơ đồ)
- **Tiêu đề:** 3.1 Kiến trúc 5 tầng theo vòng lặp nhúng
- **Cột trái (Khớp 1-1 sơ đồ `report_architecture.png`):**
  - **Tầng 1 - Cảm biến:** Card mạng Wi-Fi / Ethernet sẵn có trên laptop (chi phí `0 VNĐ`).
  - **Tầng 2 - Thu nhận:** Scapy AsyncSniffer (lọc nhân `tcp or udp`), hàng đợi vòng `1.000` gói.
  - **Tầng 3 - Trích đặc trưng:** Gom luồng 5-tuple, tính `15` đặc trưng, lọc `13` chiều & chuẩn hóa `log1p(x)`.
  - **Tầng 4 - Suy luận AI biên:** Mô hình `1D-CNN INT8` chạy đơn luồng trên ONNX Runtime CPU.
  - **Tầng 5 - Quyết định & Chấp hành:** `P ≥ 0,70` (`≥ 3` luồng / `3 s`), Tray PySide6 & `FirewallBlocker` (`--live-firewall`).
- **Hình ảnh bên phải:** `draft/edgeguard-app/reports/figures/report_architecture.png`
- **Nguồn chân trang:** `Nguồn: docs/edge-nids-architecture.md & Hình 3.1`
- **Speaker Notes:** Hệ thống gồm 5 tầng dữ liệu đi một chiều: từ cảm biến card mạng qua tầng thu nhận giới hạn bộ nhớ, trích đặc trưng, suy luận INT8 và tầng quyết định chấp hành cảnh báo hoặc chặn IP.

---

## Slide 06 | 3.2 Thiết Kế Phần Cứng & Đường Đi Gói Tin
- **Thời lượng:** 45s (2:55 - 3:40) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (Bảng trên + Hình dưới)
- **Tiêu đề:** 3.2 Phần cứng mục tiêu & Đường đi gói tin
- **Bảng phần cứng:** Máy 1 Lenovo 83LK (i5-12450HX, L1d `32-48 KB`, RAM `15,7 GB`, AX203, Win 11 + Npcap) vs Máy 2 MacBook Pro 18,3 (M1 Pro, L1d `64-128 KB`, RAM `16 GB`, Wi-Fi 6 `en0`, macOS 26.4.1 + BPF).
- **Hình ảnh:** `draft/edgeguard-app/reports/figures/report_hardware_path.png` + Thẻ tối ưu: trọng số `7.868 B` nhỏ hơn L1d (`32-48 KB` ở M1; `64-128 KB` ở M2), lọc BPF ở nhân, `0 VNĐ`.
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2 & Hình 3.2)`
- **Speaker Notes:** Nhóm đo đạc trên 2 kiến trúc laptop thật: Windows x86_64 dùng Npcap và macOS ARM64 dùng BPF. Toàn bộ trọng số INT8 dưới 8 KB nên nằm gọn trong L1 Data Cache.

---

## Slide 07 | 3.3 Pipeline Phần Mềm & Triệt Tiêu Báo Nhầm
- **Thời lượng:** 45s (3:40 - 4:25) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (2 Hình + 2 Thẻ)
- **Tiêu đề:** 3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm
- **Hình ảnh:** `report_flow_decision.png` (Trái) & `report_false_alerts.png` (Phải).
- **Nội dung:** Trước khi sửa (phân loại dở dang) gây báo nhầm `60/70` lần chạy với kết nối HTTPS mở sẵn; sau khi sửa (chỉ xét luồng kết thúc `FIN/RST/Timeout` từ IP ngoài): `0/35` cấu hình bình thường báo nhầm, bắt `10/10` đợt quét trong `≤ 0,065 s` (ở `RTT ≤ 5 ms`).
- **Nguồn chân trang:** `Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json`
- **Speaker Notes:** Khi kiểm thử cả chuỗi xử lý, nhóm phát hiện kết nối trình duyệt mở sẵn từng gây 60/70 lần báo nhầm. Chuyển sang phân loại khi luồng kết thúc và chỉ tính luồng từ ngoài đã đưa báo nhầm về 0/35.

---

## Slide 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8
- **Thời lượng:** 50s (4:25 - 5:15) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (Trái bảng & thẻ, Phải biểu đồ)
- **Tiêu đề:** 3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8
- **Nội dung:** `13` đầu vào (bỏ `SYN`/`ACK` bị lệch `SYN=0` trong CIC-IDS2017); `7.602` tham số, `17.328` phép nhân cộng; INT8 nén trọng số `3,86x` (`30.408 -> 7.868 B`), tệp ONNX `31,66 -> 15,61 KB`, đồng thuận `99,971%`, nhưng chậm hơn FP32 `1,7 - 1,9x` vì đồ thị động thêm `22` nút (`33` vs `11`).
- **Hình ảnh:** `draft/edgeguard-app/reports/figures/report_model_size.png`
- **Nguồn chân trang:** `Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json`
- **Speaker Notes:** Đây là bài học nhúng quan trọng: với mô hình chỉ 17 nghìn phép nhân cộng, lượng tử hóa động nén trọng số 3,86 lần nhưng thêm 22 nút tính scale lúc chạy nên chậm hơn FP32 khoảng 1,7 đến 1,9 lần.

---

## Slide 09 | 4.1 Độ Chính Xác & Kiểm Định Mở Rộng
- **Thời lượng:** 40s (5:15 - 5:55) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (Bảng trên + 2 Hình dưới)
- **Tiêu đề:** 4.1 Độ chính xác Holdout & 108.611 luồng (argmax)
- **Bảng đối chiếu (`argmax`, ghi chú ngưỡng triển khai `0,70`: FPR `0,85%`):**
  - `1D-CNN FP32`: Holdout `98,50%` | Recall mở rộng `98,70%`, Báo nhầm `1,03%`, F1 `0,6180`.
  - `1D-CNN INT8`: Holdout `98,50%` | Recall mở rộng `98,70%`, Báo nhầm `1,03%`, F1 `0,6178`.
  - `Cây quyết định (depth=3)`: Holdout `97,75%` | Recall `97,29%`, Báo nhầm `3,45%`, F1 `0,3245`.
  - `Ngưỡng 1 đặc trưng`: Holdout `91,00%` | Recall `94,25%`, Báo nhầm `10,05%`, F1 `0,1378`.
- **Hình ảnh:** `phase03_training_and_confusion.png` & `phase07_extended_accuracy_ci.png`.
- **Nguồn chân trang:** `Nguồn: reports/phase07_extended_evaluation.json (argmax & ngưỡng 0,70)`
- **Speaker Notes:** INT8 chỉ giảm 0,02 điểm phần trăm F1 trên 108.611 luồng (Holdout không đổi) và giảm báo nhầm 3,3 lần so với cây quyết định. Ở ngưỡng triển khai 0,70, báo nhầm giảm tiếp còn 0,85%; hệ thống gom ≥ 3 luồng/3 giây do mất cân bằng 117:1.

---

## Slide 10 | 4.2 Hiệu Năng Thiết Bị Thật & Năng Lượng
- **Thời lượng:** 45s (5:55 - 6:40) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (2 Hình trái + 4 KPI & thẻ phải)
- **Tiêu đề:** 4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng
- **Hình ảnh:** `report_embedded_budget.png` & `phase07_latency_distribution.png`.
- **Số liệu:** Latency INT8 `20,4 µs` (M2) / `51,8 µs` (M1, max `626 µs`); RAM lõi `5,6 - 6,5 MB` (RSS Python `86,3 MB`, 2/59 lần CI Linux chạm `10,55 - 10,68 MB`); CPU `2,35%` 1 luồng / `0,20%` toàn máy; Bơm `10.000 gói/s` (hàng đợi thử nghiệm `500` gói, đạt `7.329 gói/s`, RAM `+0,08 MB`); Đo xả pin 4 lượt 44 phút tăng `+94,2 .. +387,6 mW` (`+1,21% .. +4,67%`).
- **Nguồn chân trang:** `Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json`
- **Speaker Notes:** Độ trễ INT8 chỉ chiếm 1-3% ngân sách 2 ms. Về pin trên Máy 1 qua 4 lượt 44 phút, EdgeGuard chỉ tăng 1,21-4,67% công suất xả.

---

## Slide 11 | 4.3 Kết Quả Triển Khai Thực Địa & Giới Hạn RTT
- **Thời lượng:** 40s (6:40 - 7:20) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (3 Ảnh trái + Đồ thị RTT phải)
- **Tiêu đề:** 4.3 Triển khai thực địa qua Wi-Fi & Giới hạn RTT
- **Hình ảnh:** `01_popup_network_secure.png`, `09_live_nmap_alert_block_button.png`, `12_live_blocked_ips_active.png` & `report_rtt_sweep.png`.
- **Nội dung:** Đợt `02/12` (`INT8`): bắt `137` luồng PortScan (`44-47` luồng/đợt), `10` cảnh báo đúng IP, cô lập `24/24` cổng `filtered` (RTT router `4,14 ms`). Đợt `03/12` (`--live-firewall`): popup giữ nút `Block IP Now` `30 s`, route blackhole tức thời & lưu `Forensic Logs`. Giới hạn: cổng đóng `RTT ≥ 6 ms` rơi dưới ngưỡng `0,70` (trung vị train `0,69 ms`), cổng mở bắt tới `30-80 ms`.
- **Nguồn chân trang:** `Nguồn: reports/real_nmap_test_macos.json & scan_open_ports_rtt.json`
- **Speaker Notes:** Ứng dụng chạy thực tế qua Wi-Fi bắt trọn 24/24 cổng quét và cô lập IP ngay trên macOS. Tuy nhiên ở RTT từ 6 ms trở lên, dò cổng đóng bị bỏ sót do lệch phân bố thời lượng tập train.

---

## Slide 12 | 4.4 Video Demo Thực Nghiệm (Kẹp Gần Cuối)
- **Thời lượng:** 90s (7:20 - 8:50) | **Người nói:** Thanh | **Layout:** `Trang trong 1` (Poster & Link Demo + Kịch bản 3 bước)
- **Tiêu đề:** 4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi
- **Khung chính:** `08_windows_nmap_filtered_terminal.png` & `15_live_forensic_threats_only.png` + Nút bấm hyperlink tới `https://aceteam-uit.vercel.app/l/u4a0B4` + Dự phòng offline `python main.py --cli --simulate --mode int8`.
- **Cột phải (3 bước):** (1) Nền `NETWORK SECURE` (`en0`, `192.168.1.164`); (2) Win 11 quét `nmap -sT` 24 cổng -> `INTRUSION ALERT!`; (3) Nhấn `Block IP Now` -> `24/24` cổng `filtered`, kiểm chứng `Blocked IPs`.
- **Nguồn chân trang:** `Nguồn: demo/Link_video_demo.txt & docs/screenshots/08..15`
- **Speaker Notes:** (Phát video demo) Đây là bản quay đối chứng trực tiếp qua Wi-Fi giữa Windows 11 và macOS. Khi Win 11 quét 24 cổng, EdgeGuard phát hiện trong tích tắc và chặn IP bằng route blackhole.

---

## Slide 13 | 5. Tổng Kết, Đánh Giá Mục Tiêu & Hướng Phát Triển
- **Thời lượng:** 40s (8:50 - 9:30) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (4 thẻ Đạt / Chưa đạt / Bài học / Hướng phát triển)
- **Tiêu đề:** 5. Tổng kết nghiệm thu & Hướng phát triển
- **Nội dung:** Đạt (`98,50%`, nén `3,86x`, Holdout `ΔF1 = 0`, mở rộng `0,02 điểm %`, `20-52 µs`, RAM lõi `5,6-6,5 MB`, cảnh báo `≤ 0,065 s` ở `RTT ≤ 5 ms`, chặn thật `24/24` cổng Wi-Fi, pin `+1,2%..+4,7%`); Chưa đạt (CPU 1 luồng `2,35%`, RSS Python `86,3 MB`, INT8 động chậm hơn FP32, giới hạn `RTT ≥ 6 ms`); 3 bài học & 4 hướng phát triển (C++/Rust, Static INT8/NPU, Wi-Fi RTT thật, Null/FIN/UDP/MCU).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)`
- **Speaker Notes:** Tổng kết lại, đồ án đã chứng minh laptop có thể tự phòng vệ AI ngoại tuyến với chi phí 0 đồng, đồng thời chỉ rõ nguyên nhân kỹ thuật của các hạn chế và lộ trình khắc phục bằng C++ và Static INT8.

---

## Slide 14 | Tài Liệu Tham Khảo
- **Thời lượng:** 15s (9:30 - 9:45) | **Người nói:** Cẩm | **Layout:** `Trang trong 1` (2 cột chuẩn IEEE)
- **Tiêu đề:** Tài liệu tham khảo (Chuẩn IEEE)
- **Danh sách:** `[1]..[13]` khớp nguyên mã đánh số trong `docs/academic/4-bao-cao-do-an.md` (1 tài liệu trên mỗi chỉ mục).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Mục Tài liệu tham khảo)`
- **Speaker Notes:** Đây là 13 nguồn tài liệu tham khảo chuẩn IEEE xuyên suốt báo cáo và thực nghiệm.

---

## Slide 15 | Cảm Ơn Thầy Cô & Các Bạn - Hỏi Đáp (Q&A)
- **Thời lượng:** 15s (9:45 - 10:00) | **Người nói:** Thanh & Cẩm | **Layout:** `BLANK`
- **Tiêu đề chính:** XIN CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!
- **Phụ đề:** Kính mời Thầy và các bạn đặt câu hỏi thảo luận (Q&A: 5 - 10 phút)
- **Thông tin đính kèm (kèm hyperlink click mở):** Thành viên Nhóm 6, Repo GitHub & Video Demo `https://aceteam-uit.vercel.app/l/u4a0B4`.
- **Speaker Notes:** Phần trình bày của Nhóm 6 đến đây là kết thúc. Xin cảm ơn Thầy và các bạn, mời Thầy và các bạn đặt câu hỏi.

---

## Slide 16 | Phụ Lục A: 15 Đặc Trưng Luồng & Feature Ablation
- **Thời lượng:** Backup Q&A | **Layout:** `Trang trong 1`
- **Nội dung:** Bảng 5-Fold CV (`Full-78D`, `Edge-15D`, `Edge-13D-noFlags (CNN)`, `Minimal-4D`), Stress Test cờ TCP (`SYN=1, ACK=tot_bwd_pkts`: `15-D` tụt `0,9263` vs `13-D` giữ `0,9851`) + Hình `feature_importance_top15.png` (Top 15 / 78 đặc trưng, 5/15 thuộc Edge-15D) & `phase02_input_dim_cost.png`.
- **Nguồn chân trang:** `Nguồn: src/config.py, ablation_study_feature_selection.csv & phase03_feature_set_comparison.json`
- **Speaker Notes:** Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: loại bỏ 2 cột đếm cờ bị lệch nhãn SYN=0 trong CIC-IDS2017.

---

## Slide 17 | Phụ Lục B: Tăng Cường RTT (5 Seed) & Kiểm Định McNemar
- **Thời lượng:** Backup Q&A | **Layout:** `Trang trong 1`
- **Nội dung:** Bảng 3 cấu hình × 5 seed trên đủ 6 mốc `1/5/10/20/30/50 ms` (`4/0/0/0/0/0`, `4/4/4/4/4/3`, `4/4/4/4/4/4`), giải thích giữ mô hình gốc (dao động seed `0,81-1,68%`, seed 43 trượt `1 ms`) + Kiểm định McNemar (`CNN vs Tree`: `3.224` vs `614`, `p ≈ 0`; `FP32 vs INT8` ngưỡng `0,70`: `24` vs `16`, `p = 0,268`).
- **Nguồn chân trang:** `Nguồn: reports/rtt_augmentation_experiment.json & phase07_extended_evaluation.json`
- **Speaker Notes:** Phụ lục B trình bày chi tiết đánh đổi khi tăng cường RTT qua 5 seed và kiểm định McNemar chứng minh INT8 giữ vững chất lượng tương đương FP32.

---

## Slide 18 | Phụ Lục C: Chi Tiết Đo Xả Pin & Kiểm Định 7 Tầng
- **Thời lượng:** Backup Q&A | **Layout:** `Trang trong 1`
- **Nội dung:** Bảng đo xả pin 4 lượt × 44 phút trên Máy 1 (`+94,2 mW` / `+1,21%` trung vị; `+206,8 mW` / `+2,37%` dung lượng; `+387,6 mW` / `+4,67%` trung bình) & `273` mục kiểm thử (`270` đạt, `2` skip phụ thuộc OS/thiếu CSV gốc, `1` xfail RTT `10 ms`), đạt 7/7 tầng `verify_final.py`.
- **Nguồn chân trang:** `Nguồn: reports/phase07_battery_drain.json & verify_final.py`
- **Speaker Notes:** Phụ lục C cung cấp số đo chi tiết công suất xả pin theo 3 cách tính trên Windows 11 cùng 7 tầng kiểm định tự động.
