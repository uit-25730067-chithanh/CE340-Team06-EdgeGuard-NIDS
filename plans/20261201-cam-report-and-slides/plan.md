# Kế hoạch báo cáo đồ án Word và slide thuyết trình (Phase 09, Phase 10)

- **Học phần:** Trí tuệ nhân tạo cho hệ thống nhúng (CE340.G12.LT.TTNT), GVHD ThS. Phan Đình Duy
- **Nhóm:** Đặng Chí Thanh (25730067), Bùi Thị Mỷ Cẩm (25730013)
- **Hạn:** hoàn tất mọi sản phẩm trước 08/12/2026; báo cáo trước lớp đợt 1 ngày 09/12/2026
- **Lập ngày:** 01/12/2026, cập nhật 12/12/2026. **Trạng thái:** đã hoàn tất; báo cáo cuối kỳ (`docs/CE340_Bao_cao_do_an.docx/.pdf`) đã hợp nhất PR #53, bộ slide 18 trang (`draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx/.pdf`) đã bảo vệ Đợt 1 ngày `09/12/2026` (PR #52), và trọn bộ hồ sơ đã nộp lên Google Drive Nhóm 6.
- **Thay thế:** phân công, dung lượng, phân chương và tệp đầu ra của `plans/edgeguard-nids-full-submit/phase-09-academic-report-documentation.md` và `plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-03-final-thesis-report-uit.md` (khung chương khác biểu mẫu). Kế hoạch này theo đúng biểu mẫu của giảng viên, mức 30 - 70 trang và phân công Tuần 7 trong kế hoạch thực hiện đã nộp (`docs/academic/2-ke-hoach-thuc-hien.md`: Cẩm báo cáo Word và slide, Thanh benchmark và đóng gói); hai tệp trên và `plans/edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md` đã được sửa theo.

---

## 1. Thông điệp chính: laptop chính là thiết bị nhúng

Đề tài không dùng phần cứng ngoài. Thiết bị biên là chính máy tính xách tay của người dùng, và đây là điểm phải trình bày thành luận điểm kỹ thuật, không phải hạn chế. Mọi chương và slide xoay quanh 5 ý:

1. **Phần cứng mục tiêu có thật và có thông số:** CPU, bộ nhớ đệm, RAM, card mạng của hai máy thực nghiệm. Card Wi-Fi đóng vai trò cảm biến (Zero-Sensor), CPU là bộ xử lý suy luận, khay hệ thống và tường lửa là cơ cấu chấp hành.
2. **Ràng buộc kiểu nhúng là ràng buộc chung sống:** ứng dụng chạy nền cùng trình duyệt và công việc của người dùng, nên ngân sách không phải "chạy được" mà là "chiếm bao nhiêu": độ trễ < 2,0 ms, RAM tăng thêm ≤ 10 MB, CPU < 1,5%, suy giảm độ chính xác < 1%.
3. **Mô hình thiết kế cho phần cứng hạn chế:** 13 đặc trưng, 7.602 tham số, khoảng 17,3 nghìn phép nhân cộng mỗi lần suy luận, trọng số 30,4 KB FP32 (`7.602 × 4` byte trọng số thô; tệp ONNX là 31,66 KB) và 7,9 KB INT8 (vừa bộ nhớ đệm L1 dữ liệu 32 - 48 KB của một nhân CPU trên máy 1; về kích thước cũng vừa flash của vi điều khiển trong tài liệu [4], nhưng nhóm chưa triển khai trên vi điều khiển).
4. **Tối ưu và đo trên thiết bị thật, kể cả kết quả không như kỳ vọng:** INT8 giảm trọng số 3,86 lần nhưng chậm hơn FP32 khoảng 1,7 - 1,9 lần vì đồ thị INT8 động có 33 nút so với 11 nút (thêm `DynamicQuantizeLinear`, `ConvInteger`, `MatMulInteger`, `Cast`, `Mul`); với mô hình nhỏ, chi phí lượng tử hóa lúc chạy lấn át phần tính toán tiết kiệm được. Lượng tử hóa tĩnh QDQ nhanh hơn bản động (Phase 04). Đây là bài học nhúng đáng trình bày.
5. **Hệ thống thời gian thực trọn vòng:** bắt gói, hàng đợi vòng giới hạn bộ nhớ (bỏ gói cũ nhất khi quá tải), trích đặc trưng, suy luận đơn luồng tất định, gom cảnh báo; cảnh báo trong 0,065 s; khi dồn 10.000 gói/s, pipeline xử lý 7.329 gói/s, bỏ gói cũ nhất và không tràn bộ nhớ.

