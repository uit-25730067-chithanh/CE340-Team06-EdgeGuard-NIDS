<!--
Bản nguồn báo cáo đồ án CE340 (Phase 09). Sinh Word từ biểu mẫu docs/templates/4_mau_bao_cao_do_an.docx.
Quy ước: "# Chương n." là Heading 1, "## n.m." Heading 2, "### n.m.k." Heading 3; dòng "[[Hình n.k: chú thích | đường dẫn]]"
là hình; dòng "Bảng n.k: chú thích" ngay trước một bảng Markdown là chú thích bảng. Mọi số liệu lấy từ file JSON trong
draft/edgeguard-app/reports/ (ghi nguồn ở chú thích). Trạng thái: nháp Chương 3 và Chương 4, các chương khác đang soạn.
-->

# Chương 1. TỔNG QUAN VỀ ĐỀ TÀI

(Đang soạn.)

# Chương 2. CƠ SỞ LÝ THUYẾT

(Đang soạn.)

# Chương 3. PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

Chương này trình bày thiết kế của EdgeGuard NIDS như một hệ thống nhúng hoàn chỉnh chạy trên chính máy tính xách tay của người dùng: card mạng có sẵn đóng vai trò cảm biến, CPU của máy là bộ xử lý suy luận, còn khay hệ thống và tường lửa là cơ cấu chấp hành. Điểm khác với thiết bị nhúng chuyên dụng là ứng dụng phải chạy chung với công việc hằng ngày của người dùng, nên mọi quyết định thiết kế đều xoay quanh việc chiếm càng ít tài nguyên càng tốt.

## 3.1. Thiết kế kiến trúc tổng thể

Hệ thống gồm 5 tầng nối tiếp theo chuỗi cảm biến, xử lý, chấp hành quen thuộc của hệ thống nhúng (Hình 3.1). Dữ liệu đi một chiều từ card mạng tới giao diện, mỗi tầng chỉ giữ lượng dữ liệu có giới hạn.

[[Hình 3.1: Kiến trúc 5 tầng của EdgeGuard NIDS | draft/edgeguard-app/reports/figures/report_architecture.png]]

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
| Máy | Lenovo 83LK | MacBook (chờ bổ sung thông số) |
| CPU | Intel Core i5-12450HX, 8 nhân, 12 luồng | (chờ bổ sung) |
| Bộ nhớ đệm | L1 dữ liệu 48 KB (nhân P) và 32 KB (nhân E) mỗi nhân; L2 tổng 7 MB; L3 12 MB | (chờ bổ sung) |
| RAM | 15,7 GB | (chờ bổ sung) |
| Card mạng (cảm biến) | Intel Wi-Fi 6 AX203 | (chờ bổ sung) |
| Hệ điều hành, bắt gói | Windows 11, Npcap | macOS, BPF |

### 3.2.2. Đường đi của gói tin trong máy

Hình 3.2 mô tả đường đi của một gói tin từ sóng Wi-Fi tới mô hình AI. Card mạng nhận khung tin; trình điều khiển bắt gói của hệ điều hành (Npcap trên Windows, BPF trên macOS) sao chép gói ra cho ứng dụng. Bộ lọc BPF `tcp or udp` chạy ngay trong nhân hệ điều hành, nên các gói không liên quan bị loại trước khi tốn chi phí sao chép lên tiến trình Python.

[[Hình 3.2: Phần cứng của laptop và đường đi gói tin tới tiến trình EdgeGuard | draft/edgeguard-app/reports/figures/report_hardware_path.png]]

Trong tiến trình EdgeGuard, luồng bắt gói đẩy gói vào hàng đợi vòng; luồng xử lý thức dậy mỗi 50 ms, lấy gói ra, cập nhật bảng luồng và gọi mô hình. Việc tách hai luồng giống cách tách trình phục vụ ngắt và vòng lặp chính trong phần mềm nhúng: luồng bắt gói chỉ làm việc nhẹ nhất có thể để không mất gói.

### 3.2.3. Ngân sách tài nguyên dùng chung

