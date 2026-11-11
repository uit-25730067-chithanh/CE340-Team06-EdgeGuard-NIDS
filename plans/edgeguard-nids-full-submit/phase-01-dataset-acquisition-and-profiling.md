---
phase: "01"
title: "Khảo Sát & Phân Bố Nhãn Tập Dữ Liệu CIC-IDS2017"
status: passed
priority: P0
effort: "4h"
sprint: "Sprint 1 (29/10/2026 - 04/11/2026 | Tuần 2)"
owner: "Bùi Thị Mỷ Cẩm (lead) & Đặng Chí Thanh"
dependencies: ["00"]
---

# Phase 01: Khảo Sát & Phân Bố Nhãn Tập Dữ Liệu CIC-IDS2017

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 00: Scaffold Môi Trường, Công Cụ & Thiết Lập Kho Lưu Trữ Cơ Sở](./phase-00-env-and-repo-scaffold.md)  
> **Phase tiếp theo:** [Phase 02: Kỹ Nghệ Đặc Trưng Luồng Mạng & Chuẩn Hóa Log1p](./phase-02-feature-engineering-and-pipeline.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 01 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Thu thập tệp PCAP / CSV lưu lượng mạng từ bộ dữ liệu chuẩn quốc tế `CIC-IDS2017` (phần lưu lượng Friday-WorkingHours).<br>- Phân tích khám phá dữ liệu (Exploratory Data Analysis - EDA) trên Jupyter Notebook `01_eda_cicids2017_flow_analysis.ipynb`.<br>- Lọc và cân bằng phân bố nhãn 2 lớp: `BENIGN` (1,000 mẫu) và `PortScan` (1,000 mẫu) nhằm triệt tiêu hiện tượng lệch nhãn (Class Imbalance). | 50% |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Thiết lập cấu trúc lưu trữ dữ liệu tinh gọn tại `draft/edgeguard-app/data/`, đảm bảo không commit file PCAP thô >50MB vào Git.<br>- Kiểm tra tính toàn vẹn của dữ liệu số hóa, xác thực không chứa giá trị vô cực (`inf`) hoặc giá trị rỗng (`NaN`).<br>- Soạn thảo từ điển dữ liệu (Data Dictionary) cho các trường thông tin lưu lượng mạng. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Bối cảnh tập dữ liệu CIC-IDS2017
Tập dữ liệu **CIC-IDS2017** do Viện An ninh Mạng Canada (Canadian Institute for Cybersecurity) công bố là tiêu chuẩn vàng trong nghiên cứu phát hiện xâm nhập mạng. Bộ dữ liệu chứa lưu lượng mạng thực tế bao gồm cả lưu lượng người dùng thông thường và các hành vi tấn công mạng phổ biến. Đối với bài toán Wi-Fi Cafe Guard của đồ án CE340, nhóm tập trung khai thác kịch bản tấn công **PortScan** (quét cổng do thám máy trạm cá nhân qua giao thức TCP/UDP).

### 2.2. Mục tiêu kỹ thuật
- Trích xuất tập dữ liệu mẫu chuẩn gồm **2,000 luồng mạng** (1,000 BENIGN và 1,000 PortScan).
- Kiểm tra phân bố thống kê của các trường dữ liệu quan trọng: `Flow Duration`, `Total Fwd Packets`, `Packet Length Std`, `SYN Flag Count`.
- Loại bỏ toàn bộ các hàng dữ liệu chứa giá trị bất thường (`NaN`, `Infinity`) trước khi chuyển sang giai đoạn kỹ nghệ đặc trưng.

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
draft/edgeguard-app/
├── data/
│   ├── processed/
│   │   └── features_15_dim.csv         # Dữ liệu 2,000 mẫu sau khi lọc sạch
│   └── README.md                       # Bảng từ điển dữ liệu luồng mạng
├── notebooks/
│   └── 01_eda_cicids2017_flow_analysis.ipynb # Notebook phân tích phân bố nhãn
└── scripts/
    ├── prepare_dataset.py              # Lọc, loại trùng, lấy mẫu cân bằng, ánh xạ 15 đặc trưng
    └── validate_dataset.py             # Kiểm định ma trận nghiệm thu Phase 01
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 0: Sinh tập dữ liệu từ CIC-IDS2017
CSV gốc (khoảng 77 MB) không đưa vào Git. Tải `MachineLearningCSV.zip` (nguồn và trích dẫn xem `draft/edgeguard-app/data/README.md`), giải nén lấy `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv`:
```bash
cd draft/edgeguard-app
python scripts/prepare_dataset.py --src <đường dẫn file CSV Friday PortScan>
python scripts/validate_dataset.py
```

### Bước 1: Khảo sát & Phân tích Khám phá Dữ liệu (EDA)
Thực thi phân tích phân bố dữ liệu qua script hoặc Jupyter Notebook:
```bash
python3 -c "
import pandas as pd
df = pd.read_csv('data/processed/features_15_dim.csv')
print(f'Dataset Shape: {df.shape}')
print(df['label'].value_counts())
"
```

### Bước 2: Kiểm Tra Giá Trị Rỗng (NaN) & Vô Cực (Inf)
```bash
python3 -c "
import pandas as pd, numpy as np
df = pd.read_csv('data/processed/features_15_dim.csv')
nan_count = df.isna().sum().sum()
inf_count = np.isinf(df.select_dtypes(include=np.number)).sum().sum()
print(f'Total NaN: {nan_count}, Total Inf: {inf_count}')
assert nan_count == 0 and inf_count == 0, 'Data contains invalid values!'
"
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Thu thập thành công mẫu lưu lượng mạng chuẩn CIC-IDS2017 (Friday PortScan), bản mirror Hugging Face, đối chiếu số dòng với số liệu công bố (286,467 luồng).
- [x] Xây dựng notebook phân tích dữ liệu khám phá `01_eda_cicids2017_flow_analysis.ipynb` (đã thực thi bằng nbconvert ngày 04/11/2026, 6/6 ô code có output, không lỗi).
- [x] Lọc sạch tập dữ liệu: loại bỏ 100% giá trị rỗng (`NaN`) và giá trị vô hạn (`inf`).
- [x] Cân bằng phân bố nhãn tỷ lệ 1:1 (1,000 Benign vs 1,000 PortScan).
- [x] Đảm bảo dung lượng tệp dữ liệu xử lý nhẹ (0.16 MB) và không vi phạm quy định Git size.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng yêu cầu | Kết quả thực tế | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Quy mô tập dữ liệu** | ≥ 1,500 mẫu | **2,000 mẫu luồng mạng** | [x] PASSED |
| **Tỷ lệ phân bố nhãn** | Cân bằng 45% - 55% | **50.0% Benign / 50.0% PortScan** | [x] PASSED |
| **Tỷ lệ giá trị lỗi (NaN / Inf)** | 0% | **0 lỗi (100% dữ liệu sạch)** | [x] PASSED |
| **Dung lượng tệp dữ liệu** | < 5.0 MB | **0.16 MB (`features_15_dim.csv`)** | [x] PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Output thực tế khi chạy `python scripts/prepare_dataset.py` rồi `python scripts/validate_dataset.py` (04/11/2026, seed 42, chạy lại cho file giống hệt):
```text
[1] Dòng gốc: 286,467 | cột: 79
    Nhãn gốc: {'PortScan': 158930, 'BENIGN': 127537}
[2] Dòng chứa NaN/Inf bị loại: 371
[3] Dòng trùng bị loại: 175,485 | còn lại: 110,611
    Nhãn còn lại: {'BENIGN': 108689, 'PortScan': 1922}
[4] Đã ghi features_15_dim.csv: shape (2000, 16), 0.16 MB

Dataset Shape: (2000, 16)
Label Distribution:
  0 (BENIGN): 1000
  1 (ATTACK_PORTSCAN): 1000
Total NaN: 0, Total Inf: 0
File size: 0.16 MB | Duplicate rows: 0
  [PASSED] Schema 15 đặc trưng + label
  [PASSED] Quy mô >= 1500 mẫu
  [PASSED] Cân bằng nhãn 45%-55% (lớp nhỏ nhất 50.0%)
  [PASSED] NaN = 0 và Inf = 0
  [PASSED] Dung lượng < 5.0 MB
```

Lưu ý dữ liệu cho các phase sau:
- Sau khi loại dòng trùng trên 15 đặc trưng, PortScan chỉ còn 1,922 vector duy nhất (từ 158,930 luồng). Lấy 1,000 mẫu là gần một nửa tập duy nhất, cần tách train/test trước khi chuẩn hóa ở Phase 02.
- Cờ TCP bất thường (đo trên toàn bộ file Friday PortScan, 158,804 luồng PortScan và 127,292 luồng BENIGN sau khi loại NaN/Inf): 100% luồng PortScan có `syn_flag_cnt` = 0 (BENIGN: 4.7% luồng có SYN = 1), `ACK Flag Count` = 0.000 (BENIGN: 0.277) và `PSH Flag Count` = 1.000 (BENIGN: 0.239). `syn_flag_cnt` vì vậy có thông tin nhưng đảo chiều so với mô tả trong `draft/edgeguard-app/data/README.md` và `docs/`. Nguyên nhân (nghi do cách CICFlowMeter gán cờ) chưa kiểm chứng. Nếu mô hình học theo các cờ này, gói tin thật do Scapy tính ở Phase 05 có thể lệch phân phối. Cần đánh giá ở Phase 02 (ablation).
- `init_bwd_win_byts` chứa giá trị -1 (585 trong 2,000 mẫu) và cũng có giá trị 0 thật (392 mẫu). `log1p(-1)` ra `-inf`, còn `clip(lower=0)` làm -1 trùng với 0. Cần xử lý riêng trước log1p ở Phase 02. Chỉ 22.6% luồng có -1 trên toàn file có `tot_bwd_pkts` = 0, nên nguyên nhân của giá trị -1 chưa rõ.

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **NGHIỆM THU (04/11/2026, hoàn thành đúng hạn Milestone M2 Sprint 1):**
> 1. **Kết quả đạt được:** Sinh `features_15_dim.csv` (2,000 mẫu, 1:1) từ CIC-IDS2017 Friday PortScan bằng `scripts/prepare_dataset.py`, kiểm định bằng `scripts/validate_dataset.py`, có notebook EDA.
> 2. **Thay thế dữ liệu mẫu cũ:** `data/raw/cicids2017_sample_flows.csv` (300 dòng) không phải dữ liệu CIC-IDS2017 thật (tổng byte không nguyên, 296/300 dòng có độ dài trung bình không bằng tổng chia số gói), không dùng cho huấn luyện.
> 3. **Chỉ dẫn cho Agent tiếp theo:** Phase 02 đọc `data/processed/features_15_dim.csv`, tách train/test trước khi chuẩn hóa log1p, và đánh giá lại `syn_flag_cnt`.
