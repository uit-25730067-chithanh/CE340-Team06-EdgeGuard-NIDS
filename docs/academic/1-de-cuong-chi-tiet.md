# ĐỀ CƯƠNG CHI TIẾT
## ĐỒ ÁN MÔN HỌC CE340 - TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG

| ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH<br>**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**<br>**KHOA KỸ THUẬT MÁY TÍNH** | **CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM**<br>**Độc Lập - Tự Do - Hạnh Phúc** |
| :--- | :--- |

---

### BẢNG THÔNG TIN CHUNG ĐỀ TÀI

| Mục thông tin | Nội dung chi tiết |
| :--- | :--- |
| **TÊN ĐỀ TÀI** | **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)** |
| **TÊN ĐỀ TÀI (Tiếng Anh)** | **EdgeGuard NIDS - Edge AI-Powered Local Network Intrusion Detection System at Network Interface Card (Wi-Fi Cafe Guard)** |
| **Cán bộ hướng dẫn** | **ThS. Phan Đình Duy** (Khoa Kỹ thuật Máy tính - UIT) |
| **Thời gian thực hiện** | Từ ngày **21/10/2026** đến ngày **08/12/2026** (nghiệm thu đợt 1 ngày **09/12/2026**) |
| **Sinh viên thực hiện** | 1. **Đặng Chí Thanh** - MSSV: `25730067` - Lớp: CE340.G12.LT.TTNT - Email: `25730067@ms.uit.edu.vn` (Trưởng nhóm - 50%)<br>2. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013` - Lớp: CE340.G12.LT.TTNT - Email: `25730013@ms.uit.edu.vn` (Thành viên - 50%) |

---

### NỘI DUNG ĐỀ TÀI

#### 1. Tổng quan đề tài (Literature Review)

##### 1.1. Bối cảnh thực tế và lý do chọn đề tài
Đề tài xuất phát trực tiếp từ thói quen sinh hoạt và học tập thực tế của sinh viên và người làm việc hiện nay. Với xu hướng làm việc linh hoạt và học tập từ xa (remote work, hybrid study), mọi người thường xuyên mang laptop hoặc MacBook ra các quán cà phê, thư viện hay không gian làm việc chung để làm việc. Tại các địa điểm này, người dùng thường kết nối vào các mạng Wi-Fi công cộng mở (không có mật khẩu hoặc dùng chung mật khẩu đơn giản), hoặc bật điểm phát sóng di động để kết nối máy tính.

Môi trường mạng cục bộ tại những không gian chia sẻ này tiềm ẩn nhiều nguy cơ mất an toàn:
- Mạng Wi-Fi công cộng thường thiếu cơ chế cách ly client (Client Isolation), khiến các thiết bị trong cùng dải mạng con (local subnet) có thể nhìn thấy nhau và gửi gói tin trực tiếp cho nhau.
- Bất kỳ ai trong cùng mạng đều có thể sử dụng các công cụ rà quét phổ biến như `nmap` hoặc Wireshark để dò địa chỉ IP, quét cổng ngầm (`nmap -sS`, `nmap -sT`) nhằm tìm các cổng dịch vụ đang mở trên máy người khác (như SSH, máy chủ web phát triển cục bộ `localhost`, chia sẻ tệp hay dịch vụ nội bộ).
- Từ kết quả quét cổng, kẻ tấn công có thể xác định hệ điều hành, dịch vụ và lỗ hổng để thực hiện các bước xâm nhập tiếp theo.

Tuy nhiên, người dùng máy tính cá nhân hiện nay chưa có nhiều công cụ giám sát gọn nhẹ và trực quan ngay trên máy:
1. **Các hệ thống NIDS truyền thống (Snort, Suricata, Zeek):** Được thiết kế cho máy chủ cổng ngõ (Gateway/Server) doanh nghiệp, cấu hình phức tạp và tiêu tốn nhiều tài nguyên hệ thống, không phù hợp để chạy thường trực trên laptop cá nhân.
2. **Các giải pháp an ninh dựa trên đám mây (Cloud Security):** Chuyển tiếp gói tin hoặc metadata mạng lên máy chủ ngoài để phân tích, gây độ trễ đường truyền lớn (30 - 150 ms) và làm phát sinh rủi ro lộ lọt dữ liệu riêng tư.
3. **Bài học từ các giải pháp lọc cục bộ:** Các tiện ích như **AdGuard** chứng minh mô hình giám sát và lọc gói tin ngay trên máy (On-Device Local Filtering) giúp giảm độ trễ, giữ nguyên quyền riêng tư và không gửi lưu lượng ra bên ngoài.

Từ thực tế trên, cùng kiến thức nền tảng từ môn học **CE340 (Trí tuệ nhân tạo cho hệ thống nhúng)** của **ThS. Phan Đình Duy**:
- Tại **Buổi 1**, khái niệm Edge AI cho thấy một laptop không có GPU rời vẫn là một thiết bị biên (Edge Device) có ngân sách tài nguyên chặt chẽ cho tác vụ chạy nền.
- Tại **Buổi 2** và **Buổi 3**, thay vì lắp thêm cảm biến phần cứng rời, nhóm tận dụng trực tiếp card mạng (NIC Wi-Fi/Ethernet) có sẵn trên laptop làm nguồn thu thập gói tin, kết hợp tối ưu hóa mô hình AI (lượng tử hóa INT8) để suy luận thời gian thực trên CPU.

Nhóm đề xuất đề tài **EdgeGuard NIDS (Wi-Fi Cafe Guard)**: Xây dựng ứng dụng AI biên chạy dưới khay hệ thống trên máy tính cá nhân, lắng nghe lưu lượng tại card mạng Wi-Fi và phân loại hành vi quét cổng hoàn toàn **On-Device** trên CPU bằng mô hình 1D-CNN lượng tử hóa INT8. Hệ thống hoạt động theo nguyên tắc **100% Zero-Cloud**, **Zero-Sensor**, đưa ra cảnh báo tức thời và hỗ trợ cô lập IP tấn công qua tường lửa cục bộ khi người dùng cho phép.

##### 1.2. Khảo cứu tài liệu học thuật và các giải pháp liên quan
Phần lớn mô hình NIDS mã nguồn mở hiện nay được huấn luyện trên máy chủ GPU lớn, ít tập trung vào suy luận nhẹ dưới L1 Cache CPU máy cá nhân. Nhóm kế thừa 6 công trình học thuật nền tảng (4 bài báo quốc tế IEEE/MDPI và 2 công trình trong nước; trong cuốn báo cáo đồ án cuối kỳ nhóm tiếp tục mở rộng danh mục lên 15 tài liệu IEEE):

- **Tài liệu tham khảo [1] (Bộ dữ liệu chuẩn mực CIC-IDS2017):**  
  *Trích dẫn:* I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization," in *Proceedings of the 4th International Conference on Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116, doi: 10.5220/0006639801080116.  
  *Phân tích và áp dụng:* Thiết lập bộ dữ liệu CIC-IDS2017 gồm các luồng PortScan và Benign với 80 đặc trưng từ CICFlowMeter. Nhóm dùng bộ dữ liệu này làm cơ sở huấn luyện, trích xuất tập 15 đặc trưng tốc độ cao rồi chọn lọc **13 đặc trưng ổn định** làm đầu vào cho mô hình.

- **Tài liệu tham khảo [2] (Quốc tế, 2019: Mô hình học sâu cho an ninh mạng IoT):**  
  *Trích dẫn:* M. Roopak, G. Y. Tian, and J. Chambers, "Deep Learning Models for Cyber Security in IoT Networks," in *2019 IEEE 9th Annual Computing and Communication Workshop and Conference (CCWC)*, Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.  
  *Phân tích và áp dụng:* Đánh giá các mô hình học sâu trên CIC-IDS2017 (đạt tới 97,16%) và nêu bật thách thức tài nguyên khi triển khai xuống thiết bị IoT.

- **Tài liệu tham khảo [3] (Quốc tế, 2022: 1D-CNN phát hiện xâm nhập trên CIC-IDS2017):**  
  *Trích dẫn:* E. U. H. Qazi, A. Almorjan, and T. Zia, "A One-Dimensional Convolutional Neural Network (1D-CNN) Based Deep Learning System for Network Intrusion Detection," *Applied Sciences*, vol. 12, no. 16, Art. no. 7986, 2022, doi: 10.3390/app12167986.  
  *Phân tích và áp dụng:* Là căn cứ trực tiếp để chọn 1D-CNN phân loại luồng PortScan từ CIC-IDS2017; nhóm thu gọn đầu vào xuống 13 đặc trưng (`7.602` tham số) và lượng tử hóa INT8 để chạy trên CPU thường.

- **Tài liệu tham khảo [4] (Quốc tế, 2025: CNN nhẹ triển khai trên vi điều khiển nhúng):**  
  *Trích dẫn:* H. Im and S. Lee, "TinyML-Based Intrusion Detection System for In-Vehicle Network Using Convolutional Neural Network on Embedded Devices," *IEEE Embedded Systems Letters*, vol. 17, no. 2, pp. 67-70, Apr. 2025, doi: 10.1109/LES.2024.3475470.  
  *Phân tích và áp dụng:* Minh chứng CNN nhỏ gọn triển khai hiệu quả trên phần cứng hạn chế; nhóm tự đo thực nghiệm tác động của lượng tử hóa INT8 động và tĩnh về dung lượng, độ trễ và độ chính xác.

- **Tài liệu tham khảo [5] (Trong nước, 2022: Hệ thống NIDS nhẹ trên gateway):**  
  *Trích dẫn:* X.-H. Nguyen, X.-D. Nguyen, H.-H. Huynh, and K.-H. Le, "Realguard: A Lightweight Network Intrusion Detection System for IoT Gateways," *Sensors*, vol. 22, no. 2, Art. no. 432, 2022, doi: 10.3390/s22020432.  
  *Phân tích và áp dụng:* Tiền lệ gần nhất tại Việt Nam về NIDS nhẹ trích xuất đặc trưng thời gian thực tại biên; nhóm chuyển vị trí triển khai từ gateway sang chính laptop người dùng.

- **Tài liệu tham khảo [6] (Trong nước, 2021: Chọn lọc đặc trưng cho IDS):**  
  *Trích dẫn:* P.-C. Nguyen, Q.-T. Nguyen, and K.-H. Le, "An Ensemble Feature Selection Algorithm for Machine Learning based Intrusion Detection System," in *2021 8th NAFOSTED Conference on Information and Computer Science (NICS)*, Hanoi, Vietnam, 2021, pp. 50-54, doi: 10.1109/NICS54270.2021.9701577.  
  *Phân tích và áp dụng:* Là căn cứ cho bước đối chứng chọn lọc đặc trưng (ablation) bằng Random Forest và kiểm tra độ bền vững khi bỏ các cột cờ TCP dễ lệch nhãn giữa dataset và gói tin thật.

##### 1.3. Xác định vấn đề cần giải quyết và Sơ đồ giải pháp
Đề tài tập trung giải quyết 3 vấn đề kỹ thuật cốt lõi:
1. **Thu nhận gói tin và trích xuất đặc trưng luồng mạng on-device:** Lắng nghe card mạng qua Scapy (bộ lọc BPF `tcp or udp`) kết hợp hàng đợi vòng 1.000 gói tin không chặn, gom luồng 2 chiều 5-tuple để tính **15 đặc trưng thống kê** (`FEATURE_NAMES_15`), chuẩn hóa `log1p(x) = ln(1 + x)` tại chỗ và lọc lấy vector **13 chiều `[1, 13]`** ổn định cho mô hình.
2. **Nén mô hình AI biên bằng lượng tử hóa INT8:** Huấn luyện mạng `EdgeCNN` (7.602 tham số, FP32 `31,66 KB` ONNX / `30.408` byte trọng số), xuất sang ONNX và lượng tử hóa động `QUInt8` thành `edgeguard_int8.onnx` (`15,61 KB` ONNX / `7.868` byte trọng số, vừa L1 Cache CPU), chạy `intra_op_num_threads = 1` trên ONNX Runtime CPU.
3. **Ứng dụng khay hệ thống 3 trạng thái và cơ chế phòng vệ an toàn:** Gom cảnh báo theo IP nguồn (ngưỡng `3` luồng trong `3,0` giây, `P(PortScan) >= 0,70`), hiển thị 3 trạng thái (`An toàn`, `Giám sát`, `Cảnh báo`) kèm popup cảnh báo và cơ chế chặn IP qua tường lửa cục bộ (`FirewallBlocker`, mặc định mô phỏng, chặn thật qua `--live-firewall`).

![Sơ đồ khối tổng thể của EdgeGuard NIDS: giai đoạn huấn luyện ngoại tuyến và 5 tầng xử lý trên thiết bị](../../draft/edgeguard-app/reports/figures/report_architecture.png)

---

#### 2. Mục tiêu của đề tài

##### 2.1. Mục tiêu tổng quát
Xây dựng thành công ứng dụng an ninh mạng biên **EdgeGuard NIDS** chạy dưới khay hệ thống trên máy tính cá nhân, giám sát lưu lượng mạng cục bộ hoàn toàn ngoại tuyến, tự động phát hiện sớm hành vi quét cổng (`nmap`) trên Wi-Fi công cộng với độ trễ thời gian thực, bảo vệ quyền riêng tư và kiểm soát chặt ngân sách tài nguyên.

##### 2.2. Mục tiêu định lượng cụ thể
Bám sát đặc tả cấu hình hệ thống (`draft/edgeguard-app/src/config.py` và `docs/edge-nids-architecture.md`):
1. **Về dữ liệu và đặc trưng luồng mạng:**
   - Trích xuất 15 đặc trưng luồng 2 chiều theo khóa 5-tuple kèm chuẩn hóa `log1p` trên thiết bị biên, sau đó chọn lọc **13 đặc trưng đầu vào `[1, 13]`** (loại bỏ `syn_flag_cnt` và `ack_flag_cnt` để tránh lệch nhãn cờ TCP khi kiểm thử thực tế).
2. **Về mô hình học sâu cơ sở (Baseline FP32):**
   - Huấn luyện mạng `EdgeCNN` (**7.602 tham số**) trên tập cân bằng CIC-IDS2017 đạt `Accuracy >= 98,0%` và `F1 >= 0,98` trên tập kiểm thử holdout độc lập 400 mẫu.
3. **Về tối ưu hóa mô hình biên (Quantization INT8):**
   - Lượng tử hóa sang INT8 (`QUInt8` trên ONNX Runtime CPU), giảm kích thước trọng số khoảng **3 - 4 lần** (`30.408 B` xuống `7.868 B`, giảm `3,86×`; tệp ONNX từ `31,66 KB` xuống `15,61 KB`), độ suy giảm độ chính xác `F1 < 1,0%`.
4. **Về hiệu năng suy luận trên CPU biên:**
   - Độ trễ suy luận trung bình `< 1,50 ms/luồng` (yêu cầu học phần `< 2,0 ms/luồng`), thông lượng suy luận `> 800 luồng/giây`.
5. **Về mức tiêu tốn tài nguyên hệ thống:**
   - Mức tăng bộ nhớ RAM cho lõi suy luận AI + ONNX Runtime (`Delta RSS`): `<= 10,0 MB` (đồng thời đo báo cáo minh bạch tổng RSS tiến trình CLI/GUI).
   - Mức tải CPU mục tiêu `< 1,5%` ở trạng thái giám sát nền (đồng thời đo đối chứng cả CPU 1 lõi, CPU toàn máy và mức tiêu thụ pin).
6. **Về trải nghiệm người dùng và phản ứng cảnh báo:**
   - Giao diện khay hệ thống và cửa sổ điều khiển **3 trạng thái** (`An toàn`, `Giám sát`, `Cảnh báo`), bật popup `< 3,0 giây` khi cùng một IP nguồn phát sinh `>= 3` luồng nghi ngờ trong `3,0 giây`, hỗ trợ `Block IP Now` và `Auto Block` qua tường lửa cục bộ (với `--live-firewall`).

---

#### 3. Phương pháp thực hiện

##### 3.1. Phương pháp nghiên cứu tài liệu
- Nghiên cứu cấu trúc gói tin IPv4, TCP Header (cờ SYN/ACK/FIN/RST, `init_bwd_win_byts`), luồng 2 chiều CICFlowMeter và kỹ thuật quét cổng của `nmap` (`-sS`, `-sT`).
- Khảo sát tập CIC-IDS2017 (`Friday-WorkingHours-Afternoon-PortScan`) và đánh giá tầm quan trọng đặc trưng để rút gọn đặc trưng biên.
- Nghiên cứu bài giảng CE340 của ThS. Phan Đình Duy, chuẩn ONNX và lượng tử hóa INT8 động/tĩnh (`QUInt8`, `QOperator`, `QDQ`) trên ONNX Runtime CPU.

##### 3.2. Phương pháp thực nghiệm
- **Bắt gói và trích xuất luồng:** Dùng Scapy `AsyncSniffer` lọc BPF `tcp or udp` đưa vào hàng đợi vòng `1.000` gói, fallback sang bộ phát luồng mô phỏng khi thiếu quyền BPF; quản lý luồng 5-tuple với timeout rảnh `3,0s` và chỉ kích hoạt suy luận khi luồng kết thúc (`FIN/RST`) hoặc quá timeout.
- **Huấn luyện và nén mô hình:** Huấn luyện `EdgeCNN` (2 lớp `Conv1d` 16 kênh + `Linear(208, 32)` + `Linear(32, 2)`, tổng `7.602` tham số) trong `150` epoch bằng Adam và Cross-Entropy Loss trên `1.600` mẫu train (kèm 5-fold CV); xuất `edgeguard_fp32.onnx` và lượng tử hóa động sang `edgeguard_int8.onnx`.
- **Giao diện PySide6 & FirewallBlocker:** Tách luồng thu thập/suy luận khỏi luồng UI chính, hiển thị 3 tab giám sát (`Live Radar`, `Forensic Logs`, `Blocked IPs`, `Advanced`) và tích hợp `FirewallBlocker` bảo vệ Gateway/DNS/Self-IP.

##### 3.3. Phương pháp kiểm thử và đánh giá
- **Đánh giá Offline & Mở rộng:** Kiểm định trên 400 mẫu holdout cân bằng, mở rộng kiểm tra trên toàn bộ `108.000+` luồng dư chưa dùng (kèm kiểm định McNemar và khoảng tin cậy Wilson), kiểm chứng `ablation` các tập đặc trưng và thí nghiệm thích nghi RTT mạng Wi-Fi.
- **Đo hiệu năng hệ thống:** Đo độ trễ suy luận xen kẽ 1.000 - 5.000 lượt, đo thông lượng cả chuỗi trích xuất đặc trưng + suy luận, đo Delta RAM/RSS bằng `psutil`, đo CPU và xả pin thực tế trên macOS.
- **Kiểm thử quét `nmap` thật qua Wi-Fi:** Thiết lập 2 máy tính (máy tấn công Windows 11 và máy nạn nhân macOS Apple M1 Pro) cùng mạng nội bộ để đo khả năng bắt, cảnh báo và chặn/gỡ chặn IP qua tường lửa thật.

---

#### 4. Các nội dung chính (5 nội dung)

##### Nội dung 1: Khảo sát bài toán Wi-Fi công cộng, làm sạch CIC-IDS2017 và chọn lọc đặc trưng
- **Thực hiện:** Làm sạch `286.467` luồng thô từ CIC-IDS2017, loại NaN/Inf và trùng lặp, lấy mẫu cân bằng `2.000` luồng (tách 80/20 thành `1.600` train và `400` holdout), đánh giá `ablation` giữa `78`, `15` và `13` đặc trưng.
- **Kết quả:** Bộ dữ liệu sạch kèm bản đặc tả 15 đặc trưng chuẩn hóa `log1p` và tập **13 đặc trưng đầu vào `[1, 13]`** bền vững trước sai lệch cờ TCP.

##### Nội dung 2: Xây dựng Packet Sniffer và Flow Extractor thời gian thực
- **Thực hiện:** Cài đặt `draft/edgeguard-app/src/capture/sniffer.py` (Scapy + Ring Buffer + Zero-Privilege Fallback) và `src/features/flow_extractor.py` (bảng luồng 5-tuple, cửa sổ timeout `3,0s`, vector `[1, 15]` → lọc `[1, 13]`).
- **Kết quả:** Pipeline thu nhận và trích xuất ổn định trên Windows và macOS kèm bộ unit test đầy đủ.

##### Nội dung 3: Huấn luyện 1D-CNN FP32 và lượng tử hóa INT8 trên ONNX Runtime CPU
- **Thực hiện:** Huấn luyện `EdgeCNN` (**7.602 tham số**), đối chiếu INT8 động, QOperator tĩnh và QDQ tĩnh.
- **Kết quả:** `edgeguard_fp32.onnx` (`31,66 KB`, trọng số `30.408 B`, `98,50%` holdout) và `edgeguard_int8.onnx` (`15,61 KB`, trọng số `7.868 B`, đồng thuận nhãn `99,971%`, nằm gọn trong L1 Cache).

##### Nội dung 4: Tích hợp hoàn chỉnh ứng dụng khay hệ thống 3 trạng thái và FirewallBlocker
- **Thực hiện:** Ghép chuỗi `Sniffer -> RingBuffer -> FlowExtractor -> InferenceEngine -> TrayApp -> AppController`, xử lý lỗi phân loại luồng chưa đóng và tích hợp cơ chế chặn IP an toàn.
- **Kết quả:** Ứng dụng Desktop đa luồng hoạt động ổn định, không báo nhầm trên các kịch bản lướt web bình thường và bật cảnh báo khi gặp đợt quét thật.

##### Nội dung 5: Thực nghiệm đối chứng FP32/INT8, quét `nmap` thật, báo cáo học thuật và đóng gói ZIP
- **Thực hiện:** Chạy thực nghiệm mở rộng, đo CPU/pin, test `nmap -sS`/`-sT` giữa 2 máy qua Wi-Fi, hoàn thiện báo cáo Word UIT, Slide 18 trang, Video Demo 2K và kiểm định 7 tầng `verify_final.py`.
- **Kết quả:** Hoàn chỉnh bảng số liệu đối chứng, bộ hồ sơ học thuật và gói nộp bài `submit/25730067_25730013.zip`.

---

#### 5. Giới hạn của đề tài (Scope)

1. **Về phần cứng và nền tảng thực thi:**
   - Triển khai trên máy tính cá nhân (`x86_64` Windows/Linux và `ARM64` macOS Apple Silicon).
   - **100% CPU On-Device**, không dùng GPU rời hay NPU ngoài; **100% Zero-Cloud**; **100% Zero-Sensor / Zero-Camera**.
2. **Về phạm vi phát hiện và can thiệp:**
   - Giám sát lưu lượng tại card mạng Wi-Fi / Ethernet cục bộ trên máy cá nhân.
   - Tập trung vào kỹ thuật **quét cổng TCP chủ động (`TCP SYN Scan` và `TCP Connect Scan`)**; các kỹ thuật khác như TCP Null/FIN, UDP Scan hay tấn công tầng ứng dụng (SQLi, XSS) nằm ngoài phạm vi đánh giá chính và thuộc hướng mở rộng.
   - Cơ chế tường lửa (`FirewallBlocker`): mặc định chạy chế độ giám sát/mô phỏng để đảm bảo an toàn kết nối; chỉ áp dụng chặn IP thật khi người dùng chạy với cờ `--live-firewall` và có quyền quản trị, đồng thời khóa bảo vệ Gateway, DNS và Self-IP.
3. **Về tập dữ liệu:**
   - Huấn luyện và holdout trên tập chuẩn CIC-IDS2017 (`2.000` mẫu cân bằng), đánh giá mở rộng trên hơn `108.000` luồng còn lại và kiểm chứng thực địa bằng quét `nmap` qua Wi-Fi thật.

---

#### 6. Kết quả mong đợi

##### 6.1. Về sản phẩm phần mềm và mô hình AI
- **Cặp mô hình ONNX đối chứng:**
  - `edgeguard_fp32.onnx` (`31,66 KB`, trọng số `30.408 B`, `7.602` tham số, `Accuracy >= 98,0%`).
  - `edgeguard_int8.onnx` (`15,61 KB`, trọng số `7.868 B`, nén trọng số `3,86×`, `F1` suy giảm `< 1,0%`, độ trễ `< 1,50 ms/luồng`).
- **Ứng dụng EdgeGuard NIDS Desktop:** Chạy ngầm đa nền tảng với 3 trạng thái khay hệ thống, RAM lõi AI `<= 10,0 MB`, cảnh báo popup `< 3,0 giây` (ngưỡng `3` luồng/`3,0s`) và tùy chọn chặn/gỡ chặn IP tấn công qua tường lửa.

##### 6.2. Về số liệu thực nghiệm và minh chứng
- Bảng đối chứng định lượng giữa FP32 và INT8 (Kích thước tệp/trọng số, Độ trễ, Thông lượng, Accuracy/F1, Delta RAM, CPU, Mức xả pin).
- Kiểm thử tấn công thực tế bằng `nmap` giữa 2 laptop qua Wi-Fi và Video Demo quay màn hình độ phân giải 2K (thời lượng khoảng `2 - 5` phút; bản chính thức `2:01` phục vụ phiên bảo vệ 10 phút).

##### 6.3. Về hồ sơ tài liệu học thuật và gói nghiệm thu
- Trọn bộ tài liệu học thuật trong `docs/academic/` và `docs/`:
  - Đề cương chi tiết (`1-de-cuong-chi-tiet.md` & `1_de_cuong_chi_tiet.docx`).
  - Kế hoạch thực hiện 7 tuần (`2-ke-hoach-thuc-hien.md` & `2-ke-hoach-thuc-hien.xlsx`).
  - Các báo cáo tiến độ tuần (`3.1` - `3.7`) biên dịch `.docx` trong `docs/weekly-reports/`.
  - Cuốn Báo cáo đồ án (`4-bao-cao-do-an.md` → `docs/CE340_Bao_cao_do_an.docx`, 30 - 70 trang chuẩn UIT; sinh viên tự xuất PDF).
  - Bộ Slide thuyết trình 16:9 (`5-slide-bao-cao.md` → `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`, 18 slide: 15 chính + 3 phụ lục Q&A).
- Gói bàn giao `submit/25730067_25730013.zip` vượt qua kiểm định 7 tầng `verify_final.py`.

---

#### 7. Kế hoạch thực hiện tóm tắt và phân công công việc

##### 7.1. Bảng tiến độ thực hiện (Từ 21/10/2026 đến 16/12/2026)

| Tuần | Mốc thời gian | Nội dung công việc chi tiết | Sản phẩm đầu ra | Phụ trách |
| :---: | :---: | :--- | :--- | :---: |
| **Tuần 1** | 21/10 - 27/10/2026 | Khảo sát 10 hướng đề tài Edge AI, lập nhóm, khởi tạo kho GitHub và nộp tóm tắt đề tài lên Moodle. | Đề tài chốt, kho GitHub, Báo cáo Tuần 1. | Thanh & Cẩm |
| **Tuần 2** | 28/10 - 04/11/2026 | Khảo sát tập CIC-IDS2017 (286.467 luồng thô), viết `docs/topic-proposal.md`, `edge-nids-architecture.md`, hoàn tất Phase 00 (PR #1). | Đề xuất, kiến trúc, khung kiểm thử Phase 00, Báo cáo Tuần 2. | Thanh & Cẩm |
| **Tuần 3** | 05/11 - 11/11/2026 | Làm sạch & lấy mẫu 2.000 luồng, hoàn thiện Đề cương chi tiết và Kế hoạch Excel (M3 ngày 07/11), viết `FlowExtractor` (15 đặc trưng, lọc 13 chiều). | Tập 2.000 mẫu, Đề cương, Kế hoạch Excel, Báo cáo Tuần 3. | Thanh & Cẩm |
| **Tuần 4** | 12/11 - 17/11/2026 | Hoàn tất ablation 15 vs 13 chiều, huấn luyện `EdgeCNN` FP32 (7.602 tham số) và xuất `edgeguard_fp32.onnx`. | Mô hình FP32 `31,66 KB`, Báo cáo Tuần 4. | Cẩm & Thanh |
| **Tuần 5** | 18/11 - 24/11/2026 | Lượng tử hóa INT8 động/QOperator/QDQ, xây dựng khay hệ thống 3 trạng thái + `FirewallBlocker`, phát hành `v1.0.0-beta`. | Mô hình INT8 `15,61 KB`, ứng dụng tích hợp, Báo cáo Tuần 5. | Cẩm & Thanh |
| **Tuần 6** | 25/11 - 01/12/2026 | Kiểm thử chuỗi đầu-cuối, xử lý lỗi đóng luồng trên lưu lượng web mở sẵn, thí nghiệm thích nghi RTT, mở rộng bộ kiểm thử, phát hành `v1.0.0-rc1`. | Pipeline ổn định 35 cấu hình web, Báo cáo Tuần 6. | Thanh & Cẩm |
| **Tuần 7** | 02/12 - 08/12/2026 | Thực nghiệm 2 máy quét `nmap` thật qua Wi-Fi (`--live-firewall`), đo CPU/pin thực tế, chuẩn bị demo và kiểm tra tổng thể. | Log quét Wi-Fi thật, đo pin/CPU, Báo cáo Tuần 7. | Thanh & Cẩm |
| **Tuần 8-9** | 09/12 - 16/12/2026 | Hoàn thiện Báo cáo đồ án (`59` trang), Slide `18` trang, Video Demo 2K (`2:01`), kiểm định `verify_final.py` và đóng gói ZIP nộp bài. | Báo cáo `.docx`, Slide `.pptx`, Video 2K, gói ZIP nghiệm thu. | Cả nhóm |

##### 7.2. Phân công trách nhiệm giữa các thành viên
Nhóm triển khai cơ chế phối hợp chéo linh hoạt (50% - 50% Flexible Cross-Functional Pairing):
- **Đặng Chí Thanh (MSSV: 25730067 - Trưởng nhóm - Đóng góp 50%):**
  - Kiến trúc hệ thống tổng thể, Module bắt gói tin (`Scapy`/`WinDivert` + Ring Buffer), `FlowExtractor`, Giao diện PySide6 & khay hệ thống 3 trạng thái, `FirewallBlocker`, kịch bản `nmap` qua Wi-Fi, đóng gói ZIP và bộ biên dịch tài liệu học thuật.
- **Bùi Thị Mỷ Cẩm (MSSV: 25730013 - Thành viên chính - Đóng góp 50%):**
  - Thu thập và làm sạch CIC-IDS2017, thực nghiệm chọn lọc đặc trưng (ablation 78/15/13), huấn luyện `EdgeCNN` FP32, lượng tử hóa INT8 động/tĩnh, đo ma trận benchmark đối chứng, thí nghiệm thích nghi RTT, chủ biên Báo cáo đồ án và Slide thuyết trình.

---

### XÁC NHẬN CỦA CÁN BỘ HƯỚNG DẪN VÀ SINH VIÊN

| CÁN BỘ HƯỚNG DẪN<br>*(Ký tên và ghi rõ họ tên)* | TP. Hồ Chí Minh, ngày 09 tháng 12 năm 2026 *(Cập nhật đồng bộ từ bản khởi tạo ngày 05/11/2026)*<br>**ĐẠI DIỆN SINH VIÊN THỰC HIỆN**<br>*(Ký tên và ghi rõ họ tên)* |
| :---: | :---: |
| <br><br><br><br>**ThS. Phan Đình Duy** | <br><br><br><br>**Đặng Chí Thanh** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Bùi Thị Mỷ Cẩm** |