Nguyên tắc trung thực: mọi số lấy từ file JSON trong `draft/edgeguard-app/reports/`; nêu rõ các điểm chưa đạt (CPU 2,35% một lõi, RAM tiến trình Python 86 MB so với phần mô hình 6 MB, F1 0,62 trên tập mở rộng do mất cân bằng 117:1, giới hạn RTT; năng lượng đã đo trực tiếp qua mức xả pin máy 1 trong `phase07_battery_drain.json`).

## 2. Phần cứng thực nghiệm (đưa vào mục 3.2 và 4.1)

- **Máy 1 (Cẩm):** Lenovo 83LK, Intel Core i5-12450HX (8 nhân, 12 luồng, L2 7 MB, L3 12 MB), RAM 15,7 GB, Intel Wi-Fi 6 AX203, Windows 11, Npcap (bắt gói thật được).
- **Máy 2 (Thanh):** MacBook Pro (`MacBookPro18,3`), Apple M1 Pro 8 nhân (6 nhân hiệu năng, 2 nhân tiết kiệm điện), RAM 16 GB, Wi-Fi 6, macOS 26.4.1 (Bảng 3.2 của bản nháp); benchmark 1.000 lần lặp, bản `v1.0.0-rc1` và lần quét `nmap` thật đo trên máy này.
- Không GPU rời, không NPU được sử dụng, không phần cứng ngoài; tổng chi phí phần cứng phát sinh 0 đồng.

## 3. Báo cáo Word: dàn ý theo biểu mẫu `docs/templates/4_mau_bao_cao_do_an.docx`

Mục tiêu khoảng 40 - 45 trang (giới hạn 30 - 70). Phần trước Chương 1 khoảng 8 trang: bìa, bìa lót, lời cảm ơn, nhận xét GVHD, mục lục, danh mục hình, bảng, từ viết tắt, tóm tắt, mở đầu.

**Chương 1. Tổng quan về đề tài (4 trang)**
- 1.1 Đặt vấn đề: Wi-Fi công cộng không cách ly máy khách, quét cổng `nmap`, NIDS truyền thống quá nặng cho laptop, giải pháp đám mây gây trễ và lộ dữ liệu.
- 1.2 Mục tiêu: bảng 4 chỉ số ràng buộc nhúng và các mục tiêu định lượng trong đề cương.
- 1.3 Đối tượng, phạm vi: phần cứng là laptop cá nhân (2 máy ở mục 2), chỉ dùng tài nguyên có sẵn; tấn công PortScan TCP; dữ liệu CIC-IDS2017.
- 1.4 Cấu trúc báo cáo.

**Chương 2. Cơ sở lý thuyết (7 trang)**
- 2.1 Nghiên cứu liên quan: ngoài nước [1] - [4], trong nước [5], [6]; bảng so sánh nền tảng phần cứng (máy chủ, Raspberry Pi, vi điều khiển, laptop), mô hình, kích thước, độ chính xác, để định vị đề tài ở lớp thiết bị biên dạng máy cá nhân.
- 2.2 Giao thức truyền thông: TCP/IP, bắt tay 3 bước, cờ SYN/ACK/FIN/RST, `nmap -sS` và `-sT`, luồng hai chiều 5-tuple, CICFlowMeter.
- 2.3 AI trong hệ thống nhúng (Edge AI): khái niệm thiết bị biên và ràng buộc tài nguyên, 1D-CNN, lượng tử hóa (affine, động và tĩnh), ONNX và ONNX Runtime, lý do suy luận tại biên thay vì đám mây.

