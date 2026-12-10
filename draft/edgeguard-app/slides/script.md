# KỊCH BẢN THUYẾT TRÌNH BÁO CÁO ĐỒ ÁN CUỐI KỲ CE340

## Đề tài: EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Tệp trình chiếu:** [`./CE340_Slide_bao_cao.pptx`](./CE340_Slide_bao_cao.pptx) (Phong cách EdgeGuard Cyber-Slate `16:9`, chuyển cảnh mờ nhanh `300 ms`, tắt toàn bộ click-to-reveal)
- **Tệp Video Demo cục bộ:** `CE340_EdgeGuard_Demo.mp4` (`2:01`, phát qua QuickTime Player) | **Link dự phòng:** `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Tổng thời lượng dự kiến:** `10:21` (`621 giây`: Thanh nói `245s` + Cẩm nói `255s` + Video Demo `121s`) + `5 - 10 phút` hỏi đáp

---

## Phần 1: Mạch Kể Chuyện 7 Chặng & Phân Vai Liền Mạch

Bài thuyết trình đi theo mạch nhân quả liên hoàn, không đọc lại từng ô chữ trên slide:

1. **Chặng 1 (Slide 01 - 03):** Tình huống Wi-Fi quán cà phê thiếu cô lập máy khách + thời đại AI Coding Agent giúp ai cũng chạy `nmap` dò cổng mở trong vài giây -> tường lửa thông thường, VPN hay AI đám mây không giải quyết được -> 4 ngưỡng ràng buộc nhúng.
2. **Chặng 2 (Slide 02, 04 - 06):** Vì sao laptop là thiết bị biên thực thụ không cần bo mạch rời (không thể gắn ESP32/Raspberry Pi vào router quán cà phê -> Card Wi-Fi thu gói, CPU chạy AI 100% ngoại tuyến, tường lửa cục bộ chặn trực tiếp) -> kiến trúc 5 tầng & trọng số `< 8 KB` lọt gọn L1 Cache trên 2 laptop thật.
3. **Chặng 3 (Slide 04, 08):** Hành vi quét cổng tạo luồng 5-tuple cực ngắn -> chọn `1D-CNN` siêu gọn (`7.602` tham số, `17.328` MACs) trên `13` đặc trưng sau khi chủ động loại bỏ 2 cột cờ lệch nhãn.
4. **Chặng 4 (Slide 06, 08):** Vì sao vẫn nén sang `INT8` trên laptop (đóng gói gọn trong app + trọng số `7,87 KB` nằm gọn L1 Cache) và giải thích nghịch lý nén động chậm hơn `FP32` nhưng vẫn nhẹ hơn ngưỡng `2 ms` hàng chục lần.
5. **Chặng 5 (Slide 07):** Khắc phục lỗi thực nghiệm báo nhầm `60/70` lần trên kết nối trình duyệt bằng quy trình 4 bước -> đưa về `0/35` báo nhầm và bắt trọn `10/10` đợt quét trong `≤ 0,065 s`.
6. **Chặng 6 (Slide 09 - 11):** Kiểm chứng độ chính xác (`98,50%` Holdout, `108.611` luồng), giải đáp lo ngại nghẽn Wi-Fi/CPU/hao pin trên 2 laptop thật, ghi nhận trung thực giới hạn lớp Python (`RSS 86,3 MB`, `CPU 1 luồng 2,35%`) và kết quả thực địa qua Wi-Fi (`137` luồng, `10` cảnh báo, `24/24` cổng bị lọc).
7. **Chặng 7 (Slide 12 - 15):** Điểm nhanh 5 bước Demo -> phát clip `2:01` liền mạch -> chốt 2 chi tiết kiểm chứng sau chặn & `Auto-Block` -> tổng kết gọn kèm 3 hướng phát triển thực tế.

- **Phần đầu - Đặng Chí Thanh (Slide `01 - 07` liên tục, `245s` + lồng tiếng clip `121s`):** Mở đầu, định vị laptop làm thiết bị biên thực thụ, bài toán Wi-Fi quán cà phê, lý thuyết 1D-CNN, kiến trúc 5 tầng, phần cứng 2 laptop và giải pháp triệt tiêu báo nhầm.
- **Phần sau - Bùi Thị Mỷ Cẩm (Slide `08 - 15` liên tục, `255s` nói trực tiếp + `121s` clip):** Nhận lượt một lần duy nhất từ Slide 08, trình bày mô hình 1D-CNN & nghịch lý INT8, độ chính xác, hiệu năng/năng lượng thực tế, ảnh thực địa Wi-Fi, dẫn & chốt Video Demo, tổng kết và mời Q&A.

---

## Phần 2: Giao Thức Điều Phối Slide & Video Trên MS Teams

> **Nguyên tắc vàng:** Chỉ **1 người duy nhất (Thanh)** điều khiển toàn bộ màn hình chia sẻ từ Slide 01 đến hết Slide 15 để xóa sạch thời gian chết. Tuyệt đối không hỏi nhau trên mic kiểu *"chuyển slide chưa?"*.

- **Chuẩn bị 2 phút trước giờ bảo vệ:**
  1. Bật chế độ **Do Not Disturb** (tắt thông báo Discord, Zalo, hệ thống).
  2. Chia sẻ màn hình trên MS Teams và tích chọn **Include Computer Sound** để truyền âm thanh gốc của clip demo.
  3. Mở sẵn tệp `CE340_EdgeGuard_Demo.mp4` bằng **QuickTime Player**, để con trỏ phát ở `00:00` (trạng thái Pause) ngay phía sau cửa sổ trình chiếu PowerPoint.
- **Nhịp chuyển slide cho phần của Cẩm (Slide `08 - 15`):**
  - Thanh mở song song bản `script.md` này; ngay khi Cẩm đọc xong cụm từ cuối cùng của mỗi slide, Thanh bấm phím `Next` trong im lặng (Slide hiện 100% nội dung tức thì, không có hiệu ứng bấm từng dòng).
- **Nhịp bật & tắt Video Demo tại Slide 12:**
  - Cẩm vừa dứt câu *"Sau đây mời Thầy và các bạn theo dõi phần demo thực tế của nhóm."* -> Thanh `Alt-Tab` (`Cmd-Tab`) sang QuickTime Player và bấm `Space` phát ngay (`< 2s`).
  - Video vừa dứt lời cuối -> Thanh `Cmd-Tab` quay lại Slide 12 ngay lập tức để Cẩm nói đoạn chốt sau clip (không để khoảng lặng cuối video).

---

## Phần 3: Ma Trận Thời Gian Trình Bày (Timekeeper Matrix)

| Slide | Nội dung chính | Người nói | Số từ | Thời lượng | Mốc giờ |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **01** | Chào mở đầu & Giới thiệu đề tài | Thanh | ~45 | **15s** | `0:00 - 0:15` |
| **02** | Phân công nhóm & Định vị Laptop là Thiết bị Biên | Thanh | ~81 | **30s** | `0:15 - 0:45` |
| **03** | Bài toán Wi-Fi quán cà phê + AI Agent & 4 ngưỡng ràng buộc | Thanh | ~128 | **45s** | `0:45 - 1:30` |
| **04** | Cơ sở lý thuyết 1D-CNN & Định vị nghiên cứu | Thanh | ~92 | **35s** | `1:30 - 2:05` |
| **05** | Kiến trúc 5 tầng theo vòng lặp nhúng | Thanh | ~113 | **40s** | `2:05 - 2:45` |
| **06** | Phần cứng 2 laptop thật & Đường đi gói tin tới L1 Cache | Thanh | ~96 | **35s** | `2:45 - 3:20` |
| **07** | Quy trình 4 bước triệt tiêu báo nhầm (`60/70 -> 0/35`) | Thanh | ~127 | **45s** | `3:20 - 4:05` |
| **08** | Lọc 13 đặc trưng, nén FP32 -> INT8 & Nghịch lý độ trễ | Cẩm | ~121 | **45s** | `4:05 - 4:50` |
| **09** | Độ chính xác Holdout 400 mẫu & 108.611 luồng mở rộng | Cẩm | ~85 | **35s** | `4:50 - 5:25` |
| **10** | Hiệu năng trên 2 laptop, chịu tải Wi-Fi, đo xả pin & Hạn chế Python | Cẩm | ~112 | **40s** | `5:25 - 6:05` |
| **11** | Vận hành thực địa qua Wi-Fi (`4 trạng thái`, `24/24` cổng bị lọc) | Cẩm | ~83 | **30s** | `6:05 - 6:35` |
| **12** | Dẫn 5 bước Demo (`18s`) -> Phát QuickTime (`2:01`) -> Chốt sau clip (`20s`) | Cẩm (Clip: Thanh) | ~124 (+clip) | **159s** | `6:35 - 9:14` |
| **13** | Tổng kết nghiệm thu, 3 bài học & 3 hướng phát triển thực tế | Cẩm | ~109 | **40s** | `9:14 - 9:54` |
| **14** | Tài liệu tham khảo chuẩn IEEE | Cẩm | ~33 | **12s** | `9:54 - 10:06` |
| **15** | Cảm ơn & Mời đặt câu hỏi Q&A | Cẩm | ~54 | **15s** | `10:06 - 10:21` |
| **Tổng** | **Thanh (`01-07`: `245s`) \| Cẩm (`08-15`: `255s`) \| Clip (`121s`)** | **2 lượt nối** | **~1.403** (+clip) | **621s** | **10:21** |

---

## Phần 4: Lời Thoại Văn Nói Theo Từng Slide

### SLIDE 00 | Lời Rào Trước Khi Bắt Đầu (`~25s` | **Thanh** - đọc tự nhiên trước khi nối vào Slide 01)
Dạ em chào Thầy Duy và cả lớp ạ! Trước khi bắt đầu, nhóm em xin phép thưa nhanh với Thầy một xíu thôi ạ. Vì Nhóm 6 tụi em nhận báo cáo **đầu tiên** hôm nay, nên tụi em cũng đã cố gắng chuẩn bị chỉn chu nhất theo những hướng dẫn trước đó của Thầy rồi. Hôm nay nghe thêm dặn dò chi tiết mới của Thầy về trọng tâm báo cáo và slide, chắc các nhóm báo cáo sau sẽ có thêm thời gian căn chỉnh kỹ hơn; nên nếu phần trình bày tới đây của nhóm em còn sót ý nào chưa khớp hết với dặn dò mới vừa rồi của Thầy, tụi em rất mong lát nữa Thầy góp ý thêm để nhóm hoàn thiện luôn vào bản nộp cuối kỳ ạ.

Riêng phần slide, ban đầu tụi em cũng thử điền đúng theo biểu mẫu Thầy gửi, nhưng vì đồ án có nhiều bảng số liệu đo thực nghiệm và sơ đồ nhiều tầng nên đưa vào khung cũ hơi chật. Nhóm xin phép giữ bố cục thoáng và phối lại theo **bộ màu thật của phần mềm** tụi em luôn để Thầy dễ đối chiếu khi xem demo ạ. *(Nếu cần rút ngắn, chỉ đọc câu: "Vì Nhóm 6 báo cáo mở màn đầu tiên, hôm nay mới nghe thêm dặn dò mới của Thầy nên có gì thiếu sót lát nữa nhờ Thầy góp ý giúp để nhóm hoàn thiện cho bản nộp cuối ạ.")*

### SLIDE 01 | Trang Bìa (`0:00 - 0:15` | `15s` | **Thanh**)
Em chào Thầy Duy và các bạn! Em là Chí Thanh, cùng bạn Bùi Thị Mỷ Cẩm đại diện Nhóm 6 xin trình bày đồ án: **EdgeGuard NIDS** - hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

### SLIDE 02 | Nhóm Thực Hiện & Cách Tiếp Cận Edge AI (`0:15 - 0:45` | `30s` | **Thanh**)
Nhóm tụi em chia đều 50-50 giữa phần hệ thống và mô hình AI. Khi ngồi quán cà phê, người dùng không thể xin chủ quán gắn bo mạch rời vào router, nên chính chiếc laptop phải đóng vai trò thiết bị biên thực thụ: card Wi-Fi thu gói tin, CPU chạy mô hình AI ngoại tuyến đóng gói sẵn trong ứng dụng, và tường lửa cục bộ chặn trực tiếp. Bài báo cáo hôm nay gồm 5 nội dung chính.

### SLIDE 03 | 1. Tổng Quan: Wi-Fi Công Cộng & 4 Ngưỡng Ràng Buộc (`0:45 - 1:30` | `45s` | **Thanh**)
Ở nhiều mạng Wi-Fi quán cà phê không bật cô lập máy khách, ngay cả người không rành bảo mật nay cũng có thể nhờ AI Coding Agent chạy `nmap` trong vài giây để dò thiết bị chung mạng và quét các cổng dịch vụ mở như SSH, cơ sở dữ liệu hay server dev. **Tường lửa thông thường** hay VPN không nhận diện được hành vi **quét hàng loạt cổng liên tiếp**, còn đẩy dữ liệu lên đám mây lại vừa trễ vừa mất riêng tư. Do đó, nhóm xây dựng hệ thống ngoại tuyến 100%, cảnh báo dưới 3 giây, chạy nền êm không nghẽn Wi-Fi hay hao pin, đáp ứng **4 ngưỡng ràng buộc** về độ trễ, RAM lõi, CPU và độ lệch sau nén.

### SLIDE 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu (`1:30 - 2:05` | `35s` | **Thanh**)
Về mặt lý thuyết, một đợt quét cổng luôn sinh ra chuỗi luồng 5-tuple cực ngắn, chỉ vài gói tin rồi ngắt kết nối ngay. Từ đặc trưng đó, nhóm chọn mạng nơ-ron tích chập 1 chiều (1D-CNN) siêu gọn trên vector 13 đặc trưng, nén sang số nguyên 8-bit và suy luận đơn luồng trên CPU. So với các công trình trước vốn đặt mô hình trên thiết bị cổng mạng hoặc vi điều khiển rời, EdgeGuard chạy trực tiếp trên laptop cá nhân nhưng vẫn giữ độ chính xác 98,50%.

### SLIDE 05 | 3.1 Kiến Trúc 5 Tầng Theo Vòng Lặp Nhúng (`2:05 - 2:45` | `40s` | **Thanh**)
Để biến mô hình đó thành một vòng lặp nhúng hoàn chỉnh trên laptop, hệ thống được tổ chức theo 5 tầng xử lý một chiều: từ card Wi-Fi thu gói, lọc sơ bộ ngay tại nhân hệ điều hành, trích xuất 13 đặc trưng và chuẩn hóa log1p, đưa vào lõi 1D-CNN 8-bit, rồi mới qua bộ gom cảnh báo để thông báo ở khay hệ thống hoặc chặn tường lửa. Để không ảnh hưởng công việc hằng ngày, hàng đợi gói giới hạn cứng 1.000 gói theo cơ chế bỏ gói cũ khi đầy nhằm tránh tràn RAM, đồng thời khóa sẵn danh sách trắng bảo vệ IP máy và router.

### SLIDE 06 | 3.2 Phần Cứng Mục Tiêu & Đường Đi Gói Tin (`2:45 - 3:20` | `35s` | **Thanh**)
Toàn bộ thiết kế được kiểm chứng trực tiếp trên 2 chiếc laptop phổ thông dùng Windows 11 và MacBook chip Apple M1 Pro mà không lắp thêm phần cứng ngoài. Lưu lượng mạng đi từ card Wi-Fi qua bộ lọc nhân Npcap hoặc BPF rồi vào bộ đệm vòng. Điểm đáng chú ý là sau khi nén 8-bit, toàn bộ trọng số mô hình chỉ còn 7,87 KB, nằm lọt gọn trong bộ nhớ đệm L1 cực nhanh của CPU trên cả hai máy, giúp suy luận tức thời ngay cả khi chạy đơn luồng.

### SLIDE 07 | 3.3 Chuỗi Xử Lý Luồng & Triệt Tiêu Báo Nhầm (`3:20 - 4:05` | `45s` | **Thanh**)
Khi thử nghiệm cả chuỗi, nhóm gặp lỗi lớn: hệ thống phân loại quá sớm lúc kết nối vừa mở, khiến kịch bản trình duyệt mở sẵn bị báo nhầm tới **60 trên 70 lần chạy thử**. Nhóm xử lý bằng quy trình 4 bước: đợi luồng đóng bằng cờ FIN, RST hoặc rảnh quá 3 giây, áp ngưỡng xác suất từ 0,70, chỉ xét kết nối từ IP ngoài vào và gom đủ 3 luồng quét trong 3 giây mới cảnh báo. Kết quả, cả 35 cấu hình lướt web bình thường về 0 báo nhầm, mà vẫn bắt trọn 10 trên 10 đợt quét dưới 65 mili-giây.
> **[Chuyển lượt sang Cẩm]:** Phần mô hình AI và đo đạc thực nghiệm sau đây mời bạn Mỷ Cẩm tiếp tục.

### SLIDE 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8 (`4:05 - 4:50` | `45s` | **Cẩm**)
Em cảm ơn anh Thanh. Em chào Thầy và các bạn, em là Mỷ Cẩm, xin trình bày tiếp phần mô hình và thực nghiệm. Từ 15 đặc trưng ban đầu, nhóm **chủ động loại bỏ 2 cột cờ** SYN và ACK hay lệch nhãn, giữ 13 đặc trưng cho mô hình 1D-CNN gồm 7.602 tham số. Nhóm nén từ bản gốc **FP32 (số thực 32-bit)** sang **INT8 (số nguyên 8-bit)** để đóng gói nhẹ và đưa trọng số từ 30,4 xuống 7,87 KB, gọn 3,86 lần, vừa khít L1 Cache, giữ đúng nhãn 99,971%. Tuy nhiên, nén động lại chậm hơn FP32 gần gấp đôi vì phải thêm 22 nút tính tỉ lệ lúc chạy trên một mạng quá nhỏ.

### SLIDE 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng (`4:50 - 5:25` | `35s` | **Cẩm**)
Trên **tập kiểm thử độc lập (Holdout) 400 mẫu**, cả bản gốc và bản nén INT8 đều đạt độ chính xác 98,50% mà không đổi nhãn nào. Khi mở rộng lên 108.611 luồng thực tế rất mất cân bằng, độ thu hồi đạt 98,7% còn báo nhầm chỉ **xấp xỉ một phần trăm (`~1%`)**, thấp hơn cây quyết định trên 3 lần. Áp thêm ngưỡng xác suất 0,70 kết hợp gom cảnh báo theo địa chỉ nguồn, tỷ lệ báo nhầm giảm tiếp xuống 0,85%.

### SLIDE 10 | 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng (`5:25 - 6:05` | `40s` | **Cẩm**)
Để trả lời câu hỏi chạy nền có làm nghẽn Wi-Fi hay hao pin không, nhóm đo trực tiếp trên cả 2 laptop thật. Độ trễ suy luận chỉ 20 đến 52 micro-giây, rất nhẹ so với ngưỡng **2 mili-giây**; RAM lõi AI đạt 5,6 đến 6,5 MB, gọn dưới **10 mê-ga-bai (10 MB)**. Chạy tải dồn dập 7.329 gói mỗi giây, bộ nhớ chỉ tăng 0,08 MB, CPU toàn máy 0,20%, và đo **xả pin thực tế** chỉ tốn thêm 1,2 đến 4,7%. Bên cạnh đó, nhóm ghi nhận thẳng 2 giới hạn do lớp Python đa nền tảng là CPU 1 luồng 2,35% và tổng RAM tiến trình 86,3 MB.

### SLIDE 11 | 4.3 Triển Khai Thực Địa Qua Wi-Fi (`6:05 - 6:35` | `30s` | **Cẩm**)
Khi thử nghiệm thực địa qua Wi-Fi giữa Windows và MacBook, ứng dụng chuyển mượt qua 4 trạng thái: an toàn màu xanh, theo dõi màu cam, bật báo động đỏ giữ nút chặn 30 giây và cô lập **địa chỉ IP (Ai-pi)** tấn công. Hệ thống bắt trọn 137 luồng quét, phát 10 cảnh báo đúng nguồn và khóa khiến toàn bộ 24 trên 24 cổng phía máy quét bị lọc; hai ảnh sau được chụp qua hai đợt quét khác nhau.

### SLIDE 12 | 4.4 Video Demo Qua Wi-Fi (`6:35 - 9:14` | `159s` | **Cẩm mở/chốt + Clip Thanh lồng tiếng**)
- **Trước khi phát clip (`18s` - Cẩm):** Trước khi xem bản chạy thật qua Wi-Fi, nhóm xin điểm nhanh 5 bước trong phần demo: từ khởi chạy giao diện, xem cấu hình, quét thật bằng nmap, bấm chặn cô lập **địa chỉ IP (Ai-pi)** cho tới kiểm chứng gỡ chặn. Sau đây mời Thầy và các bạn theo dõi phần demo thực tế của nhóm.
- **`[Thanh Alt-Tab / Cmd-Tab sang QuickTime Player đã mở sẵn ở 00:00, bấm Space phát clip 2:01]`**
- **Sau khi clip kết thúc (`20s` - Cẩm nói ngay khi Thanh quay lại slide):** Nhóm xin bổ sung hai chi tiết đã cắt gọn khỏi clip: khi **địa chỉ IP (Ai-pi)** đang bị khóa, máy kia quét `nmap` tiếp thì app vẫn xanh do gói bị chặn ngay tầng hệ điều hành, và chỉ báo đỏ lại khi gỡ chặn (`Unblock`). Ngoài bấm tay `Block IP Now`, app còn hỗ trợ **Auto-Block** tự động khóa sau 4 đến 5 giây.

### SLIDE 13 | 5. Tổng Kết Nghiệm Thu & Hướng Phát Triển (`9:14 - 9:54` | `40s` | **Cẩm**)
Tổng kết lại, đồ án chứng minh laptop cá nhân có thể tự phòng vệ mạng cục bộ bằng AI biên ngoại tuyến với độ chính xác 98,50%, tốc độ lõi vài chục micro-giây và khóa sạch 24 cổng qua Wi-Fi. Từ những hạn chế đã đo đạc, nhóm đề xuất 3 hướng cải tiến thực tế: viết lại lõi bằng **C++ hoặc Rust (đọc: Rớt)** để hạ tổng RAM ứng dụng từ 86,3 MB xuống dưới 10 MB; chuyển sang lượng tử hóa tĩnh Static INT8 tận dụng NPU; và thu thêm dữ liệu Wi-Fi độ trễ cao cùng mở rộng phát hiện quét UDP, FIN và Null.

### SLIDE 14 | Tài Liệu Tham Khảo (`9:54 - 10:06` | `12s` | **Cẩm**)
Danh mục 13 tài liệu tham khảo **chuẩn IEEE (đọc: Ai-tri-pồ-i)** làm cơ sở cho tập dữ liệu CIC-IDS2017, các mô hình đối chiếu và công cụ đo kiểm thực nghiệm của nhóm.

### SLIDE 15 | Cảm Ơn & Mời Hỏi Đáp (`10:06 - 10:21` | `15s` | **Cẩm**)
Phần trình bày của Nhóm 6 đến đây là hết. Mã nguồn GitHub và liên kết Video Demo đều được đính kèm đầy đủ để Thầy và các bạn tham khảo. Em xin cảm ơn Thầy Duy và cả lớp đã lắng nghe, nhóm rất mong nhận được góp ý và câu hỏi ạ.

---

## Phần 5: Gợi Ý Slide Phụ Lục `16 - 18` (Backup Khi Hỏi Đáp)

### SLIDE 16 | Phụ Lục A: 15 Đặc Trưng Luồng & Feature Ablation (`Backup Q&A`)
Phụ lục A giải trình lý do rút gọn từ 78 xuống 15 rồi 13 đặc trưng: khi kiểm thử áp lực đổi kiểu quét TCP sang SYN scan, bộ 15 đặc trưng bị tụt F1 xuống 0,9263 do lệ thuộc 2 cột cờ SYN và ACK bị lệch nhãn trong CIC-IDS2017, còn bộ 13 đặc trưng vẫn giữ vững F1 ở mức 0,9851 đồng thời giảm chi phí trích xuất.

### SLIDE 17 | Phụ Lục B: Giới Hạn RTT, Tăng Cường (5 Seed) & McNemar (`Backup Q&A`)
Phụ lục B trình bày giới hạn thực nghiệm ở mạng có độ trễ RTT từ 6 mili-giây trở lên, kết quả thử nghiệm tăng cường dữ liệu qua 5 seed (nhóm giữ bản gốc để không làm tăng tỷ lệ báo nhầm từ 1,03% lên 1,77%) và kiểm định thống kê McNemar giữa các mô hình.

### SLIDE 18 | Phụ Lục C: Đo Xả Pin Thực Nghiệm & Kiểm Định 7 Tầng (`Backup Q&A`)
Phụ lục C cung cấp chi tiết điều kiện đo xả pin thực tế 4 lượt 44 phút trên Windows 11 (+94,2 đến +387,6 mW) cùng kết quả 273 mục kiểm thử tự động pytest (Unix đạt 270, Windows đạt 269) và 7 trên 7 tầng kiểm định đầu cuối.

---

## Phần 6: Nhắc Nhanh Q&A Trước Giờ Bảo Vệ (Bắt Buộc Rà Lại)

- **1. Tuyệt đối KHÔNG nhầm `FP32` với `ESP32`:**
  - `FP32` (Floating-Point 32-bit) là kiểu dữ liệu **số thực 32-bit** của mô hình 1D-CNN gốc (`30,4 KB` trọng số), được nén sang `INT8` (số nguyên 8-bit, `7,87 KB` trọng số, tệp ONNX `31,66 -> 15,61 KB`).
  - `ESP32` mới là dòng vi điều khiển phần cứng (MCU).
- **2. Tách bạch 2 con số RAM khi nói về C++/Rust:**
  - **RAM lõi AI + ONNX Runtime:** `5,6 - 6,5 MB` (đã **ĐẠT** ngưỡng `≤ 10 MB`).
  - **Tổng RAM tiến trình ứng dụng (RSS):** `86,3 MB` (vượt `10 MB` do đóng gói Python + PySide6 GUI + Scapy đa nền tảng; viết lại C++/Rust giúp kéo tổng RSS từ `86,3 MB` xuống `< 10 MB`).
- **3. Đính chính nếu Thầy hỏi về câu lỡ lời trong clip demo (`09:34`):**
  - Trong đoạn lồng tiếng clip có một chữ đọc trượt thành *"3 mili giây"*; nếu Thầy hỏi, chốt dứt khoát chuẩn hệ thống là **cửa sổ thời gian `3 giây`** (`≥ 3 luồng quét trong 3 giây`), còn **độ trễ phát hiện thực đo là `≤ 65 mili-giây` (`0,065 s`)**.
- **4. Định vị Edge AI trên Laptop (khi so sánh với nhóm có bo mạch rời):**
  - Bản chất Edge AI là 4 tiêu chí: cảm biến cục bộ (card Wi-Fi) + suy luận 100% ngoại tuyến + ràng buộc chặt độ trễ/bộ nhớ/năng lượng + phản hồi thời gian thực. Ở quán cà phê không thể gắn bo mạch vào router, nên laptop là thiết bị biên khả thi duy nhất.
