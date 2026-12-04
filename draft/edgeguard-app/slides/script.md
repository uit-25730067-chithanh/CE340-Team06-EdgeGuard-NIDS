# KỊCH BẢN THUYẾT TRÌNH BÁO CÁO ĐỒ ÁN CUỐI KỲ CE340

## Đề tài: EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (`CE340.G12.LT.TTNT`) - UIT ĐHQG-HCM
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Nhóm 6 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Tệp trình chiếu:** [`docs/CE340_Slide_bao_cao.pptx`](../../../docs/CE340_Slide_bao_cao.pptx) (Microsoft Teams / Trực tiếp)
- **Link Video Demo 1080p:** `https://aceteam-uit.vercel.app/l/u4a0B4`
- **Thời lượng:** `10 phút (600s)` trình bày (`Thanh 295s + Cẩm 270s + Chung 35s`) + `5 - 10 phút` hỏi đáp (Q&A)

---

## Phần 1: Phân vai & Nhịp điều phối

- **Đặng Chí Thanh (`295s` - Slide 02, 03, 05, 06, 07, 12):**
  - *Nhịp điệu:* Dứt khoát, mạch lạc, định hướng kiến trúc và trình diễn thực địa (**~140 WPM**).
  - *Trọng tâm:* Ý tưởng laptop làm thiết bị biên `0 VNĐ`, 4 KPI chung sống, kiến trúc 5 tầng nhúng, phần cứng x86_64/ARM64, giải pháp triệt tiêu báo nhầm `60/70 -> 0/35` và dẫn dắt Video Demo `nmap` qua Wi-Fi.
- **Bùi Thị Mỷ Cẩm (`270s` - Slide 04, 08, 09, 10, 11, 13, 14):**
  - *Nhịp điệu:* Điềm tĩnh, rõ ràng, chuẩn xác số liệu thực nghiệm (**~140 WPM**).
  - *Trọng tâm:* Cơ sở lý thuyết & định vị nghiên cứu, `1D-CNN` 13 đặc trưng & nghịch lý Dynamic INT8, kết quả Holdout & `108.611` luồng, hiệu năng/năng lượng thiết bị thật, chuỗi 4 ảnh thực địa, tổng kết & tài liệu tham khảo.
- **Chung - Cẩm & Thanh (`35s` - Slide 01, 15):** Mở đầu đồng bộ (`20s`) và chốt kết luận, mời Q&A (`15s`).

---

## Phần 2: Bảng thuật ngữ chuyên ngành ngắn gọn

| Thuật ngữ | Giải thích ngắn gọn trong ngữ cảnh EdgeGuard NIDS |
| :--- | :--- |
| **On-Device Edge AI** | Suy luận AI hoàn toàn ngoại tuyến trên CPU laptop cá nhân (`0 VNĐ` phần cứng ngoài). |
| **5-tuple Flow** | Luồng mạng xác định bởi bộ 5 `(Src IP, Dst IP, Src Port, Dst Port, Protocol)`. |
| **1D-CNN** | Mạng nơ-ron tích chập 1 chiều trượt trên vector `13` đặc trưng luồng (`7.602` tham số). |
| **Dynamic INT8** | Lượng tử hóa trọng số `fp32 -> uint8` nén `3,86x`, nhưng thêm `22` nút tính scale lúc chạy. |
| **ONNX Runtime (`intra_op=1`)** | Bộ thực thi suy luận giới hạn 1 luồng CPU để nhường tài nguyên cho tác vụ người dùng. |
| **Drop-Oldest** | Cơ chế hàng đợi vòng `1.000` gói tự bỏ gói cũ nhất khi quá tải để không tràn RAM. |
| **Npcap / BPF** | Trình bắt gói ở tầng nhân trên Windows 11 (`Npcap`) và macOS (`BPF`) lọc sớm `tcp or udp`. |
| **Route Blackhole** | Chặn IP tấn công tại bảng định tuyến hệ điều hành khi bật `--live-firewall`. |
| **RTT (Round-Trip Time)** | Độ trễ khứ hồi mạng LAN/Wi-Fi; tập train trung vị `0,69 ms`, suy giảm khi `RTT ≥ 6 ms`. |
| **McNemar Test** | Kiểm định thống kê cặp trên `108.611` luồng xác nhận `1D-CNN` vượt Cây quyết định (`p ≈ 0`). |

