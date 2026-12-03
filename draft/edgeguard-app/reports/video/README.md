# Hướng Dẫn Kỹ Thuật Ghi Hình Video Demo 1080p 60fps Đồ Án EdgeGuard NIDS

Học phần: **Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)** - Khoa Kỹ thuật Máy tính, UIT  
Giảng viên hướng dẫn: **ThS. Phan Đình Duy**  
Nhóm sinh viên thực hiện: **Nhóm 06 (Team 06)**
* **Đặng Chí Thanh** - MSSV: `25730067`
* **Bùi Thị Mỷ Cẩm** - MSSV: `25730013`

---

## 1. Mục Đích & Tiêu Chuẩn Kỹ Thuật Ghi Hình

Tài liệu này đặc tả quy trình và thông số kỹ thuật phục vụ ghi hình Video Demo nghiệm thu đồ án **EdgeGuard NIDS** theo chuẩn xuất bản học thuật UIT:

* **Bản ghi hình thực tế hiện có:** [Video Demo Thực Nghiệm qua Wi-Fi (Google Drive - bản nháp chưa lồng tiếng)](https://drive.google.com/file/d/1O4w1TQYNCJuAosJLV7V3LoePHpZuE5OW/view), lưu liên kết tại [`demo/Link_video_demo.txt`](../../../../demo/Link_video_demo.txt) (quay trực tiếp Windows 11 chạy `nmap -sT -Pn` quét macOS `--live-firewall`, bấm `Block IP Now` và quản lý trên thẻ `Blocked IPs`).
* **Độ phân giải video:** 1080p Full HD (`1920x1080`), tốc độ khung hình 60 fps mượt mà, triệt tiêu giật lag trên màn hình Retina 2x.
* **Thời lượng video:** Khoảng 05 phút (300 giây, dao động trong khoảng 4:30 - 5:30 phút theo yêu cầu nghiệm thu).
* **Bố cục chia đôi màn hình (Split-Screen 50/50):**
  - **Nửa trái (960x1080):** Terminal Replay Engine thực thi kịch bản điều phối thời gian thực (`run_demo_recording_scenario.py`) và bộ sinh luồng mạng quán cafe (`simulate_cafe_traffic.py`).
  - **Nửa phải (960x1080):** Giao diện người dùng EdgeGuard NIDS trên thanh Menu Bar macOS (Icon trạng thái, Popup 340x460px bung nở hoa, và Cửa sổ Nhật ký Forensic Inspection).
* **Quy trình ghi hình (Single Take):** 01 người thực hiện quay toàn trình từ đầu đến cuối trong một lượt liên tục, vừa thuyết minh tự nhiên vừa nhấn Enter chuyển cảnh đồng bộ trên Terminal, không chia ca hay đổi phiên.
* **Âm thanh đối chứng:**
  - Kênh 1 (System Audio): Ghi lại tiếng chuông native `Ping` phát ra từ macOS khi hệ thống phát hiện tấn công rà quét dồn dập.
  - Kênh 2 (Voiceover Audio): Giọng đọc thuyết minh tự nhiên, rõ ràng, không lẫn tạp âm qua micro.

---

## 2. Cấu Hình Phần Mềm Ghi Hình (Recordly / OBS Studio)

### 2.1. Thiết lập Video Canvas & Encoder
1. **Base (Canvas) Resolution:** `1920x1080` (tỷ lệ 16:9).
2. **Output (Scaled) Resolution:** `1920x1080` (không nén hạ độ phân giải).
3. **Downscale Filter:** Lanczos (Sharpened scaling, 36 samples).
4. **Common FPS Values:** `60`.
5. **Video Bitrate:** 10,000 Kbps (CBR) với bộ mã hóa phần cứng Apple VT H264 Hardware Encoder.

### 2.2. Bố cục phân cảnh ghi hình (Scene Layout)
* **Khung hiển thị bên trái (Width 960px, Height 1080px):**
  - Ứng dụng Terminal (iTerm2 hoặc Warp) nền tối `#1E1E1E`, font JetBrains Mono 14pt.
  - Chạy script điều phối: `python3 draft/edgeguard-app/scripts/run_demo_recording_scenario.py --step-by-step --with-traffic`.
* **Khung hiển thị bên phải (Width 960px, Height 1080px):**
  - Góc trên: Khay hệ thống macOS với icon EdgeGuard NIDS hiển thị radar xung nhịp.
  - Vị trí trung tâm: Cửa sổ popup 340x460px bung nở hoa mượt mà khi nhận lệnh.
  - Nửa dưới: Cửa sổ Forensic Window hiển thị bảng đối chứng 15 đặc trưng luồng mạng.

---

## 3. Timeline Kỹ Thuật Ghi Hình 5 Phút (Quy Trình 1 Lượt Quay)

| Mốc Thời Gian | Phân Cảnh | Trạng Thái Hệ Thống | Lời Thoại Tự Nhiên | Thao Tác Kỹ Thuật (Terminal & GUI) |
| :--- | :--- | :---: | :--- | :--- |
| **0:00 - 0:45** | Cảnh 1: Khởi động bảo vệ quán Cafe | 🟢 `SECURE` (Xanh lá) | Giới thiệu bối cảnh an ninh mạng Wi-Fi công cộng, rủi ro quét cổng tại quán cafe; giới thiệu kiến trúc AI biên EdgeGuard NIDS. | Chạy ứng dụng EdgeGuard, hiển thị icon khay hệ thống, kích hoạt luồng HTTP/DNS quán cafe chân thực. |
| **0:45 - 1:30** | Cảnh 2: Thăm dò rà quét nhẹ đơn cổng | 🟡 `MONITORING` (Vàng cam) | Phân tích cơ chế Debounce: Khi kẻ tấn công gửi gói tin thăm dò đơn lẻ (1 cổng), hệ thống không báo động giả gây phiền toái. | Nhấn Enter trên kịch bản điều phối gửi `WARN:192.168.1.189`. Icon đổi sang màu Vàng cam, bảng Forensic ghi nhận luồng. |
| **1:30 - 2:30** | Cảnh 3: Tấn công dồn dập PortScan | 🔴 `ALERT` (Đỏ) | Thuyết minh đợt rà quét dồn dập vượt ngưỡng 3 luồng/cổng trong 3 giây (`nmap -sT -Pn`). Mô hình 1D-CNN INT8 đạt F1 holdout 0.9851, độ trễ suy luận 20 - 52 us (0.020 - 0.052 ms, đạt SLA < 2.0 ms). | Nhấn Enter gửi `ATTACK:192.168.1.189` hoặc quét `nmap -sT -Pn` từ máy khác. Icon đỏ rực, chuông Ping native vang lên, popup hiển thị nút `Block IP Now` (giữ 30s); bấm chặn kích hoạt `route add <ip> 127.0.0.1 -blackhole` (`FirewallBlocker`) và lưu vào thẻ `Blocked IPs`. |
| **2:30 - 3:15** | Cảnh 4: Phục hồi an toàn Clean Teardown | 🟢 `SECURE` (Xanh lá) | Giải thích quy trình gỡ bỏ lệnh chặn trên thẻ `Blocked IPs` (`Unblock` / `route delete <ip>`), khôi phục mạng an toàn, bảo vệ người dùng không bị gián đoạn kết nối. | Nhấn Enter gửi `RESET:192.168.1.189` hoặc bấm `Unblock` trong thẻ `Blocked IPs`. `FirewallBlocker` gỡ route blackhole, xóa cache rà quét, popup trở về `NETWORK SECURE`, icon về Xanh lá. |
| **3:15 - 4:15** | Cảnh 5: Đối chứng Benchmark định lượng | Trực quan hóa số liệu | Trình bày bảng so sánh FP32 vs INT8: File ONNX giảm 50.69% (từ 31.66 KB xuống 15.61 KB, nén 3.86x trọng số), độ trễ 20 - 52 us (20.37 us máy 2 / 51.76 us máy 1), Dynamic RAM delta 6.50 MB. | Mở tệp báo cáo `reports/empirical_benchmark_report.md` và slide đối chứng số liệu. |
| **4:15 - 5:00** | Cảnh 6: Kết luận & Định hướng | Tổng kết đề tài | Tóm tắt các đóng góp kỹ thuật, khả năng triển khai thực tế trên thiết bị biên; gửi lời cảm ơn ThS. Phan Đình Duy. | Dọn dẹp môi trường ghi hình sạch sẽ, kết thúc phiên quay. |

---

## 4. Hướng Dẫn Vận Hành Diễn Tập

### Bước 1: Khởi động ứng dụng EdgeGuard GUI
```bash
cd draft/edgeguard-app
./run_gui.sh
```

### Bước 2: Mở sẵn cửa sổ Nhật ký Forensic
Trên thanh Menu Bar, nhấp vào biểu tượng EdgeGuard -> Chọn **Khảo sát luồng mạng (Forensic Inspection)**.

### Bước 3: Khởi chạy kịch bản điều phối hoặc quét `nmap` thật qua Wi-Fi
- **Kịch bản phát lại điều phối từng bước:**
```bash
python3 draft/edgeguard-app/scripts/run_demo_recording_scenario.py --step-by-step --with-traffic
```
* **Khi thuyết minh về việc thăm dò (Cảnh 2):** Nhấn `[Enter]` để kích hoạt Cảnh 2.
* **Khi thuyết minh về đợt tấn công rà quét dồn dập (Cảnh 3):** Nhấn `[Enter]` để kích hoạt Cảnh 3.
* **Khi chuyển sang phần phục hồi hệ thống (Cảnh 4):** Nhấn `[Enter]` để chuyển sang Cảnh 4.

- **Kịch bản quét `nmap` thật qua Wi-Fi (PR #44, khuyến nghị cho video thực nghiệm):**
  - Chạy ứng dụng trên macOS với quyền root: `sudo python3 main.py --interface en0 --mode int8 --live-firewall`.
  - Từ máy Windows cùng mạng Wi-Fi, chạy `nmap -sT -Pn -p 22,80,443,8000-8020 <IP_macOS>`.
  - Trên popup `INTRUSION ALERT!`, bấm `Block IP Now` (`FirewallBlocker` chạy `route add <ip> 127.0.0.1 -blackhole`), mở thẻ `Blocked IPs` xác nhận trạng thái `Blocked` và thử `Unblock` khi phục hồi.

---

## 5. Quy Chuẩn An Toàn Dữ Liệu & Kiểm Tra Tệp Video (.gitignore Compliance)

* Tệp video ghi hình xuất xưởng (`EdgeGuard_Demo_1080p.mp4` dung lượng >50MB) phải được lưu trữ ngoài Git hoặc trong thư mục đã được cấu hình `.gitignore`.
* Tuyệt đối không commit tệp video thô vào kho mã nguồn GitHub để tránh làm phình to lịch sử Git của dự án.

### 5.1. Bảng lệnh kiểm tra nhanh an toàn trước khi commit/nộp bài
1. **Kiểm tra dung lượng tệp ghi hình:**
   ```bash
   ls -lh draft/edgeguard-app/reports/video/
   ```
2. **Xác thực quy tắc `.gitignore` đã loại trừ tệp video mp4/mov:**
   ```bash
   git status --ignored draft/edgeguard-app/reports/video/
   ```
   *(Tệp video phải nằm trong nhóm `Ignored files`, tuyệt đối không nằm trong `Untracked files`)*.
3. **Quét kiểm định tệp lớn toàn bộ kho lưu trữ (> 50MB):**
   ```bash
   find . -type f -size +50M -not -path "./.git/*"
   ```
   *(Kết quả mong đợi: 0 tệp trả về)*.
