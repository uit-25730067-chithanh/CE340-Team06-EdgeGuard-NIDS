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
- Tỷ lệ nén kích thước **trọng số**: **Giảm ≥ 3x** so với Baseline FP32 (kích thước file ONNX báo cáo riêng, xem mục 2.3).
- Suy giảm độ chính xác kiểm chứng: **< 1.0%** (tiêu chí khắt khe của đồ án).
- Mô hình INT8 hoạt động hoàn toàn ổn định trên CPU mà không đòi hỏi phần cứng NPU/GPU chuyên dụng.

---

### 2.3. Kết quả thử nghiệm sơ bộ và rủi ro đã kiểm chứng (rà soát 14/11/2026, chưa phải nghiệm thu)

Chạy thử trên `edgeguard_fp32.onnx` 13 đặc trưng, holdout 400 mẫu, ONNX Runtime CPU luồng đơn, Windows:

| Phương án | Kích thước file | Accuracy | Độ trễ (1 luồng, batch 1) |
| :--- | :---: | :---: | :---: |
| FP32 (gốc) | 31.66 KB (trọng số 30.4 KB) | 98.50% | ~0.030 ms |
| Dynamic `QUInt8` | 15.61 KB (trọng số 7.9 KB) | 98.50% | ~0.064 ms (chậm hơn ~2x) |
| Static QOperator | 12.54 KB | 98.50% | ~0.042 ms |
| Static QDQ | 16.47 KB | 98.50% | ~0.028 ms |

- `onnxruntime.quantization` báo `FileNotFoundError` (tệp trung gian `*-inferred.onnx`) khi đường dẫn có dấu tiếng Việt như thư mục project; chạy trong thư mục tạm không dấu thì thành công. Script phải sao chép mô hình vào `tempfile.mkdtemp()` trước khi lượng tử hóa.
- Trọng số giảm 3.9x (30.4 KB → 7.9 KB) nhưng file chỉ giảm 2.0 - 2.5x vì khoảng 4 - 8 KB là phần mô tả đồ thị (các node lượng tử hóa). Tiêu chí nén ≥ 3x áp dụng cho kích thước trọng số; kích thước file được báo cáo riêng, trung thực.
- Với mô hình rất nhỏ (7,602 tham số), chi phí lượng tử hóa kích hoạt lúc chạy làm bản dynamic chậm hơn FP32. Không được viết INT8 "tăng tốc" nếu số đo không cho thấy điều đó.
- Holdout 400 mẫu có khoảng tin cậy 95% của accuracy là [96.77%, 99.31%] và 1 mẫu = 0.25 điểm %, nên tiêu chí suy giảm < 1.0% phải đo thêm trên tập kiểm thử mở rộng: toàn bộ luồng CIC chưa dùng (107,688 BENIGN, 922 PortScan; FP32 hiện đạt recall 0.987, báo nhầm 1.03% ở ngưỡng 0.5).

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── models/
│   ├── edgeguard_fp32.onnx             # Model cơ sở (31.66 KB - 7.602 tham số, 13 đặc trưng)
│   ├── edgeguard_int8.onnx             # Model nén INT8 (trọng số ~7.9 KB, giảm ≥ 3x)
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
import os, shutil, tempfile

model_fp32 = 'models/edgeguard_fp32.onnx'
model_int8 = 'models/edgeguard_int8.onnx'

# onnxruntime.quantization lỗi với đường dẫn có dấu tiếng Việt: làm việc trong thư mục tạm không dấu
work = tempfile.mkdtemp()
shutil.copy(model_fp32, os.path.join(work, 'fp32.onnx'))
quantize_dynamic(
    model_input=os.path.join(work, 'fp32.onnx'),
    model_output=os.path.join(work, 'int8.onnx'),
    weight_type=QuantType.QUInt8
)
shutil.copy(os.path.join(work, 'int8.onnx'), model_int8)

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

test_vec = np.random.randn(1, 13).astype(np.float32)
out_fp32 = sess_fp32.run(None, {sess_fp32.get_inputs()[0].name: test_vec})[0]
out_int8 = sess_int8.run(None, {sess_int8.get_inputs()[0].name: test_vec})[0]