**Chương 3. Phân tích và thiết kế hệ thống (12 trang, trọng tâm)**
- 3.1 Kiến trúc tổng thể: sơ đồ 5 tầng theo chuỗi cảm biến, xử lý, chấp hành; yêu cầu chức năng; yêu cầu phi chức năng chính là ngân sách nhúng.
- 3.2 Thiết kế phần cứng: bảng phần cứng hai máy; sơ đồ khối đường đi gói tin từ card Wi-Fi, trình điều khiển (Npcap trên Windows, BPF trên macOS), nhân hệ điều hành tới tiến trình EdgeGuard; ngân sách CPU và bộ nhớ chia sẻ với người dùng; lý do không dùng phần cứng ngoài.
- 3.3 Thiết kế phần mềm và tích hợp AI:
  - lưu đồ pipeline; sniffer và hàng đợi vòng; trích 15 đặc trưng và chuẩn hóa `log1p`;
  - thời điểm phân loại (khi luồng kết thúc bằng FIN/RST hoặc hết hạn, chỉ tính luồng do máy khác khởi tạo) và lý do, dẫn kết quả kiểm thử;
  - dữ liệu và huấn luyện: 2.000 mẫu, chọn 13/15 đặc trưng (ablation), huấn luyện cố định 150 epoch;
  - thiết kế mô hình cho phần cứng hạn chế: bảng lớp, tham số, phép nhân cộng, bộ nhớ;
  - tối ưu INT8: so sánh 3 phương án lượng tử hóa, đồ thị ONNX trước và sau.
- 3.4 Lưu trữ dữ liệu: không dùng cơ sở dữ liệu; cấu hình JSON và nhật ký luồng CSV (ghi ngắn, thay cho mục "Thiết kế cơ sở dữ liệu" của biểu mẫu).

**Chương 4. Kết quả thực nghiệm (12 trang)**
- 4.1 Môi trường và công cụ: phần cứng, hệ điều hành, Python 3.12, ONNX Runtime, PyTorch, Scapy, PySide6, Npcap.
- 4.2 Kết quả triển khai: ảnh khay hệ thống, popup cảnh báo, bảng điều tra, chế độ dòng lệnh, gói cài đặt Windows và macOS.
- 4.3 Đánh giá và kiểm thử:
  - độ chính xác: holdout, tập mở rộng 108.611 luồng kèm khoảng tin cậy Wilson, so với cây quyết định và ngưỡng một đặc trưng, FP32 so với INT8, ngưỡng 0,70;
  - hiệu năng trên thiết bị thật: độ trễ P50, P95, P99, thông lượng, RAM tăng thêm, RSS tiến trình, CPU theo một lõi và toàn máy, chịu tải;
  - kiểm thử luồng phân loại đầu cuối: phát hiện quét, cảnh báo nhầm trước và sau khi sửa;
  - giới hạn RTT và thí nghiệm bổ sung tăng cường RTT (`draft/edgeguard-app/reports/rtt_augmentation_experiment.json`, 3 cấu hình x 5 seed), không thay mô hình triển khai. Kết quả cần nêu: bản gốc seed 42 trùng mô hình đang triển khai (911 báo nhầm, 909 phát hiện đúng); chỉ đổi seed huấn luyện, tỷ lệ báo nhầm trên tập mở rộng đã dao động 0,81% - 1,68%; tăng cường giúp phát hiện dò cổng đóng ở RTT lớn ở đa số seed nhưng không ổn định và tăng báo nhầm; nguyên nhân chưa xác định, không phải do cờ SYN vì mô hình 13 đặc trưng đã bỏ hai đặc trưng đếm cờ (Phase 03); gói dò tổng hợp 1 gói mỗi chiều nằm ở vùng ít mẫu của dữ liệu quét cổng;
  - năng lượng: đã bổ sung kết quả đo mức xả pin trên máy 1 (`draft/edgeguard-app/reports/phase07_battery_drain.json`) cùng đại lượng thay thế thời gian CPU vào mục 4.3.2;
  - kiểm thử tự động (273 mục: 270 đạt, 2 bỏ qua, 1 xfail trên Unix; 269 đạt, 3 bỏ qua, 1 xfail trên Windows) và bộ kiểm định 7 tầng; so sánh với nghiên cứu liên quan.

**Chương 5. Kết luận và hướng phát triển (3 trang)**
- 5.1 Bảng đối chiếu mục tiêu (đạt, không đạt, lý do); hạn chế.
- 5.2 Hướng phát triển: runtime C/C++ hoặc ONNX Runtime bản tối giản để bỏ chi phí trình thông dịch Python; lượng tử hóa tĩnh hoặc phần cứng có lệnh INT8, NPU; dữ liệu Wi-Fi thật và tăng cường RTT; thử chuyển mô hình lên vi điều khiển.

**Tài liệu tham khảo** theo IEEE (6 tài liệu của đề cương và tài liệu ONNX Runtime, PyTorch, Scapy, Nmap). **Phụ lục:** bảng đặc trưng, lệnh tái lập số liệu.

## 4. Hình và bảng

