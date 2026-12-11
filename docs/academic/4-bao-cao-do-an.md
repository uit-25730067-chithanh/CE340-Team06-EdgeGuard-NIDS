<!--
Bản nguồn báo cáo đồ án CE340 (Phase 09). Sinh Word từ biểu mẫu docs/templates/4_mau_bao_cao_do_an.docx.
Quy ước: "# Chương n." là Heading 1, "# TIÊU ĐỀ" không có chữ Chương là tiêu đề không đánh số (Title), "## n.m." Heading 2, "### n.m.k." Heading 3; dòng "[[Hình n.k: chú thích | đường dẫn]]" là hình; dòng "Bảng n.k: chú thích" ngay trước bảng Markdown là chú thích bảng; "[^n]" và "[^n]: ..." là footnote Word.
Bìa: đơn vị "KHOA KHOA HỌC MÁY TÍNH", kèm logo UIT và dòng "CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO" (Bold, 14pt); khớp 10 section theo biểu mẫu.
-->

# DANH MỤC TỪ VIẾT TẮT

| Từ viết tắt | Tiếng Anh | Nghĩa tiếng Việt |
|:---|:---|:---|
| 1D-CNN | One-Dimensional Convolutional Neural Network | Mạng nơ-ron tích chập một chiều |
| AI | Artificial Intelligence | Trí tuệ nhân tạo |
| BPF | Berkeley Packet Filter | Bộ lọc gói tin Berkeley |
| CPU | Central Processing Unit | Bộ xử lý trung tâm |
| FP32 | 32-bit Floating Point | Số thực dấu phẩy động 32 bit |
| FPR | False Positive Rate | Tỷ lệ báo nhầm |
| GPU | Graphics Processing Unit | Bộ xử lý đồ họa |
| IDS, NIDS | (Network) Intrusion Detection System | Hệ thống phát hiện xâm nhập (mạng) |
| INT8 | 8-bit Integer | Số nguyên 8 bit |
| IoT | Internet of Things | Internet vạn vật |
| MAC | Multiply-Accumulate | Phép nhân cộng |
| NIC | Network Interface Card | Card giao tiếp mạng |
| NPU | Neural Processing Unit | Bộ xử lý thần kinh |
| ONNX | Open Neural Network Exchange | Định dạng trao đổi mạng nơ-ron mở |
| PTQ | Post-Training Quantization | Lượng tử hóa sau huấn luyện |
| QDQ | Quantize-Dequantize | Dạng biểu diễn lượng tử hóa và giải lượng tử hóa |
| RSS | Resident Set Size | Bộ nhớ thường trú của tiến trình |
| RTT | Round-Trip Time | Thời gian khứ hồi |
| TCP, UDP | Transmission Control Protocol, User Datagram Protocol | Giao thức điều khiển truyền vận, giao thức gói dữ liệu người dùng |

# TÓM TẮT ĐỒ ÁN

Người làm việc bằng laptop ở quán cà phê, thư viện hay sân bay thường dùng chung mạng Wi-Fi công cộng với người lạ, nơi bất kỳ ai cũng có thể quét cổng máy của họ bằng công cụ như `nmap`. Các hệ thống phát hiện xâm nhập truyền thống quá nặng để chạy trên máy cá nhân, còn giải pháp đám mây gây trễ và phải gửi dữ liệu mạng ra ngoài. Đồ án xây dựng EdgeGuard NIDS, ứng dụng chạy dưới khay hệ thống, xem chính laptop là thiết bị biên: card mạng có sẵn làm cảm biến, CPU của máy chạy mô hình AI, khay hệ thống và tường lửa làm cơ cấu chấp hành, không dùng phần cứng ngoài và không gửi dữ liệu ra khỏi máy.

Gói tin được gom thành luồng hai chiều, trích 15 đặc trưng thống kê và chuẩn hóa ngay trên máy. Mô hình 1D-CNN 13 đặc trưng, 7.602 tham số, khoảng 17,3 nghìn phép nhân cộng mỗi lần suy luận, được huấn luyện trên CIC-IDS2017 và lượng tử hóa động sang INT8, chạy trên ONNX Runtime CPU đơn luồng. Kết quả: accuracy 98,50% trên holdout; trên 108.611 luồng chưa dùng, recall quét cổng 98,70% và tỷ lệ báo nhầm 1,03%; lượng tử hóa giảm trọng số 3,86 lần (còn 7.868 byte) với suy giảm F1 0,02 điểm phần trăm; độ trễ suy luận 20 - 52 µs mỗi luồng; bộ nhớ tăng thêm 6,5 MB; cảnh báo xuất hiện trong 0,065 s khi bị quét ở RTT thấp. Kiểm thử từ đầu đến cuối giúp phát hiện và sửa một lỗi gây cảnh báo nhầm. Báo cáo cũng nêu rõ các điểm chưa đạt: tải CPU 2,35% của một luồng xử lý vượt ngưỡng 1,5%, toàn bộ tiến trình Python chiếm 86 MB, và mô hình bỏ sót dò cổng đóng khi RTT từ khoảng 6 ms, kèm thí nghiệm phân tích đánh đổi khi huấn luyện lại.

# MỞ ĐẦU

Trí tuệ nhân tạo cho hệ thống nhúng đặt câu hỏi: làm sao chạy mô hình học máy ngay tại nơi dữ liệu sinh ra, với tài nguyên hữu hạn, thay vì gửi dữ liệu lên máy chủ. Đồ án trả lời câu hỏi đó cho một bài toán cụ thể và gần gũi: phát hiện quét cổng trên máy tính xách tay khi dùng Wi-Fi công cộng. Thay vì mua bo mạch hay cảm biến, nhóm xem chính laptop là thiết bị nhúng, với ràng buộc riêng là phải chạy chung với công việc hằng ngày của người dùng.

Xuất phát từ bài toán đó, báo cáo trình bày đầy đủ quá trình phân tích, thiết kế hệ thống thu nhận gói tin thời gian thực, xây dựng và lượng tử hóa mô hình `1D-CNN` INT8 chạy cục bộ trên CPU, cũng như kết quả thực nghiệm đo độ chính xác, độ trễ, bộ nhớ, CPU và năng lượng trên thiết bị thật.

# Chương 1. TỔNG QUAN VỀ ĐỀ TÀI

## 1.1. Đặt vấn đề và tính cấp thiết

Làm việc và học tập từ xa khiến việc mang laptop ra quán cà phê, thư viện, sân bay trở nên phổ biến. Ở những nơi này, người dùng thường kết nối Wi-Fi công cộng không mật khẩu hoặc dùng chung một mật khẩu đơn giản. Nếu mạng không bật tính năng cách ly máy khách (Client Isolation), chẳng hạn để các thiết bị dùng chung máy in hay dịch vụ cục bộ, mọi thiết bị trong cùng mạng con đều có thể gửi gói tin trực tiếp tới nhau.

Nguy cơ hiện hữu nằm ở hai thực tế sau:

- **Bản chất âm thầm và nguy hiểm của trinh sát cổng (`nmap`):** Quét cổng TCP (`nmap -sS`, `nmap -sT`) không làm treo máy hay nghẽn băng thông nên nạn nhân hoàn toàn không cảm nhận được. Tuy nhiên, chỉ trong vài giây, kẻ tấn công cùng mạng có thể lập bản đồ toàn bộ bề mặt tấn công của máy nạn nhân: phát hiện các cổng dịch vụ đang mở như SSH, SMB, RDP, cơ sở dữ liệu cục bộ, hoặc các cổng phát triển web (`3000`, `8000`, `8080`) thường bị bỏ quên mở công khai khi làm việc, kèm theo phiên bản dịch vụ và hệ điều hành làm bàn đạp khai thác lỗ hổng sâu hơn.
- **Rào cản kỹ thuật ngày càng thấp:** `nmap` miễn phí, có tài liệu hướng dẫn chi tiết [1] và có thể quét cả dải cổng bằng một dòng lệnh. Bên cạnh đó, sự phổ biến của các công cụ tạo sinh mã nguồn tự động giúp việc viết kịch bản rà quét mạng trở nên dễ dàng hơn ngay cả với người dùng ít kinh nghiệm chuyên sâu về an toàn thông tin. Trong khi đó, đa số người dùng phổ thông mang laptop đi làm việc lại thiếu công cụ phòng vệ chủ động để nhận biết máy mình đang bị dò quét.

Các công cụ hiện hành đều để lại khoảng trống rõ rệt cho bài toán bảo vệ máy cá nhân trên Wi-Fi công cộng (Bảng 1.1).

Bảng 1.1: So sánh các giải pháp bảo vệ hiện hành với bài toán quét cổng trên laptop

| Giải pháp / Công cụ | Cơ chế hoạt động | Giới hạn đối với bài toán Wi-Fi công cộng |
|:---|:---|:---|
| VPN / Cloudflare WARP | Mã hóa lưu lượng ra Internet qua đường hầm | Bảo vệ lưu lượng đi ra Internet; không có chức năng phát hiện hay cảnh báo khi máy cùng mạng nội bộ dò cổng |
| AdGuard / Bộ lọc DNS-HTTP | Lọc tên miền và nội dung web chiều đi theo danh sách luật | Chỉ xử lý tầng ứng dụng/DNS, không phân tích gói bắt tay TCP thô ở tầng giao vận |
| Tường lửa mặc định (Windows Firewall / macOS pf) | Chặn thụ động các kết nối vào dựa trên luật cổng tĩnh | Không nhận diện hành vi rà quét theo chuỗi thời gian (nhiều cổng trong vài giây) và không cảnh báo tức thời cho người dùng |
| Phần mềm bảo mật thương mại / NIDS (Snort, Suricata, Zeek) | Phân tích gói tin sâu bằng tập luật lớn trên máy chủ/gateway | Thiết kế cho máy chủ hoặc gateway, cần cấu hình và cập nhật tập luật (một số sản phẩm thu phí); không nhắm tới việc chạy nền trên laptop cá nhân |
| **EdgeGuard NIDS (Đề xuất)** | **Bắt gói tại card Wi-Fi, suy luận luồng hai chiều bằng 1D-CNN INT8 trên CPU** | **100% ngoại tuyến, nhận diện hành vi rà quét và cảnh báo tức thời; phần lõi AI chỉ tăng thêm 6,5 MB RAM** |

Xuất phát từ **ràng buộc vật lý của bài toán**, nhóm lựa chọn tư duy **"Thiết bị biên dùng chung" (Laptop-as-an-Edge-Device)** thay vì dùng bo mạch rời (Raspberry Pi, ESP32). Ở không gian công cộng như quán cà phê hay sân bay, người dùng không có quyền gắn thiết bị trung gian vào hạ tầng router của quán để giám sát lưu lượng. Việc biến chính laptop thành một hệ thống nhúng hoàn chỉnh theo vòng lặp **Cảm biến (card Wi-Fi có sẵn) -> Xử lý (mô hình 1D-CNN INT8 đơn luồng trên CPU, phần trọng số nặng 7.868 byte nằm gọn trong bộ nhớ đệm L1) -> Chấp hành (cảnh báo khay hệ thống + luật tường lửa)** giúp triển khai trực tiếp tại nơi cần bảo vệ với chi phí phần cứng bằng 0. Đổi lại, bài toán tài nguyên trên thiết bị *dùng chung* còn khắt khe hơn thiết bị nhúng chuyên dụng: ứng dụng phải nhường CPU và RAM cho công việc hằng ngày của người dùng mà vẫn giữ độ trễ phản hồi thời gian thực.

## 1.2. Mục tiêu nghiên cứu

**Mục tiêu tổng quát:** xây dựng ứng dụng chạy dưới khay hệ thống của máy tính cá nhân, tự động phát hiện và cảnh báo sớm các đợt quét cổng từ mạng cục bộ, suy luận hoàn toàn trên CPU của máy và tiêu tốn ít tài nguyên nhất có thể.

**Mục tiêu định lượng:**

1. Trích xuất 15 đặc trưng luồng hai chiều từ gói tin thời gian thực, chuẩn hóa `log1p` trên thiết bị.
2. Mô hình 1D-CNN FP32 đạt accuracy và F1 ≥ 98% trên tập kiểm thử cân bằng độc lập.
3. Lượng tử hóa động sang INT8 trên ONNX Runtime CPU, giảm dung lượng mô hình khoảng 3 - 4 lần, suy giảm độ chính xác < 1%.
4. Độ trễ suy luận trung bình < 2,0 ms mỗi luồng, thông lượng > 800 luồng/s.
5. Khi chạy nền: RAM ≤ 10 MB, CPU < 1,5%.
6. Giao diện khay hệ thống có trạng thái an toàn và cảnh báo, popup trong < 3 s khi phát hiện quét cổng.

## 1.3. Đối tượng và phạm vi nghiên cứu

- **Thiết bị biên mục tiêu (dùng chung):** máy tính xách tay cá nhân (kiến trúc x86_64 hoặc ARM64) chạy Windows hoặc macOS, tận dụng đúng tài nguyên sẵn có: card mạng Wi-Fi hoặc Ethernet làm cảm biến thu thập gói tin, CPU đa dụng làm bộ xử lý suy luận, khay hệ thống và tường lửa làm cơ cấu chấp hành. Không dùng GPU, NPU hay phần cứng ngoài; toàn bộ dữ liệu giữ cục bộ trên máy. Nhóm thực nghiệm trên hai laptop cá nhân (Mục 3.2).
- **Thuật toán AI tại biên:** mạng 1D-CNN gọn nhẹ trên vector đặc trưng luồng mạng, lượng tử hóa động sau huấn luyện sang số nguyên INT8, thực thi đơn luồng tuần tự bằng ONNX Runtime CPU để chung sống với các tác vụ của người dùng.
- **Loại tấn công và ngữ cảnh bảo vệ:** phát hiện hành vi quét cổng TCP từ máy khác cùng mạng nhắm vào máy của người dùng, trọng tâm là `nmap -sS` (quét SYN) và `nmap -sT` (quét kết nối), phân biệt với lưu lượng làm việc bình thường (duyệt web HTTPS, truy vấn DNS, kết nối mở sẵn của trình duyệt). Không xét tấn công tầng ứng dụng, mã độc hay lừa đảo.
- **Dữ liệu:** tập CIC-IDS2017 (tệp lưu lượng chiều thứ Sáu có tấn công quét cổng), kết hợp bộ phát gói tin tổng hợp mô phỏng luồng TCP/UDP thực tế để kiểm thử khép kín cả chuỗi xử lý.