Ba quyết định giúp ứng dụng chung sống với công việc của người dùng:

- **Suy luận đơn luồng:** phiên ONNX Runtime đặt `intra_op_num_threads = 1`, `inter_op_num_threads = 1`, chế độ tuần tự. Mô hình chiếm tối đa một luồng CPU, không tranh nhân với ứng dụng khác, và cho thời gian chạy ổn định hơn so với chia việc ra nhiều luồng cho một phép tính nhỏ.
- **Bộ nhớ có giới hạn ở mọi tầng:** hàng đợi chứa tối đa 1.000 gói, mỗi luồng giữ tối đa 64 mốc thời gian, luồng rảnh quá 3 s bị xóa khỏi bảng.
- **Mô hình vừa bộ nhớ đệm:** trọng số INT8 chỉ 7.868 byte, nhỏ hơn bộ nhớ đệm L1 dữ liệu của một nhân trên máy 1 (32 - 48 KB), nên khi chạy, toàn bộ trọng số có thể nằm trong bộ nhớ đệm gần nhân nhất.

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

- **Phân loại khi luồng kết thúc:** luồng được phân loại khi thấy gói FIN hoặc RST, hoặc khi rảnh quá 3 s. Các lần dò cổng của `nmap` kết thúc ngay bằng RST nên vẫn được phân loại trong nhịp xử lý kế tiếp. Phiên bản trước phân loại cả luồng dở dang (khi vừa đủ 2 gói và sau mỗi 5 gói); kiểm thử ở mục 4.3.3 cho thấy cách đó gắn nhầm nhãn quét cổng cho kết nối mới bắt tay xong, nên nhóm đưa về đúng thiết kế ban đầu.
- **Chỉ luồng từ máy khác mới là mối đe dọa:** card Wi-Fi chỉ thấy lưu lượng của chính máy và mục tiêu là bảo vệ máy này, nên luồng do chính máy khởi tạo vẫn được phân loại và ghi nhật ký nhưng không được tính vào cảnh báo.
- **Ngưỡng và gom cảnh báo:** luồng có P(PortScan) ≥ 0,70 được ghi vào cửa sổ 3 s của IP nguồn. Cảnh báo bật khi trong cửa sổ có ít nhất 3 luồng khác nhau (tới ít nhất 2 cổng hoặc 2 máy, hoặc dồn vào cùng một cổng), sau đó tạm dừng cảnh báo cho IP đó 3 s. Gom theo IP giúp một luồng bị nhận nhầm đơn lẻ chỉ đưa hệ thống sang trạng thái giám sát, không bật báo động.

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

Chương này trình bày kết quả đo trên thiết bị thật: độ chính xác của mô hình, hiệu năng và tài nguyên khi chạy trên hai laptop, kiểm thử luồng phân loại từ đầu đến cuối và giới hạn của mô hình. Mỗi bảng ghi rõ tệp số liệu và máy đo.

## 4.1. Môi trường và công cụ triển khai

- **Phần cứng:** hai máy ở Bảng 3.2. Theo nhật ký PR #33, benchmark 1.000 lần lặp và bản cài đặt `v1.0.0-rc1` thực hiện trên máy 2 (macOS); lượng tử hóa, notebook đo độ trễ, đo CPU và kiểm thử luồng phân loại thực hiện trên máy 1 (Windows 11).
- **Phần mềm:** Python 3.12; PyTorch 2.15 (bản CPU) để huấn luyện; ONNX 1.23 và ONNX Runtime 1.31 (CPU) để lượng tử hóa và suy luận; Scapy 2.8 và Npcap để bắt gói; scikit-learn 1.9 cho các mô hình so sánh; PySide6 6.12 cho giao diện; psutil 7.2 để đo CPU và bộ nhớ; NumPy 2.5.
- **Kiểm thử:** pytest và bộ kiểm định 7 tầng `verify_final.py`; các notebook 01 - 05 đã chạy, có kết quả.

## 4.2. Kết quả triển khai

