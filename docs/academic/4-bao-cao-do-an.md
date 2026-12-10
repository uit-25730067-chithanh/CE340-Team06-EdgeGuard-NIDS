<!--
Bản nguồn báo cáo đồ án CE340 (Phase 09). Sinh Word từ biểu mẫu docs/templates/4_mau_bao_cao_do_an.docx (bản cập nhật Buổi 7 ngày 09/12/2026).
Quy ước: "# Chương n." là Heading 1, "# TIÊU ĐỀ" không có chữ Chương là tiêu đề không đánh số (Title), "## n.m." Heading 2, "### n.m.k." Heading 3; dòng "[[Hình n.k: chú thích | đường dẫn]]"
là hình; dòng "Bảng n.k: chú thích" ngay trước một bảng Markdown là chú thích bảng. Mọi số liệu lấy từ file JSON trong
draft/edgeguard-app/reports/ (ghi nguồn ở chú thích). Trạng thái: bản hoàn thiện đầy đủ 5 chương kèm Mục 1.5 tỷ lệ đóng góp thành viên, sẵn sàng biên dịch sang docs/CE340_Bao_cao_do_an.docx.
Bìa (cập nhật theo dặn dò Buổi 7 ngày 09/12/2026): đơn vị ghi "KHOA KHOA HỌC MÁY TÍNH"; bỏ dòng "CỬ NHÂN NGÀNH ...".
-->

# LỜI CẢM ƠN

Nhóm xin chân thành cảm ơn ThS. Phan Đình Duy đã hướng dẫn nhóm trong suốt học phần Trí tuệ nhân tạo cho hệ thống nhúng, từ định hướng xem máy tính cá nhân như một thiết bị biên, cách tận dụng card mạng làm nguồn dữ liệu, tới các kỹ thuật tối ưu mô hình cho phần cứng hạn chế. Nhóm cũng cảm ơn Khoa Kỹ thuật Máy tính và Khoa Khoa học Máy tính, Trường Đại học Công nghệ Thông tin - ĐHQG-HCM đã tạo điều kiện để nhóm thực hiện và hoàn thiện đồ án này.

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

Trí tuệ nhân tạo cho hệ thống nhúng đặt câu hỏi: làm sao chạy mô hình học máy ngay tại nơi dữ liệu sinh ra, với tài nguyên hữu hạn, thay vì gửi dữ liệu lên máy chủ. Đồ án trả lời câu hỏi đó cho một bài toán cụ thể và gần gũi: phát hiện quét cổng trên máy tính xách tay khi dùng Wi-Fi công cộng. Thay vì mua bo mạch hay cảm biến, nhóm xem chính laptop là thiết bị nhúng, với ràng buộc riêng là phải chạy chung với công việc của người dùng.

Báo cáo gồm 5 chương. Chương 1 trình bày bài toán, mục tiêu và phạm vi. Chương 2 tóm tắt các nghiên cứu liên quan, giao thức mạng và cơ sở lý thuyết về AI tại biên, 1D-CNN và lượng tử hóa. Chương 3 trình bày thiết kế phần cứng và phần mềm của hệ thống. Chương 4 trình bày kết quả đo trên thiết bị thật. Chương 5 đối chiếu kết quả với mục tiêu và kế hoạch, nêu các hạn chế chưa giải quyết và hướng phát triển.

# Chương 1. TỔNG QUAN VỀ ĐỀ TÀI

## 1.1. Đặt vấn đề và tính cấp thiết

Làm việc và học tập từ xa khiến việc mang laptop ra quán cà phê, thư viện, sân bay trở nên phổ biến. Ở những nơi này, người dùng thường kết nối Wi-Fi công cộng không mật khẩu hoặc dùng chung một mật khẩu đơn giản. Nếu mạng không bật tính năng cách ly máy khách (Client Isolation), chẳng hạn để các thiết bị dùng chung máy in hay dịch vụ cục bộ, mọi thiết bị trong cùng mạng con đều có thể gửi gói tin trực tiếp tới nhau.

Nguy cơ hiện hữu nằm ở hai thực tế sau:

- **Bản chất âm thầm và nguy hiểm của trinh sát cổng (`nmap`):** Quét cổng TCP (`nmap -sS`, `nmap -sT`) không làm treo máy hay nghẽn băng thông nên nạn nhân hoàn toàn không cảm nhận được. Tuy nhiên, chỉ trong vài giây, kẻ tấn công cùng mạng có thể lập bản đồ toàn bộ bề mặt tấn công của máy nạn nhân: phát hiện các cổng dịch vụ đang mở như SSH, SMB, RDP, cơ sở dữ liệu cục bộ, hoặc các cổng phát triển web (`3000`, `8000`, `8080`) thường bị bỏ quên mở công khai khi làm việc, kèm theo phiên bản dịch vụ và hệ điều hành làm bàn đạp khai thác lỗ hổng sâu hơn.
- **Rào cản kỹ thuật ngày càng thấp:** `nmap` miễn phí, có tài liệu hướng dẫn chi tiết [8] và có thể quét cả dải cổng bằng một dòng lệnh. Theo nhận định của nhóm, các trợ lý lập trình dùng AI hiện nay còn giúp người ít kinh nghiệm viết và chạy kịch bản dò quét mạng dễ dàng hơn. Trong khi đó, đa số người dùng phổ thông mang laptop đi làm việc lại thiếu công cụ phòng vệ chủ động để biết máy mình đang bị dò quét.

Các công cụ hiện hành đều để lại khoảng trống rõ rệt cho bài toán bảo vệ máy cá nhân trên Wi-Fi công cộng (Bảng 1.1).

Bảng 1.1: So sánh các giải pháp bảo vệ hiện hành với bài toán phát hiện quét cổng trên laptop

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

**Mục tiêu định lượng** (theo đề cương và tiêu chí nghiệm thu của học phần):

1. Trích xuất 15 đặc trưng luồng hai chiều từ gói tin thời gian thực, chuẩn hóa `log1p` trên thiết bị.
2. Mô hình 1D-CNN FP32 đạt accuracy và F1 ≥ 98% trên tập kiểm thử cân bằng độc lập.
3. Lượng tử hóa động sang INT8 trên ONNX Runtime CPU, giảm dung lượng mô hình khoảng 3 - 4 lần, suy giảm độ chính xác < 1%.
4. Độ trễ suy luận trung bình < 2,0 ms mỗi luồng (đề cương đặt mục tiêu < 1,5 ms), thông lượng > 800 luồng/s.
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

Nhóm gồm hai thành viên thực hiện đồ án theo cơ chế phối hợp chéo cân bằng 50% - 50%, thống nhất khối lượng công việc và minh bạch bằng lịch sử Pull Request trên kho mã nguồn GitHub của nhóm (Bảng 1.2).

Bảng 1.2: Tỷ lệ và nội dung đóng góp của các thành viên trong nhóm

| STT | Họ và tên | MSSV | Vai trò chính | Nội dung đóng góp cụ thể | Tỷ lệ đóng góp |
|:---:|:---|:---:|:---|:---|:---:|
| 1 | **Đặng Chí Thanh** | 25730067 | Trưởng nhóm, Kiến trúc hệ thống & Phần mềm biên | Thiết kế kiến trúc 5 tầng; xây dựng module bắt gói `Scapy` (`AsyncSniffer`, `PacketBuffer`, `DynamicInterfaceWatcher`, trợ lý quyền BPF macOS); động cơ suy luận ONNX CPU đơn luồng và khung đo đạc `BenchmarkHarness`/`StressProfiler`; ứng dụng Desktop khay hệ thống `PySide6` (radar 3 trạng thái, `SettingsWindow`, `Blocked IPs`, `Forensic Logs`, `FirewallBlocker`); kiểm thử `nmap` thật qua Wi-Fi và quay video demo 2K; pipeline đóng gói đa nền tảng (`.dmg`/`.exe`), công cụ kiểm định 7 tầng `verify_final.py`, `build_submit_package.py` và biên dịch Word/Slide bảo vệ. | **50%** |
| 2 | **Bùi Thị Mỷ Cẩm** | 25730013 | Phụ trách Edge AI, Thực nghiệm & Báo cáo học thuật | Khảo sát và tiền xử lý bộ dữ liệu `CIC-IDS2017`; nghiên cứu chọn lọc đặc trưng (ablation 78 -> 15 -> 13 đặc trưng, phát hiện lỗi cờ SYN/ACK) và chuẩn hóa `log1p`; huấn luyện mô hình `1D-CNN` FP32 và lượng tử hóa sau huấn luyện INT8 (động, tĩnh QOperator/QDQ); thực hiện đánh giá mở rộng trên 108.611 luồng (khoảng tin cậy Wilson, kiểm định McNemar), phân tích giới hạn RTT và thí nghiệm tăng cường RTT 5 seed; sửa thời điểm phân loại luồng khi kết thúc (`FIN`/`RST`) triệt tiêu báo nhầm; đo mức xả pin trực tiếp trên Windows 11; soạn thảo toàn văn 5 chương báo cáo, biểu đồ thực nghiệm và báo cáo tiến độ tuần. | **50%** |

# Chương 2. CƠ SỞ LÝ THUYẾT

Chương này trình bày các nghiên cứu liên quan, giao thức mạng và cơ chế quét cổng mà hệ thống phải nhận diện, cùng các khái niệm về AI tại biên, mạng 1D-CNN và lượng tử hóa mô hình được dùng trong thiết kế, và các phương pháp thống kê dùng để đánh giá ở Chương 4.

