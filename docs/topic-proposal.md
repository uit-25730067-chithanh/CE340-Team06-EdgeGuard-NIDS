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
> Khi kết nối mạng Wi-Fi công cộng (quán cà phê, trường học), thiết bị cá nhân dễ bị dò thám bằng kỹ thuật quét cổng (`nmap`). Đồ án xây dựng EdgeGuard NIDS - hệ thống phát hiện xâm nhập mạng chạy trực tiếp tại biên (On-Device Edge AI) trên CPU máy tính. Mô hình 1D-CNN lượng tử hóa số nguyên INT8 (ONNX Runtime CPU) phân tích 13 đặc trưng ổn định (rút lọc từ 15 đặc trưng chuẩn hóa `log1p` trên CIC-IDS2017), đạt độ trễ suy luận dưới 2,0 ms, tiêu thụ RAM lõi AI dưới 10 MB, tích hợp cảnh báo khay hệ thống và chặn IP cục bộ. Hệ thống hoạt động 100% ngoại tuyến (Zero-Cloud, Zero-Sensor).

---

## 📑 PHẦN B: ĐỀ CƯƠNG THUYẾT MINH CHI TIẾT (ĐÃ ĐỒNG BỘ HỒ SƠ NGHIỆM THU)

### 1. THÔNG TIN CHUNG

* **Tên đề tài:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)
* **Mã lớp học phần:** CE340.G12.LT.TTNT
* **Giảng viên phụ trách:** ThS. Phan Đình Duy
* **Danh sách thành viên thực hiện:**

| STT | Họ và Tên | MSSV | Email UIT | Vai trò trong nhóm & Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Trưởng nhóm (50%)**: Kiến trúc hệ thống, module bắt gói tin, Desktop System Tray UI, `FirewallBlocker`, báo cáo & packaging |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Thành viên chính (50%)**: Tiền xử lý dữ liệu (CIC-IDS2017), huấn luyện 1D-CNN, lượng tử hóa INT8 (ONNX Runtime), benchmark & biên tập báo cáo |

---

### 2. TÍNH CẤP THIẾT VÀ LÝ DO CHỌN ĐỀ TÀI

#### 2.1. Bối cảnh bài toán thực tế
Trong bối cảnh làm việc và học tập linh hoạt, người dùng thường xuyên kết nối laptop vào mạng Wi-Fi công cộng thiếu cách ly client (quán cà phê, thư viện, không gian chung). Tại các mạng này, bất kỳ thiết bị nào cùng subnet đều có thể thực thi rà quét bằng công cụ như `nmap`:
- Quét cổng ngầm (`nmap -sS`, `nmap -sT`) để tìm cổng dịch vụ đang mở (`SSH`, máy chủ phát triển `localhost`, chia sẻ tệp).
- Thăm dò thông tin dịch vụ làm tiền đề cho xâm nhập tiếp theo.

#### 2.2. Tại sao bài toán cần giải bằng Edge AI thay vì Cloud AI?
1. **Độ trễ thời gian thực (< 2,0 ms):** Phân loại ngay tại thiết bị biên để kịp thời gom luồng và bật cảnh báo trước khi đợt quét ngắn kết thúc, tránh độ trễ đường truyền Cloud (30 - 150 ms).
2. **Quyền riêng tư (100% Zero-Cloud):** Dữ liệu gói tin và metadata luồng mạng cá nhân không rời khỏi máy người dùng.
3. **Tự trị ngoại tuyến (Offline Autonomy):** Hoạt động ổn định trong mạng LAN/Wi-Fi nội bộ ngay cả khi mất Internet.
4. **Không tốn phần cứng rời (Zero-Sensor):** Tận dụng trực tiếp card mạng Wi-Fi/Ethernet và CPU có sẵn trên laptop.

---

### 3. MỤC TIÊU VÀ SẢN PHẨM

#### 3.1. Mục tiêu kỹ thuật
1. **Dữ liệu và đặc trưng luồng:** Trích xuất `15` đặc trưng luồng mạng 2 chiều từ `CIC-IDS2017` kèm chuẩn hóa `log1p`, sau đó chọn lọc **13 đặc trưng ổn định `[1, 13]`** làm đầu vào cho mô hình (loại bỏ `syn_flag_cnt` và `ack_flag_cnt` để tránh lệch nhãn cờ TCP giữa bộ dữ liệu và gói tin thực tế).
2. **Mô hình cơ sở (Baseline FP32):** Huấn luyện mạng `EdgeCNN` (**7.602 tham số**) đạt `Accuracy >= 98,0%` và `F1 >= 0,98` trên tập holdout độc lập `400` mẫu (`31,66 KB` ONNX, `30.408 byte` trọng số).
3. **Tối ưu hóa mô hình biên (Quantization INT8):**
   - Áp dụng lượng tử hóa động sau huấn luyện (`QUInt8`) trên ONNX Runtime CPU (`intra_op_num_threads = 1`).
   - Giảm kích thước trọng số từ `30.408 byte` (FP32) xuống `7.868 byte` (INT8, nén **3,86×** trọng số; tệp ONNX từ `31,66 KB` xuống `15,61 KB`, nằm gọn trong L1 Cache CPU).
   - Kiểm soát độ suy giảm `F1` dưới `1,0%` (`99,971%` đồng thuận nhãn trên tập mở rộng).
