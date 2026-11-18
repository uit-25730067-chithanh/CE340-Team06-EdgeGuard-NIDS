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
│   ├── edgeguard_int8.onnx             # Model INT8 dynamic QUInt8 (15.61 KB, trọng số 7,868 B, giảm 3.86x)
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
    ├── test_quantization.py            # 13 unit test kiểm tra mô hình INT8 so với FP32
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
- [x] So sánh 3 phương án: dynamic `QUInt8`, static QOperator, static QDQ (dữ liệu hiệu chỉnh lấy từ tập train, không dùng test); chọn phương án theo bảng tiêu chí ở mục 6. Chọn dynamic `QUInt8` (lý do ở mục 8, thí nghiệm ở notebook mục 7).
- [x] Xuất thành công tệp mô hình tối ưu `models/edgeguard_int8.onnx` theo phương án được chọn.
- [x] Đạt tỷ lệ nén kích thước trọng số ≥ 3x so với FP32 (3.86x); báo cáo riêng kích thước file ONNX (2.03x).
- [x] Đánh giá suy giảm độ chính xác < 1.0% trên holdout 400 mẫu và trên tập kiểm thử mở rộng (107,689 BENIGN, 922 PortScan), báo cáo cả recall và tỷ lệ báo nhầm.
- [x] Đo độ trễ FP32 và INT8 xen kẽ trong cùng một lần chạy (5,000 lượt, báo cáo median), không giả định INT8 nhanh hơn.
- [x] Xác minh tương thích IR Version của ONNX Runtime CPU (IR 8, opset `ai.onnx` 17, ORT 1.31.1).
- [x] Bổ sung unit tests kiểm thử suy luận INT8 tại `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` (18/18 passed).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí kỹ thuật | Baseline (FP32) | Optimized (INT8) | Ngưỡng cam kết CE340 | Đánh giá |
| :--- | :---: | :---: | :---: | :---: |
| **Kích thước trọng số** | **30,408 B** (7,602 tham số float32) | **7,868 B** | Giảm ≥ 3.0x | ✅ 3.86x |
| **Kích thước file ONNX** | **31.66 KB** | **15.61 KB** | Không dùng làm tiêu chí nén | ✅ 2.03x (báo cáo riêng) |
| **Độ chính xác (Accuracy)** | **98.50% (400 mẫu holdout, Recall 99.00%)** | **98.50%** (Recall 99.00%) | Suy giảm < 1.0% | ✅ 0.00 điểm |
| **F1-Score phân loại** | **0.9851 (Test)** | **0.9851** | Suy giảm < 1.0% | ✅ 0.0000 |
| **Recall / báo nhầm trên tập mở rộng** | **0.9870 / 1.03%** (batch 1, 108,611 luồng) | **0.9870 / 1.03%** | Recall giảm < 1.0 điểm, báo nhầm tăng < 0.5 điểm | ✅ recall 0.00 điểm, báo nhầm +1 luồng (+0.001 điểm) |
| **Độ trễ suy luận (Latency)** | **0.0156 ms/flow** median (p95 0.0337) | **0.0268 ms/flow** median (p95 0.0556) | < 1.50 ms | ✅ (INT8 chậm hơn FP32 khoảng 1.7 lần) |
| **Tính nhất quán phân lớp** | 100% | **100%** holdout, **99.97%** tập mở rộng | > 98.0% | ✅ |
| **Phụ thuộc batch** | Như nhau ở batch 1, 64, 4096 | Recall 0.9870 ở mọi batch; báo nhầm 1,114 (batch 1), 1,088 (batch 64), 1,109 (batch 4096) | Lệch recall < 1.0 điểm, báo nhầm < 0.5 điểm | ✅ lệch báo nhầm tối đa 0.024 điểm (trước khi sửa `normalize_vector`: recall 0.8937 ở batch 64, trượt) |
| **RAM native của session** | 5.49 MB | 6.05 MB | ≤ 10.0 MB | ✅ |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Output thực tế `python scripts/quantize_int8.py` ngày 16/11/2026 (Windows, ORT 1.31.1, onnx 1.23.2, luồng đơn, batch 1; độ trễ đổi theo tải nền của máy: các lần đo trong ngày cho median FP32 từ 0.015 đến 0.116 ms; bản dynamic luôn chậm hơn FP32 1.5 - 1.7 lần, bản static khoảng 1.2 lần; chạy sau khi sửa `normalize_vector` và đổi phương án mặc định sang dynamic):
```text
[1] Dữ liệu: train 1600 (hiệu chỉnh), holdout 400 | ORT 1.31.1, onnx 1.23.2
[2] Tập mở rộng: 108,611 luồng chưa dùng (BENIGN 107,689, PortScan 922), đã kiểm tra 2,000 mẫu cũ khớp từng dòng; 10 luồng có giá trị thô < -1 được cắt về -1
[3] Đã lượng tử hóa 3 phương án: dynamic_quint8, static_qoperator, static_qdq
[4] Phương án          file KB trọng số B    nén     acc      F1 recall mr  FPR mr đồng thuận median ms  gate
    fp32                 31.66     30,408  1.00x  0.9850  0.9851    0.9870  0.0103     1.0000    0.0156  -
    dynamic_quint8       15.61      7,868  3.86x  0.9850  0.9851    0.9870  0.0103     1.0000    0.0268  PASS
    static_qoperator     12.38      7,845  3.88x  0.9850  0.9851    0.9859  0.0096     0.9950    0.0195  PASS
    static_qdq           16.07      7,877  3.86x  0.9850  0.9851    0.9859  0.0096     0.9950    0.0192  PASS
    dynamic_quint8    batch 64: recall 0.9870, FPR 0.01010, batch 4096: recall 0.9870, FPR 0.01030 | không đạt: không có
    static_qoperator  batch 64: recall 0.9859, FPR 0.00956, batch 4096: recall 0.9859, FPR 0.00956 | không đạt: không có
    static_qdq        batch 64: recall 0.9859, FPR 0.00956, batch 4096: recall 0.9859, FPR 0.00956 | không đạt: không có
[5] Đã ghi edgeguard_int8.onnx (dynamic_quint8, 15.61 KB)
[6] Đã lưu phase04_int8_quantization.json
```
- Phân tích chi tiết (sai số theo tầng, so sánh quy tắc chuẩn hóa cũ và mới theo batch, ảnh hưởng của Softmax, 4 thí nghiệm so sánh để chọn phương án) ở `notebooks/04_post_training_quantization_int8.ipynb`.
- `edgeguard_int8.onnx` sha256 `766ac504598153b655748654c10ab1afcd6306c290ea174a06434c479f1d6ddd`, trùng khi tạo lại trong notebook.
- Tập mở rộng, confusion matrix: FP32 `tn 106576, fp 1113, fn 12, tp 910`; INT8 dynamic `tn 106575, fp 1114, fn 12, tp 910`; static QDQ (không chọn) `tn 106660, fp 1029, fn 13, tp 909`. Trước khi sửa `normalize_vector`, FP32 có `fp 1112`: sau bản sửa, 1 trong 10 luồng lỗi chuyển thành báo nhầm (P(PortScan) khoảng 0.7) ở cả FP32 lẫn bản dynamic.
- Với quy tắc chuẩn hóa cũ, recall của dynamic là 0.9870 ở batch 1 nhưng 0.9740 ở batch 8, 0.8937 ở batch 64, 0.6464 ở batch 512, 0.2115 ở batch 4096 (do 10 luồng lỗi mang giá trị tới -1.93e8).
- `tests/test_quantization.py` và `tests/test_quantization_pipeline.py` 18/18 passed; toàn suite 71/71 passed. Thử đột biến: thay `edgeguard_int8.onnx` bằng bản static QDQ thì 2 test đỏ (cấu trúc đồ thị, sha256 trong báo cáo); bỏ dòng cắt về -1 trong `normalize_vector` thì 2 test đỏ (luồng lỗi chạy chung batch, quy tắc chuẩn hóa).
- Tập mở rộng có 108,611 luồng thay vì 108,610 như rà soát 14/11: script loại 2,000 mẫu theo chỉ số dòng; có 1 luồng BENIGN trùng đủ 15 đặc trưng với một mẫu PortScan đã lấy, cách loại theo giá trị đặc trưng sẽ bỏ mất luồng này.

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **ĐÃ NGHIỆM THU (PASSED) ngày 16/11/2026, sớm hơn lịch Tuần 5:**
> 1. **Phương án chọn: dynamic `QUInt8`** (`quantize_dynamic`: trọng số Conv và Gemm `uint8` per-tensor có zero point, scale activation tính lúc chạy, bias và Softmax giữ FP32). Sau khi sửa `normalize_vector`, cả 3 phương án đạt mọi tiêu chí và khác biệt nhỏ; căn cứ chọn lấy từ 4 thí nghiệm ở notebook mục 7.
>    - Bám FP32 sát nhất: đồng thuận nhãn 100% trên holdout và 99.97% trên tập mở rộng (static 99.50% và 99.90%); trên 600 luồng `nmap -sS` dựng bằng Scapy với RTT ngẫu nhiên, 1 luồng khác nhãn FP32 so với 26 của static.
>    - Xác suất gần mịn như FP32 (102,423 so với 437 mức của static trên tập mở rộng), thuận cho việc chọn ngưỡng ở Phase 06: ở ngưỡng 0.7 recall 0.9783 (static 0.9664, FP32 0.9859); ở ngưỡng 0.99 thì static gần FP32 hơn (0.9620 so với 0.9534, FP32 0.9631).
>    - SQNR trọng số cao hơn static ở cả 4 tensor (ví dụ tầng Gemm lớn nhất 34.0 so với 33.5 dB) vì `uint8` có zero point dùng khít dải [min, max].
>    - Không cần dữ liệu hiệu chỉnh; bản static đổi số báo nhầm từ 1,029 đến 1,059 tùy tập và phương pháp hiệu chỉnh, và hiệu chỉnh bằng 100 mẫu làm accuracy holdout giảm 0.25 điểm ở 4/5 lần thử.
>    - Khớp đề cương chi tiết, thuyết minh đề tài và kế hoạch Tuần 5 (Post-Training Dynamic Quantization, `QUInt8`).
>    - Đánh đổi đã chấp nhận: chậm hơn FP32 khoảng 1.5 - 1.7 lần và hơn static khoảng 1.4 lần; số báo nhầm đổi theo kích thước batch (1,088 đến 1,114) nên engine phải suy luận từng luồng; nhạy với đầu vào cực lớn (trước bản sửa, recall tụt còn 0.2115 ở batch 4096), nay chặn bằng `NEGATIVE_FLOOR` và test `test_int8_corrupt_flow_does_not_change_other_flows_in_batch`; báo nhầm nhiều hơn static (1,114 so với 1,029) nhưng con số thấp hơn của static là độ lệch khỏi FP32 và phụ thuộc tập hiệu chỉnh.
>    - Lệch phân phối giả lập (notebook 7.4) không nghiêng hẳn bên nào: tổng số nhãn đổi so với FP32 qua 5 kịch bản là 184 (dynamic) và 222 (static); static kém rõ khi thời gian luồng x0.1 (recall 0.5401 so với 0.6063 của dynamic và 0.6085 của FP32).
>    - Lịch sử quyết định: bản đầu của PR #23 chọn static QDQ với lý do kết quả không phụ thuộc batch, nhanh hơn và báo nhầm ít hơn. Hai lý do đầu chủ yếu đến từ lỗi `normalize_vector` đã sửa và tốc độ đều xa ngưỡng 1.5 ms, lý do thứ ba là độ lệch khỏi FP32, nên ngày 16/11/2026 đổi sang dynamic.
>    - Với 2 bản static: giữ Softmax ở FP32 (lượng tử hóa Softmax làm tổng xác suất còn 0.99608 và holdout chỉ còn 23 mức); QDQ chỉ dùng toán tử chuẩn `ai.onnx`, QOperator cần domain `com.microsoft`.
> 2. **Không có lợi về tốc độ:** với mô hình 7,602 tham số, INT8 dynamic chậm hơn FP32 (median 0.0268 so với 0.0156 ms) vì thêm bước lượng tử hóa activation lúc chạy. Lợi ích đo được là trọng số giảm 3.86x. Báo cáo không được viết INT8 "tăng tốc".
> 3. **Chuyển giao cho Phase 06 (Thanh):** nạp `models/edgeguard_int8.onnx` bằng `SessionOptions` luồng đơn như `scripts/int8_runtime.py::make_session` và gọi mô hình từng luồng một (batch 1), vì scale activation tính theo batch; chọn ngưỡng trên đầu ra của chính `edgeguard_int8.onnx`. F1 trên tập mở rộng chỉ khoảng 0.62 ở cả FP32 lẫn INT8 vì lớp lệch nặng (1,114 báo nhầm so với 910 phát hiện đúng ở bản dynamic); luật cảnh báo phải tính điều này (chi tiết ở Phase 06).
> 4. **Đã sửa lỗi chuẩn hóa từ Phase 02 (16/11/2026):** `FlowExtractor.normalize_vector` từng giữ nguyên số âm, nên 10 luồng CIC có `flow_duration`, `flow_byts_s`, `flow_pkts_s` hoặc `flow_iat_mean` âm đi vào mô hình với giá trị tới -1.93e8. Hàm nay cắt giá trị < -1 về -1 (`NEGATIVE_FLOOR`), cùng mức với -inf và giữ giá trị đánh dấu -1 của `init_bwd_win_byts`. Không chọn log có dấu vì cách đó đổi -1 thành -0.693 trên toàn bộ dữ liệu huấn luyện mà luồng lỗi vẫn ra giá trị -19 mô hình chưa từng thấy. Train và holdout không có giá trị < -1, nên huấn luyện lại bằng `scripts/train_baseline_fp32.py` cho mô hình FP32 trùng từng byte (sha256 `9c22c5b2…`) và metrics trùng hoàn toàn trừ độ trễ; bản INT8 dynamic không dùng dữ liệu khi lượng tử hóa nên không bị ảnh hưởng.
> 5. **Rủi ro mô hình cần kiểm chứng ở Phase 07:** trên luồng `nmap -sS` dựng bằng Scapy (notebook 7.2), cả FP32 lẫn INT8 phát hiện 100% quét cổng đóng khi RTT ≤ 1 ms nhưng 0% khi RTT ≥ 10 ms (cổng mở: 0% ở 100 ms). Đây là giới hạn của mô hình FP32, không do lượng tử hóa; Wi-Fi thường có RTT vài đến vài chục ms nên cần đo bằng `nmap` thật qua Wi-Fi.
> 6. **Chuyển giao cho Phase 07:** số đo A/B ở đây là độ trễ riêng phần suy luận trên máy phát triển; RAM, CPU nền và thông lượng toàn pipeline vẫn đo trong `scripts/measure_latency.py`.