## 2.1. Tổng quan các nghiên cứu liên quan

### 2.1.1. Tổng quan ngoài nước

- **Bộ dữ liệu CIC-IDS2017 [1]:** Viện An ninh mạng Canada ghi lưu lượng mạng thật trong 5 ngày, gồm lưu lượng bình thường và nhiều loại tấn công hiện đại, trong đó có quét cổng, rồi dùng công cụ CICFlowMeter tính khoảng 80 đặc trưng cho mỗi luồng. Đây là bộ dữ liệu chuẩn phổ biến cho phát hiện xâm nhập dựa trên luồng; đồ án dùng làm dữ liệu huấn luyện và kiểm định.
- **Học sâu cho an ninh mạng IoT [2]:** Roopak và cộng sự đánh giá các mô hình học sâu phát hiện tấn công từ chối dịch vụ trên CIC-IDS2017, đạt độ chính xác cao nhất 97,16%, và chỉ ra thách thức khi đưa học sâu lên thiết bị IoT có tài nguyên hạn chế.
- **1D-CNN cho phát hiện xâm nhập [3]:** Qazi và cộng sự xây dựng 1D-CNN phát hiện 4 loại tấn công trên CIC-IDS2017, trong đó có quét cổng, đạt độ chính xác 98,96%. Đây là căn cứ để đồ án chọn 1D-CNN; khác với bài báo, đồ án rút gọn đầu vào và lượng tử hóa để chạy trên CPU máy cá nhân.
- **CNN nhỏ trên vi điều khiển [4]:** Im và Lee triển khai CNN phát hiện thông điệp độc hại trên mạng CAN của ô tô lên vi điều khiển nRF52840 bằng TensorFlow Lite for Microcontrollers, chiếm 20,44 kB bộ nhớ flash và 26,44 kB RAM khi chưa lượng tử hóa. Kết quả cho thấy mô hình phát hiện xâm nhập có thể thu gọn cho phần cứng rất hạn chế.

### 2.1.2. Tổng quan trong nước

- **Realguard [5]:** Nguyen và cộng sự đề xuất hệ thống phát hiện xâm nhập nhẹ chạy trực tiếp trên gateway IoT, dùng mạng nơ-ron sâu với bước trích đặc trưng gọn, phát hiện 10 loại tấn công với độ chính xác trung bình 99,57% và xử lý khoảng 10.600 gói tin mỗi giây trên Raspberry Pi. Đây là tiền lệ gần nhất với đồ án: phát hiện ngay tại thiết bị biên. Đồ án chuyển vị trí triển khai từ gateway sang chính máy cần bảo vệ.
- **Chọn lọc đặc trưng cho IDS [6]:** Nguyen và cộng sự chỉ ra số lượng đặc trưng ảnh hưởng đáng kể tới độ chính xác và thời gian huấn luyện, đề xuất chọn đặc trưng kết hợp Random Forest và AdaBoost trên NSL-KDD, UNSW-NB15 và CIC-IDS2017. Đồ án áp dụng hướng này để kiểm chứng tập 15 đặc trưng bằng độ quan trọng của Random Forest.

Bảng 2.1: So sánh các nghiên cứu liên quan theo nền tảng triển khai

| Nghiên cứu | Nền tảng | Dữ liệu | Định hướng | Kết quả nêu trong bài |
|:---|:---|:---|:---|:---|
| [2] Roopak và cộng sự | Không nêu thiết bị biên | CIC-IDS2017 | Học sâu cho mạng IoT | Accuracy cao nhất 97,16% |
| [3] Qazi và cộng sự | Không nêu thiết bị biên | CIC-IDS2017 | 1D-CNN, 4 loại tấn công | Accuracy 98,96% |
| [4] Im và Lee | Vi điều khiển nRF52840 | Mạng CAN ô tô | CNN nhỏ trên phần cứng rất hạn chế | 20,44 kB flash, 26,44 kB RAM |
| [5] Realguard | Raspberry Pi làm gateway | Lưu lượng IoT, 10 loại tấn công | Phát hiện tại gateway | Accuracy 99,57%, khoảng 10.600 gói/s |
| Đồ án này | Laptop cá nhân, CPU | CIC-IDS2017 và gói tổng hợp | Phát hiện ngay trên máy cần bảo vệ | Trình bày ở Chương 4 |

Các nghiên cứu trên cho thấy hai khoảng trống mà đồ án nhắm tới. Thứ nhất, các mô hình đạt độ chính xác cao trên CIC-IDS2017 [2], [3] thường chỉ được đánh giá trên tập dữ liệu, không đo độ trễ, bộ nhớ hay CPU khi chạy trên thiết bị. Thứ hai, các công trình có triển khai trên phần cứng [4], [5] đặt mô hình ở thiết bị chuyên dụng hoặc gateway, nơi người dùng laptop ở quán cà phê không có quyền truy cập. Đồ án vì vậy đo cả độ chính xác lẫn tài nguyên ngay trên máy cần bảo vệ.

## 2.2. Các giao thức truyền thông

### 2.2.1. TCP/IP và bắt tay ba bước

Gói tin IPv4 mang địa chỉ IP nguồn và đích; tầng giao vận TCP hoặc UDP thêm cổng nguồn, cổng đích. TCP là giao thức hướng kết nối: trước khi truyền dữ liệu, hai bên bắt tay ba bước (máy khách gửi SYN, máy chủ trả SYN-ACK, máy khách gửi ACK) [7]. Tiêu đề TCP có các cờ điều khiển: SYN mở kết nối, ACK xác nhận, FIN đóng kết nối bình thường, RST hủy kết nối ngay; và trường cửa sổ cho biết lượng dữ liệu bên nhận sẵn sàng nhận. UDP không có kết nối và không có cờ.

### 2.2.2. Luồng mạng hai chiều

Luồng là tập các gói cùng khóa 5-tuple (IP nguồn, cổng nguồn, IP đích, cổng đích, giao thức), gồm cả hai chiều của một cuộc trao đổi. Gói đầu tiên xác định chiều đi. Luồng kết thúc khi có FIN hoặc RST, hoặc khi không có gói mới trong một khoảng thời gian. CICFlowMeter [1] tính các đặc trưng thống kê cho mỗi luồng như thời lượng, số gói và số byte mỗi chiều, khoảng cách giữa các gói, số cờ; đồ án tính lại một tập con của các đặc trưng này ngay trên máy.

### 2.2.3. Quét cổng bằng nmap

Nmap [8] là công cụ quét mạng phổ biến. Hai kiểu quét TCP chính:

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

Lượng tử hóa biểu diễn trọng số và giá trị trung gian bằng số nguyên ít bit thay cho số thực 32 bit. Với lượng tử hóa tuyến tính [9], một giá trị thực x được ánh xạ thành số nguyên q = round(x / s) + z, trong đó s là hệ số tỉ lệ và z là điểm không; khi cần, giá trị được khôi phục gần đúng bằng x ≈ s x (q - z). Dùng INT8 giảm dung lượng trọng số khoảng 4 lần và cho phép tính bằng phép toán số nguyên.

- **Lượng tử hóa sau huấn luyện** áp dụng trên mô hình đã huấn luyện, không cần huấn luyện lại.
- **Lượng tử hóa động** lượng tử hóa trọng số trước, còn giá trị trung gian được lượng tử hóa ngay khi chạy dựa trên khoảng giá trị thực tế của từng đầu vào; không cần dữ liệu hiệu chỉnh nhưng tốn thêm phép tính lúc chạy.
- **Lượng tử hóa tĩnh** dùng một tập dữ liệu hiệu chỉnh để cố định trước tham số lượng tử hóa của cả giá trị trung gian, ít phép tính hơn khi chạy. Dạng QOperator dùng toán tử số nguyên riêng, dạng QDQ chèn cặp nút lượng tử hóa và giải lượng tử hóa quanh toán tử thường.

### 2.3.4. ONNX và ONNX Runtime

ONNX là định dạng mở mô tả mô hình dưới dạng đồ thị các toán tử, cho phép huấn luyện bằng một framework (đồ án dùng PyTorch [10]) và chạy bằng một công cụ khác. ONNX Runtime [11] là công cụ suy luận cho ONNX, có bộ thực thi CPU, công cụ lượng tử hóa và cho phép giới hạn số luồng tính toán. Đồ án dùng ONNX Runtime CPU với một luồng, thực thi tuần tự, để mô hình không tranh tài nguyên với ứng dụng khác của người dùng. Gói tin được bắt bằng thư viện Scapy [12].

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

Một tỷ lệ đo trên n mẫu chỉ là ước lượng. Khoảng tin cậy Wilson [14] cho tỷ lệ p̂ = k / n có tâm (p̂ + z² / 2n) / (1 + z² / n) và nửa độ rộng z / (1 + z² / n) x √(p̂(1 - p̂) / n + z² / 4n²), với z = 1,96 cho mức tin cậy 95%. Khác với khoảng chuẩn p̂ ± z√(p̂(1 - p̂) / n), khoảng Wilson không vượt ra ngoài đoạn [0, 1] và vẫn dùng được khi tỷ lệ gần 0 hoặc 1, như tỷ lệ báo nhầm khoảng 1%. Hai mô hình có khoảng tin cậy chồng lấn thì chưa đủ căn cứ để kết luận mô hình nào tốt hơn.

### 2.4.3. Kiểm định McNemar

