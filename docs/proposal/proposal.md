# ĐỀ CƯƠNG CHI TIẾT ĐỒ ÁN MÔN HỌC CE340

**HỌC PHẦN:** TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340 / CE340.G12.LT.TTNT)  
**KHOA:** KỸ THUẬT MÁY TÍNH - TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN - ĐHQG-HCM  

---

## 1. THÔNG TIN CHUNG

* **Nhóm thực hiện:** Nhóm 6
* **Thư mục đồ án Google Drive:** [Google Drive Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)
* **Tên đề tài:** Nghiên cứu và triển khai hệ thống AI biên phát hiện xâm nhập mạng cục bộ tại card mạng (EdgeGuard NIDS)
* **Tên đề tài tiếng Anh:** Research and Development of On-Device Edge AI Intrusion Detection System at Network Interface (EdgeGuard NIDS)
* **Cán bộ hướng dẫn:** ThS. Phan Đình Duy
* **Thời gian thực hiện:** Từ ngày 21/10/2026 đến ngày 16/12/2026
* **Sinh viên thực hiện:**
  1. **Đặng Chí Thanh** - MSSV: `25730067` - Email: `25730067@ms.uit.edu.vn`
  2. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013` - Email: `25730013@ms.uit.edu.vn`

---

## 2. NỘI DUNG ĐỀ TÀI

### 2.1. Tổng quan đề tài
Khi kết nối vào mạng Wi-Fi công cộng (quán cà phê, sân bay, trường học), thiết bị người dùng đối mặt với nguy cơ bị do thám, quét cổng (Port Scanning), đánh cắp dữ liệu và tấn công từ chối dịch vụ. Các giải pháp NIDS truyền thống thường yêu cầu gửi lưu lượng về máy chủ đám mây, gây rủi ro rò rỉ quyền riêng tư và phát sinh độ trễ lớn.

* **Nghiên cứu quốc tế liên quan:**
  1. *Sharafaldin et al. (2018):* "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization" - Cung cấp bộ dữ liệu chuẩn CIC-IDS2017 và phân tích đặc trưng luồng mạng.
  2. *Lin et al. (IEEE 2021):* "TinyML-Enabled Edge Network Intrusion Detection" - Đưa mạng nơ-ron học sâu rút gọn xuống thiết bị biên tài nguyên giới hạn.
* **Nghiên cứu trong nước liên quan:**
  1. *Nghiên cứu phát hiện tấn công mạng bằng Deep Learning tại UIT (2022):* Đánh giá hiệu quả của mô hình CNN/LSTM trong phân loại mã độc và tấn công mạng.
  2. *Giải pháp NIDS nhúng cho IoT Gateway (ĐHQG-HCM, 2023):* Khảo sát khả năng thực thi thuật toán phát hiện xâm nhập trên vi xử lý nhúng ARM.
* **Vấn đề cần giải quyết:** Xây dựng hệ thống học sâu phát hiện xâm nhập thực thi trực tiếp trên CPU thiết bị đầu cuối (On-Device Inference), đáp ứng chuẩn thời gian thực với tài nguyên RAM và CPU cực thấp.

* **Sơ đồ tổng quan giải pháp (Architecture Diagram):**
```text
  [ Raw Network Traffic ] (Wi-Fi 802.11 / Ethernet)
            │
            ▼
  [ Scapy Socket Sniffer ] ──> [ Ring Buffer Flow Aggregator ] (Sliding Window 10s)
                                            │
                                            ▼
                               [ 15-Dimensional Feature Extraction ] (Statistical & Flag Features)
                                            │
                                            ▼
                               [ Log1p Normalization Pipeline ]
                                            │
                                            ▼
                               [ 1D-CNN INT8 Quantized Model ] (ONNX Runtime CPU Inference)
                                            │
                    ┌───────────────────────┴───────────────────────┐
                    ▼                                               ▼
          [ Benign Traffic ]                                [ Alert Detection ]
          (State: SECURE 🟢)                             (PortScan / SYN Scan)
                                                                    │
                                                                    ▼
                                                       [ Desktop System Tray UI ]
                                                       (State: ALERT 🔴 + Notification)