## 1.4. Cấu trúc báo cáo

Ngoài phần mở đầu và các trang danh mục, báo cáo gồm Chương 1 (tổng quan đề tài, mục tiêu, phạm vi và tỷ lệ đóng góp thành viên), Chương 2 (cơ sở lý thuyết: nghiên cứu liên quan, giao thức TCP/IP và quét cổng, AI tại biên, 1D-CNN, lượng tử hóa, ONNX Runtime), Chương 3 (phân tích và thiết kế kiến trúc, phần cứng và phần mềm), Chương 4 (kết quả thực nghiệm trên thiết bị thật) và Chương 5 (kết luận, đối chiếu mục tiêu và hướng phát triển), cuối cùng là danh mục tài liệu tham khảo theo chuẩn IEEE.

## 1.5. Tỷ lệ đóng góp của các thành viên

Nhóm gồm hai thành viên phối hợp theo cơ chế chia việc đồng đều 50% - 50%, phân công theo từng phân hệ và kiểm tra chéo toàn bộ kết quả thực nghiệm (Bảng 1.2).

Bảng 1.2: Tỷ lệ và nội dung đóng góp của các thành viên trong nhóm

| STT | Họ và tên | MSSV | Vai trò chính | Nội dung đóng góp cụ thể | Tỷ lệ đóng góp |
|:---:|:---|:---:|:---|:---|:---:|
| 1 | **Đặng Chí Thanh** | 25730067 | Trưởng nhóm, Kiến trúc hệ thống & Phần mềm biên | Thiết kế kiến trúc 5 tầng của EdgeGuard NIDS; xây dựng bộ thu nhận gói tin thời gian thực bằng Scapy kết hợp bộ đệm vòng giới hạn bộ nhớ và theo dõi đổi card mạng; xây dựng động cơ suy luận ONNX Runtime CPU đơn luồng và khung đo đạc hiệu năng tải cao; phát triển ứng dụng Desktop khay hệ thống đa nền tảng (Windows/macOS) kèm giao diện cảnh báo, nhật ký điều tra và mô-đun chặn IP qua tường lửa cục bộ; thực hiện kiểm thử quét cổng `nmap` qua Wi-Fi và hoàn thiện slide thuyết trình cùng video minh họa. | **50%** |
| 2 | **Bùi Thị Mỷ Cẩm** | 25730013 | Phụ trách Edge AI, Tiền xử lý & Thực nghiệm đánh giá | Khảo sát và trích lọc tập dữ liệu `CIC-IDS2017`; nghiên cứu rút gọn đặc trưng luồng mạng (78 -> 15 -> 13 đặc trưng, phát hiện hiện tượng sai lệch cờ SYN/ACK) và chuẩn hóa `log1p`; thiết kế, huấn luyện mô hình `1D-CNN` FP32 và thực nghiệm lượng tử hóa sau huấn luyện INT8 (động, tĩnh QOperator/QDQ); thực hiện đánh giá thống kê mở rộng trên 108.611 luồng (khoảng tin cậy Wilson, kiểm định McNemar), phân tích giới hạn RTT và thí nghiệm tăng cường dữ liệu; hoàn thiện logic phân loại khi kết thúc luồng (`FIN`/`RST`) triệt tiêu báo nhầm; đo mức tiêu thụ năng lượng qua xả pin trên Windows 11 và biên soạn báo cáo tổng kết đồ án. | **50%** |

# Chương 2. CƠ SỞ LÝ THUYẾT

Chương này trình bày các nghiên cứu liên quan, giao thức mạng và cơ chế quét cổng mà hệ thống phải nhận diện, cùng các khái niệm về AI tại biên, mạng 1D-CNN và lượng tử hóa mô hình được dùng trong thiết kế, và các phương pháp thống kê dùng để đánh giá ở Chương 4.

## 2.1. Tổng quan các nghiên cứu liên quan

### 2.1.1. Tổng quan ngoài nước

- **Bộ dữ liệu CIC-IDS2017 [2]:** Viện An ninh mạng Canada[^1] ghi lưu lượng mạng thật trong 5 ngày, gồm lưu lượng bình thường và nhiều loại tấn công hiện đại, trong đó có quét cổng, rồi dùng công cụ CICFlowMeter tính khoảng 80 đặc trưng cho mỗi luồng. Đây là bộ dữ liệu chuẩn phổ biến cho phát hiện xâm nhập dựa trên luồng; đồ án dùng làm dữ liệu huấn luyện và kiểm định.
- **Học sâu cho an ninh mạng IoT [3]:** Roopak và cộng sự đánh giá các mô hình học sâu phát hiện tấn công từ chối dịch vụ trên CIC-IDS2017, đạt độ chính xác cao nhất 97,16%, và chỉ ra thách thức khi đưa học sâu lên thiết bị IoT có tài nguyên hạn chế.
- **1D-CNN cho phát hiện xâm nhập [4]:** Qazi và cộng sự xây dựng 1D-CNN phát hiện 4 loại tấn công trên CIC-IDS2017, trong đó có quét cổng, đạt độ chính xác 98,96%. Đây là căn cứ để đồ án chọn 1D-CNN; khác với bài báo, đồ án rút gọn đầu vào và lượng tử hóa để chạy trên CPU máy cá nhân.
- **CNN nhỏ trên vi điều khiển [5]:** Im và Lee triển khai CNN phát hiện thông điệp độc hại trên mạng CAN của ô tô lên vi điều khiển nRF52840 bằng TensorFlow Lite for Microcontrollers, chiếm 20,44 kB bộ nhớ flash và 26,44 kB RAM khi chưa lượng tử hóa. Kết quả cho thấy mô hình phát hiện xâm nhập có thể thu gọn cho phần cứng rất hạn chế.

### 2.1.2. Tổng quan trong nước

- **Realguard [6]:** Nguyen và cộng sự đề xuất hệ thống phát hiện xâm nhập nhẹ chạy trực tiếp trên gateway IoT, dùng mạng nơ-ron sâu với bước trích đặc trưng gọn, phát hiện 10 loại tấn công với độ chính xác trung bình 99,57% và xử lý khoảng 10.600 gói tin mỗi giây trên Raspberry Pi. Đây là tiền lệ gần nhất với đồ án: phát hiện ngay tại thiết bị biên. Đồ án chuyển vị trí triển khai từ gateway sang chính máy cần bảo vệ.
- **Chọn lọc đặc trưng cho IDS [7]:** Nguyen và cộng sự chỉ ra số lượng đặc trưng ảnh hưởng đáng kể tới độ chính xác và thời gian huấn luyện, đề xuất chọn đặc trưng kết hợp Random Forest và AdaBoost trên NSL-KDD, UNSW-NB15 và CIC-IDS2017. Đồ án áp dụng hướng này để kiểm chứng tập 15 đặc trưng bằng độ quan trọng của Random Forest.

Bảng 2.1: So sánh các nghiên cứu liên quan theo nền tảng triển khai

| Nghiên cứu | Nền tảng | Dữ liệu | Định hướng | Kết quả nêu trong bài |
|:---|:---|:---|:---|:---|
| [3] Roopak và cộng sự | Không nêu thiết bị biên | CIC-IDS2017 | Học sâu cho mạng IoT | Accuracy cao nhất 97,16% |
| [4] Qazi và cộng sự | Không nêu thiết bị biên | CIC-IDS2017 | 1D-CNN, 4 loại tấn công | Accuracy 98,96% |
| [5] Im và Lee | Vi điều khiển nRF52840 | Mạng CAN ô tô | CNN nhỏ trên phần cứng rất hạn chế | 20,44 kB flash, 26,44 kB RAM |
| [6] Realguard | Raspberry Pi làm gateway | Lưu lượng IoT, 10 loại tấn công | Phát hiện tại gateway | Accuracy 99,57%, khoảng 10.600 gói/s |
| Đồ án này | Laptop cá nhân, CPU | CIC-IDS2017 và gói tổng hợp | Phát hiện ngay trên máy cần bảo vệ | Trình bày ở Chương 4 |

Các nghiên cứu trên cho thấy hai khoảng trống mà đồ án nhắm tới. Thứ nhất, các mô hình đạt độ chính xác cao trên CIC-IDS2017 [3], [4] thường chỉ được đánh giá trên tập dữ liệu, không đo độ trễ, bộ nhớ hay CPU khi chạy trên thiết bị. Thứ hai, các công trình có triển khai trên phần cứng [5], [6] đặt mô hình ở thiết bị chuyên dụng hoặc gateway, nơi người dùng laptop ở quán cà phê không có quyền truy cập. Đồ án vì vậy đo cả độ chính xác lẫn tài nguyên ngay trên máy cần bảo vệ.

## 2.2. Các giao thức truyền thông

### 2.2.1. TCP/IP và bắt tay ba bước

Gói tin IPv4 mang địa chỉ IP nguồn và đích; tầng giao vận TCP hoặc UDP thêm cổng nguồn, cổng đích. TCP là giao thức hướng kết nối: trước khi truyền dữ liệu, hai bên bắt tay ba bước (máy khách gửi SYN, máy chủ trả SYN-ACK, máy khách gửi ACK) [8]. Tiêu đề TCP tuân theo chuẩn hiện hành của IETF[^2], gồm các cờ điều khiển: SYN mở kết nối, ACK xác nhận, FIN đóng kết nối bình thường, RST hủy kết nối ngay; và trường cửa sổ cho biết lượng dữ liệu bên nhận sẵn sàng nhận. UDP không có kết nối và không có cờ.

### 2.2.2. Luồng mạng hai chiều

Luồng là tập các gói cùng khóa 5-tuple (IP nguồn, cổng nguồn, IP đích, cổng đích, giao thức), gồm cả hai chiều của một cuộc trao đổi. Gói đầu tiên xác định chiều đi. Luồng kết thúc khi có FIN hoặc RST, hoặc khi không có gói mới trong một khoảng thời gian. CICFlowMeter [2] tính các đặc trưng thống kê cho mỗi luồng như thời lượng, số gói và số byte mỗi chiều, khoảng cách giữa các gói, số cờ; đồ án tính lại một tập con của các đặc trưng này ngay trên máy.

### 2.2.3. Quét cổng bằng nmap

Nmap [1] là công cụ quét mạng mã nguồn mở phổ biến[^3]. Hai kiểu quét TCP chính:

- **Quét SYN (`-sS`):** gửi SYN tới từng cổng. Cổng mở trả SYN-ACK và máy quét gửi RST hủy ngay, không hoàn tất bắt tay; cổng đóng trả RST-ACK; cổng bị tường lửa chặn không trả lời.
- **Quét kết nối (`-sT`):** dùng lời gọi kết nối của hệ điều hành, hoàn tất bắt tay ba bước với cổng mở rồi đóng ngay bằng RST.

Đặc điểm chung là mỗi lần dò tạo một luồng rất ngắn (2 - 4 gói, thời lượng xấp xỉ một RTT, không có dữ liệu) tới nhiều cổng khác nhau trong thời gian ngắn. Đây là dấu hiệu mà mô hình và bộ gom cảnh báo của hệ thống khai thác.

## 2.3. Trí tuệ nhân tạo trong hệ thống nhúng (Edge AI)

### 2.3.1. Thiết bị biên và ràng buộc tài nguyên

AI tại biên là chạy mô hình ngay trên thiết bị sinh ra dữ liệu thay vì gửi dữ liệu lên máy chủ. Lợi ích chính là độ trễ thấp (không có đường truyền), bảo vệ dữ liệu riêng tư (dữ liệu không rời thiết bị) và không phụ thuộc kết nối mạng. Đổi lại, mô hình phải vừa với tài nguyên của thiết bị: bộ nhớ, sức tính toán, năng lượng và thời hạn xử lý. Với đồ án, thiết bị biên là laptop của người dùng: mạnh hơn vi điều khiển nhiều lần, nhưng tài nguyên phải chia với ứng dụng khác, nên thước đo không chỉ là chạy được mà là chiếm bao nhiêu.

### 2.3.2. Mạng nơ-ron tích chập một chiều

Học sâu học biểu diễn trực tiếp từ dữ liệu qua nhiều lớp biến đổi. Mạng tích chập một chiều trượt các bộ lọc nhỏ dọc theo một chuỗi; mỗi bộ lọc kích thước k tại vị trí i tính tổng có trọng số của k phần tử lân cận cộng độ lệch, rồi qua hàm kích hoạt ReLU (y = max(0, x)). Chia sẻ trọng số giữa các vị trí giúp số tham số nhỏ và độc lập với độ dài chuỗi, rất hợp với thiết bị hạn chế. Đồ án coi vector đặc trưng của một luồng là chuỗi một kênh; lớp kết nối đầy đủ cuối cùng và hàm softmax cho xác suất hai lớp lành tính và quét cổng.

Chi phí tính toán thường đo bằng số phép nhân cộng: một lớp tích chập có đầu ra độ dài L, C_in kênh vào, C_out kênh ra, nhân kích thước k tốn L x C_out x C_in x k phép nhân cộng; một lớp kết nối đầy đủ từ N_in tới N_out tốn N_in x N_out phép nhân cộng.

### 2.3.3. Lượng tử hóa mô hình