Để so sánh hai mô hình trên cùng một tập mẫu, kiểm định McNemar [15] chỉ xét các mẫu mà hai mô hình cho kết quả khác nhau: b mẫu chỉ mô hình A đúng và c mẫu chỉ mô hình B đúng. Nếu hai mô hình tốt như nhau thì mỗi mẫu bất đồng thuộc về A hay B với xác suất 0,5, nên b tuân theo phân phối nhị thức với n = b + c và p = 0,5. Đồ án dùng dạng chính xác: giá trị p = 2 x P(X ≤ min(b, c)), giới hạn tối đa 1. Giá trị p nhỏ (thường dưới 0,05) cho thấy khác biệt giữa hai mô hình khó xảy ra do ngẫu nhiên.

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

**Yêu cầu phi chức năng** chính là ngân sách tài nguyên của một thiết bị biên dùng chung (Bảng 3.1). Các giới hạn này lấy từ tiêu chí nghiệm thu của học phần và đề cương đã nộp.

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

Đề tài không thiết kế mạch hay mua thêm linh kiện. Phần cứng mục tiêu là chính máy tính xách tay của người dùng, một thiết bị biên không có GPU rời, có tài nguyên hữu hạn và luôn bận với công việc khác. Nhóm thực nghiệm trên hai máy cá nhân (Bảng 3.2); không dùng GPU, không dùng bộ xử lý thần kinh (NPU), tổng chi phí phần cứng phát sinh bằng 0.

Bảng 3.2: Phần cứng thực nghiệm

| Thành phần | Máy 1 (Bùi Thị Mỷ Cẩm) | Máy 2 (Đặng Chí Thanh) |
|:---|:---|:---|
| Máy | Lenovo 83LK | MacBook Pro (`MacBookPro18,3`) |
| CPU | Intel Core i5-12450HX, 8 nhân, 12 luồng | Apple M1 Pro, 8 nhân (6 nhân hiệu năng + 2 nhân tiết kiệm điện) |
| Bộ nhớ đệm | L1 dữ liệu 48 KB (nhân P) và 32 KB (nhân E) mỗi nhân; L2 tổng 7 MB; L3 12 MB | Nhân hiệu năng: L1 lệnh 192 KB, L1 dữ liệu 128 KB, L2 dùng chung 24 MB; nhân tiết kiệm điện: L1 lệnh 128 KB, L1 dữ liệu 64 KB, L2 dùng chung 4 MB (thông số dòng M1 Pro [13]) |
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

Module `src/capture/sniffer.py` dùng `AsyncSniffer` của Scapy với bộ lọc BPF `tcp or udp`. Mỗi gói được rút gọn thành một bản ghi tiêu đề gồm IP và cổng nguồn, đích, giao thức, độ dài phần tải tầng giao vận, cờ TCP và kích thước cửa sổ. Độ dài được tính là phần tải tầng giao vận (không gồm tiêu đề IP và TCP) để khớp cách CICFlowMeter tạo dữ liệu huấn luyện; trước khi sửa điểm này, mô hình bỏ sót luồng quét `nmap -sS`.

Hàng đợi `PacketBuffer` có sức chứa 1.000 gói và bỏ gói cũ nhất khi đầy. Khi lưu lượng vượt khả năng xử lý, bộ nhớ không tăng mà hệ thống hy sinh gói cũ, chính sách thường dùng trong hệ thống thời gian thực có bộ nhớ cố định. Khi không có quyền bắt gói, sniffer chuyển sang phát lưu lượng mô phỏng để ứng dụng vẫn chạy được.

### 3.3.2. Trích xuất đặc trưng trên thiết bị

Module `src/features/flow_extractor.py` gom gói thành luồng hai chiều: gói đầu tiên xác định chiều đi, gói ngược lại được tính vào chiều về của cùng luồng. Mỗi luồng tính 15 đặc trưng: thời lượng; số gói và tổng byte mỗi chiều; độ dài gói trung bình mỗi chiều; byte và gói mỗi giây; trung bình và độ lệch chuẩn khoảng cách giữa các gói; số gói mang cờ SYN, ACK; tỉ lệ gói về trên gói đi; cửa sổ TCP đầu tiên của chiều về.

Chuẩn hóa dùng `log1p(x) = ln(1 + x)` cho giá trị không âm và cắt giá trị nhỏ hơn -1 về -1. Phép biến đổi không có tham số nên không phải lưu bảng thống kê trên thiết bị, và cùng một hàm được dùng khi huấn luyện lẫn khi chạy, tránh lệch dữ liệu giữa hai giai đoạn.

### 3.3.3. Thời điểm phân loại và ra quyết định

Lưu đồ ở Hình 3.3 mô tả cách một luồng đi tới quyết định cảnh báo.

[[Hình 3.3: Lưu đồ phân loại luồng và ra quyết định cảnh báo | draft/edgeguard-app/reports/figures/report_flow_decision.png]]

- **Phân loại khi luồng kết thúc:** luồng được phân loại khi thấy gói FIN hoặc RST, hoặc khi rảnh quá 3 s. Các lần dò cổng của `nmap` kết thúc ngay bằng RST nên vẫn được phân loại trong nhịp xử lý kế tiếp. Phiên bản trước phân loại cả luồng dở dang (khi vừa đủ 2 gói và sau mỗi 5 gói); kiểm thử ở mục 4.3.4 cho thấy cách đó gắn nhầm nhãn quét cổng cho kết nối mới bắt tay xong, nên nhóm đưa về đúng thiết kế ban đầu.
- **Chỉ luồng từ máy khác mới là mối đe dọa:** card Wi-Fi chỉ thấy lưu lượng của chính máy và mục tiêu là bảo vệ máy này, nên luồng do chính máy khởi tạo vẫn được phân loại và ghi nhật ký nhưng không được tính vào cảnh báo.
- **Ngưỡng và gom cảnh báo:** luồng có P(PortScan) ≥ 0,70 được ghi vào cửa sổ 3 s của IP nguồn. Cảnh báo bật khi trong cửa sổ có ít nhất 3 luồng khác nhau (tới ít nhất 2 cổng hoặc 2 máy, hoặc dồn vào cùng một cổng), sau đó tạm dừng cảnh báo cho IP đó 3 s. Gom theo IP giúp một luồng bị nhận nhầm đơn lẻ chỉ đưa hệ thống sang trạng thái giám sát, không bật báo động.
- **Chặn IP và chống tự cô lập mạng:** popup cảnh báo có nút chặn IP nguồn; nếu bật tùy chọn tự động chặn trong cài đặt (`auto_block`), IP bị chặn ngay khi cảnh báo mà không cần người dùng bấm. Tường lửa chỉ thực thi thật khi chạy với `--live-firewall` và có quyền quản trị, mặc định chỉ mô phỏng. Để một lần nhận nhầm không làm máy tự cắt mạng, `FirewallBlocker` từ chối chặn địa chỉ loopback, multicast, mọi địa chỉ của chính máy, gateway mặc định (tự dò khi khởi động) và các máy chủ DNS công cộng thường dùng. Danh sách này không bao gồm máy chủ trang đăng nhập (captive portal) của Wi-Fi công cộng.

### 3.3.4. Dữ liệu và huấn luyện mô hình

Dữ liệu huấn luyện lấy từ tệp `Friday-WorkingHours-Afternoon-PortScan` của CIC-IDS2017 (286.467 luồng). Nhóm lấy mẫu cân bằng 2.000 luồng (1.000 lành tính, 1.000 quét cổng), tách 80/20 phân tầng với seed 42 trước mọi bước học tham số. 108.611 luồng còn lại (107.689 lành tính, 922 quét cổng) được giữ làm tập kiểm thử mở rộng.

Thực nghiệm chọn đặc trưng (notebook 02) cho thấy rút gọn từ 78 xuống 15 đặc trưng không làm giảm F1 của Random Forest. Mô hình triển khai bỏ thêm hai đặc trưng đếm cờ SYN và ACK: trong CIC-IDS2017, 100% luồng quét cổng có SYN = 0, trong khi luồng `nmap -sS` thật luôn mang cờ SYN, nên giữ hai đặc trưng này khiến mô hình học một đặc điểm của bộ dữ liệu chứ không phải của hành vi quét. Mô hình cuối dùng 13 đặc trưng.

Mạng 1D-CNN coi vector 13 đặc trưng là một chuỗi một kênh: hai lớp tích chập 16 kênh, kích thước nhân 3, rồi hai lớp kết nối đầy đủ. Bảng 3.3 cho thấy chi phí của từng lớp; lớp kết nối đầy đủ đầu tiên chiếm phần lớn tham số và phép tính, nên số đặc trưng đầu vào là đòn bẩy chính để giảm chi phí: mỗi đặc trưng thêm vào tốn thêm 1.328 phép nhân cộng.

Bảng 3.3: Chi phí phần cứng của 1D-CNN cho một lần suy luận (notebook 03)

| Lớp | Đầu ra | Tham số | Phép nhân cộng | Giá trị trung gian |
|:---|:---:|---:|---:|---:|
| Conv1d(1→16, k=3) | 16 x 13 | 64 | 624 | 208 |
| Conv1d(16→16, k=3) | 16 x 13 | 784 | 9.984 | 208 |
| Linear(208→32) | 32 | 6.688 | 6.656 | 32 |
| Linear(32→2) | 2 | 66 | 64 | 2 |
| **Tổng** | | **7.602** | **17.328** | tối đa 208 (832 byte) |