Ứng dụng chạy dưới khay hệ thống với ba trạng thái an toàn, giám sát, cảnh báo; khi cảnh báo, popup hiển thị IP nguồn, các cổng bị quét và nút chặn IP. Cửa sổ tra cứu liệt kê các luồng đã phân loại kèm xác suất, cho phép lọc và xuất CSV. Ứng dụng có giao diện tiếng Việt và tiếng Anh, chế độ dòng lệnh cho máy không có giao diện, và bản cài đặt Windows (`.exe`) và macOS (`.dmg`, bản `v1.0.0-rc1` 52,97 MB) do GitHub Actions đóng gói.

[[Hình 4.1: Popup khay hệ thống ở trạng thái an toàn | docs/screenshots/01_tray_popup_secure.png]]

[[Hình 4.2: Popup ở trạng thái cảnh báo khi bị quét cổng | docs/screenshots/03_tray_popup_alert.png]]

[[Hình 4.3: Cửa sổ tra cứu luồng | docs/screenshots/06_forensic_window_flows.png]]

## 4.3. Đánh giá và kiểm thử

### 4.3.1. Độ chính xác của mô hình

Trên 400 mẫu holdout, mô hình FP32 và INT8 cho cùng nhãn ở cả 400 mẫu: accuracy 98,50%, F1 0,9851 (Hình 4.4). Bảng 4.1 tổng hợp kết quả trên 108.611 luồng mở rộng chưa dùng khi huấn luyện, kèm khoảng tin cậy Wilson 95%, và so với hai mốc đơn giản chỉ học trên cùng 1.600 mẫu train.

[[Hình 4.4: Đường loss huấn luyện và ma trận nhầm lẫn trên holdout (notebook 03) | draft/edgeguard-app/reports/figures/phase03_training_and_confusion.png]]

Bảng 4.1: Độ chính xác theo luật argmax (`reports/phase07_extended_evaluation.json`)

| Mô hình | Accuracy holdout | Recall quét cổng (mở rộng) | Tỷ lệ báo nhầm (mở rộng) | F1 (mở rộng) |
|:---|:---:|:---:|:---:|:---:|
| 1D-CNN FP32 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,97; 1,10] | 0,6180 |
| 1D-CNN INT8 | 98,50% [96,77; 99,31] | 98,70% [97,74; 99,25] | 1,03% [0,98; 1,10] | 0,6178 |
| Cây quyết định độ sâu 3 | 97,75% [95,78; 98,81] | 97,29% [96,03; 98,16] | 3,45% [3,34; 3,56] | 0,3245 |
| Ngưỡng một đặc trưng | 91,00% [87,79; 93,43] | 94,25% [92,56; 95,58] | 10,05% [9,87; 10,23] | 0,1378 |

- 1D-CNN báo nhầm ít hơn cây quyết định khoảng 3,3 lần trên tập mở rộng; kiểm định McNemar chính xác cho thấy khác biệt có ý nghĩa thống kê (1D-CNN đúng riêng 3.224 luồng, cây đúng riêng 614 luồng). Trên holdout 400 mẫu, khoảng tin cậy của hai mô hình chồng lấn, tức holdout quá nhỏ để phân biệt.
- Suy giảm do lượng tử hóa: F1 trên tập mở rộng giảm 0,02 điểm phần trăm, đạt yêu cầu < 1%.
- Ở ngưỡng triển khai 0,70, tỷ lệ báo nhầm của cả hai mô hình giảm còn 0,85%; INT8 bỏ sót 20/922 luồng quét so với 13 của FP32 (McNemar p = 0,27, chưa có ý nghĩa thống kê).
- F1 trên tập mở rộng chỉ khoảng 0,62 vì lớp lành tính nhiều hơn khoảng 117 lần: tỷ lệ báo nhầm 1% vẫn sinh nhiều luồng báo nhầm hơn số luồng quét thật. Đây là lý do hệ thống gom cảnh báo theo IP thay vì báo động theo từng luồng.
- Hạn chế: tập mở rộng lấy từ cùng tệp ghi lưu lượng với dữ liệu huấn luyện nên không hoàn toàn độc lập.

### 4.3.2. Hiệu năng và tài nguyên trên thiết bị thật