- Đã có: `reports/figures/feature_importance_top15.png`, `phase07_latency_distribution.png`, `phase07_extended_accuracy_ci.png`; ảnh trong `docs/screenshots/`.
- Cần làm (script sinh từ JSON, không vẽ tay số liệu): sơ đồ kiến trúc 5 tầng; sơ đồ phần cứng và đường đi gói tin; lưu đồ phân loại luồng; sơ đồ lớp 1D-CNN kèm tham số và phép nhân cộng; biểu đồ kích thước FP32 và INT8; biểu đồ P(PortScan) theo RTT (mô hình gốc và tăng cường, có đường ngưỡng 0,70); biểu đồ cảnh báo nhầm trước và sau khi sửa; bảng đối chiếu mục tiêu.

## 5. Slide: 10 phút báo cáo và 5 - 10 phút hỏi đáp, biểu mẫu `docs/templates/5_mau_slide_bao_cao.pptx` (16:9)

Thời lượng theo quy chuẩn giảng viên nêu ở buổi 3 (`plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-04-presentation-slides-and-demo-video.md`) và đề cương đã nộp. Kịch bản chính thức `15` slide chính + `3` slide phụ lục Q&A đã chi tiết hóa tại `plans/20261204-presentation-slides-architecture/plan.md` và `docs/academic/5-slide-bao-cao.md`. Dàn ý phác thảo ban đầu bên dưới:

1. Bìa. 2. Mục lục.
3. Tổng quan: Wi-Fi công cộng và `nmap`, mục tiêu 4 chỉ số ràng buộc nhúng (Thanh).
4. Cơ sở lý thuyết: Edge AI, 1D-CNN, INT8, ONNX; định vị so với nghiên cứu liên quan (Cẩm).
5. Kiến trúc tổng thể: cảm biến, xử lý, chấp hành (Thanh).
6. Thiết kế phần cứng: laptop là thiết bị biên, đường đi gói tin, ngân sách tài nguyên (Thanh).
7. Thiết kế phần mềm: pipeline thời gian thực, thời điểm phân loại (Thanh).
8. Mô hình cho phần cứng hạn chế và lượng tử hóa INT8: 7.602 tham số, 3,86 lần nhỏ hơn, vì sao không nhanh hơn (Cẩm).
9. Môi trường và kết quả triển khai (Thanh).
10. Độ chính xác: Wilson CI, so với mốc đơn giản (Cẩm).
11. Hiệu năng trên thiết bị thật: độ trễ, RAM, CPU (Cẩm).
12. Kiểm thử chuỗi xử lý, giới hạn RTT và thí nghiệm tăng cường (Cẩm).
13. Demo: phát video khoảng 1 phút (bản tải lên Google Drive 06/12/2026 dài 2:01, link tại `demo/Link_video_demo.txt`, nhúng vào slide 12); chạy chế độ mô phỏng nếu được hỏi (Thanh).
14. Kết luận: bảng đạt và không đạt, hướng phát triển (Cẩm).
15. Tài liệu tham khảo. 16. Hỏi và đáp. Phụ lục: số liệu chi tiết cho câu hỏi.

## 6. Công cụ và tệp

- Bản nguồn Markdown `docs/academic/4-bao-cao-do-an.md`; script `scripts/generate_report_docx.py` điền vào biểu mẫu Word của giảng viên (giữ kiểu Heading, Caption, mục lục tự động), xuất `docs/CE340_Bao_cao_do_an.docx` (khớp `build_submit_package.py`), kiểm tra mọi dòng Markdown có trong file Word như script báo cáo tuần.
- Hình: `draft/edgeguard-app/scripts/make_report_figures.py` sinh từ JSON vào `reports/figures/`.
- Slide: điền vào biểu mẫu `.pptx` của giảng viên bằng `python-pptx` (thêm vào `draft/edgeguard-app/requirements-dev.txt`), xuất `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`.
- Xuất PDF và tải lên Google Drive Nhóm 6: Cẩm thực hiện trên Microsoft Word, không chạy công cụ chuyển PDF tự động.

## 7. Lịch thực hiện