Mô hình được huấn luyện 150 epoch cố định với Adam (tốc độ học 0,001, lô 64), không dùng tập kiểm thử để dừng sớm. Huấn luyện lại bằng cùng mã nguồn cho xác suất trùng mô hình đang triển khai với sai khác tối đa 4,8 x 10⁻⁷ (notebook 03), nên mô hình có thể dựng lại từ mã nguồn.

[[Hình 3.4: Chi phí tính toán của 1D-CNN theo số đặc trưng đầu vào (notebook 02) | draft/edgeguard-app/reports/figures/phase02_input_dim_cost.png]]

Hình 3.4 so sánh chi phí của cùng kiến trúc mạng khi đổi số đặc trưng đầu vào. Với 13 đặc trưng, mô hình có 7.602 tham số và khoảng 17,3 nghìn phép nhân cộng mỗi lần suy luận. Nếu dùng đủ 78 đặc trưng của CICFlowMeter, con số tăng lên 40.882 tham số và khoảng 103,6 nghìn phép nhân cộng, tức gấp khoảng 6 lần, trong khi thực nghiệm chọn đặc trưng bằng Random Forest cho thấy rút gọn xuống 15 đặc trưng không làm giảm F1. Trên thiết bị dùng chung, phần chi phí tiết kiệm được này giúp giảm thời gian CPU cho mỗi luồng.

### 3.3.5. Tối ưu hóa bằng lượng tử hóa INT8

Mô hình FP32 được xuất sang ONNX rồi lượng tử hóa sau huấn luyện bằng ba phương án của ONNX Runtime: động (trọng số `QUInt8`, kích hoạt lượng tử hóa lúc chạy), tĩnh dạng QOperator và tĩnh dạng QDQ (hiệu chỉnh trên 1.600 mẫu train). Bảng 3.4 so sánh ba phương án trên máy 1.

Bảng 3.4: So sánh các phương án lượng tử hóa (`reports/phase04_int8_quantization.json`, máy 1)

| Chỉ số | FP32 | INT8 động | INT8 tĩnh QOperator | INT8 tĩnh QDQ |
|:---|:---:|:---:|:---:|:---:|
| Trọng số (byte) | 30.408 | 7.868 | 7.845 | 7.877 |
| Mức nén trọng số | 1,00 | 3,86 | 3,88 | 3,86 |
| Tệp ONNX (KB, 1 KB = 1.024 byte) | 31,66 | 15,61 | 12,38 | 16,07 |
| Độ trễ trung vị (µs mỗi luồng) | 15,6 | 26,8 | 19,5 | 19,2 |

Nhóm chọn phương án động vì bám sát FP32 nhất (đồng thuận nhãn 99,971% trên tập mở rộng), giữ được độ mịn của xác suất để đặt ngưỡng cảnh báo, và không phụ thuộc dữ liệu hiệu chỉnh. Điểm đáng chú ý là **INT8 nhỏ hơn nhưng chậm hơn FP32**. Đồ thị ONNX của bản động có 33 nút so với 11 nút của FP32, vì phải thêm các bước lượng tử hóa đầu vào ngay khi chạy (`DynamicQuantizeLinear`, `ConvInteger`, `MatMulInteger`, `Cast`, `Mul`). Với mô hình chỉ khoảng 17 nghìn phép nhân cộng, chi phí các bước này lớn hơn phần tính toán tiết kiệm được. Các bản tĩnh nhanh hơn bản động vì phần lớn tham số lượng tử hóa đã cố định từ trước. Bài học cho thiết bị nhúng: lợi ích chắc chắn của INT8 với mô hình nhỏ là dung lượng và bộ nhớ; muốn nhanh hơn cần lượng tử hóa tĩnh hoặc phần cứng có lệnh tính số nguyên chuyên dụng.

[[Hình 3.5: Dung lượng và độ trễ của các phương án lượng tử hóa | draft/edgeguard-app/reports/figures/report_model_size.png]]

## 3.4. Lưu trữ dữ liệu

Hệ thống không dùng cơ sở dữ liệu. Cấu hình (card mạng, ngưỡng, ngôn ngữ) lưu trong một tệp JSON của người dùng; nhật ký luồng giữ trong bộ nhớ tối đa 500 dòng gần nhất và có thể xuất ra CSV từ cửa sổ tra cứu. Cách lưu này đủ cho một ứng dụng chạy nền trên máy cá nhân và không thêm tiến trình hay thư viện cơ sở dữ liệu vào ngân sách bộ nhớ.

# Chương 4. KẾT QUẢ THỰC NGHIỆM

Chương này trình bày kết quả đo trên thiết bị thật: độ chính xác của mô hình; hiệu năng, tài nguyên và năng lượng trên hai laptop; so sánh trước và sau tối ưu; kiểm thử cả chuỗi xử lý và quét cổng thật qua Wi-Fi; cùng các giới hạn của mô hình. Mỗi bảng ghi rõ tệp số liệu và máy đo.

## 4.1. Môi trường và cấu hình thực nghiệm

- **Phần cứng:** hai máy ở Bảng 3.2. Theo nhật ký PR #33, benchmark 1.000 lần lặp và bản cài đặt `v1.0.0-rc1` thực hiện trên máy 2 (macOS); huấn luyện, lượng tử hóa, notebook đo độ trễ, đo CPU, đo pin và kiểm thử luồng phân loại thực hiện trên máy 1 (Windows 11).
- **Phần mềm:** Python 3.12 trên cả hai máy. Máy 1 dùng PyTorch 2.15 (bản CPU) để huấn luyện, ONNX 1.23, ONNX Runtime 1.31 (CPU), Scapy 2.8 và Npcap để bắt gói, scikit-learn 1.9 cho các mô hình so sánh, PySide6 6.12 cho giao diện, psutil 7.2 để đo CPU và bộ nhớ, NumPy 2.5; máy 2 dùng ONNX Runtime 1.24, scikit-learn 1.8 và NumPy 2.3.
- **Kiểm thử:** pytest và bộ kiểm định 7 tầng `verify_final.py`; các notebook 01 - 05 đã chạy, có kết quả.

Bảng 4.1 tóm tắt cấu hình huấn luyện và kiểm thử của mô hình. Tập holdout chỉ dùng một lần ở cuối; hai mô hình so sánh đơn giản cũng chỉ học trên tập huấn luyện.

Bảng 4.1: Cấu hình huấn luyện và kiểm thử (`scripts/train_baseline_fp32.py`, `scripts/quantize_int8.py`)

| Hạng mục | Cấu hình |
|:---|:---|
| Dữ liệu gốc | CIC-IDS2017, tệp `Friday-WorkingHours-Afternoon-PortScan`, 286.467 luồng |
| Tập huấn luyện | 1.600 luồng (800 lành tính, 800 quét cổng), tách phân tầng 80/20 với seed 42 |
| Tập kiểm thử holdout | 400 luồng (200 lành tính, 200 quét cổng) |
| Tập kiểm thử mở rộng | 108.611 luồng chưa dùng (107.689 lành tính, 922 quét cổng) |
| Đầu vào mô hình | 13 đặc trưng luồng, chuẩn hóa `log1p` |
| Huấn luyện | Adam, tốc độ học 0,001, lô 64, 150 epoch cố định, không dừng sớm |
| Tối ưu | Xuất ONNX, lượng tử hóa động INT8 (trọng số `QUInt8`) bằng ONNX Runtime |
| Suy luận | ONNX Runtime CPU, 1 luồng, batch 1; ngưỡng cảnh báo P(PortScan) ≥ 0,70 |
| Đo độ trễ | 1.000 lượt xen kẽ FP32 và INT8 (máy 2); 5 đợt x 2.000 lượt (máy 1) |

## 4.2. Kết quả triển khai

Ứng dụng chạy dưới khay hệ thống với ba trạng thái an toàn, giám sát, cảnh báo; khi cảnh báo, popup hiển thị IP nguồn, các cổng bị quét và nút chặn IP. Cửa sổ tra cứu liệt kê các luồng đã phân loại kèm xác suất, cho phép lọc và xuất CSV. Ứng dụng có giao diện tiếng Việt và tiếng Anh, chế độ dòng lệnh cho máy không có giao diện, và bản cài đặt Windows (`.exe`) và macOS (`.dmg`, bản `v1.0.0-rc1` 52,97 MB) do GitHub Actions đóng gói.

[[Hình 4.1: Popup khay hệ thống ở trạng thái an toàn | docs/screenshots/01_popup_network_secure.png]]

Hình 4.1 là popup ở trạng thái bình thường: vòng radar màu xanh lục và dòng `NETWORK SECURE` cho biết chưa phát hiện quét cổng, nút `Pause Protection` tạm dừng giám sát. Dải dưới cùng hiển thị số gói mỗi giây, số luồng đang theo dõi và mức tăng bộ nhớ (`ΔRAM`). `ΔRAM` là mức tăng RSS của cả tiến trình kể từ lúc khởi tạo bộ giám sát (`src/ui/tray_app.py`), gồm bộ bắt gói, bảng luồng, mô hình và dữ liệu tích lũy khi chạy, nên lớn hơn phép đo chỉ tính phần mô hình ở mục 4.3.2. Ảnh popup khi cảnh báo và khi chặn IP được trình bày cùng kết quả quét cổng thật ở mục 4.3.5.

## 4.3. Đánh giá và kiểm thử

### 4.3.1. Độ chính xác của mô hình

