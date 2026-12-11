# Kịch Bản Slide Bảo Vệ Đồ Án Cuối Kỳ CE340 (10 Phút)

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Thời lượng báo cáo:** `10:21` (`621 giây`: Thanh nói `245s` + Cẩm nói `255s` + Video Demo `121s`, phát qua QuickTime Player) + `5 - 10 phút` hỏi đáp
- **Kịch bản lời thoại chi tiết:** [`draft/edgeguard-app/slides/script.md`](../../draft/edgeguard-app/slides/script.md)
- **Tệp đích:** [`draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`](../../draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx) (Tỉ lệ `16:9`, `13.333 × 7.5 in`, hệ thống kiến trúc **Slidesgo Industrial-Modern EdgeGuard Emerald** với 6 biến thể viền hình học `A-F` `#F5F6F7` / `#10B981` / `#18181B`, tiêu đề marker xanh ngọc, thẻ đơn bo góc viền `1.25pt` kèm bóng đổ mềm tự nhiên `<a:outerShdw>`, phông **Aptos**, nội dung cô đọng dạng checkpoint kèm 3 hoạt cảnh vector nền trong suốt, chuyển cảnh mờ nhanh `300 ms`, tắt toàn bộ hiệu ứng click-to-reveal)

---

## Slide 01 | Trang Chào Mừng & Bìa Đồ Án
- **Thời lượng:** 15s (`0:00 - 0:15`) | **Người nói:** Thanh | **Layout:** Trang bìa chia đôi + Hoạt cảnh vector laptop phòng vệ Wi-Fi quán cà phê
- **Tiêu đề chính:** EDGEGUARD NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng
- **Phụ đề:** Học phần: CE340.G12.LT.TTNT - Trí tuệ nhân tạo cho hệ thống nhúng
- **Thông tin nhóm:** GVHD: ThS. Phan Đình Duy | Đặng Chí Thanh (25730067) | Bùi Thị Mỷ Cẩm (25730013) | Nhóm 6 - 12/2026
- **Speaker Notes:** Em chào Thầy Duy và các bạn! Em là Chí Thanh, cùng bạn Bùi Thị Mỷ Cẩm đại diện Nhóm 6 xin trình bày đồ án: EdgeGuard NIDS - hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

---

## Slide 02 | Giới Thiệu Thành Viên & Cách Tiếp Cận Edge AI
- **Thời lượng:** 30s (`0:15 - 0:45`) | **Người nói:** Thanh | **Layout:** 2 cột + Thẻ Bài toán thực tế & Cách tiếp cận Edge AI
- **Tiêu đề:** Giới thiệu Nhóm 6 & Nội dung trình bày
- **Nội dung:** Phân công thành viên (Thanh 50% hệ thống - Cẩm 50% mô hình AI); Thẻ **Bài toán thực tế & Cách tiếp cận Edge AI**: ràng buộc triển khai không thể gắn bo mạch rời vào router Wi-Fi quán cà phê -> tận dụng trực tiếp thiết bị biên sẵn có trên laptop: Card Wi-Fi (cảm biến) -> CPU (1D-CNN INT8 ngoại tuyến đóng gói sẵn trong ứng dụng) -> Tường lửa cục bộ; Mục lục 5 phần chính.
- **Speaker Notes:** Nhóm tụi em chia đều 50-50 giữa phần hệ thống và mô hình AI. Khi ngồi quán cà phê, người dùng không thể xin chủ quán gắn bo mạch rời vào router, nên chính chiếc laptop phải đóng vai trò thiết bị biên thực thụ: card Wi-Fi thu gói tin, CPU chạy mô hình AI ngoại tuyến đóng gói sẵn trong ứng dụng, và tường lửa cục bộ chặn trực tiếp. Bài báo cáo hôm nay gồm 5 nội dung chính.

---

