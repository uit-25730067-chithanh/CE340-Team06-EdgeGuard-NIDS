# Báo Cáo Thực Nghiệm & Biểu Đồ Đánh Giá (EdgeGuard NIDS)

Thư mục lưu trữ các số liệu đo đạc khách quan, biểu đồ trực quan hóa, ma trận nhầm lẫn (Confusion Matrix) và kết quả nghiên cứu loại trừ thành phần (Ablation Study) phục vụ báo cáo nghiệm thu đồ án CE340.

---

## 🧮 Lượng Tử Hóa INT8 (Phase 04)

- `phase04_int8_quantization.json`: sinh bởi `scripts/quantize_int8.py`. Chứa số đo của FP32 và 3 phương án lượng tử hóa (dynamic `QUInt8`, static QOperator, static QDQ) trên holdout 400 mẫu và 108,611 luồng CIC-IDS2017 chưa dùng, độ phụ thuộc batch, độ trễ đo xen kẽ, các tiêu chí nghiệm thu, sha256 mô hình và lý do chọn dynamic `QUInt8`.

---

## 📊 Bảng Chỉ Số Thực Nghiệm (Đo đạc tại Phase 07)

- `empirical_benchmark_metrics.json`: Ma trận số liệu đo đạc phân vị nanosecond, thông lượng FPS, RAM delta và stress profiling 10,000 pkts/s chuẩn RFC 8259.
- `phase07_extended_evaluation.json`: Khoảng tin cậy Wilson 95% trên 108,611 luồng mạng mở rộng và đối sánh baseline (Decision Tree d=3 vs 1D-CNN).
- `empirical_benchmark_report.md`: Báo cáo đối chứng hiệu năng toàn diện tích hợp đóng góp của Đặng Chí Thanh & Bùi Thị Mỷ Cẩm.
- `figures/benchmark_latency_percentiles.png`: Biểu đồ phân vị độ trễ FP32 vs INT8 chuẩn 300 DPI.
- `figures/benchmark_throughput_comparison.png`: Biểu đồ thông lượng xử lý Raw Inference vs Full Pipeline chuẩn 300 DPI.
