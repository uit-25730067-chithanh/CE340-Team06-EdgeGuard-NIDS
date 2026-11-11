---
phase: "03"
title: "Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32)"
status: in-progress
priority: P0
effort: "5h"
sprint: "Sprint 2 (12/11/2026 - 18/11/2026 | Tuần 4)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["02"]
---

# Phase 03: Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32)

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 02: Kỹ Nghệ Đặc Trưng Luồng Mạng & Chuẩn Hóa Log1p](./phase-02-feature-engineering-and-pipeline.md)  
> **Phase tiếp theo:** [Phase 04: Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)](./phase-04-int8-quantization-and-onnx-export.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 03 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) tinh gọn dành cho thiết bị biên: `Conv1D(1, 16) -> ReLU -> MaxPool -> Conv1D(16, 32) -> Flatten -> Dense(32) -> Dense(2)`.<br>- Huấn luyện mô hình trên tập dữ liệu đã chuẩn hóa log1p với hàm mất mát `CrossEntropyLoss` và bộ tối ưu hóa `Adam`.<br>- Đánh giá hiệu năng phân loại trên tập kiểm thử độc lập (Test Set 20%): Accuracy, Precision, Recall, Confusion Matrix. | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Xuất mô hình đã hội tụ từ định dạng framework sang chuẩn mở `ONNX` (Open Neural Network Exchange) với tên tệp `models/edgeguard_fp32.onnx`.<br>- Kiểm tra cấu trúc đồ thị tính toán (Computation Graph) và cố định kích thước tensor đầu vào `[1, 15]`.<br>- Tích hợp mô hình FP32 vào engine suy luận cơ sở để làm mốc đối chứng (Baseline) cho giai đoạn nén lượng tử hóa INT8. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Tại sao lựa chọn 1D-CNN cho phát hiện xâm nhập mạng biên?
Thay vì sử dụng các mạng nơ-ron dày đặc (MLP thuần) dễ bị bùng nổ tham số khi tăng chiều dữ liệu, kiến trúc **1D-CNN** khai thác hiệu quả tính tương quan cục bộ giữa các trường đặc trưng luồng mạng (ví dụ: tương quan giữa cờ TCP và kích thước gói tin), đồng thời chia sẻ trọng số (Weight Sharing) giúp:
- Giảm số lượng tham số học được xuống mức tối ưu cho thiết bị biên (8.626 tham số, dung lượng tệp 35.66 KB < 1.0 MB).
- Tiết kiệm chu kỳ tính toán của vi xử lý CPU máy tính.
- Tạo nền tảng hoàn hảo cho bước lượng tử hóa INT8 tiếp theo.

### 2.2. Mục tiêu kỹ thuật
- Độ chính xác kiểm thử trên tập test: **Accuracy ≥ 98.0%**.
- Kích thước tệp mô hình FP32 cơ sở: **< 500 KB** (thực tế đạt **35.66 KB**, 8.626 tham số).
- Xuất thành công đồ thị ONNX chuẩn, tương thích hoàn toàn với runtime CPU `onnxruntime`.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── models/
│   ├── edgeguard_fp32.onnx             # Trọng số mô hình cơ sở định dạng FP32
│   └── README.md                       # Đặc tả kiến trúc các lớp mạng
├── notebooks/
│   └── 03_model_training_1dcnn.ipynb   # Quá trình huấn luyện & biểu đồ loss/acc
├── reports/
│   └── figures/
│       └── confusion_matrix_15_features.png # Ma trận nhầm lẫn phân loại
└── tests/
    └── test_inference.py               # Unit test nạp và suy luận mô hình
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Huấn Luyện & Xuất Mô Hình ONNX FP32
Quá trình huấn luyện được thực thi thông qua Jupyter Notebook hoặc script Python:
```bash
cd draft/edgeguard-app
python3 -c "
import onnx
model = onnx.load('models/edgeguard_fp32.onnx')
onnx.checker.check_model(model)
print('ONNX FP32 Model IR Version:', model.ir_version)
print('[SUCCESS] Mô hình FP32 hợp lệ theo chuẩn ONNX!')
"
```