## Slide 03 | 1. Tổng Quan: Wi-Fi Công Cộng & 4 Ngưỡng Ràng Buộc
- **Thời lượng:** 45s (`0:45 - 1:30`) | **Người nói:** Thanh | **Layout:** 2 cột vấn đề/mục tiêu + 4 ô KPI ràng buộc
- **Tiêu đề:** 1. Tổng quan: Wi-Fi công cộng & Ràng buộc nhúng
- **Nội dung:** Wi-Fi công cộng thiếu cô lập máy khách; kẻ xấu (hoặc AI Coding Agent như Claude Code, Codex) chạy `nmap` dò thiết bị chung mạng và quét cổng dịch vụ TCP mở (SSH, cơ sở dữ liệu cục bộ, server dev) trong vài giây; tường lửa thông thường/VPN không phát hiện được hành vi quét hàng loạt cổng liên tiếp, còn đẩy lên đám mây vừa trễ vừa mất riêng tư; Mục tiêu ngoại tuyến 100%, cảnh báo `< 3 s`, chạy nền không nghẽn Wi-Fi, không hao pin đáng kể; 4 KPI ràng buộc (`< 2,0 ms`, `≤ 10 MB` RAM lõi, `< 1,5% CPU`, `< 1,0%` suy giảm INT8).
- **Nguồn chân trang:** `Nguồn: docs/academic/1-de-cuong-chi-tiet.md (Mục 1.1 - 1.2)`
- **Speaker Notes:** Ở nhiều mạng Wi-Fi quán cà phê không bật cô lập máy khách, ngay cả người không rành bảo mật nay cũng có thể nhờ AI Coding Agent chạy nmap trong vài giây để dò thiết bị chung mạng và quét các cổng dịch vụ mở như SSH, cơ sở dữ liệu hay server dev. Tường lửa thông thường hay VPN không nhận diện được hành vi quét hàng loạt cổng liên tiếp, còn đẩy dữ liệu lên đám mây lại vừa trễ vừa mất riêng tư. Do đó, nhóm xây dựng hệ thống ngoại tuyến 100%, cảnh báo dưới 3 giây, chạy nền êm không nghẽn Wi-Fi hay hao pin, đáp ứng 4 ngưỡng ràng buộc về độ trễ, RAM lõi, CPU và độ lệch sau nén.

---

