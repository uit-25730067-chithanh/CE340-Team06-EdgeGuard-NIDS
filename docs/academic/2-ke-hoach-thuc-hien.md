# KẾ HOẠCH THỰC HIỆN ĐỒ ÁN MÔN HỌC CE340
## HỌC KỲ 1 - NĂM HỌC 2026-2027

| ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH<br>**TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN**<br>**KHOA KỸ THUẬT MÁY TÍNH** | **CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM**<br>**Độc Lập - Tự Do - Hạnh Phúc** |
| :--- | :--- |

---

### BẢNG THÔNG TIN HÀNH CHÍNH ĐỒ ÁN

* **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / Mã lớp: CE340.G12.LT.TTNT)
* **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
* **Khoa:** Kỹ thuật Máy tính - Trường Đại học Công nghệ Thông tin (UIT ĐHQG-HCM)
* **Tên đề tài:** **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**
* **Tên đề tài tiếng Anh:** **EdgeGuard NIDS - Edge AI-Powered Local Network Intrusion Detection System at Network Interface Card (Wi-Fi Cafe Guard)**
* **Biểu mẫu tham chiếu:** Ánh xạ cấu trúc chuẩn từ `docs/templates/2_ke_hoach_thuc_hien.xlsx`
* **Lộ trình kỹ thuật:** Ánh xạ 12 Phase từ `plans/edgeguard-nids-full-submit/plan.md` và `docs/topic-proposal.md`

#### Danh Sách Sinh Viên Thực Hiện Đề Tài (Cơ chế 50% - 50% Flexible Pairing)

| STT | Họ và Tên | MSSV | Email UIT | Vai trò chính trong nhóm | Tỷ lệ đóng góp |
| :---: | :--- | :---: | :--- | :--- | :---: |
| 1 | **Đặng Chí Thanh** | `25730067` | `25730067@ms.uit.edu.vn` | **Trưởng nhóm:** System Architecture, Scapy Socket Sniffer, Desktop Tray UI, Tooling & Packaging | 50% |
| 2 | **Bùi Thị Mỷ Cẩm** | `25730013` | `25730013@ms.uit.edu.vn` | **Thành viên chính:** Dataset Profiling, Pipeline 15-D Features, Model 1D-CNN, INT8 ONNX Optimization | 50% |

---

## 1. QUY MÔ DỰ ÁN & PHÂN BỔ THỜI GIAN THỰC HIỆN

* **Thời gian thực hiện đồ án cốt lõi:** 7 tuần gồm 4 Sprints (Từ ngày **21/10/2026** đến ngày **08/12/2026**).
  * **Đúng tiến độ nội bộ:** Toàn bộ công việc kỹ thuật, phát triển mô hình, đo đạc benchmark thực nghiệm, viết báo cáo toàn văn (30 - 70 trang), thiết kế slide thuyết trình 16:9, quay video demo và đóng gói gói nộp bài chính thức `submit/25730067_25730013.zip` đều được hoàn thành và nộp lên Google Drive Nhóm 6 **trước ngày 08/12/2026** (khớp 100% với Đề cương chi tiết đồ án, Nhật ký tiến độ `docs/progress-log.md` và Kế hoạch 12 Phase `plans/edgeguard-nids-full-submit/plan.md`).
  * **Lịch báo cáo trực tiếp trước lớp (Theo phân công của GVHD ThS. Phan Đình Duy):**
    - **Đợt 1 (09/12/2026):** Báo cáo và thuyết trình đồ án trực tiếp trước lớp, demo phát hiện xâm nhập thời gian thực On-Device.
    - **Đợt 2 (16/12/2026):** Báo cáo đợt 2 (hoàn thiện phản biện nếu có) và hoàn tất nghiệm thu môn học.
