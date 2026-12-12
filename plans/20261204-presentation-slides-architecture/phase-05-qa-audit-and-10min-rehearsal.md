---
phase: "05"
title: "Kiểm Định Kỹ Thuật, Thẩm Định Trực Quan & Diễn Tập 10 Phút"
status: completed
effort: "1h"
owner: "Đặng Chí Thanh & Bùi Thị Mỷ Cẩm"
---

# Phase 05: Kiểm Định Kỹ Thuật, Thẩm Định Trực Quan & Diễn Tập 10 Phút

## 1. Mục Tiêu

Đảm bảo bộ slide `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` không sai lệch số liệu, không vỡ bố cục khi chiếu trên máy chiếu lớp học, video demo chạy thông suốt, và hai thành viên nói khớp đúng khung 10 phút.

## 2. Quy Trình Kiểm Định 3 Lớp

### Lớp 1 - Kiểm Định Số Liệu & Văn Bản Tự Động
- Đối chiếu chéo mọi con số trên `docs/academic/5-slide-bao-cao.md` và `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` với `docs/academic/4-bao-cao-do-an.md` và các tệp JSON:
  - `reports/empirical_benchmark_metrics.json` (`10,96 µs`, `20,37 µs`, `6,12 MB`, `6,50 MB`, `31,66 KB`, `15,61 KB`).
  - `reports/phase07_latency_memory.json` (`31,07 µs`, `51,76 µs`).
  - `reports/phase07_extended_evaluation.json` (`98,50%`, `0,6180`, `0,6178`, `108.611` luồng).
  - `reports/phase07_battery_drain.json` (`+94,2` đến `+387,6 mW`, `+1,21%` đến `+4,67%`).
  - `reports/real_nmap_test_macos.json` (`137` luồng, `24/24` cổng `filtered`, `10` cảnh báo; số RTT router `4,135 ms` chỉ có trong báo cáo, không có tệp nguồn nên không đưa lên slide).
- Viết kiểm tra tự động (trong `scripts/generate_slides_pptx.py --verify` hoặc test nhỏ) xác nhận:
  - Không có bounding box nào vượt lề `0.3 in` tới cạnh slide `13.333 × 7.5 in`.
  - Không có hai shape nội dung nào chồng đè lên nhau (overlap check).
  - Không có font size `< 10 pt`, không chứa ký tự em dash (`U+2014`) hay placeholder `{{...}}` còn sót.

### Lớp 2 - Thẩm Định Trực Quan Trên Giao Diện Thật
- Mở `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` trực tiếp bằng **Microsoft PowerPoint** hoặc **Apple Keynote** trên macOS (hoặc cài LibreOffice + `pdftoppm` để xuất ảnh thumbnail kiểm tra từng trang).
- Kiểm tra toàn bộ 18 slide ở chế độ trình chiếu toàn màn hình 16:9:
  - Chữ rõ ràng từ xa, độ tương phản cao, ảnh chụp UI và biểu đồ không mờ/bị cắt mất chú thích trục.
  - Slide 12 (Video Demo) phát thử liên kết/clip hoạt động trơn tru trên máy sẽ mang đi báo cáo.
- *(Lưu ý quy chế CE340: Việc xuất `CE340_Slide_bao_cao.pdf` để nộp lên Google Drive và gói ZIP sẽ do thành viên nhóm thực hiện thủ công từ PowerPoint nhằm bảo toàn 100% bố cục và phông chữ).*

### Lớp 3 - Diễn Tập Bấm Giờ 10 Phút & Cập Nhật Trạng Thái Dự Án
- Chạy thử buổi thuyết trình giả lập (`Thanh 295s + Cẩm 270s + chung 35s = 600s`) sử dụng `Speaker Notes` của Slide 01 -> Slide 15:
  - Cắt bớt câu chữ nói dài dòng nếu slide vượt quá `45s`.
  - Kiểm thử chuyển tiếp mượt vào Video Demo (Slide 12) rồi chốt Kết luận (Slide 13) -> Cảm ơn (Slide 15).
- Chạy `python3 verify_final.py` kiểm định tích hợp tệp `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.
- Cập nhật trạng thái hoàn thành sang `plans/20261201-cam-report-and-slides/plan.md`, `plans/edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md`, `docs/progress-log.md` và `README.md`, rồi mở Pull Request chuẩn `uu:git-split-push` trên submodule `assignments/final_exam`.

## 3. Checklist Hoàn Thành Phase 05

- [x] 100% số liệu trên slide khớp tuyệt đối với báo cáo đồ án `4-bao-cao-do-an.md` và tệp JSON (kiểm toán bởi 2 subagent độc lập).
- [x] Vượt qua kiểm tra không chồng đè khung (overlap) và không tràn lề trên cả 18 slide (`scripts/generate_slides_pptx.py` & `tests/test_slides_pptx.py`).
- [x] Duyệt trực quan toàn bộ 18 slide trên PowerPoint/Keynote và xác nhận Video Demo 2K `2:01` phát được (hoàn tất trước Đợt 1 `09/12/2026` & nộp `.pptx`/`.pdf` lên Drive).
- [x] Diễn tập bấm giờ tổng Slides 01-15 (Thanh & Cẩm hoàn tất kịch bản `10:21` kèm Video 2K `2:01` cho buổi bảo vệ Đợt 1 ngày `09/12/2026`, PR #52).
- [x] Mở PR #48, #50, #51, #52, hợp nhất vào `main` và đồng bộ con trỏ submodule lên repo cha `ce340`.
