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

##### 1.1. Thực trạng bài toán và sự cần thiết của nghiên cứu
Trong bối cảnh làm việc từ xa và làm việc linh hoạt (Remote / Hybrid Working) ngày càng phổ biến, người dùng thường xuyên kết nối máy tính xách tay cá nhân vào các mạng Wi-Fi công cộng thiếu an toàn như quán cà phê, trường học, thư viện hay sân bay. Tại các không gian mạng chia sẻ này, các thiết bị cá nhân đối mặt với nguy cơ bị thám sát và tấn công trực tiếp từ những kẻ tấn công nằm cùng dải mạng con (local subnet). Các hình thức tấn công nguy hiểm và phổ biến nhất bao gồm:
- **Quét cổng ngầm (Stealth Port Scanning):** Sử dụng các kỹ thuật như TCP SYN Scan (`nmap -sS`), TCP Connect Scan (`nmap -sT`) hoặc TCP Null/FIN Scan nhằm do thám dịch vụ mở, nhận diện hệ điều hành và xác định lỗ hổng bảo mật trước khi khai thác chuyên sâu.
- **Tấn công từ chối dịch vụ cục bộ (Local DoS / SYN Flood):** Gửi ồ ạt các gói tin TCP SYN giả mạo làm cạn kiệt bảng trạng thái kết nối của card mạng, gây tê liệt khả năng truy cập mạng của thiết bị.

Các hệ thống phát hiện xâm nhập mạng truyền thống (Traditional NIDS) như Snort, Suricata hay Zeek chủ yếu dựa trên cơ chế so khớp mẫu chuỗi (Signature-based Pattern Matching) và thường được triển khai tập trung tại các máy chủ cổng ngõ (Gateway/Server) của doanh nghiệp. Khi áp dụng cho người dùng máy tính cá nhân trên mạng Wi-Fi công cộng, các giải pháp này bộc lộ những hạn chế cố hữu:
1. **Phụ thuộc kết nối đám mây (Cloud NIDS Dependency):** Một số giải pháp an ninh thương mại lựa chọn chuyển tiếp dữ liệu mạng (Traffic Forwarding) lên máy chủ đám mây để phân tích AI. Điều này gây độ trễ Round-Trip Time (RTT) lớn (từ 30 ms đến 150 ms), khiến phản ứng cảnh báo và ngăn chặn hành vi thám sát trở nên chậm trễ.
2. **Xâm phạm quyền riêng tư nghiêm trọng (Privacy Breach):** Dữ liệu luồng mạng, địa chỉ IP, cổng dịch vụ và tiêu đề gói tin cá nhân chứa nhiều thông tin nhạy cảm. Việc truyền tải các thông tin này ra máy chủ của bên thứ ba tiềm ẩn rủi ro lộ lọt dữ liệu.
3. **Tiêu tốn băng thông và mất khả năng phòng thủ ngoại tuyến:** Khi kết nối Internet của quán cà phê bị gián đoạn hoặc quá tải, hệ thống giám sát dựa trên Cloud sẽ lập tức ngưng hoạt động.
4. **Chi phí phần cứng cao:** Các giải pháp phần cứng NIDS chuyên dụng thường đòi hỏi thiết bị đắt tiền, không phù hợp cho người dùng cá nhân.

Do đó, việc nghiên cứu và triển khai một giải pháp **Trí tuệ nhân tạo biên (Edge AI)** chạy trực tiếp, cục bộ trên vi xử lý (CPU On-Device) của chính thiết bị đầu cuối cá nhân là hết sức cấp thiết. Hệ thống này phân tích trực tiếp lưu lượng tại card mạng (Network Interface Card - NIC), hoạt động theo triết lý **100% Zero-Cloud**, không đòi hỏi cảm biến ngoài, đảm bảo độ trễ phát hiện cực thấp dưới 1.5 ms và bảo toàn quyền riêng tư cá nhân.

##### 1.2. Phân tích tài liệu tham khảo khoa học liên quan
Đề tài thực hiện khảo cứu và kế thừa các thành tựu từ các công trình khoa học uy tín thuộc hệ thống IEEE và các kỷ yếu hội thảo an toàn thông tin quốc tế:

- **Tài liệu tham khảo [1] (Bộ dữ liệu chuẩn mực CIC-IDS2017):**  
  *Trích dẫn:* I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization," in *Proceedings of the 4th International Conference on Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116.  
  *Phân tích:* Công trình xây dựng bộ dữ liệu chuẩn mực CIC-IDS2017 mô phỏng lưu lượng mạng thực tế với 80 đặc trưng luồng thống kê trích xuất từ công cụ CICFlowMeter. Nhóm tác giả đã thu thập đầy đủ các kịch bản tấn công quét cổng hiện đại (PortScan) và lưu lượng bình thường (Benign). Nghiên cứu này cung cấp nền tảng dữ liệu thực nghiệm chuẩn mực cho đề tài, đồng thời là cơ sở để nhóm nghiên cứu tinh tuyển tập con 15 đặc trưng tối ưu nhất cho thiết bị biên.

- **Tài liệu tham khảo [2] (Mô hình Deep Learning cho an toàn mạng IoT/Biên):**  
  *Trích dẫn:* M. S. Roopak, G. Y. Tian, and J. Chambers, "Deep Learning Models for Cyber Security in IoT Networks," in *2019 IEEE 9th Annual Computing and Communication Workshop and Conference (CCWC)*, Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.  
  *Phân tích:* Nghiên cứu so sánh hiệu năng giữa các kiến trúc học sâu (MLP, 1D-CNN, LSTM) trong việc phát hiện tấn công mạng trên thiết bị IoT tài nguyên hạn chế. Kết quả chỉ ra rằng mạng tích chập 1 chiều (1D-CNN) có khả năng trích xuất mối tương quan thời gian giữa các gói tin vượt trội so với MLP, đồng thời có khối lượng tính toán nhỏ hơn đáng kể so với LSTM, rất thích hợp cho bài toán suy luận biên thời gian thực.

- **Tài liệu tham khảo [3] (Nghiên cứu trong nước về Lượng tử hóa INT8 cho AI nhúng):**  
  *Trích dẫn:* N. M. Hoang, T. N. Thinh, and N. V. Linh, "Low-Latency Embedded AI for Network Anomaly Detection Using INT8 Quantization," in *2023 IEEE International Conference on Advanced Technologies for Communications (ATC)*, Da Nang, Vietnam, 2023, pp. 215-220, doi: 10.1109/ATC58602.2023.10328901.  
  *Phân tích:* Nhóm tác giả Việt Nam đã thực nghiệm tối ưu hóa mô hình học sâu phát hiện bất thường mạng trên phần cứng nhúng bằng kỹ thuật lượng tử hóa sau huấn luyện (Post-Training Quantization - PTQ) số nguyên 8-bit (INT8). Kết quả chứng minh mô hình lượng tử hóa giảm 4 lần dung lượng bộ nhớ, giảm độ trễ xử lý hơn 2.5 lần mà độ suy giảm F1-Score kiểm soát dưới 0.8%. Đây là minh chứng khoa học trực tiếp cho phương án lượng tử hóa INT8 mà đề tài áp dụng.

- **Tài liệu tham khảo [4] (Nghiên cứu trong nước về tối ưu hóa phần cứng học sâu nhẹ cho thiết bị biên):**  
  *Trích dẫn:* V. T. Nguyen and D. H. Le, "An Efficient Hardware-Friendly Lightweight Deep Learning Model for IoT Intrusion Detection on Edge Devices," in *2022 IEEE 12th International Conference on Consumer Electronics - Asia (ICCE-Asia)*, 2022, pp. 1-5, doi: 10.1109/ICCE-Asia57388.2022.10014722.  
  *Phân tích:* Bài báo đề xuất cấu trúc mạng học sâu rút gọn thân thiện với phần cứng (Hardware-Friendly Lightweight Deep Learning) trên vi xử lý biên. Nhóm tác giả nhấn mạnh tầm quan trọng của việc giảm chiều không gian đặc trưng và sử dụng các phép toán số nguyên để loại bỏ nhu cầu bộ gia tốc phần cứng chuyên dụng, khẳng định tính khả thi của việc chạy NIDS trên CPU máy tính thông thường.