## Slide 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu
- **Thời lượng:** 35s (`1:30 - 2:05`) | **Người nói:** Thanh | **Layout:** 3 khối vector (`Flow` -> `1D-CNN` -> `INT8`) + Bảng định vị 4 công trình
- **Tiêu đề:** 2. Cơ sở lý thuyết & Định vị nghiên cứu
- **Nội dung:** Luồng 5-tuple cực ngắn (`2 - 4` gói `RST`), mạng nơ-ron tích chập 1 chiều (`1D-CNN`) trên vector `13` đặc trưng, nén trọng số `INT8` + ONNX Runtime đơn luồng (`intra_op = 1`); Bảng định vị Qazi [3], Im & Lee [4], Realguard [5], **EdgeGuard** (`98,50%`, `7.868 B` trọng số, `20,4 - 51,8 µs`).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Chương 2, Bảng 2.1 & 4.4)`
- **Speaker Notes:** Về mặt lý thuyết, một đợt quét cổng luôn sinh ra chuỗi luồng 5-tuple cực ngắn, chỉ vài gói tin rồi ngắt kết nối ngay. Từ đặc trưng đó, nhóm chọn mạng nơ-ron tích chập 1 chiều (1D-CNN) siêu gọn trên vector 13 đặc trưng, nén sang số nguyên 8-bit và suy luận đơn luồng trên CPU. So với các công trình trước vốn đặt mô hình trên thiết bị cổng mạng hoặc vi điều khiển rời, EdgeGuard chạy trực tiếp trên laptop cá nhân nhưng vẫn giữ độ chính xác 98,50%.

---

## Slide 05 | 3.1 Kiến Trúc 5 Tầng Theo Vòng Lặp Nhúng
- **Thời lượng:** 40s (`2:05 - 2:45`) | **Người nói:** Thanh | **Layout:** Sơ đồ khối 5 tầng vector native (`Tầng 1 -> Tầng 5`) + Thẻ nguyên tắc an toàn
- **Tiêu đề:** 3.1 Kiến trúc 5 tầng theo vòng lặp nhúng
- **Nội dung:** Sơ đồ luồng một chiều 5 tầng: `Tầng 1 Cảm biến (Card Wi-Fi)` -> `Tầng 2 Thu nhận (Scapy + lọc nhân OS, hàng đợi 1.000 gói)` -> `Tầng 3 Đặc trưng (15 -> 13 chiều, log1p)` -> `Tầng 4 AI Biên (1D-CNN INT8)` -> `Tầng 5 Chấp hành (≥ 3 luồng/3s, Tray & Firewall)`; Nguyên tắc Drop-Oldest tránh tràn RAM và Whitelist bảo vệ IP máy, Router Gateway, DNS.
- **Nguồn chân trang:** `Nguồn: docs/edge-nids-architecture.md`
- **Speaker Notes:** Để biến mô hình đó thành một vòng lặp nhúng hoàn chỉnh trên laptop, hệ thống được tổ chức theo 5 tầng xử lý một chiều: từ card Wi-Fi thu gói, lọc sơ bộ ngay tại nhân hệ điều hành, trích xuất 13 đặc trưng và chuẩn hóa log1p, đưa vào lõi 1D-CNN 8-bit, rồi mới qua bộ gom cảnh báo để thông báo ở khay hệ thống hoặc chặn tường lửa. Để không ảnh hưởng công việc hằng ngày, hàng đợi gói giới hạn cứng 1.000 gói theo cơ chế bỏ gói cũ khi đầy nhằm tránh tràn RAM, đồng thời khóa sẵn danh sách trắng bảo vệ IP máy và router.

---

## Slide 06 | 3.2 Phần Cứng Mục Tiêu & Đường Đi Gói Tin
- **Thời lượng:** 35s (`2:45 - 3:20`) | **Người nói:** Thanh | **Layout:** Bảng phần cứng 2 máy + Chuỗi đường đi gói tin 5 bước vector native
- **Tiêu đề:** 3.2 Phần cứng mục tiêu & Đường đi gói tin
- **Nội dung:** Máy 1 Lenovo 83LK (`i5-12450HX`, L1d `32 - 48 KB`, `AX203`, Windows 11 + Npcap) vs Máy 2 MacBook Pro 18,3 (`Apple M1 Pro`, L1d `64 - 128 KB`, `en0`, macOS + BPF); Chuỗi `Sóng Wi-Fi -> Card Wi-Fi -> Nhân OS -> Ring Buffer -> CPU & L1 Cache (7,87 KB / 7.868 B)`.
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 3.2)`
- **Speaker Notes:** Toàn bộ thiết kế được kiểm chứng trực tiếp trên 2 chiếc laptop phổ thông dùng Windows 11 và MacBook chip Apple M1 Pro mà không lắp thêm phần cứng ngoài. Lưu lượng mạng đi từ card Wi-Fi qua bộ lọc nhân Npcap hoặc BPF rồi vào bộ đệm vòng. Điểm đáng chú ý là sau khi nén 8-bit, toàn bộ trọng số mô hình chỉ còn 7,87 KB, nằm lọt gọn trong bộ nhớ đệm L1 cực nhanh của CPU trên cả hai máy, giúp suy luận tức thời ngay cả khi chạy đơn luồng.

---

## Slide 07 | 3.3 Chuỗi Xử Lý Luồng & Giải Pháp Triệt Tiêu Báo Nhầm
- **Thời lượng:** 45s (`3:20 - 4:05`) | **Người nói:** Thanh | **Layout:** 4 khối dọc chuỗi xử lý (`1..4`) + Biểu đồ `report_false_alerts.png` + Thẻ sửa lỗi
- **Tiêu đề:** 3.3 Chuỗi xử lý luồng & Giải pháp triệt tiêu báo nhầm
- **Nội dung:** 4 bước xử lý (`Đợi FIN/RST hoặc rảnh > 3s` -> `1D-CNN P ≥ 0,70` -> `Chỉ xét IP ngoài vào` -> `Gom ≥ 3 luồng/3s`); Biểu đồ `report_false_alerts.png` chứng minh giảm báo nhầm từ `60/70 -> 0/35` cấu hình trình duyệt bình thường, vẫn phát hiện trọn `10/10` đợt quét trong `≤ 0,065 s` ở `RTT ≤ 5 ms`.
- **Nguồn chân trang:** `Nguồn: reports/flow_classification_e2e.json & flow_classification_e2e_before_fix.json`
- **Speaker Notes:** Khi thử nghiệm cả chuỗi, nhóm gặp lỗi lớn: hệ thống phân loại quá sớm lúc kết nối vừa mở, khiến kịch bản trình duyệt mở sẵn bị báo nhầm tới 60 trên 70 lần chạy thử. Nhóm xử lý bằng quy trình 4 bước: đợi luồng đóng bằng cờ FIN, RST hoặc rảnh quá 3 giây, áp ngưỡng xác suất từ 0,70, chỉ xét kết nối từ IP ngoài vào và gom đủ 3 luồng quét trong 3 giây mới cảnh báo. Kết quả, cả 35 cấu hình lướt web bình thường về 0 báo nhầm, mà vẫn bắt trọn 10 trên 10 đợt quét dưới 65 mili-giây. [Chuyển lượt sang Cẩm]: Phần mô hình AI và đo đạc thực nghiệm sau đây mời bạn Mỷ Cẩm tiếp tục.

