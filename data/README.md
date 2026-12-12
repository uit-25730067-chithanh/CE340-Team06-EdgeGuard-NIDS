# Quy Chuẩn Dữ Liệu & Hướng Dẫn Thu Thập (Data Governance)

Tài liệu quy định cấu trúc lưu trữ, định dạng và đạo đức thu thập dữ liệu cho đề tài **EdgeGuard NIDS - Hệ Thống AI Biên Phát Hiện Xâm Nhập Mạng Cục Bộ Tại Card Mạng (Wi-Fi Cafe Guard)**.

---

## 1. Nguyên Tắc Đạo Đức & Bảo Mật Dữ Liệu (Privacy & Security First)

* **Chính sách không rò rỉ dữ liệu mạng nhạy cảm (Zero-Leakage):** Tuyệt đối không thu thập, ghi lại hoặc lưu trữ nội dung các gói tin chứa dữ liệu payload người dùng (mật khẩu, cookie, tin nhắn, nội dung HTTP).
* **Chỉ sử dụng đặc trưng siêu dữ liệu (Metadata Only):** Hệ thống chỉ trích xuất thông tin tiêu đề gói tin (Packet Header Metadata: IP, Port, TCP Flags, độ dài gói, thời gian giữa các gói - IAT) phục vụ bài toán nhận diện luồng mạng.
* **Quy tắc Git Size & Không Commit PCAP thô:** Toàn bộ tệp bắt gói tin thô (`*.pcap`, `*.pcapng`) có dung lượng lớn được loại trừ hoàn toàn khỏi Git qua `.gitignore`. Thư mục `pcaps/` chỉ lưu trữ cục bộ khi chạy thử nghiệm trên máy trạm.
* **Tập dữ liệu chuẩn đối chứng (CIC-IDS2017):** Sử dụng phân đoạn lưu lượng Friday-WorkingHours từ bộ dữ liệu chuẩn quốc tế CIC-IDS2017 (Canadian Institute for Cybersecurity) cho kịch bản tấn công quét cổng (PortScan).

---

## 2. Cấu Trúc Thư Mục Dữ Liệu

```text
data/
├── README.md                           # Tài liệu hướng dẫn & từ điển dữ liệu (Tệp này)
├── pcaps/                              # (Cục bộ) Thư mục chứa các bản ghi PCAP thử nghiệm
├── raw/                                # Dữ liệu luồng mạng thô trích xuất từ CIC-IDS2017
│   └── cicids2017_sample_flows.csv     # Mẫu tổng hợp 300 dòng, KHÔNG phải CIC-IDS2017 thật, không dùng huấn luyện
└── processed/                          # Dữ liệu đặc trưng 15 chiều từ CIC-IDS2017 thật (Phase 01)
    └── features_15_dim.csv             # 2,000 mẫu cân bằng, sinh bởi scripts/prepare_dataset.py
```

---

## 3. Từ Điển 15 Đặc Trưng Luồng Mạng Biên (Edge 15-D Feature Set)

Hệ thống rút gọn từ 80 đặc trưng chuẩn CIC-IDS2017 xuống 15 đặc trưng tính toán nhẹ trên CPU:

| STT | Tên đặc trưng | Kiểu dữ liệu | Ý nghĩa kỹ thuật trong phát hiện quét cổng |
| :---: | :--- | :---: | :--- |
| 1 | `flow_duration` | float32 | Tổng thời gian tồn tại của luồng mạng (microseconds) |
| 2 | `tot_fwd_pkts` | int32 | Tổng số gói tin truyền theo chiều đi (Forward) |
| 3 | `tot_bwd_pkts` | int32 | Tổng số gói tin truyền theo chiều về (Backward) |
| 4 | `totlen_fwd_pkts` | float32 | Tổng kích thước dữ liệu chiều đi (bytes) |
| 5 | `totlen_bwd_pkts` | float32 | Tổng kích thước dữ liệu chiều về (bytes) |
| 6 | `fwd_pkt_len_mean` | float32 | Độ dài trung bình các gói tin chiều đi |
| 7 | `bwd_pkt_len_mean` | float32 | Độ dài trung bình các gói tin chiều về |
| 8 | `flow_byts_s` | float32 | Tốc độ truyền tải byte theo thời gian (bytes/giây) |
| 9 | `flow_pkts_s` | float32 | Tốc độ gói tin của luồng (packets/giây) |
| 10 | `flow_iat_mean` | float32 | Khoảng thời gian trung bình giữa 2 gói tin liên tiếp (IAT) |
| 11 | `flow_iat_std` | float32 | Độ lệch chuẩn của khoảng thời gian giữa các gói tin |
| 12 | `syn_flag_cnt` | int32 | Số lượng cờ SYN xuất hiện. Trên CIC-IDS2017 Friday PortScan, 100% luồng PortScan có giá trị 0 và 4.7% luồng BENIGN có giá trị 1 (đảo chiều, cần ablation ở Phase 02) |
| 13 | `ack_flag_cnt` | int32 | Số lượng cờ ACK xuất hiện trong luồng |
| 14 | `down_up_ratio` | float32 | Tỷ lệ gói tin tải về so với tải lên (Download/Upload) |
| 15 | `init_bwd_win_byts` | int32 | Kích thước TCP Window chiều về khởi tạo |

---

## 4. Nguồn Dữ Liệu & Cách Tái Tạo (Provenance)

* **Nguồn gốc:** CIC-IDS2017, Canadian Institute for Cybersecurity, University of New Brunswick (https://www.unb.ca/cic/datasets/ids-2017.html). Trang tải chính thức yêu cầu điền form đăng ký.
* **Bản đã dùng:** `MachineLearningCSV.zip` (235 MB) từ mirror Hugging Face `bencorn/CICIDS2017`, tệp `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv`. Đã đối chiếu: 286,467 luồng, 158,930 PortScan và 127,537 BENIGN, khớp số liệu công bố.
* **Tái tạo:** `python scripts/prepare_dataset.py --src <CSV Friday PortScan>` rồi `python scripts/validate_dataset.py`. Seed cố định 42, chạy lại cho file giống hệt.
* **Xử lý:** loại dòng NaN/Inf, loại dòng trùng trên 15 đặc trưng, lấy mẫu 1,000 BENIGN + 1,000 PortScan.
* **Trích dẫn:** Sharafaldin, Habibi Lashkari, Ghorbani. "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization". ICISSP 2018.
