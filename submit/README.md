# Thư Mục Nộp Bài Chính Thức (Submit Directory) - CE340

Thư mục quản lý đặc tả đóng gói sản phẩm nghiệm thu đồ án môn học **Trí tuệ nhân tạo cho hệ thống nhúng (CE340)** tại UIT.
- **Sinh viên thực hiện:** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)
- **Giảng viên hướng dẫn:** ThS. Phan Đình Duy
- **Đề tài:** EdgeGuard NIDS (Wi-Fi Cafe Guard)

---

## 1. Quy Cách Đặt Tên & Đóng Gói

Gói nghiệm thu được đóng gói tự động theo đúng quy định học vụ UIT:
* **Tên thư mục nộp:** `25730067_25730013/`
* **Tên tệp nén chính thức:** `25730067_25730013.zip`
* **Dung lượng giới hạn:** < 50.0 MB (mục tiêu tối ưu < 5.0 MB).

---

## 2. Cấu Trúc Thành Phần Gói Nghiệm Thu Chuẩn Đã Duyệt

Cấu trúc bên trong tệp nén `25730067_25730013.zip` sau khi đóng gói:

```text
submit/
└── 25730067_25730013/ (hoặc tệp nén 25730067_25730013.zip)
    ├── docs/                                    # Biểu mẫu CITD và tiến độ tuần
    │   ├── CE340_Bao_cao_do_an.docx             # Cuốn báo cáo đồ án (Word UIT)
    │   ├── CE340_Bao_cao_do_an.pdf              # Bản PDF xuất bản (30 - 70 trang)
    │   ├── CE340_Slide_bao_cao.pptx             # Slide thuyết trình bảo vệ 16:9
    │   ├── CE340_Slide_bao_cao.pdf              # Slide PDF xuất bản
    │   ├── CE340_De_cuong_chi_tiet.docx         # Đề cương chi tiết theo mẫu CITD
    │   ├── CE340_Ke_hoach_thuc_hien.xlsx        # Kế hoạch & theo dõi tiến độ
    │   └── bao_cao_tuan/                        # Thư mục chứa biên bản tiến độ tuần
    │       └── CE340_Mau_bao_cao_tuan.docx      # Mẫu biên bản báo cáo tuần
    ├── release/                                 # Ứng dụng Desktop App GUI
    │   ├── EdgeGuard-Windows.exe                # Binary thực thi độc lập (Win64)
    │   ├── EdgeGuard-macOS.dmg                  # Gói cài đặt đĩa ảo macOS (DMG)
    │   └── Install_Guide.txt                    # Hướng dẫn cài đặt Npcap & vận hành
    ├── code/                                    # Mã nguồn thực thi & mô hình Edge AI
    │   ├── models/                              # Trọng số mô hình ONNX
    │   │   ├── edgeguard_fp32.onnx              # Mô hình Baseline FP32
    │   │   └── edgeguard_int8.onnx              # Mô hình lượng tử hóa INT8 tối ưu
    │   ├── src/                                 # Toàn bộ mã nguồn hệ thống
    │   │   ├── __init__.py
    │   │   └── config.py
    │   └── requirements.txt                     # Thư viện phụ thuộc
    ├── demo/                                    # Minh chứng thực nghiệm
    │   └── Link_video_demo.txt                  # Liên kết video Google Drive & YouTube
    └── SUBMIT.md                                # Hồ sơ đặc tả nghiệm thu đề tài
```

---

## 3. Kỷ Luật Lưu Trữ & Quy Tắc Git Clean

> [!IMPORTANT]
> 1. **Duy nhất trong Git:** Thư mục `submit/` trong Git repository **CHỈ ĐƯỢC CHỨA DUY NHẤT** tệp `submit/README.md`.
> 2. **Không file nhị phân & không stub rác:** Tuyệt đối KHÔNG commit các tệp nén `.zip`, PDF giả lập, hay binary `.exe` giả vào Git.
> 3. **Logic đóng gói chân thực:** Script `build_submit_package.py` tuân thủ nguyên tắc:
>    - **NẾU** tệp thật tồn tại trên đĩa thì copy vào gói nộp.
>    - **NẾU** tệp chưa được nghiệm thu/biên dịch thì ghi log thông báo bỏ qua (`[INFO] Skipping ...`).
>    - **TUYỆT ĐỐI KHÔNG** sinh file dummy/stub giả mạo để vượt qua bài test.

---

## 4. Lệnh Thực Thi Đóng Gói & Kiểm Định

Quy trình tạo gói và kiểm tra toàn vẹn tự động:

```bash
# 1. Chạy bộ kiểm thử tự động pytest
pytest draft/edgeguard-app/tests

# 2. Đóng gói sản phẩm nghiệm thu tự động
python3 build_submit_package.py

# 3. Kiểm định toàn diện 7 tầng của repository
python3 verify_final.py
```

Chi tiết tiêu chuẩn kiểm định và ma trận nghiệm thu: Xem tại **[Phase 11: Final Packaging & Submission Audit](../plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md)**.