4. **Hiệu năng thực thi biên (Edge Performance Targets):**
   - Độ trễ suy luận trung bình `< 1,50 ms/luồng` (ngân sách học phần `< 2,0 ms/luồng`; thực nghiệm đo đạt `20 - 52 µs`), thông lượng `> 800 luồng/s`.
   - Delta RAM lõi AI `<= 10,0 MB` (`5,66 - 6,50 MB` đo được; đồng thời ghi nhận tổng RSS tiến trình CLI/GUI).
   - Tải CPU nền mục tiêu `< 1,5%` (đối chứng cả mức 1 lõi và toàn máy, kèm đo xả pin thực tế).
5. **Ứng dụng Desktop & Phản ứng cảnh báo:** Giao diện khay hệ thống **3 trạng thái** (`An toàn`, `Giám sát`, `Cảnh báo`), kích hoạt popup `< 3,0s` khi cùng IP nguồn phát sinh `>= 3` luồng nghi ngờ trong `3,0s`, tích hợp `FirewallBlocker` chặn IP tấn công qua tường lửa khi bật `--live-firewall`.

#### 3.2. Sản phẩm bàn giao
* **Mã nguồn:** Module bắt gói tin (`Scapy`/`WinDivert`), trích xuất đặc trưng luồng `FlowExtractor`, wrapper ONNX Runtime, giao diện PySide6 System Tray và `FirewallBlocker`.
* **Mô hình AI:** Cặp mô hình đối chứng `edgeguard_fp32.onnx` (`31,66 KB`) và `edgeguard_int8.onnx` (`15,61 KB`).
* **Báo cáo & Thử nghiệm:** Bộ số liệu đối chứng FP32/INT8, thí nghiệm mở rộng `108k+` luồng, thí nghiệm RTT và log quét `nmap` thật giữa 2 máy qua Wi-Fi.
* **Video Demo 2K (`2:01`):** Video quay màn hình thực địa (nằm trong khung `2 - 5` phút của học phần) đối chứng tấn công `nmap` từ Windows 11 sang MacBook và thao tác chặn/gỡ chặn IP qua tường lửa.
* **Gói nghiệm thu:** Tệp nén chuẩn `submit/25730067_25730013.zip` chứa 5 thành phần chuẩn (`docs/`, `release/`, `code/`, `demo/`, `SUBMIT.md`). Thư mục `submit/` trong Git chỉ lưu `submit/README.md`.

---

### 4. KIẾN TRÚC HỆ THỐNG VÀ NỀN TẢNG THỰC THI

#### 4.1. Kiến trúc phân tầng
```text
[ Card Mạng Cục Bộ (Wi-Fi / Ethernet NIC) ]
                   │ (Raw Packets)
                   ▼
[ Module Bắt Gói Tin: Scapy AsyncSniffer + Ring Buffer 1.000 gói ]
                   │ (TCP/UDP Headers)
                   ▼
[ Bộ Trích Xuất Luồng: FlowExtractor (15 đặc trưng log1p -> lọc 13 chiều [1, 13]) ]
                   │ (Khi luồng đóng FIN/RST hoặc timeout 3,0s)
                   ▼
[ Bộ Suy Luận Biên: ONNX Runtime CPU Engine (EdgeCNN 7.602 tham số, INT8) ]
                   │ (P(PortScan) >= 0,70; gom >= 3 luồng/3,0s cùng IP)
                   ▼
[ Khay Hệ Thống & Tường Lửa: 3 Trạng Thái + Popup + FirewallBlocker (--live-firewall) ]
```

#### 4.2. Phần cứng & Phần mềm thực thi
* **Nền tảng phần cứng:** Laptop phổ thông kiến trúc `x86_64` / `ARM64` (`Windows`, `macOS`, `Linux`), 100% CPU On-Device, không GPU rời.
* **Ngôn ngữ & Framework:** Python 3.10+, PyTorch, ONNX, ONNX Runtime CPU, NumPy, Scapy, PySide6, Psutil.
* **Công cụ nén:** ONNX Runtime Quantization Tooling (`quantize_dynamic`, `QUInt8`, và đối chứng tĩnh `QOperator` / `QDQ`).