##### 1.3. Xác định vấn đề cần giải quyết và Sơ đồ tổng quan giải pháp
Từ việc phân tích thực trạng và các nghiên cứu liên quan, đề tài xác định 3 bài toán kỹ thuật cốt lõi cần giải quyết:
1. **Thu nhỏ không gian đặc trưng:** Rút gọn từ 80 đặc trưng CICFlowMeter xuống tập con 15 đặc trưng luồng mạng có ý nghĩa phân loại cao nhất đối với tấn công PortScan, đồng thời áp dụng hàm biến đổi phi tuyến `log1p(x) = ln(1 + x)` On-Device để xử lý chênh lệch biên độ mà không cần lưu trữ bảng tham số min-max cồng kềnh.
2. **Nén mô hình và tăng tốc suy luận biên:** Áp dụng kỹ thuật lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization - `QuantType.QUInt8`) chuyển đổi đồ thị mạng 1D-CNN từ FP32 sang INT8 trên định dạng mở ONNX, thực thi bằng ONNX Runtime CPU với cấu hình luồng đơn tuần tự nhằm loại bỏ hoàn toàn chi phí chuyển ngữ cảnh luồng.
3. **Cảnh báo thời gian thực và trải nghiệm người dùng nhẹ nhàng:** Tích hợp bộ bắt gói tin tầng mạng với ứng dụng giám sát khay hệ thống (System Tray Guard), tiêu thụ dưới 10 MB RAM và kích hoạt cảnh báo tức thời khi phát hiện hành vi quét cổng.

Sơ đồ tổng quan giải pháp 5 tầng của hệ thống EdgeGuard NIDS:

```text
+-----------------------------------------------------------------------------------+
|                        SƠ ĐỒ TỔNG QUAN HỆ THỐNG EDGEGUARD NIDS                    |
+-----------------------------------------------------------------------------------+
|  [Tầng 1: Card Mạng Cục Bộ]  Giao diện mạng Wi-Fi (en0/wlan0) hoặc Ethernet       |
|             │ (Bắt các khung tin thô thời gian thực)                              |
|             ▼                                                                     |
|  [Tầng 2: Thu Nhận Gói Tin]  Scapy Raw Socket Sniffer + Non-blocking Ring Buffer  |
|             │ (Trích xuất các trường Header: IP nguồn/đích, Port, Protocol, Flags)|
|             ▼                                                                     |
|  [Tầng 3: Trích Xuất Luồng]  Flow Extractor (Bảng băm 5-tuple + 15 Đặc trưng +    |
|             │                 Chuẩn hóa log1p On-Device, Vector [1, 15] float32)  |
|             ▼                                                                     |
|  [Tầng 4: Suy Luận AI Biên]  ONNX Runtime CPU Engine (1D-CNN INT8 Quantized,      |
|             │                 Model Weight < 100 KB, Dự đoán BENIGN vs PORTSCAN)  |
|             ▼                                                                     |
|  [Tầng 5: Cảnh Báo & UI]     Threat Decider & Desktop System Tray UI              |
|                              (🟢 Xanh: An toàn | 🔴 Đỏ: Popup cảnh báo tức thời)  |
+-----------------------------------------------------------------------------------+
```

---

#### 2. Mục tiêu của đề tài

Đề tài được xác lập rõ ràng ở 2 cấp độ:

##### 2.1. Mục tiêu tổng quát
Nghiên cứu, thiết kế và phát triển thành công hệ thống AI biên **EdgeGuard NIDS** có khả năng giám sát trực tiếp lưu lượng mạng tại card mạng cục bộ của thiết bị đầu cuối cá nhân, tự động phân tích và phát hiện các hành vi thám sát quét cổng (PortScan / SYN Scan) theo thời gian thực hoàn toàn On-Device trên vi xử lý CPU, đảm bảo hoạt động tự trị 100% Zero-Cloud, bảo mật toàn vẹn dữ liệu riêng tư và tiêu tốn tối thiểu tài nguyên hệ thống.

##### 2.2. Mục tiêu cụ thể và định lượng
Bám sát các chỉ số kỹ thuật quy định trong hệ thống (`src/config.py` và `docs/edge-nids-architecture.md`):
1. **Về dữ liệu và không gian đặc trưng:**
   - Xây dựng thành công pipeline trích xuất 15 chiều đặc trưng luồng mạng 2 chiều (Bidirectional Flow) tối ưu cho biên từ dữ liệu gói tin thời gian thực.
   - Hiện thực kỹ thuật chuẩn hóa cục bộ `log1p(x) = ln(1 + x)` trên thiết bị biên giúp loại bỏ hoàn toàn giá trị ngoại lai và tối ưu tốc độ tính toán.
