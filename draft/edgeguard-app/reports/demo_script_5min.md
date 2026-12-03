# Kịch Bản Diễn Tập Quay Video Demo Hệ Thống EdgeGuard NIDS (~5 Phút)

Học phần: **Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)** - Khoa Kỹ thuật Máy tính, UIT  
Giảng viên hướng dẫn: **ThS. Phan Đình Duy**  
Nhóm sinh viên thực hiện: **Nhóm 06 (Team 06)**
* **Đặng Chí Thanh** - MSSV: `25730067`
* **Bùi Thị Mỷ Cẩm** - MSSV: `25730013`

---

## 1. Mục Đích & Tiêu Chuẩn Kỹ Thuật

* **Mục đích:** Kịch bản hướng dẫn diễn tập và ghi hình video demo sản phẩm EdgeGuard NIDS chạy thực tế trong một lượt quay duy nhất (single take), văn phong tự nhiên, súc tích và tập trung vào trải nghiệm người dùng cùng khả năng phản ứng tức thì của AI biên.
* **Thời lượng mục tiêu:** Khoảng 05 phút (300 giây).
* **Độ phân giải & Bố cục:** Full HD 1920x1080 (16:9), 60fps mượt mà, chia đôi màn hình 50/50:
  - Nửa trái (960x1080): Terminal chạy bộ điều phối kịch bản (`run_demo_recording_scenario.py`) và bộ sinh lưu lượng mạng Wi-Fi quán cafe (`simulate_cafe_traffic.py`).
  - Nửa phải (960x1080): Ứng dụng EdgeGuard NIDS trên Menu Bar macOS (Icon radar nhịp tim, Popup 340x460px bung nở hoa, và cửa sổ Forensic Log).
* **Phương thức ghi hình:** 01 người thực hiện quay toàn trình từ đầu đến cuối trong một lượt liên tục, thao tác phím Enter chuyển cảnh trên Terminal đồng bộ tự nhiên theo lời thoại, không đổi phiên hay cắt ghép phức tạp.
* **Âm thanh:**
  - Kênh 1: Âm thanh hệ thống ghi nhận chuông native `Ping` phát ra từ macOS khi có cảnh báo Alert.
  - Kênh 2: Giọng đọc thu âm trực tiếp rõ ràng, tự nhiên, không lẫn tạp âm.
