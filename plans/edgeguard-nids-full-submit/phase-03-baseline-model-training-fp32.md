---
phase: "03"
title: "Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32)"
status: passed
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
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) tinh gọn `EdgeCNN` dành cho thiết bị biên: `Conv1d(1, 16, kernel_size=3, padding=1) -> ReLU -> Conv1d(16, 16, kernel_size=3, padding=1) -> ReLU -> Flatten -> Linear(240, 32) -> ReLU -> Linear(32, 2)` (không dùng `MaxPool`, 8,626 tham số).<br>- Huấn luyện mô hình trên tập dữ liệu đã chuẩn hóa log1p với hàm mất mát `CrossEntropyLoss` và bộ tối ưu hóa `Adam`.<br>- Đánh giá hiệu năng phân loại trên tập kiểm thử độc lập (Holdout Test Set 20%, 400 mẫu): Accuracy, Precision, Recall, F1-score. | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Kiểm định mô hình ONNX `models/edgeguard_fp32.onnx` (được đóng gói bởi `ProbabilityModel` xuất xác suất Softmax 2 lớp).<br>- Kiểm tra cấu trúc đồ thị tính toán (Computation Graph) và trục tensor động `flow_features: ['batch', 15]` / `probabilities: ['batch', 2]`.<br>- Xây dựng bộ kiểm thử suy luận đơn luồng CPU ONNX Runtime làm mốc đối chứng (Baseline) cho giai đoạn nén lượng tử hóa INT8. | 50% |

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
│   ├── edgeguard_fp32.onnx             # Trọng số mô hình cơ sở định dạng FP32 (35.66 KB)
│   └── README.md                       # Đặc tả kiến trúc các lớp mạng EdgeCNN & ProbabilityModel
├── reports/
│   └── phase03_baseline_fp32_metrics.json # Số liệu CV, test holdout 400 mẫu & TCP flag stress test
├── scripts/
│   └── train_baseline_fp32.py          # Huấn luyện EdgeCNN FP32, kiểm định & xuất ONNX
└── tests/
    ├── inference_helpers.py            # Helper tách holdout 400 mẫu, Softmax & đo RSS ORT native
    ├── test_inference.py               # Unit test nạp, suy luận đơn luồng CPU & RSS/latency
    └── test_train_baseline.py          # Unit test quy trình huấn luyện & export PyTorch -> ONNX
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Huấn Luyện & Xuất Mô Hình ONNX FP32
Quá trình huấn luyện và xuất ONNX được thực thi thông qua `scripts/train_baseline_fp32.py` (không dùng notebook trung gian):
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

### Bước 2: Thử Nghiệm Suy Luận Đầu Vào Tensor Động `['batch', 15]` (Minh họa Batch=1)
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
- [x] Xác minh mô hình thực thi trơn tru trên `CPUExecutionProvider` (lệch tối đa so với PyTorch 4.8e-7, độ trễ mặc định đa luồng 0.0335 ms/flow trong `reports/phase03_baseline_fp32_metrics.json`, accuracy ONNX Runtime 0.9875 trên 400 mẫu holdout).
- [x] Viết unit tests kiểm thử suy luận FP32 tại `tests/test_inference.py` (10/10 tests passed: ONNX checker với input `['batch', 15]` / output `['batch', 2]`, single-thread `CPUExecutionProvider` `intra_op=1, inter_op=1, ORT_SEQUENTIAL`, Softmax sum=1.0, Dynamic batching kèm đo Python heap `< 1.0 MB` và native ORT RSS delta `~6.33 MB < 10.0 MB`, Accuracy 98.75% / Recall 99.50% / F1 0.9876 trên 400 mẫu holdout CIC-IDS2017, Độ trễ đơn luồng 0.0073 ms/flow < 1.5ms, NaN/Inf sanitization).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Mục tiêu cam kết | Kết quả thực nghiệm | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ chính xác (Accuracy)** | ≥ 98.0% | **98.75% trên 400 mẫu holdout (CV 5 fold trên train: 0.9900 ± 0.0046)** | 🟢 Đạt |
| **F1-Score** | ≥ 0.98 | **0.9876 trên 400 mẫu holdout (Recall PortScan: 99.50%)** | 🟢 Đạt |
| **Kích thước file mô hình** | < 1.0 MB | **35.66 KB (8,626 tham số)** | 🟢 Đạt |
| **Cấu trúc tensor đầu vào** | `['batch', 15]` | **`flow_features: float32['batch', 15]`, batch động** | 🟢 Đạt |
| **Cấu trúc tensor đầu ra** | `['batch', 2]` | **`probabilities: float32['batch', 2]`, softmax 2 lớp (Benign vs PortScan)** | 🟢 Đạt |
| **Độ trễ suy luận FP32** | < 5.0 ms | **0.0073 ms/luồng** (luồng đơn `ORT_SEQUENTIAL`, `intra_op=1`, `inter_op=1`); **0.0335 ms/luồng** (mặc định đa luồng ORT) | 🟢 Đạt |