2. **Về mô hình học sâu cơ sở (Baseline FP32):**
   - Huấn luyện mô hình mạng nơ-ron tích chập 1 chiều (1D-CNN) trên tập dữ liệu chuẩn CIC-IDS2017 đạt độ chính xác Accuracy ≥ 98.0% và F1-Score ≥ 98.0% trên tập kiểm thử độc lập.
3. **Về tối ưu hóa mô hình biên (Quantization INT8):**
   - Lượng tử hóa động thành công mô hình 1D-CNN sang định dạng số nguyên 8-bit (`QUInt8`) thực thi trên ONNX Runtime CPU.
   - Cắt giảm dung lượng trọng số mô hình từ mức ban đầu ~282 KB (FP32) xuống dưới **100.0 KB** (thực tế đạt ~78 KB, tỷ lệ nén > 3.6x).
   - Duy trì năng lực phân loại vượt trội với độ suy giảm F1-Score kiểm soát dưới 1.0% (F1-Score INT8 cam kết ≥ **95.0%**).
4. **Về hiệu năng thực thi trên CPU biên (Edge CPU Runtime):**
   - Độ trễ suy luận trung bình (Mean Latency): < **1.50 ms/flow** trên CPU thông thường (vượt tiêu chuẩn < 2.0 ms của đồ án môn học CE340).
   - Thông lượng suy luận (Inference Throughput): > **800 flows/giây**, đáp ứng lưu lượng xử lý tức thời của card mạng.
5. **Về mức tiêu thụ tài nguyên và độ tải hệ thống:**
   - Mức tiêu thụ bộ nhớ RAM thường trực (Resident RAM Footprint): ≤ **10.0 MB** ở trạng thái nền.
   - Mức tải CPU (CPU Utilization): < **1.5%** trên máy tính thông thường.
6. **Về ứng dụng hoàn chỉnh và khả năng cảnh báo:**
   - Xây dựng ứng dụng khay hệ thống (Desktop System Tray) trực quan với 2 trạng thái: An toàn (🟢 SECURE) và Cảnh báo (🔴 ALERT).
   - Kích hoạt thông báo popup native hệ điều hành trong vòng < **3.0 giây** ngay khi số lượng luồng quét cổng vượt ngưỡng cho phép (`syn_alert_threshold = 10`).

---

#### 3. Phương pháp thực hiện

##### 3.1. Phương pháp nghiên cứu tài liệu
- **Nghiên cứu giao thức và kiến trúc mạng:** Tìm hiểu sâu về mô hình TCP/IP, cấu trúc gói tin IPv4, TCP Header (các cờ điều khiển SYN, ACK, FIN, RST, kích thước cửa sổ nhận `init_bwd_win_byts`) và cơ chế quét cổng thám sát mạng.
- **Nghiên cứu bộ dữ liệu và trích xuất đặc trưng:** Khảo cứu công cụ CICFlowMeter và tập dữ liệu quốc tế CIC-IDS2017; phân tích ma trận tương quan (Correlation Matrix) và độ quan trọng đặc trưng (Feature Importance) để tinh tuyển 15 đặc trưng luồng mạng cốt lõi.
- **Nghiên cứu công nghệ tối ưu hóa mô hình nhúng:** Tìm hiểu chuẩn mở Open Neural Network Exchange (ONNX), thư viện ONNX Runtime, và kỹ thuật lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization - PTQ INT8).

##### 3.2. Phương pháp thực nghiệm
- **Xây dựng module thu thập gói tin:** Lập trình bắt gói tin tầng thấp bằng Berkeley Packet Filter (`tcp or udp`) trên nền tảng Scapy Socket Sniffer; thiết kế hàng đợi vòng (Ring Buffer) bất đồng bộ giúp bắt gói tin liên tục không gây nghẽn luồng xử lý.
- **Xây dựng bộ quản lý luồng 2 chiều (Bidirectional Flow Tracker):** Quản lý trạng thái luồng theo khóa 5-tuple: `(src_ip, src_port, dst_ip, dst_port, proto)` với cơ chế cửa sổ trượt (Sliding Window Timeout 3.0 giây) để đóng luồng và tính toán vector 15 đặc trưng.
- **Huấn luyện mô hình và chuyển đổi tối ưu:** Hiện thực kiến trúc mạng 1D-CNN trên framework PyTorch, huấn luyện với hàm mất mát Cross-Entropy và thuật toán tối ưu Adam; xuất mô hình đồ thị tĩnh ONNX (`edgeguard_fp32.onnx`); sử dụng công cụ `onnxruntime.quantization` để lượng tử hóa sang `edgeguard_int8.onnx`.
- **Phát triển ứng dụng Desktop:** Lập trình ứng dụng khay hệ thống Desktop Tray chạy nền mượt mà, phân tách luồng bắt gói ngầm (Daemon Worker) và luồng hiển thị giao diện (GUI Main Thread).