* **Chế độ kiểm thử thực tế (Real Wi-Fi `nmap -sT -Pn`, sau PR #44):** Ngoài kịch bản phát lại (`run_demo_recording_scenario.py`), có thể quay/demo trực tiếp với máy tấn công chạy `nmap -sT -Pn -p 22,80,443,8000-8020 <IP_may_2>`, máy 2 chạy `sudo python3 main.py --interface en0 --mode int8 --live-firewall`, bấm `Block IP Now` trên Popup cảnh báo (giữ hiển thị 30s) để kích hoạt `route add <ip> 127.0.0.1 -blackhole` và kiểm tra thẻ `Blocked IPs` (`Unblock`). Bản quay thử thực tế chưa lồng tiếng: [Video Demo](https://aceteam-uit.vercel.app/l/u4a0B4) ([`demo/Link_video_demo.txt`](../../../demo/Link_video_demo.txt)).

---

## 2. Bố Cục Thao Tác 6 Phân Cảnh (~5 Phút)

```
[0:00 - 0:45] Phần 1: Bối cảnh Wi-Fi quán cafe & Khởi động bảo vệ (Secure)
      │
      ▼
[0:45 - 1:30] Phần 2: Kẻ tấn công thăm dò cổng đơn lẻ (Monitoring)
      │
      ▼
[1:30 - 2:30] Phần 3: Đợt quét cổng dồn dập & Phản ứng tự động (Alert & Block)
      │
      ▼
[2:30 - 3:15] Phần 4: Phục hồi an toàn & Tường lửa dỡ bỏ lệnh chặn (Clean Teardown)
      │
      ▼
[3:15 - 4:15] Phần 5: Đối chứng thực nghiệm mô hình (FP32 vs INT8 ONNX)
      │
      ▼
[4:15 - 5:00] Phần 6: Tóm tắt ưu thế Edge AI & Kết thúc
```

---

## 3. Lời Thoại & Hành Động Chi Tiết (0:00 - 5:00)

### Phần 1: Bối Cảnh Wi-Fi Quán Cafe & Khởi Động Bảo Vệ (0:00 - 0:45)

* **Vùng màn hình:** Toàn bộ màn hình 1920x1080 (Terminal bên trái và Menu Bar / Desktop bên phải).

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **0:00 - 0:45** (45s) | "Chào Thầy và các bạn đến với phần demo đồ án EdgeGuard NIDS của nhóm chúng em. Khi làm việc tại các không gian công cộng như quán cafe, máy tính thường xuyên kết nối vào các mạng Wi-Fi mở và dễ bị các thiết bị khác trong cùng mạng dòm ngó, quét cổng. EdgeGuard NIDS là giải pháp AI biên chạy hoàn toàn cục bộ trên máy để phát hiện và ngăn chặn các hành vi này mà không gửi dữ liệu lên đám mây. Màn hình demo được chia làm hai khu vực: bên trái là Terminal điều phối mô phỏng mạng, còn bên phải là ứng dụng EdgeGuard đang chạy với icon radar màu xanh lá an toàn trên khay hệ thống." | Khởi động ứng dụng EdgeGuard trên macOS. Chuột rê lên thanh Menu Bar chỉ vào icon chiếc khiên màu xanh lá (`SECURE`). Bên Terminal trái, chạy lệnh điều phối `python3 draft/edgeguard-app/scripts/run_demo_recording_scenario.py --step-by-step --with-traffic` để bắt đầu sinh lưu lượng web HTTP/DNS quán cafe. |

---

### Phần 2: Kẻ Tấn Công Thăm Dò Cổng Đơn Lẻ (0:45 - 1:30)

* **Vùng màn hình:** Nửa trái Terminal & Cửa sổ Forensic Inspection bên phải.

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **0:45 - 1:30** (45s) | "Bây giờ, giả sử có một máy lạ trong quán mang IP 192.168.1.189 bắt đầu thăm dò nhẹ một cổng dịch vụ trên máy của chúng ta. Nhờ cơ chế debounce lọc nhiễu, EdgeGuard nhận diện đây mới chỉ là một lượt probe đơn lẻ nên chưa vội phát chuông báo động giả làm gián đoạn công việc của người dùng. Thay vào đó, icon khay hệ thống chuyển sang màu vàng cam ở trạng thái Monitoring. Đồng thời, bảng Forensic ghi nhận luồng này vào danh sách theo dõi để chúng ta có thể kiểm tra chi tiết bất cứ lúc nào." | Nhấn `[Enter]` trên Terminal để chuyển sang Cảnh 2 (`WARN`). Chuột rê sang menu bar chỉ vào icon chuyển sang màu vàng cam (`MONITORING`), mở nhanh cửa sổ Forensic Inspection để người xem thấy dòng log luồng thăm dò vừa được ghi lại. |

---

### Phần 3: Đợt Quét Cổng Dồn Dập & Phản Ứng Tức Thì (1:30 - 2:30)

* **Vùng màn hình:** Nửa trái Terminal & Popup cảnh báo 340x460px bên phải.

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **1:30 - 2:30** (60s) | "Tiếp theo, kẻ tấn công bắt đầu leo thang, gửi liên tiếp các gói tin quét vào hàng loạt cổng trọng yếu như SSH 22, Web 80, 443 và 8000 - 8020 (`nmap -sT -Pn`). (Tiếng chuông native Ping phát ra) Ngay lập tức, mô hình 1D-CNN INT8 nhận diện đây là hành vi PortScan. Icon khay đổi sang màu đỏ Alert, popup tự động hiển thị IP nguồn, cổng bị quét và nút `Block IP Now` (giữ trong 30 giây). Khi nhấn `Block IP Now` ở chế độ `--live-firewall`, `FirewallBlocker` thực thi lệnh `route add <ip> 127.0.0.1 -blackhole` trên macOS để cô lập IP nguồn và ghi nhận vào thẻ `Blocked IPs`." | Nhấn `[Enter]` trên Terminal để kích hoạt Cảnh 3 (`ATTACK`), hoặc chạy `nmap -sT -Pn` từ máy khác trong mạng Wi-Fi. Chuông Ping native phát ra, icon đổi màu đỏ (`ALERT`), popup hiển thị cảnh báo và nút `Block IP Now`; bấm chặn và mở thẻ `Blocked IPs` trong Preferences để kiểm chứng IP ở trạng thái `Blocked`. |

---

### Phần 4: Phục Hồi An Toàn & Tường Lửa Dỡ Bỏ Lệnh Chặn (2:30 - 3:15)

* **Vùng màn hình:** Nửa trái Terminal & Popup đóng, Icon chuyển xanh bên phải.

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **2:30 - 3:15** (45s) | "Sau khi đợt tấn công chấm dứt hoặc khi người dùng xác nhận an toàn, ta có thể nhấn `Unblock` ngay trong thẻ `Blocked IPs` (hoặc kịch bản phát lại thực hiện `route delete <ip>`) để gỡ bỏ quy tắc blackhole, làm sạch bộ đệm và đưa EdgeGuard quay trở về trạng thái Secure với icon màu xanh lá ban đầu." | Nhấn `[Enter]` trên Terminal chuyển sang Cảnh 4 (`RESET`) hoặc bấm `Unblock` trong thẻ `Blocked IPs`. `FirewallBlocker` gỡ route blackhole cho IP bị chặn, xóa cache, popup trở về `NETWORK SECURE`, icon khay chuyển về màu xanh lá. |

---

### Phần 5: Đối Chứng Thực Nghiệm Mô Hình (FP32 vs INT8) (3:15 - 4:15)

* **Vùng màn hình:** Cửa sổ báo cáo đối chứng thực nghiệm (hoặc slide kết quả benchmark).

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **3:15 - 4:15** (60s) | "Để mô hình có thể chạy nhẹ nhàng trên thiết bị cá nhân, nhóm đã tối ưu hóa mạng 1D-CNN qua kỹ thuật lượng tử hóa INT8 động sau huấn luyện. Kết quả đo đạc thực nghiệm cho thấy trọng số giảm 3.86 lần và dung lượng tệp ONNX giảm từ 31.66 KB xuống chỉ còn 15.61 KB (tiết kiệm 50.69%). Độ trễ suy luận trung bình đạt 20.37 micro-giây/luồng trên MacBook Pro M1 Pro và 51.76 micro-giây/luồng trên laptop Windows (tức 20 - 52 us), trong khi RAM delta suy luận duy trì ở mức 6.50 MB, đáp ứng nghiêm ngặt SLA < 2.0 ms và <= 10.0 MB của môn học." | Mở bảng đối chứng `empirical_benchmark_report.md`, rê chuột lần lượt qua 4 chỉ số cốt lõi: Dung lượng tệp (15.61 KB), Độ trễ CPU INT8 (20 - 52 us / 0.020 - 0.052 ms), F1 Holdout (0.9851 / 99.97% đồng thuận FP32 trên 108,611 luồng) và Dynamic RAM Delta (6.50 MB). |

---

### Phần 6: Tóm Tắt Ưu Thế Edge AI & Kết Thúc (4:15 - 5:00)

* **Vùng màn hình:** Toàn bộ màn hình demo tổng quan.

| Thời gian | Lời thoại tự nhiên | Thao tác trên màn hình (Terminal & GUI) |
| :--- | :--- | :--- |
| **4:15 - 5:00** (45s) | "Qua phần demo vừa rồi, EdgeGuard NIDS đã chứng minh tính khả thi của việc đưa trí tuệ nhân tạo xuống thực thi trực tiếp tại biên: vừa bảo mật dữ liệu mạng nội bộ, vừa phản ứng tức thì với độ trễ dưới 1 mili-giây mà không phụ thuộc vào kết nối mạng hay máy chủ đám mây. Nhóm chúng em xin chân thành cảm ơn Thầy Phan Đình Duy đã tận tình hướng dẫn nhóm trong suốt học phần CE340. Phần demo của nhóm xin được kết thúc tại đây!" | Rê chuột tổng quan lại giao diện EdgeGuard NIDS và Terminal, dừng các tiến trình chạy nền sạch sẽ và kết thúc buổi ghi hình. |

---

## 4. Checklist Chuẩn Bị Cho Buổi Ghi Hình Thật

1. **Chuẩn bị môi trường phần mềm:**
   - Ứng dụng Terminal (iTerm2 hoặc Warp) đặt ở nửa trái màn hình (rộng 960px), font JetBrains Mono 14pt nền tối.
   - Ứng dụng EdgeGuard NIDS khởi động sẵn trên thanh Menu Bar; nếu quay chế độ chặn thật `--live-firewall` (dùng `route add <ip> 127.0.0.1 -blackhole` qua `FirewallBlocker`), chạy bằng `sudo` và kiểm tra sẵn quyền đọc `/dev/bpf*` trên macOS.
2. **Thiết lập phần mềm ghi hình (Recordly / OBS Studio):**
   - Độ phân giải khung hình 1920x1080 (16:9), tốc độ 60fps.
   - Bật hiển thị con trỏ chuột và kích hoạt tính năng thu âm cả âm thanh micro lẫn âm thanh hệ thống (System Audio).
3. **Thao tác diễn tập đồng bộ:**
   - Người quay vừa đọc lời thoại tự nhiên vừa nhấn `[Enter]` trên Terminal khi chuyển cảnh tương ứng.
   - Không cần dừng video giữa chừng hay chia ca, quay một mạch từ đầu đến cuối 5 phút để giữ nhịp tự nhiên nhất.
4. **Hậu kỳ & Nộp bài:**
   - Xuất video định dạng MP4 H.264, lưu trữ theo đúng quy tắc an toàn dữ liệu ngoài Git.
   - Đưa link video lưu trữ chính thức vào tài liệu nghiệm thu đề tài.
