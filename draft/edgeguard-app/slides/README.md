# Slide Thuyết Trình Đồ Án Cuối Kỳ CE340

Thư mục lưu trữ tài liệu hướng dẫn và tài nguyên phụ trợ cho bộ slide bảo vệ đồ án môn học CE340 (Trí tuệ nhân tạo cho hệ thống nhúng), tuân thủ tỷ lệ 16:9 và biểu mẫu chính thức của giảng viên hướng dẫn.

## 📐 Quy Trình Tạo Slide Chính Thức (`python-pptx`)

Bộ slide bảo vệ được biên dịch tự động từ nguồn chân lý Markdown [`../../../docs/academic/5-slide-bao-cao.md`](../../../docs/academic/5-slide-bao-cao.md) và biểu mẫu gốc của giảng viên bằng Python (`python-pptx` + `Pillow` + `lxml`, khai báo trong [`../requirements-dev.txt`](../requirements-dev.txt)):

1. **Biểu mẫu gốc (Template):** [`../../../docs/templates/5_mau_slide_bao_cao.pptx`](../../../docs/templates/5_mau_slide_bao_cao.pptx) (`13.333 × 7.5 in`, 16:9 widescreen).
2. **Kịch bản lời thoại thuyết trình (Speaking Script 10 phút):** [`./script.md`](./script.md) (chia 2 khối liền mạch Thanh Slides `01-07` + Video Demo lồng tiếng sẵn, Cẩm Slides `08-15`; ma trận thời gian & lời thoại văn nói tự nhiên + gợi ý Backup Slides `16-18`).
3. **Script sinh & kiểm định:** [`../../../scripts/generate_slides_pptx.py`](../../../scripts/generate_slides_pptx.py) (cùng module [`../../../scripts/slide_style.py`](../../../scripts/slide_style.py), [`../../../scripts/slide_xml_fx.py`](../../../scripts/slide_xml_fx.py), [`../../../scripts/slides_part_a.py`](../../../scripts/slides_part_a.py), [`../../../scripts/slides_part_b.py`](../../../scripts/slides_part_b.py)).
4. **Tệp slide xuất xưởng (Output):** [`../../../docs/CE340_Slide_bao_cao.pptx`](../../../docs/CE340_Slide_bao_cao.pptx) (`18` slide: `15` slide trình bày chính đúng `10 phút` + `3` slide Phụ lục Q&A).
5. **Tài nguyên minh chứng:** Ảnh chụp kiểm định tại [`../../../docs/screenshots/`](../../../docs/screenshots/), biểu đồ 300 DPI tại [`../reports/figures/`](../reports/figures/) và video demo tại [`../../../demo/Link_video_demo.txt`](../../../demo/Link_video_demo.txt).

## 🚀 Lệnh Chạy & Kiểm Định

```bash
cd assignments/final_exam
python3 scripts/generate_slides_pptx.py
python3 -m pytest draft/edgeguard-app/tests/test_slides_pptx.py -v
```