---

## Slide 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8
- **Thời lượng:** 45s (`4:05 - 4:50`) | **Người nói:** Cẩm | **Layout:** Trái bảng thông số & thẻ Quá trình nén INT8 & Nghịch lý độ trễ + Phải biểu đồ `report_model_size.png` & đối chứng đồ thị ONNX
- **Tiêu đề:** 3.4 Mô hình 1D-CNN & Nghịch lý tối ưu INT8
- **Nội dung:** Mạch 4 ý (Chọn gì -> Tại sao nén -> Vấn đề khi nén -> Kết quả): chủ động loại bỏ 2 cột cờ `SYN`/`ACK` hay lệch nhãn, giữ `13` đặc trưng cho `1D-CNN` gồm `7.602` tham số và `17.328` MACs; Thẻ **Quá trình nén INT8 & Nghịch lý độ trễ** nêu rõ lý do nén từ `FP32` (số thực 32-bit) sang `INT8` (số nguyên 8-bit) để đóng gói gọn trong ứng dụng và đưa trọng số vừa khít L1 Cache CPU (`30,4 -> 7,87 KB` / `30.408 -> 7.868 B`, nén `3,86x`, tệp ONNX `31,66 -> 15,61 KB`, đồng thuận nhãn `99,971%`); nén động chậm hơn `FP32` `1,7 - 1,9x` vì ONNX Runtime thêm `22` nút tính tỉ lệ runtime (`33` vs `11` nút).
- **Nguồn chân trang:** `Nguồn: reports/phase04_int8_quantization.json & phase03_feature_set_comparison.json`
- **Speaker Notes:** Em cảm ơn anh Thanh. Em chào Thầy và các bạn, em là Mỷ Cẩm, xin trình bày tiếp phần mô hình và thực nghiệm. Từ 15 đặc trưng ban đầu, nhóm chủ động loại bỏ 2 cột cờ SYN và ACK hay lệch nhãn, giữ 13 đặc trưng cho mô hình 1D-CNN gồm 7.602 tham số. Nhóm nén từ bản gốc FP32 (số thực 32-bit) sang INT8 (số nguyên 8-bit) để đóng gói nhẹ và đưa trọng số từ 30,4 xuống 7,87 KB, gọn 3,86 lần, vừa khít L1 Cache, giữ đúng nhãn 99,971%. Tuy nhiên, nén động lại chậm hơn FP32 gần gấp đôi vì phải thêm 22 nút tính tỉ lệ lúc chạy trên một mạng quá nhỏ.

---