---

### 5. KẾ HOẠCH TRIỂN KHAI CHI TIẾT THEO TUẦN

| Tuần | Mốc thời gian | Nội dung công việc cụ thể | Phase tương ứng | Người phụ trách | Kết quả đầu ra |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **Tuần 1** | 21/10/2026 | Khảo sát bài toán Edge AI, lựa chọn đề tài và thành lập nhóm 2 thành viên | Phase 00 | Thanh & Cẩm | Đề tài được đăng ký thành công |
| **Tuần 2** | 28/10/2026 | Khảo sát tập dữ liệu CIC-IDS2017 (`286.467` luồng), nộp tóm tắt lên Moodle | Phase 01 | Thanh & Cẩm | Khung đề xuất và kiểm thử Phase 00 |
| **Tuần 3** | 05/11/2026 | Hoàn thiện Đề cương, Kế hoạch Excel, lấy mẫu `2.000` luồng và `FlowExtractor` | Phase 02 | Thanh & Cẩm | Tập dữ liệu sạch, Đề cương & Kế hoạch |
| **Tuần 4** | 12/11/2026 | Ablation 15 vs 13 chiều, huấn luyện `EdgeCNN` FP32 (`7.602` tham số) | Phase 03 | Cẩm & Thanh | Mô hình `edgeguard_fp32.onnx` (`31,66 KB`) |
| **Tuần 5** | 18/11/2026 | Lượng tử hóa INT8, hoàn thiện ứng dụng khay 3 trạng thái + `FirewallBlocker` | Phase 04 - 06 | Cẩm & Thanh | Mô hình `edgeguard_int8.onnx` (`15,61 KB`), `v1.0.0-beta` |
| **Tuần 6** | 25/11/2026 | Kiểm thử chuỗi E2E, thí nghiệm thích nghi RTT, mở rộng bộ unit test (`v1.0.0-rc1`) | Phase 06 - 08 | Thanh & Cẩm | Pipeline ổn định không báo nhầm |
| **Tuần 7** | 02/12/2026 | Thực nghiệm `nmap` thật qua Wi-Fi (`--live-firewall`), đo CPU và xả pin | Phase 07 - 08 | Thanh & Cẩm | Log quét Wi-Fi thật và benchmark |
| **Tuần 8-9** | 09/12 - 12/12/2026 | Đã hoàn tất Báo cáo Word/PDF (PR #53), Slide 18 trang (PR #52), Video Demo 2K `2:01`, bảo vệ Đợt 1 (`09/12`) và nộp trọn bộ lên Google Drive Nhóm 6 kèm gói `25730067_25730013.zip` | Phase 09 - 11 | Cả nhóm | Hồ sơ học thuật & `submit/25730067_25730013.zip` (Đã nộp ✅) |

---

### 6. XÁC NHẬN CỦA GIẢNG VIÊN VÀ NHÓM SINH VIÊN

* **Ngày cập nhật đồng bộ hồ sơ:** 12 tháng 12 năm 2026 *(Khởi tạo ban đầu: 04 tháng 11 năm 2026; đồng bộ thông số: 10 tháng 12 năm 2026; chốt nghiệm thu: 12 tháng 12 năm 2026)*
* **Nội dung cập nhật ngày 09 - 10/12/2026:** Đồng bộ thông số hệ thống thực tế ở giai đoạn cuối kỳ (`13` đặc trưng ổn định rút lọc từ `15` đặc trưng ban đầu, `EdgeCNN` `7.602` tham số, `edgeguard_fp32.onnx` `31,66 KB`, `edgeguard_int8.onnx` `15,61 KB` / `7.868 B`, ngưỡng `3` luồng/`3,0s`, khay hệ thống `3` trạng thái + `FirewallBlocker`, bộ `18` slide và Video Demo 2K `2:01`) để thống nhất tra cứu nhanh. Riêng bản đề cương chi tiết gốc ký ngày `05/11/2026` vẫn được giữ nguyên vẹn tại `docs/academic/1-de-cuong-chi-tiet.md` và `1_de_cuong_chi_tiet.docx` làm mốc đối chiếu kết quả trong Chương 5 báo cáo đồ án.
* **Đại diện nhóm sinh viên:**
  - Đặng Chí Thanh (MSSV: 25730067)
  - Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Ý kiến nhận xét của Giảng viên ThS. Phan Đình Duy:** ........................................................................................
