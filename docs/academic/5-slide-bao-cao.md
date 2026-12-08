# Kịch Bản Slide Bảo Vệ Đồ Án Cuối Kỳ CE340 (10 Phút)

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Thời lượng báo cáo:** `10:51` (`651 giây`: Thanh `265s` + lồng tiếng Video Demo `121s`; Cẩm `265s`; nhóm giữ nguyên video 2:01, chốt 07/12/2026) + `5 - 10 phút` hỏi đáp
- **Kịch bản lời thoại chi tiết:** [`draft/edgeguard-app/slides/script.md`](../../draft/edgeguard-app/slides/script.md)
- **Tệp đích:** [`draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`](../../draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx) (16:9, `13.333 × 7.5 in`, phong cách khối vuông UIT sinh từ `docs/templates/5_mau_slide_bao_cao.pptx`)

---

## Slide 01 | Trang Chào Mừng & Bìa Đồ Án
- **Thời lượng:** 20s (0:00 - 0:20) | **Người nói:** Thanh | **Layout:** `Tiêu đề`
- **Tiêu đề chính:** EDGEGUARD NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng
- **Phụ đề:** Học phần: CE340.G12.LT.TTNT - Trí tuệ nhân tạo cho hệ thống nhúng
- **Thông tin nhóm:** GVHD: ThS. Phan Đình Duy | Đặng Chí Thanh (25730067) | Bùi Thị Mỷ Cẩm (25730013) | Nhóm 6 - 12/2026
- **Speaker Notes:** Em chào Thầy Duy và các bạn! Em là Chí Thanh, cùng bạn Bùi Thị Mỷ Cẩm đại diện Nhóm 6 xin trình bày đồ án: EdgeGuard NIDS - hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

---

## Slide 02 | Giới Thiệu Thành Viên & Nội Dung Trình Bày
- **Thời lượng:** 30s (0:20 - 0:50) | **Người nói:** Thanh | **Layout:** 2 cột + Thẻ ý tưởng cốt lõi
- **Tiêu đề:** Giới thiệu Nhóm 6 & Nội dung trình bày
- **Nội dung:** Thành viên (Thanh 50% - Cẩm 50%); ý tưởng cốt lõi (tại quán cà phê không thể gắn bo mạch vào router -> laptop là thiết bị biên `0 VNĐ`: Card Wi-Fi -> CPU -> Khay/Tường lửa); Mục lục 5 phần chính.
- **Speaker Notes:** Nhóm tụi em chia đều 50-50 giữa phần hệ thống và phần mô hình AI. Ý tưởng xuất phát từ thực tế đi quán cà phê không thể gắn mạch nhúng vào router, nên chính laptop phải là thiết bị biên 0 đồng: dùng Wi-Fi thu gói, CPU chạy AI và chặn ngay trên máy. Bài gồm 5 phần như trên slide.

---

## Slide 03 | 1. Tổng Quan: Wi-Fi Công Cộng & Ràng Buộc Nhúng
- **Thời lượng:** 40s (0:50 - 1:30) | **Người nói:** Thanh | **Layout:** 2 cột vấn đề/mục tiêu + 4 ô KPI vuông
- **Tiêu đề:** 1. Tổng quan: Wi-Fi công cộng & Ràng buộc nhúng
- **Nội dung:** Wi-Fi thiếu cách ly, `nmap` quét cổng trong vài giây; VPN/Firewall tĩnh/Cloud AI không phù hợp; 4 KPI ràng buộc (`< 2,0 ms`, `≤ 10 MB`, `< 1,5% CPU`, `< 1,0%` suy giảm INT8).
- **Nguồn chân trang:** `Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)`
- **Speaker Notes:** Trên Wi-Fi công cộng thiếu cách ly, kẻ xấu chỉ mất vài giây để dò cổng mở. Tường lửa tĩnh hay VPN không bắt được kiểu quét chuỗi cổng, còn đẩy gói tin lên cloud thì vừa trễ vừa lộ thông tin riêng tư. Vì vậy, nhóm đặt mục tiêu chạy ngoại tuyến 100%, cảnh báo dưới 3 giây và giữ gọn 4 ngưỡng ở dưới: độ trễ, RAM lõi, tải CPU và mức suy giảm sau nén.

---