Trên 400 mẫu holdout, mô hình FP32 và INT8 cho cùng nhãn ở cả 400 mẫu: accuracy 98,50%, F1 0,9851. Ma trận nhầm lẫn ở Hình 4.2 cho thấy mô hình nhận đúng 198/200 luồng quét và 196/200 luồng lành tính. Bảng 4.2 tổng hợp kết quả trên 108.611 luồng mở rộng chưa dùng khi huấn luyện, kèm khoảng tin cậy Wilson 95% (Mục 2.4.2), và so với hai mốc đơn giản chỉ học trên cùng 1.600 mẫu huấn luyện.

[[Hình 4.2: Đường loss huấn luyện và ma trận nhầm lẫn trên holdout (notebook 03) | draft/edgeguard-app/reports/figures/phase03_training_and_confusion.png]]

Bảng 4.2: Độ chính xác theo luật argmax (`reports/phase07_extended_evaluation.json`)

| Mô hình | Accuracy holdout | Recall quét cổng (mở rộng) | Tỷ lệ báo nhầm (mở rộng) | F1 (mở rộng) |
|:---|:---:|:---:|:---:|:---:|
| 1D-CNN FP32 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,97; 1,10] | 0,6180 |
| 1D-CNN INT8 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,98; 1,10] | 0,6178 |
| Cây quyết định độ sâu 3 | 97,75% [95,78; 98,81] | 97,29% [96,03; 98,16] | 3,45% [3,34; 3,56] | 0,3245 |
| Ngưỡng một đặc trưng | 91,00% [87,79; 93,43] | 94,25% [92,56; 95,58] | 10,05% [9,87; 10,23] | 0,1378 |

- 1D-CNN báo nhầm ít hơn cây quyết định khoảng 3,3 lần trên tập mở rộng; kiểm định McNemar chính xác (Mục 2.4.3) cho thấy khác biệt có ý nghĩa thống kê (1D-CNN đúng riêng 3.224 luồng, cây đúng riêng 614 luồng). Trên holdout 400 mẫu, khoảng tin cậy của hai mô hình chồng lấn, tức holdout quá nhỏ để phân biệt.
- Ở ngưỡng triển khai 0,70, tỷ lệ báo nhầm của cả hai mô hình giảm còn 0,85%; INT8 bỏ sót 20/922 luồng quét so với 13 của FP32 (McNemar p = 0,27, chưa có ý nghĩa thống kê).
- F1 trên tập mở rộng chỉ khoảng 0,62 vì lớp lành tính nhiều hơn khoảng 117 lần: tỷ lệ báo nhầm 1% vẫn sinh nhiều luồng báo nhầm hơn số luồng quét thật. Đây là lý do hệ thống gom cảnh báo theo IP thay vì báo động theo từng luồng.
- Hạn chế: tập mở rộng lấy từ cùng tệp ghi lưu lượng với dữ liệu huấn luyện nên không hoàn toàn độc lập.

### 4.3.2. Hiệu năng, tài nguyên và năng lượng trên thiết bị thật

Bảng 4.3: Độ trễ suy luận một luồng (batch 1, ONNX Runtime CPU đơn luồng)

| Phép đo | Mô hình | Trung bình | P50 | P95 | P99 | Chậm nhất |
|:---|:---|---:|---:|---:|---:|---:|
| Benchmark 1.000 lượt xen kẽ, máy 2 (`empirical_benchmark_metrics.json`) | FP32 | 10,96 µs | 10,54 µs | 14,09 µs | 15,17 µs | 65,25 µs |
| | INT8 | 20,37 µs | 19,58 µs | 25,71 µs | 29,42 µs | 174,50 µs |
| Notebook 05, 5 đợt x 2.000 lượt, máy 1 (`phase07_latency_memory.json`) | FP32 | 31,07 µs | 28,20 µs | 50,50 µs | 139,61 µs | 597,70 µs |
| | INT8 | 51,76 µs | 47,30 µs | 82,70 µs | 217,94 µs | 626,10 µs |

- Độ trễ trung bình của INT8 bằng khoảng 1 - 3% ngân sách 2,0 ms; ngay cả lượt chậm nhất (626 µs trên máy 1) vẫn dưới ngưỡng.
- **Bộ nhớ (tách lõi AI và lớp vỏ ứng dụng):** phần mô hình và ONNX Runtime chỉ tiêu tốn thêm 6,12 MB (FP32) và 6,50 MB (INT8) trên máy 2, hoặc 5,55 - 6,09 MB qua 5 lần đo trên máy 1, đạt yêu cầu ≤ 10 MB. Mức này phụ thuộc hệ điều hành: trên máy Linux của CI (GitHub Actions `ubuntu-latest`, Python 3.11), test `test_int8_native_rss_delta_under_budget` vượt ngưỡng 2 trong 59 lần chạy từ 24/11 tới 02/12/2026 (10,68 MB ở run `45943564450`, 10,55 MB ở run `46699091342`). Cả tiến trình ở chế độ dòng lệnh chiếm 86,3 MB RSS, phần lớn là trình thông dịch Python và các thư viện được nạp (NumPy, ONNX Runtime, Scapy, psutil).
- **Chịu tải:** bơm 10.000 gói/s vào hàng đợi 500 gói, hệ thống nhận được 7.329 gói/s, bỏ 3.127/5.000 gói (62,54%) theo chính sách bỏ gói cũ nhất; chương trình không dừng, RAM tăng thêm 0,08 MB, CPU đỉnh 5,8%.
- **CPU khi chạy thật:** chạy ứng dụng ở chế độ dòng lệnh với mô hình INT8 và lưu lượng mô phỏng 78,1 gói/s (khoảng 38 luồng được phân loại mỗi giây) trong 60 s trên máy 1: CPU trung bình 2,35% của một luồng xử lý, tương ứng 0,20% toàn máy 12 luồng (`phase07_live_cpu.json`). Tiêu chí < 1,5% **không đạt** nếu tính theo một luồng xử lý, đạt nếu tính trên toàn máy. CPU tăng theo số luồng được phân loại, khoảng 0,6 ms cho mỗi luồng gồm trích đặc trưng, chuẩn hóa và suy luận.
- **Năng lượng:** đo mức xả pin trên máy 1 bằng `scripts/measure_battery_drain.py`, đọc công suất pin mỗi 10 s qua 4 lượt xen kẽ, mỗi lượt 44 phút (2 lượt máy rảnh, 2 lượt chạy `main.py --cli --simulate --mode int8`), rút sạc, độ sáng cố định (`phase07_battery_drain.json`). Trên nền máy rảnh khoảng 7,8 - 8,7 W, EdgeGuard làm tăng công suất xả ở 2/2 cặp lượt theo cả ba cách ước lượng: 94,2 mW (+1,21%) theo trung vị công suất tức thời, 206,8 mW (+2,37%) theo độ sụt dung lượng pin và 387,6 mW (+4,67%) theo trung bình công suất tức thời.

[[Hình 4.3: Số đo trên thiết bị thật so với ngân sách tài nguyên | draft/edgeguard-app/reports/figures/report_embedded_budget.png]]

Hình 4.3 quy mỗi số đo về phần trăm giới hạn của tiêu chí tương ứng, đường đứt nét là mức 100%. Độ trễ chỉ dùng 1,0 - 2,6% ngân sách, bộ nhớ tăng thêm dùng 65%, suy giảm F1 do lượng tử hóa dùng 2,1%. Thanh màu đỏ duy nhất là CPU tính theo một luồng xử lý, ở mức 156,7% giới hạn.

[[Hình 4.4: Phân bố độ trễ suy luận trên máy 1 (notebook 05) | draft/edgeguard-app/reports/figures/phase07_latency_distribution.png]]

Hình 4.4 là phân bố độ trễ của FP32 và INT8 qua 10.000 lượt đo trên máy 1. Phân bố của INT8 lệch hẳn về phía chậm hơn FP32 ở mọi đợt đo, nhất quán với phân tích đồ thị ONNX ở mục 3.3.5; các lượt chậm bất thường ở đuôi phân bố vẫn dưới 1 ms.

### 4.3.3. So sánh trước và sau tối ưu

Bảng 4.4 đặt mô hình trước tối ưu (FP32) và sau tối ưu (INT8 động) cạnh nhau trên các chỉ số học phần yêu cầu. Thông lượng tương ứng với FPS của các bài toán ảnh: số luồng mô hình xử lý được mỗi giây.

Bảng 4.4: So sánh mô hình trước và sau lượng tử hóa INT8

| Chỉ số | FP32 (trước) | INT8 động (sau) | Thay đổi | Nguồn |
|:---|---:|---:|:---|:---|
| Trọng số mô hình | 30.408 byte | 7.868 byte | Giảm 3,86 lần | `phase04_int8_quantization.json` |
| Tệp ONNX | 31,66 KB | 15,61 KB | Giảm 2,03 lần | `empirical_benchmark_metrics.json` |
| Độ trễ trung bình, máy 2 | 10,96 µs | 20,37 µs | Chậm hơn 1,86 lần | `empirical_benchmark_metrics.json` |
| Độ trễ trung bình, máy 1 | 31,07 µs | 51,76 µs | Chậm hơn 1,67 lần | `phase07_latency_memory.json` |
| Thông lượng suy luận, máy 2 | 91.241 luồng/s | 49.092 luồng/s | Giảm 46% | `empirical_benchmark_metrics.json` |
| Thông lượng gồm trích đặc trưng, máy 2 | 42.123 luồng/s | 36.390 luồng/s | Giảm 14% | `empirical_benchmark_metrics.json` |
| Accuracy và F1 holdout | 98,50%; 0,9851 | 98,50%; 0,9851 | Không đổi (400/400 nhãn trùng) | `phase04_int8_quantization.json` |
| Recall quét cổng, mở rộng | 98,70% (910/922) | 98,70% (910/922) | Không đổi | `phase07_extended_evaluation.json` |
| Tỷ lệ báo nhầm, mở rộng | 1,03% (1.113 luồng) | 1,03% (1.114 luồng) | Thêm 1 luồng | `phase07_extended_evaluation.json` |
| F1 mở rộng | 0,6180 | 0,6178 | Giảm 0,02 điểm phần trăm | `phase07_extended_evaluation.json` |
| RAM tăng thêm khi nạp, máy 2 | 6,12 MB | 6,50 MB | Tăng 0,38 MB | `empirical_benchmark_metrics.json` |
| CPU ứng dụng, máy 1 | Chưa đo | 2,35% một luồng xử lý | Không so sánh được | `phase07_live_cpu.json` |
| Năng lượng, máy 1 | Chưa đo | Thêm 94,2 - 387,6 mW so với máy rảnh | Không so sánh được | `phase07_battery_drain.json` |

