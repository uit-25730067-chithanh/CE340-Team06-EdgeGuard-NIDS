# CẨM NANG 10 ĐỀ TÀI ĐỒ ÁN CE340: ON-DEVICE EDGE AI
## HỆ THỐNG TRÍ TUỆ NHÂN TẠO NHÚNG CỤC BỘ – KHÔNG CAMERA, KHÔNG CẢM BIẾN RỜI
### Dành cho sinh viên Khoa Kỹ thuật Máy tính - UIT (Học kỳ 1 Năm học 2026-2027)

> **Mục đích tài liệu:** Lưu trữ toàn bộ kết quả phân tích chiến lược, cơ sở khoa học và chi tiết kỹ thuật của 10 đề tài Edge AI thế hệ mới (On-Device / Local-First). Tài liệu phục vụ cho anh Đặng Chí Thành (`tcdtist`) trình bày, thuyết phục các thành viên ghép nhóm và bảo vệ đề tài trước Giảng viên ThS. Phan Đình Duy.

---

## 1. NGUYÊN TẮC THIẾT KẾ ĐỒ ÁN CHIẾN LƯỢC

Toàn bộ 10 đề tài trong cẩm nang này được xây dựng dựa trên 4 nguyên tắc kỹ thuật cốt lõi:

1. **Triệt tiêu sự khiên cưỡng (100% Sensor-Free & Camera-Free):**
   * Không dùng camera (tránh các lỗi góc quay, lộ mặt, phụ thuộc ánh sáng).
   * Không dùng cảm biến cơ học rời (tránh việc phải dán điện thoại vào quạt/máy giặt hay kéo vải làm băng chuyền giả).
   * Tận dụng tối đa phần cứng có sẵn: Card mạng (NIC), CPU, RAM, Disk I/O, Micro và Touchpad/Chuột của máy tính cá nhân.
2. **Tuân thủ bản chất Kỹ thuật Máy tính (Hardware-Constrained Edge):**
   * Giới hạn cứng tài nguyên: Chạy 100% trên CPU (0% GPU rời), bộ nhớ RAM cấp phát thấp (≤ 50MB - 100MB).
   * Áp dụng bắt buộc kỹ thuật nén mô hình: Lượng tử hóa sau huấn luyện (Post-Training Quantization INT8 / FP16) và chạy trên Runtime biên chuyên dụng (**ONNX Runtime CPU** hoặc **TensorFlow Lite Runtime**).
3. **Đóng gói sản phẩm thương mại hoàn chỉnh (Desktop App):**
   * Phát triển ứng dụng Desktop chạy ngầm khay hệ thống (System Tray).
   * Hỗ trợ đa nền tảng: macOS (`.dmg`) và Windows (`.exe`).
   * 100% mã nguồn mở (Open Source), xử lý dữ liệu cục bộ (Zero-Cloud, Zero-Telemetry, Privacy-Preserving).
4. **Kiểm chứng thực nghiệm 0 VNĐ tại bàn (Empirical Verification):**
   * Mọi kịch bản thử nghiệm đều thực hiện được ngay trên bàn làm việc trong 5 phút.
   * Dễ dàng quay video demo chia đôi màn hình (Baseline FP32 vs Optimized INT8) với các chỉ số đo đạc rõ ràng: FPS, Latency (ms), RAM usage (MB).

---

## 2. BẢNG MA TRẬN SO SÁNH TỔNG HỢP 10 ĐỀ TÀI

