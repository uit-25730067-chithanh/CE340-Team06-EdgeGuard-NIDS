# KỊCH BẢN THUYẾT TRÌNH BÁO CÁO ĐỒ ÁN CUỐI KỲ CE340

## Đề tài: EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Tệp trình chiếu:** [`./CE340_Slide_bao_cao.pptx`](./CE340_Slide_bao_cao.pptx) (MS Teams / Trực tiếp)
- **Link Video Demo (đã lồng tiếng):** `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Thời lượng:** `10:51 (651s)` trình bày (`Thanh 265s + Video Demo lồng tiếng 121s`, `Cẩm 265s`) + `5 - 10 phút` hỏi đáp; nhóm giữ nguyên video 2:01 (chốt 07/12/2026) nên vượt mốc 10 phút khoảng 51s

---

## Phần 1: Phân vai liền mạch (Không đảo lượt nhiều lần)

- **Phần đầu - Đặng Chí Thanh (Slide `01 - 07` liên tục, `265s` + lồng tiếng Video Demo `121s`):**
  - *Vai trò:* Mở đầu, giới thiệu ý tưởng laptop làm thiết bị biên `0 đồng`, bài toán Wi-Fi công cộng, kiến trúc 5 tầng, phần cứng 2 máy và cách xử lý chống báo nhầm.
  - *Phong cách:* Văn nói tự nhiên, đi thẳng vào ý chính, không đọc lại từng dòng trên bảng hay sơ đồ.
- **Phần sau - Bùi Thị Mỷ Cẩm (Slide `08 - 15` liên tục, `265s` nói trực tiếp + `121s` phát Video Demo):**
  - *Vai trò:* Nhận lượt một lần duy nhất từ Slide 08, trình bày mô hình 1D-CNN & nghịch lý INT8, độ chính xác, hiệu năng/năng lượng thực tế, ảnh vận hành qua Wi-Fi, bật/chốt Video Demo, tổng kết và mời Q&A.

---

## Phần 2: Ma trận thời gian trình bày (Timekeeper Matrix)

| Slide | Nội dung chính | Người nói | Số từ | Thời lượng | Mốc giờ |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **01** | Chào mở đầu & Giới thiệu đề tài | Thanh | ~44 | **20s** | `0:00 - 0:20` |
| **02** | Thành viên nhóm & Ý tưởng cốt lõi `0 đồng` | Thanh | ~62 | **30s** | `0:20 - 0:50` |
| **03** | Vấn đề Wi-Fi công cộng & 4 tiêu chí nhúng | Thanh | ~79 | **40s** | `0:50 - 1:30` |
| **04** | Cơ sở lý thuyết & Định vị nghiên cứu | Thanh | ~75 | **40s** | `1:30 - 2:10` |
| **05** | Kiến trúc 5 tầng trên laptop | Thanh | ~80 | **45s** | `2:10 - 2:55` |
| **06** | Phần cứng thực nghiệm & Đường đi gói tin | Thanh | ~81 | **45s** | `2:55 - 3:40` |
| **07** | Cách xử lý luồng & Triệt tiêu báo nhầm (`60/70 -> 0`) | Thanh | ~106 | **45s** | `3:40 - 4:25` |
| **08** | Mô hình 1D-CNN & Nghịch lý nén INT8 | Cẩm | ~105 | **50s** | `4:25 - 5:15` |
| **09** | Độ chính xác trên Holdout & 108 nghìn luồng | Cẩm | ~68 | **40s** | `5:15 - 5:55` |
| **10** | Hiệu năng trên 2 laptop & Đo xả pin | Cẩm | ~75 | **45s** | `5:55 - 6:40` |
| **11** | Ảnh chạy thật qua Wi-Fi (`4 trạng thái`) | Cẩm | ~89 | **40s** | `6:40 - 7:20` |
| **12** | Giới thiệu Video Demo (`~10s`) -> Phát clip (`2:01`) -> Chốt (`~10s`) | Cẩm (Clip: Thanh) | ~49 (+clip) | **141s** | `7:20 - 9:41` |
| **13** | Tổng kết Đạt / Hạn chế & Hướng phát triển | Cẩm | ~73 | **40s** | `9:41 - 10:21` |
| **14** | Tài liệu tham khảo IEEE | Cẩm | ~27 | **15s** | `10:21 - 10:36` |
| **15** | Cảm ơn & Mời đặt câu hỏi Q&A | Cẩm | ~36 | **15s** | `10:36 - 10:51` |
| **Tổng** | **Thanh (`01-07` + lồng tiếng clip) \| Cẩm (`08-15`)** | **2 lượt nối** | **~1.049** (+clip) | **651s** | **10:51** |

---

## Phần 3: Lời thoại văn nói theo từng Slide

### SLIDE 01 | Trang Bìa (`0:00 - 0:20` | `20s` | **Thanh**)
Em chào Thầy Duy và các bạn! Em là Chí Thanh, cùng bạn Bùi Thị Mỷ Cẩm đại diện Nhóm 6 xin trình bày đồ án: **EdgeGuard NIDS** - hệ thống AI biên phát hiện quét cổng mạng cục bộ ngay tại card mạng laptop.

### SLIDE 02 | Nhóm Thực Hiện & Ý Tưởng (`0:20 - 0:50` | `30s` | **Thanh**)
Nhóm tụi em chia đều 50-50 giữa phần hệ thống và phần mô hình AI.
Ý tưởng xuất phát từ thực tế đi quán cà phê không thể gắn mạch nhúng vào router, nên chính laptop phải là thiết bị biên `0 đồng`: dùng Wi-Fi thu gói, CPU chạy AI và chặn ngay trên máy. Bài gồm 5 phần như trên slide.

### SLIDE 03 | 1. Tổng Quan & Mục Tiêu Nhúng (`0:50 - 1:30` | `40s` | **Thanh**)
Trên Wi-Fi công cộng thiếu cách ly, kẻ xấu chỉ mất vài giây để dò cổng mở. Tường lửa tĩnh hay VPN không bắt được kiểu quét chuỗi cổng, còn đẩy gói tin lên cloud thì vừa trễ vừa lộ thông tin riêng tư.
Vì vậy, nhóm đặt mục tiêu chạy ngoại tuyến 100%, cảnh báo dưới 3 giây và giữ gọn 4 ngưỡng ở dưới: độ trễ, RAM lõi, tải CPU và mức suy giảm sau nén.

### SLIDE 04 | 2. Cơ Sở Lý Thuyết & Định Vị (`1:30 - 2:10` | `40s` | **Thanh**)
Nhìn vào 3 khối trên slide: hành vi quét cổng luôn tạo ra các luồng rất ngắn, chỉ vài gói rồi ngắt. Nhóm chọn mạng tích chập 1 chiều gọn nhẹ, nén sang 8-bit để suy luận một luồng ngay trên CPU.
So với 3 nghiên cứu trước thường đặt trên gateway hoặc vi điều khiển rời ở bảng dưới, nhóm đưa thẳng AI vào laptop cá nhân mà vẫn đạt độ chính xác 98,5%.

### SLIDE 05 | 3.1 Kiến Trúc 5 Tầng (`2:10 - 2:55` | `45s` | **Thanh**)
Như sơ đồ 5 tầng một chiều trên slide: gói tin đi từ card Wi-Fi có sẵn, qua bộ lọc ở nhân hệ điều hành, rút gọn còn 13 đặc trưng, vào mô hình 8-bit rồi gom đủ ngưỡng mới bật cảnh báo hoặc chặn IP.
Để chạy êm khi người dùng làm việc hằng ngày, bộ đệm giữ giới hạn cố định, đầy thì tự bỏ gói cũ tránh tràn RAM và luôn bảo vệ sẵn IP máy, router.

### SLIDE 06 | 3.2 Phần Cứng & Đường Đi Gói Tin (`2:55 - 3:40` | `45s` | **Thanh**)
Nhóm đo thực nghiệm trực tiếp trên 2 chiếc laptop phổ thông dùng Windows và MacBook như bảng cấu hình ở trên.
Theo chuỗi đường đi bên dưới, gói mạng nội bộ đi qua card Wi-Fi, được lọc bớt ở nhân hệ điều hành trước khi vào ứng dụng. Vì toàn bộ trọng số sau nén chưa tới 8 KB nên nó nằm lọt trong bộ nhớ đệm L1 nhanh nhất của CPU cả hai máy, không tốn thêm phần cứng.

### SLIDE 07 | 3.3 Chuỗi Xử Lý & Triệt Tiêu Báo Nhầm (`3:40 - 4:25` | `45s` | **Thanh**)
Lúc đầu khi tụi em test cả chuỗi, app phân loại quá sớm ngay lúc kết nối vừa mở. Kết quả là với kịch bản trình duyệt mở sẵn nhiều kết nối, app báo nhầm tới 60 trên 70 lần chạy.
Nhóm sửa theo 4 bước bên trái: đợi luồng kết thúc hẳn, chỉ xét kết nối từ ngoài vào và gom đủ 3 luồng quét mới cảnh báo. Sau sửa, cả 35 cấu hình bình thường không còn báo nhầm như biểu đồ bên phải, mà vẫn bắt trọn 10/10 lần quét dưới 65 mili-giây.
> **[Chuyển lượt sang Cẩm]:** Phần mô hình AI và kết quả đo đạc sau đây mời bạn Cẩm tiếp tục.

### SLIDE 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý INT8 (`4:25 - 5:15` | `50s` | **Cẩm**)
Em cảm ơn anh Thanh. Em chào Thầy và các bạn, em là Mỷ Cẩm, xin trình bày tiếp phần mô hình và thực nghiệm.
Từ 15 đặc trưng, nhóm bỏ 2 cột cờ hay bị lệch nhãn trong dữ liệu mẫu để giữ 13 đặc trưng ổn định cho mạng tích chập 1 chiều, hơn 7.600 tham số.
Nén 8-bit giúp gọn gần 4 lần và vẫn giữ đúng nhãn 99,97%. Nhưng ở biểu đồ phải, bản 8-bit lại chậm hơn bản gốc gần gấp đôi vì nén động tự thêm các nút tính tỉ lệ lúc chạy trên một mạng vốn quá nhỏ.

### SLIDE 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng (`5:15 - 5:55` | `40s` | **Cẩm**)
Nhìn bảng và hai biểu đồ: trên 400 mẫu holdout cân bằng, mô hình đạt độ chính xác 98,5% và nén 8-bit không đổi nhãn nào.
Trên hơn 108 nghìn luồng rất lệch ngoài thực tế, thu hồi 98,7% nhưng báo nhầm khoảng 1%, nên nhóm gom cảnh báo theo IP. So với cây quyết định, báo nhầm giảm hơn 3 lần, và ở ngưỡng 0,70 còn 0,85%.

### SLIDE 10 | 4.2 Hiệu Năng Thiết Bị Thật & Pin (`5:55 - 6:40` | `45s` | **Cẩm**)
Trên 2 máy thật ở 4 ô bên phải, độ trễ suy luận chỉ vài chục micro-giây nên rất nhẹ so với ngưỡng 2 mili-giây. RAM lõi AI giữ dưới 10 MB, tải dồn dập không tràn bộ nhớ và đo xả pin thực tế chỉ tốn thêm 1 đến 5%.
Bên cạnh đó, nhóm ghi nhận thẳng 2 điểm còn cao do chạy trên Python là CPU 1 luồng và RAM cả tiến trình.

### SLIDE 11 | 4.3 Kết Quả Thực Địa Qua Wi-Fi (`6:40 - 7:20` | `40s` | **Cẩm**)
Đây là 4 màn hình giao diện app chạy thật qua Wi-Fi khi quét thử từ Windows sang MacBook: từ bình thường (xanh), đang theo dõi (cam), bật báo động đỏ giữ hiện nút chặn 30 giây cho tới lúc cô lập xong IP (ảnh chụp ở các đợt quét khác nhau nên IP máy tấn công khác nhau).
Kết quả kiểm thử ngoài thực tế cho thấy app bắt trọn đợt quét và khóa khiến máy tấn công thấy cả 24 cổng đều bị lọc.

### SLIDE 12 | 4.4 Video Demo Qua Wi-Fi (`7:20 - 9:41` | `141s` | **Cẩm giới thiệu & chốt + Clip Thanh lồng tiếng**)
- **Trước khi phát clip (`~10s` - Cẩm):** Mời Thầy và các bạn xem đoạn video demo đã có sẵn lời thoại minh họa quá trình quét và chặn thật qua Wi-Fi.
- **`[Bấm vào video nhúng trên slide (2:01): giữ nguyên âm thanh lồng tiếng sẵn trong clip]`**
- **Sau khi clip xong (`~10s` - Cẩm):** Như mọi người vừa thấy, app bật cảnh báo đúng IP máy quét và IP đó đã vào danh sách chặn trước khi gỡ thử.

### SLIDE 13 | 5. Tổng Kết & Hướng Phát Triển (`9:41 - 10:21` | `40s` | **Cẩm**)
Tổng hợp lại như 4 ô trên slide: đồ án đã chứng minh laptop có thể tự phòng vệ mạng cục bộ bằng AI ngoại tuyến 0 đồng, đạt độ chính xác, tốc độ lõi và hiệu quả chặn thực tế.
Bước tiếp theo, nhóm sẽ viết lại phần xử lý bằng C++ hoặc Rust giảm RAM xuống dưới 10 MB, dùng nén tĩnh và thu thêm dữ liệu Wi-Fi độ trễ cao.

### SLIDE 14 | Tài Liệu Tham Khảo (`10:21 - 10:36` | `15s` | **Cẩm**)
Trên slide là 13 tài liệu tham khảo chuẩn IEEE làm cơ sở cho dữ liệu, mô hình đối chiếu và công cụ đo đạc của nhóm.

### SLIDE 15 | Cảm Ơn & Mời Hỏi Đáp (`10:36 - 10:51` | `15s` | **Cẩm**)
Phần trình bày của Nhóm 6 đến đây là hết. Link GitHub và Demo gắn sẵn trên slide. Em cảm ơn Thầy Duy và các bạn đã lắng nghe, mời mọi người đặt câu hỏi ạ.

---

## Phần 4: Gợi ý nhanh Slide Phụ Lục `16 - 18` (Backup khi Hỏi đáp)
- **Slide 16 - Phụ lục A:** Giải thích vì sao rút từ 78 xuống 15 rồi 13 đặc trưng (tránh phụ thuộc 2 cột cờ dễ tụt F1 khi đổi kiểu quét `-sS` và giảm chi phí tính toán).
- **Slide 17 - Phụ lục B:** Đồ thị giới hạn ở độ trễ mạng `RTT ≥ 6 ms` và bảng thử tăng cường 5 seed (giữ bản gốc để không tăng báo nhầm lên `1,77%`), kèm kiểm định McNemar.
- **Slide 18 - Phụ lục C:** Chi tiết điều kiện đo xả pin 4 lượt 44 phút trên Windows và kết quả `273` mục test tự động (Unix `270` đạt, Windows `269` đạt) cùng kiểm định 7 tầng.
