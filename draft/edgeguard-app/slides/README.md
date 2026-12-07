# Slide Thuyết Trình Đồ Án Cuối Kỳ CE340

Thư mục lưu trữ tài liệu hướng dẫn và tài nguyên phụ trợ cho bộ slide bảo vệ đồ án môn học CE340 (Trí tuệ nhân tạo cho hệ thống nhúng), tuân thủ tỷ lệ 16:9 và biểu mẫu chính thức của giảng viên hướng dẫn.

## 📐 Quy Trình Tạo Slide Chính Thức (`python-pptx`)

Bộ slide bảo vệ được biên dịch tự động từ nguồn chân lý Markdown [`../../../docs/academic/5-slide-bao-cao.md`](../../../docs/academic/5-slide-bao-cao.md) và biểu mẫu gốc của giảng viên bằng Python (`python-pptx` + `Pillow` + `lxml`, khai báo trong [`../requirements-dev.txt`](../requirements-dev.txt)):

1. **Biểu mẫu gốc (Template):** [`../../../docs/templates/5_mau_slide_bao_cao.pptx`](../../../docs/templates/5_mau_slide_bao_cao.pptx) (`13.333 × 7.5 in`, 16:9 widescreen).
2. **Kịch bản lời thoại thuyết trình (Speaking Script, khoảng 10:51):** [`./script.md`](./script.md) (chia 2 khối liền mạch Thanh Slides `01-07` + Video Demo lồng tiếng sẵn, Cẩm Slides `08-15`; ma trận thời gian & lời thoại văn nói tự nhiên + gợi ý Backup Slides `16-18`).
3. **Script sinh & kiểm định:** [`../../../scripts/generate_slides_pptx.py`](../../../scripts/generate_slides_pptx.py) (cùng module [`../../../scripts/slide_style.py`](../../../scripts/slide_style.py), [`../../../scripts/slide_xml_fx.py`](../../../scripts/slide_xml_fx.py), [`../../../scripts/slides_part_a.py`](../../../scripts/slides_part_a.py), [`../../../scripts/slides_part_b.py`](../../../scripts/slides_part_b.py)).
4. **Tệp slide xuất xưởng (Output):** [`./CE340_Slide_bao_cao.pptx`](./CE340_Slide_bao_cao.pptx) (`18` slide: `15` slide trình bày chính khoảng `10:51` vì giữ nguyên video demo 2:01 ở Slide 12 + `3` slide Phụ lục Q&A).
5. **Tài nguyên minh chứng:** Ảnh chụp kiểm định tại [`../../../docs/screenshots/`](../../../docs/screenshots/), biểu đồ 300 DPI tại [`../reports/figures/`](../reports/figures/) và video demo tại [`../../../demo/Link_video_demo.txt`](../../../demo/Link_video_demo.txt).
6. **Nhúng video demo vào Slide 12:** Khi trình chiếu trực tiếp trên máy, nhóm nhúng trực tiếp bản gốc 2K (`2210x1440`, `60 fps`, không nén) để đảm bảo độ nét và không đẩy tệp video nặng lên GitHub (tránh giới hạn lưu lượng). Nếu cần dựng lại bằng script tự động, tải `CE340 - Demo - Nhóm 6.mp4` đặt vào `../reports/video/` (thư mục này bỏ qua `*.mp4` khỏi Git) rồi chạy lại script sinh slide; không có tệp cục bộ thì Slide 12 dùng 2 ảnh chụp kèm link (khoảng 3,1 MB).

```bash
ffmpeg -i "CE340 - Demo - Nhóm 6.mp4" -vf "scale=-2:1080,fps=30" -c:v libx264 -preset slow -crf 28 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart draft/edgeguard-app/reports/video/EdgeGuard_Demo_1080p.mp4
ffmpeg -ss 72 -i draft/edgeguard-app/reports/video/EdgeGuard_Demo_1080p.mp4 -frames:v 1 draft/edgeguard-app/reports/video/EdgeGuard_Demo_poster.png
```

## 🚀 Lệnh Chạy & Kiểm Định

```bash
cd assignments/final_exam
python3 scripts/generate_slides_pptx.py
python3 -m pytest draft/edgeguard-app/tests/test_slides_pptx.py -v
```
