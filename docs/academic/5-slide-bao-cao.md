# KỊCH BẢN SLIDE BÁO CÁO ĐỒ ÁN CE340 (16:9)

**HỌC PHẦN:** TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340 / CE340.G12.LT.TTNT)  
**GIẢNG VIÊN HƯỚNG DẪN:** ThS. Phan Đình Duy  
**ĐỀ TÀI:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)  
**THỜI LƯỢNG THUYẾT TRÌNH:** 10 phút (+ 5-10 phút hỏi đáp)  
**SINH VIÊN TRÌNH BÀY:**  
1. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013` (Lead trình bày)  
2. **Đặng Chí Thanh** - MSSV: `25730067` (Co-lead trình bày & demo)  

---

## CẤU TRÚC CHI TIẾT 13 SLIDES BẢO VỆ

### SLIDE 1: TRANG TIÊU ĐỀ
* **Header:** TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN - ĐHQG-HCM / KHOA KỸ THUẬT MÁY TÍNH
* **Môn học:** TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340)
* **Tiêu đề đồ án:** EDGEGUARD NIDS - HỆ THỐNG AI BIÊN PHÁT HIỆN XÂM NHẬP MẠNG CỤC BỘ TẠI CARD MẠNG
* **Tiêu đề tiếng Anh:** On-Device Edge AI Network Intrusion Detection System at Network Interface (Wi-Fi Cafe Guard)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Sinh viên thực hiện:** Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)

---

### SLIDE 2: NỘI DUNG BÁO CÁO (AGENDA)
1. Tổng quan đề tài & Mục tiêu nghiên cứu
2. Cơ sở lý thuyết & Kỹ thuật tối ưu hóa biên
3. Phân tích & Thiết kế kiến trúc hệ thống
4. Kết quả thực nghiệm & Ma trận 4 chỉ số đối chứng
5. Kết luận, Hướng phát triển & Demo trực tiếp

---

### SLIDE 3: 1. TỔNG QUAN ĐỀ TÀI & TÍNH CẤP THIẾT
* **Bối cảnh thực tế:** Người dùng laptop làm việc tại các mạng Wi-Fi công cộng (quán cà phê, thư viện) thường xuyên đối mặt với các nguy cơ bị do thám, quét cổng ngầm (SYN Port Scan).
* **Vấn đề của Cloud AI:** Độ trễ lớn (RTT 30 - 150ms), nguy cơ rò rỉ thông tin riêng tư cá nhân khi truyền dữ liệu gói tin lên đám mây, tê liệt khi mất mạng.
* **Giải pháp Edge AI:** Xử lý 100% cục bộ trên CPU máy trạm (On-Device Inference), đáp ứng chuẩn thời gian thực, bảo toàn dữ liệu riêng tư và không phát sinh chi phí phần cứng (0 VNĐ).

---

### SLIDE 4: 1. MỤC TIÊU 2 CẤP ĐỘ CỦA ĐỀ TÀI
* **Mục tiêu tổng quát:** Xây dựng ứng dụng khay hệ thống EdgeGuard NIDS tự động phát hiện xâm nhập mạng tức thời tại card mạng Wi-Fi bằng AI biên.
* **Mục tiêu định lượng cụ thể:**
  - Kích thước mô hình INT8: ≤ 100 KB (nén > 3x so với FP32).
  - Độ trễ suy luận trung bình: < 1.5 ms/flow.
  - Bộ nhớ RAM tiêu thụ: ≤ 10.0 MB.
  - Tải vi xử lý CPU: < 1.5%.
  - Độ chính xác kiểm chứng: F1-score ≥ 0.95 (suy hao do nén < 1.0%).

---

### SLIDE 5: 2. CƠ SỞ LÝ THUYẾT & KỸ THUẬT NÉN MÔ HÌNH
* **Kiến trúc mạng 1D-CNN:** Phù hợp với đặc thù dữ liệu chuỗi thời gian của luồng mạng, trích xuất mẫu quan hệ không gian giữa các trường cờ và thống kê byte/gói tin.
* **Kỹ thuật Lượng tử hóa số nguyên Dynamic INT8:** Chuyển đổi trọng số và hàm kích hoạt từ số thực dấu phẩy động 32-bit (FP32) sang số nguyên 8-bit (INT8) trên runtime ONNX Runtime CPU.

---

### SLIDE 6: 3. THIẾT KẾ KIẾN TRÚC TỔNG THỂ HỆ THỐNG
* Sơ đồ luồng xử lý 5 tầng:
  `Card mạng NIC` -> `Scapy Socket Sniffer` -> `Ring Buffer` -> `15 Đặc trưng chuẩn` -> `1D-CNN INT8 ONNX` -> `Desktop Tray UI`.
* Cơ chế vận hành ngoại tuyến hoàn toàn (Zero-Cloud, Zero-Sensor, Zero-Camera).

---

### SLIDE 7: 3.1. KHÔNG GIAN 15 ĐẶC TRƯNG LUỒNG MẠNG TỐI ƯU
* Danh mục 15 đặc trưng chọn lọc từ CIC-IDS2017: `flow_duration`, `tot_fwd_pkts`, `tot_bwd_pkts`, `totlen_fwd_pkts`, `totlen_bwd_pkts`, `fwd_pkt_len_mean`, `bwd_pkt_len_mean`, `flow_byts_s`, `flow_pkts_s`, `flow_iat_mean`, `flow_iat_std`, `syn_flag_cnt`, `ack_flag_cnt`, `down_up_ratio`, `init_bwd_win_byts`.
* Chuẩn hóa `log1p` khử lệch phân bố cho các trường đếm byte và khoảng thời gian.

---

### SLIDE 8: 3.2. MÔ HÌNH HỌC SÂU 1D-CNN & RUNTIME ONNX CPU
* Cấu trúc mạng 3 tầng Conv1D kết hợp BatchNorm, ReLU và Dense Classifier.
* Xuất bản định dạng mở ONNX, thực thi bằng engine tối ưu SIMD (AVX2/NEON) của ONNX Runtime CPU.

---

### SLIDE 9: 3.3. MODULE BẮT GÓI TIN & GIAO DIỆN KHAY HỆ THỐNG
* Scapy Socket Sniffer chạy luồng nền độc lập, không gây nghẽn giao diện người dùng.
* Cửa sổ gom luồng trượt 10 giây (Sliding Window Timeout).
* Biểu tượng khay hệ thống đổi màu tự động: Xanh lá (🟢 An toàn) và Đỏ (🔴 Cảnh báo khi có tấn công).

---

### SLIDE 10: 4. KẾT QUẢ THỰC NGHIỆM & KỊCH BẢN TẤN CÔNG TẠI BÀN
* **Tập dữ liệu kiểm thử:** 2,000 mẫu cân bằng chuẩn hóa từ CIC-IDS2017 (1,000 Benign, 1,000 PortScan).
* **Kịch bản thực nghiệm tại chỗ:** Sử dụng máy ảo/máy nội bộ chạy lệnh quét `nmap -sS -p 1-1000 [Target_IP]`.
* Hệ thống bắt gói, trích xuất đặc trưng và kích hoạt cảnh báo tức thời trong vòng < 2 giây.

---

### SLIDE 11: 4. MA TRẬN 4 CHỈ SỐ ĐỐI CHỨNG (BASELINE FP32 VS INT8 QUANTIZED)
* Bảng so sánh định lượng thực tế:
  - Dung lượng mô hình (Model Size): Giảm từ ~282 KB (FP32) xuống 78 KB (INT8) (Nén 3.6x).
  - Độ trễ suy luận (Latency): 0.12 ms/flow -> 0.05 ms/flow (Tăng tốc 2.4x).
  - Mức tiêu thụ bộ nhớ RAM: Giữ ổn định ở mức 8.5 MB (≤ 10.0 MB).
  - Mức tải CPU chạy nền: 0.8% (< 1.5%).
  - Độ chính xác (F1-score): 98.9% (FP32) vs 98.4% (INT8) (Độ suy hao chỉ 0.5% < 1.0%).

---

### SLIDE 12: 5. KẾT LUẬN & HƯỚNG PHÁT TRIỂN
* **Kết luận:** Đạt 100% mục tiêu ban đầu; minh chứng giải pháp Edge AI hoàn toàn khả thi trên CPU thiết bị cá nhân mà không cần GPU hay Cloud.
* **Hướng phát triển:** Mở rộng nhận diện các loại tấn công khác (DDoS, Brute Force); phát triển cơ chế tự động cấu hình quy tắc tường lửa (iptables/pfctl) để ngắt kết nối IP tấn công.

---

### SLIDE 13: TÀI LIỆU THAM KHẢO & HỎI ĐÁP (Q&A)
* Trích dẫn các tài liệu tham khảo chính: Sharafaldin et al. (2018), Lin et al. (IEEE 2021).
* Xin chân thành cảm ơn Thầy và các bạn đã lắng nghe.
* Trân trọng kính mời Thầy và Hội đồng đặt câu hỏi.