## Slide 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu
- **Thời lượng:** 40s (1:30 - 2:10) | **Người nói:** Thanh | **Layout:** 3 khối vector (`Flow` -> `1D-CNN` -> `INT8`) + Bảng định vị 4 công trình
- **Tiêu đề:** 2. Cơ sở lý thuyết & Định vị nghiên cứu
- **Nội dung:** Luồng 5-tuple (`2 - 4` gói `RST`), `1D-CNN` trên vector `13` chiều, nén trọng số INT8 + ONNX Runtime (`intra_op = 1`); Bảng định vị Qazi [3], Im & Lee [4], Realguard [5], **EdgeGuard** (`98,50%`, `7.868 B`, `20 - 52 µs`).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)`
- **Speaker Notes:** Nhìn vào 3 khối trên slide: hành vi quét cổng luôn tạo ra các luồng rất ngắn, chỉ vài gói rồi ngắt. Nhóm chọn mạng tích chập 1 chiều gọn nhẹ, nén sang 8-bit để suy luận một luồng ngay trên CPU. So với 3 nghiên cứu trước thường đặt trên gateway hoặc vi điều khiển rời ở bảng dưới, nhóm đưa thẳng AI vào laptop cá nhân mà vẫn đạt độ chính xác 98,5%.

---

## Slide 05 | 3.1 Kiến Trúc 5 Tầng Theo Vòng Lặp Nhúng
- **Thời lượng:** 45s (2:10 - 2:55) | **Người nói:** Thanh | **Layout:** Sơ đồ khối 5 tầng vector native (`Tầng 1 -> Tầng 5`) + Thẻ nguyên tắc
- **Tiêu đề:** 3.1 Kiến trúc 5 tầng theo vòng lặp nhúng
- **Nội dung:** Sơ đồ luồng một chiều 5 tầng: `Tầng 1 Cảm biến` -> `Tầng 2 Thu nhận (Scapy, 1.000 gói)` -> `Tầng 3 Đặc trưng (15 -> 13 chiều, log1p)` -> `Tầng 4 AI Biên (1D-CNN INT8)` -> `Tầng 5 Chấp hành (≥ 3 luồng/3s, Tray & Firewall)`; Nguyên tắc Drop-Oldest và Whitelist Gateway.
- **Nguồn chân trang:** `Nguồn: docs/edge-nids-architecture.md`
- **Speaker Notes:** Như sơ đồ 5 tầng một chiều trên slide: gói tin đi từ card Wi-Fi có sẵn, qua bộ lọc ở nhân hệ điều hành, rút gọn còn 13 đặc trưng, vào mô hình 8-bit rồi gom đủ ngưỡng mới bật cảnh báo hoặc chặn IP. Để chạy êm khi người dùng làm việc hằng ngày, bộ đệm giữ giới hạn cố định, đầy thì tự bỏ gói cũ tránh tràn RAM và luôn bảo vệ sẵn IP máy, router.

---

## Slide 06 | 3.2 Phần Cứng Mục Tiêu & Đường Đi Gói Tin
- **Thời lượng:** 45s (2:55 - 3:40) | **Người nói:** Thanh | **Layout:** Bảng phần cứng 2 máy + Chuỗi đường đi gói tin 5 bước vector native
- **Tiêu đề:** 3.2 Phần cứng mục tiêu & Đường đi gói tin
- **Nội dung:** Máy 1 Lenovo 83LK (i5-12450HX, L1d `32-48 KB`, AX203, Win 11 + Npcap) vs Máy 2 MacBook Pro 18,3 (M1 Pro, L1d `64-128 KB`, `en0`, macOS + BPF); Chuỗi `Sóng Wi-Fi -> Card Wi-Fi -> Nhân OS -> Ring Buffer -> CPU & L1 Cache (7.868 B)`.
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2)`
- **Speaker Notes:** Nhóm đo thực nghiệm trực tiếp trên 2 chiếc laptop phổ thông dùng Windows và MacBook như bảng cấu hình ở trên. Theo chuỗi đường đi bên dưới, gói mạng nội bộ đi qua card Wi-Fi, được lọc bớt ở nhân hệ điều hành trước khi vào ứng dụng. Vì toàn bộ trọng số sau nén chưa tới 8 KB nên nó nằm lọt trong bộ nhớ đệm L1 nhanh nhất của CPU cả hai máy, không tốn thêm phần cứng.

---

