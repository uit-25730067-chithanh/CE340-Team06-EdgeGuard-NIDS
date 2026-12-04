---
phase: "04"
title: "Biên Soạn Markdown SSOT & Script Sinh PPTX"
status: completed
effort: "2h"
owner: "Bùi Thị Mỷ Cẩm & Đặng Chí Thanh"
---

# Phase 04: Biên Soạn Markdown SSOT & Script Sinh PPTX

## 1. Mục Tiêu

Thiết lập quy trình tự động sinh tệp PowerPoint `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` có thể tái lập 100% từ nguồn Markdown và dữ liệu thực nghiệm, sử dụng trực tiếp biểu mẫu `docs/templates/5_mau_slide_bao_cao.pptx` qua thư viện `python-pptx`.

## 2. Danh Sách Tệp Tạo Mới / Cập Nhật

1. **`draft/edgeguard-app/requirements-dev.txt` (Cập nhật):**
   - Bổ sung `python-pptx>=1.0.2` và `Pillow>=10.0.0` (phục vụ đọc kích thước gốc ảnh PNG khi chèn vào slide).
2. **`docs/academic/5-slide-bao-cao.md` (Tạo mới - SSOT nội dung slide):**
   - Định nghĩa cấu trúc từng slide (`## Slide 01` ... `## Slide 18`), mỗi slide gồm: Tiêu đề, Người trình bày & Thời lượng, Bố cục, Nội dung bullet/bảng, Danh sách ảnh, Chú thích nguồn JSON, và `Speaker Notes` (lời nói gợi ý cô đọng).
   - Tuân thủ quy chuẩn không dùng em dash (`U+2014`), không dùng raw LaTeX (`$...$`), dùng Unicode toán học chuẩn (`≤`, `≥`, `×`, `→`, `µs`).
3. **`scripts/generate_slides_pptx.py` (Tạo mới):**
   - Nạp `docs/templates/5_mau_slide_bao_cao.pptx` làm gốc để kế thừa Slide Master, theme colors, header/footer trường UIT và đánh số trang.
   - Xóa các slide mẫu khởi tạo một cách an toàn qua XML `sldIdLst` (giữ nguyên layouts & theme), sau đó dựng mới lần lượt 18 slide (15 slide chính + 3 slide phụ lục) với hàm helper dùng chung:
     - `add_header_bar()` / placeholder tiêu đề.
     - `add_card()` (bảng màu chuẩn Phase 03, padding đồng nhất, bật `word_wrap = True`).
     - `add_styled_table()` (header `1C305E` chữ trắng, hàng xen kẽ `FFFFFF` / `F4F8FC`, số liệu căn phải).
     - `add_image_fit()` (dùng `Pillow` tính tỷ lệ tự nhiên, căn giữa vào khung an toàn).
     - `add_footer_source()` (ghi nguồn tệp JSON ở mép dưới).
     - `set_speaker_notes()` (ghi ghi chú diễn thuyết vào Notes pane của từng slide).
   - Tại **Slide 12 (Video Demo)**:
     - Nếu có tệp video cục bộ tối ưu trong `draft/edgeguard-app/reports/video/EdgeGuard_Demo_1080p.mp4` (hoặc bản cắt 60-90s), nhúng video hoặc khung poster ảnh chụp kèm hyperlink trực tiếp tới file cục bộ + short link `https://aceteam-uit.vercel.app/l/u4a0B4` trong `demo/Link_video_demo.txt` để trình chiếu mượt dù có hay không có Internet.
   - Xuất trực tiếp tệp `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.
4. **`draft/edgeguard-app/slides/README.md` (Cập nhật):**
   - Ghi rõ lệnh chạy thực tế: `python3 scripts/generate_slides_pptx.py` để tái tạo `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.

## 3. Lưu Ý Kỹ Thuật Khi Dùng `python-pptx` Trên Template Giảng Viên

- **Xử lý bảng màu & hex:** `RGBColor(r, g, b)` không bị lỗi `#` như PptxGenJS, nhưng vẫn phải khóa danh sách màu qua một dictionary `PALETTE` tập trung để không lệch tông màu.
- **Chống tràn chữ (Overflow Safety):** Mọi khung text phải kích hoạt `text_frame.word_wrap = True`, đặt `margin_left/right/top/bottom` rõ ràng, và khống chế số ký tự/bullet từ bước soạn `5-slide-bao-cao.md` (không đợi autofit bóp chữ quá nhỏ).
- **Dung lượng tệp `.pptx`:** Vì ảnh chụp và biểu đồ PNG cộng lại ~8-10 MB, nếu nhúng video MP4 nặng trực tiếp có thể làm gói `submit/25730067_25730013.zip` vượt giới hạn `50 MB` của GitHub/UIT. Do đó, cần kiểm tra kích thước tệp `.pptx` sau khi tạo; nếu nhúng clip làm `.pptx > 25 MB`, chỉ nhúng poster ảnh sắc nét + link mở video MP4 cục bộ/online (hoặc dùng clip cắt ngắn nén H.264 `< 10 MB`).

## 4. Checklist Hoàn Thành Phase 04

- [x] `python-pptx` và `Pillow` chạy sạch trong môi trường dev.
- [x] Hoàn thành `docs/academic/5-slide-bao-cao.md` đầy đủ 15 slide chính + 3 slide phụ lục + speaker notes.
- [x] `scripts/generate_slides_pptx.py` chạy exit code `0`, xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` không lỗi XML khi mở bằng PowerPoint/Keynote.
- [x] Kích thước `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` nằm trong ngưỡng an toàn cho gói nộp bài `< 50 MB`.