Lượng tử hóa biểu diễn trọng số và giá trị trung gian bằng số nguyên ít bit thay cho số thực 32 bit. Với lượng tử hóa tuyến tính [9], một giá trị thực x được ánh xạ thành số nguyên q = round(x / s) + z, trong đó s là hệ số tỉ lệ và z là điểm không; khi cần, giá trị được khôi phục gần đúng bằng x ≈ s x (q - z). Dùng INT8 giảm dung lượng trọng số khoảng 4 lần và cho phép tính bằng phép toán số nguyên thuần túy[^4].

- **Lượng tử hóa sau huấn luyện** áp dụng trên mô hình đã huấn luyện, không cần huấn luyện lại.
- **Lượng tử hóa động** lượng tử hóa trọng số trước, còn giá trị trung gian được lượng tử hóa ngay khi chạy dựa trên khoảng giá trị thực tế của từng đầu vào; không cần dữ liệu hiệu chỉnh nhưng tốn thêm phép tính lúc chạy.
- **Lượng tử hóa tĩnh** dùng một tập dữ liệu hiệu chỉnh để cố định trước tham số lượng tử hóa của cả giá trị trung gian, ít phép tính hơn khi chạy. Dạng QOperator dùng toán tử số nguyên riêng, dạng QDQ chèn cặp nút lượng tử hóa và giải lượng tử hóa quanh toán tử thường.

### 2.3.4. ONNX và ONNX Runtime

ONNX là định dạng mở mô tả mô hình dưới dạng đồ thị các toán tử[^5], cho phép huấn luyện bằng một framework (đồ án dùng PyTorch [10]) và chạy bằng một công cụ khác. ONNX Runtime [11] là công cụ suy luận cho ONNX, có bộ thực thi CPU, công cụ lượng tử hóa và cho phép giới hạn số luồng tính toán. Đồ án dùng ONNX Runtime CPU với một luồng, thực thi tuần tự, để mô hình không tranh tài nguyên với ứng dụng khác của người dùng. Gói tin được bắt bằng thư viện Scapy [12].

## 2.4. Phương pháp đánh giá

### 2.4.1. Các chỉ số phân loại

Coi quét cổng là lớp dương. Gọi TP là số luồng quét được nhận đúng, FN là số luồng quét bị bỏ sót, FP là số luồng lành tính bị báo nhầm và TN là số luồng lành tính được nhận đúng. Đồ án dùng các chỉ số:

- Accuracy = (TP + TN) / (TP + TN + FP + FN): tỷ lệ luồng được phân loại đúng.
- Recall = TP / (TP + FN): tỷ lệ luồng quét được phát hiện.
- Precision = TP / (TP + FP): trong số luồng bị báo là quét, bao nhiêu là quét thật.
- F1 = 2 x Precision x Recall / (Precision + Recall).
- Tỷ lệ báo nhầm FPR = FP / (FP + TN).

Khi lớp lành tính nhiều hơn lớp quét hàng trăm lần, như lưu lượng mạng thật, accuracy gần như chỉ phản ánh lớp lành tính, còn precision và F1 giảm mạnh dù FPR nhỏ. Vì vậy đồ án báo cáo recall và FPR riêng cho từng lớp, thay vì chỉ dùng accuracy.

### 2.4.2. Khoảng tin cậy Wilson

Một tỷ lệ đo trên n mẫu chỉ là ước lượng. Khoảng tin cậy Wilson [13] cho tỷ lệ p̂ = k / n có tâm (p̂ + z² / 2n) / (1 + z² / n) và nửa độ rộng z / (1 + z² / n) x √(p̂(1 - p̂) / n + z² / 4n²), với z = 1,96 cho mức tin cậy 95%. Khác với khoảng chuẩn p̂ ± z√(p̂(1 - p̂) / n), khoảng Wilson không vượt ra ngoài đoạn [0, 1] và vẫn dùng được khi tỷ lệ gần 0 hoặc 1, như tỷ lệ báo nhầm khoảng 1%[^6]. Hai mô hình có khoảng tin cậy chồng lấn thì chưa đủ căn cứ để kết luận mô hình nào tốt hơn.

### 2.4.3. Kiểm định McNemar

Để so sánh hai mô hình trên cùng một tập mẫu, kiểm định McNemar [14] chỉ xét các mẫu mà hai mô hình cho kết quả khác nhau: b mẫu chỉ mô hình A đúng và c mẫu chỉ mô hình B đúng. Nếu hai mô hình tốt như nhau thì mỗi mẫu bất đồng thuộc về A hay B với xác suất 0,5, nên b tuân theo phân phối nhị thức với n = b + c và p = 0,5. Đồ án dùng dạng chính xác: giá trị p = 2 x P(X ≤ min(b, c)), giới hạn tối đa 1. Giá trị p nhỏ (thường dưới 0,05) cho thấy khác biệt giữa hai mô hình khó xảy ra do ngẫu nhiên.

# Chương 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

Chương này trình bày thiết kế của EdgeGuard NIDS như một hệ thống nhúng hoàn chỉnh chạy trên chính máy tính xách tay của người dùng: card mạng có sẵn đóng vai trò cảm biến, CPU của máy là bộ xử lý suy luận, còn khay hệ thống và tường lửa là cơ cấu chấp hành. Điểm khác với thiết bị nhúng chuyên dụng là ứng dụng phải chạy chung với công việc hằng ngày của người dùng, nên mọi quyết định thiết kế đều xoay quanh việc chiếm càng ít tài nguyên càng tốt.

## 3.1. Thiết kế kiến trúc tổng thể

Hình 3.1 là sơ đồ khối tổng thể của hệ thống, gồm hai giai đoạn: giai đoạn ngoại tuyến tạo ra mô hình, và giai đoạn trực tuyến chạy trên laptop của người dùng theo chuỗi cảm biến, xử lý, chấp hành quen thuộc của hệ thống nhúng.

[[Hình 3.1: Sơ đồ khối tổng thể của EdgeGuard NIDS: giai đoạn huấn luyện ngoại tuyến và 5 tầng xử lý trên thiết bị | draft/edgeguard-app/reports/figures/report_architecture.png]]

Ở giai đoạn ngoại tuyến (khung bên trái), nhóm lấy 2.000 luồng cân bằng từ tập CIC-IDS2017, huấn luyện mô hình 1D-CNN số thực 32 bit, xuất sang ONNX rồi lượng tử hóa sang INT8. Đầu ra duy nhất của giai đoạn này là tệp mô hình `edgeguard_int8.onnx`, được đóng gói kèm ứng dụng và nạp một lần khi khởi động. Giai đoạn trực tuyến (khung bên phải) gồm 5 tầng nối tiếp:

- **Tầng 1, cảm biến:** card mạng có sẵn của laptop nhận gói tin.
- **Tầng 2, thu nhận:** bắt gói TCP và UDP, đưa vào hàng đợi có kích thước cố định.
- **Tầng 3, xử lý:** gom gói thành luồng hai chiều, tính 15 đặc trưng và chuẩn hóa, chọn 13 đặc trưng làm đầu vào cho mô hình.
- **Tầng 4, thuật toán:** mô hình 1D-CNN INT8 trả về xác suất luồng là quét cổng.
- **Tầng 5, kết quả và chấp hành:** gom các luồng đáng ngờ theo IP nguồn, đổi trạng thái khay hệ thống, bật popup và cho phép chặn IP.

Dữ liệu đi một chiều từ card mạng tới giao diện, mỗi tầng chỉ giữ lượng dữ liệu có giới hạn, và không tầng nào gửi dữ liệu ra khỏi máy.

**Yêu cầu chức năng:**

- Bắt gói TCP và UDP tại card mạng của máy, không cần phần cứng bổ sung.
- Gom gói thành luồng hai chiều theo khóa 5-tuple và tính 15 đặc trưng thống kê.
- Phân loại mỗi luồng là lành tính hay quét cổng bằng mô hình 1D-CNN lượng tử hóa INT8 chạy trên CPU.
- Gom các luồng đáng ngờ theo IP nguồn để cảnh báo đợt quét cổng, hiển thị trạng thái an toàn, giám sát, cảnh báo trên khay hệ thống, bật popup, cho phép chặn IP kẻ tấn công.
- Ghi nhật ký luồng để tra cứu; chạy được ở chế độ mô phỏng khi không có quyền bắt gói.

**Yêu cầu phi chức năng** quy định ngân sách tài nguyên của một thiết bị biên dùng chung (Bảng 3.1).

Bảng 3.1: Ngân sách tài nguyên (yêu cầu phi chức năng)

| Tiêu chí | Giới hạn | Ý nghĩa với thiết bị biên |
|:---|:---:|:---|
| Độ trễ suy luận trung bình | < 2,0 ms mỗi luồng | Kịp xử lý luồng ở tốc độ gói tin của card Wi-Fi |
| Bộ nhớ RAM tăng thêm khi nạp mô hình | ≤ 10,0 MB | Không chiếm bộ nhớ của ứng dụng khác |
| Tải CPU khi giám sát nền | < 1,5% | Không làm nóng máy, không ảnh hưởng công việc của người dùng |
| Suy giảm độ chính xác sau lượng tử hóa | < 1,0% | Nén mô hình mà không đánh đổi chất lượng phát hiện |
| Thời gian từ lúc bị quét tới khi cảnh báo | < 3,0 s | Người dùng biết kịp thời trong lúc đợt quét đang diễn ra |
| Mức nén trọng số mô hình | ≥ 3 lần | Mô hình đủ nhỏ để nằm trong bộ nhớ đệm của CPU |

## 3.2. Thiết kế phần cứng

### 3.2.1. Phần cứng mục tiêu

Đề tài không thiết kế mạch hay mua thêm linh kiện. Phần cứng mục tiêu là chính máy tính xách tay của người dùng, một thiết bị biên không có GPU rời, có tài nguyên hữu hạn và luôn bận với công việc khác. Nhóm thực nghiệm trên hai máy cá nhân (Bảng 3.2)[^7]; không dùng GPU, không dùng bộ xử lý thần kinh (NPU), tổng chi phí phần cứng phát sinh bằng 0.

Bảng 3.2: Phần cứng thực nghiệm

| Thành phần | Máy 1 (Bùi Thị Mỷ Cẩm) | Máy 2 (Đặng Chí Thanh) |
|:---|:---|:---|
| Máy | Lenovo 83LK | MacBook Pro (`MacBookPro18,3`) |
| CPU | Intel Core i5-12450HX, 8 nhân, 12 luồng | Apple M1 Pro, 8 nhân (6 nhân hiệu năng + 2 nhân tiết kiệm điện) |
| Bộ nhớ đệm | L1 dữ liệu 48 KB (nhân P) và 32 KB (nhân E) mỗi nhân; L2 tổng 7 MB; L3 12 MB | Nhân hiệu năng: L1 lệnh 192 KB, L1 dữ liệu 128 KB, L2 dùng chung 24 MB; nhân tiết kiệm điện: L1 lệnh 128 KB, L1 dữ liệu 64 KB, L2 dùng chung 4 MB (thông số dòng M1 Pro [15]) |
| RAM | 16 GB | 16 GB |
| Card mạng (cảm biến) | Intel Wi-Fi 6 AX203 | Wi-Fi 6 (802.11 a/b/g/n/ac/ax) |
| Hệ điều hành, bắt gói | Windows 11, Npcap | macOS 26.4.1, BPF |

### 3.2.2. Đường đi của gói tin trong máy

Hình 3.2 mô tả đường đi của một gói tin từ sóng Wi-Fi tới mô hình AI. Card mạng nhận khung tin; trình điều khiển bắt gói của hệ điều hành (Npcap trên Windows, BPF trên macOS) sao chép gói ra cho ứng dụng. Bộ lọc BPF `tcp or udp` chạy ngay trong nhân hệ điều hành, nên các gói không liên quan bị loại trước khi tốn chi phí sao chép lên tiến trình Python.

[[Hình 3.2: Phần cứng của laptop và đường đi gói tin tới tiến trình EdgeGuard | draft/edgeguard-app/reports/figures/report_hardware_path.png]]

Trong tiến trình EdgeGuard, luồng bắt gói đẩy gói vào hàng đợi vòng; luồng xử lý thức dậy mỗi 50 ms, lấy gói ra, cập nhật bảng luồng và gọi mô hình. Việc tách hai luồng giống cách tách trình phục vụ ngắt và vòng lặp chính trong phần mềm nhúng: luồng bắt gói chỉ làm việc nhẹ nhất có thể để không mất gói.

### 3.2.3. Ngân sách tài nguyên dùng chung

Ba quyết định giúp ứng dụng chung sống với công việc của người dùng:

- **Suy luận đơn luồng:** phiên ONNX Runtime đặt `intra_op_num_threads = 1`, `inter_op_num_threads = 1`, chế độ tuần tự. Mô hình chiếm tối đa một luồng CPU, không tranh nhân với ứng dụng khác, và cho thời gian chạy ổn định hơn so với chia việc ra nhiều luồng cho một phép tính nhỏ.
- **Bộ nhớ có giới hạn ở mọi tầng:** hàng đợi chứa tối đa 1.000 gói, mỗi luồng giữ tối đa 64 mốc thời gian, luồng rảnh quá 3 s bị xóa khỏi bảng.
- **Mô hình vừa bộ nhớ đệm:** trọng số INT8 chỉ 7.868 byte, nhỏ hơn bộ nhớ đệm L1 dữ liệu của một nhân trên cả hai máy (32 - 48 KB trên máy 1, 64 - 128 KB trên máy 2), nên khi chạy, toàn bộ trọng số có thể nằm trong bộ nhớ đệm gần nhân nhất.

### 3.2.4. Lý do không dùng phần cứng ngoài

Thiết bị chuyên dụng như Raspberry Pi hay vi điều khiển phải đặt ở vị trí thấy được lưu lượng (cổng mạng, bộ định tuyến), điều không làm được ở quán cà phê hay thư viện công cộng. Card mạng của chính máy cá nhân thấy đúng lưu lượng cần bảo vệ, có sẵn ở mọi máy và không tốn chi phí. Đổi lại, nhóm phải đối mặt với ràng buộc của một thiết bị dùng chung, vấn đề được đo đạc ở Chương 4.

