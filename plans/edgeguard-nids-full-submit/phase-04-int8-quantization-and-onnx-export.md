---
phase: "04"
title: "Lượng Tử Hóa Sau Huấn Luyện (Quantization INT8)"
status: passed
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
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Nghiên cứu và hiện thực lượng tử hóa sau huấn luyện (PTQ) với thư viện `onnxruntime.quantization`, so sánh dynamic và static (QOperator, QDQ).<br>- Chuyển đổi các toán tử số thực FP32 sang số nguyên 8-bit (weight `QInt8`, activation `QUInt8`; bản dynamic dùng weight `QUInt8`).<br>- Đo đạc định lượng mức độ suy giảm độ chính xác (Accuracy Degradation) và F1-Score trên tập kiểm thử độc lập. | 50% |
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
│   ├── edgeguard_int8.onnx             # Model INT8 static QDQ (16.07 KB, trọng số 7,877 B, giảm 3.86x)
│   └── README.md                       # So sánh kích thước và checksum
├── notebooks/
│   └── 04_post_training_quantization_int8.ipynb # Phân tích lượng tử hóa (đã thực thi, có output)
├── reports/
│   └── phase04_int8_quantization.json  # Số đo 3 phương án, tiêu chí, sha256
├── scripts/
│   ├── quantize_int8.py                # Điểm chạy: chọn phương án, xuất mô hình và báo cáo
│   ├── int8_dataset.py                 # Tách train/holdout, dựng tập mở rộng từ CSV CIC gốc
│   ├── int8_runtime.py                 # Lượng tử hóa 3 phương án, session ORT, kích thước, độ trễ
│   └── int8_evaluation.py              # Chỉ số, tiêu chí nghiệm thu, độ phụ thuộc batch
└── tests/
    ├── test_quantization.py            # 12 unit test kiểm tra mô hình INT8 so với FP32
    └── test_quantization_pipeline.py   # 5 unit test kiểm tra báo cáo JSON và các module int8_*
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Lượng Tử Hóa, Đánh Giá và Xuất Mô Hình
```bash
cd draft/edgeguard-app
# Cần CSV CIC-IDS2017 gốc tại tmp/cicids2017/MachineLearningCVE/ (không có trong Git) cho tập kiểm thử mở rộng;
# đường dẫn khác thì truyền --cic-csv. Trên Windows đặt PYTHONUTF8=1 để in tiếng Việt.
python scripts/quantize_int8.py
```
Script tạo 3 phương án trong thư mục tạm không dấu, đánh giá ở batch 1 trên holdout 400 mẫu và tập mở rộng
108,611 luồng, đo lại ở batch 64 và 4096, đo độ trễ xen kẽ 5,000 lượt, rồi chỉ ghi `models/edgeguard_int8.onnx`
khi phương án được chọn đạt mọi tiêu chí. Mô hình xuất ra tái lập được (sha256 trùng giữa các lần chạy).