---

## Phần 3: Ma trận điều phối thời gian (Timekeeper Matrix)

| Slide | Chủ đề trọng tâm | Người nói | Số từ | Thời lượng | Mốc tích lũy |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **01** | Trang chào mừng & Bìa đồ án | Chung (Cẩm & Thanh) | ~47 | **20s** | `0:00 - 0:20` |
| **02** | Giới thiệu Nhóm 6 (50%-50%) & 5 phần trình bày | Thanh | ~76 | **30s** | `0:20 - 0:50` |
| **03** | Tổng quan: Wi-Fi công cộng & 4 KPI ràng buộc | Thanh | ~99 | **40s** | `0:50 - 1:30` |
| **04** | Cơ sở lý thuyết & Định vị 4 công trình | Cẩm | ~96 | **40s** | `1:30 - 2:10` |
| **05** | Kiến trúc 5 tầng theo vòng lặp nhúng | Thanh | ~91 | **45s** | `2:10 - 2:55` |
| **06** | Phần cứng mục tiêu (M1/M2) & Đường đi gói tin | Thanh | ~84 | **45s** | `2:55 - 3:40` |
| **07** | Chuỗi xử lý luồng & Triệt tiêu báo nhầm (`60/70 -> 0/35`) | Thanh | ~92 | **45s** | `3:40 - 4:25` |
| **08** | Mô hình `1D-CNN` & Nghịch lý tối ưu Dynamic INT8 | Cẩm | ~96 | **50s** | `4:25 - 5:15` |
| **09** | Độ chính xác Holdout & `108.611` luồng mở rộng | Cẩm | ~78 | **40s** | `5:15 - 5:55` |
| **10** | Hiệu năng thiết bị thật & Tiêu thụ năng lượng | Cẩm | ~94 | **45s** | `5:55 - 6:40` |
| **11** | Triển khai thực địa: Luồng vận hành qua Wi-Fi | Cẩm | ~94 | **40s** | `6:40 - 7:20` |
| **12** | Video Demo 1080p: Phát hiện & Cô lập `nmap` qua Wi-Fi | Thanh | ~167 | **90s** | `7:20 - 8:50` |
| **13** | Tổng kết nghiệm thu, 3 bài học & 4 hướng phát triển | Cẩm | ~99 | **40s** | `8:50 - 9:30` |
| **14** | Tài liệu tham khảo chuẩn IEEE (`[1]-[13]`) | Cẩm | ~36 | **15s** | `9:30 - 9:45` |
| **15** | Cảm ơn & Mời đặt câu hỏi Q&A | Chung (Cẩm & Thanh) | ~36 | **15s** | `9:45 - 10:00` |
| **Tổng** | **Thanh `295s` + Cẩm `270s` + Chung `35s` (~129 WPM)** | **Nhóm 6** | **~1.285** | **600s** | **10:00** |

---

## Phần 4: Lời thoại chi tiết từng Slide

### SLIDE 01 | Trang Chào Mừng & Bìa Đồ Án (`0:00 - 0:20` | `20s` | **Cẩm & Thanh**)
- **Cẩm:** Kính chào Thầy Phan Đình Duy và các bạn. Nhóm 6 xin trình bày đồ án CE340: **EdgeGuard NIDS** - AI biên phát hiện xâm nhập ngay tại card mạng laptop.
- **Thanh:** Nhóm gồm em Đặng Chí Thanh và bạn Bùi Thị Mỷ Cẩm. Em xin phép bắt đầu.