## 3.3. Thiết kế phần mềm và tích hợp AI

### 3.3.1. Thu nhận gói tin

Module thu nhận gói tin (`src/capture/sniffer.py`) sử dụng `AsyncSniffer` của Scapy với bộ lọc nhân `tcp or udp`. Mỗi gói được rút gọn ngay thành một bản ghi tiêu đề gồm địa chỉ IP và cổng nguồn, đích, giao thức, độ dài phần tải tầng giao vận, cờ TCP và kích thước cửa sổ. Độ dài được tính riêng phần tải tầng giao vận (không tính tiêu đề IP và TCP) để đồng bộ cách CICFlowMeter tạo dữ liệu huấn luyện; trước khi hiệu chỉnh chi tiết này, mô hình từng bỏ sót luồng quét `nmap -sS`.

Hàng đợi vòng `PacketBuffer` giới hạn tối đa 1.000 gói và áp dụng cơ chế ghi đè gói cũ nhất khi đầy. Nhờ vậy, ngay cả khi lưu lượng đột ngột vượt quá tốc độ xử lý, mức tiêu thụ bộ nhớ vẫn cố định thay vì tích tụ tràn RAM, đúng nguyên tắc thiết kế hệ thống thời gian thực tài nguyên hữu hạn. Khi môi trường không cấp quyền đọc card mạng, ứng dụng tự động chuyển sang chế độ phát lưu lượng mô phỏng để vẫn kiểm tra được toàn bộ chuỗi suy luận.

### 3.3.2. Trích xuất đặc trưng trên thiết bị

Module trích xuất đặc trưng (`src/features/flow_extractor.py`) gom các gói tin thành luồng hai chiều theo khóa 5-tuple, trong đó gói đầu tiên xác định chiều đi (Forward) và gói chiều ngược lại được tính vào chiều về (Backward). Bảng 3.3 liệt kê đầy đủ 15 đặc trưng thống kê được tính trực tiếp từ luồng gói tin thời gian thực.

Bảng 3.3: Danh mục 15 đặc trưng luồng mạng hai chiều trích xuất trên thiết bị

| STT | Tên đặc trưng | Nhóm thông tin | Ý nghĩa và cách tính trên thiết bị | Đầu vào 1D-CNN |
|:---:|:---|:---|:---|:---:|
| 1 | `flow_duration` | Thời lượng | Khoảng thời gian từ gói đầu tới gói cuối của luồng (µs) | Có |
| 2 | `tot_fwd_pkts` | Số lượng gói | Tổng số gói theo chiều đi (Forward) | Có |
| 3 | `tot_bwd_pkts` | Số lượng gói | Tổng số gói theo chiều về (Backward) | Có |
| 4 | `totlen_fwd_pkts` | Dung lượng tải | Tổng số byte tải tầng giao vận theo chiều đi | Có |
| 5 | `totlen_bwd_pkts` | Dung lượng tải | Tổng số byte tải tầng giao vận theo chiều về | Có |
| 6 | `fwd_pkt_len_mean` | Kích thước gói | Độ dài phần tải trung bình của gói chiều đi (byte) | Có |
| 7 | `bwd_pkt_len_mean` | Kích thước gói | Độ dài phần tải trung bình của gói chiều về (byte) | Có |
| 8 | `flow_byts_s` | Tốc độ luồng | Lưu lượng truyền tải trung bình của luồng (byte/s) | Có |
| 9 | `flow_pkts_s` | Tốc độ luồng | Tần suất gói tin trung bình của luồng (gói/s) | Có |
| 10 | `flow_iat_mean` | Khoảng cách gói | Giá trị trung bình thời gian giữa hai gói liên tiếp (µs) | Có |
| 11 | `flow_iat_std` | Khoảng cách gói | Độ lệch chuẩn thời gian giữa hai gói liên tiếp (µs) | Có |
| 12 | `syn_flag_cnt` | Cờ điều khiển | Số gói mang cờ TCP SYN trong luồng (chỉ ghi nhận) | Loại bỏ |
| 13 | `ack_flag_cnt` | Cờ điều khiển | Số gói mang cờ TCP ACK trong luồng (chỉ ghi nhận) | Loại bỏ |
| 14 | `down_up_ratio` | Cân đối hai chiều | Tỷ số số gói chiều về trên số gói chiều đi | Có |
| 15 | `init_bwd_win_byts` | Cửa sổ TCP | Kích thước cửa sổ TCP khởi tạo ở gói đầu tiên chiều về | Có |

Toàn bộ vector đặc trưng được chuẩn hóa không tham số ngay trên máy bằng phép biến đổi `log1p(x) = ln(1 + x)` đối với giá trị không âm và kẹp các giá trị âm nhỏ hơn -1 (chẳng hạn giá trị thiếu `-1` của trường cửa sổ TCP) về mức sàn `-1`. Việc sử dụng phép biến đổi thống nhất không phụ thuộc bảng tham số chuẩn hóa giúp loại bỏ nguy cơ lệch phân bố giữa lúc huấn luyện và lúc chạy thực tế mà không tốn thêm bộ nhớ đệm.

### 3.3.3. Thời điểm phân loại và ra quyết định

Lưu đồ ở Hình 3.3 mô tả cách một luồng đi tới quyết định cảnh báo.

[[Hình 3.3: Lưu đồ phân loại luồng và ra quyết định cảnh báo | draft/edgeguard-app/reports/figures/report_flow_decision.png]]

- **Phân loại khi luồng kết thúc:** luồng được phân loại khi thấy gói FIN hoặc RST, hoặc khi rảnh quá 3 s. Các lần dò cổng của `nmap` kết thúc ngay bằng RST nên vẫn được phân loại trong nhịp xử lý kế tiếp. Phiên bản thử nghiệm trước đó phân loại cả luồng dở dang (khi vừa đủ 2 gói và sau mỗi 5 gói); kiểm thử ở mục 4.3.4 cho thấy cách này gắn nhầm nhãn quét cổng cho các kết nối trình duyệt mới bắt tay xong, nên nhóm đưa về đúng nguyên tắc chỉ phân loại khi kết thúc luồng.
- **Chỉ luồng từ máy khác mới là mối đe dọa:** card Wi-Fi chỉ thấy lưu lượng của chính máy và mục tiêu là bảo vệ máy này, nên luồng do chính máy khởi tạo vẫn được phân loại và ghi nhật ký nhưng không được tính vào cảnh báo.
- **Ngưỡng và gom cảnh báo:** luồng có xác suất P(PortScan) ≥ 0,70 được ghi vào cửa sổ trượt 3 s theo địa chỉ IP nguồn. Cảnh báo bật khi trong cửa sổ có ít nhất 3 luồng khác nhau (nhắm tới ít nhất 2 cổng hoặc 2 máy đích, hoặc dồn vào cùng một cổng), sau đó tạm dừng phát lặp lại cho IP đó trong 15 s (bản chạy đợt thử thực địa ngày 02/12 ở mục 4.3.5 dùng mức 3 s). Cơ chế gom theo IP giúp một kết nối bất thường đơn lẻ chỉ chuyển khay hệ thống sang trạng thái giám sát mà không gây báo động giả.
- **Chặn IP và chống tự cô lập mạng:** popup cảnh báo cung cấp nút chặn tức thời địa chỉ IP nguồn; nếu người dùng bật tùy chọn tự động chặn, hệ thống thực thi cô lập ngay khi cảnh báo xuất hiện. Tường lửa chỉ áp dụng luật thật ở cấp hệ điều hành khi chạy kèm cờ kích hoạt tường lửa và đủ quyền quản trị, mặc định chỉ ghi nhận mô phỏng. Để tránh trường hợp nhận nhầm làm máy tự mất kết nối, bộ chặn tự động loại trừ dải loopback, multicast, toàn bộ IP nội bộ của chính máy, gateway mặc định tự dò lúc khởi động và các máy chủ DNS công cộng phổ biến. Danh sách loại trừ này chưa bao gồm địa chỉ trang xác thực đăng nhập (captive portal) của Wi-Fi công cộng.

### 3.3.4. Dữ liệu và huấn luyện mô hình

Dữ liệu huấn luyện được trích xuất từ tệp lưu lượng chiều thứ Sáu có tấn công quét cổng của bộ dữ liệu CIC-IDS2017 (286.467 luồng). Nhóm lấy mẫu ngẫu nhiên cân bằng 2.000 luồng (1.000 luồng lành tính, 1.000 luồng quét cổng), thực hiện tách phân tầng 80/20 với seed 42 trước mọi bước chọn lọc hay học tham số để giữ tính độc lập tuyệt đối cho tập kiểm thử. Phần lớn lưu lượng còn lại chưa dùng gồm 108.611 luồng (107.689 lành tính, 922 quét cổng) được giữ riêng làm tập đánh giá mở rộng phản ánh tỷ lệ mất cân bằng thực tế.

Thực nghiệm đối chứng chọn lọc đặc trưng bằng Random Forest cho thấy việc rút gọn từ 78 đặc trưng gốc xuống tập con 15 đặc trưng giữ nguyên giá trị F1. Tuy nhiên, trong quá trình kiểm thử áp lực với gói tin `nmap -sS` thật, nhóm phát hiện toàn bộ luồng quét cổng trong dữ liệu CIC-IDS2017 ghi nhận giá trị `syn_flag_cnt = 0` và cách gán nhãn cờ ACK khác biệt so với luồng bắt thực tế tại card mạng. Để mô hình học đúng bản chất hình học lưu lượng thay vì học đặc thù lỗi của bộ dữ liệu, nhóm loại bỏ hai đặc trưng đếm cờ `syn_flag_cnt` và `ack_flag_cnt` (Bảng 3.3), chốt 13 đặc trưng đầu vào ổn định cho mạng nơ-ron.

Kiến trúc mạng `1D-CNN` xử lý vector đầu vào `[1, 13]` như một chuỗi tín hiệu 1 chiều gồm một kênh: chuỗi đi qua hai tầng tích chập `Conv1d(1 -> 16, k=3, pad=1)` và `Conv1d(16 -> 16, k=3, pad=1)` kèm hàm kích hoạt ReLU để trích xuất tương quan cục bộ giữa các nhóm đặc trưng lân cận, sau đó làm phẳng thành vector 208 chiều qua hai lớp kết nối đầy đủ `Linear(208 -> 32) + ReLU` và `Linear(32 -> 2)` kết hợp hàm softmax ở đầu ra. Nhóm không sử dụng tầng gộp (Pooling) nhằm bảo toàn toàn bộ độ phân giải của chuỗi đặc trưng ngắn 13 chiều. Bảng 3.4 tổng hợp chi tiết tham số và phép tính từng tầng: lớp kết nối đầy đủ đầu tiên chiếm phần lớn chi phí, do đó số chiều đầu vào quyết định trực tiếp kích thước mô hình (mỗi đặc trưng thêm vào làm tăng thêm 1.328 phép nhân cộng).

Bảng 3.4: Chi phí phần cứng của 1D-CNN cho một lần suy luận

| Lớp | Đầu ra | Tham số | Phép nhân cộng | Giá trị trung gian |
|:---|:---:|---:|---:|---:|
| Conv1d(1→16, k=3) | 16 x 13 | 64 | 624 | 208 |
| Conv1d(16→16, k=3) | 16 x 13 | 784 | 9.984 | 208 |
| Linear(208→32) | 32 | 6.688 | 6.656 | 32 |
| Linear(32→2) | 2 | 66 | 64 | 2 |
| **Tổng** | | **7.602** | **17.328** | tối đa 208 (832 byte) |

Mô hình được huấn luyện bằng hàm mất mát Cross-Entropy với bộ tối ưu Adam (tốc độ học 0,001, kích thước lô 64) trong 150 epoch cố định, tuyệt đối không sử dụng tập kiểm thử để dừng sớm. Quá trình tái huấn luyện bằng cùng mã nguồn đạt độ trùng khớp đầu ra với sai khác xác suất tối đa `4,8 x 10⁻⁷`, bảo đảm khả năng tái lập hoàn toàn.

[[Hình 3.4: Chi phí tính toán của 1D-CNN theo số đặc trưng đầu vào | draft/edgeguard-app/reports/figures/phase02_input_dim_cost.png]]

Hình 3.4 minh họa chi phí tính toán của cùng kiến trúc mạng khi thay đổi số chiều đặc trưng. Với 13 đặc trưng, mô hình chỉ cần 7.602 tham số và 17.328 phép nhân cộng mỗi lần suy luận; nếu giữ nguyên đủ 78 đặc trưng của CICFlowMeter, khối lượng tăng lên 40.882 tham số và khoảng 103,6 nghìn phép nhân cộng (gấp khoảng 6 lần) mà không cải thiện chất lượng nhận diện. Phần tiết kiệm này giúp rút ngắn đáng kể chu kỳ CPU khi chạy nền trên laptop cá nhân.

### 3.3.5. Tối ưu hóa bằng lượng tử hóa INT8

Mô hình FP32 được xuất sang chuẩn ONNX rồi lượng tử hóa sau huấn luyện theo ba kỹ thuật của ONNX Runtime: lượng tử hóa động (trọng số `QUInt8`, kích hoạt lượng tử hóa trực tiếp lúc suy luận), lượng tử hóa tĩnh dạng QOperator và tĩnh dạng QDQ (hiệu chỉnh thang đo trên 1.600 mẫu huấn luyện). Bảng 3.5 đối chiếu kết quả đo thực nghiệm trên Máy 1.

Bảng 3.5: So sánh các phương án lượng tử hóa INT8 trên Máy 1