### Bước 2: Kiểm Thử Tự Động
```bash
python -m pytest tests/test_quantization.py tests/test_quantization_pipeline.py -v
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Viết `scripts/quantize_int8.py`: sao chép mô hình vào thư mục tạm không dấu (`tempfile.mkdtemp()`) trước khi gọi `onnxruntime.quantization`, rồi chép kết quả về `models/`.
- [x] So sánh 3 phương án: dynamic `QUInt8`, static QOperator, static QDQ (dữ liệu hiệu chỉnh lấy từ tập train, không dùng test); chọn phương án theo bảng tiêu chí ở mục 6. Chọn static QDQ (lý do ở mục 8).
- [x] Xuất thành công tệp mô hình tối ưu `models/edgeguard_int8.onnx` theo phương án được chọn.
- [x] Đạt tỷ lệ nén kích thước trọng số ≥ 3x so với FP32 (3.86x); báo cáo riêng kích thước file ONNX (1.97x).
- [x] Đánh giá suy giảm độ chính xác < 1.0% trên holdout 400 mẫu và trên tập kiểm thử mở rộng (107,689 BENIGN, 922 PortScan), báo cáo cả recall và tỷ lệ báo nhầm.
- [x] Đo độ trễ FP32 và INT8 xen kẽ trong cùng một lần chạy (5,000 lượt, báo cáo median), không giả định INT8 nhanh hơn.
- [x] Xác minh tương thích IR Version của ONNX Runtime CPU (IR 8, opset `ai.onnx` 17, ORT 1.31.1).
- [x] Bổ sung unit tests kiểm thử suy luận INT8 tại `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` (17/17 passed).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước trọng số** | **30,408 B** (7,602 tham số float32) | **7,877 B** | Giảm ≥ 3.0x | ✅ 3.86x |
| **Kích thước file ONNX** | **31.66 KB** | **16.07 KB** | Không dùng làm tiêu chí nén | ✅ 1.97x (báo cáo riêng) |
| **Độ chính xác (Accuracy)** | **98.50% (400 mẫu holdout, Recall 99.00%)** | **98.50%** (Recall 99.00%) | Suy giảm < 1.0% | ✅ 0.00 điểm |
| **F1-Score phân loại** | **0.9851 (Test)** | **0.9851** | Suy giảm < 1.0% | ✅ 0.0000 |
| **Recall / báo nhầm trên tập mở rộng** | **0.9870 / 1.03%** (batch 1, 108,611 luồng) | **0.9859 / 0.96%** | Recall giảm < 1.0 điểm, báo nhầm tăng < 0.5 điểm | ✅ recall -0.11 điểm, báo nhầm -0.08 điểm |
| **Độ trễ suy luận (Latency)** | **0.0234 ms/flow** median (p95 0.0533) | **0.0282 ms/flow** median (p95 0.0634) | < 1.50 ms | ✅ (INT8 chậm hơn FP32 khoảng 20%) |
| **Tính nhất quán phân lớp** | 100% | **99.50%** holdout, **99.90%** tập mở rộng | > 98.0% | ✅ |
| **Không phụ thuộc batch** | Như nhau ở batch 1, 64, 4096 | Recall 0.9859, báo nhầm 1,029 ở batch 1, 64, 4096 | Lệch recall < 1.0 điểm, báo nhầm < 0.5 điểm | ✅ (trước khi sửa `normalize_vector`, dynamic trượt: recall 0.8937 ở batch 64) |
| **RAM native của session** | 5.49 MB | 5.82 MB | ≤ 10.0 MB | ✅ |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Output thực tế `python scripts/quantize_int8.py` ngày 16/11/2026 (Windows, ORT 1.31.1, onnx 1.23.2, luồng đơn, batch 1; độ trễ đổi theo tải nền của máy: các lần đo trong ngày cho median FP32 từ 0.019 đến 0.116 ms, INT8 luôn chậm hơn FP32 16 - 22%; chạy sau khi sửa `normalize_vector`):
```text
[1] Dữ liệu: train 1600 (hiệu chỉnh), holdout 400 | ORT 1.31.1, onnx 1.23.2
[2] Tập mở rộng: 108,611 luồng chưa dùng (BENIGN 107,689, PortScan 922), đã kiểm tra 2,000 mẫu cũ khớp từng dòng; 10 luồng có giá trị thô < -1 được cắt về -1
[3] Đã lượng tử hóa 3 phương án: dynamic_quint8, static_qoperator, static_qdq
[4] Phương án          file KB trọng số B    nén     acc      F1 recall mr  FPR mr đồng thuận median ms  gate
    fp32                 31.66     30,408  1.00x  0.9850  0.9851    0.9870  0.0103     1.0000    0.0234  -
    dynamic_quint8       15.61      7,868  3.86x  0.9850  0.9851    0.9870  0.0103     1.0000    0.0404  PASS
    static_qoperator     12.38      7,845  3.88x  0.9850  0.9851    0.9859  0.0096     0.9950    0.0288  PASS
    static_qdq           16.07      7,877  3.86x  0.9850  0.9851    0.9859  0.0096     0.9950    0.0282  PASS
    dynamic_quint8    batch 64: recall 0.9870, FPR 0.01010, batch 4096: recall 0.9870, FPR 0.01030 | không đạt: không có
    static_qoperator  batch 64: recall 0.9859, FPR 0.00956, batch 4096: recall 0.9859, FPR 0.00956 | không đạt: không có
    static_qdq        batch 64: recall 0.9859, FPR 0.00956, batch 4096: recall 0.9859, FPR 0.00956 | không đạt: không có