### SLIDE 02 | Giới Thiệu Thành Viên & Nội Dung Trình Bày (`0:20 - 0:50` | `30s` | **Thanh**)
Nhóm phối hợp 50%-50%: em phụ trách kiến trúc, bắt gói Scapy (Npcap/BPF), Tray UI và Demo; Cẩm phụ trách dữ liệu, 1D-CNN, nén INT8 và benchmark.
Tại quán cà phê, ta không thể gắn phần cứng vào router, nên chính laptop phải là thiết bị biên `0 VNĐ`: Card Wi-Fi thu gói tin, CPU chạy AI và Tray kèm tường lửa bảo vệ. Bài báo cáo gồm 5 phần như trên slide.

### SLIDE 03 | 1. Tổng Quan: Wi-Fi Công Cộng & Ràng Buộc Nhúng (`0:50 - 1:30` | `40s` | **Thanh**)
Ở Wi-Fi công cộng thiếu cách ly, kẻ tấn công chỉ mất vài giây chạy `nmap` để dò cổng mở. Firewall tĩnh hay VPN không bắt được chuỗi quét cổng, còn Snort hay Cloud AI lại quá nặng hoặc làm lộ lưu lượng ra ngoài.
EdgeGuard giải bài toán này ngoại tuyến 100%, cảnh báo `nmap -sS/-sT` dưới 3,0 giây theo 4 KPI: trễ dưới 2,0 ms (đề cương dưới 1,5 ms), RAM lõi ≤ 10 MB, CPU nền < 1,5% và nén INT8 3-4 lần (suy giảm < 1,0%).
> **[Chuyển lượt `03 -> 04`]:** Mời bạn Cẩm trình bày cơ sở lý thuyết.

### SLIDE 04 | 2. Cơ Sở Lý Thuyết & Định Vị Nghiên Cứu (`1:30 - 2:10` | `40s` | **Cẩm**)
Cảm ơn Thanh. Khi quét cổng `nmap -sS/-sT`, mỗi luồng 5-tuple chỉ dài 2 đến 4 gói kết thúc bằng cờ RST. Nhóm dùng mạng `1D-CNN` trên vector 13 chiều vì ít tham số, rồi lượng tử hóa `fp32 -> uint8` trên ONNX Runtime đơn luồng (`intra_op=1`).
So với Qazi (2022), Im và Lee (2025) trên nRF52840 và Realguard (2022) trên Raspberry Pi, EdgeGuard đưa suy luận về trực tiếp CPU laptop, đạt 98,50% Holdout, trọng số 7.868 B và trễ 20-52 µs.
> **[Chuyển lượt `04 -> 05`]:** Tiếp theo, mời Thanh trình bày kiến trúc 5 tầng.

### SLIDE 05 | 3.1 Kiến Trúc 5 Tầng Theo Vòng Lặp Nhúng (`2:10 - 2:55` | `45s` | **Thanh**)
Hệ thống gồm 5 tầng một chiều với bộ nhớ cố định:
- **Tầng 1 Cảm biến:** Card Wi-Fi hoặc Ethernet có sẵn (`0 VNĐ`).
- **Tầng 2 Thu nhận:** `Scapy AsyncSniffer`, lọc nhân `tcp or udp`, hàng đợi 1.000 gói.
- **Tầng 3 Đặc trưng:** Bảng luồng 5-tuple, rút 15 xuống 13 chiều, chuẩn hóa `log1p`.
- **Tầng 4 AI Biên:** `1D-CNN INT8` chạy ONNX Runtime CPU, 1 luồng, batch 1.
- **Tầng 5 Chấp hành:** Gom ≥ 3 luồng/3s để bật Tray PySide6 và chặn IP.
Cơ chế Drop-Oldest giữ tối đa 500 dòng log tránh tràn RAM; Whitelist IP máy, Gateway, DNS và chỉ chặn thật khi bật `--live-firewall`.