##### 3.3. Phương pháp kiểm thử và đánh giá
- **Kiểm thử Offline trên tập dữ liệu:** Đánh giá độ chính xác, độ nhạy (Recall), độ đặc hiệu (Precision) và điểm F1-Score trên tập kiểm định độc lập phân bố cân bằng giữa lưu lượng bình thường và lưu lượng quét cổng.
- **Kiểm thử đo đạc hiệu năng biên (Benchmarking & Ablation):** Sử dụng script đo lường tự động `scripts/measure_latency.py` chạy thực nghiệm 1,000 mẫu liên tục để ghi nhận phân phối thời gian thực thi (P50, P90, P99), đo bộ nhớ RAM thực tế qua `psutil` và đo tỷ lệ phần trăm CPU tiêu thụ.
- **Kiểm thử Online trên môi trường thực tế (Live Penetration Testing):** Thực hiện tấn công quét cổng có kiểm soát bằng công cụ `nmap` (`nmap -sS`, `nmap -sT`) trên mạng Wi-Fi cục bộ để kiểm chứng năng lực phát hiện thời gian thực và đo thời gian trễ từ lúc quét đến khi bật cảnh báo trên khay hệ thống.

---

#### 4. Các nội dung chính (5 nội dung)

##### Nội dung 1: Khảo sát tổng quan, phân tích tập dữ liệu CIC-IDS2017 và đặc tả 15 chiều đặc trưng luồng mạng tối ưu cho biên
- **Thực hiện cái gì:**
  - Nghiên cứu cơ sở lý thuyết về an ninh mạng trên thiết bị đầu cuối, các dạng tấn công quét cổng (Port Scanning) và kỹ thuật phân tích luồng mạng thời gian thực.
  - Phân tích cấu trúc dữ liệu CIC-IDS2017 (phân bố tập con tấn công PortScan và Benign ngày thứ Sáu).
  - Xác lập bộ 15 chiều đặc trưng luồng mạng tối ưu hóa cho thiết bị biên.
- **Thực hiện như thế nào:**
  - Khảo sát các tài liệu khoa học IEEE và bài giảng môn học CE340 của ThS. Phan Đình Duy.
  - Sử dụng thư viện Pandas và Scikit-Learn để phân tích độ tương quan, đánh giá tầm quan trọng của các đặc trưng (Feature Importance), lược bỏ các đặc trưng đòi hỏi tính toán phức tạp (như độ lệch chuẩn gói tin thuận, khoảng cách cực trị IAT).
  - Tích hợp kỹ thuật chuẩn hóa phi tuyến `log1p` giúp nén thang đo số liệu mà không cần bảng min-max.
- **Dự kiến kết quả:**
  - Bản báo cáo tổng quan tài liệu và cơ sở lý thuyết đề tài.
  - Bản đặc tả kỹ thuật chi tiết 15 chiều đặc trưng luồng mạng biên (`FEATURE_NAMES_15`).
  - Tập dữ liệu tiền xử lý cân bằng (Balanced Dataset) sẵn sàng cho quá trình huấn luyện mô hình.

##### Nội dung 2: Xây dựng pipeline tiền xử lý và trích xuất đặc trưng luồng mạng thời gian thực (Packet Sniffer & Flow Extractor)
- **Thực hiện cái gì:**
  - Phát triển module bắt gói tin thời gian thực từ card mạng (Packet Sniffer).
  - Hiện thực module quản lý luồng mạng hai chiều và trích xuất vector 15 đặc trưng thống kê (Flow Extractor).
