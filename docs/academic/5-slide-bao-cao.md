# Kịch Bản Slide Bảo Vệ Đồ Án Cuối Kỳ CE340 (10 Phút)

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Thời lượng báo cáo:** `10 phút` (`600 giây`: Thanh `295s` + Cẩm `270s` + chung `35s`) + `5 - 10 phút` hỏi đáp
- **Kịch bản lời thoại chi tiết:** [`draft/edgeguard-app/slides/script.md`](../../draft/edgeguard-app/slides/script.md)
- **Tệp đích:** `docs/CE340_Slide_bao_cao.pptx` (16:9, `13.333 × 7.5 in`, phong cách khối vuông UIT sinh từ `docs/templates/5_mau_slide_bao_cao.pptx`)

---

## Slide 01 | Trang Chào Mừng & Bìa Đồ Án
- **Thời lượng:** 20s (0:00 - 0:20) | **Người nói:** Cẩm & Thanh | **Layout:** `Tiêu đề`
- **Tiêu đề chính:** EDGEGUARD NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng
- **Phụ đề:** Học phần: CE340.G12.LT.TTNT - Trí tuệ nhân tạo cho hệ thống nhúng
- **Thông tin nhóm:** GVHD: ThS. Phan Đình Duy | Đặng Chí Thanh (25730067) | Bùi Thị Mỷ Cẩm (25730013) | Nhóm 6 - 12/2026
- **Speaker Notes:** Kính chào Thầy Phan Đình Duy và các bạn. Nhóm 6 xin trình bày đồ án CE340: EdgeGuard NIDS, hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

---

## Slide 02 | Giới Thiệu Thành Viên & Nội Dung Trình Bày
- **Thời lượng:** 30s (0:20 - 0:50) | **Người nói:** Thanh | **Layout:** 2 cột + Thẻ ý tưởng cốt lõi
- **Tiêu đề:** Giới thiệu Nhóm 6 & Nội dung trình bày
- **Nội dung:** Thành viên (Thanh 50% - Cẩm 50%); ý tưởng cốt lõi (tại quán cà phê không thể gắn bo mạch vào router -> laptop là thiết bị biên `0 VNĐ`: Card Wi-Fi -> CPU -> Khay/Tường lửa); Mục lục 5 phần chính.
- **Speaker Notes:** Nhóm gồm 2 thành viên chia đều 50%-50%. Điểm xuất phát của đề tài là tại quán cà phê, người dùng không thể gắn Raspberry Pi vào router, nên chính laptop phải đóng vai trò thiết bị biên.

---

## Slide 03 | 1. Tổng Quan: Wi-Fi Công Cộng & Ràng Buộc Nhúng
- **Thời lượng:** 40s (0:50 - 1:30) | **Người nói:** Thanh | **Layout:** 2 cột vấn đề/mục tiêu + 4 ô KPI vuông
- **Tiêu đề:** 1. Tổng quan: Wi-Fi công cộng & Ràng buộc nhúng
- **Nội dung:** Wi-Fi thiếu cách ly, `nmap` quét cổng trong vài giây; VPN/Firewall tĩnh/Cloud AI không phù hợp; 4 KPI ràng buộc (`< 2,0 ms`, `≤ 10 MB`, `< 1,5% CPU`, `< 1,0%` suy giảm INT8).
- **Nguồn chân trang:** `Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)`
- **Speaker Notes:** Khác thiết bị nhúng chuyên dụng, laptop phải chạy đồng thời với trình duyệt và công việc của người dùng. Do đó ngân sách chung sống về độ trễ, RAM và CPU là tiêu chí cốt lõi.

---

