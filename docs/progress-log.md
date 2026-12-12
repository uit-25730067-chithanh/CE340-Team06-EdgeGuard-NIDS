# NHẬT KÝ TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CE340
## DỰ ÁN: EDGEGUARD NIDS (25730067 - 25730013)

* **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340 / CE340.G12.LT.TTNT)
* **Giảng viên hướng dẫn (GVHD):** ThS. Phan Đình Duy
* **Nhóm sinh viên thực hiện (50% - 50%):**
  - **Đặng Chí Thanh (MSSV: 25730067)**: Architecture, Packet Sniffing & Evaluation Lead
  - **Bùi Thị Mỷ Cẩm (MSSV: 25730013)**: Edge AI, Data Engineering & Model Optimization Lead
* **Kế hoạch thực thi chi tiết:** 7 tuần học thuật (21/10/2026 - 08/12/2026) kèm 2 đợt nghiệm thu (09/12 & 16/12/2026) theo SSOT [plan.md](../plans/edgeguard-nids-full-submit/plan.md).

---

## 📅 NHẬT KÝ VÒNG ĐỜI SỰ KIỆN & PULL REQUESTS (REVERSE CHRONOLOGICAL EVENT LOG)

### 🟢 Ngày 12/12/2026: PR #56 - Close All Project Plans, Audit Milestones, and Synchronize Final Submission Status
* **Mã PR & Issue:** PR #56 (nhánh `docs/close-final-plans-and-status`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 07, 10, 11 - Đóng toàn bộ kế hoạch học vụ & đồng bộ trạng thái nghiệm thu môn học CE340
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Review
* **Khởi đầu & Động lực (Initial Scope):**
  - Sau khi PR #53 (Báo cáo đồ án Word UIT), PR #54 - #55 (Báo cáo Tuần 1 - 7 và Kế hoạch thực hiện) được hợp nhất vào `main` (`f075785`), đồng thời nhóm đã bảo vệ Đợt 1 ngày `09/12/2026`, xuất PDF và tải trọn bộ sản phẩm nghiệm thu (kèm gói source `25730067_25730013.zip`) lên Google Drive Nhóm 6, các tài liệu kế hoạch nội bộ và cổng `README.md` vẫn còn trạng thái `in-progress`, `planned` hoặc các checkbox `[ ]` cũ.
  - Cần mở PR tổng kết cuối kỳ để chốt toàn bộ `plans/`, đồng bộ số test thực tế (`279` items: `276 passed, 2 skipped, 1 xfailed` qua `33` module), cập nhật biểu đồ Mermaid Gantt (`12/12 :done`) và rà soát thông số trên `.github/workflows/release.yml` & `release/Install_Guide.txt`.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Rà soát và chuyển trạng thái toàn bộ `plans/edgeguard-nids-full-submit/` (`plan.md` -> `completed`, `phase-07` -> `completed` với ghi nhận trung thực giới hạn Live CPU Máy 1 `2.35%` một lõi / `0.20%` toàn máy trong Chương 4 - 5, `phase-09` chốt bàn giao, `phase-10` & `phase-11` -> `passed`), `plans/plan.md`, `plans/20261204-presentation-slides-architecture/` -> `completed`, `plans/20261201-cam-report-and-slides/plan.md` -> hoàn tất, và `plans/edgeguard-nids-academic-reporting-and-drive-sync/` (`plan.md`, `phase-02`, `phase-05` -> `passed`, đóng sạch toàn bộ checkbox).
  - Đồng bộ toàn diện `README.md` (badge `12/12 Closed`, PR #53 `Merged`, PR #56, Gantt `12/12 :done`, `279` test items), `docs/progress-log.md`, `docs/academic/README.md`, `BRAINSTORM.md` (`279` items), `docs/topic-proposal.md` (`12/12/2026`), `draft/edgeguard-app/README.md`, `release/Install_Guide.txt`, và `.github/workflows/release.yml` (`20.37 us`, `< 2.0 ms`, `6.50 MB`).
  - Rà soát sâu và cập nhật `docs/academic/2-ke-hoach-thuc-hien.md` cùng `docs/academic/2-ke-hoach-thuc-hien.xlsx` (Tuần 7 & Nghiệm thu -> `100%`, `Hoàn thành`), đồng thời cập nhật `docs/academic/3.7-bao-cao-tuan-7.md` (xóa bỏ các ghi chú PR #53 chưa hợp nhất / chờ bản Word, cập nhật kết quả Tuần 7 lên `Đạt` và Mục 4 hoàn tất `12/12/2026`) và biên dịch lại `docs/weekly-reports/3.7-bao-cao-tuan-7.docx` bằng `scripts/generate_weekly_docx.py 7`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `plans/plan.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-07`, `phase-09`, `phase-10`, `phase-11`.
  - `plans/20261204-presentation-slides-architecture/plan.md`, `phase-05-qa-audit-and-10min-rehearsal.md`, `plans/20261201-cam-report-and-slides/plan.md`.
  - `plans/edgeguard-nids-academic-reporting-and-drive-sync/plan.md`, `phase-02..phase-05*.md`.
  - `README.md`, `BRAINSTORM.md`, `docs/topic-proposal.md`, `docs/progress-log.md`, `docs/academic/README.md`, `docs/academic/2-ke-hoach-thuc-hien.md`, `docs/academic/2-ke-hoach-thuc-hien.xlsx`, `docs/academic/3.7-bao-cao-tuan-7.md`, `docs/weekly-reports/3.7-bao-cao-tuan-7.docx`, `draft/edgeguard-app/README.md`, `release/Install_Guide.txt`, `.github/workflows/release.yml`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `QT_QPA_PLATFORM=offscreen python3 verify_final.py`: `7/7` tầng `PASSED` (`276 passed, 2 skipped, 1 xfailed`, `12/12` milestones trong Mermaid Gantt khớp 100% với SSOT `plan.md` và artifact vật lý, gói ZIP Layer 6 `11.24 MB, 88 files`, `submit/` sạch).
  - `python3 scripts/doc_scout.py` và `python3 scripts/verify_progress_log.py`: `PASSED` (0 em dash, 0 raw LaTeX, 0 liên kết hỏng).

### 🟢 Ngày 10/12/2026: PR #55 - Update Weekly Report Generator for Media Support and Synchronize Weekly Schedules
* **Mã PR & Issue:** PR #55 (nhánh `feat/weekly-docx-media-and-sync`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Hệ thống Báo cáo Tiến độ Tuần (Phase 02 `edgeguard-nids-academic-reporting-and-drive-sync`) & Kiểm định tự động
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Khởi đầu & Động lực (Initial Scope):**
  - Kiểm toán toàn bộ báo cáo tuần `3.1` - `3.7` cho thấy `scripts/generate_weekly_docx.py` chưa hỗ trợ chèn ảnh/đoạn văn thường, cột bảng bị co đều bằng `w:tblGrid`, hạn nộp tuần 4 - 7 trong `phase-02-weekly-progress-reports.md` lệch sang Chủ nhật, và `docs/academic/2-ke-hoach-thuc-hien.md`/`.xlsx` vẫn đóng băng tại `11/11/2026`.
  - Xử lý lỗi flaky cold-start ở `test_gui_exits_cleanly_on_sigint` khi chạy nối tiếp cuối bộ `verify_final.py`, đồng thời kéo PR #54 vừa hợp nhất vào nhánh PR #55 để nâng cấp luôn Tuần 7 theo cùng chuẩn định dạng Word/ảnh/bảng.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Mở rộng `scripts/weekly_docx_lib.py` và `scripts/generate_weekly_docx.py` hỗ trợ chèn ảnh Markdown (`[[Hình ... | đường_dẫn]]` và cú pháp ảnh chuẩn), đoạn văn thường, căn phải cột số, khóa độ rộng cột cố định `9360 dxa` qua `w:tblLayout="fixed"` + `w:tblGrid` + `w:tcW`, căn giữa dọc ô `w:vAlign="center"`, tăng khoảng đệm ô, giãn dòng, tô nền xen kẽ và kiểm tra khớp `inline_shapes`; bổ sung `tests/test_weekly_docx.py` (`3 passed`, kiểm định chèn ảnh/bảng, biên dịch Tuần 1 - 7 và hợp đồng XML bảng/căn giữa dọc).
  - Cập nhật tiến độ `2-ke-hoach-thuc-hien.md`/`.xlsx` (đồng bộ căn giữa dọc ô `C9:C16`), nâng cấp báo cáo Tuần `3.7` kèm hình/bảng thực nghiệm, và đăng ký `SIGINT`/`SIGTERM` sớm trong `draft/edgeguard-app/main.py`.
  - Vòng review của Bùi Thị Mỷ Cẩm (commit `3cc07d3` và review `PRR_kwDOVYKRAs8AAAABdqIPoA`):
    + Tách riêng mốc đợt `02/12` (`192.168.1.132`, 10 cảnh báo xác suất `0,78 - 0,90`, 137 luồng xác suất `0,72 - 0,91`, 24/24 cổng `filtered` lúc `15:51` trong ảnh `08`) với đợt `--live-firewall` `03/12 - 04/12` (`192.168.1.136`, ảnh `09` - `15`), đổi ngày ký `3.7-bao-cao-tuan-7.md`/`.docx` sang `10/12/2026`.
    + Bảo toàn `docs/academic/1-de-cuong-chi-tiet.md` và `1_de_cuong_chi_tiet.docx` theo đúng bản kế hoạch gốc ký ngày `05/11/2026` (gỡ bỏ `scripts/generate_de_cuong_docx.py`) để không làm sai lệch mốc đối chiếu Chương 5, đồng thời ghi chú rõ nội dung & ngày cập nhật đồng bộ (`10/12/2026`) trong `docs/topic-proposal.md`.
    + Giữ toàn bộ bảng tổng hợp và biểu đồ minh họa bổ sung cho Tuần `3.1` - `3.6` (vì đây là minh họa trực quan cho kết quả đã làm trong đúng tuần đó), kèm mục `Cập nhật bổ sung tài liệu (10/12/2026)` ở từng tệp ghi rõ nội dung nào được bổ sung/sửa ngày nào và ngày xuất gốc của ảnh, đồng thời giữ nguyên chỉ tiêu gốc (`3.1`, `3.2`) và ngày ký gốc (`14/11`, `28/11`, `01/12`); sửa bảng hạn nộp trong `phase-02-weekly-progress-reports.md` theo quy tắc "thứ Bảy tuần sau" (`21/11`, `28/11`, `05/12`, `12/12/2026`), bỏ các mốc trang chưa hợp nhất của PR #53 khỏi nhánh PR #55, cập nhật 19 ảnh xem trước mới trên nhánh `assets/doc-previews` (`51f3f8b`), đồng bộ mô tả PR #55 và đăng bình luận mới trả lời `@25730013` ở cuối luồng.
  - Rà soát tràn chữ và ngắt dòng toàn bộ `3.1` - `3.7` và `2-ke-hoach-thuc-hien.xlsx`:
    + Nâng cấp `weekly_docx_lib.py` và `generate_weekly_docx.py` với đo độ rộng chữ theo phông `Times New Roman` (`_measure_pt`), cỡ chữ bảng `10.5 pt` cho bảng `>= 5` cột, bảo vệ NBSP (`protect_inline_units`) cho đơn vị đo (`±`, `µs`, `ms`, `mW`, `MB`, `KB`, `GB`), cặp khoảng `[a; b]` và cụm 2 từ khóa (`tỷ lệ`, `trạng thái`, `hoàn thành`, `mở rộng`...), hỗ trợ `<w:br/>` xuống dòng có chủ đích, tách dòng sạch cho tên hai thành viên trong khối chữ ký kèm `keep_next`, và thu gọn khoảng đệm sau bảng.
    + Nới rộng cột `2-ke-hoach-thuc-hien.xlsx` (`B=26.5`, `C=108.0`, `D=27.5`, `E=22.5`, `F=21.5`) và ngắt tiêu đề hàng `A1` sau `CE340` (`height=42`) để tránh rớt chữ đơn lẻ ở tiêu đề và nội dung các tuần.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `scripts/weekly_docx_lib.py`, `scripts/generate_weekly_docx.py`, `draft/edgeguard-app/tests/test_weekly_docx.py`.
  - `draft/edgeguard-app/main.py`, `draft/edgeguard-app/tests/test_gui_app.py`.
  - `docs/academic/README.md`, `docs/academic/2-ke-hoach-thuc-hien.md`, `docs/academic/2-ke-hoach-thuc-hien.xlsx`, `docs/academic/3.1..3.7-bao-cao-tuan-*.md`, `docs/weekly-reports/3.1..3.7-bao-cao-tuan-*.docx`, `docs/topic-proposal.md`, `docs/academic/5-slide-bao-cao.md`, và `plans/`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/generate_weekly_docx.py 1` đến `7`: `[OK]`, khớp `.md`, XML kiểm định `0` ô thiếu `w:vAlign="center"` trên tất cả các bảng (`max_tblW=9360`), `3.3..3.7` nhúng đủ `2, 2, 1, 4, 6` hình.
  - `pytest -q draft/edgeguard-app/tests/test_weekly_docx.py`: `3 passed`; `scripts/doc_scout.py` (`73` tệp) & `scripts/verify_progress_log.py` (`52` PRs): `PASSED`.
  - `QT_QPA_PLATFORM=offscreen python3 verify_final.py`: đạt `7/7` tầng `PASSED` (`273 passed, 2 skipped, 1 xfailed in 43.83s`; `229/229` liên kết hợp lệ; gói ZIP `5,08 MB, 86` tệp).

### 🟢 Ngày 10/12/2026: PR #54 - Add Week 7 Progress Report
* **Mã PR & Issue:** PR #54 (nhánh `docs/cam-weekly-report-week-07`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Hệ thống Báo cáo Tiến độ Tuần Định kỳ (Phase 02 `edgeguard-nids-academic-reporting-and-drive-sync` - Tuần 7)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thiện Báo cáo Tiến độ Tuần 7 (02/12/2026 - 08/12/2026) dưới dạng Markdown SSOT (`docs/academic/3.7-bao-cao-tuan-7.md`) và bản Word (`docs/weekly-reports/3.7-bao-cao-tuan-7.docx`) sinh bằng `scripts/generate_weekly_docx.py`.
  - Tổng hợp kết quả tuần 7: kiểm thử `nmap` thật qua Wi-Fi (137 luồng, 24/24 cổng, 10 cảnh báo) và chặn IP bằng tường lửa thật (PR #44, #47), đo xả pin (PR #46), bản nháp báo cáo đồ án Markdown (PR #43, #45), slide và video demo (PR #48, #50, #51), kiểm định trên Windows (PR #49).
  - Các mốc sau kỳ báo cáo (PR #52 hợp nhất ngày 09/12, PR #53 mở ngày 09/12) được ghi rõ là sau kỳ.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (tự rà soát số liệu trước khi mở PR): đối chiếu số liệu với `reports/real_nmap_test_macos.json` và `reports/phase07_battery_drain.json`; phần việc review ghi theo góp ý thực tế trên các PR #39, #41, #43, #50.
  - Vòng 2 (cập nhật mốc sau kỳ): bổ sung ý về PR #53 ở mục 3.4 vì script Word đã có PR sau kỳ báo cáo; PR #52 ghi rõ hợp nhất ngày 09/12, sau kỳ.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Báo cáo tuần 7: `docs/academic/3.7-bao-cao-tuan-7.md`, `docs/weekly-reports/3.7-bao-cao-tuan-7.docx`.
  - Đồng bộ `docs/academic/README.md`, `docs/progress-log.md`, `plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-02-weekly-progress-reports.md`, `plans/edgeguard-nids-academic-reporting-and-drive-sync/plan.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python scripts/generate_weekly_docx.py 7`: `.docx` khớp `.md`; Word đếm 5 trang.
  - `scripts/doc_scout.py`: PASSED.

### 🟢 Ngày 09/12/2026: PR #53 - Compile Final Academic Report Word Document From Updated Buoi 7 Template
* **Mã PR & Issue:** PR #53 (nhánh `feat/phase-09-final-report-docx`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 09, kế thừa bản nháp PR #43 để hoàn thiện báo cáo cuối kỳ theo quy chuẩn Buổi 7 và biên dịch tệp Word chuẩn biểu mẫu ThS. Phan Đình Duy (đồng tác giả & phản biện chéo hai chiều)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067) & Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013), Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Review (`gemini-3.5-flash-lite`)
* **Khởi đầu & Động lực (Initial Scope):**
  - Kế thừa bản nháp 5 chương từ PR #43, sau buổi bảo vệ đợt 1 ngày `09/12/2026`, giảng viên cập nhật biểu mẫu `docs/templates/4_mau_bao_cao_do_an.docx` (đổi đơn vị sang `KHOA KHOA HỌC MÁY TÍNH`, bổ sung Mục `1.5 Tỷ lệ đóng góp của các thành viên`), yêu cầu dùng trực tiếp file mẫu giữ nguyên style, lề, khung bìa, Mục lục/Danh mục tự động, `Normal` canh đều hai bên và trích dẫn IEEE chuẩn Word.
  - Hai thành viên phối hợp song song và phản biện chéo trên cùng PR: Thanh xây dựng bộ biên dịch Template-First độc lập để sinh `docs/CE340_Bao_cao_do_an.docx` với độ phủ 100% (không tự động xuất PDF), còn Cẩm rà soát toàn bộ nội dung học thuật theo quy chuẩn Buổi 7 và kiểm chứng hiển thị trực tiếp trên Microsoft Word.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Đặng Chí Thanh (`9cbc8c4`, `0815a01`, `76b148d`): cập nhật biểu mẫu `4_mau_bao_cao_do_an.docx`, bổ sung Mục `1.5. Tỷ lệ đóng góp của các thành viên` (Bảng 1.2 phân công 50% - 50% khớp 52 PRs), đồng bộ trạng thái video demo 2:01 và xây dựng bộ 3 module độc lập (`scripts/report_docx_xml.py`, `scripts/report_docx_blocks.py`, `scripts/generate_report_docx.py`) bảo toàn 10 sections, viền bìa `thinThickSmallGap`, `Caption` động `STYLEREF 1 \s` + `SEQ`, `updateFields=true` và IEEE `b:Sources` XML.
  - Bùi Thị Mỷ Cẩm (`6f1c8c1`, `4e309e2`, `107be1f`, `00a193e`): ghép bản rà soát Buổi 7 vào `docs/academic/4-bao-cao-do-an.md` (Mục 2.4 Wilson/McNemar, tài liệu [14], [15], Chương 4 viết lại với Bảng 4.1 và Bảng 4.4, chọn lọc còn 14 hình, Chương 5 đối chiếu kế hoạch và hạn chế), vẽ lại `report_architecture.png` 2 giai đoạn, dựng lại `.docx` đếm 59 trang trên Word (Chương 2 dài 6 trang), cập nhật `test_report_docx.py` và phản biện chỉ ra 3 lỗi cần khắc phục (`PyYAML`, tách tác giả `et al.`, tham chiếu `audit_docx_xml.py`).
  - Đặng Chí Thanh tiếp thu phản biện (`570e3be`, `a4dda0b`, `ceae28a`): bỏ dòng `CỬ NHÂN NGÀNH ...` trên 2 trang bìa (chỉ giữ `KHOA KHOA HỌC MÁY TÍNH`), sửa hàm `_split_authors` tách sạch `et al.` và `Ed.` độc lập, bổ sung `PyYAML>=6.0.0` vào `draft/edgeguard-app/requirements-dev.txt`, cập nhật `scripts/doc_scout.py`, xóa `w:ind` thừa để căn giữa 2 trang bìa và phân bổ lại `min_widths` trong `_build_table` (`report_docx_blocks.py`) tránh bóp cột cuối `Bảng 1.2`.
  - Vòng chuẩn hóa nghiệm thu cuối cùng trên PR #53 (`4-bao-cao-do-an.md` và bộ sinh `.docx`): kiểm toán lại toàn văn theo dặn dò Buổi 1, 3, 5, 7 của ThS. Phan Đình Duy và biểu mẫu 10 sections: bỏ `LỜI CẢM ƠN` để khớp 100% khung 10 sections của biểu mẫu, bỏ dấu vết nội bộ kho mã nguồn (`PR #33`, CI run ID, tên kiểm thử Word/PPTX, ghi chú `notebook 01 - 05`, đường dẫn `.json`/`.py` trong tiêu đề bảng và chú thích), bổ sung `Bảng 3.3` đặc tả đủ 15 đặc trưng luồng mạng và `Phụ lục A` đối chiếu mã nguồn tái lập, đánh số lại toàn bộ 15 tài liệu tham khảo đúng thứ tự xuất hiện chuẩn IEEE (`[1]..[15]`), điền sẵn danh mục cached cho `MỤC LỤC` / `DANH MỤC HÌNH VẼ` / `DANH MỤC BẢNG`, cắt gọn dòng trống thừa ở 2 trang bìa và xử lý tác giả tổ chức `<b:Corporate>` trong `customXml/item1.xml`.
  - Vòng rà soát tràn dòng và phân bổ bảng biểu (`4-bao-cao-meta.yaml`, `4-bao-cao-do-an.md`, `generate_report_docx.py`, `report_docx_blocks.py`): chỉnh cỡ tiêu đề Bìa 1 - Bìa 2 về `15.0 pt` kèm ngắt dòng có chủ đích trước `XÂM NHẬP` / `Intrusion`, rút gọn chú thích `Bảng 1.1` và `Hình 4.8` về 1 dòng, áp dụng bảo vệ NBSP `_protect_units` (đơn vị đo, `±`, khoảng `a - b`, `[a; b]`, cụm từ ngắn) giữ nguyên hoa/thường, bộ phân bổ cột 2 tầng dựa trên phông `Times New Roman` (`hard_min` -> `soft_min` -> `desired_pts`, đệm ngang `75 dxa`, cỡ chữ bảng `10.0 pt` với `>= 7` cột / `10.5 pt` với `5 - 6` cột), và gắn `keep_next=True` cho các câu dẫn hai chấm ngay trước bảng/hình.
  - Bùi Thị Mỷ Cẩm rà soát vòng cuối: mục 4.3.7 ghi lại đúng 276 ca kiểm thử (trước đó lùi về số cũ 270/267), làm rõ 4 phép dò `nmap` là `-sS`/`-sT` vào cổng mở và cổng đóng (`scripts/evaluate_flow_classification.py`, `PROBES`), bỏ câu "tiêu chí duy nhất chưa đạt" ở mục 5.1, sửa tham chiếu kiểu quét Null/FIN/UDP sang mục 5.2, tách hai đợt thử thực địa 02/12 và 03/12 - 04/12 trong Phụ lục A.
  - Bùi Thị Mỷ Cẩm đối chiếu lại toàn văn với tệp số liệu và mã nguồn trước khi chỉnh tay định dạng: mục 3.3.3 ghi thời gian chống lặp cảnh báo 15 s theo `tray_app.py` (PR #44 đổi từ 3 s; đợt 02/12 dùng 3 s); mục 4.3.6 ghi mô hình seed 42 trùng bản FP32 gốc ở ngưỡng 0,70 (911/909), không phải bản INT8 đang triển khai (912/902); RSS lõi AI trên CI Linux vượt 10 MB ở 5 lần từ 24/11 đến 11/12 (10,54 - 10,68 MB), thay cho "2/59" không tái lập được mẫu số (cùng sửa `README.md`, `docs/edge-nids-architecture.md`, kế hoạch Phase 07); Phụ lục A sửa tên `evaluate_extended.py`, `rtt_augmentation_experiment.py`, bổ sung `measure_live_cpu.py`, `evaluate_flow_classification.py` và dòng script sinh hình.
  - Vòng rà soát trực quan, số liệu bổ sung Máy 1/2 & chuẩn hóa footnote (`4-bao-cao-meta.yaml`, `docs/academic/assets/uit-logo.png`, `4-bao-cao-do-an.md`, `generate_report_docx.py`, `report_docx_xml.py`, `report_docx_blocks.py`): ghép đủ các sửa đổi của Cẩm từ `57b8793` và đo bổ sung trên hai máy; chèn logo UIT lên 2 trang bìa kèm `CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO` (Bold, `14.0 pt`); đổi header bảng sang xám đậm trung tính `#CCCCCC` chữ đen `#000000` (giữ bản vá tìm font Windows/Linux của Cẩm); thêm `<w:suff w:val="space"/>` và `firstLine=0` cho `Heading1..4`, thu gọn giãn dòng danh sách; bổ sung số đo đối chứng CPU FP32 Máy 1 (`2,348%`, Cẩm đo tại `phase07_live_cpu_fp32.json`), CPU Máy 2 (`FP32 0,97%` vs `INT8 1,56%` tại `phase07_live_cpu_macos_fp32.json`, `phase07_live_cpu_macos_int8.json`), `Energy Impact` riêng tiến trình trên Máy 2 (`10,06` vs `11,24`, chỉ `0,19% - 0,22%` toàn máy) và RTT Wi-Fi `en0 -> 192.168.1.1` (`median 5,00 ms`, `avg 11,17 ms`) hoàn thiện trọn vẹn 14 chỉ số Bảng 4.4 không còn ô "Chưa đo"; nâng cấp trích dẫn IEEE `[1]..[15]` thành số mũ clickable (`ref_n`) kèm `customXml/item1.xml` và gắn tự động `22` footnote Word gốc (`word/footnotes.xml`) gắn liền với từng `[n]` duy nhất trong mỗi mục (di chuyển động theo trang khi chỉnh ngắt dòng trên Word).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `docs/templates/4_mau_bao_cao_do_an.docx`, `docs/academic/4-bao-cao-do-an.md`, `docs/academic/4-bao-cao-meta.yaml`, `docs/academic/assets/uit-logo.png`, `docs/CE340_Bao_cao_do_an.docx`.
  - `draft/edgeguard-app/reports/phase07_live_cpu_fp32.json`, `draft/edgeguard-app/reports/phase07_live_cpu_macos_fp32.json`, `draft/edgeguard-app/reports/phase07_live_cpu_macos_int8.json`.
  - `scripts/report_docx_xml.py`, `scripts/report_docx_blocks.py`, `scripts/generate_report_docx.py`, `draft/edgeguard-app/requirements-dev.txt`, `draft/edgeguard-app/tests/test_report_docx.py`.
  - `verify_final.py`, `scripts/doc_scout.py`, `plans/edgeguard-nids-full-submit/plan.md`, `plans/edgeguard-nids-full-submit/phase-09-academic-report-documentation.md`, `README.md`, `docs/progress-log.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/generate_report_docx.py`: sinh `docs/CE340_Bao_cao_do_an.docx` (`images=14`, `tables=17`, `refs=15`, `footnotes=22`, `bib_xml=True`, 0 dòng Markdown thất lạc).
  - `python3 -m pytest draft/edgeguard-app/tests/test_report_docx.py -v`: `3 passed` (kiểm tra 10 sections, 2 ảnh logo UIT trên bìa, `CỬ NHÂN NGÀNH TRÍ TUỆ NHÂN TẠO`, `w:suff=space`, `14 SEQ Hình`, `15 SEQ Bảng`, `>= 15` siêu liên kết IEEE số mũ tới bookmark `ref_n`, `22` footnote trích dẫn trong `word/footnotes.xml`, header bảng `#CCCCCC` chữ đen, danh mục cached `TOC`/`LOF`/`LOT`, `0` placeholder).
  - `python3 scripts/doc_scout.py` và `QT_QPA_PLATFORM=offscreen python3 verify_final.py`: đạt `7/7` tầng (`273 passed, 2 skipped, 1 xfailed` trên Unix; kiểm định OpenXML bổ sung bằng `audit_docx_xml.py` của skill cục bộ `.agents/skills/academic-report` đạt `PASS`).
  - `verify_final.py` trên Windows 11, Python 3.12 (`.venv`, có CSV CIC-IDS2017 gốc trong `tmp/`): `7/7` tầng PASSED (`272 passed, 3 skipped, 1 xfailed`, 276 mục; 3 mục bỏ qua gồm 2 test chỉ chạy trên Unix và 1 test SIGINT), gói ZIP `5,14 MB`, `86` tệp.

### 🟢 Ngày 09/12/2026: PR #52 - Refine All 18 Defense Slides With Slidesgo Emerald Frames, Single-Card Shadows, and Checkpoints
* **Mã PR & Issue:** PR #52 (nhánh `feat/slide-overhaul-slidesgo-emerald`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 10, đại tu toàn bộ bộ slide và kịch bản thuyết trình chuẩn bị bảo vệ ngày 09/12/2026
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Review (`gemini-3.5-flash-lite`)
* **Khởi đầu & Động lực (Initial Scope):**
  - Tổng duyệt thực tế (`48m37s`) cho thấy hiệu ứng click-to-reveal `<p:timing>` gây kẹt phím `Back`, Slide 12 nhúng MP4 hiện khung trắng xóa trên macOS, mật độ chữ trên slide còn dày và các thẻ nội dung cũ dùng hai hình chữ nhật xếp chồng tạo cảm giác gượng ép.
  - Cần đồng bộ kịch bản nói `10:21` không sáo rỗng cùng hệ thống slide sử dụng bảng màu gốc của ứng dụng (`#10B981`, `#065F46`, `#18181B`, `#F5F6F7`).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Thiết kế 4 hoạt cảnh vector nền trong suốt (`slide_illus_gen.py`) và 6 biến thể khung kiến trúc Slidesgo `A-F` (`slide_bg_gen.py`) với lề an toàn tách biệt tiêu đề, nội dung và chân trang.
  - Đổi phông chữ sang `Aptos`, gỡ bỏ hoàn toàn `<p:timing>` để giữ chuyển cảnh mờ `300 ms`, hợp nhất mỗi thẻ thành một hình khối bo góc duy nhất kèm bóng đổ mềm OpenXML `<a:outerShdw>` và rút gọn nội dung 18 slide thành checkpoint dễ quét mắt; xử lý gợi ý từ Gemini Code Review về đường dẫn tương đối tới `draft/edgeguard-app/slides/assets/` và phương án liên kết Video 2K ở Slide 12.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/slides/script.md`, `docs/academic/5-slide-bao-cao.md`, `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (`1,74 MB`, 18 slide).
  - `scripts/slide_bg_gen.py`, `scripts/slide_illus_gen.py`, `scripts/slide_style.py`, `scripts/slide_xml_fx.py`, `scripts/slides_part_a.py`, `scripts/slides_part_b.py`, `scripts/generate_slides_pptx.py` và `draft/edgeguard-app/slides/assets/`.
  - `README.md` và `docs/progress-log.md` đồng bộ các mốc PR #51 và PR #52.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/generate_slides_pptx.py`: `Verification PASSED: 18 slides clean` (`1,74 MB`).
  - `python3 -m pytest draft/edgeguard-app/tests/test_slides_pptx.py -v`: `3 passed`.
  - `python3 verify_final.py`: đạt `7/7` tầng (`270 passed, 2 skipped, 1 xfailed`, `217` liên kết hợp lệ, gói ZIP `2,96 MB` / `85` tệp).

### 🟢 Ngày 08/12/2026: PR #51 - Clarify Holdout vs Extended Accuracy and False Alert Wording in Slides 07 and 09
* **Mã PR & Issue:** PR #51 (nhánh `fix/cam-slide-07-09-wording`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 10, chuẩn hóa thuật ngữ thực nghiệm trên Slide 07 và Slide 09
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Lời thuyết trình Slide 09 gộp chung hai tập đánh giá (`400` mẫu holdout và `108.611` luồng mở rộng) khiến dễ hiểu nhầm `98,5%` là accuracy trên `108.611` luồng.
  - Slide 07 đặt cạnh `60/70` (một kịch bản chờ `0,5 s`) với `0/35` (toàn bộ `35` cấu hình) cần tách rõ phép đo.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Tác giả Bùi Thị Mỷ Cẩm tách rõ số liệu holdout (`394/400`) với recall mở rộng (`910/922`) và báo nhầm (`1.113/107.689`); ghi rõ bối cảnh kịch bản trình duyệt mở sẵn ở Slide 07.
  - Đặng Chí Thanh tinh chỉnh câu chữ Speaker Notes, đồng bộ cấu hình RAM `16 GB` và vá trực tiếp 3 phần XML trong tệp `.pptx` đã commit.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `docs/academic/5-slide-bao-cao.md`, `draft/edgeguard-app/slides/script.md`, `scripts/slides_part_a.py`, `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `pytest draft/edgeguard-app/tests/test_slides_pptx.py`: `3 passed`; `verify_final.py` trên Windows 11 đạt `7/7` tầng (`269 passed, 3 skipped, 1 xfailed`); `scripts/verify_progress_log.py` đạt `PASSED`.

### 🟢 Ngày 07/12/2026: PR #50 - Embed the Demo Video in Slide 12 and Ground Slide Figures in Source Files
* **Mã PR & Issue:** PR #50 (nhánh `fix/cam-slide-number-sync`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 10, rà soát bộ slide sau PR #48
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Đối chiếu số trên 18 slide với `draft/edgeguard-app/reports/*.json`: khoảng 40 số khớp; 3 chỗ không có tệp nguồn hoặc lệch nguồn (RTT router 4,14 ms; RSS CI 10,55 MB; số test 270 đạt trên Windows).
  - Slide 11 ghi 137 luồng trong khi `real_nmap_test_macos.json` ghi `portscan_flows_from_attacker = 147`; hai ảnh popup cuối hiện hai IP máy tấn công khác nhau.
  - Video demo `CE340 - Demo - Nhóm 6.mp4` (2:01) đã tải lên Drive 06/12 nhưng `demo/Link_video_demo.txt` vẫn ghi bản nháp chưa lồng tiếng; nhóm muốn phát video ngay trên slide.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Đặng Chí Thanh rà soát PR #50: đính chính Slide 12 dùng bản gốc 2K (2210x1440, 60 fps, không nén) khi trình chiếu trực tiếp trên máy (không đẩy video nặng lên GitHub); chuyển `demo/Link_video_demo.txt` sang tiếng Việt có dấu và bổ sung `demo/demo_script_short.md` (kịch bản lồng tiếng 02:00).
  - Giữ 137: 10 mục thừa trong tệp JSON là mục nhật ký do `_on_tray_alert` (`app_controller.py`) ghi thêm cho mỗi cảnh báo (`src_port` 0); ghi rõ cách đếm ở báo cáo và `draft/edgeguard-app/reports/README.md`.
  - Nhóm chốt giữ nguyên video 2:01 (không cắt), nên thời lượng trình bày thành khoảng 10:51.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `scripts/slides_part_b.py`: Slide 12 hỗ trợ nhúng video khi có tệp cục bộ (`*.mp4` không commit; trình chiếu trực tiếp trên máy dùng bản gốc 2K 60 fps không nén), không có thì dùng 2 ảnh kèm link; bỏ số RTT router; ghi chú ảnh Slide 11; số test Unix và Windows ở Slide 18; mốc thời gian Slide 12 - 15.
  - `scripts/slide_xml_fx.py`: giữ `<p:timing>` phát video của `add_movie`; `scripts/slide_style.py`, `scripts/slides_part_a.py`: chữ dải Slide 1 màu trắng, chú thích, bảng và tài liệu tham khảo 11,5 - 12 pt.
  - `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (20,52 MB, có video), `draft/edgeguard-app/tests/test_slides_pptx.py`, `.gitignore`.
  - Đồng bộ `README.md`, `docs/academic/4-bao-cao-do-an.md`, `docs/academic/5-slide-bao-cao.md`, `draft/edgeguard-app/slides/script.md`, `draft/edgeguard-app/slides/README.md`, `demo/Link_video_demo.txt`, `demo/demo_script_short.md` và các tệp kế hoạch liên quan.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python scripts/generate_slides_pptx.py`: `Verification PASSED: 18 slides clean`, có và không có video; `test_slides_pptx.py` 3/3 ở cả hai trường hợp.
  - `verify_final.py` trên Windows 11, Python 3.12.10: 7/7 tầng, 269 passed, 3 skipped, 1 xfailed (273 mục); ZIP nộp bài 21,74 MB, 85 tệp.

### 🟢 Ngày 04/12/2026: PR #48 - Build 10-Minute Defense Slide Deck With Empirical Evidence and OOXML Animations
* **Mã PR & Issue:** PR #48 (nhánh `feat/phase-10-presentation-slides`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 10 - Bộ Slide Thuyết trình 16:9 chuẩn UIT (10 phút báo cáo + 5-10 phút Q&A)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067) & Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013), Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Rà soát code mới nhất trên `main` cho thấy quy chuẩn thời lượng báo cáo đã thống nhất ở mức **10 phút báo cáo + 5-10 phút hỏi đáp** (thay cho bản nháp 15 phút / 22 slide trước đó).
  - Lập kế hoạch 5 phase phân rã từng màn hình tại `plans/20261204-presentation-slides-architecture/` xoay quanh thông điệp "Laptop chính là thiết bị nhúng, card Wi-Fi là cảm biến, chi phí phần cứng 0 VNĐ", tích hợp các trang khung bắt buộc, ảnh chụp thật, biểu đồ 300 DPI và Slide 12 kẹp Video Demo gần cuối.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Biên soạn nguồn chân lý `docs/academic/5-slide-bao-cao.md` và bộ sinh `python-pptx` tách module (`scripts/slide_style.py`, `scripts/slide_xml_fx.py`, `scripts/slides_part_a.py`, `scripts/slides_part_b.py`, `scripts/generate_slides_pptx.py`) kế thừa biểu mẫu `docs/templates/5_mau_slide_bao_cao.pptx` kèm hiệu ứng chuyển trang `<p:transition>` và animation `<p:timing>` có `<p:bldLst>`.
  - Kiểm toán đối chứng nhiều vòng: tái thiết kế v2 theo phong cách khối vuông UIT (bỏ hoàn toàn khung bo góc, viền dày và nhãn `Tên | Giây` trên slide), thay các đồ thị Graphviz lỗi nét bằng sơ đồ khối vector native PowerPoint (Slides 04-07), hiển thị nổi bật luồng 4 ảnh chụp thật `docs/screenshots/{01,02,09,11}` + đối chứng `{08,12}` (Slides 11-12), thay `12_live_blocked_ips_active.png` bằng ảnh nền trong suốt `1024x826` (`16:23:52 04/12/2026`, `Active blocks: 1 | Total history: 11`), chuẩn hóa tiêu đề `Seed đạt (/5)` Slide 17, căn chuẩn khung tiêu đề `x=0.85` / số trang `x=11.95`, triệt tiêu tràn dọc hộp chữ trên Slides 07, 10, 13, 15; bổ sung kịch bản văn nói 10 phút chia 2 khối liền mạch (`Thanh 01-07 + lồng tiếng video`, `Cẩm 08-15`, `~1.019` từ nói trực tiếp + `~70s` clip) tại `draft/edgeguard-app/slides/script.md`, đặt tệp slide đầu ra về `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (cùng nhánh `real_alt` trong `build_submit_package.py`) và đồng bộ 100% với `Speaker Notes` & `5-slide-bao-cao.md`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Kế hoạch & SSOT: `plans/20261204-presentation-slides-architecture/plan.md` (`phase-01`..`phase-05`), `docs/academic/5-slide-bao-cao.md`, `draft/edgeguard-app/slides/script.md`, `draft/edgeguard-app/slides/README.md`, `draft/edgeguard-app/requirements-dev.txt`, `docs/screenshots/12_live_blocked_ips_active.png` & `docs/screenshots/README.md`.
  - Công cụ & Slide đầu ra: `scripts/generate_slides_pptx.py`, `scripts/slide_style.py`, `scripts/slide_xml_fx.py`, `scripts/slides_part_a.py`, `scripts/slides_part_b.py`, `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx` (`3.11 MB`, 15 slide chính + 3 phụ lục Q&A).
  - Kiểm thử & đồng bộ: `draft/edgeguard-app/tests/test_slides_pptx.py` (3 tests), `README.md`, `docs/progress-log.md`, `plans/20261201-cam-report-and-slides/plan.md`, `plans/edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md`, `plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-04-presentation-slides-and-demo-video.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/generate_slides_pptx.py` đạt `Verification PASSED: 18 slides clean` (0 overlap, 0 tràn lề, 0 em-dash, 0 raw LaTeX, 0 `roundRect`, 100% ảnh giữ nguyên tỷ lệ tự nhiên).
  - `pytest draft/edgeguard-app/tests -rs` đạt `270 passed, 2 skipped, 1 xfailed` (273 mục); `verify_final.py` đạt `7/7` tầng PASSED (`4.33 MB` ZIP, `85` tệp); `doc_scout.py --dry-run` đạt PASSED (0 cảnh báo).

### 🟢 Ngày 04/12/2026: PR #49 - Skip SIGINT GUI Test on Windows and Report Windows Test Result
* **Mã PR & Issue:** PR #49 (nhánh `fix/cam-windows-sigint-test`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 08, giữ bộ kiểm định chạy được trên Windows
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Sau PR #44, `verify_final.py` trên Windows dừng ở tầng 5: `test_gui_exits_cleanly_on_sigint` gọi `Popen.send_signal(SIGINT)`, Windows chỉ nhận `SIGTERM`, `CTRL_C_EVENT`, `CTRL_BREAK_EVENT` nên báo `ValueError: Unsupported signal: 2`. CI chạy trên Linux nên không lộ lỗi.
  - `SIGTERM` trên Windows gọi `TerminateProcess`, ứng dụng không bắt được; `CTRL_C_EVENT` gửi cho cả console nên dừng luôn pytest. Không có cách gửi Ctrl+C riêng cho tiến trình con trong test.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Chờ review của Đặng Chí Thanh.
  - Giữ phạm vi nhỏ: không đổi mã ứng dụng (`main.py` vẫn bắt SIGINT như PR #44), chỉ đổi điều kiện chạy test trên Windows và câu kết quả ở báo cáo.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/tests/test_gui_app.py`: đánh dấu bỏ qua test SIGINT trên Windows, giống 2 test chỉ chạy được trên Unix đã có.
  - `docs/academic/4-bao-cao-do-an.md` mục 4.3.6: ghi đúng kết quả trên Windows (266 đạt, 3 bỏ qua, 1 xfail trên 270 mục).
  - Đồng bộ `README.md` và `docs/progress-log.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Trước sửa, trên Windows 11, Python 3.12.10: 266 passed, 1 failed, 2 skipped, 1 xfailed; `verify_final.py` tầng 5 FAILED.
  - Sau sửa: 266 passed, 3 skipped, 1 xfailed; `verify_final.py` 7/7 tầng. Trên Linux và macOS test vẫn chạy, số mục không đổi (270).

### 🟢 Ngày 03/12/2026: PR #46 - Measure Battery Drain With and Without EdgeGuard on Machine 1
* **Mã PR & Issue:** PR #46 (nhánh `feat/phase-07-cam-battery-drain`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phase 07, đo năng lượng (quyết định của nhóm ngày 02/12/2026 thay đại lượng thay thế là thời gian CPU)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Biểu mẫu báo cáo yêu cầu đánh giá năng lượng; nhóm chốt đo mức xả pin trên máy 1 khi chạy và không chạy EdgeGuard.
  - Xây dựng `scripts/measure_battery_drain.py` đọc `root/wmi:BatteryStatus` (mWh, mW) mỗi 10 s, lưu nhiều lượt cho mỗi nhãn, so sánh theo 3 cách tính.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Chạy thử cho thấy hoạt động nền lấn át phần EdgeGuard tiêu thụ thêm, nên script lưu nhiều lượt, đo xen kẽ, giữ máy thức bằng `SetThreadExecutionState`, dừng nếu cắm sạc hoặc pin dưới 25%.
  - Đo 4 lượt 44 phút xen kẽ (22:21 ngày 02/12 tới 01:21 ngày 03/12, rút sạc, máy rảnh): trung bình công suất xả bị kéo bởi các đỉnh nền, nên báo cáo cả trung vị và mức tụt dung lượng, kèm số cặp lượt.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/scripts/measure_battery_drain.py`, `draft/edgeguard-app/tests/test_battery_drain.py` (6 tests), `draft/edgeguard-app/reports/phase07_battery_drain.json`.
  - Đồng bộ `README.md`, `draft/edgeguard-app/README.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-07-empirical-benchmarking-ablation.md`, `phase-08-automated-testing-and-verification.md`, `plans/20261201-cam-report-and-slides/plan.md`, `docs/progress-log.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Máy rảnh xả khoảng 8,3 W; EdgeGuard tốn thêm 94 mW (1,2%, trung vị), 207 mW (2,4%, theo dung lượng) hoặc 388 mW (4,7%, trung bình); lượt có EdgeGuard xả nhiều hơn ở 2/2 cặp lượt theo cả 3 cách.
  - `verify_final.py` 7/7 tầng (256 passed, 2 skipped, 1 xfailed trên 259 mục); `verify_progress_log.py` đạt; `--recompute` khớp số tính tay.

### 🟢 Ngày 02/12/2026: PR #44 - Preserve Explicit Network Interface Flag and Extend Block Button Hold Window
* **Mã PR & Issue:** PR #44 (nhánh `fix/cli-interface-and-block-button`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Sửa lỗi thực địa macOS (`--interface` & nút `Block IP Now` trên Popup GUI)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Trong quá trình kiểm thử quét `nmap` thực tế qua Wi-Fi (`en0`) từ Windows 11 sang MacBook Pro Apple M1 Pro, phát hiện 2 lỗi cản trở vận hành:
    1. `draft/edgeguard-app/main.py` gán `default="en0"` cho `--interface` và kiểm tra `if args.interface != "en0"`, khiến người dùng truyền tường minh `--interface en0` bị bỏ qua và rơi về `en7` trong `settings.json`.
    2. `draft/edgeguard-app/src/ui/gui/popup_window.py` ẩn `threat_card` và nút `Block IP Now` ngay lập tức khi `TrayApp` chuyển từ `ALERT` về `MONITORING`/`SECURE` sau 3.0 giây, khiến người dùng không kịp bấm nút chặn IP kẻ tấn công.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Sửa `--interface` sang `default=None` và kiểm tra `args.interface is not None` trong `main.py`.
  - Bổ sung cửa sổ giữ hiển thị cảnh báo `30.0` giây (`_last_alert_ts`) trong `PopupWindow.update_security_state` để giữ `threat_card` và nút `Block IP Now` khả dụng trong 30 giây sau khi phát hiện `ALERT`.
  - Sửa `PopupWindow._on_block_clicked` dùng Qt `Signal(str, bool)` (`sig_block_finished`) thay cho `QTimer.singleShot` trong `threading.Thread` nền, khắc phục dứt điểm lỗi nút `Blocking...` bị treo vô hạn khi chạy `--live-firewall`.
  - Bổ sung `FirewallHistory` (`src/ui/firewall_history.py`) và tab **IP Đã Chặn (`BlockedIpsView`)** trong `SettingsWindow` hiển thị danh sách IP, thiết bị/hostname, thời điểm chặn, lý do/cổng, trạng thái và nút `Gỡ Chặn` / `Gỡ Chặn Tất Cả`.
  - Sửa `ThreatBanner` (`src/ui/gui/popup_cards.py`) sang `QVBoxLayout` xếp dọc 2 tầng để không cắt chữ IP và nút `IP Isolated (Blocked)`; xử lý `SIGINT`/`SIGTERM` trong `run_gui_app` (`main.py`) để `Ctrl+C` thoát GUI sạch với mã 0.
  - Bổ sung 4 unit tests mới (`test_popup_keeps_block_button_visible_within_hold_window`, `test_popup_live_block_thread_updates_ui_without_hanging`, `test_blocked_ips_view_history_and_unblock`, `test_gui_exits_cleanly_on_sigint`) trong `tests/test_gui_app.py` và cập nhật `test_cli_argument_parsing` trong `tests/test_tray_app.py`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/main.py`, `draft/edgeguard-app/src/ui/firewall_history.py`, `draft/edgeguard-app/src/ui/firewall_blocker.py`, `draft/edgeguard-app/src/ui/gui/popup_window.py`, `draft/edgeguard-app/src/ui/gui/popup_cards.py`, `draft/edgeguard-app/src/ui/gui/blocked_ips_view.py`, `draft/edgeguard-app/src/ui/gui/settings_window.py`, `draft/edgeguard-app/src/ui/gui/app_controller.py`, `draft/edgeguard-app/src/ui/gui/i18n.py`, `draft/edgeguard-app/tests/test_gui_app.py`, `draft/edgeguard-app/tests/test_tray_app.py`, `docs/progress-log.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `pytest` (267 passed, 2 skipped, 1 xfailed; 13/13 tests trong `test_gui_app.py` pass); `verify_final.py` 7/7 tầng PASSED.

### 🟢 Ngày 02/12/2026: PR #45 - Fill Progress Log Gaps for PR 34 and PR 35 and Remove Unsourced CPU Figure
* **Mã PR & Issue:** PR #45 (nhánh `docs/cam-progress-log-gaps`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Đồng bộ tài liệu (nhật ký tiến độ, Phase 07, báo cáo tuần 6)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Rà chéo tài liệu ngày 02/12/2026 cho thấy PR #34 và PR #35 chưa có mục trong nhật ký, và số CPU "đo lại 2,29%" ở báo cáo tuần 6 và kế hoạch Phase 07 không có tệp nguồn.
  - Ghi kết quả test RSS trên Linux CI vào tiêu chí RAM của Phase 07 và sửa mốc sprint của Phase 07, Phase 08 theo Tuần 7 trong kế hoạch thực hiện đã nộp.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Thêm mục nhật ký PR #34, PR #35 từ mô tả PR, commit và comment trên GitHub; mục PR #35 ghi PR được hợp nhất sau khoảng 22 phút chưa có review và commit `b8e8845` đổi cách đo RSS mà mô tả PR chưa nhắc.
  - Bỏ "đo lại 2,29%" (mọi bản `phase07_live_cpu.json` chỉ ghi 1,25% hoặc 2,35%), sinh lại `.docx` tuần 6; ghi test `test_int8_native_rss_delta_under_budget` vượt 10 MB ở 2/59 lần chạy CI Linux, giữ ngưỡng 10 MB; sprint Phase 07, 08 sửa thành 02/12 - 08/12.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `docs/progress-log.md`, `docs/academic/3.6-bao-cao-tuan-6.md`, `docs/weekly-reports/3.6-bao-cao-tuan-6.docx`, `plans/edgeguard-nids-full-submit/phase-07-empirical-benchmarking-ablation.md`, `phase-08-automated-testing-and-verification.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `verify_final.py` 7/7 tầng (250 passed, 2 skipped, 1 xfailed); `verify_progress_log.py` đạt; Doc Scout tầng tĩnh không cảnh báo; gộp với nhánh PR #43 không xung đột.

### 🟢 Ngày 01/12/2026: PR #43 - Draft the Final Report in Markdown With Figures From Measured Data
* **Mã PR & Issue:** PR #43 (nhánh `docs/phase-09-cam-final-report`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Biên soạn Báo cáo Đồ án Cuối kỳ dạng Markdown (Phase 09 - Bùi Thị Mỷ Cẩm)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thiện bản nháp đầy đủ báo cáo đồ án CE340 dạng Markdown (`docs/academic/4-bao-cao-do-an.md`, 5 chương, khoảng 9,600 chữ) theo khung của `docs/templates/4_mau_bao_cao_do_an.docx` để nhóm rà soát nội dung trước khi biên dịch sang Word (`.docx`).
  - Xây dựng hai script sinh hình minh họa tự động từ dữ liệu đo đạc JSON thực tế: `scripts/make_report_diagrams.py` (3 sơ đồ Graphviz: kiến trúc, đường đi gói tin phần cứng, lưu đồ phân loại luồng) và `scripts/make_report_figures.py` (4 biểu đồ 300 DPI: ngân sách tài nguyên nhúng, xác suất PortScan theo RTT, cảnh báo nhầm trước/sau sửa lỗi, kích thước và độ trễ lượng tử hóa).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Soạn thảo cấu trúc 5 chương & Hình minh họa): Sinh 7 hình PNG (`report_*.png`) bằng Graphviz/Matplotlib, chuẩn hóa cú pháp `[[Hình n.k: chú thích | đường dẫn]]` phục vụ script sinh Word và tránh lỗi liên kết Markdown.
  - Vòng 2 (Đối soát số liệu thực nghiệm & Quy chuẩn nhật ký): Rà soát các claim đối chiếu số liệu trong báo cáo (`88af111`); bổ sung entry PR #43 bất biến vào `docs/progress-log.md`, cập nhật `scripts/verify_progress_log.py` (`FIRST_OPEN_PR = 31`, `PR_SAME_DAY_RANK`), đồng bộ `README.md` (<= 200 dòng), tái tạo 4 biểu đồ từ JSON bằng `make_report_figures.py` và đồng bộ số test (253 mục: 250 đạt, 2 bỏ qua, 1 xfail).
  - Vòng 3 (Kiểm toán 4 giai đoạn & Gia cố lập luận phản biện): Đối chiếu 100% số liệu với `reports/*.json`, điền thông số phần cứng thật của Máy 2 (MacBook Pro Apple M1 Pro, 16 GB RAM, Wi-Fi 6, macOS 26.4.1) vào Bảng 3.2, nâng cấp Mục 1.1 & 1.3 (thêm Bảng 1.1 so sánh giải pháp và bối cảnh rà quét bằng tác tử AI), và gia cố 3 lập luận phản biện ở Chương 3, 4, 5 (Human-in-the-Loop tránh self-DoS, tách bạch 6,5 MB lõi AI vs 86,3 MB lớp vỏ Python/PySide6, giới hạn RTT >= 6 ms chỉ ảnh hưởng cổng đóng). Vòng 5 sửa lại ba lập luận này theo mã nguồn và số đo: không có bước xác nhận khi bật tự động chặn, 86,3 MB đo ở chế độ dòng lệnh không nạp PySide6, ở RTT lớn máy có 1 - 2 cổng mở cũng không bật cảnh báo.
  - Vòng 4 (Kiểm thử thực địa `nmap` qua Wi-Fi trên macOS): Bổ sung bằng chứng thực nghiệm quét `nmap` thật từ Windows 11 (`192.168.1.132`) sang MacBook Pro (`192.168.1.164`, `en0`, chế độ `int8`) vào Mục 4.3.4 (Hình 4.9, Hình 4.10) và cập nhật Bảng 5.1 sang trạng thái `Đạt` (147 luồng `PortScan`, 10 cảnh báo `ALERT`, 24/24 cổng, độ tin cậy `0,785 - 0,902`). Vòng 5 sửa số luồng thành 137 (10 bản ghi cổng nguồn 0 là dòng giao diện tạo từ cảnh báo) và tạm gỡ hai ảnh chụp chờ xác nhận.
  - Vòng 5 (Đối chiếu lại với mã nguồn và dữ liệu thô, Bùi Thị Mỷ Cẩm): khôi phục 4 biểu đồ bị sinh lại khi thiếu số liệu trước khi sửa (Hình 4.7 mất cột trước khi sửa), lưu `reports/flow_classification_e2e_before_fix.json` và để `make_report_figures.py` bắt buộc có tệp này; sửa mô tả chặn IP theo đúng mã nguồn (`auto_block` chặn ngay khi cảnh báo, chống tự cô lập mạng bằng danh sách IP được bảo vệ của `FirewallBlocker`, không có bước xác nhận); sửa số luồng quét thật từ 147 thành 137 (10 bản ghi cổng nguồn 0 là dòng giao diện tạo từ 10 cảnh báo) và bỏ nhận định về RTT vì tệp không lưu RTT; tạm chưa đưa hai ảnh chụp macOS vào báo cáo; bổ sung `scripts/scan_open_ports_rtt.py` cho thấy ở RTT 10 và 20 ms máy có 1 hoặc 2 cổng mở không cảnh báo (0/10); sửa thông số bộ nhớ đệm M1 Pro theo [13], nguồn gốc 86,3 MB RSS (chế độ dòng lệnh, không nạp PySide6), giả thuyết cờ SYN và seed bỏ sót; đồng bộ phần kế hoạch còn thiếu sau PR #41 (`phase-09`, `phase-10`, `phase-03`, `plan.md`, `docs/academic/README.md`, Gantt, mục 8 của kế hoạch báo cáo và slide).
  - Vòng 6 (Chốt các mục còn mở của kế hoạch PR #41, Bùi Thị Mỷ Cẩm): nhóm chốt đo thêm mức xả pin (script ở PR riêng, kết quả đưa vào mục 4.3.5), demo bằng video với chế độ mô phỏng dự phòng, bìa ghi "CỬ NHÂN NGÀNH KỸ THUẬT MÁY TÍNH"; bỏ số CPU "đo lại 2,29%" vì không có tệp nguồn (mọi bản `phase07_live_cpu.json` chỉ ghi 1,25% hoặc 2,35%); ghi RAM tăng thêm vượt 10 MB ở 2/59 lần chạy CI trên Linux (run `45943564450`, `46699091342`); Chương 1 bỏ các nhận định không có nguồn (con số RAM của Snort/Suricata/Zeek, VPN để lưu lượng LAN đi thẳng, tên sản phẩm AI) và dẫn [8] cho `nmap`. Rà chéo toàn bộ tài liệu: chốt lại thời lượng thuyết trình 10 phút báo cáo và 5 - 10 phút hỏi đáp theo quy chuẩn giảng viên buổi 3 và đề cương (mức 15 phút ghi trước đó không có nguồn), dàn ý còn khoảng 13 slide nội dung; Phase 09, 10 chuyển `in-progress`, Phase 11 bỏ đánh dấu `active` trên Gantt; sửa các chỗ còn ghi 20 trang (`plan.md`, `phase-11`, `submit/README.md`), số test ở `draft/edgeguard-app/README.md` (253 mục, 29 module), thông số máy 2 trong kế hoạch báo cáo và slide; đồng bộ mốc thời gian theo kế hoạch thực hiện đã nộp (Sprint 3 tới 01/12, Sprint 4 từ 02/12, nộp sản phẩm trước 08/12, báo cáo trên lớp 09/12 hoặc 16/12) ở `plans/plan.md`, `plan.md`, `phase-11`, kế hoạch học vụ `phase-03`, `phase-04`, `phase-05` và Gantt Phase 11; trạng thái báo cáo và slide trong kế hoạch học vụ chuyển `in-progress`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Bản nháp báo cáo đồ án: `docs/academic/4-bao-cao-do-an.md`.
  - Bằng chứng quét `nmap` thật qua Wi-Fi và video demo: `draft/edgeguard-app/reports/real_nmap_test_macos.json`, bộ 15 ảnh chụp thật 100% giao diện tiếng Anh `docs/screenshots/01_popup_network_secure.png`..`15_live_forensic_threats_only.png`, `docs/screenshots/README.md`, `demo/Link_video_demo.txt`.
  - Số liệu và script bổ sung: `draft/edgeguard-app/reports/flow_classification_e2e_before_fix.json`, `draft/edgeguard-app/scripts/scan_open_ports_rtt.py`, `draft/edgeguard-app/reports/scan_open_ports_rtt.json`.
  - Đồng bộ kế hoạch: `plans/20261201-cam-report-and-slides/plan.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-09-academic-report-documentation.md`, `phase-10-presentation-slides-and-demo.md`, `plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-03-final-thesis-report-uit.md`, `docs/academic/README.md`.
  - Script & Hình minh họa báo cáo: `draft/edgeguard-app/scripts/make_report_diagrams.py`, `draft/edgeguard-app/scripts/make_report_figures.py`, và 7 tệp PNG trong `draft/edgeguard-app/reports/figures/report_*.png`.
  - Đồng bộ quản trị dự án: `docs/progress-log.md`, `scripts/verify_progress_log.py`, `README.md`, `.gitignore`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Bộ kiểm định 7 tầng (`python3 verify_final.py`): **100% PASSED** (Layer 1 - Layer 7; `pytest draft/edgeguard-app/tests -rs -W error::ResourceWarning`: **267 passed, 2 skipped, 1 xfailed** trên 270 mục sau khi đồng bộ với nhánh chính gồm PR #44 và PR #46).
  - Kiểm định nhật ký tiến độ (`python3 scripts/verify_progress_log.py`): **PASSED** (reverse chronological order, 0 em-dash, 0 raw LaTeX).

### 🟢 Ngày 01/12/2026: PR #41 - Plan the Final Report and Slides Around Embedded Constraints
* **Mã PR & Issue:** PR #41 (nhánh `docs/cam-report-slides-plan`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Lập kế hoạch Báo cáo Đồ án & Slide Bảo vệ (Phase 09 & Phase 10 - Bùi Thị Mỷ Cẩm 50% phân hệ Edge AI)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thiết lập kế hoạch chi tiết viết báo cáo đồ án Word (`docs/CE340_Bao_cao_do_an.docx`, 30 - 70 trang, mục tiêu 40 - 45 trang) và bộ slide thuyết trình 15 phút (`docs/CE340_Slide_bao_cao.pptx`, ~20 slide 16:9) bám sát biểu mẫu giảng viên (`docs/templates/4_mau_bao_cao_do_an.docx`, `docs/templates/5_mau_slide_bao_cao.pptx`).
  - Xác lập luận điểm kỹ thuật xuyên suốt: laptop cá nhân chính là thiết bị biên thực thụ (card Wi-Fi là cảm biến, CPU là bộ xử lý suy luận, khay hệ thống và tường lửa là cơ cấu chấp hành) với ràng buộc chung sống tài nguyên người dùng.
  - Chuẩn hóa các số liệu thực nghiệm nhúng trung thực từ JSON (`draft/edgeguard-app/reports/`), bao gồm mô hình 13 đặc trưng, 7.602 tham số, 17,3 nghìn phép nhân cộng, trọng số 30,4 KB FP32 (`7.602 × 4` byte trọng số thô; tệp ONNX là 31,66 KB) và 7,9 KB INT8, cùng phân tích đồ thị ONNX động 33 nút so với 11 nút.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Khởi tạo & Sửa số liệu đồ thị INT8): Bổ sung kế hoạch tại `plans/20261201-cam-report-and-slides/plan.md` và hiệu chỉnh số nút đồ thị ONNX INT8 động thành 33 nút (so với 11 nút FP32) để giải thích chính xác độ trễ suy luận.
  - Vòng 2 (Chuẩn hóa đường dẫn & SSOT): Cập nhật chính xác đường dẫn `draft/edgeguard-app/reports/rtt_augmentation_experiment.json`, `draft/edgeguard-app/requirements-dev.txt`, bổ sung đường dẫn đầu ra `docs/CE340_Bao_cao_do_an.docx` khớp `build_submit_package.py`, làm rõ 30,4 KB FP32 trọng số thô so với 31,66 KB tệp ONNX, và đồng bộ `docs/progress-log.md`, `scripts/verify_progress_log.py`, `README.md`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Kế hoạch triển khai báo cáo và slide: `plans/20261201-cam-report-and-slides/plan.md`.
  - Đồng bộ nhật ký tiến độ & kiểm định: `docs/progress-log.md`, `scripts/verify_progress_log.py`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm định nhật ký tiến độ (`python3 scripts/verify_progress_log.py`): **PASSED** (xác minh thứ tự đảo ngược thời gian, 8 trường bắt buộc, 0 em-dash, 0 LaTeX `$`).
  - Bộ kiểm định 7 tầng (`python3 verify_final.py`): **100% PASSED** trên toàn bộ 7 tầng (**250 passed, 2 skipped, 1 xfailed** trên 253 mục).

### 🟢 Ngày 01/12/2026: PR #39 - Add Week 6 Progress Report
* **Mã PR & Issue:** PR #39 (nhánh `docs/cam-weekly-report-week-06`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Hệ thống Báo cáo Tiến độ Tuần Định kỳ (Phase 02 `edgeguard-nids-academic-reporting-and-drive-sync` - Tuần 6), hạn nộp 05/12/2026
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thiện Báo cáo Tiến độ Tuần 6 (25/11/2026 - 01/12/2026) dưới dạng Markdown SSOT (`docs/academic/3.6-bao-cao-tuan-6.md`) và bản Word nộp Google Drive (`docs/weekly-reports/3.6-bao-cao-tuan-6.docx`) sinh bằng `scripts/generate_weekly_docx.py`.
  - Tổng hợp kết quả tuần 6: kiểm thử luồng phân loại đầu cuối và sửa thời điểm phân loại luồng, đánh giá mở rộng kèm khoảng tin cậy Wilson 95%, notebook 05, rà soát báo cáo benchmark và đo CPU trên chính ứng dụng, thí nghiệm tăng cường RTT, hạ tầng video demo và bản thử nghiệm `v1.0.0-rc1`, kiểm định 7 tầng trên Windows.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Review của Đặng Chí Thanh, chuẩn hóa biểu mẫu): đổi ngày lập báo cáo từ `05/12/2026` (ngày trong tương lai) về `01/12/2026`, thống nhất nhãn `Tên đồ án:` giữa Markdown và Word (`scripts/weekly_docx_lib.py`, `scripts/generate_weekly_docx.py` vẫn nhận nhãn cũ `Tên đề tài:` của các tuần trước), đánh dấu hoàn thành Tuần 6 trong `phase-02-weekly-progress-reports.md`.
  - Vòng 2 (Số liệu khớp nhánh chính): báo cáo dẫn kết quả của PR #37, #38 và #40 nên PR được cập nhật sau khi ba PR này hợp nhất. Sửa trạng thái Phase 07 về đang thực hiện (tiêu chí CPU một lõi chưa đạt) thay vì đã nghiệm thu, số mục kiểm thử 253 (250 passed, 2 skipped, 1 xfailed), 36 test luồng phân loại, bổ sung mục 3.7 về thí nghiệm tăng cường RTT, phần việc review của Đặng Chí Thanh.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Báo cáo tuần 6: `docs/academic/3.6-bao-cao-tuan-6.md`, `docs/weekly-reports/3.6-bao-cao-tuan-6.docx`.
  - Hỗ trợ nhãn `Tên đồ án:` trong công cụ sinh báo cáo tuần: `scripts/weekly_docx_lib.py`, `scripts/generate_weekly_docx.py`.
  - Đồng bộ `docs/progress-log.md`, `plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-02-weekly-progress-reports.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/generate_weekly_docx.py 6`: `.docx` khớp `.md`; sinh lại báo cáo tuần 5 với nhãn cũ vẫn đạt.
  - Mọi số liệu trong báo cáo đối chiếu với `reports/*.json` trên nhánh; `verify_final.py` 7/7 tầng (250 passed, 2 skipped, 1 xfailed); `verify_progress_log.py` đạt.

### 🟢 Ngày 01/12/2026: PR #40 - Analyze RTT Augmentation Trade-off Without Changing the Deployed Model
* **Mã PR & Issue:** PR #40 (nhánh `feat/phase-07-cam-rtt-augmentation-experiment`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Thí nghiệm bổ sung đánh đổi tăng cường RTT cho Phase 07 (không thay đổi mô hình đang triển khai)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Thực hiện hướng 2 nhóm đã chọn cho giới hạn RTT: phân tích tăng cường dữ liệu theo RTT như thí nghiệm bổ sung trong báo cáo, giữ nguyên mô hình đang triển khai trong `models/`.
  - Xây dựng `scripts/rtt_augmentation_experiment.py`: nhân bản các luồng PortScan ngắn (≤ 4 gói) trong tập train với RTT ngẫu nhiên, tính lại tốc độ và khoảng cách gói theo thời lượng mới qua 3 cấu hình (gốc; nhẹ: 1 bản sao tới 15 ms; mạnh: 3 bản sao tới 40 ms) x 5 seed.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Huấn luyện lại FP32 hoàn toàn trong bộ nhớ, xuất `reports/rtt_augmentation_experiment.json`: bản gốc seed 42 khớp số đếm `phase07_extended_evaluation.json` (911 báo nhầm, 909 phát hiện đúng); tăng cường nhẹ đạt báo nhầm trung bình 1.24% (gốc 1.11%), 4/5 seed phát hiện dò cổng đóng tới 30 ms; tăng cường mạnh đẩy báo nhầm lên 1.77%.
  - Review của Đặng Chí Thanh: PR thiếu mục nhật ký, số test trong `README.md` và `plans/` chưa khớp, nhánh xếp chồng trên PR #37. Sau khi PR #37 và PR #38 hợp nhất, nhánh được dựng lại trên `main`: chỉ giữ 3 tệp của thí nghiệm, đồng bộ nhật ký, `README.md`, kế hoạch Phase 07 và Phase 08 theo số test sau PR #38.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/scripts/rtt_augmentation_experiment.py`, `draft/edgeguard-app/reports/rtt_augmentation_experiment.json`, `draft/edgeguard-app/tests/test_rtt_augmentation_experiment.py` (4 tests).
  - Cập nhật đồng bộ `docs/progress-log.md`, `README.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-07-empirical-benchmarking-ablation.md`, `phase-08-automated-testing-and-verification.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Chạy lại `scripts/rtt_augmentation_experiment.py` cho JSON trùng khớp tệp đã lưu.
  - `pytest`: 250 passed, 2 skipped, 1 xfailed trên 253 mục (4 test mới của `test_rtt_augmentation_experiment.py` đạt); `verify_final.py` 7/7 tầng; `verify_progress_log.py` đạt.

### 🟢 Ngày 01/12/2026: PR #38 - Classify Flows at Connection End and Ignore Outbound Traffic for Alerts
* **Mã PR & Issue:** PR #38 (nhánh `fix/phase-06-cam-end-of-flow-classification`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3-4 / Gia cố Phân loại Luồng Kết thúc & Đo lại Live CPU (Phase 06 & Phase 07 - Bùi Thị Mỷ Cẩm 50% phân hệ Edge AI)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Khắc phục lỗi cảnh báo nhầm khi phân loại luồng mạng giữa chừng ở PR trước: chuyển sang phân loại một lần khi luồng đóng kết nối (`FIN` hoặc `RST`) hoặc hết hạn timeout, và chỉ ghi nhận mối đe dọa cho luồng do máy khác khởi tạo (bỏ qua lưu lượng outbound cho cảnh báo).
  - Cập nhật `src/capture/packet_utils.py` (`local_ip_addresses()`, `SIMULATED_HOST_IP`) và bộ mô phỏng TCP gửi cờ `FIN` kèm cổng nguồn mới thay vì lặp 5-tuple cũ.
  - Đo lại Live CPU thực tế trên ứng dụng (`scripts/measure_live_cpu.py`) sau khi toàn bộ luồng mô phỏng thực sự được phân loại.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Phân loại Luồng & Lọc Outbound): Thêm cờ `closed` vào `FlowRecord` và `FlowExtractor.add_packet()`, cập nhật `TrayApp` đánh giá luồng khi đóng/hết hạn, bổ sung `protected_ips` và gắn nhãn `outbound`.
  - Vòng 2 (Sửa Phân tích Cờ Chuỗi & Đồng bộ Trạng thái Phase 07): Sửa lỗi `_has_str_flag()` trong `flow_extractor.py` để chuỗi `"URG"` không khớp nhầm `"R"` (FIN/RST), bổ sung regression test cho `"URG"`, `"FIN"`, `"RST"`; đồng bộ trạng thái Phase 07 thành `in-progress` do Live CPU đo lại 2.35% một lõi chưa đạt ngưỡng < 1.5% SLA.
  - Vòng 3 (Xử lý Hiển thị Outbound ở Forensic UI - Phương án 1A): Bổ sung `resolve_forensic_verdict()` trong `src/ui/gui/i18n.py` và áp dụng cho `forensic_view.py`, `forensic_window.py` để luồng `outbound` gắn nhãn `PORTSCAN` hiển thị dạng `NGOẠI LỆ (Outbound)` màu trung tính và không lọt vào bộ lọc đe dọa; bổ sung test trong `tests/test_ui_enhancements.py`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Mã nguồn: `draft/edgeguard-app/src/features/flow_record.py`, `src/features/flow_extractor.py`, `src/ui/tray_app.py`, `src/capture/packet_utils.py`, `src/ui/gui/i18n.py`, `src/ui/gui/forensic_view.py`, `src/ui/gui/forensic_window.py`.
  - Báo cáo & Kiểm thử: `draft/edgeguard-app/reports/flow_classification_e2e.json`, `reports/phase07_live_cpu.json`, `tests/test_flow_classification_e2e.py`, `tests/test_ui_enhancements.py`.
  - Tài liệu SSOT: `README.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-07-empirical-benchmarking-ablation.md`, `docs/progress-log.md`, `scripts/verify_progress_log.py`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Bộ kiểm thử `pytest`: **246 passed, 2 skipped, 1 xfailed** (249 mục; giới hạn RTT ở 10 ms), 0 `ResourceWarning`; 0/35 cấu hình lưu lượng bình thường cảnh báo nhầm (`reports/flow_classification_e2e.json`).
  - Đo Live CPU (`reports/phase07_live_cpu.json`): 2.35% một lõi (FAILED < 1.5% single-core SLA), 0.20% toàn máy, ~38 luồng/s.
  - Kiểm định 7 tầng (`python3 verify_final.py`) và `python3 scripts/verify_progress_log.py`: PASSED.

---

### 🟢 Ngày 01/12/2026: PR #42 - Add Executed Notebooks for Feature Selection and 1D-CNN Training
* **Mã PR & Issue:** PR #42 (nhánh `feat/phase-02-03-executed-notebooks`, commit `9017386`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 2 / Bổ sung cặp Jupyter Notebook thực thi cho Phase 02 và Phase 03
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thiện hai notebook 02 và 03 vốn đã được liệt kê trong `draft/edgeguard-app/notebooks/README.md` từ PR #1 nhưng trước đó chỉ thực thi qua script (`scripts/run_feature_ablation.py`, `scripts/train_baseline_fp32.py`).
  - Trình bày lại và kiểm chứng kết quả Phase 02, Phase 03 bằng chính hàm của script, xuất biểu đồ báo cáo mà không ghi đè mô hình hay tệp kết quả cũ.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Notebook 02 (`02_feature_selection_ablation_80_vs_15.ipynb`, 8/8 nhận định tự kiểm đạt): tính lại 4 cấu hình 15 chiều từ `data/processed/features_15_dim.csv` khớp bảng Phase 02, bổ sung bảng chi phí phần cứng (`512n + 946` tham số, `1328n + 64` phép nhân cộng) và sửa diễn đạt độ lệch chuẩn của MLP.
  - Notebook 03 (`03_model_training_1dcnn.ipynb`, 7/7 nhận định tự kiểm đạt): huấn luyện lại trong bộ nhớ (lệch xác suất tối đa `4.8e-07` so với `edgeguard_fp32.onnx`), bổ sung bảng từng lớp (7,602 tham số, 17,328 phép nhân cộng) và ma trận nhầm lẫn holdout tại argmax (98.50%) và ngưỡng 0.70 (98.75%).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `draft/edgeguard-app/notebooks/02_feature_selection_ablation_80_vs_15.ipynb`, `03_model_training_1dcnn.ipynb`, `draft/edgeguard-app/notebooks/README.md`, `.gitignore`.
  - Biểu đồ báo cáo: `reports/figures/phase02_ablation_f1.png`, `phase02_input_dim_cost.png`, `phase03_training_and_confusion.png`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `verify_final.py` (Windows 11, Python 3.12, `PYTHONUTF8=1`): 7/7 tầng, 206 passed, 2 skipped; `scripts/doc_scout.py` đạt.
  - Cả hai notebook đã chạy lại từ đầu với toàn bộ ô tự kiểm đạt; không có tệp lớn hơn 50MB.

### 🟢 Ngày 01/12/2026: PR #37 - Ground Benchmark Report in Measurements and Close Phases 07 and 08
* **Mã PR & Issue:** PR #37 (nhánh `fix/phase-07-cam-benchmark-report-closure`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Ký duyệt báo cáo benchmark (Phase 07), ký duyệt test suite (Phase 08), kiểm thử luồng phân loại đầu cuối (kế hoạch Tuần 6)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067)
* **Khởi đầu & Động lực (Initial Scope):**
  - Đối chiếu từng số của `reports/empirical_benchmark_report.md` với các file JSON trước khi ký duyệt mục cuối của Phase 07.
  - Kiểm thử luồng phân loại từ đầu đến cuối qua `TrayApp` thật để kiểm chứng điểm khác kế hoạch về thời điểm phân loại luồng.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Bỏ dòng RSS "~95 - 105 MB" viết cứng, sửa nhãn tiêu chí độ trễ về < 2.0 ms, sửa dấu chênh lệch RAM, ghi rõ 50.69% là của tệp ONNX; mẫu CPU "nền" 0.00% chỉ đo tiến trình đang ngủ nên đo lại trên chính ứng dụng bằng `scripts/measure_live_cpu.py`.
  - Sửa `verify_final.py` đọc output bước con bằng UTF-8 (tầng 5 crash trên Windows).
  - Kiểm thử luồng phân loại phát hiện hai lỗi (cảnh báo nhầm do phân loại giữa chừng, giới hạn RTT của mô hình), ghi thành `xfail(strict=True)` để theo dõi xử lý ở PR kế tiếp.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `src/engine/benchmark_reporter.py`, `scripts/measure_live_cpu.py`, `reports/phase07_live_cpu.json`, `reports/empirical_benchmark_report.md`, `verify_final.py`.
  - `scripts/flow_replay_lib.py`, `scripts/evaluate_flow_classification.py`, `reports/flow_classification_e2e.json`, `tests/test_phase07_live_cpu.py`, `tests/test_flow_classification_e2e.py`.
  - Phase 07 và Phase 08 `passed`, `README.md`, `plans/edgeguard-nids-full-submit/`, mục nhật ký PR #37 và PR #42.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `pytest -W error::ResourceWarning`: 225 passed, 2 skipped, 2 xfailed trên 229 mục; `verify_final.py` 7/7 tầng với `PYTHONIOENCODING=utf-8`.
  - Thử đột biến cho báo cáo và chính sách đánh giá luồng: tất cả bị test bắt.

### 🟢 Ngày 28/11/2026: PR #36 - Evaluate Models on Extended CIC Set with Wilson Intervals and Simple Baselines
* **Mã PR & Issue:** PR #36 (nhánh `feat/phase-07-cam-extended-evaluation`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phân hệ Nghiên cứu Thực nghiệm Mở rộng & Báo cáo Đối soát Khoa học (Phase 07 - Bùi Thị Mỷ Cẩm 50% phân hệ Edge AI)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thành phần việc Edge AI của Phase 07 (mục B trong `phase-07-empirical-benchmarking-ablation.md`): đánh giá mô hình 1D-CNN FP32 và INT8 trên tập kiểm thử mở rộng gồm 108,611 luồng CIC-IDS2017 chưa dùng (107,689 BENIGN, 922 PortScan) kèm khoảng tin cậy Wilson 95%.
  - Khắc phục triệt để điểm lệch dữ liệu lịch sử trong kế hoạch: Hai mốc so sánh ban đầu (Cây quyết định sâu 3 96.15% và Ngưỡng `fwd_pkt_len_mean` 91.6%) được tính trên toàn bộ 2,000 mẫu (5-fold CV và accuracy toàn tập), không cùng tập đánh giá với 98.50% của 1D-CNN (400 mẫu holdout). PR này tái lập việc huấn luyện hai mốc đối sánh CHỈ trên 1,600 mẫu train (cùng seed 42 và phân tầng 80/20), giúp việc so sánh trên 400 mẫu holdout và 108,611 luồng mở rộng hoàn toàn khách quan, không rò rỉ dữ liệu.
  - Xây dựng module tính toán chỉ số thống kê `scripts/phase07_metrics.py`: Hiện thực khoảng tin cậy Wilson cho tỷ lệ nhị thức k/n (accuracy, recall, precision, false positive rate) và kiểm định McNemar chính xác hai phía kèm log10 p-value qua logsumexp chống tràn số float dưới 0.0.
  - Xây dựng script đánh giá mở rộng `scripts/evaluate_extended.py`: Chạy suy luận batch 1 đối chứng FP32, INT8 và 2 mốc so sánh theo 2 luật quyết định (argmax P > 0.5 và ngưỡng triển khai 0.70 của `InferenceEngine` đang tích hợp trong `TrayApp`). Xuất dữ liệu JSON RFC 8259 tại `reports/phase07_extended_evaluation.json`.
  - Tích hợp Mục 6 vào `src/engine/benchmark_reporter.py` và `reports/empirical_benchmark_report.md`: Hàm `render_extended_section()` tự động chèn Mục 6 khi có tệp JSON mở rộng, bảo đảm khi chạy lại `measure_latency.py` không làm mất dữ liệu.
  - Xây dựng và thực thi Jupyter Notebook `notebooks/05_latency_memory_benchmark.ipynb`: Đo đạc độ trễ xen kẽ 5 đợt x 2,000 lượt, kiểm chứng mức phình Dynamic RSS delta < 10 MB, xuất biểu đồ chất lượng cao 300 DPI tại `reports/figures/`, tích hợp ô tự kiểm 10 mệnh đề thực nghiệm và phần nhận xét khoa học trung thực.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Khảo Sát & Khắc Phục Data Leakage): Nhận diện sự không tương đương giữa các tập dữ liệu mốc so sánh cũ; thiết lập class `ThresholdBaseline` và `fit_baselines()` học nghiêm ngặt trên 1,600 mẫu train.
  - Vòng 2 (Toán Học & Độ Ổn Định Số Thực): Kiểm chứng `wilson_ci()` và `mcnemar_exact()` đối chiếu 1-1 với SciPy `stats.binomtest()`. Áp dụng `logsumexp` trên log xác suất nhị thức giúp McNemar bảo toàn giá trị chính xác (`log10 p = -424`) thay vì bị làm tròn về 0.0 khi độ lệch mẫu quá lớn.
  - Vòng 3 (Đánh Giá Ngưỡng Triển Khai Thực Tế): So sánh giữa luật argmax và ngưỡng triển khai 0.70 của hệ thống TrayApp; phát hiện và ghi nhận trung thực hiện tượng INT8 bỏ sót 20/922 luồng PortScan so với 13 của FP32 (McNemar p = 0.268, chưa có ý nghĩa thống kê ở mức 5%).
  - Vòng 4 (Trực Quan Hóa & Phân Tích Độ Trễ Trong Notebook 05): Đo đạc độ trễ 5 đợt xen kẽ xác nhận INT8 chậm hơn FP32 khoảng 1.7 lần ở trung vị do chi phí lượng tử hóa kích hoạt lúc chạy; Dynamic RSS delta giữ mức ~5.6 - 6.0 MB; ghi nhận các lượt trễ đơn lẻ có thể chạm 2.55 ms do OS scheduler; thừa nhận hạn chế dữ liệu mở rộng lấy từ cùng tệp capture CIC-IDS2017.
  - Vòng 5 (Kiểm Thử Hồi Quy & Kiểm Định Chống Đột Biến): Xây dựng 23 unit tests trong `tests/test_phase07_evaluation.py` và 1 test trong `tests/test_benchmark_reporter.py`. Thử nghiệm 15 kiểu đột biến giả lập (sai hệ số z, sai mẫu số precision, dòng INT8 trỏ nhầm FP32...) và chứng minh 100% đột biến bị bắt bởi test suite.
  - Vòng 6 (Phản Biện Đối Kháng & Đồng Bộ Hóa Tiến Độ SSOT): Đặng Chí Thanh phản biện độc lập `--hard`, phát hiện thiếu sót chưa ghi nhật ký tiến độ; tiến hành bổ sung toàn diện entry PR #36 vào `docs/progress-log.md` và mở rộng `PERMISSIBLE_AUDIT_PRS` trong `scripts/verify_progress_log.py`, bảo đảm chuẩn mực SSOT tuyệt đối.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Các tệp bàn giao thuộc phạm vi PR #36:
  - Script đánh giá & công thức thống kê: `draft/edgeguard-app/scripts/phase07_metrics.py`, `draft/edgeguard-app/scripts/evaluate_extended.py`.
  - Cập nhật module báo cáo: `draft/edgeguard-app/src/engine/benchmark_reporter.py` (thêm `render_extended_section`, hằng số `EXTENDED_HEADING` và tự động nối Mục 6).
  - Báo cáo kết quả & JSON RFC 8259: `draft/edgeguard-app/reports/phase07_extended_evaluation.json`, `draft/edgeguard-app/reports/phase07_latency_memory.json`, `draft/edgeguard-app/reports/empirical_benchmark_report.md` (Mục 6).
  - Jupyter Notebook & Biểu đồ 300 DPI: `draft/edgeguard-app/notebooks/05_latency_memory_benchmark.ipynb`, `draft/edgeguard-app/notebooks/README.md`, `draft/edgeguard-app/reports/figures/phase07_latency_distribution.png`, `draft/edgeguard-app/reports/figures/phase07_extended_accuracy_ci.png`, `.gitignore`.
  - Bộ kiểm thử tự động mở rộng: `draft/edgeguard-app/tests/test_phase07_evaluation.py` (23 tests), `draft/edgeguard-app/tests/test_benchmark_reporter.py` (1 test mục 6), `draft/edgeguard-app/requirements-dev.txt` (thêm `scipy`).
  - Đồng bộ kế hoạch học thuật & SSOT: `README.md`, `plans/edgeguard-nids-full-submit/plan.md`, `phase-07-empirical-benchmarking-ablation.md`, `phase-08-automated-testing-and-verification.md`, `docs/progress-log.md`, `scripts/verify_progress_log.py`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Toàn bộ test suite (`python3 -m pytest draft/edgeguard-app/tests` trên Python 3.12): **206 passed, 2 skipped** trên 208 mục kiểm thử trong 32.47s (0 `ResourceWarning`, exit code 0; 2 tests skipped do thiếu CSV thô trong `tmp/`).
  - Kiểm thử chuyên biệt Phase 07 (`tests/test_phase07_evaluation.py`): **22 passed, 1 skipped** (100% tests độc lập pass).
  - Bộ kiểm định 7 tầng (`python3 verify_final.py`): **100% PASSED** trên toàn bộ 7 tầng (Layer 1 - Layer 7; kiểm toán 123 liên kết Markdown hợp lệ, đóng gói ZIP an toàn).
  - Kiểm định nhật ký tiến độ (`python3 scripts/verify_progress_log.py`): **PASSED** (33 PRs verified in reverse chronological order).

---

### 🟢 Ngày 28/11/2026: PR #34 - Add Week 5 Progress Report
* **Mã PR & Issue:** PR #34 (nhánh `docs/cam-weekly-report-week-05`), không có Issue liên kết; hợp nhất ngày 28/11/2026
* **Thuộc Sprint & Phase:** Sprint 3 / Báo cáo tiến độ Tuần 5 (Phase 02 `edgeguard-nids-academic-reporting-and-drive-sync`), hạn nộp 28/11/2026
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Báo cáo tiến độ Tuần 5 (18/11/2026 - 24/11/2026) dạng Markdown (`docs/academic/3.5-bao-cao-tuan-5.md`) và bản Word sinh từ biểu mẫu giảng viên (`docs/weekly-reports/3.5-bao-cao-tuan-5.docx`): lượng tử hóa INT8, đánh giá suy giảm độ chính xác, phần tích hợp ứng dụng làm sớm, số đo chịu tải sơ bộ.
  - Ghi hai điểm khác kế hoạch: tỷ lệ nén trọng số đo được 3,86 lần (thấp hơn mốc 3,9 lần), engine phân loại ngay khi luồng đủ 2 gói thay vì khi luồng kết thúc (sửa sau ở PR #38).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Review của Đặng Chí Thanh (27/11/2026): đề nghị dùng số benchmark 1.000 lần lặp của PR #33 thay cho 100 lần của PR #30, cập nhật kết quả kiểm định thành 184 test và 7/7 tầng, biên dịch lại bản `.docx`.
  - Commit `f9d84ca`: bổ sung số đo 1.000 lần (ghi rõ đo ngày 25/11/2026), giữ số 100 lần vì là kết quả trong kỳ 18/11 - 24/11; giữ kết quả kiểm định tại mốc cuối tuần 5 (156 test: 154 passed, 2 failed trên Windows) kèm ghi chú PR #35. Khi chạy lại tại commit `4d6ec1d` trên Windows, kết quả khác nhận xét (182 passed, 2 skipped khi có PySide6) và `verify_final.py` lỗi giải mã cp1252 ở tầng 5 (sửa ở PR #37). Commit `63be7d8` đổi nhãn phần cập nhật sau kỳ.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `docs/academic/3.5-bao-cao-tuan-5.md`, `docs/weekly-reports/3.5-bao-cao-tuan-5.docx`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Theo mô tả PR: chạy lại lượng tử hóa trên mã nguồn cuối tuần 5 cho tệp ONNX trùng từng byte; `pytest` trên nhánh 182 passed, 2 failed (2 test chỉ chạy trên Unix); `verify_final.py` 6/7 tầng (tầng 5 không đạt vì 2 test trên); `verify_progress_log.py` đạt.
  - Mục nhật ký này bổ sung ngày 02/12/2026 vì trước đó PR #34 chưa có mục trong nhật ký.

### 🟢 Ngày 27/11/2026: PR #35 - Sync SSOT Markdown Documentation and Fix Windows Test Portability
* **Mã PR & Issue:** PR #35 (nhánh `fix/sync-ssot-and-windows-tests`), không có Issue liên kết; hợp nhất ngày 27/11/2026
* **Thuộc Sprint & Phase:** Sprint 3 / Đồng bộ tài liệu sau PR #33 và tương thích Windows cho bộ kiểm thử (Phase 08)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Gemini PR Code Reviewer (PR được tác giả hợp nhất sau khoảng 22 phút, chưa có review của thành viên còn lại)
* **Khởi đầu & Động lực (Initial Scope):**
  - Đồng bộ `README.md` và `docs/progress-log.md` sau khi PR #33 hợp nhất (trạng thái PR #33, số PR đã merge, làm rõ PR #30 đo sơ bộ 100 lần và PR #33 đo 1.000 lần).
  - Đánh dấu bỏ qua trên Windows 2 test chỉ chạy được trên Unix: `test_setup_macos_bpf_perms_script_syntax_and_safety` (cần `bash`) và `test_sudo_user_resolution` (cần module `pwd`).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Commit `4896e3c`: đồng bộ tài liệu và thêm `skipif` cho 2 test trên. CI tại commit này có test `test_int8_native_rss_delta_under_budget` vượt ngưỡng (10,68 MB, run `45943564450`).
  - Commit `b8e8845`: đổi `measure_ort_native_rss_delta_mb` trong `tests/inference_helpers.py` từ đo với batch 1, 4, 16, 64 sang chỉ batch 1 để giảm dao động RSS trên CI; mô tả PR chưa nhắc thay đổi này (Bùi Thị Mỷ Cẩm ghi nhận trong review PR #34). Test vẫn vượt ngưỡng một lần nữa ngày 01/12/2026 (10,55 MB, run `46699091342`).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - `README.md`, `docs/progress-log.md`, `draft/edgeguard-app/tests/inference_helpers.py`, `draft/edgeguard-app/tests/test_network_resilience.py`, `draft/edgeguard-app/tests/test_settings_manager.py`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Theo mô tả PR: `pytest` 131 passed, 14 skipped; `verify_progress_log.py` đạt (32 PR); `verify_final.py` 7/7 tầng.
  - Mục nhật ký này bổ sung ngày 02/12/2026 vì trước đó PR #35 chưa có mục trong nhật ký.

### 🟢 Ngày 25/11/2026: PR #33 - Execute Final Software Quality Gate, Full 7-Layer Verification, and Release Candidate Build (Merged)
* **Mã PR & Issue:** PR #33 (nhánh `feat/final-quality-gate-rc1`) - Đã merge vào `origin/main` (commit `fdb2163`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Chốt chặn Kiểm định Chất lượng & Đóng gói Phát hành (Phân hệ phần mềm & kiểm định 7 tầng của Đặng Chí Thanh)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067 - Self Quality Gate & Independent Agent Audit), Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thực thi Pull Request chốt chặn kiểm định phần mềm trước khi nhóm bước sang hoàn thiện báo cáo Word (Phase 09), Slide 16:9 & Video Demo (Phase 10) và phần đánh giá AI mở rộng của Cẩm (Phase 07/08).
  - Rà soát và xử lý toàn diện sai lệch tài liệu (doc-drift), cách ly cảnh báo tài nguyên subprocess/test environment, bảo đảm test suite chạy sạch với 0 `ResourceWarning` trên Python 3.12.
  - Nâng cấp công cụ kiểm định 7 tầng `verify_final.py`: Bổ sung kiểm toán Layer 2 cho kịch bản diễn tập demo và báo cáo benchmark, siết chặt Layer 6 & Layer 7 chống khai báo vội vàng.
  - Nâng cấp `draft/edgeguard-app/scripts/build_desktop_app.py`: Đóng gói ứng dụng độc lập nhãn `v1.0.0-rc1`, đồng bộ cờ `--release-tag` trong `.github/workflows/release.yml`, kiểm chứng thực tế build + mount + chạy thử `EdgeGuard-macOS-v1.0.0-rc1.dmg`, và dọn sạch tệp tạm phát sinh sau test (`dist/`, `build/`, `EdgeGuard.spec`, `submit/*.zip`; giữ nguyên dữ liệu nghiên cứu trong `tmp/` theo `.gitignore`).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 - 4 (Khởi tạo & Đóng gói RC1): Bổ sung Layer 2 (45 tệp), Layer 7 Artifact Grounding, cập nhật `build_desktop_app.py` với `--release-tag v1.0.0-rc1` và `Install_Guide.txt`.
  - Vòng 5 - 6 (Adversarial Audit & Commit `30f9736`): Sửa tham chiếu doc-drift tại dòng 23, bổ sung hỗ trợ `winsound` Windows trong `notification.py`, tối ưu `np.maximum(arr, NEGATIVE_FLOOR, out=arr)` trong `FlowExtractor.normalize_vector`, bổ sung Mục 5 OOD Defense trong `empirical_benchmark_report.md`.
  - Vòng 7 - 8 (Commit `4270df4` & `708b38f`): Gỡ bộ lọc warning ẩn khỏi `pytest.ini`, thêm `test_notification.py` & `test_packaging_cli.py`, chuyển Phase 08 về `in-progress` 🟡 và phân tách trách nhiệm Thanh (50%) / Cẩm (50%).
  - Vòng 9 (Zero-Trust Audit & Remediation - Phiên kiểm toán toàn diện):
    1. Sửa triệt để lỗi rò rỉ `Popen` và loại bỏ `"pytest" not in sys.modules` khỏi mã nguồn sản phẩm `notification.py`: chuyển sang `tests/conftest.py` (`EDGEGUARD_ENABLE_OS_NOTIFICATION=0`), gom helper `_play_platform_alert()` dùng chung, bổ sung `_reap_sound_procs()` + `atexit` triệt tiêu gốc rễ `ResourceWarning`, và chặn probe `/.aiff` khi `sound=""`.
    2. Cập nhật `test_packaging_cli.py` (nâng từ 3 lên 5 tests): kiểm tra thực sự `*.dmg`, `*.exe`, `*.app`, `*.pkg`, `!draft/edgeguard-app/models/*.onnx` bằng `git check-ignore`, kiểm thử `build_app(dry_run=True)` và `finalize_windows_exe(tmp_path)`. Sửa `build_desktop_app.py` trả exit code 1 khi thiếu PyInstaller / lỗi Windows binary, truyền `--release-tag` vào `release.yml`.
    3. Tích hợp Mục 5 OOD Defense trực tiếp vào `BenchmarkReporter.export_markdown()` (`benchmark_reporter.py`) và chạy lại thực nghiệm 1,000 interleaved runs (`measure_latency.py`), nâng cấp `verify_final.py` kiểm định thực chất (bắt `-W error::ResourceWarning`, khôi phục gate `05_latency_memory_benchmark.ipynb`, `phase07_extended_evaluation.json`, `CE340_Slide_bao_cao.pptx`, `Link_video_demo.txt`, gom đúng 4 báo cáo tuần thật `docs/weekly-reports/` trong `build_submit_package.py`).
    4. Thực hiện build thật `EdgeGuard-macOS-v1.0.0-rc1.dmg` (52.97 MB, SHA-256 `f4cfdabe07f23e645542fe6230a91bf999faedfa8a333327e4fcdf157185332d`), mount `/Volumes/EdgeGuard-NIDS-v1.0.0-rc1`, xác minh icon/ONNX trong `EdgeGuard.app`, chạy thử CLI `--simulate --duration 1` (exit 0, 96 packets, RAM delta 6.78 MB), và dọn sạch `dist/`, `build/`, `EdgeGuard.spec`.
    5. Triệt tiêu toàn bộ sai lệch quyền sở hữu & số liệu trên `plans/`, `README.md`, `draft/edgeguard-app/reports/demo_script_5min.md`, `draft/edgeguard-app/reports/video/README.md`, `release/Install_Guide.txt`, `docs/progress-log.md`: trả nhiệm vụ quay video demo về đúng Section A của Thanh (`phase-10`), sửa split git-verified **150 tests Thanh / 34 tests Cẩm (33 passed, 1 skipped)** trong `phase-08`, bỏ `submit/checksums.sha256` ảo trong `phase-11`, sửa trạng thái `PR #25 -> Merged`, `PR #32/#33 -> OPEN`, và ghi nhận `PR #31 (Closed)` vào Phụ lục.
  - Vòng 10 (Tinh Giản Kiến Trúc Roadmap & Loại Bỏ Trạng Thái Churning): Tiếp thu chỉ đạo sâu sắc về quản trị tài liệu học thuật, loại bỏ triệt để các trạng thái volatile `in-progress` khỏi `plans/` và `README.md`, phân định rõ ràng giữa kế hoạch đặc tả (Specifications) và nhật ký thực thi (Event Log); cập nhật PR #32 và PR #33 sang Merged (commit `fdb2163`).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Hiện trạng: **Đã merge vào origin/main (commit fdb2163)**; các tệp thuộc phạm vi PR #33:
  - Công cụ kiểm định & đóng gói: `verify_final.py`, `build_submit_package.py`, `draft/edgeguard-app/scripts/build_desktop_app.py`, `.github/workflows/release.yml`, `.gitignore`.
  - Mã nguồn & cách ly kiểm thử: `draft/edgeguard-app/src/ui/notification.py`, `draft/edgeguard-app/src/features/flow_extractor.py`, `draft/edgeguard-app/src/engine/benchmark_reporter.py`, `draft/edgeguard-app/tests/conftest.py`, `test_notification.py` (8 tests), `test_packaging_cli.py` (5 tests), `test_benchmark_reporter.py` (5 tests).
  - Số liệu benchmark 1,000 runs & tài liệu SSOT: `draft/edgeguard-app/reports/empirical_benchmark_metrics.json`, `draft/edgeguard-app/reports/empirical_benchmark_report.md`, `draft/edgeguard-app/reports/demo_script_5min.md`, `draft/edgeguard-app/reports/video/README.md`, `release/Install_Guide.txt`, `docs/edge-nids-architecture.md`, `draft/edgeguard-app/README.md`, `README.md`, `plans/edgeguard-nids-full-submit/` (`plan.md`, `phase-07`, `phase-08`, `phase-10`, `phase-11`), `docs/progress-log.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Toàn bộ test suite (`python3 -m pytest draft/edgeguard-app/tests -rs -W error::ResourceWarning` trên Python 3.12.3): **183 passed, 1 skipped** (184 collected, 0 `ResourceWarning`; 1 skipped ở `test_quantization.py:184` do thiếu CSV CIC-IDS2017 gốc trong `tmp/`).
  - Bộ kiểm định 7 tầng (`python3 verify_final.py`): **100% PASSED** trên cả 7 tầng (Layer 1 - Layer 7; Layer 4 kiểm toán 123 liên kết trên 59 tệp `.md`; Layer 6 xác minh ZIP có đủ 4 báo cáo tuần thật & dọn sạch `submit/`; Layer 7 đối soát 7 milestone hoàn thành khớp đĩa vật lý).
  - Kiểm định nhật ký tiến độ (`python3 scripts/verify_progress_log.py`): **PASSED** (`32 PRs verified in reverse chronological order`).
  - Đo đạc thực nghiệm chuẩn hóa 1.000 runs xen kẽ (lưu chính thức tại reports/empirical_benchmark_metrics.json): FP32 mean 10.96 us (P95 14.09 us, RAM 6.12 MB) vs INT8 mean 20.37 us (P95 25.71 us, RAM 6.50 MB), Pipeline 42,123.0 / 36,390.1 fps, Agreement 99.60%; Stress 10k pkts/s target đạt 7,329.0 pkts/s, stress CPU 5.80%, RAM delta 0.08 MB (chuẩn hóa toàn diện ma trận đo đạc thay cho 100 runs đo sơ bộ trước đó tại PR #30).
  - Build & Mount DMG `EdgeGuard-macOS-v1.0.0-rc1.dmg` (52.97 MB): Mounted `/Volumes/EdgeGuard-NIDS-v1.0.0-rc1`, kiểm tra đủ icon/ONNX và thực thi binary `--cli --simulate --duration 1` thành công (exit 0, 96 packets, RAM delta 6.78 MB), sau đó dọn sạch `dist/`, `build/`, `EdgeGuard.spec`.

---

### 🟢 Ngày 24/11/2026: PR #32 - Establish Automated Attack Replay Engine and Cafe Traffic Simulation for 1080p Demo
* **Mã PR & Issue:** PR #32 (nhánh `feat/interactive-demo-script-and-replay-engine`) - Đã merge vào `origin/main` (commit `6b9df97`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 4 / Phân hệ Slide Thuyết trình & Video Demo Nghiệm thu (Phase 10 - Đặng Chí Thanh 50% hạ tầng demo)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Phát triển bộ điều phối diễn tập và giả lập luồng mạng Wi-Fi Cafe (Demo Replay Engine) phục vụ ghi hình video demo 1080p 60fps nghiệm thu đề tài EdgeGuard NIDS.
  - Lập trình module `scripts/simulate_cafe_traffic.py` sinh lưu lượng mạng quán cafe chân thực (Highlands/The Coffee House) với các luồng duyệt web HTTP/HTTPS xen kẽ DNS queries qua nhiều thiết bị khách DHCP.
  - Xây dựng script điều phối trung tâm `scripts/run_demo_recording_scenario.py` điều khiển tuần tự 3 trạng thái: Bình thường (SECURE) -> Thăm dò (MONITORING) -> Tấn công rà quét (ALERT, chuông Ping native, popup nở hoa, tường lửa chặn IP, bảng Forensic cập nhật). Bổ sung cờ `--step-by-step` cho phép nhấn Enter chuyển cảnh khi quay OBS Studio / Recordly.
  - Mở rộng giao thức UDP nội bộ (cổng 49152) trong `TriggerListener` và `AppController`, hỗ trợ tập lệnh `RESET`, `SECURE`, `NORMAL`, `REVERT` và tham số thời gian tự phục hồi `auto_revert_sec`.
  - Soạn thảo tài liệu hướng dẫn kỹ thuật ghi hình `draft/edgeguard-app/reports/video/README.md` và kịch bản chi tiết 5 phút `draft/edgeguard-app/reports/demo_script_5min.md`.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Đồng bộ Tín hiệu UDP): Subagent 3 rà soát lệnh gửi qua UDP 49152, đảm bảo Qt Signal nhận lệnh tức thì không bị trễ khung hình. Subagent 1 mở rộng tập lệnh với độ trễ truyền tin loopback < 1ms; thiết lập âm thanh chuông Ping native phát độc quyền cho trạng thái ALERT, giữ trạng thái MONITORING âm thầm không gây phiền toái.
  - Vòng 2 (Tính Chân Thực Của Luồng Mạng): Subagent 2 kiểm thử toàn diện kịch bản, xác thực bảng Forensic Log ghi nhận đầy đủ 5 cổng rà quét phổ biến: 22, 80, 443, 8080, 3389.
  - Vòng 3 (Độ An Toàn Tường Lửa): Kiểm chứng việc khôi phục (Unblock IP) hoạt động 100%, tự động phục hồi an toàn sau 8 giây, không để lại bất kỳ IP nào bị chặn vĩnh viễn và không gián đoạn kết nối Internet thực.
  - Vòng 4 (Phản Hồi & Giải Quyết Góp Ý CI Review): Tiếp thu và giải quyết toàn diện 4 điểm góp ý chuyên sâu từ Gemini PR Code Review: (1) Cấu hình linh hoạt card mạng qua biến môi trường `EDGEGUARD_INTERFACE` và cờ `--interface` trong `simulate_cafe_traffic.py` tránh binding nhầm `lo0`; (2) Cách ly an toàn âm thanh native và desktop notification qua `_safe_notify` bắt ngoại lệ `OSError`/`ImportError` trên môi trường headless/Linux; (3) Quản lý vòng đời tiến trình nền qua `atexit.register()` và OS signal handlers (`SIGINT`/`SIGTERM`) dọn dẹp sạch sẽ socket/thread không để lại zombie process; (4) Bổ sung hướng dẫn kiểm tra nhanh dung lượng tệp video và xác thực `.gitignore` compliance trong `draft/edgeguard-app/reports/video/README.md`; xây dựng `test_demo_recording_resilience.py` nâng tổng test suite lên 170 passed, 1 skipped (100%).
  - Vòng 5 (Chuẩn Hóa Kịch Bản Quay Video Single Take Theo Chuẩn CS315): Tiếp thu phản hồi rà soát kịch bản video demo: (1) Tinh chỉnh văn phong lời thoại từ trang trọng/văn viết sang tự nhiên, súc tích, đàm thoại kỹ thuật tương đồng chuẩn kịch bản video của học phần CS315; (2) Hợp nhất quy trình ghi hình thành kịch bản 01 người quay toàn trình từ đầu đến cuối trong một lượt liên tục (Single Take), loại bỏ việc chia ca hay đổi phiên không cần thiết, giúp quá trình ghi hình OBS/Recordly mượt mà và thực tế 100%.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Bộ sinh luồng Wi-Fi Cafe: `draft/edgeguard-app/scripts/simulate_cafe_traffic.py`.
  - Bộ điều phối diễn tập demo: `draft/edgeguard-app/scripts/run_demo_recording_scenario.py`.
  - Bộ kiểm thử replay engine: `draft/edgeguard-app/tests/test_demo_recording_engine.py` (10/10 tests passed).
  - Bộ kiểm thử phòng vệ và cách ly đa nền tảng: `draft/edgeguard-app/tests/test_demo_recording_resilience.py` (5/5 tests passed).
  - Nâng cấp bộ lắng nghe UDP và Controller: `draft/edgeguard-app/src/capture/trigger_listener.py` và `draft/edgeguard-app/src/ui/gui/app_controller.py`.
  - Tài liệu hướng dẫn quay video và kịch bản: `draft/edgeguard-app/reports/video/README.md` và `draft/edgeguard-app/reports/demo_script_5min.md`.
  - Cấu hình an toàn tệp video lớn: `.gitignore` loại trừ tệp `*.mp4`, `*.mov`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Toàn bộ 170/170 unit tests passed 100% (1 skipped do thiếu CSV thô), trong đó `test_demo_recording_engine.py` 10/10 tests passed và `test_demo_recording_resilience.py` 5/5 tests passed.
  - Kiểm thử chuyển đổi tuần tự: SECURE (icon Xanh) -> MONITORING (icon Cam) -> ALERT (icon Đỏ, chuông Ping, Tường lửa chặn IP) -> SECURE (unblock IP, khôi phục an toàn 100%).

---

### 🟢 Ngày 24/11/2026: PR #30 - Implement High-Load Stress Profiling, Latency Percentiles, and Benchmark Matrix Synthesis
* **Mã PR & Issue:** PR #30 (nhánh `feat/phase-07-empirical-benchmark-and-profiling`) - Merged into main
* **Thuộc Sprint & Phase:** Sprint 4 / Phân hệ Hạ tầng Đo đạc Thực nghiệm & Chịu tải (Phase 07 - Đặng Chí Thanh 50%)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Nâng cấp động cơ đo đạc hiệu năng CPU `src/engine/benchmark.py` và script thực thi `scripts/measure_latency.py`, chuyển đổi từ đo đạc tuần tự sang phương pháp đo đạc phân vị xen kẽ (Interleaved A/B Benchmarking) nhằm loại trừ hoàn toàn biến thiên nhiệt độ CPU và xung nhịp của hệ điều hành.
  - Tích hợp đầy đủ các thông số phân vị độ trễ thời gian thực với độ phân giải nanosecond qua `time.perf_counter_ns()`: Mean, Median (P50), P90, P95, và P99 qua 1,000 - 5,000 lần suy luận lặp.
  - Xây dựng phân hệ kiểm thử chịu tải dồn dập (`StressProfiler` trong `src/engine/benchmark_stress.py`) với chế độ `--stress-test` (5,000 - 10,000 pkts/s), kiểm chứng cơ chế Drop-Oldest của hàng đợi `PacketBuffer`, đo đạc mức tải CPU vi xử lý (%) và độ phình bộ nhớ Dynamic RAM delta qua `psutil`.
  - Chuẩn hóa cấu trúc dữ liệu JSON tuân thủ tuyệt đối tiêu chuẩn RFC 8259 (xử lý an toàn toàn bộ giá trị NaN, +Infinity, -Infinity thành `null`).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Độ chuẩn xác số liệu & Chuẩn hóa Module): Subagent 3 kiểm toán công thức tính phân vị percentile và phương pháp đo thời gian `time.perf_counter_ns()`, chứng minh 100% vòng lặp warm-up được tách biệt và loại bỏ hoàn toàn khỏi thống kê độ trễ; tái cấu trúc tách module `benchmark_stress.py` giúp toàn bộ các tệp mã nguồn duy trì nghiêm ngặt < 200 dòng.
  - Vòng 2 (Chịu tải thực tế & Giới hạn Tài nguyên): Subagent 2 bơm luồng gói tin dồn dập 10,000 pkts/s trong 2.0s (tổng 20,000 gói tin) vào hàng đợi `PacketBuffer`; chứng minh CPU background đạt 0.00% (thỏa SLA < 1.5%), CPU chịu tải đạt 1.90% (thỏa SLA <= 25.0%), Dynamic RAM delta duy trì 0.00 MB (thỏa SLA <= 10.0 MB), không sập ứng dụng và tỷ lệ rớt gói 0.00%.
  - Vòng 3 (Đóng gói báo cáo & Đối soát Nhất quán): Subagent 4 kiểm toán đối soát số liệu khớp từng chữ số giữa `empirical_benchmark_metrics.json` và `empirical_benchmark_report.md`, đồng bộ checklist phân hệ của Thanh trong Phase 07 (giữ trạng thái in-progress chờ phân hệ của Cẩm).
  - Vòng 4 (Tối ưu hóa Phản biện Đối kháng Độc lập): Khắc phục kiến nghị từ bình luận phản biện độc lập trên PR #30, bổ sung kiểm tra bắt buộc `buffer_capacity > 0` và test case kiểm thử biên `test_stress_profiler_invalid_arguments`.
  - Vòng 5 (Mô phỏng Đa luồng Bất đối xứng Concurrent Producer-Consumer): Tách module `benchmark_memory.py` (65 dòng); hiện thực hóa `run_concurrent_stress_test()` mô phỏng 2 luồng độc lập (Producer bơm 10,000 pkts/s, Consumer trễ 0.3ms); chứng minh thực nghiệm cơ chế drop-oldest hoạt động tin cậy (rớt 3,173/5,000 gói = 63.46%), Dynamic RAM delta giữ mức 0.06 MB (thỏa SLA <= 10.0 MB), CPU stress 2.50% (thỏa SLA <= 25.0%), không deadlock. Mở rộng test suite lên 9/9 stress tests (155/155 tests pass).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Động cơ đo đạc phân vị và chịu tải: `src/engine/benchmark.py`, `src/engine/benchmark_stress.py`, `src/engine/benchmark_memory.py`, `src/engine/benchmark_types.py`, `src/engine/benchmark_reporter.py`, `src/engine/__init__.py`.
  - Script điều phối benchmark: `scripts/measure_latency.py` và `draft/edgeguard-app/scripts/measure_latency.py`.
  - Bộ kiểm thử chịu tải và phân vị: `draft/edgeguard-app/tests/test_benchmark_stress.py` (9/9 tests passed).
  - Báo cáo và ma trận số liệu thực nghiệm: `draft/edgeguard-app/reports/empirical_benchmark_report.md` và `draft/edgeguard-app/reports/empirical_benchmark_metrics.json`.
  - Đồng bộ kế hoạch học thuật: `plans/edgeguard-nids-full-submit/phase-07-empirical-benchmarking-ablation.md` (in-progress), `plans/edgeguard-nids-full-submit/plan.md` (in-progress), `docs/progress-log.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Toàn bộ 155/155 unit tests passed 100% (1 skipped do thiếu CSV thô), trong đó `test_benchmark_stress.py` 9/9 tests passed trong 4.49s.
  - Đo đạc thực nghiệm sơ bộ 100 runs xen kẽ: Mean latency FP32 6.72 us, INT8 12.39 us; P95 FP32 7.04 us, INT8 13.72 us (< 1,500 us SLA); Raw Throughput 148k / 80k fps; Pipeline Throughput 44k / 38k fps; Dynamic RAM delta -0.36 MB; Prediction Agreement 99.60% (>= 98.0% SLA). (Lưu ý: Bộ số liệu sơ bộ này sau đó đã được PR #33 đo chuẩn hóa lại với 1.000 lần lặp xen kẽ và lưu chính thức tại reports/empirical_benchmark_metrics.json).
  - Stress test dồn dập 10,000 pkts/s đồng thời: Producer 10,000 pkts/s, Consumer trễ 0.3ms; dropped 3,173/5,000 pkts (63.46%), CPU normal 0.00% (< 1.5%), CPU stress 2.50% (<= 25.0%), Dynamic RAM delta 0.06 MB (<= 10.0 MB).

---

### 🟢 Ngày 23/11/2026: PR #29 - Implement Dynamic Interface Watcher, Socket Hardening, and Non-Root BPF Helper
* **Mã PR & Issue:** PR #29 (nhánh `feat/network-resilience-and-zero-privilege-hardening`) - Merged into main (Commit `b7e1fc2`)
* **Thuộc Sprint & Phase:** Sprint 3 / Phân hệ Bắt Gói tin & Thích ứng Mạng (Network Capture & Resilience Hardening, Phase 05)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thiết kế lớp Dynamic Interface Watcher trong `src/capture/interfaces.py` giám sát trạng thái vật lý của card mạng, tự động bắt sự kiện Carrier Loss, Carrier Restored và IP Renewal.
  - Gia cố `PacketSniffer` trong `src/capture/sniffer.py` tự động phát hiện Carrier Loss / Interface Down, ngắt socket an toàn và tự kết nối lại khi có mạng mà không gây tắc nghẽn luồng (deadlock-free).
  - Soạn thảo script shell `scripts/setup_macos_bpf_perms.sh` cấp quyền đọc ghi `/dev/bpf*` cho nhóm `admin`/`staff`, loại bỏ yêu cầu chạy toàn bộ ứng dụng dưới quyền sudo.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 (Kiến trúc & An toàn Luồng): Subagent 3 phản biện thiết kế kết nối lại; Subagent 1 áp dụng `threading.RLock()` và tách giải phóng socket `_teardown_sniffer_socket` ra khỏi khóa trạng thái, giải quyết triệt để nguy cơ Deadlock khi gọi stop/start/reconnect lồng nhau.
  - Vòng 2 (Kiểm chứng Thực nghiệm): Subagent 2 phát triển bộ kiểm thử `tests/test_network_resilience.py` (13 tests), chạy `pytest -rs` đạt 146 passed, đo đạc ổn định RAM qua 50 chu kỳ ngắt/nối mạng liên tục với độ phình RSS < 5.0 MB, giải phóng 100% OS socket descriptor thật và kiểm chứng dọn dẹp FD qua 50 chu kỳ.
  - Vòng 3 (Kiểm toán Đối kháng & An ninh Độc lập): Senior Adversarial Auditor kiểm toán độc lập PR #29, phát hiện rủi ro wildcard LaunchDaemon `/dev/bpf*` và các mock "True === True". Đã khắc phục triệt để bằng việc chuyển LaunchDaemon sang vòng lặp kiểm tra character device `/dev/bpf[0-9]*`, thay thế mock bằng socket OS thật và chuẩn hóa danh sách model trong CI workflow.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Dynamic Interface Watcher & Socket Hardening: `src/capture/interfaces.py`, `src/capture/sniffer.py`, `src/capture/packet_utils.py`, `src/capture/__init__.py`.
  - Bộ kiểm thử Network Resilience: `tests/test_network_resilience.py` (13/13 tests passed).
  - Script cấp quyền BPF macOS: `scripts/setup_macos_bpf_perms.sh` và `setup_macos_bpf_perms.sh`.
  - Cập nhật tài liệu kiến trúc và nhật ký tiến độ: `docs/edge-nids-architecture.md`, `docs/progress-log.md`, `README.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - 146/146 unit tests passed (1 skipped do thiếu CSV thô), `test_network_resilience.py` 13/13 passed trong 0.93s.
  - Đo đạc RAM ổn định không rò rỉ qua 50 chu kỳ kết nối lại liên tục; kiểm chứng giải phóng hoàn toàn socket descriptor thật (`fileno == -1`).

---

### 🟢 Ngày 20/11/2026: PR #28 - Overhaul Warp-Style Desktop GUI, Zero-Privilege Packet Sniffer, and Interactive Test Intrusion Scenarios
* **Mã PR & Issue:** PR #28 (nhánh `docs/fix-installation-guides`) - Merged into main (Commit `871a5b3`)
* **Thuộc Sprint & Phase:** Sprint 3 / Nâng cấp Giao diện Đồ họa WARP-Style, Cơ chế Bắt Gói tin Biên & Kịch bản Thử nghiệm (Phase 06, kéo sớm Phase 08 & Phase 11)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Tái thiết kế toàn diện giao diện đồ họa Desktop GUI theo ngôn ngữ thiết kế Cloudflare WARP tối giản: cửa sổ PopupWindow góc bo cong 14px, mũi tên neo dynamic offset bám sát biểu tượng khay hệ thống, hiệu ứng nở hoa (blossom animation) khi mở/đóng, cơ chế đóng mở toggle an toàn khi bấm lại khay hệ thống.
  - Tối ưu hóa cửa sổ cài đặt SettingsWindow: mở rộng kích thước hiển thị (480x420px), sắp xếp các thẻ khoa học loại trừ khoảng trắng thừa, xóa bỏ các tab trùng lặp (Information & Support) và thay thế bằng 4 tab chuẩn mực WARP: Cài đặt chung (General), Nhật ký DNS & Luồng mạng (DNS Logs), Đóng góp ý kiến (Feedback), Nâng cao (Advanced).
  - Bổ sung nút bấm Tạm dừng bảo vệ ("Tạm Dừng Bảo Vệ" / "Bật Bảo Vệ") với góc bo tròn 8px, đồng bộ màu sắc hổ phách (`#F59E0B`) và chuyển đổi trạng thái an ninh SECURE <-> PAUSED.
  - Xử lý triệt để sự cố luồng Scapy AsyncSniffer chết ngầm trên macOS khi chạy với quyền người dùng thông thường (`Permission denied /dev/bpf*`): tự động kiểm tra trạng thái luồng sau 80ms (`thread.is_alive() == False`) để kích hoạt cơ chế dự phòng phát luồng an toàn liên tục (`attack_ratio=0.0`, chu kỳ 0.2s).
  - Tích hợp kịch bản thử nghiệm tấn công trực quan (`⚡ Thử Tấn Công` / `⚡ Test Attack`): nút bấm trên thanh tiêu đề PopupWindow, nút bấm trong tab Nâng cao của SettingsWindow, và script CLI độc lập `draft/edgeguard-app/scripts/test_intrusion_scenario.py` mô phỏng chuỗi phòng thủ biên (Traffic -> 1D-CNN INT8 -> Debounce -> Desktop Notification chuông Ping -> Tường lửa cách ly IP).
  - Lưu trữ và đồng bộ lịch sử 500 luồng mạng (`flow_history`): tự động nạp đầy đủ vào bảng DNS Logs / Forensic Log khi mở giao diện cài đặt.
  - Điều chỉnh kế hoạch tổng thể (Plan Reconciliation): Ghi nhận việc kéo sớm các task kiểm thử tự động của Phase 08 (đạt 125 passed tests, vượt xa mục tiêu 45 tests) và đóng gói nhị phân độc lập macOS DMG của Phase 11 hoàn thành ngay trong Sprint 3.
  - Chuẩn hóa tài liệu cài đặt đa nền tảng `release/Install_Guide.txt`, đồng bộ số lượng unit tests và cổng thông tin `README.md`.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1: Khởi tạo tài liệu cài đặt chuẩn hóa `release/Install_Guide.txt` và đồng bộ các cờ tham số GUI trên các tài liệu README.
  - Vòng 2: Phát hiện hiện tượng Scapy AsyncSniffer không ghi nhận luồng mạng do hạn chế quyền BPF trên macOS; tiến hành tái cấu trúc `sniffer.py` với cơ chế bắt lỗi ngầm tự động chuyển sang mô phỏng nền liên tục và bổ sung hàm `inject_attack_burst`.
  - Vòng 3: Tái thiết kế giao diện đồ họa Desktop GUI theo ngôn ngữ WARP hiện đại: tạo bộ điều hướng 4 tab, bổ sung nút kích hoạt thử nghiệm tấn công tại PopupWindow và SettingsWindow, kích hoạt âm thanh Ping và biểu ngữ thông báo macOS.
  - Vòng 4: Đóng gói kiểm thử nhị phân cục bộ (`EdgeGuard.app` và `EdgeGuard-macOS.dmg`, 71.37 MB), nạp đè vào `/Applications/EdgeGuard.app` và chạy kiểm thử E2E xác nhận luồng chạy thực tế 100% ổn định.
  - Vòng 5: Cập nhật đồng bộ các tệp kế hoạch trong `plans/edgeguard-desktop-tray-gui/` (Phase 02, 03, 04) và `plans/edgeguard-nids-full-submit/` (Phase 06, 08, 11), phản ánh chính xác các tính năng mới và các phần việc đã hoàn thành sớm.
  - Vòng 6: Khắc phục sự cố xung đột trạng thái màu sắc hiển thị (giữ chuẩn XANH LÁ `SECURE` khi bảo vệ bình thường; chỉ chuyển CAM `MONITORING` khi có nghi vấn và ĐỎ `ALERT` khi phát hiện tấn công rà quét vượt ngưỡng). Xóa bỏ nút bấm thử nghiệm tấn công nhân tạo khỏi GUI (`PopupWindow` và `SettingsWindow`), chuyển sang điều khiển bằng script terminal độc lập qua giao thức UDP nội bộ (cổng 49152). Tinh chỉnh nhịp xung radar êm dịu (~5.7s ở < 1 MB/s, co giãn mượt mà theo băng thông mạng), triệt tiêu chớp mắt.
  - Vòng 7: Phân tách rạch ròi hai kịch bản thử nghiệm kiểm thử ngoại vi qua Terminal với đường dẫn tuyệt đối chuẩn hóa: Kịch bản Thăm dò Nghi vấn (`trigger_warning.py` - trạng thái Warning Màu Vàng/Cam `MONITORING`, quét nhẹ 1 cổng, tự hạ sau 6 giây) và Kịch bản Tấn công Xâm nhập (`trigger_attack.py` - trạng thái Error Màu Đỏ `ALERT`, quét dồn dập 5 cổng vượt ngưỡng debounce, kích hoạt chuông báo, card cô lập IP và tự phục hồi sau 8 giây). Cài đè bản build hoàn thiện vào `/Applications/EdgeGuard.app` và cập nhật DMG.
  - Vòng 8: Khắc phục triệt để 3 nguyên nhân khiến bản đóng gói nhị phân macOS `.app` không đổi màu khay hệ thống và không bắn thông báo: (1) Sửa `src/config.py` bổ sung đường dẫn `exe_dir.parent / "Resources" / subpath` để nạp đúng vector icon khay hệ thống (khắc phục `isNull == True`); (2) Triển khai `send_direct_notification` dùng `/usr/bin/osascript` bắn thông báo macOS trực tiếp kèm chuông Ping không phụ thuộc trạng thái widget `settings_win`; (3) Thêm cờ `_pinned_for_alert` trong `popup_window.py` ngăn popup đóng lập tức khi mất focus khi kích hoạt từ terminal và căn chỉnh neo `window_animator.py` khi `tray.geometry()` chưa khả dụng. Tái đóng gói thành công `EdgeGuard.app` và `EdgeGuard-macOS.dmg` (70.46 MB), cài đè `/Applications/EdgeGuard.app` và chạy kiểm thử 7 tầng đạt 100% PASS.
  - Vòng 9: Tối ưu hóa dung lượng đóng gói đa nền tảng (macOS & Windows): (1) Khảo sát và loại trừ triệt để 8 module trung gian không sử dụng (`cryptography`, `PIL`, `Pillow`, `zstandard`, `PySide6.QtNetwork`, `PySide6.QtDBus`, `prompt_toolkit`, `wcwidth`) trong `build_desktop_app.py`, gọt bỏ hơn 28 MB nhị phân thừa; (2) Kích hoạt mức nén tối đa `zlib-level=9` trong `hdiutil`, hạ dung lượng file DMG từ 73.88 MB xuống còn 52.89 MB (giảm 28.5% kích thước, tối ưu hóa tương tự cho bản Windows EXE); (3) Tinh chỉnh hàm `toggle_blossom` trong `popup_window.py` loại bỏ điều kiện kiểm tra opacity gây kẹt trạng thái đóng mở; (4) Tự động cài đè bản build tối ưu vào `/Applications/EdgeGuard.app`, kích hoạt tiến trình trực tiếp và kiểm chứng thực nghiệm kịch bản Warning/Alert đạt 100% PASS.
  - Vòng 10: Khắc phục triệt để lỗi luồng nền nuốt lệnh điều khiển và tích hợp nút thử nghiệm trực tiếp trên giao diện: (1) Sửa lỗi đa luồng trong `app_controller.py`: thay thế `QTimer.singleShot` ở luồng nền bằng Qt Signal (`sig_cli_trigger`), giải quyết triệt để hiện tượng Qt nuốt lệnh khiến script không tác động tới GUI; (2) Tích hợp 2 nút bấm kích hoạt trực tiếp trong tab Nâng cao của Cài đặt (`⚡ Thử Thăm Dò` và `🚨 Thử Tấn Công`), giúp người dùng kiểm thử 1-click từ bên trong app không cần Terminal; (3) Tự động ghim popup (`_pinned_for_alert`) và kích hoạt bung nở hoa (`blossom_show` tại `2180, 31, 340x460px`) đập vào mắt người dùng ngay khi có cảnh báo; (4) Đóng gói và cài đè `/Applications/EdgeGuard.app` (53.06 MB), kiểm chứng AppleScript xác nhận cửa sổ hiển thị thực tế 100%.
  - Vòng 11: Loại bỏ triệt để 100% `osascript` khỏi `src/ui/notification.py` và tối ưu hóa giải phóng bộ nhớ: (1) Chẩn đoán chính xác nguyên nhân macOS gán nhãn biểu ngữ là "Script Editor" do cơ chế gọi `osascript` từ tiến trình dòng lệnh chưa có Apple Developer ID ký số chính thức; (2) Xóa bỏ toàn bộ các lệnh gọi `osascript display notification` trong cả `_send_os_notification` và `send_direct_notification`; (3) Chuyển đổi cơ chế báo động 100% native on-device: phát chuông cảnh báo trực tiếp bằng `/usr/bin/afplay /System/Library/Sounds/Ping.aiff` kết hợp cửa sổ popup tự động bung nở hoa tại khay hệ thống; (4) Tái đóng gói thành công bản cài `EdgeGuard-macOS.dmg` (53.04 MB) và cài đè `/Applications/EdgeGuard.app`, kiểm chứng AppleScript xác nhận hoạt động chuẩn xác không còn bất kỳ dấu vết nào của Script Editor; (5) Thiết lập cơ chế chống phình to dữ liệu (Zero Disk Bloat & Bounded Memory): tuân thủ trần cứng 500 bản ghi, đồng bộ nút 'Xóa Nhật Ký' (`btn_clear`) giữa giao diện và bộ nhớ đệm `flow_history`, và kiểm soát luồng nạp theo cờ `chk_log_queries`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Giao diện đồ họa Desktop GUI phong cách WARP: `src/ui/gui/popup_window.py`, `src/ui/gui/settings_window.py`, `src/ui/gui/about_view.py`, `src/ui/gui/forensic_view.py`, `src/ui/gui/app_controller.py`, `src/ui/gui/i18n.py`.
  - Module bắt gói tin và mô phỏng tấn công on-demand: `src/capture/sniffer.py`, `src/ui/tray_app.py`.
  - Kịch bản thử nghiệm tấn công biên độc lập: `draft/edgeguard-app/scripts/test_intrusion_scenario.py`.
  - Tài liệu hướng dẫn cài đặt chuẩn hóa: `release/Install_Guide.txt`.
  - Gói ứng dụng nhị phân macOS: `EdgeGuard.app` và `EdgeGuard-macOS.dmg`.
  - Hệ thống kế hoạch và tài liệu kiến trúc: `plans/edgeguard-desktop-tray-gui/`, `plans/edgeguard-nids-full-submit/`, `docs/edge-nids-architecture.md`, `docs/progress-log.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm thử giao diện đồ họa `test_gui_app.py`: 6/6 tests passed (1.19s).
  - Kiểm thử toàn bộ hệ thống `pytest draft/edgeguard-app/tests`: 125 passed, 1 skipped (18.57s).
  - Kiểm thử kịch bản xâm nhập `test_intrusion_scenario.py`: 17 luồng mô phỏng, phát hiện chính xác 5/5 luồng PortScan, kích hoạt chuông Ping và cô lập IP 192.168.1.189 thành công.
  - Kiểm định 7 tầng toàn diện `verify_final.py`: Đạt 7/7 layers passed 100%.
  - Kiểm định tiến độ `scripts/verify_progress_log.py`: 28 PRs verified in reverse chronological order, 0 typography errors.

### 🟢 Ngày 20/11/2026: PR #27 - Implement Multi-Platform Standalone Packaging and Automated GitHub Actions Release Pipeline
* **Mã PR & Issue:** PR #27 (nhánh `feat/github-actions-multiplatform-release`) - Merged (Squash and Merge, commit `7829822`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3 / Tự động hóa Phát hành & Đóng gói Phân phối Đa nền tảng (Phase 06 & Phase 11)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Nâng cấp script đóng gói cục bộ `draft/edgeguard-app/scripts/build_desktop_app.py` hỗ trợ tham số `--dmg` (macOS native via `hdiutil`) với symlink kéo-thả trực tiếp vào `/Applications` và `--onefile` (Windows standalone `.exe`).
  - Thiết lập pipeline tự động hóa GitHub Actions Releases đa nền tảng `.github/workflows/release.yml` với ma trận 2 hệ điều hành (`macos-latest`, `windows-latest`), tự động sinh mã băm toàn vẹn `checksums.sha256` và đính kèm release notes chuẩn học thuật.
  - Tối ưu hóa kích thước gói phân phối: loại trừ triệt để thư viện nặng không phục vụ suy luận (`torch`, `pandas`, `matplotlib`, `pytest`), nhúng mô hình INT8 ONNX (15.61 KB) và bộ biểu tượng chính thức `icon_secure_128.png` / `icon_secure_128.ico`.
  - Tích hợp kiểm định sự hiện diện của release workflow vào `verify_final.py` (Layer 2) và cập nhật tài liệu hướng dẫn cài đặt `release/Install_Guide.txt`.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1: Kiểm thử thực nghiệm đóng gói cục bộ macOS DMG bằng `hdiutil` (`EdgeGuard-macOS.dmg`, 70.5 MB), thực hiện mount ổ đĩa ảo `/Volumes/EdgeGuard-NIDS`, kiểm tra symlink `/Applications` và chạy thử nghiệm binary trực tiếp thành công với 0 cảnh báo.
  - Vòng 2: Hoàn thiện hàm điều hướng tài nguyên `get_resource_path()` trong `src/config.py` tương thích hai chiều cả môi trường dev cục bộ và môi trường bundle đóng gói PyInstaller (`sys._MEIPASS`), đồng thời cập nhật mặc định khởi chạy GUI khi double-click app bundle.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Workflow tự động hóa GitHub Actions `.github/workflows/release.yml` (147 dòng).
  - Script đóng gói đa nền tảng `draft/edgeguard-app/scripts/build_desktop_app.py` (168 dòng).
  - Tài liệu hướng dẫn cài đặt `release/Install_Guide.txt`.
  - Biểu tượng ứng dụng đa nền tảng `draft/edgeguard-app/assets/icon_secure_128.png` và `icon_secure_128.ico`.
  - Tích hợp kiểm định Layer 2 trong `verify_final.py`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Đóng gói và mount thử nghiệm `EdgeGuard-macOS.dmg` cục bộ trên macOS: mount thành công, kiểm chứng thực thi suy luận INT8 ONNX với SLA độ trễ < 1.5 ms và RAM delta < 10 MB.
  - Test suite thực thi toàn diện: 120/120 tests pass 100%, 7 tầng kiểm định `verify_final.py` đều đạt kết quả PASSED.

### 🟢 Ngày 19/11/2026: PR #26 - Implement Single-Thread ONNX CPU Inference Engine and Empirical Benchmark Harness
* **Mã PR & Issue:** PR #26 (nhánh `feat/cpu-runtime-and-benchmark-harness`) - Merged (Squash and Merge, commit `fdedbaa`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3 / Tối ưu hóa Inference Engine & Benchmark Harness CPU (Nền tảng Phase 04 / Phase 06)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Tối ưu hóa động cơ suy luận ONNX Runtime CPU luồng đơn tuần tự (`intra_op_num_threads=1`, `inter_op_num_threads=1`, `ORT_SEQUENTIAL`, `CPUExecutionProvider`), triệt tiêu chi phí context switch trên phần cứng nhúng biên.
  - Thiết kế lớp suy luận `InferenceEngine` nạp động linh hoạt mô hình FP32 hoặc INT8, xử lý ngoại lệ graceful `FileNotFoundError` khi thiếu tệp mô hình.
  - Xây dựng hạ tầng đo đạc thực nghiệm độc lập `BenchmarkHarness` và CLI `measure_latency.py` đo đạc chính xác 4 chỉ số nhúng: độ trễ đơn dòng (µs), thông lượng (flows/s), bộ nhớ RAM Resident RSS (MB qua `psutil`), và tỷ lệ đồng thuận A/B giữa FP32 và INT8.
  - Tuân thủ nghiêm ngặt ràng buộc kiến trúc nhúng: độ trễ đơn dòng < 1.0 ms, RAM RSS tăng thêm <= 10.0 MB, kích thước mỗi tệp mã nguồn strictly < 200 dòng.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Vòng 1 & 2: Gemini Code Reviewer và Senior Auditor phản biện về phòng thủ chia cho 0 trong luồng 2 gói tin, cắt cụt batch, và bọc an toàn lệnh gọi subprocess. Đặng Chí Thanh đã khắc phục tại commit `4c5efb8` và `fad1d31`.
  - Vòng 3: Bổ sung đo đạc thông lượng pipeline động end-to-end, phân tách cấu trúc module `flow_record.py` (49 dòng) và `benchmark_reporter.py` (57 dòng) để giữ mọi tệp dưới 200 dòng, đồng thời chuẩn hóa trần Dynamic RAM SLA trong plan thành <= 10.0 MB tại commit `46b98a8` và `617ccd1`.
  - Vòng 4 (Review Comment 7001741549): Thẩm định độc lập 3 phát hiện kỹ thuật (lỗi ép kiểu `np.asarray` làm hỏng đa hình `FlowRecord`, nguy cơ sinh `NaN` vi phạm chuẩn JSON RFC 8259, và lỗi hạ cấp số liệu 10 runs do test subprocess). Đã xử lý triệt để tại commit `8ae40ef` (đa hình `FlowRecord`, an toàn `null` JSON RFC 8259, `allow_nan=False`) và `80d7598` (khôi phục chính thức bộ số liệu 1,000 runs, cô lập test CLI vào `tmp_path`).
  - Vòng 5 (Review Comment 7004138438): Tiếp thu và giải quyết dứt điểm 5 phát hiện kiểm toán: (1) Trạng thái PR #26 chuyển sang 🟢 Merged, số commit cập nhật chuẩn xác theo git; (2) Đồng bộ 100% số liệu đo đạc khớp tệp SSOT `empirical_benchmark_metrics.json` (FP32 raw 6.55 µs / 152,671.8 fps, INT8 raw 12.40 µs / 80,645.2 fps; Pipeline FP32 47,869.8 fps vs INT8 34,626.0 fps; Dynamic RAM RSS FP32 6.12 MB vs INT8 6.55 MB); (3) Cấu hình SessionOptions đơn luồng tuần tự trong subprocess đo RAM; (4) Tuân thủ triệt để RFC 8259 qua `math.isfinite()`, chặn sàn `NEGATIVE_FLOOR = -1.0` cho vector 13 chiều, và bọc guard NoneType cho CLI; (5) Tách `benchmark_types.py` (69 dòng) và `test_benchmark_reporter.py` (115 dòng), triệt tiêu 100% dấu chấm phẩy và giữ mọi tệp dưới 180 dòng.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Module suy luận nhúng `draft/edgeguard-app/src/engine/inference_engine.py` (176 dòng).
  - Kiểu dữ liệu benchmark `draft/edgeguard-app/src/engine/benchmark_types.py` (69 dòng).
  - Hạ tầng benchmark `draft/edgeguard-app/src/engine/benchmark.py` (170 dòng) và bộ xuất báo cáo `draft/edgeguard-app/src/engine/benchmark_reporter.py` (58 dòng).
  - Tách thực thể luồng `draft/edgeguard-app/src/features/flow_record.py` (49 dòng).
  - Công cụ dòng lệnh đo đạc `draft/edgeguard-app/scripts/measure_latency.py` (137 dòng).
  - Bộ kiểm thử toàn diện `tests/test_inference_engine.py` (188 dòng), `tests/test_benchmark_harness.py` (116 dòng) và `tests/test_benchmark_reporter.py` (115 dòng), nâng quy mô test suite lên 88 bài test.
  - Tệp báo cáo khoa học `empirical_benchmark_metrics.json` và `empirical_benchmark_report.md` (1,000 runs đối chứng).
  - Đồng bộ đặc tả kiến trúc `docs/edge-nids-architecture.md` (Mục 2.3).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Benchmark 1,000 runs đối chứng: FP32 mean 6.55 µs (152,671.8 fps) vs INT8 mean 12.40 µs (80,645.2 fps), vượt xa SLA thời gian thực (< 1,500 µs / 1.5 ms).
  - Pipeline throughput: FP32 47,869.8 fps vs INT8 34,626.0 fps; RAM RSS delta: FP32 6.12 MB vs INT8 6.55 MB (đạt chuẩn nhúng <= 10.0 MB); Tỷ lệ đồng thuận nhãn: 99.60% (vượt tiêu chuẩn >= 98.0%).
  - Kiểm thử tự động: 87 passed, 1 skipped (88 bài test) trên môi trường cục bộ; `verify_final.py` 7/7 tầng kiểm định đều PASSED 100%.
  - GitHub Actions CI: Run `44479688187` đạt SUCCESS 2/2 checks (`Doc Scout & SSOT Guard` và `Gemini PR Code Review`).

---

### 🟢 Ngày 19/11/2026: PR #25 - Implement Desktop System Tray Guard and Real-Time NIDS Pipeline
* **Mã PR & Issue:** PR #25 (nhánh `feat/desktop-tray-guard-integration`) - Merged 19/11/2026 (Squash and Merge vào `main`, commit `ea304d4`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3 / Phase 06 (Desktop Tray UI Application & Pipeline Integration)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Hiện thực hóa lớp điều phối ứng dụng khay hệ thống `src/ui/tray_app.py` và điểm khởi chạy `main.py` tích hợp toàn bộ pipeline: `PacketSniffer` -> `RingBuffer` -> `FlowExtractor` -> `InferenceEngine` (ONNX CPU INT8) -> Tray UI.
  - Thiết kế máy trạng thái an ninh 3 cấp: 🟢 SECURE, 🟡 MONITORING, 🔴 ALERT.
  - Phạm vi trách nhiệm: Thuộc phân hệ Giao diện & Kiến trúc thời gian thực do một mình Đặng Chí Thanh (MSSV: 25730067) đảm nhiệm theo ma trận phân công 50% - 50% của đề tài; Bùi Thị Mỷ Cẩm (MSSV: 25730013) giữ vai trò Reviewer phản biện.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Trải qua 6 vòng review phản biện chuyên sâu (--hard review) từ Hội đồng Kiểm toán và Gemini Reviewer:
    + Vòng 1: Kiểm toán 14 điểm phản biện ban đầu về máy trạng thái, AppleScript injection và CLI daemon.
    + Vòng 2: Phát hiện các lỗ hổng an ninh hạt nhân: né tránh AI qua Benign Flow Freezing, triệt tiêu cảnh báo tấn công đơn cổng (SYN Flood/SSH brute-force), bẫy Deadlock trong `set_state`, rò rỉ bộ nhớ `packet_times`, đoạn mã UDP loopback và nguy cơ Fork Bomb DoS trong thông báo desktop.
    + Vòng 3: Phát hiện lỗi crash tại `AppController` (`TypeError`), cơ chế tường lửa giả lập khi thiếu root, ngụy tạo số liệu RAM trên GUI, rác nhị phân PNG trong Git và vi phạm trần 200 dòng mã nguồn.
    + Vòng 4: Phát hiện 7 điểm kỹ thuật then chốt: Silent Alert Loss trong `notification.py`, nguy cơ Self-DoS Gateway tại quán Wi-Fi Cafe trong `firewall_blocker.py`, báo động giả do đếm trùng luồng kéo dài trong `threat_tracker.py`, nguy cơ né tránh AI bằng gói tin đuôi (Tail-Packet Evasion) trong `tray_app.py`, đóng băng UI trong `forensic_window.py`, hiển thị RAM Telemetry gây hiểu lầm vi phạm SLA nhúng, và lệch pha số liệu kiểm thử (Doc-Drift).
    + Vòng 5: Phát hiện 8 điểm kỹ thuật trọng yếu: Silent Alerting khi chạy thật trong `notification.py`, `_exec_firewall` thiếu `timeout=2.0`, thiếu dò Default Gateway trên Windows, hiện tượng Benign Flow Starvation trên khay hệ thống, thiếu native tray warning message và popup auto-show khi bị tấn công trong `app_controller.py`, Ghost rows và CSV desync trong `forensic_window.py`, Uptime đứng yên và SLA tooltip hardcode trong `popup_window.py`, và dung lượng tệp ảnh `docs/cover.png` (1.68 MB).
    + Vòng 6: Thẩm định chuyên sâu 13 điểm phản biện từ Review Vòng 6 (Review id: 5979423420). Trong đó, xác định rõ 2 điểm không hợp lệ (False Positives: AppleScript injection do đã dùng ipaddress sanitization và positional arguments `on run argv` kèm dấu `--`; Scope creep CPU benchmark do PR #26 đã merged độc lập). Tiếp thu và khắc phục triệt để 11 điểm kỹ thuật hợp lệ:
      1. Đóng gói đầy đủ `code/main.py`, `code/run_gui.sh`, và toàn bộ 20 vector icons SVG `code/assets/` vào kịch bản nộp bài `build_submit_package.py`.
      2. Sửa bộ lọc Layer 4 trong `verify_final.py` so sánh đường dẫn tương đối so với `BASE_DIR`, khôi phục kiểm toán 114 liên kết markdown trên 55 tệp.
      3. Mở ngoại lệ `.gitignore` cho tệp hình ảnh biểu đồ `feature_importance_top15.png`.
      4. Sửa lỗi số học đếm lặp 6 bài test headers trong `README.md`, đồng bộ 120 passed, 1 skipped trên 121 tests.
      5. Hiện thực hóa chức năng Tạm dừng thực sự: thêm `pause()`, `resume()`, `@property is_paused`, và khóa giao diện không bị gói tin đè trong `popup_window.py`.
      6. Chuyển thao tác chặn IP tường lửa sang chạy bất đồng bộ qua background thread trong `popup_window.py` tránh đơ giao diện người dùng.
      7. Tối ưu bảng điều tra `forensic_window.py`: đổi sang `Interactive` resize và chỉ chèn dòng thỏa bộ lọc thay vì xóa dựng lại cả bảng `O(N²)`.
      8. Neo vị trí Pop-up theo hình học khay hệ thống `tray.geometry()` trong `app_controller.py`.
      9. Kết nối tín hiệu `settings_saved` từ `SettingsWindow` để cập nhật ngưỡng nhạy cảm và cấu hình card mạng.
      10. Phát hiện quét cổng đơn gói (Half-Open SYN Scan) khi luồng hết hạn (`tot_pkts < 2 and is_expiring and syn_flag_cnt > 0`).
      11. Bổ sung rate-limiting 3.0s theo IP và nới lỏng cửa sổ drop quá hạn từ 5s lên 15s trong `notification.py`, loại bỏ hoàn toàn hiện tượng Alert Starvation.
      12. Giới hạn `packet_times: Deque[float] = deque(maxlen=64)` trong `flow_record.py`, triệt tiêu rò rỉ RAM và hạ độ phức tạp IAT về `O(1)`.
      13. Bổ sung lệnh tường lửa IPv6 cho macOS (`route add -inet6 ... ::1 -blackhole`), Windows và Linux trong `firewall_blocker.py`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Điểm khởi chạy `draft/edgeguard-app/main.py` hỗ trợ đầy đủ cả chế độ GUI (`--gui`) và CLI (`--cli`).
  - Script khởi chạy nhanh tiện ích macOS: `run_desktop_app.sh` tại thư mục gốc và `draft/edgeguard-app/run_gui.sh`.
  - Bộ 8 ảnh chụp màn hình kiểm định thị giác Retina 2x lưu trữ trực tiếp tại `docs/screenshots/` (được Git quản lý toàn diện):
    + `00_tray_popup_paused.png`: Trạng thái tạm dừng / chưa bật bảo vệ (Paused) với radar tĩnh xám chì và nút bật bảo vệ ngay.
    + `01_tray_context_menu.png`: Menu ngữ cảnh chuột phải native khay hệ thống (Mở Radar, Nhật Ký, Cài Đặt, Dừng Giám Sát, Thoát).
    + `02_tray_popup_secure.png`: Trạng thái an toàn (Secure) với radar xanh lục và thông số SLA RAM.
    + `03_tray_popup_monitoring.png`: Trạng thái giám sát (Monitoring) với radar hổ phách và card telemetry.
    + `04_tray_popup_alert.png`: Trạng thái cảnh báo (Alert) với phát hiện quét cổng từ 192.168.1.105 và nút chặn IP.
    + `05_forensic_window_flows.png`: Bảng điều tra pháp chứng 8 cột với phân loại thời gian thực và trích xuất CSV.
    + `06_settings_window.png`: Cửa sổ cài đặt hệ thống (chọn card mạng, ngưỡng nhạy cảm, auto-block IP, thông báo OS).
    + `07_tray_popup_dark_mode.png`: Giao diện tối (Dark Mode) tối ưu tương phản nền slate `#0F172A`.
  - Giao diện đồ họa PySide6: `src/ui/gui/popup_window.py`, `src/ui/gui/forensic_window.py`, `src/ui/gui/tray_icon.py`, `src/ui/gui/app_controller.py`.
  - Bộ vector assets SVG chuẩn mực tại `draft/edgeguard-app/assets/` (`icon_secure.svg`, `icon_monitoring.svg`, `icon_alert.svg`).
  - Module an ninh mạng & tường lửa: `src/ui/firewall_blocker.py`, `src/ui/tray_app.py`, `src/ui/threat_tracker.py`, `src/ui/notification.py`.
  - Kịch bản đóng gói PyInstaller độc lập tinh gọn: `scripts/build_desktop_app.py` với cấu hình loại trừ 11 thư viện nặng.
  - Bộ kiểm thử toàn diện: `tests/test_tray_app.py` (đã hợp nhất tinh gọn các ca kiểm thử đa luồng và burst), `tests/test_sniffer_buffer.py`, `tests/test_sniffer_headers.py`, `tests/test_gui_app.py`, `tests/test_firewall.py`.
  - Toàn bộ 8/8 yêu cầu hành động của Review Vòng 5 đã hoàn tất, đóng gói sẵn sàng cho quyết định nghiệm thu và merge của User.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Bộ kiểm thử tự động pytest: Đạt **120 passed, 1 skipped** trên tổng 121 test items (100% tỷ lệ pass khả dụng), 0 runtime error.
  - Khởi chạy ứng dụng GUI headless: `python3 main.py --gui --simulate --duration 1.0` hoàn thành exit code 0.
  - Khởi chạy ứng dụng CLI console: `python3 main.py --cli --simulate --duration 1.0` hoàn thành exit code 0.
  - Kiểm định 7 tầng `python3 verify_final.py`: Đạt **100% CHECKS PASSED trên cả 7 tầng**.
  - Kiểm toán cú pháp và tài liệu `python3 scripts/doc_scout.py`: 0 em-dash, 0 raw LaTeX dollar.
  - Mức tiêu thụ bộ nhớ RAM: Delta RSS đạt **6.59 MB** (đáp ứng nghiêm ngặt cam kết SLA nhúng <= 10.0 MB).
  - Độ trễ phản hồi cảnh báo: Đạt **0.055 ms** (đáp ứng nghiêm ngặt cam kết SLA < 50 ms).
  - Trạng thái PR #25: Đã hợp nhất vào nhánh `main` (Merged `ea304d4`, 19/11/2026; các ảnh chụp màn hình sau đó tiếp tục được cập nhật thành 9 tệp `01..09` tại `docs/screenshots/`).

---

### 🟢 Ngày 18/11/2026: PR #24 - Add PR 23 Entry to Progress Log and Sync Expected PR Count
* **Mã PR & Issue:** PR #24 (nhánh `docs/progress-log-pr23`) - Merged 17:16:41Z (Squash and Merge, commit `83b1331`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3 / Quản trị tài liệu tiến độ học thuật & Kiểm toán hệ thống
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini PR Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Bổ sung entry chi tiết của PR #23 (Phase 04 - Lượng tử hóa INT8 động và sửa chuẩn hóa số âm) vào nhật ký tiến độ học thuật `docs/progress-log.md` theo yêu cầu trong review của anh Thanh.
  - Đồng bộ hóa công cụ kiểm định tự động `scripts/verify_progress_log.py` để công nhận mốc 23 PRs hợp nhất.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Bùi Thị Mỷ Cẩm hoàn thiện entry PR #23 ghi nhận toàn diện 8 trường thông tin bắt buộc, đối soát chặt chẽ với báo cáo số liệu `reports/phase04_int8_quantization.json`.
  - Cập nhật biến `EXPECTED_MERGED_PRS` trong `scripts/verify_progress_log.py` từ `range(1, 23)` lên `range(1, 24)` và bổ sung trọng số ưu tiên `23: 230` vào `PR_SAME_DAY_RANK`.
  - Gemini PR Code Reviewer đánh giá tự động trên commit `83b1331` và đưa ra khuyến nghị APPROVE với nhận định hệ thống kiểm định SSOT Guard hoạt động chính xác.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp `docs/progress-log.md` bổ sung entry PR #23 chuẩn quy cách, đảo ngược thời gian.
  - Tệp `scripts/verify_progress_log.py` mở rộng phạm vi kiểm định lên 23 PRs.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Chạy `scripts/verify_progress_log.py`: PASSED, xác thực 23 PRs đúng thứ tự thời gian đảo ngược.
  - Chạy bộ kiểm định 7 tầng `verify_final.py`: 100% Passed; `scripts/doc_scout.py --test`: 8/8 tests pass.
  - Chạy `pytest` trên `main` sau merge đạt 64 passed (7 test baseline skip do thiếu PyTorch, tổng 71 khớp README).
  - CI GitHub Actions: `Doc Scout & SSOT Guard` và `Gemini PR Code Review` đều đạt SUCCESS.

---

### 🟢 Ngày 18/11/2026: PR #23 - Quantize Baseline to Dynamic INT8 and Fix Negative Feature Normalization
* **Mã PR & Issue:** PR #23 (nhánh `feat/phase-04-int8-quantization`) - Merged 16:42:43Z (Squash and Merge, commit `235f4d7`), không có Issue liên kết
* **Thuộc Sprint & Phase:** Sprint 3 / Phase 04 (INT8 Quantization and ONNX Export - Nghiệm thu sớm hơn lịch Tuần 5) & Phase 02 (sửa chuẩn hóa số âm) & bàn giao yêu cầu cho Phase 06
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Lượng tử hóa mô hình Baseline FP32 sang INT8 trên ONNX Runtime CPU, xuất `models/edgeguard_int8.onnx` và chứng minh bằng đo đạc thực tế thay vì lý thuyết.
  - Đánh giá thêm trên 108,611 luồng CIC-IDS2017 chưa dùng khi huấn luyện, bên cạnh tập holdout 400 mẫu.
  - Bàn giao cho Phase 06 các ràng buộc rút ra từ thực nghiệm: lớp lệch, ngưỡng cảnh báo và cách gọi mô hình.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Bản đầu của PR (16/11) chọn lượng tử hóa tĩnh QDQ. Trong lúc kiểm tra độ phụ thuộc kích thước batch, phát hiện 10 luồng BENIGN có giá trị âm do lỗi đo của CICFlowMeter (tới -1.93e8) đi vào mô hình; recall của bản dynamic tụt từ 0.9870 (batch 1) xuống 0.8937 (batch 64) và 0.2115 (batch 4096).
  - Sửa `normalize_vector` trong `src/features/flow_extractor.py` (`NEGATIVE_FLOOR = -1.0`, cắt giá trị < -1 về -1), đồng bộ `edge_log1p` trong `scripts/run_feature_ablation.py`; huấn luyện lại FP32 cho `edgeguard_fp32.onnx` trùng từng byte với bản trước.
  - Sau khi sửa, hai lý do chọn static ("kết quả không phụ thuộc batch" và "báo nhầm ít hơn") không còn đứng vững; đổi mặc định sang dynamic `QUInt8` sau 4 thí nghiệm so sánh trong notebook (ngưỡng xác suất, luồng `nmap -sS` dựng bằng Scapy, độ nhạy hiệu chỉnh, lệch phân phối giả lập).
  - Gemini Code Reviewer chạy trên commit `9b775ee` khuyến nghị APPROVE, nhưng phần tổng quan của bot vẫn mô tả "INT8 tĩnh QDQ" trong khi bản được merge là dynamic.
  - Đặng Chí Thanh APPROVE ngày 18/11 sau khi chạy độc lập 4 kịch bản (đầu vào cực đoan, bất biến batch, 10,000 lượt suy luận, kiểm tra toán tử ONNX), nghiệm thu Phase 04 và yêu cầu cập nhật nhật ký này.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Mô hình `draft/edgeguard-app/models/edgeguard_int8.onnx` (15.61 KB, trọng số `uint8` còn 7,868 B so với 30,408 B của FP32, giảm 3.86x) và báo cáo `draft/edgeguard-app/reports/phase04_int8_quantization.json`.
  - Pipeline `scripts/quantize_int8.py`, `scripts/int8_dataset.py`, `scripts/int8_runtime.py`, `scripts/int8_evaluation.py`.
  - Bộ test `tests/test_quantization.py`, `tests/test_quantization_pipeline.py` và notebook đã thực thi `notebooks/04_post_training_quantization_int8.ipynb`.
  - Plan Phase 04 chuyển `passed`; plan Phase 06 thêm yêu cầu gọi mô hình từng luồng (batch 1) và gộp cảnh báo theo IP nguồn; `README.md` và tài liệu kiến trúc đồng bộ số liệu.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Holdout 400 mẫu: accuracy 98.50%, F1 0.9851, đồng thuận nhãn với FP32 100%; tập mở rộng 108,611 luồng: đồng thuận nhãn 99.97%, recall 0.9870 (theo báo cáo JSON của PR).
  - Độ trễ median 0.0268 ms/luồng so với 0.0156 ms của FP32: INT8 dynamic không nhanh hơn FP32 trên mô hình nhỏ này, lợi ích đo được là dung lượng trọng số.
  - `pytest` đạt 71/71 theo README (anh Thanh chạy độc lập: 70 passed, 1 skipped do thiếu CSV CIC thô); chạy lại trên `main` sau merge tại máy tác giả: 64 passed, 7 test huấn luyện baseline bị bỏ qua do môi trường không có PyTorch.
  - CI của PR: Doc Scout & SSOT Guard và Gemini PR Code Review đều SUCCESS.

---

### 🟢 Ngày 15/11/2026: PR #22 - Standardize Progress Log Schema and Implement Dedicated Verification Suite (Đã Nghiệm Thu - Merged)
* **Mã PR & Issue:** PR #22 (nhánh `refactor/standardize-progress-log-schema`) - Closes #22
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 08 (Automated Testing and Verification) & Chuẩn hóa nhật ký tiến độ học thuật
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Chuyển đổi toàn diện cấu trúc tài liệu tiến độ từ bảng checklist tuần tĩnh sang mô hình Event Log / PR Lifecycle đảo ngược thời gian (Reverse Chronological).
  - Xây dựng script kiểm định chuyên biệt `scripts/verify_progress_log.py` dưới 200 dòng để bảo đảm chất lượng tài liệu học thuật theo quy chuẩn UIT.
  - Tích hợp kiểm toán nhật ký tiến độ vào bộ kiểm định 7 tầng `verify_final.py` tại Layer 3 và Layer 7.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Tái cấu trúc 21 Pull Requests đã nghiệm thu cùng 2 mốc khởi tạo sơ khởi Buổi 1 và Buổi 2 theo cấu trúc 8 trường thông tin bắt buộc.
  - Thiết lập ma trận thứ tự merge theo thời gian thực (PR merge sau nằm trên PR merge trước trong cùng một ngày).
  - Tích hợp kiểm toán 0 em-dash (gạch ngang dài), 0 raw LaTeX dollar, và kiểm tra độ phủ toàn diện `EXPECTED_MERGED_PRS`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp nhật ký tiến độ chuẩn hóa `docs/progress-log.md`.
  - Bộ kiểm định chuyên biệt `scripts/verify_progress_log.py` (dưới 200 dòng).
  - Tích hợp kiểm toán schema vào `verify_final.py` (Layer 2 và Layer 3).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 scripts/verify_progress_log.py` đạt 100% PASSED (xác thực 22 PRs và thứ tự thời gian đảo ngược).
  - `python3 verify_final.py` đạt 100% PASSED (7/7 layers passed, 52/52 unit tests passed).
  - `python3 scripts/doc_scout.py --test` đạt 100% PASSED (8/8 empirical self-tests passed).

---

### 🟢 Ngày 14/11/2026: PR #21 - Retrain Baseline on 13 Features, Fix Live Feature Skew, and Add Week 4 Report
* **Mã PR & Issue:** PR #21 (nhánh `docs/cam-weekly-report-week-04`) - Merged 17:58:51Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 02 (Feature Engineering) & Phase 03 (Baseline Model FP32)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Huấn luyện lại mô hình Baseline FP32 trên 13 đặc trưng cốt lõi (loại bỏ `syn_flag_cnt` và `ack_flag_cnt` do phân bố cờ TCP trong tập CIC-IDS2017 bị lệch so với `FlowExtractor` thời gian thực).
  - Khắc phục sai lệch đặc trưng (feature skew) khi quét `nmap -sS` trực tiếp tại card mạng khiến mô hình không phát hiện được tấn công.
  - Biên soạn và nộp Báo cáo tiến độ Tuần 4 (`3.4-bao-cao-tuan-4.md`).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Đặng Chí Thanh phát hiện lỗi packet sniffer truyền sai độ dài payload tầng 4 thay cho độ dài gói IP khiến recall thực tế rớt xuống 0.585 và luồng `nmap -sS` chỉ có xác suất 0.005.
  - Hiệu chỉnh `PacketSniffer` trích xuất độ dài payload tầng 4 và `FlowExtractor` tính `down_up_ratio` bằng phép chia nguyên khớp chuẩn CICFlowMeter.
  - Bổ sung bộ kiểm thử hồi quy luồng trực tiếp `draft/edgeguard-app/tests/test_live_pipeline_regression.py` nâng toàn bộ test suite lên 52 tests passed.
  - Biên dịch Báo cáo tuần 4 ra tệp Word `docs/weekly-reports/3.4-bao-cao-tuan-4.docx` chuẩn UIT.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Mô hình cập nhật `draft/edgeguard-app/models/edgeguard_fp32.onnx` (7,602 tham số, 31.66 KB).
  - Báo cáo so sánh đối chứng `draft/edgeguard-app/reports/phase03_feature_set_comparison.json`.
  - Script đối chứng `compare_feature_sets.py` và bộ test `test_live_pipeline_regression.py`.
  - Tệp Báo cáo tiến độ Tuần 4: `docs/academic/3.4-bao-cao-tuan-4.md` và `docs/weekly-reports/3.4-bao-cao-tuan-4.docx`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Mô hình 13 đặc trưng đạt Accuracy 98.50%, F1 0.9851; giữ nguyên PortScan Recall 0.99 khi thay đổi cờ TCP.
  - Bộ kiểm thử pytest đạt 52/52 passed 100% trong 11.97 giây; phát hiện chính xác luồng quét cổng `nmap -sS`.

---

### 🟢 Ngày 13/11/2026: PR #20 - Update Sprint Progress, Sync Live Test Baseline, and Enforce README Sync Gate
* **Mã PR & Issue:** PR #20 (nhánh `docs/sync-readme-progress-and-agents-gate`) - Merged 17:35:14Z
* **Thuộc Sprint & Phase:** Sprint 2 / Quản trị tiến độ SSOT & Cổng thông tin README
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Khắc phục triệt để hiện tượng Code-to-Doc Drift trên cổng thông tin `README.md` sau khi hoàn tất nghiệm thu Phase 03 và tích hợp bộ kiểm thử suy luận CPU On-Device (PR #17, #18, #19).
  - Bổ sung quy định bắt buộc `Mandatory README Progress Sync Gate (Zero Doc-Drift)` vào tài liệu vận hành `AGENTS.md` theo chuẩn học thuật UIT.
  - Cập nhật huy hiệu trạng thái, chỉ số kiểm thử thực tế và đồng bộ tiến độ thời gian thực của nhóm.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Rà soát toàn bộ các mốc tiến độ trên `README.md`, cập nhật huy hiệu `Tests: 45/45 passed` và `Phases: 5/12 Passed` trên thanh tiêu đề dự án.
  - Bổ sung chi tiết kiểm thử: 10 inference ONNX CPU, 8 sniffer & ring buffer, 7 flow extractor 15 chiều, 5 feature ablation, 6 environment, 3 dataset integrity, 6 baseline training.
  - Cập nhật quy chế làm việc trong `.agents/rules/work-rules.md` ràng buộc trách nhiệm đồng bộ `README.md` mỗi khi hoàn thành phase hoặc merge PR lớn.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Cập nhật `README.md`, `AGENTS.md`, `.agents/rules/work-rules.md`.
  - Đồng bộ số liệu kiểm thử thực tế 45/45 tests passed.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - `python3 verify_final.py` đạt 7/7 layers passed 100%.
  - 45/45 unit tests passed; không có bất kỳ mâu thuẫn số liệu nào giữa README và mã nguồn.

---

### 🟢 Ngày 11/11/2026: PR #16 - Add Week 3 Progress Report
* **Mã PR & Issue:** PR #16 (nhánh `docs/cam-weekly-report-week-03`) - Merged 13:25:21Z
* **Thuộc Sprint & Phase:** Sprint 2 / Báo cáo học thuật định kỳ Tuần 3
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Soạn thảo và hoàn thiện Báo cáo tiến độ Tuần 3 phản ánh khối lượng công việc thực tế gồm trích xuất đặc trưng 15 chiều, bộ bắt gói Scapy, huấn luyện mạng 1D-CNN và hiệu chỉnh DOI tài liệu tham khảo.
  - Tải báo cáo lên Google Drive theo quy định của giảng viên phụ trách học phần.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Bổ sung bảng đối chứng kết quả thực nghiệm mô hình 1D-CNN Baseline FP32 (Accuracy 98.75%, F1 0.9876, kích thước 35.66 KB).
  - Tích hợp số liệu đo kiểm độ trễ bóc tách gói (~0.02 ms/gói) và trích xuất đặc trưng (~0.03 ms/luồng).
  - Biên dịch tệp báo cáo ra định dạng Word chuẩn UIT tại `docs/weekly-reports/3.3-bao-cao-tuan-3.docx`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Báo cáo tiến độ Tuần 3 dạng Markdown: `docs/academic/3.3-bao-cao-tuan-3.md`.
  - Tệp Word chuẩn UIT: `docs/weekly-reports/3.3-bao-cao-tuan-3.docx`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm toán liên kết và định danh sinh viên qua `doc_scout.py` passed 100%.
  - Nộp báo cáo đúng hạn vào thư mục Google Drive chính thức của lớp.

---

### 🟢 Ngày 11/11/2026: PR #19 - Implement ONNX CPU Inference Test Suite and Close Phase 03 Baseline Model Training
* **Mã PR & Issue:** PR #19 (nhánh `feat/phase-03-thanh-inference-tests-and-close`) - Merged 12:26:46Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 03 (Baseline Model Training FP32 - Nghiệm thu)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Codex Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Xây dựng bộ kiểm thử suy luận CPU On-Device cho mô hình 1D-CNN Baseline FP32 trên ONNX Runtime, kiểm định nghiêm ngặt thời gian thực thi, RAM và độ chính xác holdout độc lập để đóng hoàn tất Phase 03.
  - Bảo đảm mô hình do Bùi Thị Mỷ Cẩm huấn luyện ở PR #17 đáp ứng mọi chỉ tiêu kỹ thuật On-Device.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Tách nhỏ module `test_inference.py` (195 dòng) và `inference_helpers.py` (58 dòng) tuân thủ quy tắc tệp dưới 200 dòng.
  - Khắc phục lỗ hổng CI bằng cách thu hẹp `pytest.importorskip("onnx")` chỉ áp dụng cho kiểm tra graph, giúp 9/10 tests suy luận chạy độc lập khi thiếu gói `onnx`.
  - Bổ sung đo mức tăng RAM native qua tiến trình con `psutil` (đạt 6.33 MB < 10.0 MB mục tiêu).
  - Sửa bộ lọc `verify_final.py` Layer 5 hiển thị đầy đủ ca passed trên GitHub Actions.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Bộ kiểm thử suy luận: `draft/edgeguard-app/tests/test_inference.py` và `tests/inference_helpers.py`.
  - Cập nhật tài liệu nghiệm thu `plans/edgeguard-nids-full-submit/phase-03-baseline-model-training-fp32.md` sang PASSED.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - 10/10 test suy luận passed; độ trễ trung vị đơn luồng đạt 0.0073 ms/luồng; RSS tăng ~6.33 MB; toàn suite đạt 45/45 tests passed.

---

### 🟢 Ngày 11/11/2026: PR #17 - Train 1D-CNN Baseline FP32 and Export ONNX Model for Phase 03
* **Mã PR & Issue:** PR #17 (nhánh `feat/phase-03-cam-baseline-cnn`) - Merged 10:46:57Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 03 (Baseline Model Training FP32)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thiết kế và huấn luyện kiến trúc mạng nơ-ron tích chập 1 chiều (1D-CNN) Baseline FP32 trên tập dữ liệu chuẩn CIC-IDS2017 cân bằng 2,000 mẫu.
  - Xuất sang mô hình ONNX phục vụ suy luận biên với kích thước tối ưu dưới 100 KB.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng kiến trúc Conv1D gồm 2 lớp tích chập (16 và 32 filters, kernel size 3) kèm BatchNorm, ReLU, Dropout 0.3 và GlobalAveragePooling1D.
  - Huấn luyện 20 epochs với Adam optimizer, learning rate 0.001, early stopping.
  - Xuất mô hình ONNX `edgeguard_fp32.onnx` kích thước 35.66 KB với dynamic batching `['batch', 15]`.
  - Lưu kết quả huấn luyện định lượng vào `reports/phase03_baseline_fp32_metrics.json`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Script huấn luyện: `draft/edgeguard-app/scripts/train_baseline_fp32.py`.
  - Mô hình ONNX: `draft/edgeguard-app/models/edgeguard_fp32.onnx`.
  - Báo cáo số liệu thực nghiệm: `draft/edgeguard-app/reports/phase03_baseline_fp32_metrics.json`.
  - Bộ kiểm thử huấn luyện: `draft/edgeguard-app/tests/test_train_baseline.py` (6 tests).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Huấn luyện đạt Accuracy 98.75%, F1-score 0.9876 (vượt chỉ tiêu ≥ 98.0%); kích thước 35.66 KB (< 100 KB); độ trễ suy luận 0.034 ms/luồng.

---

### 🟢 Ngày 11/11/2026: PR #18 - Reconcile 7-Week Academic Schedule, Align Phase 03 Empirical Model Metrics and Audit Documentation Integrity
* **Mã PR & Issue:** PR #18 (nhánh `docs/reconcile-sprint-timeline-with-academic-schedule`) - Merged 09:09:08Z
* **Thuộc Sprint & Phase:** Sprint 2 / Khung thời gian học thuật & Báo cáo tiến độ
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Điều chỉnh toàn diện tiến trình 4 Sprint đồng bộ với kế hoạch học thuật 7 tuần chính thức (21/10 - 08/12/2026) theo đề cương đã phê duyệt, loại bỏ triệt để các mốc 10 tuần cũ gây sai lệch.
  - Cập nhật số liệu mô hình 1D-CNN Baseline FP32 thực tế từ PR #17 vào kế hoạch SSOT.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Hiệu chỉnh thời gian các Sprint: Sprint 1 (Tuần 1-2), Sprint 2 (Tuần 3-4), Sprint 3 (Tuần 5), Sprint 4 (Tuần 6-7).
  - Rà soát 5 tệp kế hoạch học thuật và đồng bộ các mốc kiểm tra Moodle và buổi học MS Teams.
  - Khắc phục Code-to-Doc Drift trên `docs/academic/` và `plans/`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Cập nhật `plans/edgeguard-nids-full-submit/plan.md`.
  - Đồng bộ `docs/academic/1-de-cuong-chi-tiet.md` và `docs/academic/2-ke-hoach-thuc-hien.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm tra liên kết toàn diện qua `check_layer_4_markdown_links()` đạt 100% passed (87 links); không còn vết tích 10 tuần.

---

### 🟢 Ngày 10/11/2026: PR #15 - Reconcile Progress Drift and Synchronize 15-Dim Feature Specs Across Plans and Readme
* **Mã PR & Issue:** PR #15 (nhánh `docs/audit-and-reconcile-ssot-progress-drift`) - Merged 18:12:31Z
* **Thuộc Sprint & Phase:** Sprint 2 / Kiểm toán Code-to-Doc Drift & Đồng bộ 15 đặc trưng
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Xử lý dứt điểm hiện tượng Code-to-Doc Drift trên toàn bộ 45 tệp tài liệu và mã nguồn.
  - Chuẩn hóa không gian 15 đặc trưng luồng mạng và nâng cấp công cụ `verify_final.py` lên 7 tầng kiểm định.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Nâng cấp `verify_final.py` bổ sung Layer 7 kiểm toán tính toàn vẹn vật lý của các artifact và kiểm tra cú pháp Mermaid Gantt chart.
  - Đồng bộ danh mục 15 đặc trưng giữa `docs/edge-nids-architecture.md`, `src/config.py` và `plans/`.
  - Khắc phục các cảnh báo liên kết tương đối bị hỏng.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Nâng cấp `verify_final.py` lên 7 tầng kiểm định.
  - Đồng bộ hóa 45 tệp tài liệu và cấu hình đặc trưng mạng.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Chạy `verify_final.py` đạt 7/7 tầng PASSED; loại bỏ hoàn toàn các sai lệch đặc trưng giữa code và docs.

---

### 🟢 Ngày 10/11/2026: PR #14 - Synchronize Detailed Proposal Word Document with Formatted Drive Layout
* **Mã PR & Issue:** PR #14 (nhánh `docs/sync-detailed-proposal-docx-layout`) - Merged 16:59:40Z
* **Thuộc Sprint & Phase:** Sprint 2 / Đồng bộ bố cục Word Đề cương chi tiết
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Đồng bộ bố cục và định dạng tệp Word Đề cương chi tiết `1_de_cuong_chi_tiet.docx` theo đúng mẫu phân phối trên Google Drive của ThS. Phan Đình Duy.
  - Đáp ứng quy chuẩn xuất bản học thuật UIT (Times New Roman 13pt, dãn dòng 1.3, lề 2-2-3-2 cm).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Căn chỉnh lề trang, phông chữ, định dạng tiêu đề Heading 1, 2, 3 và bảng biểu header Deep Navy.
  - Cập nhật nội dung đồng bộ với bản Markdown tại `docs/academic/1-de-cuong-chi-tiet.md`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp Word `docs/academic/1_de_cuong_chi_tiet.docx` chuẩn Google Drive layout.
  - Đồng bộ tệp Markdown tương ứng.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm tra định dạng OpenXML qua script kiểm toán; tải lên thư mục Google Drive nhóm thành công.

---

### 🟢 Ngày 10/11/2026: PR #13 - Add Feature Ablation Study and TCP Flag Robustness Check for Phase 02
* **Mã PR & Issue:** PR #13 (nhánh `feat/phase-02-cam-feature-ablation`) - Merged 11:25:07Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 02 (Feature Engineering and Pipeline - Nghiệm thu)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thực hiện nghiên cứu Feature Ablation Study định lượng trên 3 không gian đặc trưng (78-D gốc, 15-D EdgeGuard và 13-D bỏ cờ TCP).
  - Kiểm thử độ bền cờ TCP Stress Test để hoàn tất đóng Phase 02.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng `draft/edgeguard-app/scripts/run_feature_ablation.py` huấn luyện Random Forest đối chứng.
  - Viết bộ kiểm thử `draft/edgeguard-app/tests/test_feature_ablation.py` (5/5 tests passed).
  - Đóng Phase 02 sang PASSED trong kế hoạch triển khai.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Script nghiên cứu: `draft/edgeguard-app/scripts/run_feature_ablation.py`.
  - Báo cáo số liệu: `draft/edgeguard-app/reports/phase02_feature_ablation_report.json`.
  - Bộ test: `draft/edgeguard-app/tests/test_feature_ablation.py` (5 tests).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Bộ 15 đặc trưng đạt Random Forest F1 0.9955 (so với 78-D đạt 0.9980), giảm 80.8% chiều dữ liệu nhưng duy trì 99.7% hiệu năng.

---

### 🟢 Ngày 10/11/2026: PR #12 - Replace Unverifiable Proposal References With DOI-Checked Sources
* **Mã PR & Issue:** PR #12 (nhánh `docs/cam-fix-proposal-references`) - Merged 11:22:22Z
* **Thuộc Sprint & Phase:** Sprint 2 / Chuẩn hóa tài liệu tham khảo học thuật
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Rà soát và thay thế toàn bộ các trích dẫn tài liệu tham khảo không thể xác minh trong Đề cương chi tiết bằng 6 công trình học thuật có mã định danh DOI đối chiếu trực tiếp trên IEEE và ScitePress.
  - Đảm bảo tính trung thực và chuẩn mực học thuật UIT.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Tra cứu và kiểm định DOI cho 6 bài báo quốc tế về TinyML, Edge NIDS và tối ưu hóa lượng tử hóa mô hình.
  - Cập nhật danh mục tài liệu tham khảo tại `docs/academic/1-de-cuong-chi-tiet.md` và `docs/topic-proposal.md`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Danh mục 6 tài liệu tham khảo chuẩn DOI được tích hợp vào toàn bộ hồ sơ học thuật.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Xác thực 100% đường dẫn DOI giải quyết thành công qua HTTP/HTTPS (200 OK).

---

### 🟢 Ngày 10/11/2026: PR #11 - Implement Scapy Packet Sniffer and Thread-Safe Ring Buffer for EdgeGuard NIDS
* **Mã PR & Issue:** PR #11 (nhánh `feat/phase-05-thanh-scapy-sniffer`) - Merged 11:15:47Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 05 (Scapy Sniffer and Engine - Hoàn thành sớm)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Triển khai sớm module bắt gói Scapy Packet Sniffer đa luồng kèm bộ đệm vòng luồng an toàn (Thread-Safe Ring Buffer) dung lượng 1,000 gói tin, phục vụ phân tích lưu lượng mạng thời gian thực.
  - Đảm bảo không nghẽn luồng xử lý và hoạt động ổn định ở chế độ Zero-Privilege.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng `src/capture/sniffer.py` tích hợp `PacketRingBuffer` và `PacketSniffer` chạy bất đồng bộ qua thread daemon.
  - Bổ sung cơ chế xử lý lỗi quyền truy cập thô (Raw Socket Zero-Privilege Fallback).
  - Xây dựng bộ kiểm thử `tests/test_sniffer.py` với 8 ca kiểm thử chuyên sâu.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Module bắt gói: `draft/edgeguard-app/src/capture/sniffer.py`.
  - Bộ kiểm thử: `draft/edgeguard-app/tests/test_sniffer.py` (8 tests).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - 8/8 tests passed; tốc độ bóc tách trung bình ~0.02 ms/gói; bộ đệm vòng an toàn tuyệt đối khi đầy tải.

---

### 🟢 Ngày 10/11/2026: PR #10 - Implement 15-Dim On-Device Flow Extractor and Log1p Normalization Pipeline
* **Mã PR & Issue:** PR #10 (nhánh `feat/phase-02-thanh-flow-extractor`) - Merged 11:08:22Z
* **Thuộc Sprint & Phase:** Sprint 2 / Phase 02 (Feature Engineering and Pipeline)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Xây dựng module trích xuất 15 đặc trưng luồng mạng On-Device thời gian thực và pipeline chuẩn hóa `log1p` chống sai lệch phân bố dữ liệu lớn.
  - Đáp ứng khế ước đặc trưng định nghĩa trong kiến trúc EdgeGuard NIDS.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Cài đặt `FlowExtractor` tại `src/features/flow_extractor.py` bóc tách 5-tuple, thống kê độ dài gói, khoảng thời gian IAT và cờ TCP.
  - Tích hợp chuẩn hóa `log1p` xử lý an toàn giá trị âm -1 của `init_bwd_win_byts`.
  - Xây dựng bộ kiểm thử `tests/test_feature_extraction.py` với 7 ca kiểm thử.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Module trích xuất đặc trưng: `draft/edgeguard-app/src/features/flow_extractor.py`.
  - Bộ test: `draft/edgeguard-app/tests/test_feature_extraction.py` (7 tests).
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - 7/7 tests passed; thời gian trích xuất trung bình ~0.03 ms/luồng; chuẩn hóa `log1p` chạy chính xác 100%.

---

### 🟢 Ngày 07/11/2026: PR #8 - Implement 7-Week Academic Implementation Schedule and Synchronize Official Excel Workbook
* **Mã PR & Issue:** PR #8 (nhánh `feat/academic-implementation-schedule`) - Merged 18:00:43Z
* **Thuộc Sprint & Phase:** Sprint 1 / Kế hoạch thực hiện 7 tuần & Bảng tính Excel
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Xây dựng Kế hoạch thực hiện 7 tuần chi tiết theo biểu mẫu học thuật của UIT và đồng bộ với bảng tính Excel chính thức nộp Google Drive.
  - Phân rã khối lượng công việc cho 2 thành viên theo tỷ lệ 50% - 50%.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Soạn thảo `docs/academic/2-ke-hoach-thuc-hien.md` phân rã công việc từng tuần cho 2 thành viên (50% - 50%).
  - Khởi tạo bảng tính `docs/academic/2-ke-hoach-thuc-hien.xlsx` với các công thức tính tiến độ tự động.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tài liệu Markdown: `docs/academic/2-ke-hoach-thuc-hien.md`.
  - Bảng tính Excel: `docs/academic/2-ke-hoach-thuc-hien.xlsx`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm toán liên kết và kiểm tra định dạng bảng tính mở thành công trên Excel, nộp vào Google Drive lớp.

---

### 🟢 Ngày 07/11/2026: PR #7 - Implement Detailed Academic Proposal for EdgeGuard NIDS
* **Mã PR & Issue:** PR #7 (nhánh `feat/academic-detailed-outline`) - Merged 17:48:40Z
* **Thuộc Sprint & Phase:** Sprint 1 / Đề cương chi tiết đồ án môn học
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Hoàn thiện toàn văn Đề cương chi tiết đồ án (7 mục chuẩn UIT) trình bày tổng quan đề tài, cơ sở lý thuyết, kiến trúc giải pháp, công nghệ On-Device và kế hoạch triển khai.
  - Chuẩn bị hồ sơ thẩm định chuyên môn của giảng viên hướng dẫn.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Bổ sung sơ đồ kiến trúc 3 lớp và luận chứng ưu thế của Edge AI không phụ thuộc Cloud API.
  - Tích hợp mục tiêu định lượng: Mô hình < 100 KB, F1 ≥ 98%, Latency < 2.0 ms.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp Đề cương chi tiết: `docs/academic/1-de-cuong-chi-tiet.md`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Đạt thẩm định nội dung học thuật, chuẩn bị biên dịch ra tệp Word nộp Google Drive.

---

### 🟢 Ngày 07/11/2026: PR #9 - Add Week 1 and Week 2 Progress Reports
* **Mã PR & Issue:** PR #9 (nhánh `docs/cam-weekly-reports-week-01-02`) - Merged 17:36:49Z
* **Thuộc Sprint & Phase:** Sprint 1 / Báo cáo học thuật định kỳ Tuần 1 và Tuần 2
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Soạn thảo và lưu trữ có hệ thống Báo cáo tiến độ Tuần 1 và Tuần 2 theo biểu mẫu chính thức của ThS. Phan Đình Duy.
  - Chuẩn hóa quy trình báo cáo tiến độ học thuật phục vụ đánh giá 20% quá trình.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Hoàn thiện `docs/academic/3.1-bao-cao-tuan-1.md` và `docs/academic/3.2-bao-cao-tuan-2.md`.
  - Xuất tệp Word tương ứng tại `docs/weekly-reports/3.1-bao-cao-tuan-1.docx` và `3.2-bao-cao-tuan-2.docx`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Bộ đôi báo cáo tuần 1 và 2 dạng Markdown và Word.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Tải lên Google Drive lớp đúng hạn, kiểm tra tính toàn vẹn định dạng.

---

### 🟢 Ngày 07/11/2026: PR #6 - Scaffold Academic Documentation Structure and Establish SSOT Guidelines
* **Mã PR & Issue:** PR #6 (nhánh `feat/academic-detailed-proposal`) - Merged 16:02:13Z
* **Thuộc Sprint & Phase:** Sprint 1 / Khung tài liệu học thuật & SSOT
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thiết lập khung thư mục học thuật tập trung `docs/academic/` và ban hành các hướng dẫn SSOT chống phân tán tài liệu trong kho lưu trữ.
  - Phân định rõ trách nhiệm tài liệu giữa giảng viên, sinh viên và tác tử AI.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng tài liệu định hướng tại `docs/academic/README.md`.
  - Phân định rõ tài liệu mã nguồn (code) và tài liệu nộp nợ môn học (deliverables).
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Cấu trúc thư mục `docs/academic/` cùng các tệp chỉ dẫn vận hành.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Quét tính hợp lệ liên kết qua `check_layer_4_markdown_links()` đạt chuẩn 100%.

---

### 🟢 Ngày 06/11/2026: PR #4 - Establish Academic Reporting Plan and Integrate Course Drive Synchronization
* **Mã PR & Issue:** PR #4 (nhánh `feat/academic-reporting-and-drive-sync`) - Merged 08:14:05Z
* **Thuộc Sprint & Phase:** Sprint 1 / Kế hoạch báo cáo học thuật & Đồng bộ Google Drive
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & ThS. Phan Đình Duy
* **Khởi đầu & Động lực (Initial Scope):**
  - Thiết lập kế hoạch báo cáo học thuật chạy song song với luồng kỹ thuật, lưu trữ các biểu mẫu chính thức của GVHD vào `docs/templates/`.
  - Phân định rõ ranh giới giữa cấu trúc kế hoạch (Planning) và thực thi (Execution).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Phân tách kế hoạch thành 5 phase bám sát chỉ đạo tại Buổi 3 trên lớp.
  - Thiết lập quy trình đồng bộ tự động giữa GitHub và Google Drive.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Kế hoạch `plans/edgeguard-nids-academic-reporting-and-drive-sync/` và thư mục `docs/templates/`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm toán liên kết và đối chiếu các biểu mẫu Word/Excel của GVHD.

---

### 🟢 Ngày 06/11/2026: PR #5 - Align Repository Links and Layout Header to CE340-Team06-EdgeGuard-NIDS
* **Mã PR & Issue:** PR #5 (nhánh `fix/align-repo-name-team06`) - Merged 04:52:31Z
* **Thuộc Sprint & Phase:** Sprint 1 / Chuẩn hóa định danh repository
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Căn chỉnh đồng bộ toàn bộ liên kết URL và tiêu đề repository sang tên chính thức `CE340-Team06-EdgeGuard-NIDS` theo danh sách phân nhóm của khoa.
  - Tránh gãy liên kết khi truy cập từ portal môn học.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Cập nhật URL GitHub trong `README.md`, `AGENTS.md`, `BRAINSTORM.md` và các tệp cấu hình git submodule.
  - Sửa định dạng header bảng thông tin nhóm.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Các liên kết repo trỏ chính xác về `uit-25730067-chithanh/CE340-Team06-EdgeGuard-NIDS`.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm tra truy cập repository qua `gh repo view` thành công 100%.

---

### 🟢 Ngày 05/11/2026: PR #3 - Fix Mermaid Gantt Chart Syntax, Synchronize Real Progress, and Enforce Milestone CI Gate
* **Mã PR & Issue:** PR #3 (nhánh `fix/readme-mermaid-gantt-rich-display`) - Merged 08:37:07Z
* **Thuộc Sprint & Phase:** Sprint 1 / Sửa lỗi hiển thị sơ đồ Mermaid Gantt
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Khắc phục triệt để lỗi cú pháp phân tách dấu hai chấm (`:`) trong biểu đồ Mermaid Gantt trên `README.md` gây lỗi crash parser trên giao diện GitHub.
  - Đồng bộ hóa hiện trạng tiến độ thực tế theo Single Source of Truth (SSOT).
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Loại bỏ dấu hai chấm thừa trong nhãn các task, phục hồi 100% Rich Display cho `README.md`.
  - Điều chỉnh trạng thái Gantt chỉ đánh dấu `:done` cho Phase 00 và 01, chuyển Phase 03-11 về kế hoạch dự kiến.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Cú pháp sơ đồ Gantt hợp lệ và bảng tiến độ thực tế được đồng bộ.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Thẩm định cú pháp Mermaid thành công, giao diện GitHub render biểu đồ chuẩn xác.

---

### 🟢 Ngày 04/11/2026: PR #2 - Add Balanced CIC-IDS2017 PortScan Dataset and Close Phase 01
* **Mã PR & Issue:** PR #2 (nhánh `feat/phase-01-cam-dataset-profiling`) - Merged 13:23:42Z
* **Thuộc Sprint & Phase:** Sprint 1 / Phase 01 (Dataset Acquisition and Profiling - Nghiệm thu)
* **Tác giả (Author):** Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** Đặng Chí Thanh (MSSV: 25730067) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Thu thập tập dữ liệu quốc tế CIC-IDS2017 Friday PortScan (286,467 luồng gốc), trích xuất 2,000 mẫu cân bằng (1,000 Benign, 1,000 PortScan) trên 15 đặc trưng biên và đóng hoàn tất Phase 01.
  - Thay thế tập dữ liệu tổng hợp tạm thời bằng dữ liệu thực tế.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng `draft/edgeguard-app/scripts/prepare_dataset.py` tải và làm sạch dữ liệu.
  - Phân tích EDA chi tiết trong notebook `notebooks/01_eda_cicids2017_flow_analysis.ipynb`.
  - Phát hiện hiện tượng mất cân bằng cờ SYN (`syn_flag_cnt = 0`) và giá trị âm của `init_bwd_win_byts`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp dữ liệu `draft/edgeguard-app/data/processed/features_15_dim.csv` (0.16 MB, 0 NaN, 0 Inf).
  - Notebook EDA và đóng Phase 01 sang PASSED.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Kiểm toán 5/5 tiêu chí dữ liệu passed; kiểm tra tính toàn vẹn qua `test_dataset_integrity.py`.

---

### 🟢 Ngày 02/11/2026: PR #1 - Restructure 12-Phase Project Lifecycle, Establish SSOT Documentation, and Implement 6-Layer Verifier
* **Mã PR & Issue:** PR #1 (nhánh `refactor/restructure-12-phase-and-edgeguard-scaffold`) - Merged 13:40:13Z
* **Thuộc Sprint & Phase:** Sprint 1 / Phase 00 (Environment and Repository Scaffold - Nghiệm thu)
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067)
* **Người phản biện (Reviewer):** Bùi Thị Mỷ Cẩm (MSSV: 25730013) & Gemini Code Reviewer
* **Khởi đầu & Động lực (Initial Scope):**
  - Tái cấu trúc toàn diện repository theo kiến trúc Clean Architecture, thiết lập kế hoạch 12 Phase mô-đun, khởi tạo các tài liệu SSOT và xây dựng bộ kiểm định 6 tầng `verify_final.py`.
  - Chuẩn bị nền tảng phát triển xuyên suốt cho đề tài EdgeGuard NIDS.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Xây dựng cấu trúc kế hoạch 12 Phase tại `plans/edgeguard-nids-full-submit/`.
  - Tạo các tệp nòng cốt: `src/config.py`, `tests/test_environment.py`, `build_submit_package.py`.
  - Thiết lập GitHub Actions CI workflow `.github/workflows/ci-gates.yml`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Bộ khung mã nguồn `draft/edgeguard-app/`, kế hoạch 12 phase, bộ kiểm định 6 tầng, đóng Phase 00 sang PASSED.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - 6/6 tests môi trường passed, `verify_final.py` 6 tầng passed, đóng gói ZIP kiểm thử thành công.

---

### 🟢 Ngày 28/10/2026: Buổi 2 Moodle & Khởi Tạo Repository - Soạn Thảo Đề Xuất Đề Tài và Khởi Tạo Git
* **Mã PR & Issue:** Commit khởi tạo `e59f400` / Nộp bài tập Moodle Tuần 2
* **Thuộc Sprint & Phase:** Tiền đề án (Pre-Sprint) / Khởi tạo đề án & Topic Proposal
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067) & Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** ThS. Phan Đình Duy (Giảng viên hướng dẫn)
* **Khởi đầu & Động lực (Initial Scope):**
  - Soạn thảo bản tóm tắt đề tài 100 từ nộp Moodle Tuần 2 theo quy định học phần CE340 và khởi tạo kho lưu trữ GitHub ban đầu.
  - Xác lập ranh giới đề tài On-Device bảo vệ kết nối Wi-Fi tại card mạng.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Soạn thảo và hiệu chỉnh bản tóm tắt tại `docs/topic-proposal.md`, nhấn mạnh tính chất On-Device Inference và bảo mật tại card mạng Wi-Fi Cafe.
  - Đẩy commit đầu tiên lên GitHub bao gồm `README.md`, `AGENTS.md`, `BRAINSTORM.md` và khung đo độ trễ `scripts/measure_latency.py`.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Tệp `docs/topic-proposal.md` và repository GitHub được kích hoạt.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Nộp thành công bản tóm tắt đề tài trên hệ thống Moodle CE340 đúng hạn.

---

### 🟢 Ngày 21/10/2026: Buổi 1 Kickoff Trực Tiếp - Khảo Sát 10 Đề Tài Edge AI và Thống Nhất Đề Tài EdgeGuard NIDS
* **Mã PR & Issue:** Không áp dụng (Mốc khởi động trực tiếp tại Giảng đường Buổi 1)
* **Thuộc Sprint & Phase:** Tiền đề án (Pre-Sprint) / Khảo sát & Đăng ký đề tài
* **Tác giả (Author):** Đặng Chí Thanh (MSSV: 25730067) & Bùi Thị Mỷ Cẩm (MSSV: 25730013)
* **Người phản biện (Reviewer):** ThS. Phan Đình Duy (Giảng viên hướng dẫn)
* **Khởi đầu & Động lực (Initial Scope):**
  - Tham dự buổi khai giảng học phần CE340, tiếp thu yêu cầu đồ án Edge AI On-Device không phụ thuộc Cloud API, khảo sát ngân hàng 10 đề tài tiềm năng.
  - Tìm kiếm giải pháp AI biên bảo mật mạng không cần phần cứng cảm biến rời phức tạp.
* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**
  - Phân tích và loại bỏ các đề tài cần camera và cảm biến rời do khó triển khai thực tế trong khuôn khổ đồ án nhúng.
  - Thống nhất đăng ký đề tài EdgeGuard NIDS phát hiện PortScan tại card mạng Wi-Fi và phân công nhóm tỷ lệ 50% - 50%.
* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**
  - Thống nhất tên đề tài, vai trò nhóm và đăng ký với ThS. Phan Đình Duy.
* **Kiểm chứng thực nghiệm (Empirical Verification):**
  - Được GVHD chấp thuận đề tài và ghi nhận danh sách Nhóm 6.

---

## 📌 PHỤ LỤC: NHẬT KÝ TRUY VẾT CÁC PULL REQUESTS ĐÃ ĐÓNG (CLOSED PRS AUDIT TRAIL)

| Mã PR | Tiêu đề PR | Nhánh phát triển | Tác giả | Ngày đóng | Lý do đóng & Hướng giải quyết thay thế |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **PR #31** | `Finalize Extended Benchmark, Wilson Confidence Intervals, and Notebook 05` | `feat/phase-07-cam-ablation-benchmark` | Bùi Thị Mỷ Cẩm (`25730013`) | 24/11/2026 | Đóng chưa hợp nhất (Closed unmerged lúc 11:12:50Z) khi đang tách phần nghiên cứu thực nghiệm Phase 07; phân hệ Thanh được tách riêng tại PR #30 (Merged), còn phân hệ Cẩm (Notebook 05, Wilson CI 108,611 luồng, Decision Tree baseline) sẽ mở PR thay thế để hoàn thiện trước khi đóng Phase 07. |

> **Quy chế kiểm toán Phụ lục (Audit Protocol):**
> Tuyệt đối cấm đưa PR đã đóng chưa hợp nhất (như `PR #31`) vào danh mục sự kiện hợp lệ ở phần thân chính của nhật ký tiến độ.