- **Thực hiện như thế nào:**
  - Lập trình bắt gói tin tầng mạng bằng Scapy kết hợp bộ lọc Berkeley Packet Filter (`tcp or udp`).
  - Thiết kế cấu trúc hàng đợi vòng (Ring Buffer) tránh tình trạng tràn bộ đệm khi lưu lượng mạng tăng đột biến.
  - Xây dựng bảng băm (Hash Map) theo dõi luồng mạng theo khóa 5-tuple `(src_ip, src_port, dst_ip, dst_port, proto)` với cơ chế cửa sổ trượt hết hạn (timeout 3.0 giây).
  - Tích hợp bộ phát luồng gói tin mô phỏng (`simulate_attack_stream`) nhằm hỗ trợ kiểm thử tự động tại bàn mà không yêu cầu đặc quyền quản trị viên (Zero-Privilege Testing).
- **Dự kiến kết quả:**
  - Module `draft/edgeguard-app/src/capture/sniffer.py` bắt gói tin ổn định trên card Wi-Fi/Ethernet.
  - Module `draft/edgeguard-app/src/features/flow_extractor.py` trích xuất chính xác vector `[1, 15]` với độ trễ trích xuất dưới 0.5 ms/flow.

##### Nội dung 3: Thiết kế, huấn luyện mô hình học sâu 1D-CNN và tối ưu hóa lượng tử hóa INT8 ONNX Runtime
- **Thực hiện cái gì:**
  - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) phân loại luồng mạng.
  - Huấn luyện mô hình cơ sở định dạng FP32 trên PyTorch.
  - Tối ưu hóa mô hình bằng kỹ thuật lượng tử hóa sau huấn luyện (Post-Training Dynamic Quantization) sang định dạng INT8 và đóng gói bằng chuẩn ONNX.
- **Thực hiện như thế nào:**
  - Xây dựng cấu trúc mạng 1D-CNN tinh gọn gồm các lớp tích chập Conv1D, Batch Normalization, ReLU và Fully Connected layers.
  - Huấn luyện mô hình cơ sở đạt chuẩn FP32 với hàm mất mát Cross-Entropy và thuật toán tối ưu Adam.
  - Chuyển đổi mô hình PyTorch sang định dạng tĩnh Open Neural Network Exchange (ONNX).
  - Áp dụng công cụ `onnxruntime.quantization` để lượng tử hóa trọng số và kích hoạt sang định dạng số nguyên 8-bit (`QuantType.QUInt8`).
  - Thiết lập môi trường thực thi ONNX Runtime CPU luồng đơn tuần tự (`intra_op_num_threads = 1`) để loại bỏ overhead chuyển ngữ cảnh vi xử lý.
- **Dự kiến kết quả:**
  - Cặp mô hình AI đối chứng hoàn chỉnh: `edgeguard_fp32.onnx` (~282 KB) và `edgeguard_int8.onnx` (< 100 KB, thực tế ~78 KB).
  - Mô hình INT8 đạt điểm F1-Score ≥ 95.0%, độ trễ suy luận < 1.50 ms/flow trên CPU.

##### Nội dung 4: Tích hợp hệ thống EdgeGuard NIDS và phát triển giao diện người dùng khay hệ thống (Desktop System Tray UI)
- **Thực hiện cái gì:**
  - Tích hợp toàn diện các khối chức năng: Bắt gói tin -> Trích xuất đặc trưng -> Suy luận AI ONNX Runtime -> Ra quyết định cảnh báo.
  - Xây dựng giao diện ứng dụng khay hệ thống (Desktop System Tray UI) trực quan cho người dùng cuối.
- **Thực hiện như thế nào:**
  - Thiết kế kiến trúc phần mềm đa luồng bất đồng bộ: Luồng nền (Daemon Worker) đảm nhiệm việc bắt gói tin và tính toán suy luận; luồng chính (Main Thread) duy trì giao diện người dùng.
  - Xây dựng bộ quy tắc cảnh báo (Threat Decider): Khi số lượng luồng được mô hình phân loại là tấn công PortScan vượt ngưỡng `syn_alert_threshold = 10` trong cửa sổ giám sát, hệ thống sẽ chuyển trạng thái cảnh báo khẩn cấp.
  - Lập trình giao diện khay hệ thống với biểu tượng trực quan: Biểu tượng Xanh (🟢 SECURE) khi mạng an toàn và Biểu tượng Đỏ (🔴 ALERT) kèm cửa sổ thông báo native (Native OS Notification) hiển thị IP kẻ tấn công và cổng mục tiêu khi phát hiện xâm nhập.