## Slide 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu
- **Thời lượng:** 40s (1:30 - 2:10) | **Người nói:** Cẩm | **Layout:** 3 khối vector (`Flow` -> `1D-CNN` -> `INT8`) + Bảng định vị 4 công trình
- **Tiêu đề:** 2. Cơ sở lý thuyết & Định vị nghiên cứu
- **Nội dung:** Luồng 5-tuple (`2 - 4` gói `RST`), `1D-CNN` trên vector `13` chiều, nén trọng số INT8 + ONNX Runtime (`intra_op = 1`); Bảng định vị Qazi [3], Im & Lee [4], Realguard [5], **EdgeGuard** (`98,50%`, `7.868 B`, `20 - 52 µs`).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)`
- **Speaker Notes:** Kế thừa 1D-CNN từ Qazi và hướng triển khai gọn nhẹ của Realguard, nhóm dịch chuyển điểm suy luận từ gateway xuống trực tiếp máy cá nhân cần bảo vệ.

---

## Slide 05 | 3.1 Kiến Trúc 5 Tầng Theo Vòng Lặp Nhúng
- **Thời lượng:** 45s (2:10 - 2:55) | **Người nói:** Thanh | **Layout:** Sơ đồ khối 5 tầng vector native (`Tầng 1 -> Tầng 5`) + Thẻ nguyên tắc
- **Tiêu đề:** 3.1 Kiến trúc 5 tầng theo vòng lặp nhúng
- **Nội dung:** Sơ đồ luồng một chiều 5 tầng: `Tầng 1 Cảm biến` -> `Tầng 2 Thu nhận (Scapy, 1.000 gói)` -> `Tầng 3 Đặc trưng (15 -> 13 chiều, log1p)` -> `Tầng 4 AI Biên (1D-CNN INT8)` -> `Tầng 5 Chấp hành (≥ 3 luồng/3s, Tray & Firewall)`; Nguyên tắc Drop-Oldest và Whitelist Gateway.
- **Nguồn chân trang:** `Nguồn: docs/edge-nids-architecture.md`
- **Speaker Notes:** Hệ thống gồm 5 tầng dữ liệu đi một chiều: từ cảm biến card mạng qua tầng thu nhận giới hạn bộ nhớ, trích đặc trưng, suy luận INT8 và tầng quyết định chấp hành cảnh báo hoặc chặn IP.

---

## Slide 06 | 3.2 Phần Cứng Mục Tiêu & Đường Đi Gói Tin
- **Thời lượng:** 45s (2:55 - 3:40) | **Người nói:** Thanh | **Layout:** Bảng phần cứng 2 máy + Chuỗi đường đi gói tin 5 bước vector native
- **Tiêu đề:** 3.2 Phần cứng mục tiêu & Đường đi gói tin
- **Nội dung:** Máy 1 Lenovo 83LK (i5-12450HX, L1d `32-48 KB`, AX203, Win 11 + Npcap) vs Máy 2 MacBook Pro 18,3 (M1 Pro, L1d `64-128 KB`, `en0`, macOS + BPF); Chuỗi `Sóng Wi-Fi -> Card Wi-Fi -> Nhân OS -> Ring Buffer -> CPU & L1 Cache (7.868 B)`.
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2)`
- **Speaker Notes:** Nhóm đo đạc trên 2 kiến trúc laptop thật: Windows x86_64 dùng Npcap và macOS ARM64 dùng BPF. Toàn bộ trọng số INT8 dưới 8 KB nên nằm gọn trong L1 Data Cache.

---

## Slide 07 | 3.3 Chuỗi Xử Lý Luồng & Triệt Tiêu Báo Nhầm
- **Thời lượng:** 45s (3:40 - 4:25) | **Người nói:** Thanh | **Layout:** 4 khối dọc chuỗi xử lý (`1..4`) + Biểu đồ `report_false_alerts.png` + Thẻ sửa lỗi
- **Tiêu đề:** 3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm
- **Nội dung:** 4 bước xử lý (`Đợi FIN/RST hoặc rảnh > 3s` -> `1D-CNN P ≥ 0,70` -> `Chỉ xét IP ngoài` -> `Gom ≥ 3 luồng/3s`); Biểu đồ `report_false_alerts.png` (`60/70 -> 0/35`, phát hiện `10/10` trong `≤ 0,065 s` ở `RTT ≤ 5 ms`).
- **Nguồn chân trang:** `Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json`
- **Speaker Notes:** Khi kiểm thử cả chuỗi xử lý, nhóm phát hiện kết nối trình duyệt mở sẵn từng gây 60/70 lần báo nhầm. Chuyển sang phân loại khi luồng kết thúc và chỉ tính luồng từ ngoài đã đưa báo nhầm về 0/35.

---

## Slide 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8
- **Thời lượng:** 50s (4:25 - 5:15) | **Người nói:** Cẩm | **Layout:** Trái bảng & thẻ + Phải biểu đồ `report_model_size.png` & thẻ đối chứng đồ thị ONNX
- **Tiêu đề:** 3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8
- **Nội dung:** Lọc `13` đặc trưng (bỏ `SYN`/`ACK`), `7.602` tham số, `17.328` MACs; INT8 nén `3,86x` (`30.408 -> 7.868 B`), tệp ONNX `31,66 -> 15,61 KB`, đồng thuận `99,971%`, chậm hơn FP32 `1,7 - 1,9x` do đồ thị động thêm `22` nút (`33` vs `11`).
- **Nguồn chân trang:** `Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json`
- **Speaker Notes:** Đây là bài học nhúng quan trọng: với mô hình chỉ 17 nghìn phép nhân cộng, lượng tử hóa động nén trọng số 3,86 lần nhưng thêm 22 nút tính scale lúc chạy nên chậm hơn FP32 khoảng 1,7 đến 1,9 lần.

