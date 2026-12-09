# BẢN THUYẾT MINH ĐỀ TÀI ĐỒ ÁN MÔN HỌC CE340
## HỌC KỲ 1 - NĂM HỌC 2026-2027

* **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Khoa:** Kỹ thuật Máy tính - Trường Đại học Công nghệ Thông tin (UIT ĐHQG-HCM)
* **Tên đề tài chính thức:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**

---

## 📋 PHẦN A: BẢN TÓM TẮT ĐỀ TÀI SƠ LƯỢC (~100 TỪ: NỘP MOODLE TUẦN 2)

> **Tên đề tài:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng.  
> **Tóm tắt (100 từ):**  
> Khi kết nối mạng Wi-Fi công cộng (quán cà phê, trường học), thiết bị cá nhân dễ bị do thám bằng các kỹ thuật quét cổng (Port Scan) và từ chối dịch vụ (DoS). Đồ án xây dựng EdgeGuard NIDS - hệ thống phát hiện xâm nhập mạng chạy trực tiếp tại biên (On-Device Edge AI) trên vi xử lý máy tính. Mô hình 1D-CNN được lượng tử hóa số nguyên INT8 (ONNX Runtime CPU) xử lý vector 15 đặc trưng luồng mạng (CIC-IDS2017), đạt độ trễ suy luận dưới 2ms, tiêu thụ dưới 10MB RAM và 1.5% CPU. Hệ thống hoạt động 100% ngoại tuyến (Zero-Cloud), không dùng camera hay cảm biến ngoài, bảo vệ toàn vẹn dữ liệu riêng tư.

---

## 📑 PHẦN B: ĐỀ CƯƠNG THUYẾT MINH CHI TIẾT (NỘP TUẦN 3)

### 1. THÔNG TIN CHUNG

* **Tên đề tài:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)
* **Mã lớp học phần:** CE340.G12.LT.TTNT
* **Giảng viên phụ trách:** ThS. Phan Đình Duy
* **Danh sách thành viên thực hiện:**

| STT | Họ và Tên | MSSV | Email UIT | Vai trò trong nhóm & Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Trưởng nhóm (50%)**: Kiến trúc hệ thống, module bắt gói tin (Scapy Socket Sniffer), Desktop System Tray UI, báo cáo & packaging |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Thành viên chính (50%)**: Tiền xử lý dữ liệu (CIC-IDS2017), huấn luyện mô hình 1D-CNN, lượng tử hóa INT8 (ONNX Runtime), benchmark đối chứng |

---

### 2. TÍNH CẤP THIẾT VÀ LÝ DO CHỌN ĐỀ TÀI

#### 2.1. Bối cảnh bài toán thực tế
Trong kỷ nguyên làm việc linh hoạt (Remote / Hybrid Working), người dùng thường xuyên kết nối laptop vào các mạng Wi-Fi công cộng thiếu an toàn (quán cà phê, thư viện, ký túc xá, hội nghị). Tại các mạng này, bất kỳ thiết bị nào cùng subnet đều có thể thực thi các cuộc tấn công thăm dò như:
- Quét cổng ngầm (`nmap -sS`, SYN Port Scan) để tìm lỗ hổng dịch vụ.
- Tấn công làm nghẽn dịch vụ (SYN Flood, DoS).
- Thăm dò phiên làm việc để chuẩn bị xâm nhập sâu hơn.

#### 2.2. Tại sao bài toán bắt buộc phải giải bằng Edge AI thay vì Cloud AI?
Hệ thống NIDS truyền thống thường phụ thuộc vào việc chuyển hướng lưu lượng lên Gateway đám mây. Tuy nhiên đối với bảo mật máy tính cá nhân, giải pháp Cloud AI hoàn toàn bất khả thi vì 4 lý do sống còn:
1. **Độ trễ thời gian thực cực đoan (< 2ms):** Để phát hiện hành vi quét cổng và ngắt phiên kịp thời, mô hình bắt buộc phải phân loại ngay khi luồng gói tin đến card mạng (NIC). Nếu gửi lên Cloud, độ trễ RTT (Round Trip Time) từ 30ms - 150ms sẽ khiến phản ứng phòng thủ trở nên vô hiệu.
2. **Quyền riêng tư tuyệt đối (100% Zero-Cloud, Privacy-Preserving):** Dữ liệu gói tin mạng (Packet Headers, địa chỉ IP, cổng dịch vụ) là thông tin nhạy cảm. Người dùng không bao giờ chấp nhận truyền toàn bộ metadata luồng mạng cá nhân lên máy chủ của bên thứ ba.
3. **Tiết kiệm băng thông & Khả năng hoạt động tự trị (Offline Autonomy):** Ngay cả khi kết nối Internet bị nghẽn hoặc đứt kết nối ra ngoài, hệ thống AI biên vẫn chạy liên tục trên CPU nội tại để bảo vệ mạng nội bộ.
4. **Không phát sinh chi phí phần cứng (0 VNĐ):** Tận dụng trực tiếp vi xử lý CPU máy tính, không cần camera hay cảm biến ngoài.

