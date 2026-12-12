---
phase: "11"
title: "Đóng Gói Hồ Sơ Nghiệm Thu & Kiểm Toán Nộp Bài"
status: passed
priority: P0
effort: "4h"
sprint: "Sprint 4 (02/12/2026 - 08/12/2026 | nộp 08/12, báo cáo trên lớp 09/12 hoặc 16/12)"
owner: "Đặng Chí Thanh (lead) & Bùi Thị Mỷ Cẩm"
dependencies: ["10"]
---

# Phase 11: Đóng Gói Hồ Sơ Nghiệm Thu & Kiểm Toán Nộp Bài

> **Thuộc kế hoạch tổng thể:** [plan.md](./plan.md)  
> **Phase trước:** [Phase 10: Thiết Kế Slide Thuyết Trình & Video Demo 5 Phút](./phase-10-presentation-slides-and-demo.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm sinh viên thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Architecture & Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Edge AI & Optimization Lead  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Vai trò | Trách nhiệm chính trong Phase 11 | Tỷ trọng đóng góp |
| :--- | :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | Architecture Lead | - Hiện thực và tối ưu hóa script đóng gói tự động `build_submit_package.py` theo tiêu chuẩn SE104 & CS315.<br>- Thiết lập cơ chế lồng thư mục gốc nén `25730067_25730013/` để khi giải nén không làm tràn tệp ra ngoài.<br>- Tự động tính toán mã băm băm mật mã SHA256 checksum nhằm bảo toàn tính toàn vẹn của tệp nén khi nộp lên Moodle. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | Edge AI Lead | - Rà soát danh mục loại trừ: Chặn triệt để `.venv`, `__pycache__`, `.pytest_cache`, thư mục `.git`, các tệp tạm thời `tmp/` và checkpoint mô hình nặng >50MB.<br>- Soạn thảo tệp hướng dẫn nộp bài học vụ tại `submit/README.md`.<br>- Xác minh tệp nén qua Layer 6 của `verify_final.py` và đảm bảo thư mục `submit/` luôn sạch trên Git. | 50% |

---

## 2. BỐI CẢNH & MỤC TIÊU KỸ THUẬT (CONTEXT & OBJECTIVES)

### 2.1. Quy định nộp bài học vụ UIT
Khi nộp bài nghiệm thu cuối kỳ trên hệ thống Moodle UIT, giảng viên yêu cầu:
1. **Quy ước đặt tên tệp nén:** Bắt buộc tuân thủ định dạng `<MSSV1>_<MSSV2>.zip` (`25730067_25730013.zip`).
2. **Cấu trúc bên trong tệp nén:** Toàn bộ nội dung đồ án phải nằm trong một thư mục gốc cùng tên với tệp zip (`25730067_25730013/`), gồm 5 thành phần chuẩn đã duyệt:
   - `docs/`: Biểu mẫu học vụ CITD và tiến độ tuần.
   - `release/`: Ứng dụng Desktop App GUI và hướng dẫn cài đặt.
   - `code/`: Mô hình tối ưu INT8 ONNX, baseline FP32, mã nguồn `src/` và `requirements.txt`.
   - `demo/`: Liên kết video minh chứng thực nghiệm.
   - `SUBMIT.md`: Hồ sơ đặc tả nghiệm thu đề tài.
3. **Kỷ luật Git:** Thư mục `submit/` trên GitHub **CHỈ ĐƯỢC CHỨA DUY NHẤT** tệp `submit/README.md`. Tệp zip chỉ được sinh ra on-demand khi chạy script `build_submit_package.py` trước thời điểm nộp bài.
4. **Tuyệt đối không dummy/stub files:** Script đóng gói chỉ copy tệp thật khi tồn tại, ghi log bỏ qua nếu chưa hoàn tất; tuyệt đối không sinh file giả mạo (.zip, .pdf, .exe giả).

### 2.2. Mục tiêu kỹ thuật
- Tự động hóa 100% quá trình tạo gói nộp bài với 1 lệnh duy nhất.
- Dung lượng tệp zip tối ưu: **< 5.0 MB** (nhờ loại trừ cache và virtualenv).
- Tự động tính toán và in mã băm SHA256 checksum của tệp `.zip` ra stdout khi chạy `build_submit_package.py`, đồng thời sinh `checksums.sha256` trên GitHub Releases cho bộ cài đặt độc lập (thư mục `submit/` trên Git chỉ giữ duy nhất `submit/README.md` theo Layer 6).

---

## 3. CẤU TRÚC TỆP TRỌNG TÂM (CORE FILE STRUCTURE)

```text
ce340/assignments/final_exam/
├── build_submit_package.py             # Script đóng gói tự động chuẩn UIT
├── verify_final.py                     # Script kiểm định 7 tầng bao gồm Layer 6 Package
└── submit/
    └── README.md                       # Hướng dẫn nộp bài Moodle (duy nhất trên Git)

Cấu trúc gói nén on-demand: 25730067_25730013.zip
└── 25730067_25730013/
    ├── docs/                           # Biểu mẫu CITD và tiến độ tuần
    ├── release/                        # Desktop App GUI và Install_Guide.txt
    ├── code/                           # Trọng số ONNX INT8, src/ và requirements.txt
    ├── demo/                           # Link_video_demo.txt
    └── SUBMIT.md                       # Hồ sơ nghiệm thu đồ án
```

---

## 4. CÁC BƯỚC TRIỂN KHAI & COMMAND LINE (IMPLEMENTATION STEPS)

### Bước 1: Thực Thi Đóng Gói Tự Động Chuẩn UIT
```bash
python3 build_submit_package.py
```

### Bước 2: Kiểm Tra Toàn Vẹn Của Tệp Nén (Layer 6 Audit)
```bash
python3 verify_final.py
```

---

## 5. DANH MỤC KIỂM TRA (CHECKLIST)

### A. Phân hệ Hạ tầng Đóng gói Tự động & Quản trị Tệp Nhị phân (Đặng Chí Thanh - 50% - PR #33)
- [x] Hoàn thiện script `build_submit_package.py` đóng gói chuẩn SE104 & CS315 và bổ sung gom báo cáo tuần thật từ `docs/weekly-reports/` cùng `scripts/setup_macos_bpf_perms.sh` trong PR #33.
- [x] Thiết lập cơ chế lồng thư mục gốc nén `25730067_25730013/` để khi giải nén không làm tràn tệp ra ngoài.
- [x] Tự động tính toán và in mã băm SHA256 checksum ra stdout khi chạy `build_submit_package.py` (không ghi thêm tệp ngoài `README.md` vào `submit/` theo chuẩn Layer 6).
- [x] Kiểm định Layer 6 trong `verify_final.py` đạt chuẩn `[PASSED]` (tự kiểm định ZIP, tự dọn sạch sau test).
- [x] Cấu hình `.gitignore` chặn `*.zip`, `*.dmg`, `*.exe`, `*.app`, `*.pkg` (và giữ `!draft/edgeguard-app/models/*.onnx`).
- [x] Viết 5 unit tests kiểm toán CLI đóng gói, quy tắc `.gitignore` qua `git check-ignore`, dry-run và Windows binary copy (`test_packaging_cli.py`).
- [x] Build thử nghiệm và kiểm chứng mount thực tế `EdgeGuard-macOS-v1.0.0-rc1.dmg` (kiểm tra icon, model ONNX và thực thi CLI `--simulate` trong app bundle, dọn sạch sau test).

### B. Phân hệ Hồ sơ Học vụ & Thẩm định Nghiệm thu Cuối kỳ (Bùi Thị Mỷ Cẩm - 50% - Hoàn tất ✅)
- [x] Rà soát danh mục loại trừ: Chặn triệt để `.venv`, `__pycache__`, `.pytest_cache`, thư mục `.git`, các tệp tạm thời `tmp/` và checkpoint mô hình nặng >50MB (kiểm toán cả trong `build_submit_package.py` lẫn gói mã nguồn sạch `25730067_25730013.zip` ~2.75 MB).
- [x] Khởi tạo tệp hướng dẫn nộp bài học vụ tại [`submit/README.md`](../../submit/README.md) và liên kết video demo hoàn chỉnh tại [`demo/Link_video_demo.txt`](../../demo/Link_video_demo.txt).
- [x] Tự động sinh hồ sơ nghiệm thu đề tài `SUBMIT.md` bên trong gói nén khi chạy `build_submit_package.py` (`assemble_code_and_submit`).
- [x] Kiểm tra tính toàn vẹn của gói ZIP cuối cùng khi có đủ Báo cáo Word/PDF (Phase 09 PR #53) và Slide PPTX (Phase 10 PR #52): `verify_final.py` Layer 6 đạt `PASSED` (`11.24 MB, 88 files`, `submit/` sạch).
- [x] Thẩm định và nộp trọn bộ hồ sơ (Đề cương, Kế hoạch `.xlsx`, Tuần 1 - 7 `.docx`, Báo cáo cuối kỳ `.docx`/`.pdf`, Slide `.pptx`/`.pdf`, Video Demo `.mp4` và gói source `25730067_25730013.zip`) lên Google Drive Nhóm 6 theo quy định giảng viên (nộp Drive thay cho Moodle theo xác nhận của ThS. Phan Đình Duy).

---

## 6. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA MATRIX)

| Tiêu chí | Ngưỡng cam kết | Kết quả thực chứng | Đánh giá |
| :--- | :---: | :---: | :---: |
| **Tên tệp nén** | `25730067_25730013.zip` | Chính xác `25730067_25730013.zip` (gói full `build_submit_package.py` và gói source Drive) | ✅ PASSED |
| **Thư mục gốc bên trong zip** | `25730067_25730013/` | 100% tệp nằm trong thư mục gốc `25730067_25730013/` | ✅ PASSED |
| **Dung lượng tệp zip** | < 50.0 MB (gói code < 5.0 MB) | Gói full `11.24 MB` (88 tệp, gồm `.docx`/`.pdf`/`.pptx`), gói source nộp Drive `~2.75 MB` | ✅ PASSED |
| **Mã băm toàn vẹn** | SHA256 được tính toán | Tự động in SHA-256 trên stdout ở Layer 6 `verify_final.py` + `checksums.sha256` ở Release | ✅ PASSED |
| **Kỷ luật Git Clean** | Không track file zip trong Git | `submit/` chỉ chứa duy nhất `submit/README.md` (`[PASSED]` Layer 6) | ✅ PASSED |

---

## 7. BẰNG CHỨNG THỰC NGHIỆM (EVIDENCE SECTION)

Kịch bản & Tiêu chuẩn kiểm chứng thực nghiệm khi kích hoạt Phase 11 qua script `build_submit_package.py`:
```text
TIÊU CHUẨN ĐÓNG GÓI HỒ SƠ NGHIỆM THU CUỐI KỲ:
  1. Script build_submit_package.py quét toàn bộ tệp tin cần thiết của đồ án.
  2. Bỏ qua hoàn toàn các tệp rác: .git, .venv, __pycache__, *.pyc, *.zip.
  3. Đặt toàn bộ cây thư mục bên trong thư mục gốc: 25730067_25730013/.
  4. Tính toán mã băm kiểm định SHA256 cho tệp zip.
  5. Đảm bảo dung lượng tệp nén < 10.0 MB (mục tiêu < 5.0 MB) phù hợp cổng nộp bài Moodle UIT.
```

---

## 8. TỔNG KẾT & GHI CHÚ CHUYỂN GIAO AGENT (PHASE SUMMARY & AGENT HANDOFF NOTES)

> ✅ **HOÀN TẤT NGHIỆM THU (12/12/2026):**
> 1. **Mục tiêu phase:** Hoàn thành đóng gói hồ sơ nghiệm thu cuối kỳ đồ án CE340 qua `build_submit_package.py` (Layer 6 `verify_final.py` PASSED), đóng gói & tải lên Google Drive Nhóm 6 trọn bộ tài liệu học vụ cùng gói source `25730067_25730013.zip`.
> 2. **Trạng thái kho mã nguồn:** Toàn bộ 12 phase kỹ thuật và hồ sơ học vụ môn CE340 đã hoàn tất và nộp đủ theo quy định của ThS. Phan Đình Duy.
