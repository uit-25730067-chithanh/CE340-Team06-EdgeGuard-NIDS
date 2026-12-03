# Slide Thuyết Trình Đồ Án Cuối Kỳ CE340

Thư mục lưu trữ tài liệu hướng dẫn và tài nguyên phụ trợ cho bộ slide bảo vệ đồ án môn học CE340 (Trí tuệ nhân tạo cho hệ thống nhúng), tuân thủ tỷ lệ 16:9 và biểu mẫu chính thức của giảng viên hướng dẫn.

## 📐 Quy Trình Tạo Slide Chính Thức (`python-pptx`)

Theo quyết định thống nhất của nhóm (Phase 10, `plans/20261201-cam-report-and-slides/plan.md`), nhóm **không sử dụng** quy trình `pptxgenjs` / Node.js cũ mà biên dịch trực tiếp từ biểu mẫu PowerPoint gốc bằng Python (`python-pptx`, đã khai báo trong [`../requirements-dev.txt`](../requirements-dev.txt)):

1. **Biểu mẫu gốc (Template):** [`../../../docs/templates/5_mau_slide_bao_cao.pptx`](../../../docs/templates/5_mau_slide_bao_cao.pptx) (16:9 widescreen).
2. **Thư viện sinh slide:** `python-pptx` (cài qua `pip install -r draft/edgeguard-app/requirements-dev.txt`).
3. **Tệp slide xuất xưởng (Output):** `docs/CE340_Slide_bao_cao.pptx` (khớp đường dẫn đóng gói của `build_submit_package.py` và cấu trúc nộp bài 5 thành phần chuẩn UIT).
4. **Cấu trúc nội dung:** 10 phút báo cáo + 5 - 10 phút hỏi đáp (~13 slide nội dung chính), dùng ảnh chụp kiểm định tại [`../../../docs/screenshots/`](../../../docs/screenshots/), biểu đồ 300 DPI tại [`../reports/figures/`](../reports/figures/) và video demo tại [`../../../demo/Link_video_demo.txt`](../../../demo/Link_video_demo.txt).