### Bước 2: Thử Nghiệm Suy Luận Đầu Vào Tensor `[1, 15]`
```bash
python3 -c "
import onnxruntime as ort, numpy as np
session = ort.InferenceSession('models/edgeguard_fp32.onnx', providers=['CPUExecutionProvider'])
dummy_input = np.random.randn(1, 15).astype(np.float32)
input_name = session.get_inputs()[0].name
output = session.run(None, {input_name: dummy_input})
print('Inference Output Shape:', output[0].shape)
print('Output Probabilities:', output[0])
assert output[0].shape == (1, 2), 'Output shape must be (1, 2) for binary classification'
print('[SUCCESS] Suy luận FP32 trên CPU hoàn tất!')
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Huấn luyện mạng nơ-ron 1D-CNN đạt hội tụ (Convergence) với hàm loss giảm dần và ổn định (loss train 0.4977 ở epoch 1, 0.0180 ở epoch 150).
- [x] Đạt độ chính xác kiểm thử trên tập test độc lập ≥ 98.0% (thực nghiệm đạt Accuracy 98.75% / 0.9875 trên 400 mẫu test, F1 0.9876).
- [x] Xuất mô hình sang định dạng ONNX `models/edgeguard_fp32.onnx` (script `scripts/train_baseline_fp32.py`, dung lượng thực đo: 35.66 KB, 8,626 tham số).
- [x] Kiểm tra tính hợp lệ của đồ thị ONNX qua `onnx.checker.check_model`.
- [x] Xác minh mô hình thực thi trơn tru trên `CPUExecutionProvider` (lệch tối đa so với PyTorch 4.8e-7, độ trễ 0.034 ms/flow).
- [ ] Viết unit tests kiểm thử suy luận FP32 tại `tests/test_inference.py`.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Mục tiêu cam kết | Kết quả thực nghiệm | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ chính xác (Accuracy)** | ≥ 98.0% | **98.75% trên tập test (CV 5 fold trên train: 0.9900 ± 0.0046)** | 🟢 Đạt |
| **F1-Score** | ≥ 0.98 | **0.9876 trên tập test** | 🟢 Đạt |
| **Kích thước file mô hình** | < 1.0 MB | **35.66 KB (8,626 tham số)** | 🟢 Đạt |
| **Cấu trúc tensor đầu vào** | Shape `[1, 15]` | **`flow_features: float32[batch, 15]`, batch động** | 🟢 Đạt |
| **Cấu trúc tensor đầu ra** | Shape `[1, 2]` | **`probabilities: float32[batch, 2]`, softmax 2 lớp (Benign vs PortScan)** | 🟢 Đạt |
| **Độ trễ suy luận FP32** | < 5.0 ms | **0.034 ms/luồng (batch 1, ONNX Runtime CPU)** | 🟢 Đạt |

Toàn bộ số liệu được ghi tự động vào `draft/edgeguard-app/reports/phase03_baseline_fp32_metrics.json`. Chạy lại script với cùng seed cho kết quả giống hệt.

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 03:
```text
TIÊU CHUẨN KIỂM ĐỊNH MÔ HÌNH 1D-CNN BASELINE (FP32):
  1. Đồ thị tính toán ONNX hợp lệ qua onnx.checker.check_model().
  2. Input tensor có cấu trúc [1, 15] tương ứng 15 đặc trưng luồng mạng.
  3. Output tensor có cấu trúc [1, 2] xuất xác suất softmax 2 lớp (Benign / PortScan).
  4. Đạt độ chính xác phân loại test accuracy >= 98.0%.
  5. Đạt suy luận ổn định trên onnxruntime CPUExecutionProvider.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🟡 **ĐANG THỰC HIỆN (Sprint 2 - 12/11/2026 - 18/11/2026 | Tuần 4 | cập nhật 11/11/2026):**
> 1. **Đã có:** `scripts/train_baseline_fp32.py` huấn luyện `EdgeCNN` (2 lớp Conv1d 16 kênh, Linear 32, Linear 2) trên 2,000 mẫu Phase 01, tách train/test 80/20 phân tầng trước mọi bước học, chuẩn hóa bằng chính `FlowExtractor.normalize_vector`, xuất `models/edgeguard_fp32.onnx`. Unit test tại `tests/test_train_baseline.py` (6 test).
> 2. **Kiểm tra cờ TCP với 1D-CNN (chuyển giao từ Phase 02):** recall PortScan 0.995 trên dữ liệu CIC gốc, 0.990 khi gán SYN = 1, giảm còn 0.940 khi gán SYN = 1 và ACK = 1. Mức giảm nhỏ hơn MLP ở Phase 02 (0.780) nhưng không ổn định: cùng quy trình với 8 kênh Conv1d (4,170 tham số, đạt mục tiêu < 5,000 ở mục 2) cho test accuracy 0.9900 nhưng recall khi SYN = 1 và ACK = 1 chỉ còn 0.770. Độ bền với cờ TCP phụ thuộc cấu hình mạng, nên cần xử lý ở tầng đặc trưng thay vì trông vào mô hình.
> 3. **Chưa thống nhất:** bản hiện tại dùng 16 kênh (8,626 tham số) vì CV ổn định hơn (độ lệch chuẩn 0.0046 so với 0.0078), vượt mục tiêu < 5,000 tham số ở mục 2 nhưng vẫn trong giới hạn kích thước file < 1.0 MB.
> 4. **Còn lại:** `tests/test_inference.py` (Thanh). Nếu nhóm đổi tập đặc trưng theo đề xuất của Phase 02, cần tạo lại `features_15_dim.csv` rồi chạy lại script; script đọc danh sách đặc trưng từ `src/config.py` nên không phải sửa code huấn luyện.