## Slide 07 | 3.3 Chuỗi Xử Lý Luồng & Triệt Tiêu Báo Nhầm
- **Thời lượng:** 45s (3:40 - 4:25) | **Người nói:** Thanh | **Layout:** 4 khối dọc chuỗi xử lý (`1..4`) + Biểu đồ `report_false_alerts.png` + Thẻ sửa lỗi
- **Tiêu đề:** 3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm
- **Nội dung:** 4 bước xử lý (`Đợi FIN/RST hoặc rảnh > 3s` -> `1D-CNN P ≥ 0,70` -> `Chỉ xét IP ngoài` -> `Gom ≥ 3 luồng/3s`); Biểu đồ `report_false_alerts.png` (`60/70 -> 0/35`, phát hiện `10/10` trong `≤ 0,065 s` ở `RTT ≤ 5 ms`).
- **Nguồn chân trang:** `Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json`
- **Speaker Notes:** Lúc đầu khi tụi em test cả chuỗi, app phân loại quá sớm ngay lúc kết nối vừa mở. Kết quả là với kịch bản trình duyệt mở sẵn nhiều kết nối, app báo nhầm tới 60 trên 70 lần chạy. Nhóm sửa theo 4 bước bên trái: đợi luồng kết thúc hẳn, chỉ xét kết nối từ ngoài vào và gom đủ 3 luồng quét mới cảnh báo. Sau sửa, cả 35 cấu hình bình thường không còn báo nhầm như biểu đồ bên phải, mà vẫn bắt trọn 10/10 lần quét dưới 65 mili-giây. [Chuyển lượt sang Cẩm]: Phần mô hình AI và kết quả đo đạc sau đây mời bạn Cẩm tiếp tục.

---

## Slide 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8
- **Thời lượng:** 50s (4:25 - 5:15) | **Người nói:** Cẩm | **Layout:** Trái bảng & thẻ + Phải biểu đồ `report_model_size.png` & thẻ đối chứng đồ thị ONNX
- **Tiêu đề:** 3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8
- **Nội dung:** Lọc `13` đặc trưng (bỏ `SYN`/`ACK`), `7.602` tham số, `17.328` MACs; INT8 nén `3,86x` (`30.408 -> 7.868 B`), tệp ONNX `31,66 -> 15,61 KB`, đồng thuận `99,971%`, chậm hơn FP32 `1,7 - 1,9x` do đồ thị động thêm `22` nút (`33` vs `11`).
- **Nguồn chân trang:** `Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json`
- **Speaker Notes:** Em cảm ơn anh Thanh. Em chào Thầy và các bạn, em là Mỷ Cẩm, xin trình bày tiếp phần mô hình và thực nghiệm. Từ 15 đặc trưng, nhóm bỏ 2 cột cờ hay bị lệch nhãn trong dữ liệu mẫu để giữ 13 đặc trưng ổn định cho mạng tích chập 1 chiều, hơn 7.600 tham số. Nén 8-bit giúp gọn gần 4 lần và vẫn giữ đúng nhãn 99,97%. Nhưng ở biểu đồ phải, bản 8-bit lại chậm hơn bản gốc gần gấp đôi vì nén động tự thêm các nút tính tỉ lệ lúc chạy trên một mạng vốn quá nhỏ.

---

## Slide 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng
- **Thời lượng:** 40s (5:15 - 5:55) | **Người nói:** Cẩm | **Layout:** Bảng 4 mô hình (`argmax`) + dải chú thích `P ≥ 0,70` + `phase03_training_and_confusion.png` & `phase07_extended_accuracy_ci.png`
- **Tiêu đề:** 4.1 Độ chính xác Holdout & 108.611 luồng mở rộng
- **Nội dung:** `1D-CNN FP32` (`98,50%` Holdout, `0,6180` F1), `1D-CNN INT8` (`98,50%`, `0,6178` F1, `1,03%` FPR argmax / `0,85%` ở ngưỡng `0,70`), giảm báo nhầm `3,3x` so với Cây quyết định (`3,45%`).
- **Nguồn chân trang:** `Nguồn: reports/phase07_extended_evaluation.json`
- **Speaker Notes:** Nhìn bảng và hai biểu đồ: trên 400 mẫu holdout cân bằng, mô hình đạt độ chính xác 98,5% và nén 8-bit không đổi nhãn nào. Trên hơn 108 nghìn luồng rất lệch ngoài thực tế, thu hồi 98,7% nhưng báo nhầm khoảng 1%, nên nhóm gom cảnh báo theo IP. So với cây quyết định, báo nhầm giảm hơn 3 lần, và ở ngưỡng 0,70 còn 0,85%.

---