---

### 3. MỤC TIÊU VÀ SẢN PHẨM DỰ KIẾN

#### 3.1. Mục tiêu kỹ thuật
1. **Dữ liệu chuẩn hóa:** Trích xuất 15 đặc trưng số tiêu chuẩn từ tập dữ liệu quốc tế `CIC-IDS2017` (Flow Duration, Fwd/Bwd Packet Count, Packet Length Mean, Flow IAT, SYN/ACK Flags, Init Bwd Win Bytes...).
2. **Mô hình cơ sở (Baseline FP32):** Huấn luyện mạng nơ-ron 1D-CNN / MLP 3 lớp đạt Accuracy ≥ 98% trên tập kiểm thử phân loại tấn công quét cổng.
3. **Tối ưu hóa mô hình biên (Quantization INT8):**
   - Áp dụng kỹ thuật lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization INT8) trên định dạng mở ONNX.
   - Giảm dung lượng trọng số mô hình từ 35.66 KB (FP32, 8.626 tham số) xuống ~9 - 12 KB (INT8) (nén ~3-4x). *(Ghi chú đối chiếu lịch sử: đây là thông số dự kiến tại mốc đề xuất Tuần 3 với 15 đặc trưng; từ Phase 03/04 nhóm bỏ 2 cột cờ SYN/ACK bị lệch nhãn nên mô hình triển khai cuối dùng 13 đặc trưng, `7.602` tham số: `edgeguard_fp32.onnx` `31,66 KB` / trọng số `30.408 B`, và `edgeguard_int8.onnx` `15,61 KB` / trọng số `7.868 B`, nén trọng số `3,86x`.)*
   - Suy giảm độ chính xác kiểm chứng (Accuracy Degradation) kiểm soát dưới 1.0%.
4. **Hiệu năng thực thi biên (Edge Performance Targets):**
   - Độ trễ suy luận trung bình (Mean Latency): < 2.0 ms trên CPU thông thường.
   - Mức tiêu thụ bộ nhớ RAM: ≤ 10 MB khi chạy thường trực.
   - Mức tải vi xử lý (CPU Utilization): < 1.5% ở trạng thái nền.
5. **Ứng dụng Desktop hoàn chỉnh:** Ứng dụng khay hệ thống (System Tray Indicator) hiển thị trạng thái an toàn (🟢 Xanh lá) và popup cảnh báo tức thời khi phát hiện xâm nhập (🔴 Đỏ).

#### 3.2. Sản phẩm bàn giao
* **Mã nguồn:** Module bắt gói tin Scapy, module trích xuất đặc trưng mạng, wrapper suy luận ONNX Runtime, giao diện System Tray.
* **Mô hình AI:** Cặp mô hình đối chứng `edgeguard_fp32.onnx` và `edgeguard_int8.onnx`.
* **Báo cáo & Thử nghiệm:** Bảng số liệu benchmark 4 chỉ số (Latency, Throughput, RAM, CPU) trích xuất tự động bằng script `scripts/measure_latency.py`.
* **Video Demo 5 phút:** Video quay màn hình chia đôi đối chứng (Baseline FP32 vs Optimized INT8) kèm kịch bản quét nmap tại bàn.
* **Gói nghiệm thu:** File nén chuẩn `submit/25730067_25730013.zip` chứa 5 thành phần chuẩn đã duyệt (`docs/` chứa biểu mẫu CITD và tiến độ tuần, `release/` chứa Desktop App GUI, `code/` chứa mô hình INT8 ONNX và `src/`, `demo/` chứa liên kết video, `SUBMIT.md` hồ sơ nghiệm thu). Thư mục `submit/` trong Git chỉ lưu `submit/README.md`.