Bảng 4.2: Độ trễ suy luận một luồng (batch 1, ONNX Runtime CPU đơn luồng)

| Phép đo | Mô hình | Trung bình | P50 | P95 | P99 | Chậm nhất |
|:---|:---|---:|---:|---:|---:|---:|
| Benchmark 1.000 lượt xen kẽ, máy 2 (`empirical_benchmark_metrics.json`) | FP32 | 10,96 µs | 10,54 µs | 14,09 µs | 15,17 µs | 65,25 µs |
| | INT8 | 20,37 µs | 19,58 µs | 25,71 µs | 29,42 µs | 174,50 µs |
| Notebook 05, 5 đợt x 2.000 lượt, máy 1 (`phase07_latency_memory.json`) | FP32 | 31,07 µs | 28,20 µs | 50,50 µs | 139,61 µs | 597,70 µs |
| | INT8 | 51,76 µs | 47,30 µs | 82,70 µs | 217,94 µs | 626,10 µs |

- Độ trễ trung bình của INT8 bằng khoảng 1 - 3% ngân sách 2,0 ms; ngay cả lượt chậm nhất (626 µs trên máy 1) vẫn dưới ngưỡng. Thông lượng suy luận thô trên máy 2 là 91.241 luồng/s (FP32) và 49.092 luồng/s (INT8); tính cả bước trích đặc trưng là 42.123 và 36.390 luồng/s.
- INT8 chậm hơn FP32 khoảng 1,7 - 1,9 lần trên cả hai máy, nhất quán với phân tích đồ thị ở mục 3.3.5.
- **Bộ nhớ:** RAM tăng thêm khi nạp mô hình và suy luận là 6,12 MB (FP32) và 6,50 MB (INT8) trên máy 2, 5,55 - 6,09 MB qua 5 lần đo trên máy 1, đạt ngưỡng ≤ 10 MB. Tuy vậy, cả tiến trình ứng dụng chiếm 86,3 MB RSS, phần lớn là trình thông dịch Python và các thư viện; ngân sách 10 MB chỉ đúng cho phần mô hình.
- **Chịu tải:** bơm 10.000 gói/s, hàng đợi 500 gói nhận được 7.329 gói/s, bỏ 3.127/5.000 gói (62,54%) theo chính sách bỏ gói cũ nhất; chương trình không dừng, RAM tăng thêm 0,08 MB, CPU đỉnh 5,8%.
- **CPU khi chạy thật:** chạy ứng dụng ở chế độ dòng lệnh với mô hình INT8 và lưu lượng mô phỏng 78,1 gói/s (khoảng 38 luồng được phân loại mỗi giây) trong 60 s trên máy 1: CPU trung bình 2,35% của một luồng xử lý (lần đo lại 2,29%), tương ứng 0,20% toàn máy 12 luồng. Tiêu chí < 1,5% **không đạt** nếu tính theo một luồng xử lý, đạt nếu tính trên toàn máy. CPU tăng theo số luồng được phân loại, khoảng 0,6 ms cho mỗi luồng gồm trích đặc trưng, chuẩn hóa và suy luận.

Hình 4.5 đặt các số đo cạnh giới hạn của học phần để thấy phần ngân sách đã dùng.

[[Hình 4.5: Số đo trên thiết bị thật so với ngân sách tài nguyên | draft/edgeguard-app/reports/figures/report_embedded_budget.png]]

[[Hình 4.6: Phân bố độ trễ suy luận trên máy 1 (notebook 05) | draft/edgeguard-app/reports/figures/phase07_latency_distribution.png]]

### 4.3.3. Kiểm thử luồng phân loại từ đầu đến cuối

