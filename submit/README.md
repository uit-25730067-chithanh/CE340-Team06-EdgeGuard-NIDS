# Thư Mục Nộp Bài Chính Thức (Submit Directory) - CE340

Thư mục lưu trữ các sản phẩm nộp bài chính thức của nhóm **Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)** phục vụ đánh giá nghiệm thu cuối kỳ môn học **Trí tuệ nhân tạo cho hệ thống nhúng (CE340)** tại UIT.

---

## 1. Quy Cách Đặt Tên & Đóng Gói

Gói nghiệm thu được đóng gói tự động theo đúng quy định cú pháp MSSV của nhà trường:
* **Tên thư mục nộp:** `25730067_25730013/`
* **Tên tệp nén chính thức:** `25730067_25730013.zip`
* **Quy tắc Git:** Tệp nén `.zip` được tạo tự động theo yêu cầu (on-demand), không commit file nhị phân nén vào Git tree.

---

## 2. Cấu Trúc Thành Phần Gói Nghiệm Thu

```
submit/
└── 25730067_25730013/ (hoặc file nén 25730067_25730013.zip)
    ├── src/                 # Module bắt gói tin, trích xuất đặc trưng và suy luận ONNX
    ├── models/              # Mô hình cơ sở FP32 và mô hình lượng tử hóa INT8 ONNX
    ├── data/                # Mẫu luồng mạng CIC-IDS2017 và dữ liệu tiền xử lý
    ├── notebooks/           # Jupyter Notebooks thực nghiệm EDA, huấn luyện và lượng tử hóa
    ├── reports/             # Báo cáo thực nghiệm đối chứng và biểu đồ ablation study
    ├── docs/                # Thuyết minh đề tài, đặc tả kiến trúc và nhật ký tiến độ
    ├── tests/               # Bộ kiểm thử tự động pytest
    ├── scripts/             # Script đo đạc đối chứng 4 chỉ số (measure_latency.py)
    ├── requirements.txt     # Danh mục thư viện phụ thuộc
    └── README.md            # Hướng dẫn cài đặt và thiết lập môi trường chạy
```

---

## 3. Danh Mục Sản Phẩm Bắt Buộc (Deliverables Checklist)

- [ ] **Báo cáo học thuật (.docx / .pdf):** Biên soạn theo chuẩn xuất bản UIT (Times New Roman 13pt, dãn dòng 1.3, 100% Black typography, dung lượng ≥ 20 trang).
- [ ] **Slide thuyết trình (.pptx / .pdf):** Slide bảo vệ 16:9 xuất định dạng PPTX/PDF, trình bày trực tiếp trước hội đồng lớp học.
- [ ] **Mô hình Edge AI tối ưu:** Mô hình 1D-CNN INT8 ONNX Runtime CPU đạt độ trễ < 2.0ms, RAM ≤ 10MB và CPU < 1.5%.
- [ ] **Ứng dụng khay hệ thống:** Giao diện Desktop System Tray hiển thị chỉ báo an ninh mạng thời gian thực.
- [ ] **Kiểm thử tự động:** Toàn bộ unit tests trong `tests/` pass 100%.

---

## 4. Lệnh Thực Thi Đóng Gói & Kiểm Định

Trước khi nộp bài, chạy quy trình kiểm định tự động và đóng gói:

```bash
# 1. Chạy bộ kiểm thử tự động
pytest draft/edgeguard-app/tests

# 2. Đóng gói nghiệm thu tự động ra thư mục submit/
python3 build_submit_package.py

# 3. Chạy bộ kiểm định toàn diện 6 tầng
python3 verify_final.py
```

Chi tiết các tiêu chuẩn nghiệm thu và checklist đóng gói: Xem tại **[Phase 11: Final Packaging & Submission Audit](../plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md)**.
