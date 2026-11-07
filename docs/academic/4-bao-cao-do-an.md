# BÁO CÁO ĐỒ ÁN MÔN HỌC CE340

**ĐỀ TÀI:** NGHIÊN CỨU VÀ TRIỂN KHAI HỆ THỐNG AI BIÊN PHÁT HIỆN XÂM NHẬP MẠNG CỤC BỘ TẠI CARD MẠNG (EDGEGUARD NIDS)  
**TÊN TIẾNG ANH:** RESEARCH AND IMPLEMENTATION OF ON-DEVICE EDGE AI INTRUSION DETECTION SYSTEM AT NETWORK INTERFACE (EDGEGUARD NIDS)  

**HỌC PHẦN:** TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340 / CE340.G12.LT.TTNT)  
**KHOA:** KỸ THUẬT MÁY TÍNH - TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN - ĐHQG-HCM  
**GIẢNG VIÊN HƯỚNG DẪN:** ThS. Phan Đình Duy  
**SINH VIÊN THỰC HIỆN:**  
1. **Đặng Chí Thanh** - MSSV: `25730067`  
2. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013`  

---

## MỤC LỤC TỔNG QUAN

* **CHƯƠNG 1: TỔNG QUAN ĐỀ TÀI**
  - 1.1. Bối cảnh và tính cấp thiết của đề tài
  - 1.2. Vấn đề cần giải quyết và ưu thế của Edge AI
  - 1.3. Mục tiêu nghiên cứu (Mục tiêu chung và Mục tiêu định lượng)
  - 1.4. Đối tượng và phạm vi nghiên cứu (Scope)
  - 1.5. Bố cục của đồ án
* **CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG TRÌNH LIÊN QUAN**
  - 2.1. Tổng quan các nghiên cứu trong và ngoài nước
  - 2.2. Kiến trúc phần cứng nhúng và điện toán biên (Edge Computing)
  - 2.3. Giao thức mạng TCP/IP và kỹ thuật tấn công quét cổng (Port Scanning)
  - 2.4. Mạng nơ-ron tích chập 1 chiều (1D-CNN) trong phân loại chuỗi luồng mạng
  - 2.5. Kỹ thuật nén mô hình: Lượng tử hóa số nguyên sau huấn luyện (Post-Training Quantization INT8) trên ONNX Runtime
* **CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG**
  - 3.1. Thiết kế kiến trúc tổng thể hệ thống EdgeGuard NIDS
  - 3.2. Thiết kế module bắt gói tin Scapy Raw Socket và Ring Buffer quản lý luồng
  - 3.3. Thiết kế không gian 15 đặc trưng luồng mạng tối ưu cho thiết bị biên
  - 3.4. Thiết kế đường ống tiền xử lý và chuẩn hóa Log1p
  - 3.5. Thiết kế kiến trúc mạng 1D-CNN và quy trình lượng tử hóa sang INT8
  - 3.6. Thiết kế giao diện người dùng khay hệ thống (Desktop System Tray UI)
* **CHƯƠNG 4: HIỆN THỰC VÀ KẾT QUẢ THỰC NGHIỆM**
  - 4.1. Môi trường triển khai phần cứng và công cụ phần mềm
  - 4.2. Quá trình tiền xử lý dữ liệu chuẩn CIC-IDS2017 cân bằng
  - 4.3. Kết quả huấn luyện mô hình cơ sở 1D-CNN Baseline (FP32)
  - 4.4. Kết quả lượng tử hóa và xuất bản mô hình ONNX INT8
  - 4.5. Kịch bản thực nghiệm đối chứng với nmap tại bàn
  - 4.6. Đo đạc và đánh giá ma trận 4 chỉ số: Độ trễ (Latency), Bộ nhớ RAM, Tải CPU và Độ chính xác (Accuracy/F1-score)
* **CHƯƠNG 5: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN**
  - 5.1. Những kết quả đã đạt được so với mục tiêu ban đầu
  - 5.2. Các hạn chế còn tồn tại
  - 5.3. Hướng nghiên cứu và phát triển tiếp theo
* **TÀI LIỆU THAM KHẢO** (Chuẩn IEEE)
* **PHỤ LỤC** (Mã nguồn, Sơ đồ khối, Log thực nghiệm chi tiết)

---

## TIÊU CHUẨN XUẤT BẢN WORD/PDF CHUẨN UIT

1. **Độ dài toàn văn:** Từ 30 đến 70 trang (không tính trang bìa, mục lục và phụ lục).
2. **Quy chuẩn Typography:** Font chữ Times New Roman 13pt, dãn dòng 1.3, thụt đầu dòng 0.35 inch, 100% chữ màu Đen (`#000000`).
3. **Chống dấu vết AI:** 0 dấu gạch ngang dài em-dash, 0 raw LaTeX dollar.
4. **Bảng biểu & Hình vẽ:** Đánh số 2 cấp theo chương (Hình 3.1, Bảng 4.2), tiêu đề hình đặt bên dưới, tiêu đề bảng đặt bên trên.