### SLIDE 06 | 3.2 Phần Cứng Mục Tiêu & Đường Đi Gói Tin (`2:55 - 3:40` | `45s` | **Thanh**)
Nhóm thực nghiệm trên 2 kiến trúc laptop:
- **Máy 1 (x86_64):** Lenovo 83LK, Core i5-12450HX, L1d 32-48 KB, RAM 15,7 GB, Wi-Fi AX203, Windows 11 + Npcap.
- **Máy 2 (ARM64):** MacBook Pro M1 Pro, L1d 64-128 KB, RAM 16 GB, `en0`, macOS 26.4.1 + BPF.
Gói LAN đi từ sóng Wi-Fi qua card mạng, được Npcap hoặc BPF lọc sớm tại nhân OS, vào Ring Buffer nhịp 50 ms rồi tới CPU. Trọng số INT8 chỉ 7.868 B nên nằm gọn trong L1d Cache cả hai máy.

### SLIDE 07 | 3.3 Chuỗi Xử Lý Luồng & Giải Pháp Triệt Tiêu Báo Nhầm (`3:40 - 4:25` | `45s` | **Thanh**)
Khi kiểm thử toàn chuỗi, bản cũ phân loại dở dang khiến kết nối HTTPS mở sẵn báo nhầm tới 60/70 lần.
Nhóm sửa theo 4 bước: chỉ phân loại khi luồng kết thúc (`FIN/RST` hoặc rảnh > 3s); suy luận `1D-CNN` ngưỡng `P ≥ 0,70`; chỉ xét luồng từ IP ngoài, bỏ outbound; và gom ≥ 3 luồng/3s mới bật `INTRUSION ALERT`. Nhờ đó báo nhầm giảm từ 60/70 xuống 0/35 cấu hình bình thường, vẫn bắt 10/10 quét ≤ 0,065 s (`RTT ≤ 5 ms`).
> **[Chuyển lượt `07 -> 08`]:** Phần mô hình và INT8 xin mời bạn Cẩm.

### SLIDE 08 | 3.4 Mô Hình 1D-CNN & Nghịch Lý Tối Ưu INT8 (`4:25 - 5:15` | `50s` | **Cẩm**)
Cảm ơn Thanh. Từ 15 đặc trưng, nhóm bỏ 2 cột cờ `SYN/ACK` còn 13 chiều vì CIC-IDS2017 ghi `SYN=0` ở mọi luồng quét. Mạng `1D-CNN` gồm 2 lớp Conv1d 16 kênh và Linear `208 -> 32 -> 2`, chỉ 7.602 tham số và 17.328 MACs.
Dynamic INT8 nén trọng số 3,86 lần (`30,4 -> 7,87 KB`), file ONNX `31,66 -> 15,61 KB` và giữ đồng thuận nhãn 99,971%. Tuy nhiên ở biểu đồ phải, INT8 lại chậm hơn FP32 1,7 đến 1,9 lần do đồ thị động thêm 22 nút tính scale runtime (`33` vs `11` nút).

### SLIDE 09 | 4.1 Độ Chính Xác Holdout & 108.611 Luồng Mở Rộng (`5:15 - 5:55` | `40s` | **Cẩm**)
Trên Holdout 400 mẫu và tập mở rộng 108.611 luồng (mất cân bằng 117:1), với luật argmax, cả FP32 và INT8 đều đạt Holdout 98,50% và Recall 98,70%. F1 mở rộng của INT8 đạt 0,6178, chỉ giảm 0,02 điểm phần trăm so với FP32.
Báo nhầm INT8 ở mức 1,03%, thấp hơn 3,3 lần so với Cây quyết định (3,45%). Ở ngưỡng triển khai `0,70`, báo nhầm giảm tiếp còn 0,85% trước khi qua tầng gom 3 luồng/3s.