| Chỉ số | FP32 | INT8 động | INT8 tĩnh QOperator | INT8 tĩnh QDQ |
|:---|:---:|:---:|:---:|:---:|
| Trọng số (byte) | 30.408 | 7.868 | 7.845 | 7.877 |
| Mức nén trọng số | 1,00 | 3,86 | 3,88 | 3,86 |
| Tệp ONNX (KB, 1 KB = 1.024 byte) | 31,66 | 15,61 | 12,38 | 16,07 |
| Độ trễ trung vị (µs mỗi luồng) | 15,6 | 26,8 | 19,5 | 19,2 |

Nhóm lựa chọn phương án lượng tử hóa động vì đạt mức đồng thuận nhãn 99,971% so với FP32 trên tập mở rộng, bảo toàn độ mịn phân bố xác suất để thiết lập ngưỡng cảnh báo 0,70 và không phụ thuộc tập hiệu chỉnh. Một phát hiện thực nghiệm quan trọng ở Bảng 3.5 là **bản INT8 nhỏ gọn hơn nhưng suy luận chậm hơn FP32**: đồ thị ONNX của bản động phát sinh 33 nút so với 11 nút của FP32 do phải chèn thêm các nút chuyển đổi lúc chạy (`DynamicQuantizeLinear`, `ConvInteger`, `MatMulInteger`, `Cast`, `Mul`). Đối với mạng siêu nhỏ chỉ khoảng 17 nghìn phép nhân cộng, chi phí tạo dựng và giải lượng tử hóa tại thời điểm chạy lớn hơn phần phép tính nhân cộng được rút gọn; trong khi đó, lượng tử hóa tĩnh nhanh hơn bản động nhờ cố định trước tham số thang đo. Bài học rút ra cho thiết kế AI nhúng là lượng tử hóa INT8 trên mô hình rất nhỏ chắc chắn giảm mạnh dung lượng bộ nhớ nhưng chỉ tăng tốc rõ rệt khi dùng lượng tử hóa tĩnh hoặc phần cứng có tập lệnh số nguyên chuyên dụng.

[[Hình 3.5: Dung lượng và độ trễ của các phương án lượng tử hóa | draft/edgeguard-app/reports/figures/report_model_size.png]]

## 3.4. Lưu trữ dữ liệu

Hệ thống không dùng cơ sở dữ liệu. Cấu hình (card mạng, ngưỡng, ngôn ngữ) lưu trong một tệp JSON của người dùng; nhật ký luồng giữ trong bộ nhớ tối đa 500 dòng gần nhất và có thể xuất ra CSV từ cửa sổ tra cứu. Cách lưu này đủ cho một ứng dụng chạy nền trên máy cá nhân và không thêm tiến trình hay thư viện cơ sở dữ liệu vào ngân sách bộ nhớ.

# Chương 4. KẾT QUẢ THỰC NGHIỆM

Chương này trình bày kết quả đo đạc thực nghiệm trên thiết bị biên thật: độ chính xác của mô hình; hiệu năng suy luận, tài nguyên bộ nhớ, tải CPU và mức tiêu thụ năng lượng trên hai laptop cá nhân; đối chứng trước và sau lượng tử hóa; kiểm thử chuỗi xử lý khép kín lẫn quét cổng thực tế qua Wi-Fi; phân tích giới hạn theo độ trễ mạng (RTT) và so sánh với các công trình liên quan.

## 4.1. Môi trường và cấu hình thực nghiệm

- **Phần cứng thử nghiệm:** sử dụng trực tiếp hai máy tính cá nhân ở Bảng 3.2 (không gắn cảm biến hay mạch xử lý ngoài). Máy 2 (macOS, Apple M1 Pro) phục vụ đo độ trễ xen kẽ 1.000 lượt, đóng gói bản cài đặt `v1.0.0-rc1` và kiểm thử quét cổng `nmap` thực tế qua Wi-Fi; Máy 1 (Windows 11, Intel Core i5-12450HX) phục vụ huấn luyện mô hình, lượng tử hóa INT8, đo phân bố độ trễ 10.000 lượt, đo tải CPU, đo mức xả pin và kiểm thử luồng xử lý từ đầu đến cuối.
- **Môi trường phần mềm:** Python 3.12 trên cả hai máy. Máy 1 sử dụng PyTorch 2.15 (bản CPU), ONNX 1.23, ONNX Runtime 1.31 (CPU), Scapy 2.8 kết hợp Npcap để bắt gói, scikit-learn 1.9 cho các mô hình đối chiếu, PySide6 6.12 cho giao diện khay hệ thống, psutil 7.2 để thu thập tải CPU/bộ nhớ và NumPy 2.5; Máy 2 sử dụng ONNX Runtime 1.24, scikit-learn 1.8 và NumPy 2.3.
- **Quy trình kiểm thử tự động:** thực thi đầy đủ kịch bản kiểm định hồi quy hệ thống, kiểm tra tái lập số liệu huấn luyện, lượng tử hóa và đo độ trễ trên cả hai hệ điều hành.

Bảng 4.1 tóm tắt cấu hình huấn luyện và kiểm thử của mô hình. Tập kiểm thử độc lập (holdout) chỉ sử dụng duy nhất một lần ở cuối quá trình huấn luyện; hai mô hình đối chiếu đơn giản cũng chỉ được học trên cùng tập huấn luyện 1.600 mẫu.

Bảng 4.1: Cấu hình huấn luyện, lượng tử hóa và đo đạc thực nghiệm

| Hạng mục | Cấu hình |
|:---|:---|
| Dữ liệu gốc | CIC-IDS2017, tệp `Friday-WorkingHours-Afternoon-PortScan`, 286.467 luồng |
| Tập huấn luyện | 1.600 luồng (800 lành tính, 800 quét cổng), tách phân tầng 80/20 với seed 42 |
| Tập kiểm thử holdout | 400 luồng (200 lành tính, 200 quét cổng) |
| Tập kiểm thử mở rộng | 108.611 luồng chưa dùng (107.689 lành tính, 922 quét cổng) |
| Đầu vào mô hình | 13 đặc trưng luồng hai chiều, chuẩn hóa `log1p` |
| Huấn luyện | Adam, tốc độ học 0,001, lô 64, 150 epoch cố định, không dừng sớm |
| Tối ưu | Xuất ONNX, lượng tử hóa động INT8 (trọng số `QUInt8`) bằng ONNX Runtime |
| Suy luận | ONNX Runtime CPU, 1 luồng, batch 1; ngưỡng cảnh báo P(PortScan) ≥ 0,70 |
| Đo độ trễ | 1.000 lượt xen kẽ FP32 và INT8 (Máy 2); 5 đợt x 2.000 lượt (Máy 1) |

## 4.2. Kết quả triển khai

Ứng dụng chạy dưới khay hệ thống với ba trạng thái an toàn, giám sát, cảnh báo; khi cảnh báo, popup hiển thị IP nguồn, các cổng bị quét và nút chặn IP. Cửa sổ tra cứu liệt kê các luồng đã phân loại kèm xác suất, cho phép lọc và xuất CSV. Ứng dụng có giao diện tiếng Việt và tiếng Anh, chế độ dòng lệnh cho máy không có giao diện, và bản cài đặt Windows (`.exe`) và macOS (`.dmg`, bản `v1.0.0-rc1` 52,97 MB) do GitHub Actions đóng gói.

[[Hình 4.1: Popup khay hệ thống ở trạng thái an toàn | docs/screenshots/01_popup_network_secure.png]]

Hình 4.1 là popup ở trạng thái bình thường: vòng radar màu xanh lục và dòng `NETWORK SECURE` cho biết chưa phát hiện quét cổng, nút `Pause Protection` tạm dừng giám sát. Dải dưới cùng hiển thị số gói mỗi giây, số luồng đang theo dõi và mức tăng bộ nhớ (`ΔRAM`). `ΔRAM` là mức tăng RSS của cả tiến trình kể từ lúc khởi tạo bộ giám sát (`src/ui/tray_app.py`), gồm bộ bắt gói, bảng luồng, mô hình và dữ liệu tích lũy khi chạy, nên lớn hơn phép đo chỉ tính phần mô hình ở mục 4.3.2. Ảnh popup khi cảnh báo và khi chặn IP được trình bày cùng kết quả quét cổng thật ở mục 4.3.5.

## 4.3. Đánh giá và kiểm thử

### 4.3.1. Độ chính xác của mô hình

Trên 400 mẫu holdout, mô hình FP32 và INT8 cho cùng nhãn ở cả 400 mẫu: accuracy 98,50%, F1 0,9851. Ma trận nhầm lẫn ở Hình 4.2 cho thấy mô hình nhận đúng 198/200 luồng quét và 196/200 luồng lành tính. Bảng 4.2 tổng hợp kết quả trên 108.611 luồng mở rộng chưa dùng khi huấn luyện, kèm khoảng tin cậy Wilson 95% (Mục 2.4.2), và so với hai mốc đơn giản chỉ học trên cùng 1.600 mẫu huấn luyện.

[[Hình 4.2: Đường loss huấn luyện và ma trận nhầm lẫn trên tập holdout | draft/edgeguard-app/reports/figures/phase03_training_and_confusion.png]]

Bảng 4.2: Độ chính xác phân loại theo luật argmax trên tập holdout và tập mở rộng

| Mô hình | Accuracy holdout | Recall quét cổng (mở rộng) | Tỷ lệ báo nhầm (mở rộng) | F1 (mở rộng) |
|:---|:---:|:---:|:---:|:---:|
| 1D-CNN FP32 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,97; 1,10] | 0,6180 |
| 1D-CNN INT8 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,98; 1,10] | 0,6178 |
| Cây quyết định độ sâu 3 | 97,75% [95,78; 98,81] | 97,29% [96,03; 98,16] | 3,45% [3,34; 3,56] | 0,3245 |
| Ngưỡng một đặc trưng | 91,00% [87,79; 93,43] | 94,25% [92,56; 95,58] | 10,05% [9,87; 10,23] | 0,1378 |

- 1D-CNN báo nhầm ít hơn cây quyết định khoảng 3,3 lần trên tập mở rộng; kiểm định McNemar chính xác[^8] (Mục 2.4.3) cho thấy khác biệt có ý nghĩa thống kê (1D-CNN đúng riêng 3.224 luồng, cây đúng riêng 614 luồng). Trên tập holdout 400 mẫu, khoảng tin cậy của hai mô hình chồng lấn do cỡ mẫu chưa đủ lớn để phân biệt sự khác biệt nhỏ.
- Ở ngưỡng triển khai 0,70, tỷ lệ báo nhầm của cả hai mô hình giảm còn 0,85%; bản INT8 bỏ sót 20/922 luồng quét so với 13/922 của bản FP32 (kiểm định McNemar cho p = 0,27, khác biệt chưa có ý nghĩa thống kê).
- F1 trên tập mở rộng đạt khoảng 0,62 do mất cân bằng lớp tự nhiên 117:1 (lớp lành tính áp đảo), khiến tỷ lệ báo nhầm 1% vẫn tạo số cảnh báo cấp luồng lớn hơn số luồng quét thật. Đây là căn cứ để hệ thống không cảnh báo đơn lẻ theo từng luồng mà gom theo địa chỉ IP nguồn.
- Hạn chế cần lưu ý là tập mở rộng được rút từ cùng tệp ghi lưu lượng với tập huấn luyện nên chưa đại diện hoàn toàn cho mạng Wi-Fi mới.

### 4.3.2. Hiệu năng, tài nguyên và năng lượng trên thiết bị thật

Bảng 4.3: Độ trễ suy luận một luồng (batch 1, ONNX Runtime CPU đơn luồng)

| Phép đo | Mô hình | Trung bình | P50 | P95 | P99 | Chậm nhất |
|:---|:---|---:|---:|---:|---:|---:|
| 1.000 lượt xen kẽ trên Máy 2 (macOS) | FP32 | 10,96 µs | 10,54 µs | 14,09 µs | 15,17 µs | 65,25 µs |
| | INT8 | 20,37 µs | 19,58 µs | 25,71 µs | 29,42 µs | 174,50 µs |
| 5 đợt x 2.000 lượt trên Máy 1 (Windows 11) | FP32 | 31,07 µs | 28,20 µs | 50,50 µs | 139,61 µs | 597,70 µs |
| | INT8 | 51,76 µs | 47,30 µs | 82,70 µs | 217,94 µs | 626,10 µs |

