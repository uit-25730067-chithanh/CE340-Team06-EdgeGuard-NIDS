---
phase: "03"
title: "Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32)"
status: passed
priority: P0
effort: "5h"
sprint: "Sprint 2 (11/11/2026 - 17/11/2026 | Tuần 4)"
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
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Thiết kế kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) tinh gọn `EdgeCNN` dành cho thiết bị biên: `Conv1d(1, 16, kernel_size=3, padding=1) -> ReLU -> Conv1d(16, 16, kernel_size=3, padding=1) -> ReLU -> Flatten -> Linear(208, 32) -> ReLU -> Linear(32, 2)` (không dùng `MaxPool`, 7,602 tham số với đầu vào 13 đặc trưng).<br>- Huấn luyện mô hình trên tập dữ liệu đã chuẩn hóa log1p với hàm mất mát `CrossEntropyLoss` và bộ tối ưu hóa `Adam`.<br>- Đánh giá hiệu năng phân loại trên tập kiểm thử độc lập (Holdout Test Set 20%, 400 mẫu): Accuracy, Precision, Recall, F1-score. | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Kiểm định mô hình ONNX `models/edgeguard_fp32.onnx` (được đóng gói bởi `ProbabilityModel` xuất xác suất Softmax 2 lớp).<br>- Kiểm tra cấu trúc đồ thị tính toán (Computation Graph) và trục tensor động `flow_features: ['batch', 13]` / `probabilities: ['batch', 2]`.<br>- Xây dựng bộ kiểm thử suy luận đơn luồng CPU ONNX Runtime làm mốc đối chứng (Baseline) cho giai đoạn nén lượng tử hóa INT8. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Tại sao lựa chọn 1D-CNN cho phát hiện xâm nhập mạng biên?
Thay vì sử dụng các mạng nơ-ron dày đặc (MLP thuần) dễ bị bùng nổ tham số khi tăng chiều dữ liệu, kiến trúc **1D-CNN** khai thác hiệu quả tính tương quan cục bộ giữa các trường đặc trưng luồng mạng (ví dụ: tương quan giữa số gói và kích thước gói tin), đồng thời chia sẻ trọng số (Weight Sharing) giúp:
- Giảm số lượng tham số học được xuống mức tối ưu cho thiết bị biên (7.602 tham số, dung lượng tệp 31.66 KB < 1.0 MB).
- Tiết kiệm chu kỳ tính toán của vi xử lý CPU máy tính.
- Tạo nền tảng hoàn hảo cho bước lượng tử hóa INT8 tiếp theo.

### 2.2. Mục tiêu kỹ thuật
- Độ chính xác kiểm thử trên tập test: **Accuracy ≥ 98.0%**.
- Kích thước tệp mô hình FP32 cơ sở: **< 500 KB** (thực tế đạt **31.66 KB**, 7.602 tham số).
- Xuất thành công đồ thị ONNX chuẩn, tương thích hoàn toàn với runtime CPU `onnxruntime`.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── models/
│   ├── edgeguard_fp32.onnx             # Trọng số mô hình cơ sở định dạng FP32 (31.66 KB, 13 đặc trưng)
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