## Slide 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng
- **Thời lượng:** 35s (`4:50 - 5:25`) | **Người nói:** Cẩm | **Layout:** Bảng 4 mô hình (`argmax`) + dải chú thích `P ≥ 0,70` + `phase03_training_and_confusion.png` & `phase07_extended_accuracy_ci.png`
- **Tiêu đề:** 4.1 Độ chính xác Holdout & 108.611 luồng mở rộng
- **Nội dung:** Tập kiểm thử độc lập (`Holdout 400 mẫu`): `1D-CNN FP32` (`98,50%`, `0,6180` F1) và `1D-CNN INT8` (`98,50%`, `0,6178` F1, 0 mẫu đổi nhãn); Trên `108.611` luồng mở rộng mất cân bằng: thu hồi `98,7%`, FPR `1,03%` (`~1%` argmax) và giảm còn `0,85%` ở ngưỡng `P ≥ 0,70`, thấp hơn Cây quyết định (`3,45%`) tới `3,3x`.
- **Nguồn chân trang:** `Nguồn: reports/phase07_extended_evaluation.json`
- **Speaker Notes:** Trên tập kiểm thử độc lập (Holdout) 400 mẫu, cả bản gốc và bản nén INT8 đều đạt độ chính xác 98,50% mà không đổi nhãn nào. Khi mở rộng lên 108.611 luồng thực tế rất mất cân bằng, độ thu hồi đạt 98,7% còn báo nhầm chỉ xấp xỉ một phần trăm (~1%), thấp hơn cây quyết định trên 3 lần. Áp thêm ngưỡng xác suất 0,70 kết hợp gom cảnh báo theo địa chỉ nguồn, tỷ lệ báo nhầm giảm tiếp xuống 0,85%.

---

## Slide 10 | 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng
- **Thời lượng:** 40s (`5:25 - 6:05`) | **Người nói:** Cẩm | **Layout:** Biểu đồ `report_embedded_budget.png` + 4 ô KPI + Thẻ chịu tải Wi-Fi & ghi nhận trung thực lớp Python
- **Tiêu đề:** 4.2 Hiệu năng thiết bị thật & Tiêu thụ năng lượng
- **Nội dung:** Giải đáp lo ngại nghẽn Wi-Fi/CPU/pin trên 2 laptop thật: độ trễ suy luận `20,4 µs` (M2) / `51,8 µs` (M1, max `626 µs` << ngưỡng `2 ms`), RAM lõi AI `5,6 - 6,5 MB` (`≤ 10 MB`), CPU toàn máy `0,20%`, thử tải dồn dập `7.329 gói/s` (`pkts/s`) chỉ tăng `+0,08 MB` RAM, đo xả pin thực tế 4 lượt 44 phút chỉ tốn thêm `+94,2 .. +387,6 mW` (`+1,2% .. +4,7%`); Thẻ ghi nhận trung thực lớp Python đa nền tảng (PySide6 + Scapy): CPU 1 luồng `2,35%`, tổng RSS toàn ứng dụng `86,3 MB` (lõi AI chỉ `5,6 - 6,5 MB`; `2/59` lần CI Linux chạm `10,68 MB`).
- **Nguồn chân trang:** `Nguồn: empirical_benchmark_metrics.json & phase07_{latency,cpu,battery}.json`
- **Speaker Notes:** Để trả lời câu hỏi chạy nền có làm nghẽn Wi-Fi hay hao pin không, nhóm đo trực tiếp trên cả 2 laptop thật. Độ trễ suy luận chỉ 20 đến 52 micro-giây, rất nhẹ so với ngưỡng 2 mili-giây; RAM lõi AI đạt 5,6 đến 6,5 MB, gọn dưới 10 mê-ga-bai (10 MB). Chạy tải dồn dập 7.329 gói mỗi giây, bộ nhớ chỉ tăng 0,08 MB, CPU toàn máy 0,20%, và đo xả pin thực tế chỉ tốn thêm 1,2 đến 4,7%. Bên cạnh đó, nhóm ghi nhận thẳng 2 giới hạn do lớp Python đa nền tảng là CPU 1 luồng 2,35% và tổng RAM tiến trình 86,3 MB.

---

