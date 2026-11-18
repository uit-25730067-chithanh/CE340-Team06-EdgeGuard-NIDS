# Báo Cáo Thực Nghiệm & Biểu Đồ Đánh Giá (EdgeGuard NIDS)

Thư mục lưu trữ các số liệu đo đạc khách quan, biểu đồ trực quan hóa, ma trận nhầm lẫn (Confusion Matrix) và kết quả nghiên cứu loại trừ thành phần (Ablation Study) phục vụ báo cáo nghiệm thu đồ án CE340.

---

## 🧮 Lượng Tử Hóa INT8 (Phase 04)

- `phase04_int8_quantization.json`: sinh bởi `scripts/quantize_int8.py`. Chứa số đo của FP32 và 3 phương án lượng tử hóa (dynamic `QUInt8`, static QOperator, static QDQ) trên holdout 400 mẫu và 108,611 luồng CIC-IDS2017 chưa dùng, độ phụ thuộc batch, độ trễ đo xen kẽ, các tiêu chí nghiệm thu, sha256 mô hình và lý do chọn dynamic `QUInt8`.

---

## 📊 Bảng Chỉ Số Thực Nghiệm (Đo đạc tại Phase 07)

Các số liệu thực nghiệm sẽ được sinh tự động thông qua script đo đạc và lưu trữ tại đây:

1. **Hiệu năng phát hiện xâm nhập:**
   - Accuracy, Precision, Recall và Macro F1-score trên tập kiểm thử độc lập (Benign vs PortScan).
   - Ma trận nhầm lẫn (`figures/confusion_matrix_15_features.png`).
2. **Thời gian trích xuất đặc trưng (Feature Extraction Latency):**
   - So sánh thời gian trích xuất giữa bộ 80 đặc trưng gốc và 15 đặc trưng tối ưu biên (`figures/feature_extraction_latency_comparison.png`).
3. **Độ trễ suy luận biên (On-Device Inference Latency):**
   - Thời gian suy luận trung bình (Mean Latency), trung vị (Median), và phân vị 95 (P95 Latency) đo bằng microseconds/milliseconds trên CPU máy trạm.
4. **Tối ưu hóa mô hình & Tiết kiệm tài nguyên:**
   - So sánh kích thước mô hình (KB) giữa Baseline FP32 và Quantized INT8 ONNX.
   - Mức tiêu thụ bộ nhớ RAM (MB) khi thường trú trên khay hệ thống.