* **Quy chế nộp báo cáo định kỳ:**
  * Báo cáo tuần được hoàn thiện và tải lên thư mục Google Drive của Nhóm 6 định kỳ **trước 23:59 tối thứ Bảy hàng tuần** theo quy định của ThS. Phan Đình Duy.
  * Tự đánh giá tiến độ thực hiện trung thực, cập nhật song song vào bảng kế hoạch này và xuất bản định kỳ sang biểu mẫu Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`.
* **Ràng buộc kiến trúc kỹ thuật bắt buộc:**
  * **100% Zero-Cloud:** Mô hình học máy thực thi hoàn toàn cục bộ trên CPU thiết bị biên (On-Device Inference), không phụ thuộc kết nối Internet, không gửi dữ liệu metadata luồng mạng ra bên ngoài.
  * **Ngân sách tài nguyên nhúng khắt khe:** Mức tiêu thụ bộ nhớ RAM thường trực ≤ 10.0 MB, mức tải CPU nền < 1.5%, độ trễ suy luận trung bình < 2.0 ms/flow.
  * **Tối ưu hóa mô hình:** Bắt buộc áp dụng kỹ thuật lượng tử hóa động số nguyên INT8 (ONNX Runtime CPU) nén dung lượng mô hình xuống dưới 1.0 MB và kiểm soát suy giảm độ chính xác F1-score < 1.0%.

---

## 2. BẢNG PHÂN BỔ TIẾN ĐỘ 7 TUẦN CHI TIẾT (ÁNH XẠ BIỂU MẪU EXCEL GVHD)

> **Ghi chú trạng thái tiến độ hiện tại (Cập nhật ngày 12/12/2026):**
> - **Tuần 1:** Đã hoàn thành 100% (Khảo sát bài toán, thống nhất đề tài, nộp tóm tắt 100 từ Moodle, thiết lập repo).
> - **Tuần 2:** Đã hoàn thành 100% (Khảo sát tập dữ liệu CIC-IDS2017, trích xuất 2,000 mẫu cân bằng PortScan/Benign).
> - **Tuần 3:** Đã hoàn thành 100% (Hoàn thiện Đề cương chi tiết, Kế hoạch 7 tuần, triển khai pipeline 15 đặc trưng luồng và ablation study).
> - **Tuần 4:** Đã hoàn thành 100% (Huấn luyện lại mô hình 1D-CNN Baseline FP32 13 đặc trưng `edgeguard_fp32.onnx` 31.66 KB đạt Accuracy 98.50%, PortScan Recall 99.00%, F1 0.9851 trên 400 mẫu holdout độc lập, khắc phục triệt để live feature skew độ dài payload L4 và `down_up_ratio`, 52/52 tests passed, Phase 03 `passed` ✅).
> - **Tuần 5:** Đã hoàn thành 100% (Lượng tử hóa động `QUInt8` thành `models/edgeguard_int8.onnx` 15.61 KB, nén trọng số 3.86x còn 7,868 B, F1 mở rộng giảm 0.02 điểm %, tích hợp sớm Desktop Tray UI và phát hành `v1.0.0-beta`, 156 tests, Phase 04 `passed` ✅).
> - **Tuần 6:** Đã hoàn thành 100% (Sửa thời điểm phân loại luồng khi kết thúc `FIN`/`RST` triệt tiêu cảnh báo nhầm `0/35`, đánh giá mở rộng 108,611 luồng kèm Wilson CI và McNemar, đo CPU ứng dụng 2.35% một lõi / 0.20% toàn máy, thí nghiệm tăng cường RTT 5 seed, chốt Phase 08 với 253 tests, `verify_final.py` 7/7 tầng).
> - **Tuần 7 & Nghiệm thu:** Đã hoàn thành 100% và nộp bài (đã hoàn thành kiểm thử `nmap` thật qua Wi-Fi + chặn IP bằng tường lửa thật, đo xả pin 4x44 phút, bộ 18 slide và video demo 2:01, bảo vệ Đợt 1 ngày 09/12/2026; PR #54 báo cáo tuần 7, PR #55 Tuần 1 - 7 & Excel, PR #53 Báo cáo đồ án Word cuối kỳ `docs/CE340_Bao_cao_do_an.docx` đã hợp nhất đầy đủ; đã xuất PDF và tải trọn bộ hồ sơ + gói source `25730067_25730013.zip` lên Google Drive Nhóm 6; ghi nhận trung thực giới hạn Live CPU Máy 1 2.35% một lõi / 0.20% toàn máy trong Chương 4 - 5).

| Tuần | Khoảng thời gian | Nội dung công việc chi tiết | Ngày báo cáo | Người phụ trách | Mức độ hoàn thành: SV tự đánh giá | Mức độ hoàn thành: GV đánh giá |
| :---: | :---: | :--- | :---: | :--- | :---: | :---: |
| **1** | 21/10/2026 - 27/10/2026 | - Khảo sát bài toán Edge AI On-Device, đánh giá ngân hàng 10 đề tài, chọn đề tài chính thức: EdgeGuard NIDS.<br>- Thiết lập môi trường phát triển Clean Architecture, cài đặt ONNX Runtime CPU, Scapy, pytest (Phase 00).<br>- Khởi tạo Git repository và cấu hình Git Submodule `CE340-Team06-EdgeGuard-NIDS`.<br>- Soạn thảo và nộp bản tóm tắt đề tài sơ lược 100 từ lên hệ thống Moodle. | 24/10/2026 | **Thanh & Cẩm**<br>(Thanh: Kiến trúc & Git<br>Cẩm: Tổng quan & Khảo sát) | **100%**<br>(Hoàn thành) | **Đạt** |
| **2** | 28/10/2026 - 03/11/2026 | - Thu thập tập dữ liệu quốc tế CIC-IDS2017 từ luồng tấn công PortScan thứ Sáu (`Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv`).<br>- Lọc và trích chọn 2,000 mẫu cân bằng (1,000 Benign, 1,000 PortScan) phục vụ huấn luyện mô hình biên (Phase 01).<br>- Kiểm toán chất lượng dữ liệu: 5/5 tiêu chí passed (shape (2000, 16), NaN = 0, Inf = 0, dung lượng 0.16 MB).<br>- Soạn thảo Data Dictionary và sổ tay phân tích dữ liệu EDA Notebook. | 31/10/2026 | **Cẩm (Lead) & Thanh**<br>(Cẩm: Xử lý tập mẫu<br>Thanh: Tool kiểm toán) | **100%**<br>(Hoàn thành) | **Đạt** |
| **3** | 04/11/2026 - 10/11/2026 | - Soạn thảo Đề cương chi tiết đồ án (7 mục chuẩn UIT) và Thuyết minh đề tài tại `docs/topic-proposal.md`.<br>- Xây dựng Bảng kế hoạch thực hiện 7 tuần chi tiết theo mẫu Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`.<br>- Thiết kế pipeline trích xuất 15 đặc trưng luồng mạng tối ưu cho thiết bị biên (Vector 15-D: Flow Duration, Tot Fwd/Bwd Pkts, Flow IAT, Flags...).<br>- Cài đặt hàm chuẩn hóa `log1p` cho các trường thời gian/kích thước và xử lý giá trị biên (Phase 02). | 07/11/2026 | **Thanh (Lead) & Cẩm**<br>(Thanh: Đề cương & Kế hoạch<br>Cẩm: Pipeline 15 đặc trưng) | **100%**<br>(Hoàn thành) | **Đạt** |
| **4** | 11/11/2026 - 17/11/2026 | - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) rút gọn 7,602 tham số, đầu vào 13 đặc trưng.<br>- Huấn luyện trên 2,000 mẫu CIC-IDS2017 với cross-validation 5-fold (Phase 03).<br>- Đánh giá hiệu năng phân loại: Đạt Accuracy 98.50%, PortScan Recall 99.00%, F1-score 0.9851 trên 400 mẫu holdout độc lập.<br>- Xuất file trọng số `models/edgeguard_fp32.onnx` (31.66 KB, 7,602 tham số) và kiểm thử suy luận đơn luồng CPU `tests/test_inference.py`, toàn suite đạt 52/52 passed. | 14/11/2026 | **Cẩm (Lead) & Thanh**<br>(Cẩm: Huấn luyện 1D-CNN<br>Thanh: Kiểm thử nạp ONNX) | **100%**<br>(Hoàn thành sớm Phase 03) | **Đạt** |
| **5** | 18/11/2026 - 24/11/2026 | - Thực hiện tối ưu hóa mô hình bằng kỹ thuật lượng tử hóa động số nguyên INT8 sau huấn luyện (`QUInt8`) (Phase 04).<br>- Nén trọng số từ 30,408 B xuống 7,868 B (giảm 3.86x), tệp ONNX còn 15.61 KB (-50.69%).<br>- Kiểm định suy giảm độ chính xác: F1-score giảm ~0.02 điểm % trên 108,611 luồng mở rộng, sửa kẹp sàn âm `NEGATIVE_FLOOR = -1.0`.<br>- Tích hợp sớm `InferenceEngine` và Desktop Tray UI (`v1.0.0-beta`), toàn suite đạt 156 tests. | 21/11/2026<br>(ký: 28/11/2026) | **Cẩm (Lead) & Thanh**<br>(Cẩm: Lượng tử hóa INT8<br>Thanh: Engine & Tray UI) | **100%**<br>(Hoàn thành) | **Chờ duyệt** |
| **6** | 25/11/2026 - 01/12/2026 | - Sửa thời điểm phân loại luồng khi kết thúc (`FIN`/`RST`) và lọc lưu lượng outbound, triệt tiêu cảnh báo nhầm (`0/35`).<br>- Đánh giá mở rộng 108,611 luồng kèm Wilson CI 95% và McNemar; đo benchmark 1,000 runs và Notebook 05.<br>- Đo Live CPU ứng dụng (`2.35%` một lõi / `0.20%` toàn máy) và thí nghiệm tăng cường RTT 5 seed.<br>- Hoàn thiện hạ tầng quay demo, bản `v1.0.0-rc1` và chốt Phase 08 với 253 tests (`verify_final.py` 7/7 tầng). | 28/11/2026<br>(ký: 01/12/2026) | **Thanh (Lead) & Cẩm**<br>(Thanh: Sniffer, Demo & RC1<br>Cẩm: E2E Flow, Wilson & CPU) | **100%**<br>(Hoàn thành) | **Chờ duyệt** |
| **7** | 02/12/2026 - 08/12/2026 | - Kiểm thử `nmap` thật qua Wi-Fi (137 luồng, 24/24 cổng, 10 cảnh báo) + chặn IP tường lửa thật; sửa `--interface` và giữ nút chặn 30s (PR #44, #47).<br>- Đo mức xả pin 4 lượt x 44 phút trên máy 1 (`+94.2` đến `+387.6` mW) (PR #46).<br>- Hoàn thành bộ Slide 18 trang (`CE340_Slide_bao_cao.pptx`), kịch bản 10 phút và Video demo 2:01.<br>- Hoàn thiện Báo cáo đồ án 5 chương (`docs/CE340_Bao_cao_do_an.docx`, PR #53) và báo cáo Tuần 7 kèm ảnh/bảng Tuần 1 - 7 (PR #54, #55); bộ test đạt 279 mục.<br>- Ghi nhận trung thực giới hạn Live CPU 1 lõi `2.35%` (< 1.5%) trên Máy 1 (Máy 2 đạt `0.97%`/`1.56%`) trong Mục 4.3.2 & 5.1; đã hoàn tất đóng gói & nộp Google Drive. | 05/12/2026<br>(hạn tuần sau: 12/12; ký: 10/12/2026) | **Thanh & Cẩm**<br>(Thanh: Real nmap, UI fix & Slides<br>Cẩm: Pin, Báo cáo & Tuần 7) | **100%**<br>(Hoàn thành, đã gộp PR #53 - #55) | **Hoàn thành** |
| **Nghiệm thu** | 08/12/2026 - 16/12/2026 | - Đã hoàn thành báo cáo Đợt 1 ngày 09/12/2026 trước lớp và ghi nhận góp ý Buổi 7 để chỉnh báo cáo Word.<br>- Đã hợp nhất PR #53, #55; đã xuất PDF Báo cáo & Slide, đóng gói & nộp trọn bộ hồ sơ kèm `25730067_25730013.zip` lên Google Drive Nhóm 6. | 08/12 - 12/12/2026 | **Thanh & Cẩm**<br>(Cả nhóm tham gia thuyết trình<br>và bảo vệ đề tài) | **100%**<br>(Đã bảo vệ Đợt 1 & nộp trọn bộ Drive) | **Hoàn thành** |

---

## 3. MA TRẬN PHÂN CÔNG TRÁCH NHIỆM CHI TIẾT (50% - 50% RESPONSIBILITY MATRIX)

Nhóm áp dụng nguyên tắc phối hợp cặp linh hoạt (Flexible Cross-Functional Pairing), trong đó mỗi thành viên giữ vai trò chủ trì (Lead) cho phân hệ thế mạnh và phản biện / hỗ trợ chéo (Cross-Review) cho phân hệ của thành viên còn lại:

```
[ Phân Hệ Kỹ Thuật Hệ Thống & Bắt Gói ] ◄── Phối Hợp Chéo ──► [ Phân Hệ Trí Tuệ Nhân Tạo & Lượng Tử Hóa ]
- Trưởng nhóm: Đặng Chí Thanh (25730067)                     - Thành viên: Bùi Thị Mỷ Cẩm (25730013)
- Phụ trách: Socket Sniffer, Buffer, UI, CI                  - Phụ trách: Dataset, Feature Engineering, ONNX INT8
```

### 3.1. Phân công theo phân hệ chuyên môn

| Phân hệ chuyên môn | Trách nhiệm chính (Lead) | Trách nhiệm phối hợp & Phản biện | Hạng mục công việc cụ thể |
| :--- | :--- | :--- | :--- |
| **Kiến trúc & Hạ tầng** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Thiết lập cấu trúc Clean Architecture, Git Submodule, CI Workflows, tool kiểm định `verify_final.py`. |
| **Thu thập & Tiền xử lý** | **Bùi Thị Mỷ Cẩm** | Đặng Chí Thanh | Trích lọc 2,000 mẫu CIC-IDS2017, thiết kế pipeline trích xuất 15 đặc trưng luồng mạng, chuẩn hóa log1p. |
| **Mô hình hóa & Lượng tử hóa** | **Bùi Thị Mỷ Cẩm** | Đặng Chí Thanh | Thiết kế mạng 1D-CNN, huấn luyện FP32, lượng tử hóa động Dynamic INT8 trên ONNX Runtime CPU. |
| **Thu nhận luồng & Thời gian thực** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Xây dựng Scapy Raw Socket Sniffer, thiết kế Ring Buffer gom luồng 5-tuple, tối ưu thời gian timeout luồng. |
| **Giao diện người dùng Desktop** | **Đặng Chí Thanh** | Bùi Thị Mỷ Cẩm | Thiết kế ứng dụng khay hệ thống Desktop System Tray, icon đổi màu cảnh báo tức thời, popup thông báo. |
| **Đo đạc & Thực nghiệm đối chứng** | **Thanh & Cẩm** | Cả hai cùng thực hiện | Chạy kịch bản quét cổng nmap, đo đạc ma trận 4 chỉ số (Latency, RAM, CPU, Throughput), viết báo cáo benchmark. |
| **Hồ sơ học thuật & Đóng gói** | **Thanh & Cẩm** | Cả hai cùng thực hiện | Soạn thảo Báo cáo đồ án Word (30 - 70 trang), Slide 16:9, Video demo 5 phút và script đóng gói ZIP. |

---

## 4. CÁC MỐC NGHIỆM THU QUAN TRỌNG (KEY MILESTONES & GATES)

| Mốc nghiệm thu (Milestone) | Mốc thời gian | Tiêu chí nghiệm thu định lượng (Acceptance Gate) | Trạng thái hiện tại |
| :--- | :---: | :--- | :---: |
| **M1: Đăng ký đề tài & Khảo sát** | 28/10/2026 | - Hoàn tất tóm tắt 100 từ trên Moodle.<br>- Repository Git Submodule sẵn sàng, 9/9 test cases passed. | **ĐÃ ĐẠT** ✅ |
| **M2: Tiền xử lý & Dataset 2,000 mẫu** | 04/11/2026 | - 2,000 mẫu cân bằng PortScan/Benign (1,000/1,000).<br>- Tệp dữ liệu `features_15_dim.csv` không chứa NaN/Inf. | **ĐÃ ĐẠT** ✅ |
| **M3: Đề cương chi tiết & Kế hoạch tuần** | 07/11/2026 | - Đề cương chi tiết 7 mục chuẩn UIT đầy đủ tài liệu tham khảo.<br>- Kế hoạch 7 tuần chi tiết đồng bộ với template Excel. | **ĐÃ ĐẠT** ✅ |
| **M4: Mô hình cơ sở Baseline FP32** | 17/11/2026 | - Mô hình 1D-CNN đạt Accuracy 98.50%, PortScan Recall 99.00%, F1 0.9851 trên 400 mẫu holdout.<br>- Xuất ONNX FP32 31.66 KB (7,602 tham số, 13 đặc trưng) hợp lệ, bộ kiểm thử tự động đạt 52/52 passed. | **ĐÃ ĐẠT** ✅ (14/11/2026) |
| **M5: Lượng tử hóa tối ưu INT8 ONNX** | 24/11/2026 | - Nén trọng số từ 30,408 B xuống 7,868 B (3.86x), tệp ONNX 15.61 KB.<br>- F1 mở rộng giảm 0.02 điểm % (< 1.0%). | **ĐÃ ĐẠT** ✅ (18/11/2026) |
| **M6: Bắt gói tin & Khay hệ thống Desktop** | 01/12/2026 | - Module Scapy bắt gói ổn định, Ring Buffer gom luồng, phân loại khi kết thúc (`FIN`/`RST`).<br>- Ứng dụng Desktop hiển thị icon cảnh báo và chặn IP tức thời. | **ĐÃ ĐẠT** ✅ (19/11 - 01/12/2026) |
| **M7: Benchmark thực nghiệm, Báo cáo Word & Gói nộp bài** | 08/12/2026 | - Latency 20.4 - 51.8 µs (< 2.0ms), RAM lõi 5.6 - 6.5 MB (≤ 10MB); Live CPU Máy 1 2.35% một lõi (0.20% toàn máy, ghi nhận trung thực trong Mục 4.3.2 & 5.1; Máy 2 đạt 0.97% FP32 / 1.56% INT8).<br>- Hoàn tất Slide 18 trang, Video demo 2:01, Tuần 1 - 7 (PR #54 - #55) và Báo cáo đồ án Word/PDF (PR #53). | **ĐÃ ĐẠT** ✅ (12/12/2026) |
| **M8: Báo cáo trực tiếp trên lớp & Nghiệm thu môn học** | 09/12 - 12/12/2026 | - Đã báo cáo Đợt 1 ngày 09/12/2026 trước ThS. Phan Đình Duy.<br>- Đã nộp đầy đủ trọn bộ hồ sơ Word/PDF, PPTX/PDF, MP4, Excel, Tuần 1 - 7 và source `25730067_25730013.zip` lên Google Drive Nhóm 6. | **ĐÃ ĐẠT** ✅ (12/12/2026) |

---

## 5. NGUYÊN TẮC CẬP NHẬT TIẾN ĐỘ & QUẢN TRỊ TÀI LIỆU

1. **Chu kỳ cập nhật định kỳ:**
   - Cột `SV tự đánh giá` được Nhóm cập nhật trực tiếp vào tối thứ Bảy hàng tuần sau khi thực hiện kiểm định thực nghiệm và hoàn thành mục tiêu tuần.
   - Báo cáo tiến độ tuần được xuất theo biểu mẫu chuẩn Báo cáo tuần của môn học và tải lên Google Drive Nhóm 6.
2. **Quy trình kiểm soát thay đổi (Change Management):**
   - Mọi điều chỉnh về thời gian, nội dung công việc hay phân công nhân lực bắt buộc phải được thảo luận, thống nhất giữa 2 thành viên và cập nhật qua Pull Request trên nhánh `feat/*` với mã kiểm toán đầy đủ.
   - Không tự ý sửa đổi mốc nghiệm thu trọng tâm (Milestones) mà không có sự đồng ý của Giảng viên hướng dẫn ThS. Phan Đình Duy.
3. **Đồng bộ hóa sang tệp Excel:**
   - Tệp Markdown này (`docs/academic/2-ke-hoach-thuc-hien.md`) là **Nguồn chân lý duy nhất (SSOT)** của toàn bộ kế hoạch dự án.
   - Trước mỗi đợt nộp báo cáo định kỳ cho Giảng viên, dữ liệu từ bảng Markdown này được xuất và đồng bộ hóa sang tệp bảng tính `docs/templates/2_ke_hoach_thuc_hien.xlsx` để phục vụ công tác theo dõi và đánh giá chính thức.
