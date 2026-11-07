# KẾ HOẠCH THỰC HIỆN ĐỒ ÁN MÔN HỌC CE340

**HỌC PHẦN:** TRÍ TUỆ NHÂN TẠO CHO HỆ THỐNG NHÚNG (CE340 / CE340.G12.LT.TTNT)  
**GIẢNG VIÊN HƯỚNG DẪN:** ThS. Phan Đình Duy  
**ĐỀ TÀI:** EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)  
**SINH VIÊN THỰC HIỆN:**  
1. **Đặng Chí Thanh** - MSSV: `25730067`  
2. **Bùi Thị Mỷ Cẩm** - MSSV: `25730013`  

---

## 1. QUY MÔ & PHÂN BỔ THỜI GIAN

* **Thời gian thực hiện chính thức:** 10 tuần (Từ ngày 21/10/2026 đến ngày 29/12/2026).
* **Thời gian dự phòng cải tiến & nghiệm thu:** 2 tuần (Sau tuần 10).
* **Chu kỳ báo cáo tiến độ:** Báo cáo định kỳ trước 23:59 thứ Bảy hàng tuần lên thư mục Google Drive Nhóm 6.
* **Cơ chế đánh giá:** Tự đánh giá mức độ hoàn thành của Sinh viên kết hợp Nhận xét định kỳ của Giảng viên.

---

## 2. BẢNG TIẾN ĐỘ THỰC HIỆN CHI TIẾT THEO TUẦN

| Tuần | Khoảng thời gian | Nội dung công việc chi tiết | Người phụ trách | Sản phẩm đầu ra dự kiến | SV tự đánh giá | GV đánh giá |
| :---: | :---: | :--- | :--- | :--- | :---: | :---: |
| **1** | 21/10 - 27/10 | Tìm hiểu tổng quan đề tài, khảo sát bài toán Edge AI, lập Đề cương chi tiết và thiết lập Git Submodule | Thanh & Cẩm | Bản Đề cương chi tiết, Repo Git chuẩn hóa | 100% | Đạt |
| **2** | 28/10 - 03/11 | Khảo sát tập dữ liệu CIC-IDS2017, lọc và trích chọn 2,000 mẫu cân bằng (1,000 Benign, 1,000 PortScan) | Cẩm | Tập dữ liệu `features_15_dim.csv`, EDA Notebook | 100% | Đạt |
| **3** | 04/11 - 10/11 | Thiết kế đường ống tiền xử lý 15 đặc trưng luồng mạng, chuẩn hóa log1p và xử lý giá trị biên | Thanh & Cẩm | Module `src/features.py`, Pipeline trích xuất đặc trưng | 100% | Đạt |
| **4** | 11/11 - 17/11 | Huấn luyện mô hình cơ sở 1D-CNN Baseline (FP32), đánh giá độ chính xác phân loại | Cẩm | File trọng số `edgeguard_fp32.onnx`, báo cáo huấn luyện | Kế hoạch | Chờ duyệt |
| **5** | 18/11 - 24/11 | Tối ưu hóa mô hình bằng lượng tử hóa số nguyên Dynamic INT8, kiểm soát suy giảm F1 < 1% | Cẩm & Thanh | File mô hình `edgeguard_int8.onnx` (≤ 100 KB) | Kế hoạch | Chờ duyệt |
| **6** | 25/11 - 01/12 | Phát triển module bắt gói tin thời gian thực Scapy Socket Sniffer và Ring Buffer quản lý luồng | Thanh | Module `src/capture.py`, luồng bắt gói ổn định | Kế hoạch | Chờ duyệt |
| **7** | 02/12 - 08/12 | Xây dựng giao diện khay hệ thống Desktop System Tray UI, kết nối bộ suy luận thời gian thực | Thanh | Ứng dụng Desktop hoàn chỉnh, icon đổi màu tự động | Kế hoạch | Chờ duyệt |
| **8** | 09/12 - 15/12 | Đo đạc ma trận thực nghiệm 4 chỉ số (Latency, RAM, CPU, Throughput) với kịch bản quét nmap tại bàn | Thanh & Cẩm | Bảng số liệu benchmark đối chứng, bộ pytest 9/9 | Kế hoạch | Chờ duyệt |
| **9** | 16/12 - 22/12 | Soạn thảo Báo cáo đồ án toàn văn 30 - 70 trang chuẩn UIT, thiết kế bộ Slide PowerPoint 16:9 | Thanh & Cẩm | Bản thảo Báo cáo Word/PDF và Slide bảo vệ 10 phút | Kế hoạch | Chờ duyệt |
| **10** | 23/12 - 29/12 | Quay video demo 2 - 5 phút, kiểm toán 7 tầng và đóng gói gói nộp bài chuẩn UIT | Cả nhóm | Video demo, file nén `25730067_25730013.zip` | Kế hoạch | Chờ duyệt |

---

## 3. NGUYÊN TẮC CẬP NHẬT TIẾN ĐỘ

1. Cột `SV tự đánh giá` được nhóm cập nhật định kỳ vào cuối mỗi tuần sau khi hoàn thành các mục kiểm định thực nghiệm.
2. Mọi thay đổi về thời gian hoặc phân công công việc phải được thảo luận, thống nhất và ghi nhận lại trong tệp này thông qua Pull Request trước khi xuất bản sang tệp Excel `docs/templates/2_ke_hoach_thuc_hien.xlsx`.
