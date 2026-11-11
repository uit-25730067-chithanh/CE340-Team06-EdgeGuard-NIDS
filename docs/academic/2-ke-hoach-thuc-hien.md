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

> **Ghi chú trạng thái tiến độ hiện tại (Tính đến ngày 11/11/2026 - Kết thúc Tuần 3):**
> - **Tuần 1:** Đã hoàn thành 100% (Khảo sát bài toán, thống nhất đề tài, nộp tóm tắt 100 từ Moodle, thiết lập repo).
> - **Tuần 2:** Đã hoàn thành 100% (Khảo sát tập dữ liệu CIC-IDS2017, trích xuất 2,000 mẫu cân bằng PortScan/Benign).
> - **Tuần 3:** Đã hoàn thành 100% (Hoàn thiện Đề cương chi tiết, Kế hoạch 7 tuần, triển khai pipeline 15 đặc trưng luồng và ablation study).
> - **Tuần 4:** Đã hoàn thành sớm 100% phần việc Phase 03 (Mô hình 1D-CNN Baseline FP32 `edgeguard_fp32.onnx` 35.66 KB đạt Accuracy 98.75%, PortScan Recall 99.50%, F1 0.9876 trên 400 mẫu holdout độc lập, hoàn thiện `tests/test_inference.py` 10/10 tests passed với độ trễ đơn luồng 0.0073 ms/flow và native ORT RSS delta ~6.33 MB < 10.0 MB, Phase 03 `passed` ✅); sẵn sàng chuyển sang Phase 04 (lượng tử hóa INT8).
> - **Tuần 5 đến Tuần 7:** Kế hoạch dự kiến triển khai theo lộ trình kỹ thuật đã phê duyệt (hoàn tất trước 08/12/2026).

