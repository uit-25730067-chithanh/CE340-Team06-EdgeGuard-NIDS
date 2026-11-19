---
phase: "05"
title: "Rà Soát Mã Nguồn (Code Review) & Chuẩn Bị Git Commit / PR"
status: completed
priority: P0
effort: "1h"
owner: "Đặng Chí Thanh (25730067 - Architecture Lead)"
dependencies: ["04"]
---

# Phase 05: Rà Soát Mã Nguồn (Code Review) & Chuẩn Bị Git Commit / PR

> **Kế hoạch mẹ:** [plan.md](./plan.md)  
> **Người thực hiện chính:** Đặng Chí Thanh (`25730067`)  
> **Trạng thái:** Completed  

---

## 1. MỤC TIÊU KỸ THUẬT

1. Thực hiện rà soát mã nguồn (Code Review) toàn diện trên mọi tệp tạo mới hoặc chỉnh sửa:
   - Kiểm tra số dòng mã nghiêm ngặt: Mỗi file Python phải dưới 200 dòng (`< 200` lines).
   - Kiểm tra chuẩn chính tả: Quét sạch dấu gạch ngang dài em-dash và ký pháp LaTeX thô.
   - Kiểm tra chuẩn bảo mật: Không chứa token, secret hoặc đường dẫn tuyệt đối cứng cục bộ.
2. Kiểm tra tính toàn vẹn của cấu trúc Clean Architecture và phân định trách nhiệm thành viên:
   - Đặng Chí Thanh phụ trách 100% module Engine, Benchmark và Scripts đo đạc.
   - Giữ nguyên vẹn toàn bộ mã nguồn mô hình, lượng tử hóa và tiền xử lý của Bùi Thị Mỷ Cẩm.
3. Chuẩn bị phân tách commit và mở Pull Request theo chuẩn kỹ năng `uu:git-split-push` trên repo đồ án `assignments/final_exam`:
   - SSH Host alias: `Host github.com-uit`.
   - Branch: `feat/cpu-runtime-and-benchmark`.
   - Tiêu đề commit: Title Case, Imperative Verb.
   - Thân PR: Nested bullets tiếng Việt, dẫn chứng số liệu thực nghiệm.
   - Gán người phụ trách bắt buộc: `--assignee "@me"`.
4. Đồng bộ con trỏ Git Submodule lên repo cha `ce340` sau khi PR được merge (Zero-Prompt Submodule Sync).

---

## 2. DANH MỤC KIỂM TOÁN TĨNH (STATIC AUDIT CHECKLIST)

```bash
# 1. Kiểm tra giới hạn số dòng (< 200 dòng)
wc -l \
  draft/edgeguard-app/src/engine/__init__.py \
  draft/edgeguard-app/src/engine/inference_engine.py \
  draft/edgeguard-app/src/engine/benchmark.py \
  draft/edgeguard-app/scripts/measure_latency.py \
  draft/edgeguard-app/tests/test_inference_engine.py \
  draft/edgeguard-app/tests/test_benchmark_harness.py

# 2. Quét chống dấu vết em-dash
python3 -c "import sys, pathlib; text = pathlib.Path('draft/edgeguard-app/src/engine').read_text(); assert chr(8212) not in text"

# 3. Quét chống ký pháp LaTeX thô
python3 -c "import sys, pathlib; text = pathlib.Path('draft/edgeguard-app/src/engine').read_text(); assert '$' not in text"
```

---

## 3. DANH MỤC CÔNG VIỆC CẦN THỰC HIỆN (TODO LIST)

- [x] Thực thi các lệnh kiểm toán số dòng và typography ở Mục 2.
- [x] Chạy linter / format để chuẩn hóa code style.
- [x] Soạn thảo bảng phân tách commit nguyên tử (Atomic Commits):
  - `feat(engine): implement single-thread ONNX CPU InferenceEngine and benchmark harness`
  - `feat(benchmark): implement standalone latency measurement CLI script`
  - `test(engine): add comprehensive multi-scenario test suites for engine and benchmark`
  - `docs(benchmark): generate empirical benchmark report and sync architecture documentation`
- [x] Tạo nhánh `feat/cpu-runtime-and-benchmark-harness` trên submodule `assignments/final_exam`.
- [x] Mở Pull Request kèm phân tích định lượng chi tiết cho User xem xét.

---

## 4. TIÊU CHÍ CHẤP THUẬN (ACCEPTANCE CRITERIA)

1. Toàn bộ 6 tệp mã nguồn đều < 200 dòng.
2. 0 lỗi linter, 0 cảnh báo typecheck, 0 em-dash và 0 raw LaTeX dollar delimiter.
3. Tuân thủ tuyệt đối quy tắc Ask-Before-Merge: Không tự ý merge PR khi chưa có sự xác nhận của User.