Lượng tử hóa đạt mục tiêu về dung lượng và giữ nguyên độ chính xác: trọng số nhỏ hơn 3,86 lần, F1 giảm 0,02 điểm phần trăm, thấp hơn nhiều so với giới hạn 1%. Đổi lại, độ trễ tăng 1,7 - 1,9 lần và bộ nhớ tăng thêm 0,38 MB do đồ thị INT8 động có thêm các nút lượng tử hóa lúc chạy (mục 3.3.5). Với mô hình khoảng 17 nghìn phép nhân cộng, cả hai bản đều nhanh hơn ngân sách 2,0 ms hàng chục lần, nên ở bài toán này lợi ích chắc chắn của INT8 là dung lượng chứ không phải tốc độ. CPU và năng lượng mới đo với bản INT8 đang triển khai, chưa có số đo FP32 để so sánh.

### 4.3.4. Kiểm thử luồng phân loại từ đầu đến cuối

Để kiểm thử cả chuỗi xử lý chứ không chỉ mô hình, nhóm sinh gói tin tổng hợp bằng Scapy cho phiên HTTPS bình thường (bắt tay, TLS, trao đổi dữ liệu, đóng kết nối), truy vấn DNS và bốn kiểu dò cổng của `nmap` (`-sS`, `-sT`, cổng đóng và cổng mở). Gói đi qua đúng các hàm của ứng dụng: tách gói của sniffer, trích đặc trưng, mô hình INT8, gom cảnh báo và chuyển trạng thái; được phát lại theo nhịp 50 ms của ứng dụng với 10 độ lệch pha. RTT giữa máy quét và máy được bảo vệ là tham số của kịch bản (`reports/flow_classification_e2e.json`).

- **Phát hiện quét cổng:** quét 20 cổng với RTT ≤ 5 ms được phát hiện ở 10/10 lần chạy cho cả bốn kiểu dò; cảnh báo xuất hiện chậm nhất 0,065 s sau gói đầu tiên, nhanh hơn nhiều so với yêu cầu 3 s, và liệt kê đúng các cổng bị quét.
- **Cảnh báo nhầm và bản sửa:** ở phiên bản phân loại luồng dở dang, một kết nối mới bắt tay xong (3 gói, chưa có dữ liệu) trông giống một lần dò `nmap -sT` vào cổng mở. Kịch bản trình duyệt mở sẵn 6 kết nối tới cổng 443 rồi chờ 0,5 s gây báo động nhầm ở 60/70 lần chạy, kịch bản máy chủ mạng nội bộ xử lý chậm 20 ms gây báo động nhầm 8/70 lần, và cảnh báo coi chính máy được bảo vệ là kẻ tấn công. Sau khi chuyển sang phân loại khi luồng kết thúc và chỉ tính luồng từ máy khác (mục 3.3.3), cả 35 cấu hình lưu lượng bình thường không còn cảnh báo nhầm nào, kể cả kết nối mở sẵn chờ 4 s, trong khi khả năng và thời gian phát hiện quét cổng không đổi (Hình 4.5).

[[Hình 4.5: Tỷ lệ lần chạy có cảnh báo nhầm trước và sau khi sửa thời điểm phân loại | draft/edgeguard-app/reports/figures/report_false_alerts.png]]

### 4.3.5. Kiểm thử quét nmap thật qua Wi-Fi

Ngày 02/12/2026, máy tấn công Windows 11 (`192.168.1.132`) quét 24 cổng (`22, 80, 443, 8000 - 8020`) của máy 2 (MacBook Pro M1 Pro, `192.168.1.164`, card Wi-Fi `en0`) trong cùng mạng nội bộ. Máy 2 chạy EdgeGuard với mô hình INT8 và mở 3 dịch vụ HTTP ở cổng `8000`, `8001`, `8002`. Qua 3 đợt quét, mỗi đợt khoảng 10 s, 137 luồng từ máy tấn công bị gắn nhãn quét cổng (44 đến 47 luồng mỗi đợt, đủ 24/24 cổng ở cả 3 đợt, xác suất 0,72 - 0,91) và hệ thống phát 10 cảnh báo, tất cả đúng IP máy tấn công (`reports/real_nmap_test_macos.json`; tệp liệt kê 147 mục vì mỗi cảnh báo được ghi thêm 1 mục nhật ký).

Ngày 03/12 - 04/12/2026, nhóm chạy lại với tường lửa thật (`--live-firewall`) sau khi sửa lỗi bỏ qua cờ `--interface` và thêm cửa sổ giữ cảnh báo 30 giây. Hình 4.6 và Hình 4.7 ghi lại phía máy được bảo vệ, Hình 4.8 ghi lại phía máy tấn công.

[[Hình 4.6: Popup bật cảnh báo quét cổng từ 192.168.1.136 kèm nút chặn IP | docs/screenshots/09_live_nmap_alert_block_button.png]]

Hình 4.6 là popup khi máy tấn công `192.168.1.136` quét cổng: radar chuyển sang màu đỏ, dòng `INTRUSION ALERT!` và thẻ cảnh báo ghi rõ IP nguồn, kèm nút `Block IP Now`. Cảnh báo bật khi có 3 luồng quét từ cùng IP trong 3 giây; thẻ cảnh báo được giữ thêm 30 giây sau lần cảnh báo cuối để người dùng kịp bấm chặn.

[[Hình 4.7: Popup sau khi chặn IP thành công | docs/screenshots/11_live_popup_ip_isolated_blocked.png]]

Hình 4.7 là popup sau khi bấm chặn trong một lượt thử khác (máy tấn công `192.168.1.189`): nút chuyển thành `IP Isolated (Blocked)`. Trên macOS, `FirewallBlocker` thêm một tuyến định tuyến lỗ đen (`route add <IP> 127.0.0.1 -blackhole`) nên mọi gói trả lời tới máy tấn công bị bỏ. IP bị chặn được ghi vào thẻ `Blocked IPs` của cửa sổ cài đặt và gỡ chặn được từ đó.

[[Hình 4.8: Kết quả nmap phía máy tấn công khi bị chặn: 24/24 cổng ở trạng thái filtered | docs/screenshots/08_windows_nmap_filtered_terminal.png]]

Hình 4.8 là terminal của máy tấn công Windows 11 (`192.168.1.132`) trong đợt quét ngày 02/12/2026, lúc 15:51, khi IP này đã bị cô lập: lệnh `nmap -sT -Pn -p 22,80,443,8000-8020 192.168.1.164` cho thấy cả 24 cổng, kể cả 3 cổng đang mở dịch vụ, đều ở trạng thái `filtered`, tức máy quét không còn biết cổng nào mở. Lượt quét kết thúc sau 12,75 s.

Video demo ghi lại quá trình kiểm thử qua Wi-Fi (bản hoàn chỉnh dài 2 phút 01 giây, độ phân giải 2210x1440, có thuyết minh, tải lên Google Drive ngày 06/12/2026), đường dẫn ghi tại `demo/Link_video_demo.txt`. Hạn chế: RTT giữa hai máy lúc quét không được lưu vào tệp số liệu, nên chưa đối chiếu trực tiếp được với giới hạn RTT ở mục 4.3.6.

### 4.3.6. Giới hạn theo RTT và thí nghiệm bổ sung

Với một lần dò cổng đóng, thời lượng của luồng chính là RTT. Trong tập dữ liệu 2.000 mẫu, luồng quét cổng có thời lượng trung vị khoảng 0,7 ms, nên xác suất quét cổng của mô hình giảm dần khi RTT tăng: 0,71 ở 5 ms, 0,64 ở 6 ms, 0,45 ở 10 ms (Hình 4.9). Từng lần dò *cổng mở*, tức cổng để lộ dịch vụ đang chạy, vẫn được mô hình nhận ra tới RTT 30 ms (`-sS`) và 80 ms (`-sT`). Tuy vậy cảnh báo chỉ bật khi có ít nhất 3 luồng bị gắn nhãn quét cổng trong 3 s (mục 3.3.3), nên ở RTT lớn một đợt quét chỉ bị phát hiện nếu máy có đủ cổng mở. Phát lại đợt quét `nmap -sS` 100 cổng qua toàn bộ chuỗi xử lý (`scripts/scan_open_ports_rtt.py`, `reports/scan_open_ports_rtt.json`): ở RTT 1 ms cả 4 mức số cổng mở (1, 2, 3, 5) đều cảnh báo 10/10 lần; ở RTT 10 và 20 ms, máy có 1 hoặc 2 cổng mở không cảnh báo lần nào (0/10), máy có từ 3 cổng mở cảnh báo 10/10 lần. Một máy cá nhân thường chỉ mở vài cổng, nên khi RTT từ khoảng 6 ms trở lên, đợt quét có thể không bị phát hiện. Đây là dạng lệch miền dữ liệu điển hình khi đưa mô hình từ dữ liệu thu ở mạng có dây sang thiết bị thật trên mạng không dây.