## Slide 11 | 4.3 Triển Khai Thực Địa: Luồng Vận Hành Qua Wi-Fi
- **Thời lượng:** 30s (`6:05 - 6:35`) | **Người nói:** Cẩm | **Layout:** Luồng 4 ảnh chụp thật + mũi tên (`01 -> 02 -> 09 -> 11`) + Dải kết quả Wi-Fi
- **Tiêu đề:** 4.3 Triển khai thực địa: Luồng vận hành qua Wi-Fi
- **Nội dung:** `01_popup_network_secure.png` (Xanh) -> `02_popup_monitoring_flows.png` (Cam) -> `09_live_nmap_alert_block_button.png` (Đỏ, giữ nút chặn 30s) -> `11_live_popup_ip_isolated_blocked.png` (Cô lập IP); Bắt `137` luồng PortScan (`44 - 47` luồng/đợt), `10` cảnh báo đúng IP kẻ tấn công, cô lập khiến `24/24` cổng báo `filtered`. Chú thích ngắn cuối thẻ: ảnh 09 (`192.168.1.136`) và ảnh 11 (`192.168.1.189`) chụp ở hai đợt quét khác nhau qua router Wi-Fi; số liệu `137` luồng, `10` cảnh báo thuộc đợt 02/12 (`192.168.1.132`), tệp JSON ghi `147` mục gồm `137` luồng thật và `10` dòng nhật ký cảnh báo (`src_port = 0`).
- **Nguồn chân trang:** `Nguồn: docs/screenshots/{01,02,09,11} & real_nmap_test_macos.json`
- **Speaker Notes:** Khi thử nghiệm thực địa qua Wi-Fi giữa Windows và MacBook, ứng dụng chuyển mượt qua 4 trạng thái: an toàn màu xanh, theo dõi màu cam, bật báo động đỏ giữ nút chặn 30 giây và cô lập địa chỉ IP (Ai-pi) tấn công. Hệ thống bắt trọn 137 luồng quét, phát 10 cảnh báo đúng nguồn và khóa khiến toàn bộ 24 trên 24 cổng phía máy quét bị lọc; hai ảnh sau được chụp qua hai đợt quét khác nhau.

---

## Slide 12 | 4.4 Video Demo: Phát Hiện & Cô Lập Nmap Qua Wi-Fi
- **Thời lượng:** 159s (`6:35 - 9:14` = `18s` mở + `121s` clip QuickTime + `20s` chốt) | **Người nói:** Cẩm mở/chốt + Clip Thanh lồng tiếng sẵn | **Layout:** Bỏ video nhúng (tránh lỗi trắng khung trên PowerPoint); Trên: Sơ đồ quy trình Demo **5 bước vector trực quan** toàn chiều ngang; Dưới trái: Thẻ Thông số môi trường Demo; Dưới phải: Thẻ Trình phát QuickTime & Dự phòng
- **Tiêu đề:** 4.4 Video Demo: Phát hiện & Cô lập nmap qua Wi-Fi
- **Nội dung:**
  - **Sơ đồ 5 bước Demo vector:** `1. Khởi chạy giao diện` (`en0`, `NETWORK SECURE`) -> `2. Xem cấu hình` (chọn card mạng, Whitelist, tắt/bật `Auto-Block`) -> `3. Quét thật bằng nmap` (`Win 11 -> MacBook`, `nmap -sT` 24 cổng, `INTRUSION ALERT!`) -> `4. Bấm chặn cô lập IP` (`Block IP Now` -> đưa vào `Blocked IPs`, `24/24 filtered`) -> `5. Kiểm chứng & Gỡ chặn` (đang chặn quét tiếp vẫn Xanh -> `Unblock` quét lại báo Đỏ).
  - **Thông số môi trường Demo:** `Windows 11 -> MacBook Pro` qua Wi-Fi thật, mô hình `1D-CNN INT8` chạy 100% offline, hỗ trợ chặn thủ công + chế độ `Auto-Block` sau `4 - 5s`, đóng gói tự chạy `.dmg` / `.exe`.
  - **Trình phát & Dự phòng:** Phát tệp cục bộ `CE340_EdgeGuard_Demo.mp4` (`2:01`) bằng **QuickTime Player** mở sẵn ở `00:00` (bật `Include Computer Sound` trên MS Teams); Hyperlink dự phòng `https://aceteam-uit.vercel.app/l/u4a0B4` và lệnh CLI dự phòng `python main.py --cli --simulate --mode int8`.
