---
phase: "05"
title: "Kiểm Toán Nghiệm Thu & Đóng Gói Nộp Bài Học Vụ"
status: passed
priority: P0
effort: "6h"
sprint: "Sprint 4 (02/12/2026 - 16/12/2026 | nộp 08/12, báo cáo trên lớp 09/12 hoặc 16/12)"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
dependencies: ["03", "04"]
---

# Phase 05: Kiểm Toán Nghiệm Thu & Đóng Gói Nộp Bài Học Vụ

> **Thuộc kế hoạch:** [plan.md](./plan.md)  
> **Kế hoạch kỹ thuật song song:** [Phase 11 của Technical Plan](../edgeguard-nids-full-submit/plan.md)  
> **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT) - UIT ĐHQG-HCM  
> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy  
> **Nhóm thực hiện (50% - 50%):**  
> - Đặng Chí Thanh (`25730067`): Kiến trúc hệ thống, Packet Sniffing Lead  
> - Bùi Thị Mỷ Cẩm (`25730013`): Mô hình hóa AI, Tối ưu hóa INT8 Lead  
> **Thư mục nộp bài:** [Google Drive - Thư mục Nhóm 6](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz)  

---

## 1. BẢNG PHÂN CÔNG THÀNH VIÊN (RESPONSIBILITY MATRIX)

| Thành viên | Trách nhiệm chính trong Phase 05 | Tỷ trọng đóng góp |
| :--- | :--- | :---: |
| **Đặng Chí Thanh** (`25730067`) | - Chạy script `build_submit_package.py` đóng gói toàn bộ mã nguồn và tài liệu thành tệp nén chuẩn UIT `25730067_25730013.zip`.<br>- Ghi nhận mã băm SHA256 checksum từ stdout đóng gói (không thêm file lạ ngoài `README.md` trong `submit/`).<br>- Rà soát kiểm toán toàn bộ thư mục [Nhóm 6 trên Google Drive](https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz), đảm bảo đầy đủ các sản phẩm học thuật. | 50% |
| **Bùi Thị Mỷ Cẩm** (`25730013`) | - Rà soát kỷ luật Git: Chặn triệt để file trọng số thô >50MB, virtualenv, cache và file zip tạm thời.<br>- Kiểm tra lại toàn bộ biên bản báo cáo tuần và cập nhật tỷ lệ hoàn thành 100% trong file Excel tracking.<br>- Phối hợp ôn tập chuẩn bị cho bài thi trắc nghiệm online cuối kỳ của ThS. Phan Đình Duy. | 50% |

---

## 2. QUY CHUẨN ĐÓNG GÓI NỘP BÀI HỌC VỤ UIT

1. **Quy ước đặt tên tệp nén:** Bắt buộc tuân thủ định dạng `<MSSV1>_<MSSV2>.zip` (`25730067_25730013.zip`).
2. **Cấu trúc bên trong tệp nén:** Toàn bộ nội dung đồ án phải nằm trong một thư mục gốc cùng tên với tệp zip (`25730067_25730013/`), gồm 5 thành phần chuẩn đã duyệt:
   - `docs/`: Chứa các biểu mẫu CITD và tiến độ tuần.
   - `release/`: Chứa ứng dụng Desktop App GUI và hướng dẫn cài đặt.
   - `code/`: Chứa mô hình INT8 ONNX, baseline FP32, mã nguồn `src/` và `requirements.txt`.
   - `demo/`: Chứa liên kết video minh chứng thực nghiệm.
   - `SUBMIT.md`: Hồ sơ đặc tả nghiệm thu đề tài.
   *Lưu ý:* Thư mục `submit/` trong Git repository chỉ lưu duy nhất `submit/README.md`, tuyệt đối không lưu file nén `.zip` hay file dummy/stub giả.
3. **Danh mục các tài liệu phải hiện diện trên Google Drive Nhóm 6:**
   - `Đề cương chi tiết CITD CE340 - Nhóm 6.docx`
   - `Kế hoạch thực hiện đồ án, chuyên đề - Nhóm 6.xlsx` (đã cập nhật 100% tiến độ)
   - Các tệp `Báo cáo tuần 4, 5, 6, 7 - Nhóm 6.docx`
   - `Báo cáo đồ án môn học - Nhóm 6.docx` và `Báo cáo đồ án môn học - Nhóm 6.pdf` (30 - 70 trang)
   - `Slide báo cáo đồ án - Nhóm 6.pptx`
   - Video demo `EdgeGuard_NIDS_Demo_1080p.mp4` (2 - 5 phút)
4. **Lưu ý đặc biệt:** Source code đầy đủ nằm trên GitHub Repo và trong tệp zip nộp Moodle; không đưa dataset nặng hàng chục GB lên Drive để bảo vệ dung lượng của giảng viên.

---

## 3. DANH MỤC KIỂM TRA (CHECKLIST)

- [x] Chạy script `build_submit_package.py` tạo gói nộp bài chuẩn UIT (`11.24 MB, 88 files`, Layer 6 PASSED) và gói mã nguồn sạch `25730067_25730013.zip` (`~2.75 MB`) nộp lên Google Drive.
- [x] Xác minh dung lượng tệp nén nguồn (< 5.0 MB) và kiểm tra mã băm SHA256.
- [x] Rà soát 100% danh mục tài liệu trên thư mục Google Drive Nhóm 6 (đủ Đề cương, Kế hoạch `.xlsx`, Tuần 1 - 7 `.docx`, Báo cáo cuối kỳ `.docx`/`.pdf`, Slide `.pptx`/`.pdf`, Video `.mp4` và source `.zip`).
- [x] Ghi nhận bài thi trắc nghiệm online cá nhân thực hiện độc lập theo lịch của khoa trên hệ thống môn học (không phụ thuộc kho mã nguồn đồ án này).
- [x] Hoàn thành báo cáo bảo vệ đề tài Đợt 1 ngày `09/12/2026` và hoàn tất nộp hồ sơ nghiệm thu theo quy định của giảng viên hướng dẫn.
