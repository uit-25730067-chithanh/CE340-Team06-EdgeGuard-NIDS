# Jupyter Notebooks Thực Nghiệm (EdgeGuard NIDS)

Thư mục lưu trữ các notebook phân tích khám phá dữ liệu (Exploratory Data Analysis - EDA), kỹ nghệ đặc trưng và nguyên mẫu mô hình học sâu On-Device.

---

## 📂 Danh Sách Notebooks Dự Kiến (Triển khai theo từng Phase)

Các notebook sẽ được tạo và thực hiện tuần tự theo từng giai đoạn của đồ án:

1. `01_eda_cicids2017_flow_analysis.ipynb`: Khảo sát phân bố lưu lượng mạng CIC-IDS2017 (Friday PortScan), kiểm tra tính cân bằng nhãn Benign/PortScan, và lọc sạch các mẫu bất thường (NaN/Inf) - *Đã hoàn thành ở Phase 01 (đã thực thi, có output)*.
2. `02_feature_selection_ablation_80_vs_15.ipynb`: Nghiên cứu đối chứng triệt tiêu đặc trưng (Ablation Study) giữa 80 đặc trưng gốc và 15 đặc trưng tối ưu biên, chuẩn hóa On-Device log1p - *Triển khai tại Phase 02*.
3. `03_model_training_1dcnn.ipynb`: Huấn luyện mô hình nơ-ron tích chập 1 chiều (1D-CNN) và MLP cơ sở định dạng FP32 - *Triển khai tại Phase 03*.
4. `04_post_training_quantization_int8.ipynb`: Thực nghiệm lượng tử hóa sau huấn luyện (Post-Training Quantization - PTQ) INT8 tối ưu hóa cho vi xử lý CPU máy trạm - *Triển khai tại Phase 04*.
5. `05_latency_memory_benchmark.ipynb`: Đo đạc độ trễ suy luận chi tiết (P50, P95, Mean Latency), tốc độ xử lý FPS và mức tiêu thụ bộ nhớ RAM thực tế - *Triển khai tại Phase 07*.