```

### 2.2. Mục tiêu của đề tài
Xây dựng thành công hệ thống **EdgeGuard NIDS** hoạt động hoàn toàn độc lập không cần Internet:
1. Thu thập gói tin mạng thời gian thực tại card mạng Wi-Fi thông qua raw socket.
2. Trích xuất vector 15 đặc trưng luồng mạng tối ưu cho thiết bị biên và chuẩn hóa log1p.
3. Chạy suy luận trực tiếp mô hình 1D-CNN nén lượng tử hóa INT8 trên ONNX Runtime CPU.
4. Hiển thị cảnh báo xâm nhập trực quan trên khay hệ thống (System Tray UI).

### 2.3. Phương pháp thực hiện
* **Phương pháp nghiên cứu tài liệu:** Nghiên cứu cấu trúc gói tin TCP/IP, chuẩn đặc trưng CIC-IDS2017, các kỹ thuật tối ưu hóa mạng nơ-ron (Quantization INT8, Pruning, ONNX Runtime).
* **Phương pháp thực nghiệm:** Trích xuất tập dữ liệu thực tế, huấn luyện mô hình 1D-CNN Baseline FP32, thực hiện lượng tử hóa Dynamic INT8 và xuất mô hình ONNX.
* **Phương pháp kiểm thử và đánh giá:** Đo lường định lượng 4 chỉ số: Độ chính xác (Accuracy, F1-score), Độ trễ suy luận (Inference Latency ms/flow), Mức tiêu thụ bộ nhớ RAM (MB) và Tải CPU (%).

### 2.4. Các nội dung chính
* **Nội dung 1: Khảo sát dữ liệu & Thiết lập môi trường:** Khảo sát tập dữ liệu chuẩn CIC-IDS2017, lọc 2,000 mẫu đại diện cân bằng giữa Benign và PortScan; cấu hình môi trường ONNX Runtime CPU.
* **Nội dung 2: Trích xuất đặc trưng luồng mạng:** Xây dựng pipeline trích xuất 15 đặc trưng luồng mạng tối ưu cho thiết bị biên từ luồng mạng TCP/UDP và chuẩn hóa log1p.
* **Nội dung 3: Huấn luyện mô hình & Lượng tử hóa INT8:** Huấn luyện 1D-CNN Baseline FP32 đạt Accuracy ≥ 98.5%; áp dụng Post-Training Dynamic Quantization INT8 nén mô hình xuống dưới 1.0 MB.
* **Nội dung 4: Hiện thực ứng dụng biên & Khay hệ thống:** Tích hợp Scapy Sniffer với Ring Buffer quản lý luồng; phát triển Desktop Tray UI thông báo trạng thái an toàn / cảnh báo.
* **Nội dung 5: Đo đạc thực nghiệm đối chứng & Biên soạn tài liệu:** Chạy kịch bản tấn công giả lập, đo đạc độ trễ và bộ nhớ; hoàn thiện Báo cáo học thuật Word/PDF (30 - 70 trang), Slide thuyết trình và Video demo.

### 2.5. Giới hạn của đề tài
* **Phạm vi bảo vệ:** Card mạng Wi-Fi của máy trạm cá nhân (Endpoint Client NIDS).
* **Loại hình xâm nhập:** Tập trung vào các hành vi do thám, quét cổng mạng (PortScan, SYN Scan) và bất thường lưu lượng cục bộ.
* **Phần cứng thực thi:** CPU máy tính cá nhân (x86-64 / ARM64), không sử dụng GPU rời hoặc GPU đám mây.

### 2.6. Đối tượng nghiên cứu
* Card mạng không dây, thư viện Scapy raw socket.
* Bộ dữ liệu CIC-IDS2017 chuẩn quốc tế.
* Kiến trúc mạng học sâu 1D-CNN và kỹ thuật lượng tử hóa INT8 trên ONNX Runtime.

### 2.7. Kết quả mong đợi
* **Về sản phẩm phần mềm:** Ứng dụng khay hệ thống EdgeGuard NIDS chạy ổn định, độ trễ suy luận < 2.0 ms/flow, RAM thường trực ≤ 10 MB, CPU background < 1.5%.
* **Về mô hình AI:** Mô hình 1D-CNN INT8 nhẹ < 1.0 MB, F1-score ≥ 98%.
* **Về tài liệu học thuật:** Đề cương chi tiết, Bảng kế hoạch 10 tuần Excel, Báo cáo tiến độ tuần, Cuốn báo cáo đồ án từ 30 đến 70 trang chuẩn UIT, Bộ slide thuyết trình 16:9 và Video demo 2 - 5 phút.

---

## 3. KẾ HOẠCH THỰC HIỆN DỰ KIẾN (10 TUẦN)

| Tuần | Nội dung công việc | Sinh viên phụ trách | Kết quả dự kiến |
| :---: | :--- | :--- | :--- |
| **1** (21/10 - 27/10) | Khảo sát đề tài, thiết lập môi trường Edge AI & nộp Đề cương | Thanh & Cẩm | Đề cương chi tiết, Kế hoạch 10 tuần, setup repo Git |
| **2** (28/10 - 03/11) | Khảo sát tập dữ liệu CIC-IDS2017 & gán nhãn cân bằng | Cẩm (lead) + Thanh | 2,000 mẫu PortScan/Benign chuẩn hóa, profile phân bố |
| **3** (04/11 - 10/11) | Kỹ nghệ 15 đặc trưng luồng mạng tối ưu, chuẩn hóa log1p | Thanh (lead) + Cẩm | Module trích xuất đặc trưng luồng, `features_15_dim.csv` |
| **4** (11/11 - 17/11) | Huấn luyện mô hình 1D-CNN Baseline FP32 & Lượng tử hóa INT8 | Cẩm (lead) + Thanh | Model FP32 (Accuracy ≥ 98.5%) & Model INT8 ONNX (<1MB) |
| **5** (18/11 - 24/11) | Xây dựng Scapy Socket Sniffer & Ring Buffer quản lý luồng | Thanh (lead) + Cẩm | Module bắt gói tin thời gian thực, timeout 10s |
| **6** (25/11 - 01/12) | Phát triển giao diện khay hệ thống Desktop System Tray UI | Thanh | Ứng dụng Desktop hiển thị icon trạng thái và popup cảnh báo |
| **7** (02/12 - 08/12) | Đo đạc benchmark đối chứng định lượng & Bộ test suite tự động | Thanh & Cẩm | Bảng đối chứng 4 thông số (Latency, RAM, CPU, Acc), 7/7 pytest |
| **8** (09/12 - 12/12) | Biên soạn Báo cáo học thuật chính thức (30 - 70 trang) | Thanh & Cẩm | Báo cáo Word & PDF 5 chương chuẩn định dạng UIT |
| **9** (13/12 - 15/12) | Thiết kế Slide thuyết trình 10 phút & Quay Video demo 2 - 5 phút | Cẩm (lead) + Thanh | Bộ Slide PPTX 16:9, Video demo 1080p, chuẩn bị bảo vệ |
| **10** (16/12/2026) | Đóng gói hồ sơ nghiệm thu cuối kỳ & Báo cáo bảo vệ đề tài | Thanh & Cẩm | Gói nén chuẩn `25730067_25730013.zip` kèm SHA256 checksum (Nghiệm thu 16/12) |