| Tuần | Khoảng thời gian | Nội dung công việc chi tiết | Ngày báo cáo | Người phụ trách | Mức độ hoàn thành: SV tự đánh giá | Mức độ hoàn thành: GV đánh giá |
| :---: | :---: | :--- | :---: | :--- | :---: | :---: |
| **1** | 21/10/2026 - 27/10/2026 | - Khảo sát bài toán Edge AI On-Device, đánh giá ngân hàng 10 đề tài, chọn đề tài chính thức: EdgeGuard NIDS.<br>- Thiết lập môi trường phát triển Clean Architecture, cài đặt ONNX Runtime CPU, Scapy, pytest (Phase 00).<br>- Khởi tạo Git repository và cấu hình Git Submodule `CE340-Team06-EdgeGuard-NIDS`.<br>- Soạn thảo và nộp bản tóm tắt đề tài sơ lược 100 từ lên hệ thống Moodle. | 24/10/2026 | **Thanh & Cẩm**<br>(Thanh: Kiến trúc & Git<br>Cẩm: Tổng quan & Khảo sát) | **100%**<br>(Hoàn thành) | **Đạt** |
| **2** | 28/10/2026 - 03/11/2026 | - Thu thập tập dữ liệu quốc tế CIC-IDS2017 từ luồng tấn công PortScan thứ Sáu (`Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv`).<br>- Lọc và trích chọn 2,000 mẫu cân bằng (1,000 Benign, 1,000 PortScan) phục vụ huấn luyện mô hình biên (Phase 01).<br>- Kiểm toán chất lượng dữ liệu: 5/5 tiêu chí passed (shape (2000, 16), NaN = 0, Inf = 0, dung lượng 0.16 MB).<br>- Soạn thảo Data Dictionary và sổ tay phân tích dữ liệu EDA Notebook. | 31/10/2026 | **Cẩm (Lead) & Thanh**<br>(Cẩm: Xử lý tập mẫu<br>Thanh: Tool kiểm toán) | **100%**<br>(Hoàn thành) | **Đạt** |
| **3** | 04/11/2026 - 10/11/2026 | - Soạn thảo Đề cương chi tiết đồ án (7 mục chuẩn UIT) và Thuyết minh đề tài tại `docs/topic-proposal.md`.<br>- Xây dựng Bảng kế hoạch thực hiện 7 tuần chi tiết theo mẫu Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`.<br>- Thiết kế pipeline trích xuất 15 đặc trưng luồng mạng tối ưu cho thiết bị biên (Vector 15-D: Flow Duration, Tot Fwd/Bwd Pkts, Flow IAT, Flags...).<br>- Cài đặt hàm chuẩn hóa `log1p` cho các trường thời gian/kích thước và xử lý giá trị biên (Phase 02). | 07/11/2026 | **Thanh (Lead) & Cẩm**<br>(Thanh: Đề cương & Kế hoạch<br>Cẩm: Pipeline 15 đặc trưng) | **100%**<br>(Hoàn thành) | **Đạt** |
| **4** | 11/11/2026 - 17/11/2026 | - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) rút gọn phù hợp với bộ vi xử lý nhúng.<br>- Huấn luyện mô hình cơ sở Baseline FP32 trên tập dữ liệu CIC-IDS2017 với cross-validation (Phase 03).<br>- Đánh giá hiệu năng phân loại: Đạt Accuracy 98.75%, PortScan Recall 99.50%, F1-score 0.9876 trên 400 mẫu holdout độc lập.<br>- Xuất file trọng số `models/edgeguard_fp32.onnx` (35.66 KB, 8,626 tham số) và kiểm thử suy luận đơn luồng CPU `tests/test_inference.py` (10/10 passed, 0.0073 ms/flow; toàn suite 45/45 passed). | 14/11/2026 | **Cẩm (Lead) & Thanh**<br>(Cẩm: Huấn luyện 1D-CNN<br>Thanh: Kiểm thử nạp ONNX) | **100%**<br>(Hoàn thành sớm Phase 03) | **Hoàn thành (Chờ GV duyệt)** |
| **5** | 18/11/2026 - 24/11/2026 | - Thực hiện tối ưu hóa mô hình bằng kỹ thuật lượng tử hóa động số nguyên INT8 sau huấn luyện (Post-Training Dynamic Quantization, kiểu `QUInt8`) (Phase 04).<br>- Nén kích thước tệp trọng số từ 35.66 KB (FP32) sang định dạng INT8 ONNX (mục tiêu nén ~3-4x, dung lượng ~9 - 12 KB).<br>- Kiểm định suy giảm độ chính xác: Kiểm soát suy giảm Accuracy và F1-score dưới 1.0% so với bản gốc FP32.<br>- Xuất bản mô hình tối ưu `models/edgeguard_int8.onnx` và đo đạc bộ nhớ runtime khi nạp. | 21/11/2026 | **Cẩm (Lead) & Thanh**<br>(Cẩm: Lượng tử hóa INT8<br>Thanh: Đánh giá suy hao) | **0%**<br>(Kế hoạch dự kiến) | **Chờ duyệt** |
| **6** | 25/11/2026 - 01/12/2026 | - Xây dựng module bắt gói tin thời gian thực tại card mạng nội bộ bằng Scapy Raw Socket Sniffer (`src/capture/sniffer.py`) (Phase 05).<br>- Thiết lập cấu trúc Ring Buffer gom luồng 5-tuple (Src IP, Dst IP, Src Port, Dst Port, Protocol) kèm timeout 10 giây.<br>- Phát triển ứng dụng khay hệ thống Desktop System Tray UI (`src/ui/tray_app.py`) hiển thị icon trạng thái thời gian thực: 🟢 Xanh lá (Hệ thống an toàn) và 🔴 Đỏ (Cảnh báo quét cổng) (Phase 06).<br>- Kết nối sơ bộ E2E: Sniffer -> Ring Buffer -> Feature Extractor -> ONNX INT8 -> Tray UI; tích hợp chế độ Replay PCAP phục vụ kiểm thử không đặc quyền. | 28/11/2026 | **Thanh (Lead) & Cẩm**<br>(Thanh: Sniffer & Tray UI<br>Cẩm: Test luồng phân loại) | **0%**<br>(Kế hoạch dự kiến) | **Chờ duyệt** |
| **7** | 02/12/2026 - 08/12/2026 | - Tiến hành đo đạc ma trận benchmark thực nghiệm đối chứng 4 chỉ số cốt lõi bằng script `scripts/measure_latency.py` (Phase 07):<br>  1. Độ trễ suy luận (Mean Latency < 2.0 ms/flow trên CPU).<br>  2. Bộ nhớ RAM tiêu thụ (RAM usage ≤ 10.0 MB thường trực).<br>  3. Mức tải vi xử lý (CPU Utilization < 1.5% ở trạng thái nền).<br>  4. Băng thông thông lượng (Throughput ≥ 500 flows/sec).<br>- Thiết lập kịch bản tấn công thực nghiệm tại bàn: Sử dụng `nmap` quét cổng (`nmap -sS`, `nmap -sT`) để đo độ nhạy phát hiện thời gian thực.<br>- Xây dựng bộ kiểm thử tự động pytest và bộ kiểm định 7 tầng `verify_final.py` đảm bảo 100% test cases passed (Phase 08).<br>- Soạn thảo Báo cáo đồ án môn học Word (30 - 70 trang) chuẩn học thuật UIT (Phase 09), thiết kế bộ Slide PowerPoint 16:9 (Phase 10), thu âm và dựng Video Demo 2 - 5 phút.<br>- Chạy `build_submit_package.py` đóng gói bộ hồ sơ nghiệm thu chuẩn UIT `submit/25730067_25730013.zip` (< 50MB) (Phase 11).<br>- **Hạn chót hoàn tất đồ án và tải sản phẩm lên Google Drive Nhóm 6: Trước ngày 08/12/2026.** | 05/12/2026 | **Thanh & Cẩm**<br>(Thanh: Benchmark & Packaging<br>Cẩm: Báo cáo Word & Slide) | **0%**<br>(Kế hoạch dự kiến) | **Chờ duyệt** |
| **Nghiệm thu** | 08/12/2026 - 16/12/2026 | - Nộp toàn bộ báo cáo, mã nguồn và sản phẩm nghiệm thu lên Google Drive (Hạn chót: 08/12/2026).<br>- Báo cáo trực tiếp đồ án trước lớp theo lịch của GVHD: Đợt 1 (09/12/2026) và Đợt 2 (16/12/2026).<br>- Tiếp thu phản biện chuyên môn, bảo vệ kết quả thực nghiệm và hoàn tất nghiệm thu môn học. | 08/12 - 16/12/2026 | **Thanh & Cẩm**<br>(Cả nhóm tham gia thuyết trình<br>và bảo vệ đề tài) | **0%**<br>(Kế hoạch dự kiến) | **Chờ duyệt** |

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
| **M4: Mô hình cơ sở Baseline FP32** | 17/11/2026 | - Mô hình 1D-CNN đạt Accuracy 98.75%, PortScan Recall 99.50%, F1 0.9876 trên 400 mẫu holdout.<br>- Xuất ONNX FP32 35.66 KB hợp lệ, kiểm thử `tests/test_inference.py` đạt 10/10 passed. | **ĐÃ ĐẠT SỚM** ✅ (11/11/2026) |
| **M5: Lượng tử hóa tối ưu INT8 ONNX** | 24/11/2026 | - Nén mô hình xuống dưới 1.0 MB (giảm > 3x dung lượng).<br>- Suy giảm F1-score kiểm soát dưới 1.0% so với FP32. | Chờ thực hiện |
| **M6: Bắt gói tin & Khay hệ thống Desktop** | 01/12/2026 | - Module Scapy bắt gói ổn định, Ring Buffer gom luồng liên tục.<br>- Ứng dụng Desktop hiển thị icon cảnh báo tức thời khi có gói quét. | Chờ thực hiện |
| **M7: Benchmark thực nghiệm, Báo cáo Word & Gói nộp bài** | 08/12/2026 | - Đo đạc đủ 4 chỉ số định lượng: Latency < 2.0ms, RAM ≤ 10MB, CPU < 1.5%.<br>- Hoàn thành toàn văn Báo cáo Word 30 - 70 trang chuẩn UIT, Slide 16:9, Video demo 5 phút và gói ZIP `submit/25730067_25730013.zip` nộp Drive trước 08/12/2026. | Chờ thực hiện |
| **M8: Báo cáo trực tiếp trên lớp & Nghiệm thu môn học** | 09/12 - 16/12/2026 | - Báo cáo trực tiếp trước lớp (ngày 09/12 và 16/12) đạt yêu cầu của ThS. Phan Đình Duy.<br>- Hoàn tất hiệu chỉnh phản biện và nghiệm thu chính thức môn học vào ngày 16/12/2026. | Chờ thực hiện |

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
