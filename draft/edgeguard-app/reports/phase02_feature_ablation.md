# Phase 02: Ablation Chọn Lọc Đặc Trưng và Đánh Giá Lại Cờ TCP

Phụ trách: Bùi Thị Mỷ Cẩm (`25730013`). Script: `scripts/run_feature_ablation.py`. Ngày chạy: 10/11/2026.

## 1. Mục tiêu

- So sánh tập 15 đặc trưng biên (`FEATURE_NAMES_15` trong `src/config.py`) với toàn bộ 78 đặc trưng CICFlowMeter và các tập nhỏ hơn.
- Thực hiện hai việc chuyển giao từ Phase 01: tách train/test trước khi chuẩn hóa, và đánh giá lại `syn_flag_cnt`.

## 2. Dữ liệu và phương pháp

- Dữ liệu: CIC-IDS2017 `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv` (286,467 luồng, 78 cột số). Script tái tạo đúng 2,000 dòng của Phase 01 (cùng bước lọc NaN/Inf, loại trùng, lấy mẫu seed 42) nhưng giữ đủ 78 cột, rồi tự kiểm tra 15 cột trùng khớp với `data/processed/features_15_dim.csv`. Kiểm tra này đạt.
- Chuẩn hóa: cùng quy tắc với `FlowExtractor.normalize_vector` ở PR #10, tức `log1p(x)` cho `x ≥ 0` và giữ nguyên giá trị âm (`init_bwd_win_byts = -1`). Biến đổi này không có tham số học từ dữ liệu, nên không gây rò rỉ dù áp dụng trước hay sau khi tách.
- Tách dữ liệu: kiểm định chéo 5 fold phân tầng (seed 42) cho bảng so sánh, cộng một holdout 80/20 phân tầng cho độ quan trọng đặc trưng và kiểm tra cờ TCP. Mọi bước có học tham số (Random Forest, chọn Minimal-4D) chỉ chạy trên phần train.
- Mô hình: Random Forest (200 cây) và MLP 2 lớp ẩn (32, 16). MLP đại diện cho mô hình nơ-ron, chưa phải 1D-CNN của Phase 03.
- Cấu hình:
  - `Full-78D`: toàn bộ 78 cột.
  - `Edge-15D`: 15 đặc trưng hiện tại.
  - `Edge-14D-noSYN`: bỏ `syn_flag_cnt`.
  - `Edge-13D-noFlags`: bỏ `syn_flag_cnt` và `ack_flag_cnt`.
  - `Minimal-4D`: 4 đặc trưng có độ quan trọng cao nhất trong 15-D, chọn lại trong từng fold. Cả 5 fold đều chọn `fwd_pkt_len_mean`, `totlen_fwd_pkts`, `bwd_pkt_len_mean`, `totlen_bwd_pkts`.

## 3. Kết quả kiểm định chéo 5 fold

Số liệu đầy đủ: `reports/ablation_study_feature_selection.csv`.

| Cấu hình | Số đặc trưng | F1 Random Forest | F1 MLP |
| :--- | :---: | :---: | :---: |
| Full-78D | 78 | 0.9955 ± 0.0052 | 0.9945 ± 0.0041 |
| Edge-15D | 15 | 0.9955 ± 0.0041 | 0.9885 ± 0.0060 |
| Edge-14D-noSYN | 14 | 0.9950 ± 0.0040 | 0.9925 ± 0.0031 |
| Edge-13D-noFlags | 13 | 0.9940 ± 0.0042 | 0.9783 ± 0.0114 |
| Minimal-4D | 4 | 0.9634 ± 0.0065 | 0.9580 ± 0.0080 |

Nhận xét:

- Giảm từ 78 xuống 15 đặc trưng không làm giảm F1 với Random Forest. Với MLP, F1 giảm 0.6 điểm phần trăm, chênh lệch nằm trong khoảng 1 độ lệch chuẩn giữa các fold.
- Bỏ `syn_flag_cnt` không làm giảm F1 (MLP còn tăng nhẹ lên 0.9925).
- Bỏ thêm `ack_flag_cnt` làm F1 của MLP giảm khoảng 1 điểm phần trăm so với 15-D, Random Forest gần như không đổi.
- Minimal-4D chỉ dùng đặc trưng độ dài gói tin: recall vẫn cao (0.998) nhưng precision giảm còn khoảng 0.93, tức báo động nhầm nhiều hơn.

## 4. Độ quan trọng đặc trưng trên 78-D

Hình: `reports/figures/feature_importance_top15.png`. Bảng đầy đủ: `reports/feature_importance_full78.csv`.

- Top-15 theo Random Forest (train 1,600 mẫu) chỉ trùng 5/15 với Edge-15D: `Fwd Packet Length Mean` (hạng 1), `Total Length of Fwd Packets` (5), `Bwd Packet Length Mean` (7), `Total Length of Bwd Packets` (13), `ACK Flag Count` (15).
- Phần lớn các đặc trưng còn lại trong top-15 là biến thể của cùng một thông tin độ dài gói (`Average Packet Size`, `Avg Fwd Segment Size`, `Subflow Fwd Bytes`, `Packet Length Mean`...). Vì vậy độ trùng thấp không có nghĩa tập 15-D thiếu thông tin, như bảng ở mục 3 cho thấy.
- `SYN Flag Count` xếp hạng 66/78 (độ quan trọng 0.000024). `PSH Flag Count` xếp hạng 9 nhưng không thuộc 15-D; cờ này có cùng dạng bất thường ở mục 5 (Phase 01 ghi nhận PortScan có PSH = 1 ở 100% luồng).