---

## Slide 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng
- **Thời lượng:** 40s (5:15 - 5:55) | **Người nói:** Cẩm | **Layout:** Bảng 4 mô hình (`argmax`) + dải chú thích `P ≥ 0,70` + `phase03_training_and_confusion.png` & `phase07_extended_accuracy_ci.png`
- **Tiêu đề:** 4.1 Độ chính xác Holdout & 108.611 luồng mở rộng
- **Nội dung:** `1D-CNN FP32` (`98,50%` Holdout, `0,6180` F1), `1D-CNN INT8` (`98,50%`, `0,6178` F1, `1,03%` FPR argmax / `0,85%` ở ngưỡng `0,70`), giảm báo nhầm `3,3x` so với Cây quyết định (`3,45%`).
- **Nguồn chân trang:** `Nguồn: reports/phase07_extended_evaluation.json`
- **Speaker Notes:** INT8 chỉ giảm 0,02 điểm phần trăm F1 trên 108.611 luồng (Holdout không đổi) và giảm báo nhầm 3,3 lần so với cây quyết định. Ở ngưỡng triển khai 0,70, báo nhầm giảm tiếp còn 0,85%; hệ thống gom ≥ 3 luồng/3 giây do mất cân bằng 117:1.

---

## Slide 10 | 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng
- **Thời lượng:** 45s (5:55 - 6:40) | **Người nói:** Cẩm | **Layout:** Biểu đồ `report_embedded_budget.png` + 4 ô KPI + Thẻ chịu tải & trung thực
- **Tiêu đề:** 4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng
- **Nội dung:** Latency `20,4 µs` (M2) / `51,8 µs` (M1, max `626 µs`), RAM lõi `5,6 - 6,5 MB`, CPU `2,35%` 1 luồng / `0,20%` toàn máy, RSS Python `86,3 MB`, chịu tải `7.329 gói/s` (`+0,08 MB`), xả pin `+94,2 .. +387,6 mW` (`+1,2% .. +4,7%`).
- **Nguồn chân trang:** `Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json`
- **Speaker Notes:** Độ trễ INT8 chỉ chiếm 1-3% ngân sách 2 ms. Về pin trên Máy 1 qua 4 lượt 44 phút, EdgeGuard chỉ tăng 1,21-4,67% công suất xả.

---

## Slide 11 | 4.3 Triển Khai Thực Địa: Luồng Vận Hành Qua Wi-Fi
- **Thời lượng:** 40s (6:40 - 7:20) | **Người nói:** Cẩm | **Layout:** Luồng 4 ảnh chụp thật + mũi tên (`01 -> 02 -> 09 -> 11`) + Dải kết quả Wi-Fi
- **Tiêu đề:** 4.3 Triển khai thực địa: Luồng vận hành qua Wi-Fi
- **Nội dung:** `01_popup_network_secure.png` -> `02_popup_monitoring_flows.png` -> `09_live_nmap_alert_block_button.png` -> `11_live_popup_ip_isolated_blocked.png`; Bắt `137` luồng PortScan (`44 - 47` luồng/đợt), `10` cảnh báo đúng IP kẻ tấn công, cô lập `24/24` cổng `filtered`, RTT router `4,14 ms`.
- **Nguồn chân trang:** `Nguồn: docs/screenshots/{01,02,09,11} & real_nmap_test_macos.json`
- **Speaker Notes:** Ứng dụng chạy thực tế qua Wi-Fi cho thấy đủ 4 trạng thái từ An toàn, Giám sát, Báo động nút chặn 30 giây đến Cô lập IP tức thời, khóa trọn 24/24 cổng trên macOS.

---

## Slide 12 | 4.4 Video Demo: Phát Hiện & Cô Lập Nmap Qua Wi-Fi
- **Thời lượng:** 90s (7:20 - 8:50) | **Người nói:** Thanh | **Layout:** 2 ảnh đối chứng (`08`, `12`) + Nút link Video + Kịch bản 3 bước
- **Tiêu đề:** 4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi
- **Nội dung:** `08_windows_nmap_filtered_terminal.png` + `12_live_blocked_ips_active.png`; Hyperlink `https://aceteam-uit.vercel.app/l/u4a0B4`; Dự phòng `python main.py --cli --simulate --mode int8`; Kịch bản 3 bước (`NETWORK SECURE` -> `nmap -sT` `INTRUSION ALERT!` -> `Block IP Now` -> `24/24` `filtered`).
- **Nguồn chân trang:** `Nguồn: demo/Link_video_demo.txt & docs/screenshots/{08,12}`
- **Speaker Notes:** (Phát video demo) Đây là bản quay đối chứng trực tiếp qua Wi-Fi giữa Windows 11 và macOS. Khi Win 11 quét 24 cổng, EdgeGuard phát hiện trong tích tắc và chặn IP bằng route blackhole.