### SLIDE 10 | 4.2 Hiệu Năng Thiết Bị Thật & Tiêu Thụ Năng Lượng (`5:55 - 6:40` | `45s` | **Cẩm**)
Trên thiết bị thật, độ trễ INT8 trung bình chỉ 20,4 µs ở Máy 2 và 51,8 µs ở Máy 1 (max 626 µs), tức 1-3% ngân sách 2 ms. RAM lõi AI đạt 5,6-6,5 MB (≤ 10 MB, trừ 2/59 test CI Linux chạm 10,55-10,68 MB).
Ở tải 78,1 gói/s, CPU đạt 2,35% theo 1 luồng (0,20% toàn máy) và RSS Python 86,3 MB. Hàng đợi chịu tải 7.329 gói/s mà RAM chỉ tăng 0,08 MB. Xả pin 4 lượt 44 phút trên Máy 1 chỉ tăng 94,2-387,6 mW (+1,2%..+4,7%).

### SLIDE 11 | 4.3 Triển Khai Thực Địa: Luồng Vận Hành Qua Wi-Fi (`6:40 - 7:20` | `40s` | **Cẩm**)
Slide 11 minh họa chuỗi 4 trạng thái thực tế trên macOS qua Wi-Fi vào `en0`: từ radar xanh `NETWORK SECURE` (01), sang radar cam `MONITORING FLOWS` (02), bật radar đỏ `INTRUSION ALERT!` kèm nút `Block IP Now` được giữ 30 giây (09), đến trạng thái `IP Isolated (Blocked)` (11).
Trong phép thử `nmap` thật (`RTT` router 4,14 ms), hệ thống bắt 137 luồng PortScan (44-47 luồng/đợt), phát 10 cảnh báo đúng IP và `--live-firewall` cô lập trọn 24/24 cổng sang `filtered`.
> **[Chuyển lượt `11 -> 12`]:** Mời Thanh trình bày phần Video Demo thực nghiệm.

### SLIDE 12 | 4.4 Video Demo: Phát Hiện & Cô Lập Nmap Qua Wi-Fi (`7:20 - 8:50` | `90s` | **Thanh**)
Cảm ơn Cẩm. Video demo 1080p quay trực tiếp qua Wi-Fi giữa Windows 11 và MacBook Pro được gắn ngay tại liên kết trên slide; khi offline có sẵn lệnh dự phòng `--cli --simulate --mode int8`.
`[Thao tác: Mở Video Demo, chỉ góc phải màn hình macOS]` Bước 1 nền bình thường: MacBook chạy EdgeGuard trên `en0` với cờ `--live-firewall`, khay hệ thống hiện radar xanh `NETWORK SECURE`.
`[Thao tác: Chỉ sang terminal Windows 11 khi nmap chạy]` Bước 2 tấn công Wi-Fi: Từ Windows 11, lệnh `nmap -sT` quét 24 cổng sang MacBook. Ngay khi gom đủ 3 luồng ngắn trong 3 giây, popup macOS bật đỏ `INTRUSION ALERT!` cùng nút `Block IP Now`.
`[Thao tác: Theo dõi bấm Block IP Now và đối chiếu 2 ảnh]` Bước 3 cô lập IP: Sau khi nhấn `Block IP Now`, hệ thống gắn route blackhole. Như ảnh trái, terminal Windows 11 ghi nhận toàn bộ 24/24 cổng chuyển `filtered` sau 12,75 giây. Ảnh phải tại thẻ `Blocked IPs` lúc 16:23:52 ngày 04/12/2026 xác nhận IP `192.168.1.136` (`PortScan (3 ports)`) đã ở trạng thái `Blocked` (`Active blocks: 1 | Total history: 11`), sẵn sàng `Unblock`.
> **[Chuyển lượt `12 -> 13`]:** Mời Cẩm tổng kết đồ án.

