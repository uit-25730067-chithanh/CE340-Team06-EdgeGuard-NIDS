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
| **Thời gian thực hiện** | Từ ngày **21/10/2026** đến ngày **08/12/2026** |
| **Sinh viên thực hiện** | 1. **Đặng Chí Thanh** - MSSV: `25730067` - Lớp: CE340.G12.LT.TTNT - Email: `25730067@ms.uit.edu.vn` (Trưởng nhóm - 50%)<br>2. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013` - Lớp: CE340.G12.LT.TTNT - Email: `25730013@ms.uit.edu.vn` (Thành viên - 50%) |

---

### NỘI DUNG ĐỀ TÀI

#### 1. Tổng quan đề tài (Literature Review)

##### 1.1. Bối cảnh thực tế và lý do chọn đề tài
Đề tài xuất phát trực tiếp từ thói quen sinh hoạt và học tập thực tế của sinh viên và người làm việc hiện nay. Với xu hướng làm việc linh hoạt và học tập từ xa (remote work, hybrid study), mọi người thường xuyên mang laptop hoặc MacBook ra các quán cà phê, quán cóc, trà đá vỉa hè, thư viện hay sân bay để làm việc. Tại các địa điểm này, người dùng thường kết nối vào các mạng Wi-Fi công cộng mở (không có mật khẩu hoặc dùng chung mật khẩu đơn giản), hoặc bật điểm phát sóng di động 4G để kết nối máy tính làm việc.

Môi trường mạng cục bộ tại những không gian chia sẻ này tiềm ẩn rất nhiều nguy cơ mất an toàn:
- Mạng Wi-Fi công cộng không có cơ chế cách ly client (Client Isolation), khiến mọi thiết bị trong cùng dải mạng con (local subnet) đều có thể nhìn thấy nhau và gửi gói tin trực tiếp cho nhau.
- Bất kỳ ai ngồi cùng quán cà phê cũng có thể sử dụng các công cụ rà quét mạng thông dụng như `nmap`, Wireshark để thám sát địa chỉ IP, quét cổng ngầm (`nmap -sS`, `nmap -sT`) nhằm tìm kiếm các cổng dịch vụ đang mở trên máy tính cá nhân của người khác (ví dụ: cổng SSH, máy chủ web phát triển cục bộ, chia sẻ file, AirDrop, cổng dịch vụ nội bộ hệ điều hành).
- Từ kết quả quét cổng, kẻ tấn công có thể xác định được phiên bản hệ điều hành và các lỗ hổng dịch vụ để thực hiện các bước xâm nhập sâu hơn, hoặc gửi ồ ạt các gói tin TCP SYN giả mạo gây nghẽn kết nối mạng của nạn nhân.

Tuy nhiên, người dùng máy tính cá nhân hiện nay hầu như không có một công cụ bảo vệ trực quan và nhẹ nhàng:
1. **Các hệ thống NIDS truyền thống (Snort, Suricata, Zeek):** Được thiết kế để chạy trên các máy chủ cổng ngõ (Gateway/Server) của doanh nghiệp với cấu hình phức tạp, tiêu tốn hàng trăm megabyte RAM và chiếm dụng CPU đáng kể. Việc cài đặt các phần mềm này lên một chiếc laptop cá nhân để chạy thường trực là hoàn toàn không thực tế.
2. **Các giải pháp an ninh dựa trên đám mây (Cloud Security):** Chuyển tiếp toàn bộ gói tin hoặc metadata mạng lên server máy chủ để phân tích. Cách tiếp cận này vừa gây độ trễ đường truyền lớn (RTT từ 30 ms đến 150 ms, không kịp phát hiện đợt quét cổng diễn ra trong vài giây), vừa tiềm ẩn rủi ro lộ lọt thông tin riêng tư vì người dùng không thể gửi toàn bộ dữ liệu duyệt web và luồng mạng cá nhân cho bên thứ ba.
3. **Bài học từ các giải pháp lọc cục bộ thành công:** Nhìn vào các ứng dụng bảo vệ người dùng nổi tiếng hiện nay như **AdGuard** hay **AdGuard Home**, điểm mấu chốt giúp chúng phổ biến là khả năng hoạt động nhẹ nhàng ngay trên máy (Local Network Filtering / Local Proxy / WFP Driver), phân tích và lọc gói tin thầm lặng mà không làm đơ máy, không hao pin và không gửi dữ liệu ra bên ngoài.

Từ thực tế trên, cùng với kiến thức nền tảng tiếp thu từ môn học **CE340 (Trí tuệ nhân tạo cho hệ thống nhúng)** của **ThS. Phan Đình Duy**:
- Tại **Buổi 1**, thầy đã giới thiệu khái niệm Edge AI và nhấn mạnh: một chiếc laptop cá nhân không có GPU rời vẫn được xem như một thiết bị biên (Edge Device) có tài nguyên hạn chế.
- Tại **Buổi 2** (học bất đồng bộ trên Moodle về thu thập dữ liệu và xử lý cảm biến IoT), nhóm nhận diện rằng thay vì phải mua thêm cảm biến vật lý ngoại vi, nhóm hoàn toàn có thể tận dụng chính card mạng (NIC Wi-Fi/Ethernet) có sẵn trên laptop làm "cảm biến mạng" thu nhận các gói tin.
- Tại **Buổi 3**, thầy hướng dẫn quy trình lập đề cương, kiến trúc mạng phân tầng và định hướng áp dụng các kỹ thuật tối ưu hóa mô hình AI (như lượng tử hóa INT8) để mô hình có thể thực thi mượt mà trên phần cứng hạn chế.

Nhóm quyết định đề xuất đề tài **EdgeGuard NIDS (Wi-Fi Cafe Guard)**: Xây dựng một tiện ích AI biên gọn nhẹ chạy thường trực dưới khay hệ thống của máy tính cá nhân, lắng nghe lưu lượng tại card mạng Wi-Fi và suy luận phân loại xâm nhập hoàn toàn On-Device trên CPU bằng mô hình học sâu lượng tử hóa INT8. Hệ thống hoạt động theo triết lý **100% Zero-Cloud**, **Zero-Sensor** (không tốn chi phí phần cứng rời), bảo vệ quyền riêng tư cá nhân và đưa ra cảnh báo tức thời khi có đợt quét cổng nhắm vào máy tính.

##### 1.2. Khảo cứu tài liệu học thuật và các giải pháp mã nguồn mở liên quan
Trong quá trình tìm hiểu, nhóm nhận thấy trên cộng đồng mã nguồn mở và nền tảng **Hugging Face**, phần lớn các mô hình phát hiện xâm nhập mạng (NIDS) hiện nay chủ yếu là các mạng nơ-ron phức tạp được huấn luyện trên GPU mạnh và phục vụ kịch bản máy chủ, rất ít mô hình được thiết kế chuyên biệt để suy luận thời gian thực trên CPU máy trạm cá nhân. Để xây dựng một giải pháp thực chất và khả thi, nhóm kế thừa 6 công trình đã công bố trên tạp chí và hội nghị khoa học (IEEE, MDPI), gồm 4 công trình quốc tế và 2 công trình của các nhóm tác giả trong nước:

- **Tài liệu tham khảo [1] (Bộ dữ liệu chuẩn mực CIC-IDS2017):**  
  *Trích dẫn:* I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization," in *Proceedings of the 4th International Conference on Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116, doi: 10.5220/0006639801080116.  
  *Phân tích và bài học áp dụng:* Công trình của Học viện An ninh mạng Canada (UNB) thiết lập bộ dữ liệu thực nghiệm chuẩn mực CIC-IDS2017, thu thập các kịch bản tấn công quét cổng hiện đại (PortScan) lẫn lưu lượng thông thường (Benign) thông qua công cụ CICFlowMeter với 80 đặc trưng luồng mạng. Nhóm sử dụng bộ dữ liệu này làm dữ liệu huấn luyện và kiểm định cơ sở, đồng thời chọn lọc ra tập con 15 đặc trưng luồng mạng có độ quan trọng cao nhất đối với tấn công PortScan để tối ưu tốc độ trích xuất trên thiết bị biên.

- **Tài liệu tham khảo [2] (Quốc tế, 2019: Mô hình học sâu cho an ninh mạng IoT):**  
  *Trích dẫn:* M. Roopak, G. Y. Tian, and J. Chambers, "Deep Learning Models for Cyber Security in IoT Networks," in *2019 IEEE 9th Annual Computing and Communication Workshop and Conference (CCWC)*, Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.  
  *Phân tích và bài học áp dụng:* Bài báo đề xuất các mô hình học sâu phát hiện tấn công DDoS trên mạng IoT, đánh giá trên tập CIC-IDS2017 với độ chính xác cao nhất 97.16% và so sánh với các thuật toán học máy truyền thống. Nhóm dùng kết quả này làm căn cứ rằng học sâu trên đặc trưng luồng của CIC-IDS2017 đạt độ chính xác cao, đồng thời lưu ý các thách thức mở mà bài báo nêu khi đưa học sâu vào thiết bị IoT.

- **Tài liệu tham khảo [3] (Quốc tế, 2022: 1D-CNN phát hiện xâm nhập trên CIC-IDS2017):**  
  *Trích dẫn:* E. U. H. Qazi, A. Almorjan, and T. Zia, "A One-Dimensional Convolutional Neural Network (1D-CNN) Based Deep Learning System for Network Intrusion Detection," *Applied Sciences*, vol. 12, no. 16, Art. no. 7986, 2022, doi: 10.3390/app12167986.  
  *Phân tích và bài học áp dụng:* Bài báo xây dựng kiến trúc mạng tích chập một chiều (1D-CNN) phát hiện 4 loại xâm nhập trên CIC-IDS2017 là DoS Hulk, DDoS, DoS GoldenEye và PortScan, đạt độ chính xác 98.96%. Đây là căn cứ trực tiếp để nhóm chọn 1D-CNN làm mô hình lõi và dùng PortScan của CIC-IDS2017 làm kịch bản tấn công chính. Khác với bài báo, nhóm giới hạn đầu vào ở 15 đặc trưng và bổ sung bước lượng tử hóa INT8 để chạy trên CPU máy cá nhân.

- **Tài liệu tham khảo [4] (Quốc tế, 2025: CNN nhẹ triển khai trên vi điều khiển nhúng):**  
  *Trích dẫn:* H. Im and S. Lee, "TinyML-Based Intrusion Detection System for In-Vehicle Network Using Convolutional Neural Network on Embedded Devices," *IEEE Embedded Systems Letters*, vol. 17, no. 2, pp. 67-70, Apr. 2025, doi: 10.1109/LES.2024.3475470.  
  *Phân tích và bài học áp dụng:* Bài báo thiết kế mô hình CNN độ phức tạp thấp phát hiện thông điệp độc hại trên mạng CAN của ô tô và triển khai trên vi điều khiển nRF52840 bằng TensorFlow Lite for Microcontrollers, chiếm 20.44 kB flash và 26.44 kB RAM khi chưa lượng tử hóa. Kết quả cho thấy CNN cho bài toán phát hiện xâm nhập có thể thu gọn để chạy trên phần cứng rất hạn chế. Nhóm áp dụng cùng hướng thiết kế mô hình nhỏ, và vì bài báo chưa lượng tử hóa nên nhóm sẽ tự đo mức thay đổi kích thước, độ trễ và độ chính xác khi chuyển từ FP32 sang INT8.

- **Tài liệu tham khảo [5] (Trong nước, 2022: Hệ thống NIDS nhẹ chạy trực tiếp trên gateway):**  
  *Trích dẫn:* X.-H. Nguyen, X.-D. Nguyen, H.-H. Huynh, and K.-H. Le, "Realguard: A Lightweight Network Intrusion Detection System for IoT Gateways," *Sensors*, vol. 22, no. 2, Art. no. 432, 2022, doi: 10.3390/s22020432.  
  *Phân tích và bài học áp dụng:* Nhóm tác giả Việt Nam đề xuất Realguard, hệ thống NIDS dùng mạng nơ-ron sâu chạy trực tiếp trên gateway cục bộ, kết hợp cơ chế trích xuất đặc trưng nhẹ để phát hiện thời gian thực 10 loại tấn công (trong đó có port scan) với độ chính xác trung bình 99.57%, xử lý khoảng 10,600 gói tin mỗi giây trên Raspberry Pi. Đây là tiền lệ gần nhất với EdgeGuard NIDS: phát hiện xâm nhập ngay tại thiết bị biên thay vì gửi lưu lượng lên máy chủ. Nhóm kế thừa ý tưởng trích xuất đặc trưng nhẹ và chuyển vị trí triển khai từ gateway sang chính máy tính cá nhân của người dùng.

- **Tài liệu tham khảo [6] (Trong nước, 2021: Chọn lọc đặc trưng cho hệ thống phát hiện xâm nhập):**  
  *Trích dẫn:* P.-C. Nguyen, Q.-T. Nguyen, and K.-H. Le, "An Ensemble Feature Selection Algorithm for Machine Learning based Intrusion Detection System," in *2021 8th NAFOSTED Conference on Information and Computer Science (NICS)*, Hanoi, Vietnam, 2021, pp. 50-54, doi: 10.1109/NICS54270.2021.9701577.  
  *Phân tích và bài học áp dụng:* Bài báo chỉ ra số lượng đặc trưng mạng ảnh hưởng đáng kể đến độ chính xác và thời gian huấn luyện của IDS, từ đó đề xuất thuật toán chọn lọc đặc trưng kết hợp Random Forest và AdaBoost, đánh giá trên NSL-KDD, UNSW-NB15 và CIC-IDS2017 với độ chính xác cao hơn và số đặc trưng ít hơn các phương pháp trước. Nhóm áp dụng hướng này trong thực nghiệm đối chứng chọn lọc đặc trưng (ablation) để kiểm chứng tập 15 đặc trưng biên bằng độ quan trọng đặc trưng của Random Forest.

##### 1.3. Xác định vấn đề cần giải quyết và Sơ đồ giải pháp
Từ bối cảnh thực tế và các tài liệu tham khảo, đề tài tập trung giải quyết 3 vấn đề kỹ thuật:
1. **Thu thập và rút gọn đặc trưng luồng mạng on-device:** Lắng nghe card mạng máy tính qua thư viện Scapy (dùng bộ lọc BPF `tcp or udp`), quản lý bảng băm luồng 2 chiều (Bidirectional Flow 5-tuple) và trích xuất tập con 15 đặc trưng thống kê. Áp dụng phép biến đổi logarit `log1p(x) = ln(1 + x)` để nén thang đo số liệu trực tiếp trên máy mà không cần lưu trữ bảng tham số phức tạp.
2. **Nén mô hình bằng lượng tử hóa INT8 trên ONNX Runtime CPU:** Huấn luyện mô hình 1D-CNN cơ sở (FP32), sau đó áp dụng Post-Training Dynamic Quantization sang số nguyên 8-bit (`QUInt8`) trên chuẩn ONNX, cấu hình thực thi luồng đơn tuần tự (`intra_op_num_threads = 1`) để đạt tốc độ suy luận nhanh nhất trên CPU thường.
3. **Ứng dụng khay hệ thống hoạt động nhẹ nhàng:** Xây dựng phần mềm Desktop System Tray chạy nền, tiêu tốn ít bộ nhớ RAM (dưới 10 - 15 MB) và CPU (dưới 1.5%), tự động đổi màu biểu tượng và bật popup cảnh báo native cho người dùng khi phát hiện đợt quét cổng.

Sơ đồ tổng quan 5 tầng của hệ thống EdgeGuard NIDS:

```text
+-----------------------------------------------------------------------------------+
|                        SƠ ĐỒ TỔNG QUAN HỆ THỐNG EDGEGUARD NIDS                    |
+-----------------------------------------------------------------------------------+
|  [Tầng 1: Card Mạng Cục Bộ]  Giao diện mạng Wi-Fi (en0/wlan0) hoặc Ethernet       |
|             │ (Thu nhận khung tin mạng thô từ môi trường Wi-Fi công cộng)         |
|             ▼                                                                     |
|  [Tầng 2: Thu Nhận Gói Tin]  Scapy Raw Socket Sniffer + Non-blocking Ring Buffer  |
|             │ (Lọc BPF tcp/udp, trích xuất Header: IP nguồn/đích, Port, TCP Flags)|
|             ▼                                                                     |
|  [Tầng 3: Trích Xuất Luồng]  Flow Extractor (Bảng băm 5-tuple + 15 Đặc trưng +    |
|             │                 Chuẩn hóa log1p On-Device, Vector [1, 15] float32)  |
|             ▼                                                                     |
|  [Tầng 4: Suy Luận AI Biên]  ONNX Runtime CPU Engine (1D-CNN INT8 Quantized,      |
|             │                 Model Weight < 100 KB, Phân loại BENIGN vs PORTSCAN)|
|             ▼                                                                     |
|  [Tầng 5: Cảnh Báo & UI]     Threat Decider & Desktop System Tray UI              |
|                              (🟢 Xanh: An toàn | 🔴 Đỏ: Popup cảnh báo tức thời)  |
+-----------------------------------------------------------------------------------+
```

---

#### 2. Mục tiêu của đề tài

Đề tài được xác lập rõ ràng ở 2 cấp độ bám sát năng lực thực tế của sinh viên và chuẩn mực học phần CE340:

##### 2.1. Mục tiêu tổng quát
Xây dựng thành công ứng dụng an ninh mạng biên **EdgeGuard NIDS** chạy thường trực dưới khay hệ thống trên máy tính cá nhân, hoạt động theo cơ chế lọc và giám sát cục bộ (lấy cảm hứng từ cơ chế hoạt động nhẹ nhàng của AdGuard nhưng tích hợp AI nhận diện hành vi), tự động phát hiện và cảnh báo sớm các hành vi quét cổng do thám (PortScan) từ mạng Wi-Fi công cộng mà không phụ thuộc vào máy chủ đám mây, bảo vệ quyền riêng tư cá nhân và tiêu tốn tối thiểu tài nguyên máy.

##### 2.2. Mục tiêu định lượng cụ thể
Bám sát các chỉ số kỹ thuật quy định trong hệ thống (`src/config.py` và `docs/edge-nids-architecture.md`):
1. **Về dữ liệu và đặc trưng luồng mạng:**
   - Xây dựng pipeline trích xuất thành công 15 chiều đặc trưng luồng mạng 2 chiều (Bidirectional Flow) phù hợp nhất cho bài toán nhận diện PortScan từ các gói tin thời gian thực.
   - Hiện thực kỹ thuật chuẩn hóa cục bộ `log1p(x) = ln(1 + x)` trên thiết bị biên giúp xử lý giá trị ngoại lai nhanh chóng, không tốn tài nguyên bộ nhớ.
2. **Về mô hình học sâu cơ sở (Baseline FP32):**
   - Thiết kế và huấn luyện mạng nơ-ron tích chập 1 chiều (1D-CNN) trên PyTorch với tập dữ liệu chuẩn CIC-IDS2017 đạt độ chính xác Accuracy ≥ 98.0% và F1-Score ≥ 98.0% trên tập kiểm thử cân bằng độc lập.
3. **Về nén và tối ưu hóa mô hình biên (Quantization INT8):**
   - Chuyển đổi thành công mô hình sang định dạng mở ONNX và thực hiện lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization) sang số nguyên 8-bit (`QUInt8`) trên ONNX Runtime CPU.
   - Cắt giảm dung lượng file mô hình từ mức ban đầu **35.66 KB** (FP32, 8.626 tham số) xuống **~9 - 12 KB** (INT8, nén ~3-4x) để nạp vừa vặn vào bộ nhớ đệm CPU của máy tính thông thường.
   - Kiểm soát độ suy giảm độ chính xác dưới 1.0% (điểm F1-Score của mô hình INT8 cam kết đạt ≥ **95.0%**).
4. **Về hiệu năng suy luận trên CPU biên:**
   - Đạt độ trễ suy luận trung bình (Mean Latency): < **1.50 ms/flow** trên CPU thông thường (vượt tiêu chuẩn < 2.0 ms của đồ án môn học CE340).
   - Đạt thông lượng suy luận (Inference Throughput): > **800 flows/giây**, đáp ứng kịp thời tốc độ luồng gói tin của card mạng.
5. **Về mức độ tiêu tốn tài nguyên máy tính:**
   - Ứng dụng khi chạy nền thường trực chỉ tiêu thụ bộ nhớ RAM cư trú (Resident RAM): ≤ **10.0 MB**.
   - Mức chiếm dụng vi xử lý CPU khi giám sát nền: < **1.5%** trên máy tính cá nhân để đảm bảo người dùng làm việc, lướt web bình thường không bị nóng máy hay hao pin.
6. **Về trải nghiệm người dùng và cảnh báo:**
   - Xây dựng giao diện khay hệ thống (Desktop System Tray) trực quan với 2 trạng thái: An toàn (🟢 SECURE) và Cảnh báo (🔴 ALERT).
   - Kích hoạt cửa sổ thông báo popup native của hệ điều hành trong vòng < **3.0 giây** ngay khi số lượng luồng quét cổng vượt ngưỡng cho phép (`syn_alert_threshold = 10`).

---

#### 3. Phương pháp thực hiện

##### 3.1. Phương pháp nghiên cứu tài liệu
- **Tìm hiểu giao thức và cấu trúc gói tin mạng:** Nghiên cứu mô hình TCP/IP, cấu trúc gói tin IPv4, TCP Header (các cờ điều khiển SYN, ACK, FIN, RST, kích thước cửa sổ nhận `init_bwd_win_byts`) và nguyên lý quét cổng của công cụ `nmap`.
- **Khảo cứu tập dữ liệu chuẩn và cơ chế lọc cục bộ:** Khảo sát công cụ CICFlowMeter và tập dữ liệu quốc tế CIC-IDS2017; phân tích ma trận tương quan và độ quan trọng đặc trưng để chọn lọc 15 đặc trưng luồng mạng cốt lõi; tìm hiểu kiến trúc chặn lọc cục bộ của các ứng dụng như AdGuard và Little Snitch.
- **Nghiên cứu công nghệ tối ưu hóa mô hình AI nhúng:** Nghiên cứu bài giảng Buổi 1 và Buổi 3 của ThS. Phan Đình Duy, tài liệu chuẩn mở Open Neural Network Exchange (ONNX), thư viện ONNX Runtime và kỹ thuật lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization - PTQ INT8).

##### 3.2. Phương pháp thực nghiệm
- **Xây dựng module lắng nghe card mạng:** Lập trình bắt gói tin tầng mạng bằng thư viện Scapy kết hợp bộ lọc Berkeley Packet Filter (`tcp or udp`); thiết kế hàng đợi vòng (Ring Buffer) bất đồng bộ giúp thu nhận gói tin liên tục mà không gây nghẽn luồng xử lý chính.
- **Quản lý luồng mạng 2 chiều (Bidirectional Flow Tracker):** Xây dựng bảng băm lưu vết trạng thái luồng theo bộ ngũ 5-tuple: `(src_ip, src_port, dst_ip, dst_port, proto)` với cơ chế cửa sổ trượt (timeout 3.0 giây) để kết thúc luồng và tính toán vector 15 đặc trưng thống kê.
- **Huấn luyện mô hình và lượng tử hóa:** Hiện thực kiến trúc mạng 1D-CNN trên framework PyTorch, huấn luyện với hàm mất mát Cross-Entropy và thuật toán tối ưu Adam; xuất mô hình đồ thị tĩnh sang chuẩn ONNX (`edgeguard_fp32.onnx`); dùng công cụ `onnxruntime.quantization` để lượng tử hóa sang `edgeguard_int8.onnx`.
- **Phát triển ứng dụng Desktop khay hệ thống:** Lập trình ứng dụng khay hệ thống chạy ngầm mượt mà, phân tách rõ luồng bắt gói/suy luận ngầm (Daemon Worker Thread) và luồng hiển thị giao diện người dùng (GUI Main Thread).

##### 3.3. Phương pháp kiểm thử và đánh giá
- **Kiểm thử Offline trên tập dữ liệu chuẩn:** Đánh giá mô hình trên tập kiểm định độc lập CIC-IDS2017 với phân bố cân bằng giữa lưu lượng bình thường và lưu lượng quét cổng theo các chỉ số Accuracy, Precision, Recall và F1-Score.
- **Đo đạc hiệu năng biên bằng công cụ tự động:** Dùng script `scripts/measure_latency.py` chạy thực nghiệm 1,000 mẫu liên tục để đo phân phối thời gian thực thi (P50, P90, P99), đo bộ nhớ RAM thực tế thông qua thư viện `psutil` và đo phần trăm tải CPU.
- **Kiểm thử trực tiếp tại bàn bằng kịch bản quét thực tế (0 VNĐ Lab Setup):** Thiết lập mạng thử nghiệm với 2 máy tính kết nối cùng mạng Wi-Fi; máy thứ hai thực thi lệnh quét `nmap` thật (`nmap -sS`, `nmap -sT`) hướng vào máy mục tiêu để kiểm tra xem EdgeGuard NIDS có phát hiện chính xác và hiển thị popup cảnh báo đúng thời gian thực hay không.

---

#### 4. Các nội dung chính (5 nội dung)

##### Nội dung 1: Khảo sát thực tế bài toán an ninh Wi-Fi cá nhân, phân tích tập dữ liệu CIC-IDS2017 và đặc tả 15 đặc trưng luồng mạng
- **Thực hiện cái gì:**
  - Khảo sát các nguy cơ an ninh mạng khi làm việc từ xa trên Wi-Fi quán cà phê và nguyên lý hoạt động của các công cụ quét cổng (`nmap`).
  - Khảo cứu tập dữ liệu chuẩn CIC-IDS2017 (phân bố tập con PortScan và Benign ngày Friday).
  - Chọn lọc và xác lập bộ 15 chiều đặc trưng luồng mạng tối ưu cho thiết bị biên.
- **Thực hiện như thế nào:**
  - Nghiên cứu bài giảng Buổi 1, Buổi 3 môn CE340 và các bài báo khoa học IEEE liên quan.
  - Sử dụng thư viện Pandas và Scikit-Learn phân tích ma trận tương quan, loại bỏ các đặc trưng tính toán phức tạp đòi hỏi nhiều tài nguyên.
  - Tích hợp hàm chuẩn hóa phi tuyến `log1p(x) = ln(1 + x)` trực tiếp trên máy.
- **Dự kiến kết quả:**
  - Báo cáo tổng quan thực tế và cơ sở lý thuyết đề tài.
  - Bản đặc tả kỹ thuật 15 chiều đặc trưng luồng mạng biên (`FEATURE_NAMES_15`).
  - Tập dữ liệu tiền xử lý cân bằng (Balanced Dataset 2,000 mẫu) sẵn sàng cho quá trình huấn luyện.

##### Nội dung 2: Xây dựng module bắt gói tin thời gian thực từ card mạng và module trích xuất đặc trưng luồng (Packet Sniffer & Flow Extractor)
- **Thực hiện cái gì:**
  - Phát triển module bắt gói tin thời gian thực từ giao diện mạng Wi-Fi/Ethernet của máy tính.
  - Xây dựng module quản lý luồng mạng hai chiều và trích xuất vector 15 đặc trưng thống kê.
- **Thực hiện như thế nào:**
  - Lập trình bắt gói tin bằng Scapy với bộ lọc BPF `tcp or udp`.
  - Cấu trúc hàng đợi vòng (Ring Buffer) chống tràn bộ đệm khi lưu lượng mạng tăng cao.
  - Quản lý luồng mạng theo khóa 5-tuple với cơ chế cửa sổ trượt hết hạn 3.0 giây.
  - Tích hợp bộ phát luồng mô phỏng (`simulate_attack_stream`) hỗ trợ kiểm thử tự động tại bàn không cần quyền root (Zero-Privilege Testing).
- **Dự kiến kết quả:**
  - Module `draft/edgeguard-app/src/capture/sniffer.py` bắt gói tin ổn định trên card mạng máy tính.
  - Module `draft/edgeguard-app/src/features/flow_extractor.py` trích xuất chính xác vector `[1, 15]` với độ trễ trích xuất dưới 0.5 ms/flow.

##### Nội dung 3: Thiết kế, huấn luyện mô hình học sâu 1D-CNN và tối ưu hóa lượng tử hóa INT8 ONNX Runtime CPU
- **Thực hiện cái gì:**
  - Thiết kế cấu trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) phân loại luồng mạng.
  - Huấn luyện mô hình cơ sở định dạng FP32 trên PyTorch.
  - Lượng tử hóa mô hình sang định dạng số nguyên 8-bit INT8 và đóng gói bằng chuẩn mở ONNX.
- **Thực hiện như thế nào:**
  - Xây dựng mạng 1D-CNN gọn nhẹ gồm các lớp Conv1D, Batch Normalization, ReLU và Fully Connected.
  - Huấn luyện mô hình cơ sở FP32 với hàm mất mát Cross-Entropy và Adam Optimizer.
  - Chuyển đổi đồ thị tính toán sang chuẩn ONNX tĩnh.
  - Dùng công cụ `onnxruntime.quantization` để lượng tử hóa động sang kiểu `QuantType.QUInt8`.
  - Cấu hình ONNX Runtime CPU chạy luồng đơn tuần tự (`intra_op_num_threads = 1`) để loại bỏ chi phí chuyển ngữ cảnh vi xử lý.
- **Dự kiến kết quả:**
  - Cặp mô hình AI đối chứng: `edgeguard_fp32.onnx` (35.66 KB, 8.626 tham số) và `edgeguard_int8.onnx` (~9 - 12 KB, nén ~3-4x).
  - Mô hình INT8 đạt F1-Score ≥ 95.0%, độ trễ suy luận < 1.50 ms/flow trên CPU.

##### Nội dung 4: Tích hợp hệ thống EdgeGuard NIDS và phát triển giao diện người dùng khay hệ thống (Desktop System Tray UI)
- **Thực hiện cái gì:**
  - Ghép nối toàn bộ các khối chức năng thành một pipeline hoàn chỉnh: Bắt gói → Trích xuất đặc trưng → Suy luận ONNX → Ra quyết định cảnh báo.
  - Xây dựng ứng dụng khay hệ thống (Desktop System Tray UI) trực quan cho người dùng cuối.
- **Thực hiện như thế nào:**
  - Phân tách kiến trúc đa luồng: Luồng Daemon ngầm thực hiện bắt gói và tính toán; luồng chính duy trì biểu tượng khay hệ thống.
  - Bộ quy tắc cảnh báo (Threat Decider): Kích hoạt trạng thái báo động khi số luồng PortScan vượt ngưỡng `syn_alert_threshold = 10` trong cửa sổ giám sát.
  - Biểu tượng trạng thái trực quan: Màu xanh (🟢 SECURE) khi mạng an toàn và màu đỏ (🔴 ALERT) kèm thông báo popup native hiển thị IP kẻ thám sát và cổng bị nhắm tới khi phát hiện xâm nhập.
- **Dự kiến kết quả:**
  - Ứng dụng Desktop EdgeGuard NIDS hoàn chỉnh, vận hành ổn định trên máy tính cá nhân.
  - Mức tiêu thụ RAM thực tế ≤ 10.0 MB và CPU < 1.5%.

##### Nội dung 5: Thực nghiệm đo đạc hiệu năng đối chứng, kiểm thử tấn công thực tế, viết báo cáo học thuật và đóng gói sản phẩm
- **Thực hiện cái gì:**
  - Đo đạc thực nghiệm toàn diện các chỉ số đối chứng giữa bản gốc FP32 và bản tối ưu INT8.
  - Thực hiện kịch bản kiểm thử tấn công quét cổng thật bằng công cụ `nmap`.
  - Soạn thảo trọn bộ hồ sơ học thuật theo quy chuẩn UIT và đóng gói sản phẩm nghiệm thu.
- **Thực hiện như thế nào:**
  - Chạy script đo lường tự động `scripts/measure_latency.py` trên 1,000 mẫu để thu thập bảng số liệu benchmark 4 chỉ số (Latency, Model Size, RAM, CPU).
  - Thiết lập kịch bản thử nghiệm 0 VNĐ tại bàn: Dùng 2 máy cùng mạng Wi-Fi thực hiện quét `nmap -sS` để kiểm chứng khả năng phát hiện live của ứng dụng.
  - Soạn thảo Đề cương chi tiết, Báo cáo tiến độ tuần, Cuốn báo cáo đồ án toàn văn (Word/PDF chuẩn UIT), bộ Slide bảo vệ 16:9 và quay video clip minh chứng đối chứng 5 phút.
  - Kiểm định toàn diện qua bộ công cụ kiểm tra 7 tầng `verify_final.py` và đóng gói tệp bàn giao `submit/25730067_25730013.zip` bằng script `build_submit_package.py`.
- **Dự kiến kết quả:**
  - Bảng số liệu benchmark thực nghiệm định lượng minh chứng rõ ưu thế của mô hình lượng tử hóa INT8.
  - Bộ hồ sơ học thuật đầy đủ, hợp lệ theo quy định của ThS. Phan Đình Duy và Khoa Kỹ thuật Máy tính - UIT.
  - Gói bàn giao nghiệm thu `submit/25730067_25730013.zip` đạt 100% tiêu chuẩn kiểm định tự động.

---

#### 5. Giới hạn của đề tài (Scope)

Phần giới hạn đề tài đóng vai trò là "vòng kim cô" xác lập rõ ranh giới nghiên cứu và cam kết nghiệm thu thực tế của nhóm:

1. **Về phần cứng và nền tảng thực thi:**
   - Đề tài tập trung nghiên cứu trên nền tảng thiết bị cá nhân: Máy tính xách tay hoặc máy tính để bàn (kiến trúc x86_64, ARM64 / Apple Silicon) chạy hệ điều hành macOS, Linux hoặc Windows.
   - Toàn bộ quá trình suy luận AI thực thi **100% trên vi xử lý trung tâm (CPU On-Device)**. Đề tài **tuyệt đối không sử dụng card đồ họa rời (GPU)** hoặc bộ tăng tốc phần cứng đắt tiền (NPU ngoài).
   - **100% Zero-Cloud:** Toàn bộ quá trình xử lý gói tin và suy luận diễn ra hoàn toàn nội bộ trên máy, không truyền bất kỳ dữ liệu, tiêu đề hay thông tin mạng nào ra máy chủ bên ngoài.
   - **100% Zero-Sensor / Zero-Camera:** Không dùng cảm biến vật lý ngoại vi hay camera; tận dụng trực tiếp luồng gói tin từ card mạng (NIC) có sẵn của máy tính.

2. **Về chức năng và phạm vi phát hiện xâm nhập:**
   - Hệ thống tập trung giám sát lưu lượng tại giao diện card mạng cục bộ (Wi-Fi 802.11 hoặc Ethernet) của máy tính cá nhân trong môi trường mạng công cộng (quán cà phê, trà đá vỉa hè, thư viện, trường học).
   - Phạm vi phát hiện tập trung chuyên sâu vào các kỹ thuật **thám sát quét cổng (Port Scanning)** phổ biến: TCP SYN Scan, TCP Connect Scan, TCP Null/FIN Scan; và phân biệt chính xác với lưu lượng làm việc bình thường (Benign: duyệt web HTTP/HTTPS, nghe nhạc, họp online).
   - Đề tài không đi vào các loại tấn công phức tạp khác như tấn công tầng ứng dụng sâu (SQL Injection, XSS), mã độc tệp tin hay lừa đảo phishing.
   - Giới hạn cơ chế can thiệp: Hệ thống hoạt động ở chế độ phát hiện và cảnh báo sớm (Intrusion Detection System - NIDS) qua biểu tượng khay hệ thống và thông báo popup native; hệ thống không can thiệp sâu vào nhân hệ điều hành (không chặn gói tin qua firewall iptables/pf) nhằm đảm bảo sự ổn định tuyệt đối cho kết nối mạng của người dùng.

3. **Về tập dữ liệu nghiên cứu:**
   - Sử dụng tập dữ liệu chuẩn quốc tế CIC-IDS2017 (phân bố tập con tấn công PortScan và Benign ngày Friday) làm dữ liệu huấn luyện và kiểm định cơ sở.
   - Mở rộng kiểm chứng bằng kịch bản quét thực nghiệm tại bàn bằng công cụ `nmap` thật trên mạng Wi-Fi cục bộ.

---

#### 6. Kết quả mong đợi

Sau khi hoàn thành đề tài, nhóm cam kết bàn giao đầy đủ các sản phẩm và kết quả sau:

##### 6.1. Về sản phẩm phần mềm và mô hình AI
- **Cặp mô hình AI nhúng chuẩn ONNX:**
  - Mô hình cơ sở: `edgeguard_fp32.onnx` (định dạng FP32, dung lượng **35.66 KB**, 8.626 tham số, Accuracy 98.75%, F1-Score 0.9876).
  - Mô hình tối ưu hóa biên: `edgeguard_int8.onnx` (định dạng INT8 Quantized, dung lượng **~9 - 12 KB** [nén ~3-4x], F1-Score ≥ **95.0%**, độ trễ suy luận trung bình < **1.50 ms/flow** trên CPU).
- **Ứng dụng giám sát an ninh mạng khay hệ thống (Desktop System Tray NIDS):**
  - Chạy ngầm mượt mà trên hệ điều hành máy tính cá nhân, tự động lắng nghe card mạng và cập nhật trạng thái an ninh thời gian thực.
  - Mức tiêu thụ bộ nhớ RAM cư trú ≤ **10.0 MB** và mức tải CPU < **1.5%**.
  - Cơ chế hiển thị cảnh báo popup native chính xác khi phát hiện các đợt quét cổng từ máy tấn công cùng mạng Wi-Fi.

##### 6.2. Về số liệu thực nghiệm và bằng chứng khoa học
- **Bảng số liệu đối chứng thực nghiệm định lượng:** So sánh đối chứng rõ ràng giữa mô hình gốc FP32 và mô hình lượng tử hóa INT8 theo 4 chỉ số cốt lõi:
  - *Kích thước mô hình (Model Size):* Giảm từ **35.66 KB** xuống **~9 - 12 KB** (nén ~3-4x).
  - *Độ trễ suy luận (Inference Latency):* Đạt mức < 1.50 ms/flow trên CPU thông thường.
  - *Mức tiêu thụ RAM (Resident Memory):* Giữ vững mức ≤ 10.0 MB.
  - *Tỷ lệ tải CPU (CPU Load):* Duy trì dưới 1.5%.
- **Bản ghi hình nghiệm thu thực tế (Video Demo):** Video quay màn hình thời lượng 5 phút chia đôi đối chứng (màn hình tấn công chạy lệnh quét `nmap` và màn hình máy nạn nhân kích hoạt popup cảnh báo tức thời trên khay hệ thống).

##### 6.3. Về hồ sơ tài liệu học thuật và đóng gói bàn giao
- **Trọn bộ tài liệu học thuật theo quy chuẩn UIT:**
  - Bản Đề cương chi tiết đồ án môn học (Word & Markdown).
  - Bảng Kế hoạch thực hiện đồ án 7 tuần (Excel & Markdown).
  - Các bản Báo cáo tiến độ tuần định kỳ (nộp thứ Bảy hàng tuần lên Google Drive Nhóm 6).
  - Cuốn Báo cáo tổng kết đồ án môn học hoàn chỉnh (độ dài 30 - 70 trang, tuân thủ 100% quy chuẩn phông Times New Roman 13pt, dãn dòng 1.3, lề 2-2-3-2 cm).
  - Bộ Slide thuyết trình bảo vệ đồ án chuẩn tỷ lệ 16:9 (10 phút bảo vệ).
- **Mã nguồn và gói nghiệm thu đạt chuẩn:**
  - Toàn bộ mã nguồn được tổ chức theo module rõ ràng, có tài liệu hướng dẫn cài đặt và vượt qua 100% các bài kiểm tra tự động của bộ kiểm định 7 tầng `verify_final.py`.
  - Tệp nén bàn giao chính thức `submit/25730067_25730013.zip` được tự động đóng gói sẵn sàng nộp cho giảng viên hướng dẫn.

---

#### 7. Kế hoạch thực hiện tóm tắt và phân công công việc

##### 7.1. Bảng tiến độ thực hiện dự kiến (Từ 21/10/2026 đến 08/12/2026)

| Tuần | Mốc thời gian | Nội dung công việc chi tiết | Sản phẩm đầu ra dự kiến | Sinh viên phụ trách chính |
| :---: | :---: | :--- | :--- | :---: |
| **Tuần 1** | 21/10 - 27/10/2026 | Khảo sát bài toán Edge AI trong an toàn mạng, lựa chọn đề tài và thành lập nhóm 2 thành viên. | Đề tài được đăng ký thành công trên hệ thống. | Thanh & Cẩm |
| **Tuần 2** | 28/10 - 03/11/2026 | Khảo sát tập dữ liệu CIC-IDS2017, nộp bản tóm tắt đề tài sơ lược (100 từ) lên Moodle. | Hoàn thành nộp Moodle Tuần 2, tệp dữ liệu mẫu. | Thanh & Cẩm |
| **Tuần 3** | 04/11 - 10/11/2026 | Soạn thảo Đề cương chi tiết đồ án (7 mục), thiết lập bảng Kế hoạch thực hiện 7 tuần, đặc tả 15 đặc trưng luồng mạng. | Đề cương chi tiết và File Kế hoạch Excel nộp Drive Nhóm 6. | Thanh & Cẩm |
| **Tuần 4** | 11/11 - 17/11/2026 | Xây dựng pipeline tiền xử lý dữ liệu với hàm log1p; thiết kế và huấn luyện mô hình cơ sở 1D-CNN (FP32). | File mô hình `edgeguard_fp32.onnx`, Báo cáo tiến độ Tuần 4. | Cẩm |
| **Tuần 5** | 18/11 - 24/11/2026 | Thực hiện lượng tử hóa động INT8 (Post-Training Quantization) trên ONNX Runtime; đo đạc độ suy giảm F1-Score. | File mô hình `edgeguard_int8.onnx`, Báo cáo tiến độ Tuần 5. | Cẩm & Thanh |
| **Tuần 6** | 25/11 - 01/12/2026 | Xây dựng module bắt gói tin Scapy Sniffer và hoàn thiện ứng dụng khay hệ thống Desktop System Tray Guard. | Ứng dụng Desktop chạy thời gian thực, Báo cáo tiến độ Tuần 6. | Thanh |
| **Tuần 7** | 02/12 - 08/12/2026 | Tiến hành đo đạc ma trận thực nghiệm 4 chỉ số (Latency, RAM, CPU, Throughput); kiểm thử tấn công nmap thực tế. | Bảng số liệu benchmark đối chứng, Báo cáo tiến độ Tuần 7. | Thanh & Cẩm |
| **Tuần 8-9** | 09/12 - 16/12/2026 | Hoàn thiện cuốn Báo cáo đồ án, thiết kế Slide báo cáo 16:9, quay Video Demo 5 phút, kiểm định và đóng gói ZIP nộp bài. | Cuốn báo cáo, Slide, Video demo và tệp nén `submit/25730067_25730013.zip`. | Cả nhóm |

##### 7.2. Phân công trách nhiệm giữa các thành viên
Nhóm triển khai cơ chế phối hợp chéo linh hoạt (50% - 50% Flexible Cross-Functional Pairing):
- **Đặng Chí Thanh (MSSV: 25730067 - Trưởng nhóm - Đóng góp 50%):**
  - Phụ trách chính: Kiến trúc hệ thống tổng thể, Module bắt gói tin tầng mạng (Scapy Socket Sniffer), cấu trúc Ring Buffer không chặn, Giao diện ứng dụng khay hệ thống (Desktop System Tray UI).
  - Phối hợp: Thiết kế kịch bản kiểm thử tấn công nmap, tự động hóa đóng gói sản phẩm và biên dịch tài liệu học thuật.
- **Bùi Thị Mỷ Cẩm (MSSV: 25730013 - Thành viên chính - Đóng góp 50%):**
  - Phụ trách chính: Khảo sát và tiền xử lý dữ liệu CIC-IDS2017, chuẩn hóa đặc trưng phi tuyến log1p, thiết kế và huấn luyện mô hình 1D-CNN FP32, lượng tử hóa INT8 trên ONNX Runtime.
  - Phối hợp: Đo đạc ma trận benchmark đối chứng, phân tích độ suy giảm F1-Score, soạn thảo báo cáo đồ án và slide thuyết trình.

---

### XÁC NHẬN CỦA CÁN BỘ HƯỚNG DẪN VÀ SINH VIÊN

| CÁN BỘ HƯỚNG DẪN<br>*(Ký tên và ghi rõ họ tên)* | TP. Hồ Chí Minh, ngày 04 tháng 11 năm 2026<br>**ĐẠI DIỆN SINH VIÊN THỰC HIỆN**<br>*(Ký tên và ghi rõ họ tên)* |
| :---: | :---: |
| <br><br><br><br>**ThS. Phan Đình Duy** | <br><br><br><br>**Đặng Chí Thanh** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Bùi Thị Mỷ Cẩm** |
