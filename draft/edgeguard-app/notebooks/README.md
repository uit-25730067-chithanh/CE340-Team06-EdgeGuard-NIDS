# Jupyter Notebooks Thực Nghiệm (EdgeGuard NIDS)

Thư mục lưu trữ các notebook phân tích khám phá dữ liệu (Exploratory Data Analysis - EDA), kỹ nghệ đặc trưng và nguyên mẫu mô hình học sâu On-Device.

---

## 📂 Danh Sách Notebooks Dự Kiến (Triển khai theo từng Phase)

Các notebook sẽ được tạo và thực hiện tuần tự theo từng giai đoạn của đồ án:

1. `01_eda_cicids2017_flow_analysis.ipynb`: Khảo sát phân bố lưu lượng mạng CIC-IDS2017 (Friday PortScan), kiểm tra tính cân bằng nhãn Benign/PortScan, và lọc sạch các mẫu bất thường (NaN/Inf) - *Đã hoàn thành ở Phase 01 (đã thực thi, có output)*.
2. `02_feature_selection_ablation_80_vs_15.ipynb`: Nghiên cứu đối chứng triệt tiêu đặc trưng (Ablation Study) giữa 80 đặc trưng gốc và 15 đặc trưng tối ưu biên, chuẩn hóa On-Device log1p - *Triển khai tại Phase 02*.
3. `03_model_training_1dcnn.ipynb`: Huấn luyện mô hình nơ-ron tích chập 1 chiều (1D-CNN) và MLP cơ sở định dạng FP32 - *Triển khai tại Phase 03*.
4. `04_post_training_quantization_int8.ipynb`: Phân tích lượng tử hóa sau huấn luyện (PTQ) INT8: kích thước và toán tử của 3 phương án, sai số lượng tử hóa trọng số theo từng tầng, độ chính xác trên holdout và 108,611 luồng CIC chưa dùng, độ phụ thuộc batch của bản dynamic, ảnh hưởng của việc lượng tử hóa Softmax, độ trễ đo xen kẽ. Gọi lại các hàm của `scripts/int8_dataset.py`, `int8_runtime.py`, `int8_evaluation.py`, không ghi đè mô hình - *Đã hoàn thành ở Phase 04 (đã thực thi, có output)*.
5. `05_latency_memory_benchmark.ipynb`: Đo đạc độ trễ suy luận chi tiết (trung bình, P50, P95, P99, 5 đợt đo xen kẽ) và bộ nhớ RSS tăng thêm khi nạp mô hình, kèm độ chính xác trên 108,611 luồng chưa dùng với khoảng tin cậy Wilson 95% (đọc từ `reports/phase07_extended_evaluation.json`). Không ghi đè số đo benchmark của Phase 07; lưu riêng `reports/phase07_latency_memory.json` và biểu đồ 300 DPI `reports/figures/phase07_*.png` - *Đã hoàn thành ở Phase 07 (đã thực thi, có output)*.