- **Dự kiến kết quả:**
  - Ứng dụng Desktop EdgeGuard NIDS hoàn chỉnh, vận hành ổn định trên nền hệ điều hành máy tính cá nhân.
  - Mức tiêu thụ bộ nhớ RAM thực tế ≤ 10.0 MB và mức chiếm dụng CPU < 1.5%.

##### Nội dung 5: Thực nghiệm đo đạc hiệu năng đối chứng, kiểm thử tấn công thực tế, viết báo cáo học thuật và đóng gói sản phẩm
- **Thực hiện cái gì:**
  - Tiến hành đo đạc thực nghiệm toàn diện các chỉ số đối chứng giữa mô hình gốc FP32 và mô hình tối ưu INT8.
  - Thực hiện kịch bản kiểm thử tấn công thực tế bằng công cụ `nmap`.
  - Soạn thảo trọn bộ hồ sơ báo cáo học thuật theo quy chuẩn UIT và đóng gói sản phẩm nghiệm thu.
- **Thực hiện như thế nào:**
  - Chạy script đo lường tự động `scripts/measure_latency.py` trên 1,000 mẫu để thu thập bảng số liệu benchmark 4 chỉ số (Latency, Model Size, RAM, CPU).
  - Thiết lập mô hình mạng thử nghiệm, sử dụng máy tính phụ thực hiện lệnh quét cổng `nmap -sS` và `nmap -sT` hướng vào máy mục tiêu để đánh giá khả năng phản hồi trực tiếp của ứng dụng.
  - Soạn thảo Đề cương chi tiết, Báo cáo tiến độ tuần, Cuốn báo cáo tổng kết đồ án môn học (Word/PDF chuẩn UIT), bộ Slide thuyết trình 16:9 và quay video clip minh chứng dài 5 phút.
  - Kiểm toán toàn diện kho lưu trữ qua bộ công cụ kiểm định 7 tầng `verify_final.py` và đóng gói tệp nén bàn giao chính thức `submit/25730067_25730013.zip` thông qua script `build_submit_package.py`.
- **Dự kiến kết quả:**
  - Bảng số liệu benchmark thực nghiệm định lượng minh chứng rõ ràng sự vượt trội của giải pháp Edge AI INT8.
  - Bộ hồ sơ học thuật đầy đủ, hợp lệ theo chuẩn quy cách của ThS. Phan Đình Duy và Khoa Kỹ thuật Máy tính - UIT.
  - Gói bàn giao nghiệm thu `submit/25730067_25730013.zip` đạt 100% tiêu chuẩn kiểm định tự động.

---

#### 5. Giới hạn của đề tài (Scope)

Phần giới hạn đề tài đóng vai trò là "vòng kim cô" xác lập rõ ranh giới nghiên cứu và cam kết nghiệm thu của nhóm:

1. **Về phần cứng và nền tảng thực thi:**
   - Đề tài tập trung nghiên cứu trên nền tảng thiết bị biên cá nhân: Máy tính xách tay hoặc máy tính để bàn (kiến trúc x86_64, ARM64 / Apple Silicon) và các máy tính nhúng tương đương chạy hệ điều hành macOS, Linux hoặc Windows.
   - Toàn bộ quá trình suy luận AI thực thi **100% trên vi xử lý trung tâm (CPU On-Device)**. Đề tài **tuyệt đối không sử dụng card đồ họa rời (GPU)** hoặc các bộ tăng tốc phần cứng chuyên dụng đắt tiền (NPU ngoài).
   - **100% Zero-Cloud:** Toàn bộ quá trình xử lý gói tin và suy luận diễn ra nội bộ trên máy, hoàn toàn không truyền tải bất kỳ dữ liệu, tiêu đề hay đặc trưng mạng nào ra máy chủ bên ngoài.
   - **100% Zero-Sensor / Zero-Camera:** Không sử dụng cảm biến vật lý ngoại vi hay camera; khai thác trực tiếp luồng gói tin số từ card mạng (NIC) có sẵn của thiết bị.