[5] Đã ghi edgeguard_int8.onnx (static_qdq, 16.07 KB)
[6] Đã lưu phase04_int8_quantization.json
```
- Phân tích chi tiết (sai số theo tầng, so sánh quy tắc chuẩn hóa cũ và mới theo batch, ảnh hưởng của Softmax) ở `notebooks/04_post_training_quantization_int8.ipynb`.
- `edgeguard_int8.onnx` sha256 `5834dfc90aa69aa4b855bee8b95aedeb63991fe58f332e2c1f52a81a8e588a2c`, trùng khi chạy lại và trùng trước/sau khi sửa `normalize_vector`.
- Tập mở rộng, confusion matrix: FP32 `tn 106576, fp 1113, fn 12, tp 910`; INT8 `tn 106660, fp 1029, fn 13, tp 909`. Trước khi sửa `normalize_vector`, FP32 có `fp 1112`: sau bản sửa, 1 trong 10 luồng lỗi chuyển thành báo nhầm (P(PortScan) 0.706), bản INT8 vốn đã báo nhầm luồng đó.
- Với quy tắc chuẩn hóa cũ, recall của dynamic là 0.9870 ở batch 1 nhưng 0.9740 ở batch 8, 0.8937 ở batch 64, 0.6464 ở batch 512, 0.2115 ở batch 4096 (do 10 luồng lỗi mang giá trị tới -1.93e8).
- `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` 17/17 passed; toàn suite 70/70 passed. Thử đột biến: thay `edgeguard_int8.onnx` bằng bản dynamic thì 3 test đỏ (định dạng toán tử, phụ thuộc batch, sha256 trong báo cáo).
- Tập mở rộng có 108,611 luồng thay vì 108,610 như rà soát 14/11: script loại 2,000 mẫu theo chỉ số dòng; có 1 luồng BENIGN trùng đủ 15 đặc trưng với một mẫu PortScan đã lấy, cách loại theo giá trị đặc trưng sẽ bỏ mất luồng này.

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **ĐÃ NGHIỆM THU (PASSED) ngày 16/11/2026, sớm hơn lịch Tuần 5:**
> 1. **Phương án chọn: static QDQ** (activation `QUInt8`, weight `QInt8`, hiệu chỉnh MinMax trên 1,600 mẫu train, giữ nút Softmax ở FP32).
>    - Không chọn dynamic `QUInt8`: scale kích hoạt tính theo từng batch nên kết quả của một luồng phụ thuộc các luồng chạy chung. Trước khi sửa `normalize_vector`, 10 luồng CIC lỗi (giá trị tới -1.93e8) làm recall của dynamic tụt từ 0.9870 (batch 1) xuống 0.8937 (batch 64) và 0.2115 (batch 4096). Sau bản sửa dynamic đạt mọi tiêu chí, nhưng số báo nhầm vẫn đổi theo batch (1,114 ở batch 1, 1,088 ở batch 64), chạy chậm hơn static QDQ khoảng 43% (0.0404 so với 0.0282 ms) và báo nhầm nhiều hơn static (1,114 so với 1,029 trên tập mở rộng) dù bắt thêm 1 luồng PortScan.
>    - Static QOperator và static QDQ cho kết quả phân loại như nhau; chọn QDQ vì chỉ dùng toán tử chuẩn `ai.onnx` (QOperator cần domain `com.microsoft`: `QGemm`, `QLinearSoftmax`) và là định dạng mặc định của `quantize_static`.
>    - Giữ Softmax ở FP32: nếu lượng tử hóa, xác suất ra uint8 bước 1/255, tổng chỉ còn 0.99608 và holdout chỉ còn 23 mức xác suất; bỏ riêng nút Softmax cho tổng đúng bằng 1, 141 mức, không đổi accuracy hay độ trễ. Loại cả nhóm `Conv`/`Gemm` khỏi danh sách lượng tử hóa thì tệ hơn (accuracy 98.00%).
> 2. **Không có lợi về tốc độ:** với mô hình 7,602 tham số, INT8 chậm hơn FP32 khoảng 20% (median 0.0282 so với 0.0234 ms; mọi lần đo trong ngày đều chậm hơn 16 - 22%) vì thêm các nút QuantizeLinear/DequantizeLinear. Lợi ích đo được là trọng số giảm 3.86x. Báo cáo không được viết INT8 "tăng tốc".
> 3. **Chuyển giao cho Phase 06 (Thanh):** nạp `models/edgeguard_int8.onnx` bằng `SessionOptions` luồng đơn như `scripts/int8_runtime.py::make_session`; có thể gom batch vì kết quả không phụ thuộc batch; cảnh báo theo argmax hoặc ngưỡng 0.5, không dùng ngưỡng xác suất mịn vì xác suất INT8 thô hơn FP32 (141 so với 384 mức trên holdout). F1 trên tập mở rộng chỉ khoảng 0.62 ở cả FP32 lẫn INT8 vì lớp lệch nặng (1,113 báo nhầm so với 910 phát hiện đúng ở FP32); luật cảnh báo phải tính điều này (chi tiết ở Phase 06).
> 4. **Đã sửa lỗi chuẩn hóa từ Phase 02 (16/11/2026):** `FlowExtractor.normalize_vector` từng giữ nguyên số âm, nên 10 luồng CIC có `flow_duration`, `flow_byts_s`, `flow_pkts_s` hoặc `flow_iat_mean` âm đi vào mô hình với giá trị tới -1.93e8. Hàm nay cắt giá trị < -1 về -1 (`NEGATIVE_FLOOR`), cùng mức với -inf và giữ giá trị đánh dấu -1 của `init_bwd_win_byts`. Không chọn log có dấu vì cách đó đổi -1 thành -0.693 trên toàn bộ dữ liệu huấn luyện mà luồng lỗi vẫn ra giá trị -19 mô hình chưa từng thấy. Train và holdout không có giá trị < -1, nên huấn luyện lại bằng `scripts/train_baseline_fp32.py` cho mô hình FP32 trùng từng byte (sha256 `9c22c5b2…`) và metrics trùng hoàn toàn trừ độ trễ; lượng tử hóa lại cũng cho INT8 trùng từng byte.
> 5. **Chuyển giao cho Phase 07:** số đo A/B ở đây là độ trễ riêng phần suy luận trên máy phát triển; RAM, CPU nền và thông lượng toàn pipeline vẫn đo trong `scripts/measure_latency.py`.