- **Nguồn chân trang:** `Nguồn: demo/Link_video_demo.txt & CE340_EdgeGuard_Demo.mp4 (2:01)`
- **Speaker Notes:** Trước khi phát clip (18s - Cẩm): Trước khi xem bản chạy thật qua Wi-Fi, nhóm xin điểm nhanh 5 bước trong phần demo: từ khởi chạy giao diện, xem cấu hình, quét thật bằng nmap, bấm chặn cô lập địa chỉ IP (Ai-pi) cho tới kiểm chứng gỡ chặn. Sau đây mời Thầy và các bạn theo dõi phần demo thực tế của nhóm. [Thanh Alt-Tab / Cmd-Tab sang QuickTime Player đã mở sẵn ở 00:00, bấm Space phát clip 2:01]. Sau khi clip kết thúc (20s - Cẩm nói ngay khi Thanh quay lại slide): Nhóm xin bổ sung hai chi tiết đã cắt gọn khỏi clip: khi địa chỉ IP (Ai-pi) đang bị khóa, máy kia quét nmap tiếp thì app vẫn xanh do gói bị chặn ngay tầng hệ điều hành, và chỉ báo đỏ lại khi gỡ chặn (Unblock). Ngoài bấm tay Block IP Now, app còn hỗ trợ Auto-Block tự động khóa sau 4 đến 5 giây.

---

## Slide 13 | 5. Tổng Kết Nghiệm Thu & Hướng Phát Triển
- **Thời lượng:** 40s (`9:14 - 9:54`) | **Người nói:** Cẩm | **Layout:** Lưới 2×2 (`Đạt` / `Hạn chế` / `3 Bài học thực tế` / `3 Hướng phát triển thực tế`)
- **Tiêu đề:** 5. Tổng kết nghiệm thu & Hướng phát triển
- **Nội dung:**
  - **Đạt:** `98,50%` Holdout, nén `3,86x` (`7,87 KB` trọng số), `20,4 - 51,8 µs`, RAM lõi `5,6 - 6,5 MB`, chặn `24/24` cổng, xả pin chỉ `+1,2% .. +4,7%`.
  - **Hạn chế:** CPU 1 luồng `2,35%` (`0,20%` toàn máy), tổng RSS Python `86,3 MB`, INT8 động chậm hơn FP32, suy giảm khi `RTT ≥ 6 ms`.
  - **3 Bài học thực tế (ngôn ngữ trực diện):** (1) Nén mô hình không tự nhanh hơn (Dynamic INT8 giảm `3,86x` bộ nhớ nhưng thêm `22` nút tính tỉ lệ runtime trên mạng siêu nhỏ); (2) Phải kiểm thử trọn vòng đời thật (lỗi báo nhầm `60/70` chỉ lộ khi mô phỏng trình duyệt mở kết nối thật); (3) Dữ liệu phòng lab khác Wi-Fi thật (Wi-Fi công cộng có độ trễ RTT cao hơn nhiều so với mạng dây).
  - **3 Hướng phát triển thực tế:** (1) Viết lại lõi bắt gói & suy luận bằng `C++ / Rust` + ONNX Runtime để kéo tổng RSS toàn ứng dụng từ `86,3 MB` xuống `< 10 MB` và giảm CPU nền; (2) Chuyển sang lượng tử hóa tĩnh (`Static INT8`) và khai thác NPU / Neural Engine tích hợp trên laptop mới; (3) Bổ sung dữ liệu Wi-Fi độ trễ cao (`RTT ≥ 6 ms`) và mở rộng phát hiện quét `UDP`, `FIN`, `Null` (đã loại bỏ ý thử nghiệm MCU).
- **Nguồn chân trang:** `Nguồn: docs/academic/4-bao-cao-do-an.md (Bảng 5.1 & Mục 5.2)`
- **Speaker Notes:** Tổng kết lại, đồ án chứng minh laptop cá nhân có thể tự phòng vệ mạng cục bộ bằng AI biên ngoại tuyến với độ chính xác 98,50%, tốc độ lõi vài chục micro-giây và khóa sạch 24 cổng qua Wi-Fi. Từ những hạn chế đã đo đạc, nhóm đề xuất 3 hướng cải tiến thực tế: viết lại lõi bằng C++ hoặc Rust (đọc: Rớt) để hạ tổng RAM ứng dụng từ 86,3 MB xuống dưới 10 MB; chuyển sang lượng tử hóa tĩnh Static INT8 tận dụng NPU; và thu thêm dữ liệu Wi-Fi độ trễ cao cùng mở rộng phát hiện quét UDP, FIN và Null.

