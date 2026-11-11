---
phase: "04"
title: "Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)"
status: ready
priority: P0
effort: "6h"
sprint: "Sprint 3 (19/11/2026 - 25/11/2026 | Tuần 5)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["03"]
---

# Phase 04: Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 03: Huấn Luyện Mạng Nơ-ron Cơ Sở 1D-CNN (FP32)](./phase-03-baseline-model-training-fp32.md)  
> **Phase tiếp theo:** [Phase 05: Bắt Gói Tin Mạng Scapy & Bộ Đệm Vòng (Ring Buffer)](./phase-05-scapy-sniffer-and-engine.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 04 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Nghiên cứu và hiện thực kỹ thuật lượng tử hóa động sau huấn luyện (Post-Training Dynamic Quantization - PTQ) với thư viện `onnxruntime.quantization`.<br>- Chuyển đổi các toán tử số thực dấu phẩy động FP32 sang số nguyên không dấu 8-bit (`QuantType.QUInt8`).<br>- Đo đạc định lượng mức độ suy giảm độ chính xác (Accuracy Degradation) và F1-Score trên tập kiểm thử độc lập. | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Xuất file mô hình nén chính thức `models/edgeguard_int8.onnx`.<br>- Tối ưu hóa cấu hình `SessionOptions` CPU luồng đơn tuần tự (`intra_op_num_threads = 1`, `inter_op_num_threads = 1`, `execution_mode = ORT_SEQUENTIAL`) để triệt tiêu chi phí thread context switch.<br>- Đo đạc A/B kích thước tệp, RAM, và độ trễ so sánh đối chứng trực tiếp giữa FP32 và INT8. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Yêu cầu cốt lõi học phần CE340 (ThS. Phan Đình Duy)
Trong hệ thống nhúng và Edge AI, việc đưa mô hình AI xuống thiết bị phần cứng hạn chế tài nguyên không chỉ dừng lại ở việc chuyển đổi định dạng, mà bắt buộc phải qua khâu **Tối ưu hóa mô hình (Model Optimization)**. Kỹ thuật lượng tử hóa INT8 giúp:
- Giảm dung lượng bộ nhớ Flash/Disk cần thiết để lưu trữ trọng số.
- Giảm băng thông bộ nhớ (Memory Bandwidth) khi nạp trọng số vào cache của vi xử lý.
- Tận dụng các tập lệnh SIMD số nguyên (AVX2 trên x86 hoặc NEON trên ARM) để tăng tốc độ tính toán ma trận.

### 2.2. Mục tiêu kỹ thuật
- Tỷ lệ nén kích thước tệp: **Giảm ≥ 3x** so với Baseline FP32.
- Suy giảm độ chính xác kiểm chứng: **< 1.0%** (tiêu chí khắt khe của đồ án).
- Mô hình INT8 hoạt động hoàn toàn ổn định trên CPU mà không đòi hỏi phần cứng NPU/GPU chuyên dụng.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── models/
│   ├── edgeguard_fp32.onnx             # Model cơ sở (35.66 KB - 8.626 tham số)
│   ├── edgeguard_int8.onnx             # Model nén INT8 (~9 - 12 KB - Nén ~3-4x)
│   └── README.md                       # So sánh kích thước và checksum
├── notebooks/
│   └── 04_post_training_quantization_int8.ipynb # Phân tích lượng tử hóa
├── scripts/
│   └── export_and_quantize.py          # Script tự động nén mô hình
└── tests/
    └── test_quantization.py            # Unit test kiểm tra mô hình INT8
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Thực Thi Lượng Tử Hóa Sau Huấn Luyện (PTQ)
```bash
cd draft/edgeguard-app
python3 -c "
from onnxruntime.quantization import quantize_dynamic, QuantType
import os

model_fp32 = 'models/edgeguard_fp32.onnx'
model_int8 = 'models/edgeguard_int8.onnx'

quantize_dynamic(
    model_input=model_fp32,
    model_output=model_int8,
    weight_type=QuantType.QUInt8
)

size_fp32 = os.path.getsize(model_fp32)
size_int8 = os.path.getsize(model_int8)
print(f'FP32 Size: {size_fp32} bytes ({size_fp32/1024:.1f} KB)')
print(f'INT8 Size: {size_int8} bytes ({size_int8/1024:.1f} KB)')
print(f'Compression Ratio: {size_fp32 / size_int8:.2f}x')
"
```

### Bước 2: Kiểm Chứng Suy Luận Cặp Mô Hình Đối Chứng
```bash
python3 -c "
import onnxruntime as ort, numpy as np
sess_fp32 = ort.InferenceSession('models/edgeguard_fp32.onnx', providers=['CPUExecutionProvider'])
sess_int8 = ort.InferenceSession('models/edgeguard_int8.onnx', providers=['CPUExecutionProvider'])

test_vec = np.random.randn(1, 15).astype(np.float32)
out_fp32 = sess_fp32.run(None, {sess_fp32.get_inputs()[0].name: test_vec})[0]
out_int8 = sess_int8.run(None, {sess_int8.get_inputs()[0].name: test_vec})[0]

print('Output FP32:', out_fp32)
print('Output INT8:', out_int8)
print('Argmax match:', np.argmax(out_fp32) == np.argmax(out_int8))
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [ ] Lập trình script tự động hóa lượng tử hóa `quantize_dynamic`.
- [ ] Xuất thành công tệp mô hình tối ưu `models/edgeguard_int8.onnx`.
- [ ] Đạt tỷ lệ nén dung lượng mô hình ≥ 3x so với FP32.
- [ ] Đánh giá suy giảm độ chính xác kiểm chứng trên tập test độc lập đạt < 1.0%.
- [ ] Xác minh tương thích IR Version của ONNX Runtime CPU.
- [ ] Bổ sung unit tests kiểm thử suy luận INT8 tại `tests/test_quantization.py`.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước file mô hình** | **35.66 KB** (8,626 tham số) | **~9 - 12 KB** | Giảm ≥ 3.0x | 🔲 PENDING |
| **Độ chính xác (Accuracy)** | **98.75% (400 mẫu holdout, Recall 99.50%)** | **≥ 97.5%** | Suy giảm < 1.0% | 🔲 PENDING |
| **F1-Score phân loại** | **0.9876 (Test)** | **≥ 0.975** | Suy giảm < 1.0% | 🔲 PENDING |
| **Độ trễ suy luận (Latency)** | **0.0073 ms/flow** (luồng đơn CPU) | **< 1.50 ms** | < 2.0 ms | 🔲 PENDING |
| **Tính nhất quán phân lớp** | 100% | **> 98.0%** | Tương đồng quyết định nhãn | 🔲 PENDING |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 04:
```text
TIÊU CHUẨN KIỂM ĐỊNH LƯỢNG TỬ HÓA INT8 (ONNX RUNTIME CPU):
  1. Mô hình INT8 nạp thành công bằng onnxruntime CPUExecutionProvider.
  2. Nén dung lượng file: Đạt giảm >= 3.0x so với mô hình FP32 gốc.
  3. Suy giảm độ chính xác phân loại test accuracy: Delta < 1.0%.
  4. Mức độ đồng thuận nhãn dự đoán (Argmax Agreement) giữa FP32 và INT8: >= 98.0%.
  5. Thời gian suy luận On-Device duy trì dưới 2.0 ms/flow.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🚀 **SẴN SÀNG KÍCH HOẠT (READY) (Sprint 3 - 19/11/2026 - 25/11/2026 | Tuần 5):**
> 1. **Đầu vào đã sẵn sàng từ Phase 03 (`passed` ✅):** `models/edgeguard_fp32.onnx` (35.66 KB, Holdout 400 Test Acc 98.75%, Recall 99.50%, F1 0.9876, Latency luồng đơn 0.0073 ms/flow, 10/10 tests passed tại `tests/test_inference.py`).
> 2. **Chỉ dẫn cho Agent tiếp theo (từ Gemini Review PR #19):** Cấu hình tường minh `SessionOptions` luồng đơn (`intra_op_num_threads = 1`, `inter_op_num_threads = 1`, `execution_mode = ORT_SEQUENTIAL`) khi khởi tạo `InferenceSession`, kiểm thử biên `NaN`/`Inf` trước suy luận, và thực hiện A/B benchmark FP32 vs INT8 cập nhật thẳng vào `docs/edge-nids-architecture.md`.