## Slide 10 | 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng
- **Thời lượng:** 45s (5:55 - 6:40) | **Người nói:** Cẩm | **Layout:** Biểu đồ `report_embedded_budget.png` + 4 ô KPI + Thẻ chịu tải & trung thực
- **Tiêu đề:** 4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng
- **Nội dung:** Latency `20,4 µs` (M2) / `51,8 µs` (M1, max `626 µs`), RAM lõi `5,6 - 6,5 MB`, CPU `2,35%` 1 luồng / `0,20%` toàn máy, RSS Python `86,3 MB`, chịu tải `7.329 gói/s` (`+0,08 MB`), xả pin `+94,2 .. +387,6 mW` (`+1,2% .. +4,7%`).
- **Nguồn chân trang:** `Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json`
- **Speaker Notes:** Trên 2 máy thật ở 4 ô bên phải, độ trễ suy luận chỉ vài chục micro-giây nên rất nhẹ so với ngưỡng 2 mili-giây. RAM lõi AI giữ dưới 10 MB, tải dồn dập không tràn bộ nhớ và đo xả pin thực tế chỉ tốn thêm 1 đến 5%. Bên cạnh đó, nhóm ghi nhận thẳng 2 điểm còn cao do chạy trên Python là CPU 1 luồng và RAM cả tiến trình.

---

## Slide 11 | 4.3 Triển Khai Thực Địa: Luồng Vận Hành Qua Wi-Fi
- **Thời lượng:** 40s (6:40 - 7:20) | **Người nói:** Cẩm | **Layout:** Luồng 4 ảnh chụp thật + mũi tên (`01 -> 02 -> 09 -> 11`) + Dải kết quả Wi-Fi
- **Tiêu đề:** 4.3 Triển khai thực địa: Luồng vận hành qua Wi-Fi
- **Nội dung:** `01_popup_network_secure.png` -> `02_popup_monitoring_flows.png` -> `09_live_nmap_alert_block_button.png` -> `11_live_popup_ip_isolated_blocked.png`; Bắt `137` luồng PortScan (`44 - 47` luồng/đợt), `10` cảnh báo đúng IP kẻ tấn công, cô lập `24/24` cổng `filtered`. Ảnh 09 và 11 chụp ở các đợt quét khác nhau (IP máy tấn công `192.168.1.136` và `192.168.1.189`), còn số liệu `137` luồng, `10` cảnh báo là của đợt 02/12 (`192.168.1.132`); tệp JSON liệt kê `147` mục vì mỗi cảnh báo ghi thêm 1 mục nhật ký (`src_port` 0) ngoài `137` luồng thật.
- **Nguồn chân trang:** `Nguồn: docs/screenshots/{01,02,09,11} & real_nmap_test_macos.json`
- **Speaker Notes:** Đây là 4 màn hình giao diện app chạy thật qua Wi-Fi khi quét thử từ Windows sang MacBook: từ bình thường (xanh), đang theo dõi (cam), bật báo động đỏ giữ hiện nút chặn 30 giây cho tới lúc cô lập xong IP (ảnh chụp ở các đợt quét khác nhau nên IP máy tấn công khác nhau). Kết quả kiểm thử ngoài thực tế cho thấy app bắt trọn đợt quét và khóa khiến máy tấn công thấy cả 24 cổng đều bị lọc.

---

## Slide 12 | 4.4 Video Demo: Phát Hiện & Cô Lập Nmap Qua Wi-Fi
- **Thời lượng:** 141s (7:20 - 9:41) | **Người nói:** Cẩm mở/chốt + Clip Thanh lồng tiếng sẵn | **Layout:** Video nhúng (khi có tệp cục bộ, xem `scripts/slides_part_b.py`; link Drive nằm ở Slide 15) + Kịch bản 3 bước; không có video thì 2 ảnh đối chứng (`08`, `12`) + Nút link Video + Dự phòng
- **Tiêu đề:** 4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi
- **Nội dung:** Video `CE340 - Demo - Nhóm 6.mp4` (2:01) nén về `draft/edgeguard-app/reports/video/EdgeGuard_Demo_1080p.mp4` (không commit) và nhúng vào slide; không có tệp thì dùng `08_windows_nmap_filtered_terminal.png` + `12_live_blocked_ips_active.png`; Hyperlink `https://aceteam-uit.vercel.app/l/u4a0B4` và Dự phòng `python main.py --cli --simulate --mode int8` (chỉ ở bố cục không có video); Kịch bản 3 bước (`NETWORK SECURE` -> `nmap -sT` `INTRUSION ALERT!` -> `Block IP Now` -> IP vào thẻ `Blocked IPs`).
- **Nguồn chân trang:** `Nguồn: demo/Link_video_demo.txt (video 2:01 trên Drive)` (không có video: `Nguồn: demo/Link_video_demo.txt & docs/screenshots/{08,12}`)
- **Speaker Notes:** Trước clip (~10s): Mời Thầy và các bạn xem đoạn video demo đã có sẵn lời thoại minh họa quá trình quét và chặn thật qua Wi-Fi. [Bấm vào video trên slide để phát, dài 2:01]. Sau clip (~10s): Như mọi người vừa thấy, app bật cảnh báo đúng IP máy quét và IP đó đã vào danh sách chặn trước khi gỡ thử.

