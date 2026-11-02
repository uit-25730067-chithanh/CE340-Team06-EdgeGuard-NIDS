# Slide Thuyết Trình Đồ Án Cuối Kỳ CE340

Thư mục quản lý mã nguồn và script sinh slide trình chiếu thuyết trình bảo vệ đồ án trực tiếp trên lớp môn học CE340 (Trí tuệ nhân tạo cho hệ thống nhúng).
Tuân thủ tiêu chuẩn học thuật UIT: **100% Slide PowerPoint (.pptx) chuẩn 16:9** (qua skill `uit:powerpoint-slides`).

## 🚀 Hướng Dẫn Sinh Slide (.pptx)

1. Cài đặt thư viện `pptxgenjs` (nếu chưa có):
```bash
npm install pptxgenjs --no-save
```

2. Chạy script sinh bộ slide:
```bash
node generate_slides.js
```
Bộ slide PowerPoint chuẩn 16:9 sẽ được xuất trực tiếp tại: `slides/presentation.pptx`.