---

### 4. KIẾN TRÚC HỆ THỐNG VÀ NỀN TẢNG THỰC THI

#### 4.1. Kiến trúc phân tầng
```
[ Card Mạng Cục Bộ (Wi-Fi / Ethernet NIC) ]
                   │ (Raw Packets)
                   ▼
[ Module Bắt Gói Tin: Scapy Socket Sniffer ]
                   │ (TCP/UDP Headers)
                   ▼
[ Bộ Trích Xuất Đặc Trưng Luồng: FlowExtractor (15 CIC-IDS Features) ]
                   │ (Tensor Shape [1, 15] float32)
                   ▼
[ Bộ Suy Luận Biên: ONNX Runtime CPU Engine (1D-CNN INT8 Quantized) ]
                   │ (Probabilities: Benign vs PortScan)
                   ▼
[ Giao Diện Khay Hệ Thống: Desktop System Tray Guard (🟢 / 🔴 Alert) ]
```

#### 4.2. Phần cứng & Phần mềm thực thi
* **Nền tảng phần cứng:** Edge Simulator - CPU máy tính x86_64 / ARM64 (macOS / Linux / Windows), 0% GPU rời, hạn mức RAM cấp phát ≤ 15MB.
* **Ngôn ngữ:** Python 3.10+
* **Framework AI & Runtime:** ONNX (v1.14+), ONNX Runtime CPU (v1.15+), NumPy, Scapy, Psutil.
* **Công cụ nén:** ONNX Runtime Quantization Tooling (`quantize_dynamic`, `QUInt8`).

---

### 5. KẾ HOẠCH TRIỂN KHAI CHI TIẾT THEO TUẦN (ÁNH XẠ 12 PHASES)

| Tuần | Mốc thời gian | Nội dung công việc cụ thể | Phase tương ứng | Người phụ trách | Kết quả đầu ra |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **Tuần 1** | 21/10/2026 | Khảo sát bài toán Edge AI, lựa chọn đề tài và thành lập nhóm 2 thành viên | Phase 00 | Thanh & Cẩm | Đề tài được đăng ký thành công |
| **Tuần 2** | 28/10/2026 | Khảo sát tập dữ liệu CIC-IDS2017, nộp tóm tắt 100 từ lên Moodle | Phase 01 | Thanh & Cẩm | Đăng ký đề tài hoàn tất |
| **Tuần 3** | 04/11/2026 | Hoàn thiện bản thuyết minh chi tiết, đặc tả 15 đặc trưng luồng CIC-IDS2017 | Phase 02 | Thanh & Cẩm | Bản thuyết minh được duyệt |
| **Tuần 4** | 11/11/2026 | Xây dựng pipeline tiền xử lý, huấn luyện mô hình cơ sở 1D-CNN Baseline (FP32) | Phase 03 | Cẩm | Model `edgeguard_fp32.onnx` |
| **Tuần 5** | 18/11/2026 | Thực hiện lượng tử hóa INT8 (Post-Training Quantization), đo suy giảm Accuracy | Phase 04 | Cẩm & Thanh | Model `edgeguard_int8.onnx` |
| **Tuần 6** | 25/11/2026 | Tích hợp module bắt gói tin Scapy, hoàn thiện ứng dụng khay hệ thống Desktop Tray | Phase 05, 06 | Thanh | Ứng dụng chạy thời gian thực |
| **Tuần 7** | 02/12/2026 | Đo đạc ma trận thực nghiệm 4 chỉ số (Latency, RAM, CPU, Throughput) với nmap | Phase 07, 08 | Thanh & Cẩm | Bảng số liệu benchmark đối chứng |
| **Tuần 8-9**| 09/12 - 16/12/2026 | Soạn thảo báo cáo Word UIT, slide thuyết trình, video demo 5 phút và đóng gói ZIP | Phase 09, 10, 11 | Cả nhóm | Video demo & `submit/25730067_25730013.zip` |

---

### 6. XÁC NHẬN CỦA GIẢNG VIÊN VÀ NHÓM SINH VIÊN

* **Ngày nộp thuyết minh:** 04 tháng 11 năm 2026
* **Đại diện nhóm sinh viên:**
  - Đặng Chí Thanh (MSSV: 25730067)
  - Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Ý kiến nhận xét của Giảng viên ThS. Phan Đình Duy:** ........................................................................................