---

## Slide 13 | 5. Tổng Kết Nghiệm Thu & Hướng Phát Triển
- **Thời lượng:** 40s (8:50 - 9:30) | **Người nói:** Cẩm | **Layout:** Lưới 2×2 vuông (`Đạt` / `Hạn chế` / `3 Bài học` / `4 Hướng phát triển`)
- **Tiêu đề:** 5. Tổng kết nghiệm thu & Hướng phát triển
- **Nội dung:** Đạt (`98,50%`, `3,86x`, `20 - 52 µs`, RAM lõi `5,6 - 6,5 MB`, chặn `24/24`, pin `+1,2..+4,7%`); Hạn chế (CPU 1 luồng `2,35%`, RSS `86,3 MB`, INT8 động, `RTT ≥ 6 ms`); 3 bài học & 4 hướng phát triển (C++/Rust, Static INT8/NPU, Wi-Fi RTT thật, Null/FIN/UDP/MCU).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)`
- **Speaker Notes:** Tổng kết lại, đồ án đã chứng minh laptop có thể tự phòng vệ AI ngoại tuyến với chi phí 0 đồng, đồng thời chỉ rõ nguyên nhân kỹ thuật của các hạn chế và lộ trình khắc phục bằng C++ và Static INT8.

---

## Slide 14 | Tài Liệu Tham Khảo (Chuẩn IEEE)
- **Thời lượng:** 15s (9:30 - 9:45) | **Người nói:** Cẩm | **Layout:** 2 cột chuẩn IEEE (`[1]-[6]` & `[7]-[13]`)
- **Speaker Notes:** Đây là 13 nguồn tài liệu tham khảo chuẩn IEEE xuyên suốt báo cáo và thực nghiệm.

---

## Slide 15 | Cảm Ơn & Hỏi Đáp (Q&A)
- **Thời lượng:** 15s (9:45 - 10:00) | **Người nói:** Thanh & Cẩm | **Layout:** Trang kết vuông tối giản + Hyperlink GitHub & Video Demo `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Speaker Notes:** Phần trình bày của Nhóm 6 đến đây là kết thúc. Xin cảm ơn Thầy và các bạn, mời Thầy và các bạn đặt câu hỏi.

---

## Slide 16 | Phụ Lục A: 15 Đặc Trưng Luồng & Feature Ablation
- **Thời lượng:** Backup Q&A | **Layout:** Bảng 5-Fold CV + Thẻ Stress Test + `feature_importance_top15.png` & `phase02_input_dim_cost.png`
- **Nội dung:** `Full-78D`, `Edge-15D`, `Edge-13D-noFlags (CNN)`, `Minimal-4D`; Stress test cờ TCP (`15-D` tụt `0,9263` vs `13-D` giữ `0,9851`).
- **Speaker Notes:** Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: loại bỏ 2 cột đếm cờ bị lệch nhãn SYN=0 trong CIC-IDS2017.

## Slide 17 | Phụ Lục B: Giới Hạn RTT, Tăng Cường (5 Seed) & McNemar
- **Thời lượng:** Backup Q&A | **Layout:** `report_rtt_sweep.png` + Bảng 3 cấu hình × 5 seed (`4/0/0/0/0/0` vs `4/4/4/4/4/3` vs `4/4/4/4/4/4`) + Kiểm định McNemar (`p ≈ 0` vs `p = 0,268`)
- **Speaker Notes:** Phụ lục B trình bày đồ thị suy giảm xác suất theo RTT, kết quả tăng cường qua 5 seed và kiểm định McNemar.

## Slide 18 | Phụ Lục C: Đo Xả Pin Thực Nghiệm & Kiểm Định 7 Tầng
- **Thời lượng:** Backup Q&A | **Layout:** Bảng đo xả pin 4×44 phút trên Máy 1 (`+94,2` / `+206,8` / `+387,6 mW`) + `273` mục pytest (`270` đạt, `2` skip, `1` xfail) & `7/7` tầng `verify_final.py`
- **Speaker Notes:** Phụ lục C cung cấp số đo chi tiết công suất xả pin trên Windows 11 cùng 7 tầng kiểm định tự động.