Để kiểm thử cả chuỗi xử lý chứ không chỉ mô hình, nhóm sinh gói tin tổng hợp bằng Scapy cho phiên HTTPS bình thường (bắt tay, TLS, trao đổi dữ liệu, đóng kết nối), truy vấn DNS và bốn kiểu dò cổng của `nmap` (`-sS`, `-sT`, cổng đóng và cổng mở). Gói đi qua đúng các hàm của ứng dụng: tách gói của sniffer, trích đặc trưng, mô hình INT8, gom cảnh báo và chuyển trạng thái; được phát lại theo nhịp 50 ms của ứng dụng với 10 độ lệch pha. RTT giữa máy quét và máy được bảo vệ là tham số của kịch bản (`reports/flow_classification_e2e.json`).

- **Phát hiện quét cổng:** quét 20 cổng với RTT ≤ 5 ms được phát hiện ở 10/10 lần chạy cho cả bốn kiểu dò; cảnh báo xuất hiện chậm nhất 0,065 s sau gói đầu tiên, nhanh hơn nhiều so với yêu cầu 3 s, và liệt kê đúng các cổng bị quét.
- **Cảnh báo nhầm và bản sửa:** ở phiên bản phân loại luồng dở dang, một kết nối mới bắt tay xong (3 gói, chưa có dữ liệu) trông giống một lần dò `nmap -sT` vào cổng mở. Kịch bản trình duyệt mở sẵn 6 kết nối tới cổng 443 rồi chờ 0,5 s gây báo động nhầm ở 60/70 lần chạy, kịch bản máy chủ mạng nội bộ xử lý chậm 20 ms gây báo động nhầm 8/70 lần, và cảnh báo coi chính máy được bảo vệ là kẻ tấn công. Sau khi chuyển sang phân loại khi luồng kết thúc và chỉ tính luồng từ máy khác (mục 3.3.3), cả 35 cấu hình lưu lượng bình thường không còn cảnh báo nhầm nào, kể cả kết nối mở sẵn chờ 4 s, trong khi khả năng và thời gian phát hiện quét cổng không đổi (Hình 4.7).

[[Hình 4.7: Tỷ lệ lần chạy có cảnh báo nhầm trước và sau khi sửa thời điểm phân loại | draft/edgeguard-app/reports/figures/report_false_alerts.png]]

### 4.3.4. Giới hạn theo RTT và thí nghiệm bổ sung

Với một lần dò cổng đóng, thời lượng của luồng chính là RTT. Trong dữ liệu huấn luyện, luồng quét cổng có thời lượng trung vị khoảng 0,7 ms, nên xác suất quét cổng của mô hình giảm dần khi RTT tăng: 0,71 ở 5 ms, 0,64 ở 6 ms, 0,45 ở 10 ms (Hình 4.8). Dò cổng mở vẫn được phát hiện tới RTT 30 ms (`-sS`) và 80 ms (`-sT`). Vì phần lớn cổng của một máy là cổng đóng, khi RTT từ khoảng 6 ms trở lên, thường gặp qua Wi-Fi, đợt quét có thể không bị phát hiện. Đây là dạng lệch miền dữ liệu điển hình khi đưa mô hình từ dữ liệu thu ở mạng có dây sang thiết bị thật trên mạng không dây.

[[Hình 4.8: Xác suất quét cổng của một lần dò theo RTT | draft/edgeguard-app/reports/figures/report_rtt_sweep.png]]

Để phân tích đánh đổi, nhóm làm thí nghiệm bổ sung: huấn luyện lại mô hình FP32 với các bản sao của luồng quét ngắn được cộng thêm RTT ngẫu nhiên, mỗi cấu hình 5 seed (`reports/rtt_augmentation_experiment.json`). Mô hình đang triển khai không thay đổi.

Bảng 4.3: Thí nghiệm tăng cường RTT (ngưỡng 0,70, trung bình 5 seed)

| Cấu hình | Tỷ lệ báo nhầm (mở rộng) | Dải 5 seed | Recall (mở rộng) | Số seed phát hiện dò cổng đóng ở RTT 1 / 5 / 10 / 30 / 50 ms |
|:---|:---:|:---:|:---:|:---:|
| Gốc | 1,11% | 0,81 - 1,68% | 98,72% | 4 / 0 / 0 / 0 / 0 |
| Tăng cường nhẹ (1 bản sao, tới 15 ms) | 1,24% | 0,90 - 1,87% | 98,50% | 4 / 4 / 4 / 4 / 3 |
| Tăng cường mạnh (3 bản sao, tới 40 ms) | 1,77% | 1,21 - 1,97% | 98,94% | 4 / 4 / 4 / 4 / 4 |