- Độ trễ trung bình của INT8 chỉ chiếm khoảng 1 - 3% ngân sách 2,0 ms; ngay cả lượt chậm nhất (626 µs trên Máy 1) vẫn thấp hơn nhiều so với giới hạn cho phép.
- **Bộ nhớ (tách lõi AI và lớp vỏ ứng dụng):** phần mô hình và ONNX Runtime chỉ tiêu tốn thêm 6,12 MB (FP32) và 6,50 MB (INT8) trên Máy 2, hoặc 5,55 - 6,09 MB qua 5 đợt đo trên Máy 1, đạt yêu cầu ≤ 10 MB. Mức này phụ thuộc phần nào vào cấp phát bộ nhớ của từng hệ điều hành: trên môi trường Linux thử nghiệm bổ sung (Python 3.11), mức tăng RSS dao động sát ngưỡng và ghi nhận vượt nhẹ lên 10,54 - 10,68 MB ở 5 lần chạy kiểm thử tự động từ 24/11 đến 11/12/2026. Toàn bộ tiến trình ứng dụng ở chế độ dòng lệnh chiếm 86,3 MB RSS do phải nạp trình thông dịch Python cùng các thư viện NumPy, ONNX Runtime, Scapy và psutil.
- **Chịu tải:** khi bơm lưu lượng dồn dập 10.000 gói/s vào hàng đợi 500 gói, hệ thống tiếp nhận 7.329 gói/s và loại bỏ 3.127/5.000 gói cũ (62,54%) theo cơ chế giữ kích thước cố định; ứng dụng không treo, RAM chỉ tăng thêm 0,08 MB và CPU đỉnh đạt 5,8%.
- **Tải CPU khi giám sát nền:** vận hành ứng dụng ở chế độ dòng lệnh trên lưu lượng mô phỏng trong 60 s cho thấy: trên Máy 1 (Windows 11, 12 luồng logic), bản INT8 (`78,1 gói/s`) dùng trung bình 2,35% một lõi (0,20% toàn máy, RSS tối đa 86,3 MB) còn bản FP32 (`79,9 gói/s`) dùng 2,35% (`2,348%`) một lõi (0,20% toàn máy, RSS tối đa 86,2 MB), gần như trùng nhau giữa hai mô hình vì chi phí nằm chủ yếu ở vòng thu nhận và trích đặc trưng. Trên Máy 2 (macOS, 8 lõi logic, 78,9 gói/s và 2.308 luồng), bản FP32 dùng trung bình 0,97% một lõi (0,12% toàn máy, RSS tối đa 85,6 MB), còn bản INT8 dùng 1,56% một lõi (0,20% toàn máy, RSS tối đa 98,7 MB). Tiêu chí < 1,5% chưa đạt nếu quy theo một luồng xử lý trên Windows 11 hoặc INT8 trên macOS, nhưng đạt rất thấp trên tổng công suất toàn máy. Chi phí CPU tỷ lệ thuận với mật độ luồng mới, trung bình khoảng 0,6 ms cho mỗi luồng gồm cả tách tiêu đề gói, trích đặc trưng, chuẩn hóa và suy luận.
- **Tiêu thụ năng lượng:** thực nghiệm đo mức xả pin trên Máy 1 ghi nhận công suất pin mỗi 10 s qua 4 lượt đo xen kẽ (2 lượt máy rảnh làm nền và 2 lượt chạy giám sát INT8), mỗi lượt kéo dài 44 phút ở chế độ pin và độ sáng màn hình cố định. Trên công suất nền khoảng 7,8 - 8,7 W của laptop rảnh, EdgeGuard làm tăng mức tiêu thụ ở cả 2 cặp đo đối chứng theo ba phép thống kê: tăng 94,2 mW (+1,21%) theo trung vị công suất tức thời, 206,8 mW (+2,37%) theo độ sụt dung lượng pin thực tế và 387,6 mW (+4,67%) theo trung bình công suất tức thời. Trên Máy 2, phép đo công suất riêng từng tiến trình bằng `powermetrics` (30 mẫu x 1 s, tách khỏi các tác vụ nền) ghi nhận tiến trình EdgeGuard chỉ dùng 6,29 ms CPU/s với `Energy Impact` 10,06 ở FP32 và 6,51 ms CPU/s với `Energy Impact` 11,24 ở INT8, chỉ chiếm 0,19% - 0,22% tổng `Energy Impact` toàn máy (`5.105 - 5.414`).

[[Hình 4.3: Số đo trên thiết bị thật so với ngân sách tài nguyên | draft/edgeguard-app/reports/figures/report_embedded_budget.png]]

Hình 4.3 quy đổi các số đo thực tế về tỷ lệ phần trăm so với trần ngân sách thiết kế (đường đứt nét mức 100%). Độ trễ chỉ sử dụng 1,0 - 2,6% ngân sách, RAM lõi AI sử dụng 65%, độ suy giảm F1 chỉ chiếm 2,1%. Cột màu đỏ duy nhất vượt ngưỡng là CPU tính theo một luồng xử lý ở mức 156,7%.

[[Hình 4.4: Phân bố độ trễ suy luận trên Máy 1 | draft/edgeguard-app/reports/figures/phase07_latency_distribution.png]]

Hình 4.4 cho thấy phân bố độ trễ của FP32 và INT8 qua 10.000 lượt đo trên Máy 1. Phân bố của INT8 dịch chuyển rõ về phía chậm hơn FP32 ở mọi phân vị, nhất quán với phân tích đồ thị 33 nút ONNX ở mục 3.3.5; ngay cả các điểm đuôi chậm nhất vẫn dưới 1 ms.

### 4.3.3. So sánh trước và sau tối ưu

Bảng 4.4 đặt mô hình gốc (FP32) và mô hình tối ưu (INT8 động) cạnh nhau trên toàn bộ hệ chỉ tiêu đánh giá hệ thống nhúng của học phần, trong đó thông lượng (số luồng/s) đóng vai trò tương đương chỉ số tốc độ khung hình (FPS) trong các bài toán thị giác máy tính.

Bảng 4.4: So sánh mô hình trước và sau lượng tử hóa INT8

| Chỉ số | FP32 (trước) | INT8 động (sau) | Thay đổi | Kịch bản đo |
|:---|---:|---:|:---|:---|
| Trọng số mô hình | 30.408 byte | 7.868 byte | Giảm 3,86 lần | Trích xuất cấu trúc ONNX |
| Tệp ONNX | 31,66 KB | 15,61 KB | Giảm 2,03 lần | Dung lượng đóng gói |
| Độ trễ trung bình, Máy 2 | 10,96 µs | 20,37 µs | Chậm hơn 1,86 lần | 1.000 lượt xen kẽ (macOS) |
| Độ trễ trung bình, Máy 1 | 31,07 µs | 51,76 µs | Chậm hơn 1,67 lần | 5 đợt x 2.000 lượt (Windows 11) |
| Thông lượng suy luận, Máy 2 | 91.241 luồng/s | 49.092 luồng/s | Giảm 46% | Suy luận thuần CPU đơn luồng |
| Thông lượng gồm trích đặc trưng, Máy 2 | 42.123 luồng/s | 36.390 luồng/s | Giảm 14% | Trích đặc trưng + suy luận |
| Accuracy và F1 holdout | 98,50%; 0,9851 | 98,50%; 0,9851 | Không đổi (400/400 mẫu trùng) | Tập kiểm thử cân bằng |
| Recall quét cổng, mở rộng | 98,70% (910/922) | 98,70% (910/922) | Không đổi | Tập mở rộng 108.611 luồng |
| Tỷ lệ báo nhầm, mở rộng | 1,03% (1.113 luồng) | 1,03% (1.114 luồng) | Tăng 1 luồng | Tập mở rộng 108.611 luồng |
| F1 mở rộng | 0,6180 | 0,6178 | Giảm 0,02 điểm phần trăm | Tập mở rộng 108.611 luồng |
| RAM tăng thêm khi nạp, Máy 2 | 6,12 MB | 6,50 MB | Tăng 0,38 MB | Đo RSS phiên ONNX Runtime |
| CPU ứng dụng, Máy 1 (1 luồng / toàn máy) | 2,35% / 0,20% | 2,35% / 0,20% | Tương đương | Mô phỏng tải 60 s (Windows 11) |
| CPU ứng dụng, Máy 2 (1 luồng / toàn máy) | 0,97% / 0,12% | 1,56% / 0,20% | Tăng 1,60 lần | Mô phỏng tải 60 s (macOS) |
| Năng lượng tiến trình, Máy 2 (Energy Impact) | 10,06 (0,19% máy) | 11,24 (0,22% máy) | Tăng 11,7% (0,22 ms CPU/s) | `powermetrics` theo PID (30 x 1 s) |

Lượng tử hóa đạt trọn vẹn mục tiêu nén dung lượng và bảo toàn độ chính xác: phần trọng số giảm 3,86 lần, điểm F1 mở rộng chỉ giảm 0,02 điểm phần trăm (nhỏ hơn nhiều so với giới hạn 1%). Đổi lại, độ trễ suy luận tăng 1,7 - 1,9 lần và bộ nhớ phiên tăng 0,38 MB do chi phí nút lượng tử hóa động tại thời điểm chạy (mục 3.3.5). Trên thực tế vận hành cả chuỗi, tải CPU ở Máy 1 gần như không đổi (~2,35% một lõi), trong khi trên Máy 2 bản INT8 làm tải CPU tăng từ 0,97% lên 1,56% một lõi và `Energy Impact` tiến trình nhích nhẹ từ 10,06 lên 11,24 (vẫn chỉ bằng 0,22% tổng mức tiêu thụ toàn máy). Vì cả hai bản đều nhanh hơn ngân sách 2,0 ms tới hàng chục lần, việc lựa chọn bản INT8 vẫn hợp lý cho mục tiêu thu gọn trọng số vừa bộ nhớ đệm L1.

### 4.3.4. Kiểm thử luồng phân loại từ đầu đến cuối

Để đánh giá toàn bộ chuỗi xử lý ứng dụng thay vì chỉ kiểm tra mô hình tách rời, nhóm tạo kịch bản phát gói tin tổng hợp bằng Scapy mô phỏng lưu lượng HTTPS hợp lệ (bắt tay, TLS, trao đổi dữ liệu, đóng kết nối), truy vấn DNS và bốn kiểu quét cổng `nmap` (`-sS`, `-sT`, cổng đóng và cổng mở). Các gói tin đi qua đầy đủ bộ lọc thu nhận, trích đặc trưng, mô hình INT8, bộ gom cảnh báo và quản lý trạng thái theo nhịp 50 ms với 10 độ lệch pha khác nhau dưới nhiều mức RTT giả lập.

- **Khả năng phát hiện quét cổng:** kịch bản quét 20 cổng với RTT ≤ 5 ms được phát hiện chính xác 10/10 lần chạy ở cả bốn kiểu quét; thời gian phát cảnh báo chậm nhất là 0,065 s tính từ gói đầu tiên (nhanh hơn nhiều so với giới hạn 3 s) và liệt kê đúng dải cổng bị dò.
- **Triệt tiêu cảnh báo nhầm sau hiệu chỉnh thiết kế:** ở thiết kế thử nghiệm phân loại luồng dở dang, kết nối mới bắt tay 3 bước của trình duyệt có đặc điểm gần với phiên dò `nmap -sT` vào cổng mở, khiến kịch bản trình duyệt mở sẵn 6 kết nối tới cổng 443 rồi chờ 0,5 s bị báo động nhầm ở 60/70 lần chạy, kịch bản máy chủ nội bộ phản hồi chậm 20 ms bị báo nhầm ở 8/70 lần chạy, đồng thời nhận nhầm chính máy bảo vệ là nguồn quét. Sau khi sửa về cơ chế chỉ phân loại khi luồng kết thúc (`FIN`/`RST` hoặc rảnh quá 3 s) và lọc riêng luồng đến từ máy khác (mục 3.3.3), toàn bộ 35 cấu hình lưu lượng bình thường (kể cả kết nối mở sẵn chờ tới 4 s) đạt 0 cảnh báo nhầm, trong khi thời gian phát hiện quét cổng giữ nguyên ở 0,065 s (Hình 4.5).

[[Hình 4.5: Tỷ lệ lần chạy có cảnh báo nhầm trước và sau khi sửa thời điểm phân loại | draft/edgeguard-app/reports/figures/report_false_alerts.png]]

### 4.3.5. Kiểm thử quét nmap thật qua Wi-Fi

Ngày 02/12/2026, nhóm thiết lập kịch bản thực địa giữa hai laptop trong cùng mạng Wi-Fi nội bộ: máy tấn công Windows 11 (`192.168.1.132`) thực hiện quét 24 cổng (`22, 80, 443, 8000 - 8020`) nhắm vào Máy 2 (`192.168.1.164`, card Wi-Fi `en0`) đang bật EdgeGuard ở chế độ INT8 cùng 3 dịch vụ HTTP tại các cổng `8000`, `8001`, `8002`. Kết thúc 3 đợt quét (mỗi đợt khoảng 10 s), hệ thống bắt và gắn nhãn đúng 137 luồng quét cổng từ máy tấn công (44 - 47 luồng mỗi đợt, phủ đủ 24/24 cổng mục tiêu với xác suất 0,72 - 0,91) và phát sinh 10 cảnh báo chính xác địa chỉ IP máy tấn công.

Trong hai ngày 03/12 - 04/12/2026, sau khi khắc phục lỗi bỏ qua tham số chọn card mạng và bổ sung cơ chế giữ thẻ cảnh báo 30 giây, nhóm tiếp tục kiểm thử tính năng chặn IP trực tiếp trên tường lửa thật. Hình 4.6 và Hình 4.7 ghi lại giao diện cảnh báo và cô lập IP trên máy được bảo vệ; Hình 4.8 minh họa kết quả quét nhìn từ phía máy tấn công trong đợt thử ngày 02/12 khi bị tường lửa cô lập.

[[Hình 4.6: Popup bật cảnh báo quét cổng từ 192.168.1.136 kèm nút chặn IP | docs/screenshots/09_live_nmap_alert_block_button.png]]

Hình 4.6 ghi nhận trạng thái báo động đỏ (`INTRUSION ALERT!`) khi phát hiện 3 luồng quét từ máy tấn công `192.168.1.136` trong cửa sổ 3 s; thẻ cảnh báo hiển thị nút `Block IP Now` và được giữ tối thiểu 30 s để người dùng kịp thao tác.

[[Hình 4.7: Popup sau khi chặn IP thành công | docs/screenshots/11_live_popup_ip_isolated_blocked.png]]

Hình 4.7 cho thấy giao diện sau khi người dùng nhấn chặn trong một đợt thử kế tiếp (nguồn `192.168.1.189`): nút thao tác chuyển thành `IP Isolated (Blocked)`. Trên macOS, mô-đun tường lửa thêm luật định tuyến lỗ đen (`route add <IP> 127.0.0.1 -blackhole`) để loại bỏ toàn bộ lưu lượng đáp trả về máy tấn công; địa chỉ bị cô lập đồng thời được lưu trong thẻ `Blocked IPs` để người dùng theo dõi hoặc gỡ chặn khi cần.

[[Hình 4.8: Kết quả quét nmap khi bị chặn: 24/24 cổng ở trạng thái filtered | docs/screenshots/08_windows_nmap_filtered_terminal.png]]