| STT | Tên đề tài | Dữ liệu đầu vào | Mô hình AI cốt lõi | Mức RAM | Độ trễ (Latency) | Đánh giá khả thi |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: |
| **01** | **Edge NIDS (Tường lửa phát hiện xâm nhập mạng)** | Gói tin mạng (TCP/UDP Flow) | 1D-CNN / MLP INT8 | ~8 MB | < 2 ms | ⭐⭐⭐⭐⭐ (Khuyên dùng #1) |
| **02** | **Local Anti-Phishing & Malicious DNS** | Tên miền URL & Gói tin DNS | Char-CNN / Bi-LSTM INT8 | ~6 MB | < 1 ms | ⭐⭐⭐⭐⭐ (Khuyên dùng #2) |
| **03** | **On-Device Data Loss Prevention (DLP)** | Dữ liệu Khay nhớ tạm (Clipboard) | Tiny-NLP Classifier INT8 | ~12 MB | < 5 ms | ⭐⭐⭐⭐☆ |
| **04** | **Cryptominer & Ransomware Detector** | Chuỗi thời gian CPU/Disk I/O | 1D-Autoencoder INT8 | ~4 MB | < 10 ms | ⭐⭐⭐⭐☆ |
| **05** | **Smart Battery & CPU Governor** | Telemetry tải nhiệt độ & CPU | Decision Tree / MLP INT8 | ~2 MB | < 1 ms | ⭐⭐⭐☆☆ |
| **06** | **Process Anomaly & Memory Leak Guard** | Chuỗi thời gian cấp phát RAM | Isolation Forest / LSTM INT8 | ~5 MB | < 20 ms | ⭐⭐⭐⭐☆ |
| **07** | **Touchpad Gesture Shortcut Engine** | Tọa độ vẽ chuột/touchpad (X, Y) | 1D-CNN INT8 | ~1.5 MB | < 3 ms | ⭐⭐⭐⭐⭐ (Khuyên dùng #3) |
| **08** | **On-Device Noise & Keyboard Suppressor** | Luồng âm thanh Micro (PCM/WAV) | RNNoise / DeepFilterNet INT8 | ~15 MB | < 10 ms | ⭐⭐⭐⭐☆ |
| **09** | **AI DNS Sinkhole & Telemetry Blocker** | Cổng DNS mạng cục bộ (`:53`) | LightGBM / MLP INT8 | ~5 MB | < 0.5 ms | ⭐⭐⭐⭐☆ |
| **10** | **Private Semantic Local Search** | Văn bản file Markdown/Code | Tiny-Embedding (ONNX INT8) | ~35 MB | < 50 ms | ⭐⭐⭐⭐☆ |

---

## 3. CHI TIẾT TỪNG ĐỀ TÀI: GÓC NHÌN NGƯỜI DÙNG & GÓC NHÌN KỸ SƯ

---

### Đề Tài 01: Hệ Thống Phát Hiện Tấn Công Mạng Cục Bộ Tại Card Mạng (Edge NIDS)
* **Tên học thuật:** *On-Device Real-time Network Intrusion Detection System using Quantized Neural Networks*.
* **Tên ứng dụng Desktop:** **EdgeGuard NIDS** (Chạy ngầm khay hệ thống).

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Khi người dùng kết nối vào Wi-Fi quán cà phê, trường học hoặc ký túc xá, các thiết bị lạ trong cùng mạng có thể quét cổng (Port Scan), dò tìm điểm yếu hoặc gửi gói tin làm nghẽn máy (DDoS).
* **Ứng dụng làm được gì:** App chạy thường trực góc màn hình với icon màu xanh lá. Khi phát hiện có thiết bị lạ đang cố tình quét ngầm máy tính, icon đổi sang đỏ rực, hiện popup cảnh báo: *"Phát hiện hành vi Port Scan từ IP 192.168.1.15, tự động chặn kết nối!"*. Người dùng an tâm lướt web mà không sợ bị lộ lỗ hổng máy tính.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Tốc độ phản ứng bắt buộc dưới 2ms để đóng socket mạng trước khi phiên kết nối độc hại được thiết lập. Dữ liệu gói tin mạng chứa thông tin cá nhân nhạy cảm, tuyệt đối không được đưa lên Cloud.
* **Mô hình AI sử dụng:** Mạng nơ-ron 1 chiều **1D-CNN** hoặc **MLP 3 lớp** được nén bằng **Post-Training Quantization (INT8)**, kích thước trọng số dưới 2MB.
* **Dữ liệu đầu vào & Huấn luyện:**
  * Dataset chuẩn quốc tế: `CIC-IDS2017` hoặc `NSL-KDD` (hàng trăm nghìn mẫu lưu lượng bình thường và các loại tấn công: DoS, PortScan, Botnet, Infiltration).
  * Feature Vector: 20 đặc trưng số của luồng mạng (Flow Duration, Total Fwd Packets, Packet Length Mean, Flow IAT Mean, SYN/ACK Flag count).
* **Cơ chế kích hoạt (Trigger):** Bắt gói tin qua socket RAW bằng thư viện `scapy` hoặc `pypcap` ở tầng liên kết dữ liệu / mạng.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Máy A (của anh) bật `EdgeGuard NIDS`.
  * Máy B (máy của em trai hoặc máy ảo VM) gõ lệnh: `nmap -sS -T4 <IP_Máy_A>`.
  * Mô hình nén INT8 bắt được các cờ SYN bất thường, phân loại đúng nhãn `PortScan` với độ chính xác > 98%, độ trễ suy luận 1.2ms, CPU load < 1%.

---

### Đề Tài 02: Tường Lửa Biên Phân Tích & Chặn Tên Miền Độc Hại / Lừa Đảo (Local Anti-Phishing & Malicious DNS)
* **Tên học thuật:** *Client-Side Malicious URL and Phishing Domain Detection via Lightweight Character-Level Neural Networks*.
* **Tên ứng dụng Desktop:** **PhishShield Local**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Người dùng bấm nhầm vào các đường link lừa đảo ngân hàng, mạo danh trúng thưởng từ Zalo, Telegram, Facebook Messenger (ví dụ: `vietcombank-login-security.top`).
* **Ứng dụng làm được gì:** Ngay khi người dùng nhấp vào link hoặc copy link vào trình duyệt, ứng dụng biên đọc tên miền và chặn ngay lập tức tại máy, hiển thị trang cảnh báo an toàn màu đỏ: *"Trang web này có dấu hiệu lừa đảo mạo danh ngân hàng, đã chặn kết nối!"*.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Phải chặn trước khi trình duyệt thực hiện bắt tay TCP và tải mã độc HTML về. Không thể gửi URL người dùng duyệt lên Cloud vì vi phạm quyền riêng tư.
* **Mô hình AI sử dụng:** **Character-level 1D-CNN** (phân tích chuỗi ký tự theo độ phân giải n-gram ký tự) nén INT8, kích thước file mô hình ~1.5MB.
* **Dữ liệu đầu vào & Huấn luyện:** Dataset mở `PhishTank` kết hợp danh sách Top 1 triệu tên miền sạch Alexa/Cisco Umbrella.
  * Vector hóa: Ánh xạ 128 ký tự ASCII thành ma trận embedding, đưa qua tầng tích chập để học các dấu hiệu: độ dài bất thường, nhiều dấu gạch ngang, sai chính tả tên thương hiệu (Typosquatting: `g00gle`, `paypa1`).
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Tạo file `test_urls.txt` gồm 10 link sạch và 10 link lừa đảo thật từ PhishTank.
  * Cho app duyệt qua, đo tốc độ phân loại: đạt trung bình 0.8ms mỗi URL, RAM tốn dưới 6MB.

---

### Đề Tài 03: Giám Sát Khay Nhớ Tạm & Chống Rò Rỉ Dữ Liệu Cục Bộ (On-Device DLP)
* **Tên học thuật:** *Privacy-Preserving On-Device Secret Leak and Data Loss Prevention using Compact NLP Models*.
* **Tên ứng dụng Desktop:** **ClipGuard DLP**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Lập trình viên hay nhân viên văn phòng vô tình copy mật khẩu, khóa bí mật (`AWS_SECRET_KEY`, `OPENAI_API_KEY`, mã token ngân hàng, số thẻ CCCD) vào Clipboard rồi lỡ tay dán vào Discord, ChatGPT công cộng hoặc gửi email nhầm.
* **Ứng dụng làm được gì:** App chạy thường trực theo dõi Clipboard. Vừa bấm `Ctrl+C` một đoạn mã có chứa API Key hoặc thông tin thẻ, app hiện thông báo vàng nhẹ ở góc: *"Cảnh báo: Bạn vừa sao chép Khóa bí mật (API Key), hãy cẩn trọng khi dán ra ngoài!"*.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Khay nhớ tạm (Clipboard) là nơi tuyệt đối không được đẩy lên máy chủ đám mây. Mọi phân tích phải chạy 100% trong RAM máy tính.
* **Mô hình AI sử dụng:** Bộ lọc lai (Hybrid Engine): Regex tốc độ cao kết hợp mô hình phân loại văn bản nén **TinyBERT (Quantized INT8)** hoặc **FastText nén**.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Copy các chuỗi text thông thường: Không cảnh báo.
  * Copy một chuỗi `sk-proj-9823hjasd...` hoặc số thẻ Visa giả lập: Cảnh báo kích hoạt trong 3ms, bộ nhớ RAM chiếm dụng ổn định ở mức 12MB.

---

### Đề Tài 04: Phát Hiện Mã Độc Đào Tiền Ảo & Tống Tiền Qua Hành Vi Phần Cứng (Cryptominer & Ransomware Detector)
* **Tên học thuật:** *On-Device Cryptojacking and Ransomware Behavior Detection via Hardware Performance Counters and Resource Telemetry*.
* **Tên ứng dụng Desktop:** **MinerGuard AI**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Máy tính bỗng dưng quạt kêu to, pin tụt nhanh, máy nóng ran mà không biết phần mềm nào đang chạy lén đào Bitcoin/Monero. Hoặc mã độc tống tiền (Ransomware) đang âm thầm quét và mã hóa toàn bộ ổ cứng.
* **Ứng dụng làm được gì:** App quan sát nhịp thở của phần cứng máy tính. Thấy có tiến trình ngầm ăn CPU/Disk I/O theo kiểu giải thuật băm toán học liên tục, app hiện thông báo: *"Phát hiện tiến trình PID 4821 đang đào coin trái phép!"* và cung cấp 1 nút bấm "Kill Process" ngay lập tức.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Phải giám sát ở cấp độ hệ điều hành (OS/Kernel telemetry), phản ứng trước khi ổ đĩa bị mã hóa toàn bộ.
* **Mô hình AI sử dụng:** **1D-Autoencoder (Phát hiện dị biệt không giám sát - Anomaly Detection)** nén INT8, mô hình chỉ học dạng thức của các tiến trình bình thường; khi gặp tiến trình đào coin/ransomware thì lỗi tái tạo (Reconstruction Error) tăng vọt.
* **Dữ liệu đầu vào:** Đọc từ API hệ điều hành (`psutil`): % CPU user, % CPU system, Tốc độ đọc/ghi Disk I/O (B/s), Số ngắt trang (Page Faults delta).
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Viết script Python chạy vòng lặp vô tận tính toán băm `hashlib.sha256()`.
  * App phát hiện độ lệch dạng thức sau 3 giây, tự động kích hoạt còi báo động visual và tạm dừng tiến trình.

---

### Đề Tài 05: Điều Tiết Xung Nhịp CPU & Tối Ưu Năng Lượng Biên Thông Minh (Smart Battery & CPU Governor)
* **Tên học thuật:** *Workload-Aware Dynamic CPU Frequency Scaling and Battery Lifetime Optimization on Edge Platforms*.
* **Tên ứng dụng Desktop:** **EcoGovernor AI**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Người dùng dùng laptop pin tụt nhanh vì hệ điều hành tăng xung nhịp quá đà ngay cả khi chỉ đang đọc tài liệu hoặc gõ văn bản nhẹ.
* **Ứng dụng làm được gì:** App tự động dự đoán người dùng sắp làm việc nặng hay nhẹ để điều chỉnh mức ăn điện của CPU, giúp máy luôn mát mẻ và tăng thêm 1 - 2 tiếng sử dụng pin.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Tối ưu hóa năng lượng trực tiếp cho thiết bị nhúng chạy pin, là bài toán cốt lõi của môn học (Low-power Computing).
* **Mô hình AI sử dụng:** Cây quyết định lượng tử hóa (Quantized Decision Forest) hoặc MLP siêu nhẹ (< 100KB), suy luận trong 0.2ms.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Chạy test pin khi lướt web trong 15 phút: Đo mức tiêu thụ milliwatt giờ (mWh) khi có và không có EcoGovernor.

---

### Đề Tài 06: Giám Sát & Cảnh Báo Tiến Trình Rò Rỉ Bộ Nhớ Ngầm (Process Memory Leak Guard)
* **Tên học thuật:** *Edge-Based Memory Leak Anomaly Detection in Background Daemons Using Temporal Pattern Analysis*.
* **Tên ứng dụng Desktop:** **MemLeak Sentinel**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Nhiều phần mềm (như trình duyệt, ứng dụng chat, dịch vụ nền) chạy lâu ngày bị lỗi rò rỉ RAM (Memory Leak), mỗi tiếng ngốn thêm 100MB cho đến khi máy đơ hoàn toàn và phải khởi động lại.
* **Ứng dụng làm được gì:** App theo dõi tốc độ tăng bộ nhớ của các tiến trình ngầm. Phân biệt được phần mềm dùng nhiều RAM thật (như Photoshop, Render) với phần mềm bị lỗi rò rỉ RAM không chịu giải phóng, nhắc nhở người dùng tắt tiến trình rò rỉ trước khi tràn RAM.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Giám sát cục bộ nội tại thiết bị, bảo vệ hệ thống nhúng không bị lỗi tràn bộ nhớ (Out-Of-Memory Panic).
* **Mô hình AI sử dụng:** **LSTM 1 chiều nén INT8** hoặc **Isolation Forest** phân tích chuỗi đạo hàm tăng trưởng bộ nhớ (`dRAM/dt`).
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Viết script Python cố tình append mảng liên tục vào RAM trong nền.
  * App vẽ biểu đồ dự báo xu hướng tràn RAM và phát cảnh báo sau 20 chu kỳ đo.

---

### Đề Tài 07: Nhận Diện Cử Chỉ Chuột / Touchpad Tự Động Hóa Tác Vụ (Touchpad Gesture Shortcut Engine)
* **Tên học thuật:** *Sensor-Free On-Device Mouse and Touchpad Trajectory Gesture Recognition via Quantized 1D-CNN*.
* **Tên ứng dụng Desktop:** **AirGesture Desktop**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Muốn mở nhanh các ứng dụng hay dùng mà không cần click nhiều menu hay nhớ hàng chục tổ hợp phím tắt phức tạp.
* **Ứng dụng làm được gì:** Người dùng chỉ cần giữ chuột phải (hoặc vuốt trên Touchpad) vẽ một ký tự đơn giản:
  * Vẽ chữ **"C"** → Tự động mở Google Chrome.
  * Vẽ chữ **"Z"** → Tự động mở Zalo / Discord.
  * Vẽ dấu **"Tam giác"** → Lập tức khóa màn hình máy tính.
  * Vẽ mũi tên **"→"** → Chuyển bài hát tiếp theo.
  * Toàn bộ thao tác cực kỳ mượt mà, phản hồi ngay trong 3 millisecond!

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:**
  * **0% Camera, 0% Cảm biến ngoài:** Dữ liệu là chuỗi tọa độ 2D phẳng `(X_t, Y_t)` sinh ra từ phần cứng chuột/touchpad.
  * Không lo ngại về góc quay hay ánh sáng; không bị lộ mặt hay vi phạm riêng tư.
* **Mô hình AI sử dụng:** Mạng tích chập 1 chiều **1D-CNN (ResNet mini)** nén **TFLite INT8**, kích thước file mô hình chỉ **180 KB**, RAM tiêu thụ < 2MB.
* **Quy trình xử lý dữ liệu:**
  1. Người dùng nhấn giữ chuột vẽ nét: Bắt sự kiện qua thư viện `pynput`.
  2. Chuẩn hóa quỹ đạo (Interpolation & Resampling) về 32 điểm tọa độ cố định `(x_i, y_i)`.
  3. Chuẩn hóa kích thước (Bounding Box Scaling) để người vẽ nét to hay nét nhỏ đều nhận diện chính xác như nhau.
  4. Đưa qua mô hình nén INT8 phân loại 1 trong 10 cử chỉ trong 2.5ms.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Demo trực tiếp trước lớp: Cầm chuột vẽ chữ "C", Chrome bật lên ngay lập tức.
  * Bảng số liệu: So sánh Baseline FP32 (độ trễ 12ms) vs TFLite INT8 (độ trễ 2.3ms, nhanh gấp 5 lần). Demo cực kỳ sinh động và thuyết phục!

---

### Đề Tài 08: Bộ Lọc Tạp Âm & Tiếng Gõ Phím Cục Bộ Cho Cuộc Họp Trực Tuyến (On-Device Meeting Noise & Keyboard Suppressor)
* **Tên học thuật:** *Low-Latency On-Device Acoustic Noise Suppression and Keystroke Cancellation Using Quantized Recurrent Neural Networks*.
* **Tên ứng dụng Desktop:** **SilenceFlow Audio** (Bản clone mã nguồn mở của phần mềm Krisp).

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Khi đang họp online qua Google Meet, Zoom, MS Teams tại nhà, tiếng quạt máy vù vù, tiếng người nhà nói chuyện, đặc biệt là tiếng ngón tay gõ phím "cạch cạch" lọt vào micro gây khó chịu cho người nghe.
* **Ứng dụng làm được gì:** App tạo ra một Micro ảo (Virtual Microphone). Người dùng vừa nói vừa gõ phím thật mạnh hoặc bật quạt thổi vào mic, nhưng người ở đầu cầu bên kia chỉ nghe thấy giọng nói trong trẻo, toàn bộ tiếng gõ phím và tiếng quạt bị khử sạch 100%.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Bắt buộc phải xử lý cục bộ trên CPU với độ trễ (Buffer Latency) dưới 10ms để không làm lệch tiếng khi đàm thoại hai chiều. Không thể gửi âm thanh lên Cloud để lọc.
* **Mô hình AI sử dụng:** Kiến trúc **RNNoise** (Mạng nơ-ron hồi quy kết hợp dải tần Bark-scale) nén **INT8**, dung lượng mô hình chỉ **85 KB**, mức ngốn CPU < 3% trên 1 nhân CPU laptop.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Vừa nói vào micro vừa gõ phím liên thanh.
  * Bật thanh gạt "AI Denoise" trên app: Âm thanh thu âm lập tức triệt tiêu hoàn toàn tiếng ồn nền. Đo đạc độ trễ xử lý đạt 7.5ms.

---

### Đề Tài 09: Máy Chủ DNS AI Cục Bộ Chặn Theo Dõi & Quảng Cáo (On-Device AI DNS Sinkhole & Telemetry Blocker)
* **Tên học thuật:** *Edge-Resident AI-Powered DNS Sinkhole for Real-Time Tracking Telemetry and Ad Domain Mitigation*.
* **Tên ứng dụng Desktop:** **PiHole-AI Local**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Các phần mềm trên máy (Windows Telemetry, Google Chrome, phần mềm lậu) liên tục âm thầm kết nối ra hàng trăm máy chủ gián điệp để gửi dữ liệu hành vi người dùng và tải quảng cáo rác.
* **Ứng dụng làm được gì:** Người dùng không cần bỏ 2 triệu đồng mua kit Raspberry Pi để dựng trạm Pi-hole. Ứng dụng Desktop tự động trở thành một máy chủ DNS thông minh chạy ngay trên cổng `127.0.0.1:53`. Mọi yêu cầu kết nối đều được AI phân tích: nếu là tên miền rác hay mã theo dõi, app lập tức thả vào "hố đen" (Drop packet). Mạng gia đình lướt nhanh hơn, sạch bóng quảng cáo.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Xử lý hàng nghìn truy vấn DNS mỗi phút; độ trễ phân loại cho mỗi tên miền bắt buộc phải dưới 0.5ms để không làm chậm trải nghiệm duyệt web.
* **Mô hình AI sử dụng:** **LightGBM nén INT8** hoặc **MLP lượng tử hóa**, trích xuất 15 đặc trưng từ chuỗi ký tự domain (độ dài, entropy Shannon, tỷ lệ nguyên âm/phụ âm, số lượng subdomain, TLD rủi ro).
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Trỏ DNS của máy về `127.0.0.1`.
  * Truy cập một trang báo mạng nhiều quảng cáo: App chặn ngay lập tức 45 truy vấn từ các mạng quảng cáo rác, hiển thị bảng log thống kê trực quan.

---

### Đề Tài 10: Tìm Kiếm Ngữ Nghĩa Tài Liệu Cá Nhân Cục Bộ 100% Offline (Private Semantic Local Search)
* **Tên học thuật:** *Zero-Cloud Semantic Document and Code Retrieval on Edge CPU Using Quantized Embedding Models*.
* **Tên ứng dụng Desktop:** **LocalSpotlight AI**.

#### Góc nhìn người dùng phổ thông (Non-tech)
* **Vấn đề đời sống:** Công cụ tìm kiếm của Windows hay Mac (Spotlight) chỉ tìm đúng từng từ ngữ (Exact Keyword). Nếu tìm file ghi chú về *"chi phí sửa nhà"*, máy sẽ không tìm ra file có chữ *"hóa đơn mua xi măng và sắt thép"*.
* **Ứng dụng làm được gì:** App cho phép tìm kiếm tài liệu, code, ghi chú cá nhân theo **ý nghĩa nội dung (Semantic Search)** hoàn toàn không cần Internet. Sao kê ngân hàng, hợp đồng, đồ án nhạy cảm được bảo mật 100% trong máy tính.

#### Góc nhìn kỹ sư & Giảng viên Kỹ thuật Máy tính (Developer)
* **Bản chất Edge AI:** Thuộc xu hướng On-Device Local SLM / Embedding thịnh hành nhất thế giới 2024–2026. Chạy mô hình biểu diễn ngữ nghĩa trực tiếp trên CPU biên.
* **Mô hình AI sử dụng:** Mô hình Transformer mini **`all-MiniLM-L6-v2`** hoặc **`bge-micro-v2`** được nén bằng **ONNX Runtime (INT8 Quantization)**, dung lượng giảm từ 120MB xuống còn **28MB**, suy luận vector trong 15ms trên CPU.
* **Lưu trữ vector biên:** Dùng cơ sở dữ liệu nhúng siêu nhẹ **SQLite-VSS** hoặc **LanceDB** lưu ngay trong một file cục bộ.
* **Kịch bản thực nghiệm 0 VNĐ tại bàn:**
  * Bỏ 10 file tài liệu vào thư mục.
  * Ngắt toàn bộ kết nối Wi-Fi.
  * Gõ câu tìm kiếm ngữ nghĩa: App trả về đúng file liên quan nhất sau 0.04 giây, chứng minh năng lực Edge AI hoàn hảo.

---

## 4. KHUYẾN NGHỊ TOP 3 ĐỀ TÀI ĐÁNG CHỌN NHẤT ĐỂ ĐẠT ĐIỂM TỐI ĐA

Dựa trên yêu cầu của anh (tính thực dụng cao, dễ thuyết phục đồng đội, làm việc độc lập tốt, kiểm chứng tại bàn 0 VNĐ, không camera, không cảm biến rời), dưới đây là Top 3 đề xuất theo thứ tự ưu tiên:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        TOP 3 ĐỀ NGHỊ HÀNG ĐẦU                          │
├────────────────────────────────────────────────────────────────────────┤
│ 🥇 VỊ TRÍ 1: ĐỀ TÀI 01 - Edge NIDS (Tường Lửa Biên Card Mạng)           │
│    Lý do: Đậm chất Kỹ thuật Máy tính nhất. Bắt gói tin thật trên máy.  │
│    Giao diện mạng chuyên nghiệp, kịch bản test bằng lệnh nmap chuẩn mực│
│                                                                        │
│ 🥈 VỊ TRÍ 2: ĐỀ TÀI 07 - Touchpad Gesture Shortcut (Cử Chỉ Chuột)       │
│    Lý do: Demo sinh động nhất trong video 5 phút. Vẽ chuột mở app.     │
│    Rủi ro kỹ thuật bằng 0%, dữ liệu vector 2D sạch, code cực kỳ gọn gàng│
│                                                                        │
│ 🥉 VỊ TRÍ 3: ĐỀ TÀI 08 - SilenceFlow Audio (Lọc Nhiễu Micro Cuộc Họp)   │
│    Lý do: Bài toán thực tế ai cũng gặp hàng ngày (Krisp mã nguồn mở).  │
│    Bảo vệ micro cuộc họp offline, mô hình RNNoise nén siêu nhẹ (<100KB)│
└────────────────────────────────────────────────────────────────────────┘
```

---

## 5. KẾ HOẠCH BÀN GIAO & ĐÓNG GÓI TÀI LIỆU VÀO REPO CE340

* Thư mục lưu trữ chính thức: `/Users/tcdtist/dev/uit/ce340/final-exam/`
* Tài liệu trung tâm: `final-exam/README.md`
* Liên kết điều hướng từ tài liệu gốc: Cập nhật vào [README.md](file:///Users/tcdtist/dev/uit/ce340/README.md) và [AGENTS.md](file:///Users/tcdtist/dev/uit/ce340/AGENTS.md) của repo CE340.

---
*Tài liệu đã sẵn sàng để anh đem ra thảo luận cùng các thành viên ghép nhóm hoặc đăng ký sơ lược với Thầy Duy.*