---

## Slide 14 | Tài Liệu Tham Khảo (Chuẩn IEEE)
- **Thời lượng:** 12s (`9:54 - 10:06`) | **Người nói:** Cẩm | **Layout:** 2 cột chuẩn IEEE (`[1]-[6]` & `[7]-[13]`)
- **Speaker Notes:** Danh mục 13 tài liệu tham khảo chuẩn IEEE trên slide bảo vệ Đợt 1 (báo cáo cuối kỳ `4-bao-cao-do-an.md` bổ sung thêm `[14]` Wilson và `[15]` McNemar thành 15 nguồn) làm cơ sở cho tập dữ liệu CIC-IDS2017, các mô hình đối chiếu và công cụ đo kiểm thực nghiệm của nhóm.

---

## Slide 15 | Cảm Ơn & Hỏi Đáp (Q&A)
- **Thời lượng:** 15s (`10:06 - 10:21`) | **Người nói:** Cẩm | **Layout:** Trang kết tối giản EdgeGuard Cyber-Slate + Hyperlink GitHub & Video Demo `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Speaker Notes:** Phần trình bày của Nhóm 6 đến đây là hết. Mã nguồn GitHub và liên kết Video Demo đều được đính kèm đầy đủ để Thầy và các bạn tham khảo. Em xin cảm ơn Thầy Duy và cả lớp đã lắng nghe, nhóm rất mong nhận được góp ý và câu hỏi ạ.

---

## Slide 16 | Phụ Lục A: 15 Đặc Trưng Luồng & Feature Ablation
- **Thời lượng:** Backup Q&A | **Layout:** Bảng 5-Fold CV + Thẻ Stress Test + `feature_importance_top15.png` & `phase02_input_dim_cost.png`
- **Nội dung:** `Full-78D`, `Edge-15D`, `Edge-13D-noFlags (CNN)`, `Minimal-4D`; Stress test cờ TCP (`15-D` tụt `0,9263` vs `13-D` giữ `0,9851`).
- **Speaker Notes:** Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: khi kiểm thử áp lực đổi kiểu quét TCP sang SYN scan, bộ 15 đặc trưng bị tụt F1 xuống 0,9263 do lệ thuộc 2 cột cờ SYN và ACK bị lệch nhãn trong CIC-IDS2017, còn bộ 13 đặc trưng vẫn giữ vững F1 ở mức 0,9851 đồng thời giảm chi phí trích xuất.

## Slide 17 | Phụ Lục B: Giới Hạn RTT, Tăng Cường (5 Seed) & McNemar
- **Thời lượng:** Backup Q&A | **Layout:** `report_rtt_sweep.png` + Bảng 3 cấu hình × 5 seed (`4/0/0/0/0/0` vs `4/4/4/4/4/3` vs `4/4/4/4/4/4`) + Kiểm định McNemar (`p ≈ 0` vs `p = 0,268`)
- **Speaker Notes:** Phụ lục B trình bày giới hạn thực nghiệm ở mạng có độ trễ RTT từ 6 mili-giây trở lên, kết quả thử nghiệm tăng cường dữ liệu qua 5 seed (nhóm giữ bản gốc để không làm tăng tỷ lệ báo nhầm từ 1,03% lên 1,77%) và kiểm định thống kê McNemar giữa các mô hình.

## Slide 18 | Phụ Lục C: Đo Xả Pin Thực Nghiệm & Kiểm Định 7 Tầng
- **Thời lượng:** Backup Q&A | **Layout:** Bảng đo xả pin 4×44 phút trên Máy 1 (`+94,2` / `+206,8` / `+387,6 mW`) + `273` mục pytest (Unix: `270` đạt, `2` skip, `1` xfail; Windows: `269` đạt, `3` skip, `1` xfail) & `7/7` tầng `verify_final.py`
- **Speaker Notes:** Phụ lục C cung cấp chi tiết điều kiện đo xả pin thực tế 4 lượt 44 phút trên Windows 11 (+94,2 đến +387,6 mW) cùng kết quả 273 mục kiểm thử tự động pytest (Unix đạt 270, Windows đạt 269) và 7 trên 7 tầng kiểm định đầu cuối.
