# Jupyter Notebooks Thực Nghiệm (EdgeGuard NIDS)

Thư mục lưu trữ các notebook phân tích khám phá dữ liệu (Exploratory Data Analysis - EDA), kỹ nghệ đặc trưng và nguyên mẫu mô hình học sâu On-Device.

---

## 📂 Danh Sách Notebooks Dự Kiến (Triển khai theo từng Phase)

Các notebook sẽ được tạo và thực hiện tuần tự theo từng giai đoạn của đồ án:

1. `01_eda_cicids2017_flow_analysis.ipynb`: Khảo sát phân bố lưu lượng mạng CIC-IDS2017 (Friday PortScan), kiểm tra tính cân bằng nhãn Benign/PortScan, và lọc sạch các mẫu bất thường (NaN/Inf) - *Đã hoàn thành ở Phase 01 (đã thực thi, có output)*.
2. `02_feature_selection_ablation_80_vs_15.ipynb`: Trình bày và kiểm chứng ablation chọn lọc đặc trưng của Phase 02 (`scripts/run_feature_ablation.py`): đọc bảng kiểm định chéo 5 fold của 78 và 15 đặc trưng, tính lại các cấu hình 15 chiều từ `data/processed/features_15_dim.csv` và so với bảng đã lưu, kiểm tra cờ TCP của CIC-IDS2017, tính chi phí phần cứng của 1D-CNN (tham số, phép nhân cộng, dung lượng trọng số) theo số đặc trưng đầu vào. Lưu hình `reports/figures/phase02_*.png` - *Đã hoàn thành (đã thực thi, có output); Phase 02 thực hiện bằng script, notebook bổ sung ngày 01/12/2026*.
3. `03_model_training_1dcnn.ipynb`: Huấn luyện lại 1D-CNN FP32 trong bộ nhớ bằng các hàm của `scripts/train_baseline_fp32.py` và đối chiếu với `models/edgeguard_fp32.onnx` đang triển khai; bảng tham số, phép nhân cộng và bộ nhớ trung gian từng lớp; so sánh đồ thị ONNX FP32 và INT8; đường loss và ma trận nhầm lẫn holdout ở argmax và ngưỡng 0.70. Không ghi file mô hình; lưu hình `reports/figures/phase03_*.png` - *Đã hoàn thành (đã thực thi, có output); Phase 03 thực hiện bằng script, notebook bổ sung ngày 01/12/2026*.
4. `04_post_training_quantization_int8.ipynb`: Phân tích lượng tử hóa sau huấn luyện (PTQ) INT8: kích thước và toán tử của 3 phương án, sai số lượng tử hóa trọng số theo từng tầng, độ chính xác trên holdout và 108,611 luồng CIC chưa dùng, độ phụ thuộc batch của bản dynamic, ảnh hưởng của việc lượng tử hóa Softmax, độ trễ đo xen kẽ. Gọi lại các hàm của `scripts/int8_dataset.py`, `int8_runtime.py`, `int8_evaluation.py`, không ghi đè mô hình - *Đã hoàn thành ở Phase 04 (đã thực thi, có output)*.
5. `05_latency_memory_benchmark.ipynb`: Đo đạc độ trễ suy luận chi tiết (trung bình, P50, P95, P99, 5 đợt đo xen kẽ) và bộ nhớ RSS tăng thêm khi nạp mô hình, kèm độ chính xác trên 108,611 luồng chưa dùng với khoảng tin cậy Wilson 95% (đọc từ `reports/phase07_extended_evaluation.json`). Không ghi đè số đo benchmark của Phase 07; lưu riêng `reports/phase07_latency_memory.json` và biểu đồ 300 DPI `reports/figures/phase07_*.png` - *Đã hoàn thành ở Phase 07 (đã thực thi, có output)*.
