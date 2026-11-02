---
phase: "01"
title: "Khảo Sát & Phân Bố Nhãn Tập Dữ Liệu CIC-IDS2017"
status: in-progress
priority: P0
effort: "4h"
sprint: "Sprint 1 (22/10/2026 - 28/10/2026)"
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
    └── run_feature_ablation.py         # Script kiểm định dữ liệu
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Khảo sát & Phân tích Khám phá Dữ liệu (EDA)
Thực thi phân tích phân bố dữ liệu qua script hoặc Jupyter Notebook:
```bash
cd draft/edgeguard-app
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

- [x] Thu thập thành công mẫu lưu lượng mạng chuẩn CIC-IDS2017 (Friday PortScan).
- [x] Xây dựng notebook phân tích dữ liệu khám phá `01_eda_cicids2017_flow_analysis.ipynb`.
- [x] Lọc sạch tập dữ liệu: loại bỏ 100% giá trị rỗng (`NaN`) và giá trị vô hạn (`inf`).
- [x] Cân bằng phân bố nhãn tỷ lệ 1:1 (1,000 Benign vs 1,000 PortScan).
- [x] Đảm bảo dung lượng tệp dữ liệu xử lý nhẹ (< 1MB) và không vi phạm quy định Git size.

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng yêu cầu | Kết quả thực tế | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Quy mô tập dữ liệu** | ≥ 1,500 mẫu | **2,000 mẫu luồng mạng** | 🟡 IN PROGRESS |
| **Tỷ lệ phân bố nhãn** | Cân bằng 45% - 55% | **50.0% Benign / 50.0% PortScan** | 🟡 IN PROGRESS |
| **Tỷ lệ giá trị lỗi (NaN / Inf)** | 0% | **0 lỗi (100% dữ liệu sạch)** | 🟡 IN PROGRESS |
| **Dung lượng tệp dữ liệu** | < 5.0 MB | **0.24 MB (`features_15_dim.csv`)** | 🟡 IN PROGRESS |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Output kiểm tra tệp dữ liệu tại `draft/edgeguard-app/data/processed/features_15_dim.csv`:
```text
Dataset Shape: (2000, 16)
Label Distribution:
  0 (BENIGN)         : 1000
  1 (ATTACK_PORTSCAN): 1000
Data Quality Audit:
  Total NaN values   : 0
  Total Inf values   : 0
  Data Types         : float64 (15 features) + int64 (1 label)
  Memory Usage       : ~250.1 KB
[STATUS] Dữ liệu đang được sàng lọc và chuẩn hóa phục vụ Phase 02.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> 🟡 **TIẾN ĐỘ THỰC HIỆN (Sprint 1 - 22/10/2026 - 28/10/2026):**
> 1. **Tiến độ hiện tại:** Đang khảo sát tập dữ liệu CIC-IDS2017 (Friday PortScan), thiết lập cấu trúc lưu trữ dữ liệu tại `draft/edgeguard-app/data/` và hoàn thiện phân tích khám phá EDA.
> 2. **Kế hoạch tiếp theo:** Hoàn tất nghiệm thu phân bố nhãn 1:1 và chuẩn bị bàn giao dữ liệu sạch cho Phase 02 (Kỹ nghệ đặc trưng).