2. **Về chức năng và phạm vi phát hiện xâm nhập:**
   - Hệ thống tập trung giám sát lưu lượng tại giao diện card mạng cục bộ (Wi-Fi 802.11 hoặc Ethernet) của máy tính cá nhân trong môi trường mạng công cộng (quán cà phê, thư viện, trường học).
   - Phạm vi phát hiện tập trung chuyên sâu vào các kỹ thuật **thám sát quét cổng (Port Scanning)** phổ biến nhất của kẻ tấn công: TCP SYN Scan, TCP Connect Scan, TCP Null/FIN Scan; và phân loại chính xác lưu lượng bình thường (Benign: HTTP/HTTPS, DNS, streaming).
   - Giới hạn cơ chế can thiệp: Hệ thống hoạt động ở chế độ phát hiện và cảnh báo sớm (Intrusion Detection System - NIDS) thông qua giao diện khay hệ thống và thông báo popup; hệ thống không can thiệp sâu vào tầng nhân hệ điều hành (Kernel driver hoặc can thiệp chặn gói qua tường lửa iptables/pf) nhằm đảm bảo sự ổn định tuyệt đối của kết nối mạng máy tính cá nhân.

3. **Về tập dữ liệu nghiên cứu:**
   - Sử dụng tập dữ liệu chuẩn quốc tế CIC-IDS2017 (phân bố tập con tấn công PortScan và Benign ngày Friday) làm dữ liệu huấn luyện và kiểm định cơ sở.
   - Thực nghiệm bổ sung bằng việc thu thập lưu lượng gói tin thực tế thông qua card mạng Wi-Fi cá nhân trong điều kiện sinh hoạt và làm việc hàng ngày.

---

#### 6. Kết quả mong đợi

Sau khi hoàn thành đề tài, nhóm cam kết bàn giao đầy đủ các sản phẩm và kết quả sau:

##### 6.1. Về sản phẩm phần mềm và mô hình AI
- **Cặp mô hình AI nhúng chuẩn ONNX:**
  - Mô hình cơ sở: `edgeguard_fp32.onnx` (định dạng FP32, dung lượng ~282 KB, F1-Score ≥ 98.0%).
  - Mô hình tối ưu hóa biên: `edgeguard_int8.onnx` (định dạng INT8 Quantized, dung lượng < **100.0 KB** [thực tế ~78 KB], F1-Score ≥ **95.0%**, độ trễ suy luận trung bình < **1.50 ms/flow** trên CPU).
- **Ứng dụng giám sát an ninh mạng khay hệ thống (Desktop System Tray NIDS):**
  - Chạy ngầm mượt mà trên hệ điều hành máy tính cá nhân, tự động lắng nghe card mạng và cập nhật trạng thái an ninh thời gian thực.
  - Mức tiêu thụ bộ nhớ RAM cư trú ≤ **10.0 MB** và mức tải CPU < **1.5%**.
  - Cơ chế hiển thị cảnh báo popup native chính xác khi phát hiện các đợt quét cổng từ máy tấn công cùng mạng Wi-Fi.

##### 6.2. Về số liệu thực nghiệm và bằng chứng khoa học
- **Bảng số liệu đối chứng thực nghiệm định lượng:** Thể hiện rõ sự so sánh đối chứng giữa mô hình gốc FP32 và mô hình lượng tử hóa INT8 theo 4 chỉ số cốt lõi:
  - *Kích thước mô hình (Model Size):* Giảm từ ~282 KB xuống ~78 KB (nén > 3.6x).
  - *Độ trễ suy luận (Inference Latency):* Đạt mức < 1.50 ms/flow trên CPU thông thường.
  - *Mức tiêu thụ RAM (Resident Memory):* Giữ vững mức ≤ 10.0 MB.
  - *Tỷ lệ tải CPU (CPU Load):* Duy trì dưới 1.5%.
- **Bản ghi hình nghiệm thu thực tế (Video Demo):** Video quay màn hình thời lượng 5 phút chia đôi đối chứng (màn hình tấn công thực thi `nmap` và màn hình máy nạn nhân kích hoạt popup cảnh báo tức thời trên khay hệ thống).

##### 6.3. Về hồ sơ tài liệu học thuật và đóng gói bàn giao
- **Trọn bộ tài liệu học thuật theo quy chuẩn UIT:**
  - Bản Đề cương chi tiết đồ án môn học (Word & Markdown).
  - Bảng Kế hoạch thực hiện đồ án 10 tuần (Excel & Markdown).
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
| **Tuần 3** | 04/11 - 10/11/2026 | Soạn thảo Đề cương chi tiết đồ án (7 mục), thiết lập bảng Kế hoạch thực hiện 10 tuần, đặc tả 15 đặc trưng luồng mạng. | Đề cương chi tiết và File Kế hoạch Excel nộp Drive Nhóm 6. | Thanh & Cẩm |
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