## 5. Đánh giá lại cờ TCP (`syn_flag_cnt`, `ack_flag_cnt`)

Phân bố trong 2,000 mẫu: luồng PortScan có `syn_flag_cnt = 0` ở 100% mẫu và `ack_flag_cnt = 1` ở 3.8% mẫu; luồng BENIGN có SYN = 1 ở 3.3% và ACK = 1 ở 20.9% mẫu.

Với quét SYN thật (`nmap -sS`), gói đầu tiên của luồng luôn mang cờ SYN, và cổng đóng trả về RST-ACK. Khi `FlowExtractor` tự đếm cờ trên gói tin thật, luồng quét sẽ có SYN ≥ 1 và thường ACK ≥ 1, ngược với dữ liệu huấn luyện. Script mô phỏng điều này bằng cách gán giá trị cờ cho các luồng PortScan trong tập test (400 mẫu, mô hình huấn luyện trên dữ liệu CIC gốc).

Số liệu đầy đủ: `reports/ablation_tcp_flag_stress_test.csv`. Recall phát hiện PortScan:

| Cấu hình | Mô hình | CIC gốc | PortScan SYN=1 | PortScan SYN=1, ACK=1 |
| :--- | :--- | :---: | :---: | :---: |
| Edge-15D | Random Forest | 0.995 | 0.995 | 0.860 |
| Edge-15D | MLP | 0.990 | 0.935 | 0.780 |
| Edge-14D-noSYN | Random Forest | 0.995 | 0.995 | 0.875 |
| Edge-14D-noSYN | MLP | 0.990 | 0.990 | 0.820 |
| Edge-13D-noFlags | Random Forest | 0.990 | 0.990 | 0.990 |
| Edge-13D-noFlags | MLP | 0.965 | 0.965 | 0.965 |

Nhận xét:

- Mô hình nơ-ron dùng 15-D phụ thuộc vào đặc điểm "PortScan không có SYN" của CIC-IDS2017: chỉ cần SYN = 1, recall của MLP giảm từ 0.990 xuống 0.935. Random Forest không bị ảnh hưởng vì gần như không dùng SYN (hạng 66).
- `ack_flag_cnt` gây sụt giảm lớn hơn: recall còn 0.78 đến 0.875 với mọi cấu hình còn giữ ACK.
- Chỉ Edge-13D-noFlags giữ nguyên recall trong cả ba kịch bản, đổi lại F1 của MLP trên dữ liệu CIC gốc thấp hơn khoảng 1 điểm phần trăm.

## 6. Kết luận và đề xuất cho nhóm

1. Tập 15-D đủ thông tin so với 78-D trên dữ liệu CIC-IDS2017 (F1 Random Forest 0.9955 ở cả hai).
2. Đề xuất bỏ cả `syn_flag_cnt` và `ack_flag_cnt` khỏi đầu vào mô hình (dùng 13-D), vì hai cờ này trong CIC-IDS2017 ngược với giá trị mà sniffer sẽ đo được trên luồng quét SYN thật. Việc này thay đổi `FEATURE_NAMES_15`, `FlowExtractor` (PR #10) và kích thước đầu vào 1D-CNN ở Phase 03, nên cần cả nhóm thống nhất trước khi sửa code. Phương án khác là giữ 15-D nhưng huấn luyện lại trên luồng do chính `FlowExtractor` tính từ PCAP.
3. Nếu bỏ hai cờ, nên xem xét bổ sung một đặc trưng độ dài gói khác (ví dụ `Packet Length Std` hoặc `Fwd Packet Length Min`, đều trong top-15) để bù phần F1 MLP bị giảm. Việc này chưa được thử.

## 7. Giới hạn và việc chưa làm

- Kiểm tra cờ TCP là mô phỏng: chỉ gán SYN/ACK = 1, không tính lại các đặc trưng khác của luồng quét thật. Kết luận cần được xác nhận bằng PCAP `nmap -sS` thật đi qua `FlowExtractor` (Phase 05 và Phase 07).
- Nguyên nhân CIC-IDS2017 ghi SYN = 0 cho luồng PortScan (nghi do cách CICFlowMeter đếm cờ) vẫn chưa kiểm chứng.
- Chưa đo thời gian trích xuất 78-D so với 15-D. Con số "4.20 ms xuống 0.65 ms, nhanh gấp 6.5 lần" trong `plans/edgeguard-nids-full-submit/phase-02-feature-engineering-and-pipeline.md` chưa có nguồn đo, vì repo không có bộ trích xuất 78 đặc trưng. Thời gian trích xuất 15-D thật được PR #10 đo bằng `FlowExtractor`.
- MLP chỉ là mô hình đại diện; 1D-CNN ở Phase 03 cần chạy lại kiểm tra cờ TCP.
- Dữ liệu chỉ có 1,922 vector PortScan duy nhất sau khi loại trùng; 1,000 mẫu đã dùng là gần một nửa số đó.

## 8. Tái tạo

```bash
cd draft/edgeguard-app
python scripts/run_feature_ablation.py --src <Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv>
```

Thời gian chạy khoảng 1.5 phút trên CPU. Seed cố định 42; chạy lại cho cùng số liệu. CSV gốc lấy từ `MachineLearningCSV.zip` (mirror Hugging Face `bencorn/CICIDS2017`), không đưa vào Git.