Hình 4.8 chụp màn hình dòng lệnh trên máy tấn công Windows 11 (`192.168.1.132`) lúc 15:51 ngày 02/12/2026 sau khi IP này bị tường lửa cô lập: lệnh `nmap -sT -Pn -p 22,80,443,8000-8020 192.168.1.164` hoàn tất sau 12,75 s và ghi nhận toàn bộ 24/24 cổng (bao gồm 3 cổng HTTP đang mở) chuyển sang trạng thái `filtered`, ngăn hoàn toàn việc thu thập thông tin dịch vụ đang chạy.

Quá trình vận hành thực tế qua Wi-Fi cũng được ghi hình thành video thuyết minh độ phân giải 2210x1440 với thời lượng 2 phút 01 giây. Phép đo kiểm chứng đường truyền không dây ngay trên giao diện Wi-Fi `en0` tới điểm truy cập `192.168.1.1` (30 gói `ping`, mất gói 0%) ghi nhận RTT một chặng đạt trung vị 5,00 ms (nhỏ nhất 4,14 ms, trung bình 11,17 ms, lớn nhất 69,47 ms); do lưu lượng giữa hai máy trong cùng mạng phải qua hai chặng không dây, RTT thực tế thường rơi vào vùng ≥ 6 - 10 ms, làm cơ sở thực nghiệm trực tiếp cho phân tích giới hạn dò cổng đóng ở mục 4.3.6.

### 4.3.6. Giới hạn theo RTT và thí nghiệm bổ sung

Với một lần dò vào cổng đóng, thời lượng của luồng đúng bằng độ trễ RTT của đường truyền. Trong tập huấn luyện 2.000 mẫu, luồng quét cổng có thời lượng trung vị chỉ khoảng 0,7 ms, do đó xác suất dự đoán quét cổng giảm dần khi RTT tăng lên: đạt 0,71 tại RTT 5 ms, giảm xuống 0,64 tại 6 ms và còn 0,45 tại 10 ms (Hình 4.9). Ngược lại, từng lần dò vào *cổng mở* vẫn được mô hình nhận diện tốt tới RTT 30 ms (`-sS`) và 80 ms (`-sT`). Vì bộ gom cảnh báo yêu cầu ít nhất 3 luồng quét trong 3 s (mục 3.3.3), ở dải RTT cao một đợt quét chỉ bật cảnh báo nếu máy nạn nhân mở đủ số cổng. Kết quả tái lập đợt quét `nmap -sS` 100 cổng cho thấy tại RTT 1 ms cả 4 mức số cổng mở (1, 2, 3, 5) đều kích hoạt cảnh báo 10/10 lần; nhưng tại RTT 10 ms và 20 ms, máy chỉ mở 1 hoặc 2 cổng không kích hoạt lần nào (0/10), trong khi máy mở từ 3 cổng trở lên vẫn cảnh báo đủ 10/10 lần. Do máy tính cá nhân thường mở rất ít cổng lắng nghe, nguy cơ bỏ sót đợt quét tăng lên khi RTT vượt quá khoảng 6 ms. Đây là biểu hiện rõ nét của sự lệch miền dữ liệu giữa lưu lượng mạng có dây trong bộ dữ liệu công khai và mạng Wi-Fi thực tế.

[[Hình 4.9: Xác suất quét cổng của một lần dò theo RTT | draft/edgeguard-app/reports/figures/report_rtt_sweep.png]]

Để đánh giá khả năng khắc phục giới hạn này, nhóm thực hiện thí nghiệm bổ sung bằng cách huấn luyện lại mô hình FP32 với các bản sao luồng quét ngắn được cộng thêm giá trị RTT giả lập theo 5 seed ngẫu nhiên khác nhau (mô hình triển khai thực tế vẫn giữ nguyên không thay đổi). Kết quả tổng hợp ở Bảng 4.5.

Bảng 4.5: Thí nghiệm tăng cường RTT (ngưỡng 0,70, trung bình 5 seed)

| Cấu hình | Tỷ lệ báo nhầm (mở rộng) | Dải 5 seed | Recall (mở rộng) | Số seed phát hiện dò cổng đóng ở RTT 1 / 5 / 10 / 30 / 50 ms |
|:---|:---:|:---:|:---:|:---:|
| Gốc | 1,11% | 0,81 - 1,68% | 98,72% | 4 / 0 / 0 / 0 / 0 |
| Tăng cường nhẹ (1 bản sao, tới 15 ms) | 1,24% | 0,90 - 1,87% | 98,50% | 4 / 4 / 4 / 4 / 3 |
| Tăng cường mạnh (3 bản sao, tới 40 ms) | 1,77% | 1,21 - 1,97% | 98,94% | 4 / 4 / 4 / 4 / 4 |

- Mô hình cấu hình gốc tại seed 42 tái tạo trùng khớp mô hình FP32 gốc ở ngưỡng 0,70 (911 luồng báo nhầm và 909 luồng quét phát hiện đúng trên tập mở rộng).
- Chỉ thay đổi seed khởi tạo trọng số, tỷ lệ báo nhầm trên tập mở rộng đã biến thiên trong khoảng 0,81% - 1,68%, cho thấy kích thước holdout 400 mẫu còn hẹp để chọn ra mô hình ổn định tuyệt đối.
- Dữ liệu tăng cường giúp mở rộng ngưỡng phát hiện dò cổng đóng lên tới 30 - 50 ms ở 4/5 seed nhưng làm tăng tỷ lệ báo nhầm (từ 1,11% lên 1,77% ở cấu hình 3 bản sao). Đáng chú ý, ở mỗi cấu hình vẫn tồn tại 1/5 seed không phát hiện gói dò cổng đóng ngay tại RTT 1 ms (seed 45 ở bản gốc và seed 43 ở hai cấu hình tăng cường). Hiện tượng này phản ánh độ nhạy của ranh giới phân tách đối với khởi tạo ngẫu nhiên tại vùng mẫu thưa: mô hình 13 đặc trưng không sử dụng số lượng cờ TCP, trong khi chỉ có 22,8% luồng quét trong tập huấn luyện 2.000 mẫu mang đúng 1 gói chiều đi tương ứng gói dò tổng hợp. Do sự đánh đổi giữa khả năng phát hiện ở RTT cao và tỷ lệ báo nhầm chưa đạt độ ổn định cần thiết, nhóm giữ nguyên mô hình hiện hành và ghi nhận điểm này làm cơ sở cho hướng thu thập dữ liệu Wi-Fi thật ở Chương 5.

### 4.3.7. Kiểm thử tự động toàn vẹn hệ thống

Để bảo đảm độ tin cậy khi triển khai đa nền tảng, nhóm xây dựng bộ kiểm thử tự động gồm 276 ca kiểm thử bao phủ xuyên suốt các phân hệ kỹ thuật của EdgeGuard NIDS: xác thực định dạng mô hình ONNX FP32/INT8 và sai số sau lượng tử hóa, đối chiếu nhất quán 15 đặc trưng giữa giai đoạn tiền xử lý ngoại tuyến và trích xuất gói tin trực tuyến, kiểm thử phát lại luồng phân loại khép kín cho 4 phép dò `nmap` (`-sS` và `-sT`, mỗi kiểu vào cổng mở và cổng đóng) và 35 kịch bản lướt web hợp lệ, kiểm thử xử lý ngắt an toàn, hiển thị trạng thái khay hệ thống, bộ slide và bản Word của báo cáo. Khi thực thi trên Unix, bộ kiểm thử đạt 273 ca, 2 ca bỏ qua có điều kiện và 1 ca `xfail` được dự báo trước (giới hạn phát hiện dò cổng đóng ở RTT 10 ms); trên Windows 11 đạt 272 ca, 3 ca bỏ qua (2 ca chỉ chạy trên Unix và 1 ca gửi tín hiệu ngắt cho tiến trình con, việc Windows không hỗ trợ) và cùng 1 ca `xfail`.

### 4.3.8. So sánh với nghiên cứu liên quan

Bảng 4.6: Định vị đề tài so với các nghiên cứu liên quan đã trích dẫn

| Nghiên cứu | Nền tảng chạy | Mô hình & Dữ liệu | Kích thước / Bộ nhớ | Kết quả chính |
|:---|:---|:---|:---|:---|
| Qazi và cộng sự [4] | Không nêu thiết bị biên | 1D-CNN (4 lớp tấn công, CIC-IDS2017) | Không công bố đo đạc biên | Accuracy 98,96% |
| Im và Lee [5] | Vi điều khiển nRF52840 | CNN nhỏ (mạng CAN ô tô) | 20,44 kB flash, 26,44 kB RAM (chưa lượng tử) | Triển khai trực tiếp trên vi điều khiển |
| Nguyen và cộng sự [6] | Raspberry Pi làm gateway | Mạng nơ-ron sâu (10 lớp tấn công IoT) | Không công bố nén INT8 | Accuracy 99,57%; ~10.600 gói/s |
| **EdgeGuard NIDS** | **Laptop cá nhân, CPU đơn luồng** | **1D-CNN INT8 (PortScan, CIC-IDS2017 & thực địa Wi-Fi)** | **Trọng số 7.868 byte; RAM lõi tăng 5,6 - 6,5 MB** | **Accuracy holdout 98,50%; độ trễ 20 - 52 µs/luồng; tải tối đa 7.329 gói/s** |

Các thông số giữa những công trình không thể quy đổi trực tiếp do khác tập dữ liệu, số lớp tấn công và cấu trúc phần cứng. Tuy nhiên, Bảng 4.6 làm rõ đóng góp trọng tâm của đề tài: kế thừa mô hình 1D-CNN nhẹ trên CIC-IDS2017 từ [4], đưa về triển khai ngoại tuyến ngay trên thiết bị đầu cuối thay cho gateway [6] hoặc vi điều khiển chuyên dụng [5], đồng thời hoàn thiện chu trình lượng tử hóa INT8 kèm đo đạc định lượng đầy đủ cả độ chính xác, độ trễ phân vị, bộ nhớ, CPU và năng lượng tiêu thụ thực tế trong điều kiện dùng chung thiết bị.

# Chương 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết luận

Đồ án đã xây dựng EdgeGuard NIDS, một hệ thống AI biên chạy trọn vẹn trên laptop của người dùng: card mạng có sẵn làm cảm biến, CPU làm bộ xử lý suy luận, khay hệ thống và tường lửa làm cơ cấu chấp hành, không dùng phần cứng ngoài và không gửi dữ liệu ra khỏi máy. Bảng 5.1 đối chiếu kết quả với mục tiêu trong đề cương.

Bảng 5.1: Đối chiếu kết quả với mục tiêu

| Mục tiêu | Kết quả | Đánh giá |
|:---|:---|:---:|
| 15 đặc trưng luồng, chuẩn hóa `log1p` trên thiết bị | Trích đủ 15 đặc trưng từ gói tin thật; mô hình dùng 13 | Đạt |
| FP32: accuracy và F1 ≥ 98% trên tập cân bằng | 98,50% và 0,9851 trên 400 mẫu holdout | Đạt |
| INT8: nén khoảng 3 - 4 lần, suy giảm độ chính xác < 1% | Trọng số giảm 3,86 lần (7.868 byte); tệp ONNX giảm 2,03 lần (15,61 KB); F1 giảm 0,02 điểm phần trăm | Đạt phần trọng số và độ chính xác; tệp ONNX lớn hơn dự kiến |
| Độ trễ < 2,0 ms, thông lượng > 800 luồng/s | 20 - 52 µs mỗi luồng; lượt chậm nhất 0,63 ms; 49.092 luồng/s | Đạt |
| RAM ≤ 10 MB khi chạy nền | Phần lõi mô hình + ONNX Runtime tăng thêm 5,6 - 6,5 MB trên Windows và macOS, vượt 10 MB ở 5 lần chạy CI trên Linux (24/11 - 11/12); cả tiến trình Python ở chế độ dòng lệnh chiếm 86,3 MB RSS | Đạt cho phần lõi AI trên Windows và macOS, sát ngưỡng trên Linux; không đạt nếu tính cả tiến trình |
| CPU < 1,5% khi giám sát nền | 2,35% một luồng xử lý, 0,20% toàn máy (mô phỏng 38 luồng/s) | Không đạt theo một luồng xử lý |
| Khay hệ thống và popup cảnh báo < 3 s | Ba trạng thái an toàn, giám sát, cảnh báo; cảnh báo sau 0,065 s ở RTT ≤ 5 ms (kiểm thử phát lại) | Đạt |
| Kiểm thử quét `nmap` thật từ máy khác cùng mạng Wi-Fi | Đợt 02/12: 137 luồng quét, đủ 24/24 cổng, 10 cảnh báo đúng IP máy tấn công; đợt 03/12 - 04/12: cảnh báo, chặn và gỡ chặn IP bằng tường lửa thật (mục 4.3.5) | Đạt |
| Đánh giá tiêu thụ năng lượng | Đo xả pin 4 lượt 44 phút trên Máy 1: EdgeGuard tăng 94,2 - 387,6 mW (+1,21% đến +4,67%) trên nền ~8 W | Đạt |

Ngoài các chỉ số, đồ án rút ra ba bài học cho AI trên thiết bị nhúng:

- **Lượng tử hóa không tự động làm nhanh hơn.** Với mô hình nhỏ khoảng 17 nghìn phép nhân cộng, lượng tử hóa động thêm 22 nút vào đồ thị và chậm hơn FP32; lợi ích chắc chắn là dung lượng.
- **Phải kiểm thử cả chuỗi, không chỉ mô hình.** Mô hình đạt độ chính xác cao trên tập dữ liệu, nhưng thời điểm gọi mô hình trong ứng dụng từng gây báo động nhầm ở 60/70 lần chạy với kết nối mở sẵn của trình duyệt; lỗi này chỉ lộ ra khi phát lại gói tin qua đúng chuỗi xử lý của ứng dụng.
- **Dữ liệu huấn luyện phải khớp điều kiện triển khai.** Hai phần ba luồng quét trong tập dữ liệu có thời lượng dưới 1 ms (trung vị 0,69 ms); khi chạy trên Wi-Fi với RTT vài mili giây, mô hình bỏ sót dò cổng đóng.