Toàn bộ số liệu được ghi tự động vào `draft/edgeguard-app/reports/phase03_baseline_fp32_metrics.json`. Chạy lại script với cùng seed cho kết quả giống hệt.

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 03:
```text
TIÊU CHUẨN KIỂM ĐỊNH MÔ HÌNH 1D-CNN BASELINE (FP32):
  1. Đồ thị tính toán ONNX hợp lệ qua onnx.checker.check_model().
  2. Input tensor có cấu trúc động ['batch', 15] tương ứng 15 đặc trưng luồng mạng.
  3. Output tensor có cấu trúc động ['batch', 2] xuất xác suất softmax 2 lớp (Benign / PortScan).
  4. Đạt độ chính xác phân loại holdout test accuracy >= 98.0%, F1 >= 0.95.
  5. Đạt suy luận ổn định trên onnxruntime CPUExecutionProvider (native RSS delta < 10.0 MB).
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🟢 **ĐÃ HOÀN THÀNH & NGHIỆM THU (PASSED) (Sprint 2 - 12/11/2026 - 18/11/2026 | Tuần 4 | cập nhật 11/11/2026):**
> 1. **Phần việc Bùi Thị Mỷ Cẩm:** `scripts/train_baseline_fp32.py` huấn luyện `EdgeCNN` (2 lớp `Conv1d` 16 kênh không `MaxPool`, `Linear(240, 32)`, `Linear(32, 2)`, tổng 8,626 tham số) trên 2,000 mẫu Phase 01, tách train/test 80/20 phân tầng (`seed=42`), chuẩn hóa bằng `FlowExtractor.normalize_vector`, bọc `ProbabilityModel` xuất `models/edgeguard_fp32.onnx` (35.66 KB, test accuracy 0.9875, F1 0.9876, Recall 0.9950 trên 400 mẫu holdout, CV 5-fold 0.9900 ± 0.0046). Unit tests huấn luyện tại `tests/test_train_baseline.py` (6 tests passed).
> 2. **Ghi nhận cờ TCP & kiến trúc (từ Phase 02):** Recall PortScan 0.995 trên dữ liệu CIC gốc, 0.990 khi gán SYN = 1, giảm còn 0.940 khi gán SYN = 1 và ACK = 1 (so với 0.770 ở biến thể 8 kênh 4,170 tham số). Chọn bản 16 kênh vì CV ổn định hơn và vẫn đạt giới hạn kích thước < 1.0 MB.
> 3. **Phần việc Đặng Chí Thanh:** Xây dựng hoàn chỉnh bộ unit test suy luận On-Device `tests/test_inference.py` kèm `tests/inference_helpers.py` (10/10 tests passed trên cả local lẫn CI), kiểm định độc lập `models/edgeguard_fp32.onnx` trên `CPUExecutionProvider` luồng đơn (`intra_op=1, inter_op=1, ORT_SEQUENTIAL`), xác thực dynamic batching (1, 4, 16, 64), native ORT RSS delta `~6.33 MB < 10.0 MB` (Python heap `tracemalloc < 1.0 MB`), NaN/Inf/outlier streaming sanitization, độ trễ suy luận đơn luồng 0.0073 ms/flow (so với mặc định đa luồng 0.0335 ms/flow trong `reports/phase03_baseline_fp32_metrics.json`), Accuracy 98.75%, PortScan Recall 99.50% và F1 0.9876 trên 400 mẫu holdout độc lập CIC-IDS2017.
> 4. **Chuyển giao Phase 04:** Toàn bộ tiêu chí nghiệm thu Phase 03 đã đạt PASSED 100%, sẵn sàng chuyển giao `models/edgeguard_fp32.onnx` sang Phase 04 để lượng tử hóa INT8. Nếu nhóm đổi tập đặc trưng theo đề xuất Phase 02, tạo lại `features_15_dim.csv` và chạy lại script.
