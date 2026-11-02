<!--
QUY CHUẨN ĐẶT TIÊU ĐỀ & METADATA PULL REQUEST (DÀNH CHO TEAM CE340 & AGENT):
1. Tiêu đề PR: Bắt buộc viết bằng Tiếng Anh (English), dạng Title Case, Imperative Verb.
   TUYỆT ĐỐI KHÔNG dùng tiền tố: docs:, fix:, feat:, chore:, refactor:, [Phase XX].
2. Metadata bắt buộc khi mở PR (Dự án có GitHub Projects):
   - Assignee: Luôn tự gán bản thân người mở PR (--assignee "@me").
   - Labels: Gán nhãn vai trò (role:tech / role:product) và loại thay đổi (type:infra, type:feature, type:docs, v.v.).
   - Milestone: Gán đúng cột mốc nộp bài hiện tại (Sprint X).
   - Development Linking: Điền "Closes #<issue_number>" ở mục bên dưới để GitHub tự động đóng issue và chuyển thẻ sang Done khi merge.
   - Vệ sinh Board: KHÔNG thêm PR trực tiếp vào Project board để tránh trùng lặp thẻ (duplicate card).
-->

## 🔗 Liên Kết Issue & Nhiệm Vụ
Closes #

## 🏷️ Danh Mục Kiểm Tra Metadata (PR Metadata Checklist)
- [ ] Đã tự gán Assignee (`--assignee "@me"`).
- [ ] Đã gắn Labels tương ứng (`role:...` và `type:...`).
- [ ] Đã gắn Milestone tương ứng (Sprint X).
- [ ] Đã điền cú pháp `Closes #<issue>` ở trên (không add PR trực tiếp vào GitHub Project board).

## 🛠️ Tóm Tắt Nội Dung Thay Đổi
- Tóm tắt thành phần mã nguồn, tài liệu hoặc cấu hình vừa được bổ sung/điều chỉnh (Tiếng Việt nested bullets).
  - Phân mục 1: Chi tiết thay đổi...
  - Phân mục 2: Chi tiết thay đổi...

## 🧪 Kiểm Chứng Thực Nghiệm (Empirical Verification)
- [ ] Chạy `python3 verify_final.py` (hoặc test suite ONNX/Scapy) đạt 100% checks.
- [ ] Chạy `python3 scripts/doc_scout.py --test` đạt 100% Negative Self-Tests.
- [ ] Kiểm tra dung lượng tệp Git (< 50MB, không commit file PCAP thô / model checkpoint lớn).

## 👥 Review Chéo & Cổng Phê Duyệt (Human-Only Gate)
- [ ] Thành viên phản biện (@uit-25730067-chithanh hoặc @25730013) đã rà soát nội dung.
- [ ] Workflows CI/CD (`gemini-review` và `doc-scout`) đã chạy hoàn tất và passing.
- [ ] **Lưu ý:** Agent tuyệt đối KHÔNG tự ý merge PR. Quyền merge thuộc về thành viên nhóm (Human).