print('Output FP32:', out_fp32)
print('Output INT8:', out_int8)
print('Argmax match:', np.argmax(out_fp32) == np.argmax(out_int8))
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [ ] Viết `scripts/quantize_int8.py`: sao chép mô hình vào thư mục tạm không dấu (`tempfile.mkdtemp()`) trước khi gọi `onnxruntime.quantization`, rồi chép kết quả về `models/`.
- [ ] So sánh 3 phương án: dynamic `QUInt8`, static QOperator, static QDQ (dữ liệu hiệu chỉnh lấy từ tập train, không dùng test); chọn phương án theo bảng tiêu chí ở mục 6.
- [ ] Xuất thành công tệp mô hình tối ưu `models/edgeguard_int8.onnx` theo phương án được chọn.
- [ ] Đạt tỷ lệ nén kích thước trọng số ≥ 3x so với FP32; báo cáo riêng kích thước file ONNX.
- [ ] Đánh giá suy giảm độ chính xác < 1.0% trên holdout 400 mẫu và trên tập kiểm thử mở rộng (107,688 BENIGN, 922 PortScan), báo cáo cả recall và tỷ lệ báo nhầm.
- [ ] Đo độ trễ FP32 và INT8 xen kẽ trong cùng một lần chạy (≥ 5,000 lượt, báo cáo median), không giả định INT8 nhanh hơn.
- [ ] Xác minh tương thích IR Version của ONNX Runtime CPU.
- [ ] Bổ sung unit tests kiểm thử suy luận INT8 tại `tests/test_quantization.py`.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước trọng số** | **30.4 KB** (7,602 tham số float32) | **~7.9 KB** | Giảm ≥ 3.0x | 🔲 PENDING |
| **Kích thước file ONNX** | **31.66 KB** | Báo cáo trung thực (thử nghiệm 12.5 - 15.6 KB) | Không dùng làm tiêu chí nén | 🔲 PENDING |
| **Độ chính xác (Accuracy)** | **98.50% (400 mẫu holdout, Recall 99.00%)** | **≥ 97.5%** | Suy giảm < 1.0% | 🔲 PENDING |
| **F1-Score phân loại** | **0.9851 (Test)** | **≥ 0.975** | Suy giảm < 1.0% | 🔲 PENDING |
| **Recall / báo nhầm trên tập mở rộng** | **0.987 / 1.03%** (ngưỡng 0.5, 108,610 luồng) | Recall giảm < 1.0 điểm, báo nhầm tăng < 0.5 điểm | Đo trên tập đủ lớn | 🔲 PENDING |
| **Độ trễ suy luận (Latency)** | **0.025 - 0.039 ms/flow** (luồng đơn CPU, Windows) | **< 1.50 ms** | < 2.0 ms | 🔲 PENDING |
| **Tính nhất quán phân lớp** | 100% | **> 98.0%** | Tương đồng quyết định nhãn | 🔲 PENDING |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 04:
```text
TIÊU CHUẨN KIỂM ĐỊNH LƯỢNG TỬ HÓA INT8 (ONNX RUNTIME CPU):
  1. Mô hình INT8 nạp thành công bằng onnxruntime CPUExecutionProvider.
  2. Nén dung lượng trọng số: Đạt giảm >= 3.0x so với mô hình FP32 gốc (báo cáo riêng kích thước file).
  3. Suy giảm độ chính xác phân loại test accuracy: Delta < 1.0%.
  4. Mức độ đồng thuận nhãn dự đoán (Argmax Agreement) giữa FP32 và INT8: >= 98.0%.
  5. Thời gian suy luận On-Device duy trì dưới 2.0 ms/flow.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🚀 **SẴN SÀNG KÍCH HOẠT (READY) (Sprint 3 - 19/11/2026 - 25/11/2026 | Tuần 5):**
> 1. **Đầu vào đã sẵn sàng từ Phase 03 (`passed` ✅):** `models/edgeguard_fp32.onnx` (13 đặc trưng, 31.66 KB, Holdout 400 Test Acc 98.50%, Recall 99.00%, F1 0.9851, Latency luồng đơn 0.025 - 0.039 ms/flow trên Windows, 10/10 tests passed tại `tests/test_inference.py`).
> 2. **Chỉ dẫn cho Agent tiếp theo (từ Gemini Review PR #19):** Cấu hình tường minh `SessionOptions` luồng đơn (`intra_op_num_threads = 1`, `inter_op_num_threads = 1`, `execution_mode = ORT_SEQUENTIAL`) khi khởi tạo `InferenceSession`, kiểm thử biên `NaN`/`Inf` trước suy luận, và thực hiện A/B benchmark FP32 vs INT8 cập nhật thẳng vào `docs/edge-nids-architecture.md`.