---

## Slide 13 | 5. Tổng Kết Nghiệm Thu & Hướng Phát Triển
- **Thời lượng:** 40s (9:41 - 10:21) | **Người nói:** Cẩm | **Layout:** Lưới 2×2 vuông (`Đạt` / `Hạn chế` / `3 Bài học` / `4 Hướng phát triển`)
- **Tiêu đề:** 5. Tổng kết nghiệm thu & Hướng phát triển
- **Nội dung:** Đạt (`98,50%`, `3,86x`, `20 - 52 µs`, RAM lõi `5,6 - 6,5 MB`, chặn `24/24`, pin `+1,2..+4,7%`); Hạn chế (CPU 1 luồng `2,35%`, RSS `86,3 MB`, INT8 động, `RTT ≥ 6 ms`); 3 bài học & 4 hướng phát triển (C++/Rust, Static INT8/NPU, Wi-Fi RTT thật, Null/FIN/UDP/MCU).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)`
- **Speaker Notes:** Tổng hợp lại như 4 ô trên slide: đồ án đã chứng minh laptop có thể tự phòng vệ mạng cục bộ bằng AI ngoại tuyến 0 đồng, đạt độ chính xác, tốc độ lõi và hiệu quả chặn thực tế. Bước tiếp theo, nhóm sẽ viết lại phần xử lý bằng C++ hoặc Rust giảm RAM xuống dưới 10 MB, dùng nén tĩnh và thu thêm dữ liệu Wi-Fi độ trễ cao.

---

## Slide 14 | Tài Liệu Tham Khảo (Chuẩn IEEE)
- **Thời lượng:** 15s (10:21 - 10:36) | **Người nói:** Cẩm | **Layout:** 2 cột chuẩn IEEE (`[1]-[6]` & `[7]-[13]`)
- **Speaker Notes:** Trên slide là 13 tài liệu tham khảo chuẩn IEEE làm cơ sở cho dữ liệu, mô hình đối chiếu và công cụ đo đạc của nhóm.

---

## Slide 15 | Cảm Ơn & Hỏi Đáp (Q&A)
- **Thời lượng:** 15s (10:36 - 10:51) | **Người nói:** Cẩm | **Layout:** Trang kết vuông tối giản + Hyperlink GitHub & Video Demo `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Speaker Notes:** Phần trình bày của Nhóm 6 đến đây là hết. Link GitHub và Demo gắn sẵn trên slide. Em cảm ơn Thầy Duy và các bạn đã lắng nghe, mời mọi người đặt câu hỏi ạ.

---

## Slide 16 | Phụ Lục A: 15 Đặc Trưng Luồng & Feature Ablation
- **Thời lượng:** Backup Q&A | **Layout:** Bảng 5-Fold CV + Thẻ Stress Test + `feature_importance_top15.png` & `phase02_input_dim_cost.png`
- **Nội dung:** `Full-78D`, `Edge-15D`, `Edge-13D-noFlags (CNN)`, `Minimal-4D`; Stress test cờ TCP (`15-D` tụt `0,9263` vs `13-D` giữ `0,9851`).
- **Speaker Notes:** Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: loại bỏ 2 cột đếm cờ bị lệch nhãn SYN=0 trong CIC-IDS2017.

## Slide 17 | Phụ Lục B: Giới Hạn RTT, Tăng Cường (5 Seed) & McNemar
- **Thời lượng:** Backup Q&A | **Layout:** `report_rtt_sweep.png` + Bảng 3 cấu hình × 5 seed (`4/0/0/0/0/0` vs `4/4/4/4/4/3` vs `4/4/4/4/4/4`) + Kiểm định McNemar (`p ≈ 0` vs `p = 0,268`)
- **Speaker Notes:** Phụ lục B trình bày đồ thị suy giảm xác suất theo RTT, kết quả tăng cường qua 5 seed và kiểm định McNemar.

## Slide 18 | Phụ Lục C: Đo Xả Pin Thực Nghiệm & Kiểm Định 7 Tầng
- **Thời lượng:** Backup Q&A | **Layout:** Bảng đo xả pin 4×44 phút trên Máy 1 (`+94,2` / `+206,8` / `+387,6 mW`) + `273` mục pytest (Unix: `270` đạt, `2` skip, `1` xfail; Windows: `269` đạt, `3` skip, `1` xfail) & `7/7` tầng `verify_final.py`
- **Speaker Notes:** Phụ lục C cung cấp số đo chi tiết công suất xả pin trên Windows 11 cùng 7 tầng kiểm định tự động.