[[Hình 4.9: Xác suất quét cổng của một lần dò theo RTT | draft/edgeguard-app/reports/figures/report_rtt_sweep.png]]

Để phân tích đánh đổi, nhóm làm thí nghiệm bổ sung: huấn luyện lại mô hình FP32 với các bản sao của luồng quét ngắn được cộng thêm RTT ngẫu nhiên, mỗi cấu hình 5 seed (`reports/rtt_augmentation_experiment.json`). Mô hình đang triển khai không thay đổi.

Bảng 4.5: Thí nghiệm tăng cường RTT (ngưỡng 0,70, trung bình 5 seed)

| Cấu hình | Tỷ lệ báo nhầm (mở rộng) | Dải 5 seed | Recall (mở rộng) | Số seed phát hiện dò cổng đóng ở RTT 1 / 5 / 10 / 30 / 50 ms |
|:---|:---:|:---:|:---:|:---:|
| Gốc | 1,11% | 0,81 - 1,68% | 98,72% | 4 / 0 / 0 / 0 / 0 |
| Tăng cường nhẹ (1 bản sao, tới 15 ms) | 1,24% | 0,90 - 1,87% | 98,50% | 4 / 4 / 4 / 4 / 3 |
| Tăng cường mạnh (3 bản sao, tới 40 ms) | 1,77% | 1,21 - 1,97% | 98,94% | 4 / 4 / 4 / 4 / 4 |

- Bản gốc với seed 42 trùng mô hình đang triển khai (911 luồng báo nhầm, 909 luồng quét phát hiện đúng trên tập mở rộng).
- Chỉ đổi seed huấn luyện, tỷ lệ báo nhầm trên tập mở rộng đã dao động từ 0,81% tới 1,68%: holdout 400 mẫu không đủ để chọn mô hình ổn định.
- Tăng cường giúp phát hiện dò cổng đóng ở RTT lớn ở 4/5 seed nhưng tăng tỷ lệ báo nhầm, mạnh nhất ở cấu hình 3 bản sao. Ở mỗi cấu hình có một seed không phát hiện được gói dò cổng đóng kể cả ở RTT 1 ms (seed 45 ở bản gốc, seed 43 ở hai bản tăng cường). Nguyên nhân chưa xác định. Mô hình không dùng hai đặc trưng đếm cờ TCP (mục 3.3.4) nên đây không phải do cờ SYN; gói dò tổng hợp (1 gói mỗi chiều, không có dữ liệu) nằm ở vùng ít mẫu của dữ liệu quét cổng, chỉ 22,8% luồng quét trong tập 2.000 mẫu có đúng 1 gói chiều đi, nên mỗi seed học ranh giới khác nhau ở vùng này. Vì đánh đổi chưa ổn định, nhóm giữ mô hình triển khai và ghi giới hạn này.

### 4.3.7. Kiểm thử tự động

Bộ kiểm thử có 276 mục (gồm 3 test kiểm định bộ slide `test_slides_pptx.py` và 3 test kiểm định báo cáo Word `test_report_docx.py`; trên Unix 273 đạt, 2 bỏ qua, 1 xfail). Trên Windows (đo 07/12/2026 trước khi thêm 3 test báo cáo Word): 269 đạt, 3 bỏ qua (2 test chỉ chạy được trên Unix và 1 test gửi tín hiệu SIGINT cho tiến trình con, việc Windows không hỗ trợ; thiếu CSV CIC-IDS2017 gốc trong `tmp/` thì thêm 2 test cần tập mở rộng bị bỏ qua), 1 xfail (giới hạn RTT ở 10 ms trong `test_flow_classification_e2e.py`). Bộ kiểm định `verify_final.py` đạt cả 7 tầng: cấu trúc thư mục, tệp bắt buộc, thông tin nhóm, liên kết tài liệu, chạy test, đóng gói hồ sơ nộp và đối chiếu tiến độ với tệp thực tế. Các test đối chiếu `empirical_benchmark_report.md` với các tệp JSON; script `scripts/generate_report_docx.py` và `test_report_docx.py` kiểm định tự động độ phủ 100% nội dung Markdown, cấu trúc 10 sections, bảng và trích dẫn IEEE trong tệp Word đầu ra.

### 4.3.8. So sánh với nghiên cứu liên quan

Bảng 4.6: Định vị đề tài so với các nghiên cứu liên quan

| Nghiên cứu | Nền tảng chạy | Mô hình | Kết quả nêu trong bài |
|:---|:---|:---|:---|
| Qazi và cộng sự [3] | Đánh giá trên tập dữ liệu, không nêu thiết bị biên | 1D-CNN, 4 loại tấn công trên CIC-IDS2017 | Accuracy 98,96% |
| Im và Lee [4] | Vi điều khiển nRF52840 | CNN nhỏ, mạng CAN ô tô | 20,44 kB flash, 26,44 kB RAM, chưa lượng tử hóa |
| Nguyen và cộng sự [5] | Raspberry Pi làm gateway | Mạng nơ-ron sâu, 10 loại tấn công | Accuracy 99,57%, khoảng 10.600 gói/s |
| EdgeGuard NIDS | Laptop cá nhân, CPU, không GPU | 1D-CNN INT8, quét cổng | Accuracy holdout 98,50%; trọng số 7.868 byte; 20 - 52 µs mỗi luồng |

Các con số không so sánh trực tiếp được vì khác bộ dữ liệu, loại tấn công và phần cứng. Điểm khác của đề tài là đặt mô hình ngay trên máy cần bảo vệ, lượng tử hóa và đo tài nguyên khi chạy chung với công việc của người dùng.

# Chương 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

## 5.1. Kết luận

Đồ án đã xây dựng EdgeGuard NIDS, một hệ thống AI biên chạy trọn vẹn trên laptop của người dùng: card mạng có sẵn làm cảm biến, CPU làm bộ xử lý suy luận, khay hệ thống và tường lửa làm cơ cấu chấp hành, không dùng phần cứng ngoài và không gửi dữ liệu ra khỏi máy. Bảng 5.1 đối chiếu kết quả với mục tiêu trong đề cương.

Bảng 5.1: Đối chiếu kết quả với mục tiêu

| Mục tiêu | Kết quả | Đánh giá |
|:---|:---|:---:|
| 15 đặc trưng luồng, chuẩn hóa `log1p` trên thiết bị | Trích đủ 15 đặc trưng từ gói tin thật; mô hình dùng 13 | Đạt |
| FP32: accuracy và F1 ≥ 98% trên tập cân bằng | 98,50% và 0,9851 trên 400 mẫu holdout | Đạt |
| INT8: nén khoảng 3 - 4 lần, suy giảm độ chính xác < 1% | Trọng số giảm 3,86 lần (7.868 byte); tệp ONNX giảm 2,03 lần (15,61 KB); F1 giảm 0,02 điểm phần trăm | Đạt phần trọng số và độ chính xác; tệp ONNX lớn hơn dự kiến |
| Độ trễ < 2,0 ms (đề cương < 1,5 ms), thông lượng > 800 luồng/s | 20 - 52 µs mỗi luồng; lượt chậm nhất 0,63 ms; 49.092 luồng/s | Đạt |
| RAM ≤ 10 MB khi chạy nền | Phần lõi mô hình + ONNX Runtime tăng thêm 5,6 - 6,5 MB trên Windows và macOS, vượt 10 MB ở 2/59 lần chạy CI trên Linux; cả tiến trình Python ở chế độ dòng lệnh chiếm 86,3 MB RSS | Đạt cho phần lõi AI trên Windows và macOS, sát ngưỡng trên Linux; không đạt nếu tính cả tiến trình |
| CPU < 1,5% khi giám sát nền | 2,35% một luồng xử lý, 0,20% toàn máy (mô phỏng 38 luồng/s) | Không đạt theo một luồng xử lý |
| Khay hệ thống và popup cảnh báo < 3 s | Ba trạng thái an toàn, giám sát, cảnh báo; cảnh báo sau 0,065 s ở RTT ≤ 5 ms (kiểm thử phát lại) | Đạt |
| Kiểm thử quét `nmap` thật từ máy khác cùng mạng Wi-Fi | Đợt 02/12: 137 luồng quét, đủ 24/24 cổng, 10 cảnh báo đúng IP máy tấn công; đợt 03/12 - 04/12: cảnh báo, chặn và gỡ chặn IP bằng tường lửa thật (mục 4.3.5) | Đạt |
| Đánh giá tiêu thụ năng lượng | Đo xả pin 4 lượt 44 phút trên máy 1 (`phase07_battery_drain.json`): EdgeGuard tăng 94,2 - 387,6 mW (+1,21% đến +4,67%) trên nền ~8 W | Đạt |

Ngoài các chỉ số, đồ án rút ra ba bài học cho AI trên thiết bị nhúng:

- **Lượng tử hóa không tự động làm nhanh hơn.** Với mô hình nhỏ khoảng 17 nghìn phép nhân cộng, lượng tử hóa động thêm 22 nút vào đồ thị và chậm hơn FP32; lợi ích chắc chắn là dung lượng.
- **Phải kiểm thử cả chuỗi, không chỉ mô hình.** Mô hình đạt độ chính xác cao trên tập dữ liệu, nhưng thời điểm gọi mô hình trong ứng dụng từng gây báo động nhầm ở 60/70 lần chạy với kết nối mở sẵn của trình duyệt; lỗi này chỉ lộ ra khi phát lại gói tin qua đúng chuỗi xử lý của ứng dụng.
- **Dữ liệu huấn luyện phải khớp điều kiện triển khai.** Hai phần ba luồng quét trong tập dữ liệu có thời lượng dưới 1 ms (trung vị 0,69 ms); khi chạy trên Wi-Fi với RTT vài mili giây, mô hình bỏ sót dò cổng đóng.

**Điều chỉnh kỹ thuật trong quá trình thực hiện:**

- Từ ngưỡng thiết kế ban đầu 10 luồng, hệ thống tinh chỉnh ngưỡng cảnh báo xuống 3 luồng khác nhau trong 3 s theo IP nguồn để bật kịp trong đợt quét ngắn, đồng thời gom theo IP để một kết nối nhận nhầm đơn lẻ không kích hoạt báo động.
- Bổ sung chức năng chặn IP kẻ tấn công qua tường lửa (mục 3.3.3), mặc định chỉ mô phỏng, chỉ chặn thật khi chạy với `--live-firewall` và có quyền quản trị; luôn loại trừ gateway, DNS và địa chỉ của chính máy để tránh tự cô lập mạng.
- Tập trung kiểm thử thực nghiệm chính vào quét TCP SYN và TCP Connect; các kiểu quét TCP Null, FIN và UDP được chuyển sang hướng phát triển ở mục 5.3.

**Đối chiếu với kế hoạch thực hiện 7 tuần (21/10 - 08/12/2026):** các tuần 1 - 4 (khảo sát, dữ liệu, đặc trưng, mô hình FP32) hoàn thành đúng kế hoạch. Lượng tử hóa INT8 của tuần 5 xong ngày 18/11. Bắt gói và ứng dụng khay hệ thống của tuần 6 làm sớm, xong ngày 10/11 và 19/11. Đo đạc thực nghiệm và kiểm thử tự động của tuần 7 bắt đầu sớm từ tuần 6. Hai việc chưa xong đúng hạn 08/12: tiêu chí CPU của Phase 07 vẫn chưa đạt, và bản Word của báo cáo này hoàn thiện sau mốc nộp do chỉnh theo quy chuẩn cập nhật ngày 09/12.

## 5.2. Hạn chế chưa giải quyết và hướng khắc phục

- **CPU vượt ngưỡng:** ứng dụng dùng 2,35% một luồng xử lý, vượt giới hạn 1,5%. Phần lớn chi phí nằm ngoài mô hình (khoảng 0,6 ms mỗi luồng cho trích đặc trưng, chuẩn hóa và suy luận, trong khi riêng suy luận chỉ 20 - 52 µs). Hướng khắc phục: đo chi phí từng bước để tìm điểm nóng, gom nhiều luồng vào một lần gọi mô hình, giảm nhịp kiểm tra khi mạng rảnh, viết lại vòng xử lý bằng C/C++.
- **Bộ nhớ cả tiến trình lớn:** phần mô hình chỉ tăng thêm khoảng 6,5 MB, nhưng cả tiến trình Python chiếm 86,3 MB; trên Linux phần mô hình có lúc vượt 10 MB. Hướng khắc phục: dùng runtime C/C++ hoặc bản ONNX Runtime tối giản thay cho trình thông dịch Python.
- **Bỏ sót quét cổng khi RTT lớn:** từ khoảng 6 ms, mô hình bỏ sót dò cổng đóng; máy chỉ mở 1 - 2 cổng không bật cảnh báo ở RTT 10 - 20 ms. Nguyên nhân là luồng quét trong dữ liệu huấn luyện rất ngắn (thời lượng trung vị 0,69 ms). Hướng khắc phục: thu lưu lượng quét thật trên Wi-Fi để huấn luyện lại; thí nghiệm tăng cường RTT ở mục 4.3.6 là bước đầu nhưng chưa ổn định giữa các seed.
- **Đánh giá chưa độc lập hoàn toàn:** tập mở rộng lấy từ cùng tệp ghi lưu lượng với dữ liệu huấn luyện, holdout chỉ 400 mẫu. Hướng khắc phục: đánh giá trên lưu lượng của ngày khác hoặc lưu lượng tự thu.
- **INT8 động chậm hơn FP32:** lượng tử hóa chưa mang lại lợi ích tốc độ. Hướng khắc phục: dùng lượng tử hóa tĩnh (nhanh hơn bản động ở Bảng 3.4), hoặc chạy trên phần cứng có lệnh tính số nguyên, NPU.
- **Thiếu số đo đối chứng:** CPU và năng lượng mới đo với bản INT8 và lưu lượng mô phỏng; chưa đo FP32 và chưa đo khi bắt gói thật. Hướng khắc phục: đo bổ sung với cùng kịch bản.
- **Phạm vi tấn công hẹp:** mới kiểm thử quét SYN và quét kết nối. Hướng khắc phục: bổ sung dữ liệu và kiểm thử cho quét Null, FIN, UDP và quét chậm kéo dài.

## 5.3. Hướng phát triển

- **Dữ liệu và mô hình:** xây dựng tập lưu lượng Wi-Fi có nhãn với RTT thực tế và cờ TCP đúng giao thức (CIC-IDS2017 ghi SYN = 0 cho mọi luồng quét nên mô hình hiện bỏ hai đặc trưng đếm cờ), chọn mô hình trên tập lớn hơn holdout 400 mẫu.
- **Phần cứng nhúng khác:** chuyển mô hình lên vi điều khiển hoặc NPU của laptop để đối chiếu với các nghiên cứu TinyML [4].

# TÀI LIỆU THAM KHẢO

[1] I. Sharafaldin, A. H. Lashkari, and A. A. Ghorbani, "Toward generating a new intrusion detection dataset and intrusion traffic characterization," in *Proc. 4th Int. Conf. Information Systems Security and Privacy (ICISSP)*, 2018, pp. 108-116, doi: 10.5220/0006639801080116.

[2] M. Roopak, G. Y. Tian, and J. Chambers, "Deep learning models for cyber security in IoT networks," in *Proc. 2019 IEEE 9th Annu. Computing and Communication Workshop and Conf. (CCWC)*, Las Vegas, NV, USA, 2019, pp. 0452-0457, doi: 10.1109/CCWC.2019.8666588.

[3] E. U. H. Qazi, A. Almorjan, and T. Zia, "A one-dimensional convolutional neural network (1D-CNN) based deep learning system for network intrusion detection," *Applied Sciences*, vol. 12, no. 16, Art. no. 7986, 2022, doi: 10.3390/app12167986.

[4] H. Im and S. Lee, "TinyML-based intrusion detection system for in-vehicle network using convolutional neural network on embedded devices," *IEEE Embedded Systems Letters*, vol. 17, no. 2, pp. 67-70, Apr. 2025, doi: 10.1109/LES.2024.3475470.

[5] X.-H. Nguyen, X.-D. Nguyen, H.-H. Huynh, and K.-H. Le, "Realguard: A lightweight network intrusion detection system for IoT gateways," *Sensors*, vol. 22, no. 2, Art. no. 432, 2022, doi: 10.3390/s22020432.

[6] P.-C. Nguyen, Q.-T. Nguyen, and K.-H. Le, "An ensemble feature selection algorithm for machine learning based intrusion detection system," in *Proc. 2021 8th NAFOSTED Conf. Information and Computer Science (NICS)*, Hanoi, Vietnam, 2021, pp. 50-54, doi: 10.1109/NICS54270.2021.9701577.

[7] W. Eddy, Ed., "Transmission Control Protocol (TCP)," RFC 9293, Internet Engineering Task Force, Aug. 2022.

[8] G. F. Lyon, *Nmap Network Scanning: The Official Nmap Project Guide to Network Discovery and Security Scanning*. Sunnyvale, CA, USA: Insecure.Com LLC, 2009.

[9] B. Jacob et al., "Quantization and training of neural networks for efficient integer-arithmetic-only inference," in *Proc. IEEE/CVF Conf. Computer Vision and Pattern Recognition (CVPR)*, 2018, pp. 2704-2713.

[10] A. Paszke et al., "PyTorch: An imperative style, high-performance deep learning library," in *Advances in Neural Information Processing Systems 32 (NeurIPS)*, 2019, pp. 8024-8035.

[11] ONNX Runtime developers, "ONNX Runtime," 2021. [Online]. Available: https://onnxruntime.ai (truy cập ngày 01/12/2026).

[12] P. Biondi and the Scapy community, "Scapy: Packet crafting for Python." [Online]. Available: https://scapy.net (truy cập ngày 01/12/2026).

[13] K. Hinum, "Apple M1 Pro processor - Benchmarks and specs," Notebookcheck, Nov. 2021. [Online]. Available: https://www.notebookcheck.net/Apple-M1-Pro-Processor-Benchmarks-and-Specs.579915.0.html (truy cập ngày 02/12/2026).

[14] E. B. Wilson, "Probable inference, the law of succession, and statistical inference," *J. Amer. Statist. Assoc.*, vol. 22, no. 158, pp. 209-212, Jun. 1927.

[15] Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages," *Psychometrika*, vol. 12, no. 2, pp. 153-157, Jun. 1947, doi: 10.1007/BF02295996.