**Điều chỉnh kỹ thuật trong quá trình thực hiện:**

- Từ ngưỡng thiết kế ban đầu 10 luồng, hệ thống tinh chỉnh ngưỡng cảnh báo xuống 3 luồng khác nhau trong 3 s theo IP nguồn để bật kịp trong đợt quét ngắn, đồng thời gom theo IP để một kết nối nhận nhầm đơn lẻ không kích hoạt báo động.
- Bổ sung chức năng chặn IP kẻ tấn công qua tường lửa (mục 3.3.3), mặc định chỉ mô phỏng, chỉ chặn thật khi chạy với chế độ kích hoạt tường lửa và đủ quyền quản trị; luôn loại trừ gateway, DNS và địa chỉ của chính máy để tránh tự cô lập mạng.
- Tập trung kiểm thử thực nghiệm chính vào quét TCP SYN và TCP Connect; các kiểu quét TCP Null, FIN và UDP được ghi nhận là hạn chế, kèm hướng khắc phục ở mục 5.2.

**Đối chiếu với kế hoạch thực hiện 7 tuần (21/10 - 08/12/2026):** các tuần 1 - 4 (khảo sát, dữ liệu, đặc trưng, mô hình FP32) hoàn thành đúng tiến độ. Lượng tử hóa INT8 của tuần 5 hoàn tất ngày 18/11; bộ bắt gói và ứng dụng khay hệ thống của tuần 6 hoàn thành sớm vào ngày 10/11 và 19/11. Các thực nghiệm đo đạc, kiểm thử tự động và thử nghiệm thực địa qua Wi-Fi của tuần 7 được thực hiện trong kỳ (02/12 - 04/12). Về chỉ tiêu kỹ thuật, mức tải CPU tính trên một luồng xử lý vẫn chưa đạt (2,35% so với giới hạn 1,5%) và là trọng tâm tối ưu ở mục 5.2.

## 5.2. Hạn chế chưa giải quyết và hướng khắc phục

- **CPU vượt ngưỡng:** ứng dụng dùng 2,35% một luồng xử lý, vượt giới hạn 1,5%. Phần lớn chi phí nằm ngoài mô hình (khoảng 0,6 ms mỗi luồng cho trích đặc trưng, chuẩn hóa và suy luận, trong khi riêng suy luận chỉ 20 - 52 µs). Hướng khắc phục: đo chi phí từng bước để tìm điểm nóng, gom nhiều luồng vào một lần gọi mô hình, giảm nhịp kiểm tra khi mạng rảnh, viết lại vòng xử lý bằng C/C++.
- **Bộ nhớ cả tiến trình lớn:** phần mô hình chỉ tăng thêm khoảng 6,5 MB, nhưng cả tiến trình Python chiếm 86,3 MB; trên Linux phần mô hình có lúc vượt 10 MB. Hướng khắc phục: dùng runtime C/C++ hoặc bản ONNX Runtime tối giản thay cho trình thông dịch Python.
- **Bỏ sót quét cổng khi RTT lớn:** từ khoảng 6 ms, mô hình bỏ sót dò cổng đóng; máy chỉ mở 1 - 2 cổng không bật cảnh báo ở RTT 10 - 20 ms. Nguyên nhân là luồng quét trong dữ liệu huấn luyện rất ngắn (thời lượng trung vị 0,69 ms). Hướng khắc phục: thu lưu lượng quét thật trên Wi-Fi để huấn luyện lại; thí nghiệm tăng cường RTT ở mục 4.3.6 là bước đầu nhưng chưa ổn định giữa các seed.
- **Đánh giá chưa độc lập hoàn toàn:** tập mở rộng lấy từ cùng tệp ghi lưu lượng với dữ liệu huấn luyện, holdout chỉ 400 mẫu. Hướng khắc phục: đánh giá trên lưu lượng của ngày khác hoặc lưu lượng tự thu.
- **INT8 động chậm hơn FP32:** lượng tử hóa chưa mang lại lợi ích tốc độ. Hướng khắc phục: dùng lượng tử hóa tĩnh (nhanh hơn bản động ở Bảng 3.5), hoặc chạy trên phần cứng có lệnh tính số nguyên, NPU.
- **Phạm vi tấn công hẹp:** mới kiểm thử quét SYN và quét kết nối. Hướng khắc phục: bổ sung dữ liệu và kiểm thử cho quét Null, FIN, UDP và quét chậm kéo dài.

## 5.3. Hướng phát triển

- **Dữ liệu và mô hình:** xây dựng tập lưu lượng Wi-Fi có nhãn với RTT thực tế và cờ TCP đúng giao thức (CIC-IDS2017 ghi SYN = 0 cho mọi luồng quét nên mô hình hiện bỏ hai đặc trưng đếm cờ), chọn mô hình trên tập lớn hơn holdout 400 mẫu.
- **Phần cứng nhúng khác:** chuyển mô hình lên vi điều khiển hoặc NPU của laptop để đối chiếu với các nghiên cứu TinyML [5].

# TÀI LIỆU THAM KHẢO

[1] G. F. Lyon, *Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning*. Sunnyvale, CA, USA: Insecure.Com LLC, 2009.

[2] I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in *Proc. 4th Int. Conf. Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116, doi: 10.5220/0006639801080116.

[3] M. Roopak, G. Y. Tian, and J. Chambers, "Deep learning models for cyber security in IoT networks," in *Proc. 2019 IEEE 9th Annu. Computing and Communication Workshop and Conf. (CCWC)*, Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.

[4] E. U. H. Qazi, A. Almorjan, and T. Zia, "A one-dimensional convolutional neural network (1D-CNN) based deep learning system for network intrusion detection," *Applied Sciences*, vol. 12, no. 16, Art. no. 7986, 2022, doi: 10.3390/app12167986.

[5] H. Im and S. Lee, "TinyML-based intrusion detection system for in-vehicle network using convolutional neural network on embedded devices," *IEEE Embedded Systems Letters*, vol. 17, no. 2, pp. 67-70, Apr. 2025, doi: 10.1109/LES.2024.3475470.

[6] X.-H. Nguyen, X.-D. Nguyen, H.-H. Huynh, and K.-H. Le, "Realguard: A lightweight network intrusion detection system for IoT gateways," *Sensors*, vol. 22, no. 2, Art. no. 432, 2022, doi: 10.3390/s22020432.

[7] P.-C. Nguyen, Q.-T. Nguyen, and K.-H. Le, "An ensemble feature selection algorithm for machine learning based intrusion detection system," in *Proc. 2021 8th NAFOSTED Conf. Information and Computer Science (NICS)*, Hanoi, Vietnam, 2021, pp. 50-54, doi: 10.1109/NICS54270.2021.9701577.

[8] W. Eddy, Ed., "Transmission Control Protocol (TCP)," RFC 9293, Internet Engineering Task Force, Aug. 2022.

[9] B. Jacob et al., "Quantization and training of neural networks for efficient integer-arithmetic-only inference," in *Proc. IEEE/CVF Conf. Computer Vision and Pattern Recognition (CVPR)*, 2018, pp. 2704-2713.

[10] A. Paszke et al., "PyTorch: An imperative style, high-performance deep learning library," in *Advances in Neural Information Processing Systems 32 (NeurIPS)*, 2019, pp. 8024-8035.

[11] ONNX Runtime developers, "ONNX Runtime," 2021. [Online]. Available: https://onnxruntime.ai (Accessed: Dec. 01, 2026).

[12] P. Biondi and the Scapy community, "Scapy: Packet crafting for Python," 2024. [Online]. Available: https://scapy.net (Accessed: Dec. 01, 2026).

[13] E. B. Wilson, "Probable inference, the law of succession, and statistical inference," *J. Amer. Statist. Assoc.*, vol. 22, no. 158, pp. 209-212, Jun. 1927.

[14] Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages," *Psychometrika*, vol. 12, no. 2, pp. 153-157, Jun. 1947, doi: 10.1007/BF02295996.

[15] K. Hinum, "Apple M1 Pro processor - Benchmarks and specs," Notebookcheck, Nov. 2021. [Online]. Available: https://www.notebookcheck.net/Apple-M1-Pro-Processor-Benchmarks-and-Specs.579915.0.html (Accessed: Dec. 02, 2026).

# PHỤ LỤC

## Phụ lục A. Đối chiếu mã nguồn, kịch bản thực nghiệm và tệp số liệu

Để giữ tính súc tích cho nội dung báo cáo chính, toàn bộ tên sổ tay thực nghiệm, mã nguồn kịch bản đo đạc và tệp kết quả JSON tương ứng với từng bảng, hình vẽ trong Chương 3 và Chương 4 được tổng hợp trong bảng dưới đây.

| Nội dung trong báo cáo | Sổ tay / Kịch bản thực thi | Tệp số liệu / Hiện vật đối chứng |
|:---|:---|:---|
| Phân tích chi phí theo số đặc trưng (Mục 3.3.4, Hình 3.4) | `draft/edgeguard-app/notebooks/02_feature_selection_ablation_80_vs_15.ipynb`, `scripts/compare_feature_sets.py` | `reports/phase03_feature_set_comparison.json` |
| Huấn luyện 1D-CNN FP32 (Mục 3.3.4, Hình 4.2, Bảng 3.4, 4.1) | `draft/edgeguard-app/notebooks/03_model_training_1dcnn.ipynb`, `scripts/train_baseline_fp32.py` | `reports/phase03_baseline_fp32_metrics.json`, `models/edgeguard_fp32.onnx` |
| Lượng tử hóa INT8 (Mục 3.3.5, Bảng 3.5, Hình 3.5) | `draft/edgeguard-app/notebooks/04_post_training_quantization_int8.ipynb`, `scripts/quantize_int8.py` | `reports/phase04_int8_quantization.json`, `models/edgeguard_int8.onnx` |
| Độ chính xác mở rộng, Wilson & McNemar (Mục 4.3.1, Bảng 4.2) | `scripts/evaluate_extended.py` | `reports/phase07_extended_evaluation.json` |
| Đo độ trễ & bộ nhớ 1.000 lượt trên Máy 2 (Mục 4.3.2, Bảng 4.3, 4.4) | `scripts/measure_latency.py` | `reports/empirical_benchmark_metrics.json` |
| Đo độ trễ 10.000 lượt trên Máy 1 (Mục 4.3.2, Hình 4.4) | `draft/edgeguard-app/notebooks/05_latency_memory_benchmark.ipynb` | `reports/phase07_latency_memory.json` |
| Đo CPU thực thi và mức xả pin (Mục 4.3.2, Bảng 4.4, 5.1) | `scripts/measure_live_cpu.py` (Máy 1 & Máy 2, FP32/INT8), `scripts/measure_battery_drain.py`, `powermetrics --show-process-energy` | `reports/phase07_live_cpu.json`, `reports/phase07_live_cpu_fp32.json`, `reports/phase07_live_cpu_macos_fp32.json`, `reports/phase07_live_cpu_macos_int8.json`, `reports/phase07_battery_drain.json` |
| Kiểm thử luồng phân loại & giới hạn RTT (Mục 4.3.4, 4.3.6, Hình 4.5, 4.9, Bảng 4.5) | `scripts/evaluate_flow_classification.py`, `scripts/scan_open_ports_rtt.py`, `scripts/rtt_augmentation_experiment.py` | `reports/flow_classification_e2e.json`, `reports/scan_open_ports_rtt.json`, `reports/rtt_augmentation_experiment.json` |
| Kiểm thử quét `nmap` thực tế qua Wi-Fi & video minh họa (Mục 4.3.5, Hình 4.6 - 4.8) | Đợt quét 02/12 (tệp JSON, ảnh `08`) và đợt chặn IP bằng tường lửa thật 03/12 - 04/12 (`--live-firewall`, ảnh `09` - `15`) | `reports/real_nmap_test_macos.json`, `docs/screenshots/01..15`, `demo/Link_video_demo.txt` |
| Sơ đồ khối và biểu đồ tổng hợp (Hình 3.1 - 3.3, 3.5, 4.3, 4.5, 4.9) | `scripts/make_report_diagrams.py` (Hình 3.1 - 3.3, thông số lấy từ mã nguồn), `scripts/make_report_figures.py` (các hình còn lại, đọc số từ các tệp JSON ở các dòng trên) | Các tệp `report_architecture.png` ... `report_rtt_sweep.png` trong `reports/figures/` |

[^1]: I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in *Proc. 4th Int. Conf. Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116, doi: 10.5220/0006639801080116 (tập dữ liệu CIC-IDS2017 tại https://www.unb.ca/cic/datasets/ids-2017.html).
[^2]: W. Eddy, Ed., "Transmission Control Protocol (TCP)," RFC 9293, Internet Engineering Task Force (IETF), Aug. 2022 (thay thế và chuẩn hóa đặc tả RFC 793).
[^3]: G. F. Lyon, *Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning*. Insecure.Com LLC, 2009 (tài liệu chính thức tại https://nmap.org).
[^4]: B. Jacob et al., "Quantization and training of neural networks for efficient integer-arithmetic-only inference," in *Proc. IEEE/CVF CVPR*, 2018, pp. 2704-2713.
[^5]: Open Neural Network Exchange (ONNX) Specification và ONNX Runtime CPU Engine, Linux Foundation AI & Data / Microsoft, https://onnx.ai và https://onnxruntime.ai.
[^6]: E. B. Wilson, "Probable inference, the law of succession, and statistical inference," *J. Amer. Statist. Assoc.*, vol. 22, no. 158, pp. 209-212, Jun. 1927.
[^7]: K. Hinum, "Apple M1 Pro processor - Benchmarks and specs," Notebookcheck, Nov. 2021, https://www.notebookcheck.net/Apple-M1-Pro-Processor-Benchmarks-and-Specs.579915.0.html.
[^8]: Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages," *Psychometrika*, vol. 12, no. 2, pp. 153-157, Jun. 1947, doi: 10.1007/BF02295996.