### Bước 2: Thử Nghiệm Suy Luận Đầu Vào Tensor Động `['batch', 13]` (Minh họa Batch=1)
```bash
python3 -c "
import onnxruntime as ort, numpy as np
session = ort.InferenceSession('models/edgeguard_fp32.onnx', providers=['CPUExecutionProvider'])
dummy_input = np.random.randn(1, 13).astype(np.float32)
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

- [x] Huấn luyện mạng nơ-ron 1D-CNN đạt hội tụ, loss train giảm đều (0.4648 ở epoch 1, 0.0144 ở epoch 150).
- [x] Đạt độ chính xác kiểm thử trên tập test độc lập ≥ 98.0% (thực nghiệm đạt Accuracy 98.50% / 0.9850 trên 400 mẫu holdout, F1 0.9851).
- [x] Xuất mô hình sang định dạng ONNX `models/edgeguard_fp32.onnx` (script `scripts/train_baseline_fp32.py`, dung lượng 31.66 KB, 7,602 tham số, đầu vào 13 đặc trưng `MODEL_FEATURE_NAMES`).
- [x] Kiểm tra tính hợp lệ của đồ thị ONNX qua `onnx.checker.check_model`.
- [x] Xác minh mô hình chạy trên `CPUExecutionProvider` (lệch tối đa so với PyTorch 4.8e-7, độ trễ mặc định đa luồng 0.0174 ms/flow trong `reports/phase03_baseline_fp32_metrics.json`, accuracy ONNX Runtime 0.9850 trên 400 mẫu holdout).
- [x] Viết unit tests kiểm thử suy luận FP32 tại `tests/test_inference.py` (10/10 tests passed: ONNX checker với input `['batch', 13]` / output `['batch', 2]`, single-thread `CPUExecutionProvider` `intra_op=1, inter_op=1, ORT_SEQUENTIAL`, Softmax sum=1.0, dynamic batching kèm Python heap `< 1.0 MB` và native ORT RSS delta `< 10.0 MB`, Accuracy ≥ 98% / Recall ≥ 95% trên 400 mẫu holdout, độ trễ < 1.5 ms, NaN/Inf sanitization; vector 15 chiều của `FlowExtractor` được chọn cột bằng `MODEL_FEATURE_INDICES` trước khi suy luận).
- [x] Chốt đầu vào mô hình 13 đặc trưng (bỏ `syn_flag_cnt`, `ack_flag_cnt`) bằng `scripts/compare_feature_sets.py`, kết quả tại `reports/phase03_feature_set_comparison.json`.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Mục tiêu cam kết | Kết quả thực nghiệm | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Độ chính xác (Accuracy)** | ≥ 98.0% | **98.50% trên 400 mẫu holdout (CV 5 fold trên train: 0.9887 ± 0.0072)** | 🟢 Đạt |
| **F1-Score** | ≥ 0.98 | **0.9851 trên 400 mẫu holdout (Recall PortScan: 99.00%)** | 🟢 Đạt |
| **Kích thước file mô hình** | < 1.0 MB | **31.66 KB (7,602 tham số)** | 🟢 Đạt |
| **Cấu trúc tensor đầu vào** | `['batch', 13]` | **`flow_features: float32['batch', 13]`, batch động** | 🟢 Đạt |
| **Cấu trúc tensor đầu ra** | `['batch', 2]` | **`probabilities: float32['batch', 2]`, softmax 2 lớp (Benign vs PortScan)** | 🟢 Đạt |
| **Độ bền với cờ TCP** | Recall không giảm khi cờ SYN/ACK thay đổi | **Recall 0.990 ở cả 3 kịch bản (CIC gốc, SYN = 1, SYN = 1 và ACK = 1)** | 🟢 Đạt |
| **Độ trễ suy luận FP32** | < 5.0 ms | **0.025 - 0.039 ms/luồng** (luồng đơn `ORT_SEQUENTIAL`, đo trên Windows 14/11/2026); **0.0174 ms/luồng** (mặc định đa luồng ORT) | 🟢 Đạt |

Toàn bộ số liệu huấn luyện được ghi tự động vào `draft/edgeguard-app/reports/phase03_baseline_fp32_metrics.json`. Chạy lại script với cùng seed cho kết quả giống hệt.

### 6.1. Quyết định tập đặc trưng đầu vào (14/11/2026)

- Cột cờ TCP trong `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv` không nhất quán với giao thức: mọi cột "Flag Count" chỉ nhận 0 hoặc 1; toàn bộ 158,930 luồng PortScan có SYN = 0, RST = 0, FIN = 0 nhưng 158,862 luồng có PSH = 1; `Fwd PSH Flags` trùng `SYN Flag Count` trên cả 286,467 dòng.
- `FlowExtractor` đếm số gói mang cờ (luồng `nmap -sS` cổng đóng: SYN = 1, ACK = 1; luồng TCP bình thường 23 gói: SYN = 2, ACK = 22), nên hai cờ lệch phân bố giữa huấn luyện và lúc chạy thật.
- So sánh trên cùng quy trình (`reports/phase03_feature_set_comparison.json`): 15 đặc trưng đạt Accuracy trung bình 5 seed 98.60% ± 0.63% nhưng recall PortScan giảm còn 0.94 khi SYN = 1, ACK = 1 và 0.88 khi ACK bằng số gói trả về; 13 đặc trưng đạt 98.25% ± 0.47% và recall 0.99 không phụ thuộc cờ.
- `FlowExtractor` vẫn trích xuất đủ 15 đặc trưng; chỉ đầu vào mô hình bỏ hai cờ.

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 03:
```text
TIÊU CHUẨN KIỂM ĐỊNH MÔ HÌNH 1D-CNN BASELINE (FP32):
  1. Đồ thị tính toán ONNX hợp lệ qua onnx.checker.check_model().
  2. Input tensor có cấu trúc động ['batch', 13] tương ứng 13 đặc trưng đầu vào mô hình (15 đặc trưng trích xuất trừ 2 cờ TCP).
  3. Output tensor có cấu trúc động ['batch', 2] xuất xác suất softmax 2 lớp (Benign / PortScan).
  4. Đạt độ chính xác phân loại holdout test accuracy >= 98.0%, F1 >= 0.95.
  5. Đạt suy luận ổn định trên onnxruntime CPUExecutionProvider (native RSS delta < 10.0 MB).
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🟢 **ĐÃ HOÀN THÀNH & NGHIỆM THU (PASSED) (Sprint 2 - 11/11/2026 - 17/11/2026 | Tuần 4 | cập nhật 14/11/2026):**
> 1. **Phần việc Bùi Thị Mỷ Cẩm:** `scripts/train_baseline_fp32.py` đọc đủ 15 cột của `features_15_dim.csv`, lấy 13 cột `MODEL_FEATURE_NAMES`, huấn luyện `EdgeCNN` (2 lớp `Conv1d` 16 kênh không `MaxPool`, `Linear(208, 32)`, `Linear(32, 2)`, tổng 7,602 tham số) trên 2,000 mẫu Phase 01, tách train/test 80/20 phân tầng (`seed=42`), chuẩn hóa bằng `FlowExtractor.normalize_vector`, bọc `ProbabilityModel` xuất `models/edgeguard_fp32.onnx` (31.66 KB, test accuracy 0.9850, F1 0.9851, Recall 0.9900 trên 400 mẫu holdout, CV 5-fold 0.9887 ± 0.0072). Unit tests huấn luyện tại `tests/test_train_baseline.py` (7 tests passed). So sánh tập đặc trưng tại `scripts/compare_feature_sets.py`.
> 2. **Quyết định tập đặc trưng:** mô hình dùng 13 đặc trưng, lý do và số liệu tại mục 6.1.
> 3. **Phần việc Đặng Chí Thanh:** Bộ unit test suy luận On-Device `tests/test_inference.py` kèm `tests/inference_helpers.py` (10/10 tests passed): kiểm định `models/edgeguard_fp32.onnx` trên `CPUExecutionProvider` luồng đơn (`intra_op=1, inter_op=1, ORT_SEQUENTIAL`), dynamic batching (1, 4, 16, 64), native ORT RSS delta < 10.0 MB (Python heap `tracemalloc < 1.0 MB`), NaN/Inf/outlier streaming sanitization, độ trễ < 1.5 ms, Accuracy ≥ 98% và Recall ≥ 95% trên 400 mẫu holdout. Ngày 14/11/2026 bộ test được cập nhật sang đầu vào 13 chiều (chọn `MODEL_FEATURE_INDICES` sau `normalize_vector`).
> 4. **Chuyển giao Phase 04:** `models/edgeguard_fp32.onnx` (đầu vào 13 chiều) sẵn sàng để lượng tử hóa INT8. Engine suy luận ở Phase 05/06 phải chọn `MODEL_FEATURE_INDICES` từ vector 15 chiều của `FlowExtractor` trước khi gọi mô hình.
> 5. **Huấn luyện lại sau khi sửa `normalize_vector` (16/11/2026):** hàm chuẩn hóa nay cắt giá trị < -1 về -1. Chạy lại `scripts/train_baseline_fp32.py` cho mô hình trùng từng byte với bản đang dùng (sha256 `9c22c5b2…`) và `phase03_baseline_fp32_metrics.json` trùng hoàn toàn trừ độ trễ, vì train và test không có giá trị < -1 (giá trị âm duy nhất là -1 của `init_bwd_win_byts`).