### SLIDE 13 | 5. Tổng Kết Nghiệm Thu & Hướng Phát Triển (`8:50 - 9:30` | `40s` | **Cẩm**)
Cảm ơn Thanh. Nhóm hoàn thành các mục tiêu lõi: Holdout 98,50%, nén INT8 3,86x (ΔF1 0,02 điểm %), trễ 20-52 µs, RAM lõi 5,6-6,5 MB, cảnh báo ≤ 0,065 s (`RTT ≤ 5 ms`), chặn 24/24 cổng và tăng pin +1,2%..+4,7%.
Nhóm ghi nhận 3 hạn chế: lớp Python làm CPU 1 luồng đạt 2,35% và RSS 86,3 MB; INT8 động chậm hơn FP32; và sót cổng đóng khi `RTT ≥ 6 ms`. Hướng tới, nhóm đề xuất chuyển sang C++/Rust và Static INT8/NPU để đưa RSS dưới 10 MB, thu mẫu Wi-Fi thật và mở rộng quét Null/FIN/UDP.

### SLIDE 14 | Tài Liệu Tham Khảo (Chuẩn IEEE) (`9:30 - 9:45` | `15s` | **Cẩm**)
Slide 14 tổng hợp 13 tài liệu tham khảo chuẩn IEEE gồm CIC-IDS2017, 3 công trình NIDS đối chiếu, chuẩn TCP RFC 9293, tài liệu Nmap, lượng tử hóa và các thư viện thực nghiệm.

### SLIDE 15 | Cảm Ơn & Hỏi Đáp (`9:45 - 10:00` | `15s` | **Cẩm & Thanh**)
- **Cẩm:** Phần trình bày của Nhóm 6 kết thúc tại đây; link GitHub và Video Demo đã gắn trên slide.
- **Thanh:** Cảm ơn Thầy Phan Đình Duy và các bạn đã lắng nghe, mời đặt câu hỏi ạ.

---

## Phần 5: Gợi ý nhanh Slide Phụ Lục `16 - 18` (Backup Cues)

- **Slide 16 - Phụ lục A (15 đặc trưng & Feature Ablation):** Bảng 5-Fold CV (`Full-78D`, `Edge-15D`, `Edge-13D-noFlags`, `Minimal-4D`) và Stress Test cờ TCP: `1D-CNN 15-D` (`8.626` params) tụt F1 từ `0,9876 -> 0,9263` khi gặp `nmap -sS`, còn `13-D` (`7.602` params) giữ bất biến `F1 = 0,9851` (Recall `0,99`) và tiết kiệm `1.328 MACs` cho mỗi đặc trưng loại bỏ.
- **Slide 17 - Phụ lục B (Giới hạn RTT, Tăng cường 5 seed & McNemar):** Đồ thị `P(PortScan)` suy giảm khi `RTT ≥ 6 ms` (ngưỡng `0,70`) và bảng 3 cấu hình × 5 seed (`Gốc k=0` `4/0/0/0/0/0`, `Nhẹ k=1` `4/4/4/4/4/3`, `Mạnh k=3` `4/4/4/4/4/4`). Nhóm giữ mô hình gốc vì bản tăng cường đẩy FPR lên `1,77%`; kiểm định McNemar trên `108.611` luồng chứng minh `1D-CNN` vượt Cây quyết định (`3.224` vs `614`, `p ≈ 0`) và INT8 tương đương thống kê với FP32 (`24` vs `16`, `p = 0,268`).
- **Slide 18 - Phụ lục C (Đo xả pin thực nghiệm & Kiểm định 7 tầng):** Bảng đo `root/wmi:BatteryStatus` mỗi `10 s` qua 4 lượt `44 phút` rút sạc trên Máy 1 (`+94,2` / `+206,8` / `+387,6 mW`, tức `+1,21%` đến `+4,67%` trên nền `~8 W`), kèm kết quả `273` mục pytest (`270` đạt, `2` skip, `1` xfail RTT `10 ms`) và `7/7` tầng `verify_final.py`.