- Bản gốc với seed 42 trùng mô hình đang triển khai (911 luồng báo nhầm, 909 luồng quét phát hiện đúng trên tập mở rộng).
- Chỉ đổi seed huấn luyện, tỷ lệ báo nhầm trên tập mở rộng đã dao động từ 0,81% tới 1,68%: holdout 400 mẫu không đủ để chọn mô hình ổn định.
- Tăng cường giúp phát hiện dò cổng đóng ở RTT lớn ở 4/5 seed nhưng tăng tỷ lệ báo nhầm, mạnh nhất ở cấu hình 3 bản sao. Một seed không phát hiện được gói dò tổng hợp ở mọi cấu hình; nguyên nhân khả dĩ là gói dò tổng hợp có cờ SYN, khác dữ liệu huấn luyện. Vì đánh đổi chưa ổn định, nhóm giữ mô hình triển khai và ghi giới hạn này; khi demo, nhóm đo RTT trước và chạy `nmap` qua đường có RTT thấp.

### 4.3.5. Năng lượng

Biểu mẫu yêu cầu đánh giá mức tiêu thụ năng lượng. Nhóm chưa đo công suất trực tiếp vì laptop không có cảm biến công suất cho từng tiến trình và việc đo qua mức xả pin cần thời gian dài. Nhóm dùng thời gian CPU làm đại lượng thay thế: khoảng 0,6 ms CPU cho mỗi luồng được phân loại, tương đương 2,35% của một luồng xử lý ở tải mô phỏng 38 luồng/s. Năng lượng tiêu thụ thêm tỉ lệ với thời gian CPU này.

### 4.3.6. Kiểm thử tự động

Bộ kiểm thử có 246 mục: 243 đạt, 2 bỏ qua trên Windows (2 test chỉ chạy được trên Unix), 1 test đánh dấu "dự kiến thất bại" để ghi lại giới hạn RTT ở mục 4.3.4. Bộ kiểm định `verify_final.py` đạt cả 7 tầng: cấu trúc thư mục, tệp bắt buộc, thông tin nhóm, liên kết tài liệu, chạy test, đóng gói hồ sơ nộp và đối chiếu tiến độ với tệp thực tế. Các test đối chiếu số liệu trong báo cáo với tệp JSON, nên số trong báo cáo không thể lệch khỏi số đo mà không bị phát hiện.

### 4.3.7. So sánh với nghiên cứu liên quan

Bảng 4.4: Định vị đề tài so với các nghiên cứu liên quan

| Nghiên cứu | Nền tảng chạy | Mô hình | Kết quả nêu trong bài |
|:---|:---|:---|:---|
| Qazi và cộng sự [3] | Đánh giá trên tập dữ liệu, không nêu thiết bị biên | 1D-CNN, 4 loại tấn công trên CIC-IDS2017 | Accuracy 98,96% |
| Im và Lee [4] | Vi điều khiển nRF52840 | CNN nhỏ, mạng CAN ô tô | 20,44 kB flash, 26,44 kB RAM, chưa lượng tử hóa |
| Nguyen và cộng sự [5] | Raspberry Pi làm gateway | Mạng nơ-ron sâu, 10 loại tấn công | Accuracy 99,57%, khoảng 10.600 gói/s |
| EdgeGuard NIDS | Laptop cá nhân, CPU, không GPU | 1D-CNN INT8, quét cổng | Accuracy holdout 98,50%; trọng số 7.868 byte; 20 - 52 µs mỗi luồng |

Các con số không so sánh trực tiếp được vì khác bộ dữ liệu, loại tấn công và phần cứng. Điểm khác của đề tài là đặt mô hình ngay trên máy cần bảo vệ, lượng tử hóa và đo tài nguyên khi chạy chung với công việc của người dùng.

# Chương 5. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

(Đang soạn.)