- 01/12 (đã làm): thí nghiệm tăng cường RTT (PR #40); script hình và sơ đồ, bản nháp đủ 5 chương (PR #43).
- 02/12 - 03/12: chốt số liệu của bản nháp sau khi PR #38 và PR #40 hợp nhất (sinh lại hình từ JSON trên nhánh chính); viết `scripts/generate_report_docx.py`, sinh Word bản 1.
- 04/12: anh Thanh review phần sniffer, giao diện, đóng gói (thông số máy Mac đã bổ sung ngày 02/12); hoàn thiện kế hoạch 5 phase & sinh bộ slide bản 1 (`docs/academic/5-slide-bao-cao.md`, `scripts/generate_slides_pptx.py` -> `draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx`, 15 slide chính + 3 phụ lục).
- 05/12: nộp báo cáo tuần 6; đã thử `nmap` thật qua Wi-Fi và `--live-firewall` trên macOS (bộ 15 ảnh chụp thật tiếng Anh `01..15` trong `docs/screenshots/`, đo RTT tới router `192.168.1.1` = 4,14 ms), đã có bản nháp video demo chưa lồng tiếng (`demo/Link_video_demo.txt`); bổ sung đo CPU khi bắt gói thật qua Npcap và hoàn thiện lồng tiếng video demo.
- 06/12: Word và slide bản cuối, tập thuyết trình theo phân vai.
- 07/12: Cẩm xuất PDF, kiểm tra; anh Thanh đóng gói hồ sơ nộp bài (Phase 11).
- 08/12: nộp.

## 8. Quyết định của nhóm

Đã thống nhất:

- Phân công Phase 09: theo kế hoạch thực hiện Tuần 7, Cẩm soạn toàn văn báo cáo Word và slide. Đề xuất anh Thanh viết hoặc duyệt mục 3.2 (đường đi gói tin), phần sniffer và giao diện của 3.3, mục 4.2; anh Thanh xác nhận khi review PR này.
- Thời lượng thuyết trình & phân vai Slide (chốt ngày 02/12 và xác nhận 04/12): **10 phút báo cáo và 5 - 10 phút hỏi đáp** theo quy chuẩn giảng viên ở buổi 3 (`plans/edgeguard-nids-academic-reporting-and-drive-sync/phase-04-presentation-slides-and-demo-video.md`) và đề cương đã nộp (`docs/academic/1-de-cuong-chi-tiet.md`). Đã thống nhất chia **Thanh 6 slide** (Tổng quan, Kiến trúc, Phần cứng, Phần mềm, Môi trường, Demo) - **Cẩm 6 slide** (Dữ liệu, 1D-CNN, INT8, Đánh giá/Benchmark, Giới hạn RTT/Năng lượng, Kết luận).
- Thông số máy Mac của anh Thanh: đã điền ở Bảng 3.2 của bản nháp (PR #43).
- Năng lượng (chốt ngày 02/12/2026): đã đo mức xả pin của máy 1 khi chạy và không chạy ứng dụng (`phase07_battery_drain.json`) và cập nhật vào mục 4.3.2.
- Demo trên lớp (chốt ngày 02/12/2026): phát video demo là chính (bản quay thật tải lên Drive 06/12/2026, dài 2:01, tại `demo/Link_video_demo.txt` -> `https://aceteam-uit.vercel.app/l/u4a0B4`); nếu được hỏi thì chạy trực tiếp chế độ mô phỏng (`--simulate`), không phụ thuộc mạng lớp học. Lý do: Wi-Fi lớp học không kiểm soát được RTT, và ở RTT từ 10 ms máy chỉ mở 1 đến 2 cổng có thể không bật cảnh báo (mục 4.3.6 của báo cáo).
- Bìa biểu mẫu (chốt ngày 02/12/2026): dòng ngành ghi "CỬ NHÂN NGÀNH KỸ THUẬT MÁY TÍNH"; dòng "TRUNG TÂM PHÁT TRIỂN CÔNG NGHỆ THÔNG TIN" là phần in sẵn của biểu mẫu giảng viên nên giữ nguyên.

Cập nhật ảnh thực địa & RTT (04/12/2026): đã thay toàn bộ ảnh dựng/dark-theme cũ bằng 15 ảnh chụp thật đồng nhất trên giao diện tiếng Anh `docs/screenshots/01..15` (giao diện 3 màu radar + Paused, Preferences, terminal Windows `nmap -sT -Pn`, cảnh báo giữ 30s nút `Block IP Now`, nút `IP Isolated (Blocked)`, thẻ `Blocked IPs` khi chặn & sau `Unblock`, và thẻ `Forensic Logs` lọc 41 luồng `PortScan` từ `192.168.1.136`), tích hợp vào `docs/academic/4-bao-cao-do-an.md` mục 4.2 & 4.3.4, kèm RTT đo tới router Wi-Fi `192.168.1.1` (trung bình `4,135 ms`).
