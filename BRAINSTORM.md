# 🧠 BRAINSTORM & PROJECT SPECIFICATION: ĐỒ ÁN MÔN HỌC CE340

> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) — Khoa Kỹ thuật Máy tính, UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Sinh viên:** Đặng Chí Thanh — MSSV: `25730067` (`25730067@ms.uit.edu.vn`)  
> **Trạng thái:** 🟡 Khảo sát & Chuẩn bị (Scouting & Brainstorming Phase)  
> **Tài liệu tham khảo chi tiết:** [`tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`](./tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md)  

---

## I. NGUYÊN TẮC THIẾT KẾ ĐỒ ÁN TỪ BÀI GIẢNG CE340 (THS. PHAN ĐÌNH DUY)

1. **Bản chất Edge AI vs Cloud AI:** Phải trả lời xuất sắc câu hỏi: *"Tại sao bài toán này bắt buộc phải chạy ở Edge mà không đưa lên Cloud?"* (Độ trễ thời gian thực < 20ms, bảo mật quyền riêng tư tại chỗ, tiết kiệm băng thông và hoạt động offline độc lập).
2. **Quy trình Project-based chuẩn mực:**
   * Tuần 2: Đăng ký nhóm & tên đề tài sơ lược (khoảng 100 từ).
   * Tuần 3: Nộp Thuyết minh đề tài chi tiết và kế hoạch tuần.
   * Tuần 4 - 7: Xây dựng mô hình, nén lượng tử hóa INT8, tích hợp ứng dụng, đo đạc benchmark thực nghiệm.
   * Tuần 8 - 9: Báo cáo nghiệm thu và trình chiếu video demo thực tế trước lớp.
3. **Phần cứng 0 VNĐ không hề thua thiệt:** Thầy Duy hoàn toàn chấp nhận máy tính cá nhân CPU-only hoặc môi trường giả lập giới hạn tài nguyên (Container 1 vCPU, 512MB RAM). Điểm cộng nằm ở phương pháp nén và đối sánh số liệu khoa học.

---

## II. TIÊU CHÍ SÀNG LỌC ĐỀ TÀI (SELECTION GATES)

| Tiêu chí | Trọng số | Định nghĩa & Yêu cầu |
|---|:---:|---|
| **1. Tính tự nhiên & Không khiên cưỡng (100% Sensor/Camera-Free)** | **35%** | Không cần camera (tránh lỗi góc quay, lộ mặt), không cần cảm biến vật lý ngoài. Tận dụng phần cứng máy tính: Card mạng (NIC), CPU, RAM, Disk I/O, Micro hoặc Chuột. |
| **2. Bản chất Kỹ thuật Máy tính (Hardware & Compression Rigor)** | **30%** | Có pipeline nén mô hình rõ ràng: Baseline FP32 vs Optimized INT8, chạy trên ONNX Runtime CPU / TFLite Runtime. Bảng benchmark 4 chỉ số đầy đủ. |
| **3. Khả năng đóng gói sản phẩm (Desktop App Product)** | **20%** | Đóng gói thành ứng dụng Desktop hoàn chỉnh (macOS `.dmg` & Windows `.exe`), chạy ngầm khay hệ thống, 100% mã nguồn mở và bảo mật cục bộ. |
| **4. Tính ứng dụng & Xu hướng mới (Modern Trend 2024–2026)** | **15%** | Bắt kịp xu hướng On-Device AI / Local-First, giải quyết nỗi đau có thật trong đời sống. |

---

## III. TỔNG HỢP 10 ĐỀ TÀI TRONG NGÂN HÀNG Ý TƯỞNG

Chi tiết xem tại [`tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md`](./tmp/01_danh_gia_va_de_xuat_de_tai_ce340.md):

* **Nhóm 1 — An ninh mạng & Bảo mật biên (Cybersecurity & Privacy):**
  1. `EdgeGuard NIDS`: Tường lửa AI phát hiện xâm nhập & quét cổng mạng thời gian thực tại card mạng (CIC-IDS2017).
  2. `PhishShield Local`: Tường lửa biên phát hiện tên miền lừa đảo & URL độc hại trước khi mở socket (PhishTank).
  3. `ClipGuard DLP`: Trình giám sát Clipboard cục bộ phát hiện rò rỉ API Key & thông tin thẻ tín dụng.
* **Nhóm 2 — Hệ thống & Theo dõi phần cứng nội tại (System Telemetry):**
  4. `MinerGuard AI`: Phát hiện mã độc đào coin & Ransomware qua nhịp thở CPU/Disk I/O.
  5. `EcoGovernor AI`: Điều tiết xung nhịp vi xử lý thông minh dựa trên dự đoán tải tác vụ nhằm tối ưu pin.
  6. `MemLeak Sentinel`: Trợ lý phát hiện rò rỉ bộ nhớ RAM & tiến trình ngầm bị treo lặp vô tận.
* **Nhóm 3 — Tương tác người-máy không dùng camera (Sensor-Free HCI):**
  7. `AirGesture Desktop`: Nhận diện cử chỉ vẽ chuột / touchpad ngoại tuyến (1D-CNN) để tự động hóa phím tắt mở app.
* **Nhóm 4 — Âm học & Trí tuệ cục bộ (Local Audio & Document Intelligence):**
  8. `SilenceFlow Audio`: Bộ lọc tạp âm & tiếng gõ phím cuộc họp micro thời gian thực (Krisp mã nguồn mở nén RNNoise INT8).
  9. `PiHole-AI Local`: Máy chủ DNS AI cục bộ chặn theo dõi, quảng cáo & kết nối gián điệp (Pi-hole ảo).
  10. `LocalSpotlight AI`: Tìm kiếm ngữ nghĩa tài liệu cá nhân 100% offline bằng mô hình Embedding nén ONNX INT8.

---

## IV. ĐẦU RA KỲ VỌNG CHO ĐỒ ÁN (DELIVERABLES)

1. **Hồ sơ thuyết minh:** Bản thuyết minh đề tài chuẩn theo mẫu nộp Tuần 3 ([docs/thuyet-minh-de-tai-template.md](./docs/thuyet-minh-de-tai-template.md)).
2. **Bộ mã nguồn & Mô hình:** Pipeline huấn luyện, script xuất mô hình nén INT8, ứng dụng Desktop hoàn chỉnh.
3. **Báo cáo thực nghiệm:** Bảng số liệu benchmark (Latency ms, FPS, RAM MB, Accuracy drop %) và Video demo 5 phút đối chứng (Side-by-side).
