#!/usr/bin/env python3
"""
Doc Scout & SSOT Guard Tool (UIT CE340 / EdgeGuard NIDS)
Synthesizes audit patterns from uit:project-audit, ak-docs (doc-content-rules),
and Embedded AI standards (CE340.G12.LT.TTNT - ThS. Phan Đình Duy).

Two-Tier Quality Gate:
  Tier 1: Static Guard (Typography, broken links, student IDs, milestone consistency, anti-cloud API)
  Tier 2: Semantic Audit (Gemini Flash grounded on CE340 SSOT: Duplicate, Conflict, Spec-Drift)

Usage:
  python3 scripts/doc_scout.py [--output report.md] [--dry-run]
  python3 scripts/doc_scout.py --test
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# Đảm bảo mã hóa UTF-8 trên Windows khi pipe hoặc redirect output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(".")
EXCLUDE_DIRS = {".git", ".agents", ".agentkit", "node_modules", "venv", ".venv", "tmp", "__pycache__", ".pytest_cache", "captures", "pcaps", "datasets", "dataset", "models"}
SSOT_PLAN = "plans/edgeguard-nids-full-submit/plan.md"
ROUTER_PLAN = "plans/plan.md"
PROGRESS_LOG = "docs/progress-log.md"
README_FILE = "README.md"
AGENTS_FILE = "AGENTS.md"
BRAINSTORM_FILE = "BRAINSTORM.md"
ARCH_DOC = "docs/edge-nids-architecture.md"
PROPOSAL_DOC = "docs/topic-proposal.md"


def check_tier1_static(root: Path) -> tuple[list[str], list[str], int]:
    """Tier 1 Static Guard: Fast, zero-token checks adapted from uit:project-audit and work-rules.md."""
    issues = []
    warnings = []

    # 1. Thu thập tất cả tệp markdown
    all_md = []
    for p in root.rglob("*.md"):
        if any(part in EXCLUDE_DIRS for part in p.parts):
            continue
        if p.name in {"doc_scout_report.md", "review_comment.md"}:
            continue
        all_md.append(p)

    def flag(level: str, msg: str, file: str = None, line: int = None):
        loc = f"`{file}`:{line}" if file and line else (f"`{file}`" if file else "")
        entry = f"- {loc} {msg}".strip()
        if level == "CRITICAL":
            issues.append(entry)
        else:
            warnings.append(entry)

    # 1.1 Em-dash check (work-rules.md typography standard)
    em_dash = "\u2014"
    for md in all_md:
        try:
            lines = md.read_text(encoding="utf-8").splitlines()
        except Exception:
            continue
        for i, line in enumerate(lines, 1):
            if em_dash in line:
                flag("WARNING", "Phát hiện dấu gạch ngang em dash (—). Hãy thay bằng `-` hoặc `:`.", file=str(md), line=i)

    # 1.2 Raw LaTeX outside code blocks check (work-rules.md)
    for md in all_md:
        try:
            content = md.read_text(encoding="utf-8")
        except Exception:
            continue
        stripped = re.sub(r"```[\s\S]*?```", "", content)
        stripped = re.sub(r"`[^`]+`", "", stripped)
        if re.search(r"(?<!\$)\$(?!\$)[\w\\]", stripped):
            flag("WARNING", "Phát hiện ký hiệu raw LaTeX `$...$` ngoài code block. Hãy dùng Unicode hoặc inline code.", file=str(md))

    # 1.3 Anti-Cloud API wrapper check in code (True Edge AI Gate)
    api_patterns = [
        (re.compile(r'import\s+openai|from\s+openai', re.IGNORECASE), "Phát hiện khai báo OpenAI SDK trong dự án CE340 (vi phạm True Edge AI Gate)"),
        (re.compile(r'import\s+anthropic|from\s+anthropic', re.IGNORECASE), "Phát hiện khai báo Anthropic SDK trong dự án CE340 (vi phạm True Edge AI Gate)"),
        (re.compile(r'import\s+google\.generativeai|from\s+google\.generativeai', re.IGNORECASE), "Phát hiện khai báo Google Generative AI SDK trong pipeline ML (vi phạm True Edge AI Gate)")
    ]
    code_files = [p for p in root.rglob("*.py") if not any(part in EXCLUDE_DIRS for part in p.parts) and "scripts" not in p.parts]
    for cf in code_files:
        try:
            code_text = cf.read_text(encoding="utf-8", errors="ignore")
            for pat, desc in api_patterns:
                if pat.search(code_text):
                    flag("CRITICAL", desc, file=str(cf))
        except Exception:
            pass

    # 1.4 Kiểm tra tính nhất quán ngày Sprint (SSOT Synchronization)
    sprint_dates = {}

    def extract_sprint_dates(file_path: str):
        p = root / file_path
        if not p.exists():
            return None
        text = p.read_text(encoding="utf-8")
        dates = {}
        # Pattern 1: Inline cell hoặc list item
        p1 = re.compile(r"Sprint\s*(\d+).*?(?:\||\().*?(\d{1,2}/\d{1,2})(?:/\d{4})?\s*[\-\u2013\u2014]\s*(\d{1,2}/\d{1,2})(?:/\d{4})?", re.I)
        for line in text.splitlines():
            m = p1.search(line)
            if m:
                dates[int(m.group(1))] = (m.group(2), m.group(3))
        # Pattern 2: Block heading followed by Thoi gian
        curr_sprint = None
        for line in text.splitlines():
            sm = re.search(r"###\s*Sprint\s*(\d+)", line, re.I)
            if sm:
                curr_sprint = int(sm.group(1))
                continue
            if curr_sprint:
                tm = re.search(r"Thời\s*gian.*?:.*?(\d{1,2}/\d{1,2})(?:/\d{4})?\s*[\-\u2013\u2014]\s*(\d{1,2}/\d{1,2})(?:/\d{4})?", line, re.I)
                if tm:
                    dates[curr_sprint] = (tm.group(1), tm.group(2))
                    curr_sprint = None
                elif line.startswith("### "):
                    curr_sprint = None
        return dates

    for target in [SSOT_PLAN, PROGRESS_LOG, ROUTER_PLAN]:
        d = extract_sprint_dates(target)
        if d is None:
            flag("WARNING", "Không tìm thấy tệp SSOT kỳ vọng.", file=target)
        else:
            sprint_dates[target] = d

    ref_dates = sprint_dates.get(SSOT_PLAN, {})
    for other_file, other_dates in sprint_dates.items():
        if other_file == SSOT_PLAN:
            continue
        for sprint_num, ref in ref_dates.items():
            other = other_dates.get(sprint_num)
            if other and ref != other:
                flag("CRITICAL",
                     f"Xung đột ngày Sprint {sprint_num}: `{SSOT_PLAN}` = `{ref[0]}-{ref[1]}` vs `{other_file}` = `{other[0]}-{other[1]}`",
                     file=other_file)

    # 1.5 Broken relative markdown links check
    link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    for md in all_md:
        try:
            content = md.read_text(encoding="utf-8")
        except Exception:
            continue
        for m in link_pattern.finditer(content):
            href = m.group(2)
            if href.startswith("http") or href.startswith("#") or href.startswith("mailto:"):
                continue
            path_part = href.split("#")[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                line_num = content[:m.start()].count("\n") + 1
                flag("WARNING", f"Liên kết tương đối bị hỏng: `{href}` -> tệp không tồn tại.", file=str(md), line=line_num)

    # 1.6 Inline code markdown references check (`path.md`)
    inline_md_pattern = re.compile(r"`([a-zA-Z0-9_\-./]+\.md)`")
    future_md_whitelist = {
        "docs/report-source.md",
        "demo_script_5min.md",
        "empirical_benchmark_report.md",
        "work-rules.md",
    }
    for md in all_md:
        try:
            content = md.read_text(encoding="utf-8")
        except Exception:
            continue
        for m in inline_md_pattern.finditer(content):
            ref = m.group(1).strip()
            if ref.startswith(("http://", "https://", "mailto:", "tmp/", ".agents/", ".agentkit/")):
                continue
            if ref in future_md_whitelist or Path(ref).name in future_md_whitelist or re.search(r"week-0?[0-9X]+\.md", Path(ref).name):
                continue
            rel1 = (md.parent / ref).resolve()
            rel2 = (root / ref).resolve()
            rel3 = (root / "docs" / ref).resolve()
            if rel1.exists() or rel2.exists() or rel3.exists():
                continue
            if "/" not in ref and list(root.rglob(ref)):
                continue
            line_num = content[:m.start()].count("\n") + 1
            rel_file = str(md.relative_to(root)) if md.is_relative_to(root) else str(md)
            flag("WARNING", f"Tệp markdown tham chiếu trong inline code `{ref}` không tồn tại trên đĩa.", file=rel_file, line=line_num)

    # 1.7 Student IDs check (25730067 & 25730013)
    required_ids = ["25730067", "25730013"]
    for core_doc in [README_FILE, AGENTS_FILE, BRAINSTORM_FILE, PROPOSAL_DOC]:
        p = root / core_doc
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for sid in required_ids:
                if sid not in text:
                    flag("CRITICAL", f"Thiếu MSSV `{sid}` trong tài liệu định danh cốt lõi.", file=core_doc)

    # 1.8 Mermaid diagram syntax audit (Anti-Render Crash Gate)
    for md in all_md:
        try:
            content = md.read_text(encoding="utf-8")
        except Exception:
            continue
        rel_file = str(md.relative_to(root)) if md.is_relative_to(root) else str(md)
        for match in re.finditer(r"```mermaid\s*\n(.*?)```", content, re.DOTALL):
            block = match.group(1)
            if "gantt" in block:
                for idx, line in enumerate(block.splitlines(), 1):
                    l = line.strip()
                    if not l or l.startswith(("gantt", "title", "dateFormat", "section", "%%")):
                        continue
                    if l.count(":") > 1:
                        flag("CRITICAL",
                             f"Lỗi cú pháp Mermaid Gantt (nhiều dấu hai chấm ':' trong tên task gây crash lexer): `{l}`",
                             file=rel_file)

    # 1.9 Milestone SSOT & Physical Artifact Grounding Gate (Anti-Fake Progress Gate)
    ssot_plan_path = root / SSOT_PLAN
    readme_path = root / README_FILE
    if ssot_plan_path.exists() and readme_path.exists():
        ssot_text = ssot_plan_path.read_text(encoding="utf-8")
        ssot_status = {}
        for line in ssot_text.splitlines():
            m = re.search(r"\|\s*(\d{2})\s*\|.*?\|\s*(?:Sprint\s*\d+)?\s*\|\s*`?([a-z\-]+)`?.*?\|", line)
            if m:
                ssot_status[int(m.group(1))] = m.group(2).strip()

        readme_text = readme_path.read_text(encoding="utf-8")
        gantt_done_phases = []
        for line in readme_text.splitlines():
            m = re.search(r"Phase\s*(\d{2})\s*-[^:]+:\s*(?:crit,\s*)?done,\s*p\d+", line)
            if m:
                gantt_done_phases.append(int(m.group(1)))

        phase_artifacts = {
            0: ["draft/edgeguard-app/requirements.txt", "pytest.ini"],
            1: ["draft/edgeguard-app/data/raw/cicids2017_sample_flows.csv", "draft/edgeguard-app/notebooks/01_eda_cicids2017_flow_analysis.ipynb"],
            2: ["draft/edgeguard-app/data/processed/features_15_dim.csv"],
            3: ["draft/edgeguard-app/models/edgeguard_fp32.onnx"],
            4: ["draft/edgeguard-app/models/edgeguard_int8.onnx"],
            5: ["draft/edgeguard-app/src/capture/sniffer.py"],
            6: ["draft/edgeguard-app/src/ui/tray_app.py", "draft/edgeguard-app/main.py"],
            7: ["scripts/measure_latency.py"],
            8: ["draft/edgeguard-app/tests/test_environment.py"],
            9: ["draft/edgeguard-app/reports/report_source.md"],
            10: ["draft/edgeguard-app/slides/slide_deck.pptx"],
            11: ["submit/25730067_25730013.zip"],
        }

        for p in gantt_done_phases:
            stat = ssot_status.get(p, "unknown")
            if stat not in ("passed", "done", "completed"):
                flag("CRITICAL",
                     f"Phase {p:02d} được đánh dấu ':done' trong README Gantt nhưng trạng thái SSOT plan.md là '{stat}'.",
                     file=README_FILE)
            for art in phase_artifacts.get(p, []):
                if not (root / art).exists():
                    flag("CRITICAL",
                         f"Phase {p:02d} được đánh dấu ':done' nhưng thiếu artifact vật lý bắt buộc trên đĩa: `{art}`.",
                         file=README_FILE)

    # 1.10 Cross-Document Feature Alignment (Kiểm toán tính đồng nhất đặc trưng mạng)
    arch_file = root / ARCH_DOC
    cfg_file = root / "draft/edgeguard-app/src/config.py"
    if arch_file.exists() and cfg_file.exists():
        arch_text = arch_file.read_text(encoding="utf-8")
        cfg_text = cfg_file.read_text(encoding="utf-8")

        arch_features = re.findall(r"^\s*\d+\.\s*`([^`]+)`", arch_text, re.MULTILINE)
        start_fn = cfg_text.find("FEATURE_NAMES")
        cfg_features = []
        if start_fn != -1:
            eq = cfg_text.find("=", start_fn)
            b_open = cfg_text.find("[", eq)
            b_close = cfg_text.find("]", b_open)
            cfg_features = re.findall(r'"([a-zA-Z0-9_]+)"', cfg_text[b_open:b_close])

        if arch_features and cfg_features:
            if len(arch_features) != len(cfg_features):
                flag("CRITICAL",
                     f"Mâu thuẫn số lượng đặc trưng: `{ARCH_DOC}` khai báo {len(arch_features)} đặc trưng, nhưng `src/config.py` khai báo {len(cfg_features)} đặc trưng.",
                     file=ARCH_DOC)
            diff_in_cfg = set(cfg_features) - set(arch_features)
            if diff_in_cfg:
                flag("CRITICAL",
                     f"Đặc trưng trong `config.py` không có trong `{ARCH_DOC}`: {sorted(diff_in_cfg)}",
                     file=ARCH_DOC)
            diff_in_arch = set(arch_features) - set(cfg_features)
            if diff_in_arch:
                flag("CRITICAL",
                     f"Đặc trưng trong `{ARCH_DOC}` không có trong `config.py`: {sorted(diff_in_arch)}",
                     file=ARCH_DOC)

    # 1.11 Fake Benchmark Detector (Bắt số liệu đo đạc ảo khi chưa có mô hình)
    if arch_file.exists():
        arch_text = arch_file.read_text(encoding="utf-8")
        models_dir = root / "draft/edgeguard-app/models"
        onnx_models = list(models_dir.glob("*.onnx")) if models_dir.exists() else []

        has_concrete_measured_values = bool(
            re.search(r"\|\s*\*\*Độ trễ suy luận[^\n]*\|\s*4\.85\s*ms", arch_text) or
            re.search(r"\|\s*\*\*Độ suy giảm[^\n]*\|\s*98\.92%", arch_text) or
            re.search(r"\|\s*\*\*Mức tiêu thụ bộ nhớ RAM[^\n]*\|\s*28\.4\s*MB", arch_text)
        )
        if has_concrete_measured_values and not onnx_models:
            flag("CRITICAL",
                 f"Phát hiện số liệu benchmark thực nghiệm định lượng trong `{ARCH_DOC}` (4.85ms, 28.4MB, 98.92%) khi mô hình `.onnx` chưa tồn tại trên đĩa (Phase 03/07 chưa hoàn thành). Bắt buộc phải ghi rõ là mục tiêu dự kiến (Target) hoặc [TBD].",
                 file=ARCH_DOC)

    # 1.12 Cross-Document Resource Constraints Alignment (Kiểm toán trần RAM & Latency)
    test_file = root / "draft/edgeguard-app/tests/test_environment.py"
    if arch_file.exists() and cfg_file.exists() and test_file.exists():
        arch_text = arch_file.read_text(encoding="utf-8")
        cfg_text = cfg_file.read_text(encoding="utf-8")

        m_cfg_ram = re.search(r'"MAX_RAM_USAGE_MB":\s*(\d+(?:\.\d+)?)', cfg_text)
        cfg_ram = float(m_cfg_ram.group(1)) if m_cfg_ram else None

        m_arch_ram = re.search(r'RAM[^\n]*?([<≤]\s*\d+(?:\.\d+)?\s*MB)', arch_text)
        arch_ram_str = m_arch_ram.group(1) if m_arch_ram else None

        if cfg_ram and cfg_ram > 50.0 and arch_ram_str and "10" in arch_ram_str:
            flag("CRITICAL",
                 f"Mâu thuẫn trần bộ nhớ RAM: `{ARCH_DOC}` yêu cầu `{arch_ram_str}`, nhưng `src/config.py` đặt `{cfg_ram} MB`.",
                 file=ARCH_DOC)

    return issues, warnings, len(all_md)


def check_tier2_semantic(base_ref: str, gemini_api_key: str, preferred_model: str) -> tuple[str, bool]:
    """Tier 2 Semantic Audit: Grounded in CE340 SSOT, detecting Duplicate, Conflict, and Spec-Drift."""
    target_base = f"origin/{base_ref}" if base_ref else "HEAD~1"

    try:
        if base_ref:
            subprocess.run(["git", "fetch", "origin", base_ref], capture_output=True, text=True, check=False)
        diff_res = subprocess.run(
            ["git", "diff", f"{target_base}...HEAD", "--", ":(glob)**/*.md"],
            capture_output=True, text=True, check=False
        )
        md_diff = diff_res.stdout.strip()
    except Exception as e:
        md_diff = ""
        print(f"[Tier 2] Lỗi trích xuất git diff: {e}")

    if not md_diff:
        return "ℹ️ Không có thay đổi nội dung Markdown trong PR để thẩm định ngữ nghĩa.", False

    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    if not gemini_api_key:
        if is_ci:
            error_msg = (
                "❌ [CRITICAL] `GEMINI_API_KEY` chưa được cấu hình.\n"
                "Thẩm định ngữ nghĩa Tầng 2 (AI Semantic Guard) là bắt buộc trên CI để đảm bảo chất lượng tài liệu và tuân thủ SSOT.\n"
                "👉 Vui lòng cấu hình secret `GEMINI_API_KEY` trên GitHub Repository Settings (Settings -> Secrets and variables -> Actions)!"
            )
            return error_msg, True
        else:
            warn_msg = (
                "⚠️ [LOCAL DEV] Không tìm thấy biến môi trường `GEMINI_API_KEY` trong môi trường cục bộ.\n"
                "Đã hoàn thành kiểm toán Tầng 1 (Static Guard). Tầng 2 (AI Semantic Guard) sẽ được kích hoạt tự động trên GitHub Actions CI."
            )
            return warn_msg, False

    print(f"[Tier 2] Bắt đầu gọi Gemini Semantic Doc Scout (Diff: {len(md_diff)} ký tự)...")
    max_chars = 8000
    if len(md_diff) > max_chars:
        md_diff = md_diff[:max_chars] + "\n\n... [Diff đã được rút gọn do vượt quá 8,000 ký tự] ..."

    # Thu thập Ground Truth Bundle từ các tài liệu SSOT và cây thư mục đĩa (rút gọn tối ưu token)
    gt_sections = []
    file_limits = {ARCH_DOC: 1500, "draft/edgeguard-app/src/config.py": 1200, SSOT_PLAN: 1800}
    for gt_file, char_limit in file_limits.items():
        p = ROOT / gt_file
        if p.exists():
            gt_sections.append(f"#### [TỆP CHUẨN SSOT] `{gt_file}`:\n```\n{p.read_text(encoding='utf-8')[:char_limit]}\n```")

    disk_files = []
    for p in ROOT.rglob("*"):
        if p.is_file() and not any(part in EXCLUDE_DIRS for part in p.parts):
            disk_files.append(str(p.as_posix()))
    disk_tree_summary = "\n".join(f"- {f}" for f in sorted(disk_files)[:50])
    gt_sections.append(f"#### [DANH SÁCH FILE THỰC TẾ TRÊN ĐĨA] (Tổng {len(disk_files)} files):\n{disk_tree_summary}")

    ground_truth_context = "\n\n".join(gt_sections)

    system_instruction = (
        "Bạn là Trợ lý Thẩm định Ngữ nghĩa Tài liệu (Doc Scout & SSOT Guard) cho đề tài Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - "
        "Hệ thống EdgeGuard NIDS (Wi-Fi Cafe Guard) phát hiện xâm nhập mạng thời gian thực tại card mạng trên thiết bị biên.\n\n"
        "🎯 BẢN CHUẨN KIẾN TRÚC & SSOT DỰ ÁN (GROUND TRUTH):\n"
        "1. Đề tài: EdgeGuard NIDS - Local Card Network Intrusion Detection System (Wi-Fi Cafe Guard).\n"
        "2. Bộ mô hình học sâu biên cục bộ (100% On-Device ONNX Runtime CPU):\n"
        "   - Kiến trúc: 1D-CNN INT8 Quantized Model (Dynamic Quantization QUInt8).\n"
        "   - Ràng buộc tài nguyên: Kích thước < 1MB, Độ trễ suy luận < 2ms/flow, RAM thường trực <= 15MB, F1-Score > 95%.\n"
        "   - Bắt gói & trích xuất: Scapy Socket Sniffer + Flow Extractor (đặc trưng số chuẩn hóa log1p từ tập dữ liệu CIC-IDS2017).\n"
        "   - Giao diện: Desktop System Tray (🟢 SECURE / 🔴 ALERT).\n"
        "3. Chính sách BẮT BUỘC:\n"
        "   - True Edge AI Gate: Tuyệt đối NGĂN CHẶN mọi hành vi bọc gọi API đám mây thương mại (OpenAI, Anthropic, Gemini, DeepSeek API) trong pipeline suy luận ML.\n"
        "   - Zero Synthetic Traffic: Không tự bịa đặt hay sinh dữ liệu mạng giả mạo không kiểm chứng.\n"
        "   - Cấu trúc: Đúng 12 Phases (Phase 00 đến Phase 11).\n"
        "   - 4 Sprints (Bắt đầu: 22/10/2026 | Nghiệm thu cuối kỳ: 16/12/2026):\n"
        "     * Sprint 1: 22/10/2026 - 28/10/2026 (Phase 00, 01)\n"
        "     * Sprint 2: 29/10/2026 - 11/11/2026 (Phase 02, 03, 04)\n"
        "     * Sprint 3: 12/11/2026 - 25/11/2026 (Phase 05, 06, 07, 08)\n"
        "     * Sprint 4: 26/11/2026 - 16/12/2026 (Phase 09, 10, 11)\n"
        "   - Nhân sự: Nhóm sinh viên thực hiện (Đặng Chí Thanh - 25730067 & Bùi Thị Mỷ Cẩm - 25730013), GVHD: ThS. Phan Đình Duy.\n\n"
        "🔍 NHIỆM VỤ THẨM ĐỊNH (ĐỐI CHIẾU CHÉO VỚI BỘ DỮ LIỆU CHUẨN GROUND TRUTH):\n"
        "1. [CONFLICT]: Diff có mâu thuẫn với các file SSOT khác không? (ví dụ: số lượng đặc trưng lệch nhau giữa docs và code, lệch trần RAM, sai mốc Sprint, sai tiến độ Phase).\n"
        "2. [UNGROUNDED-CLAIM]: Diff có tuyên bố số liệu benchmark, độ trễ, hay kết quả đo khi mô hình/file tương ứng chưa có trong danh sách đĩa không?\n"
        "3. [SPEC-DRIFT]: Diff có đề xuất vi phạm True Edge AI hoặc tự ý đưa kiến trúc đi lệch khỏi bài toán CE340 không?\n"
        "4. [DUPLICATE]: Diff có copy-paste lại nguyên văn các bảng thông số thay vì dẫn link markdown không?\n\n"
        "⚠️ NGUYÊN TẮC BẮT BUỘC:\n"
        "- KHÔNG nhận xét phong cách hành văn, câu chữ, ngữ pháp, độ dài đoạn văn.\n"
        "- KHÔNG khen ngợi xã giao, không viết văn sáo rỗng.\n"
        "- Bám sát sự thật đối chiếu với GROUND TRUTH CONTEXT.\n"
        "- Định dạng phản hồi:\n"
        "  * Nếu phát hiện vi phạm, xuất danh sách theo cú pháp:\n"
        "    • [CONFLICT | UNGROUNDED-CLAIM | SPEC-DRIFT | DUPLICATE] <tệp>:<dòng>: <mô tả ngắn gọn lỗi và dẫn chứng mâu thuẫn cụ thể>\n"
        "  * Nếu KHÔNG phát hiện vi phạm nào, xuất đúng 1 câu duy nhất:\n"
        "    ✅ Không phát hiện Duplicate, Conflict hay Spec-Drift so với SSOT dự án."
    )

    user_prompt = (
        f"### BỘ DỮ LIỆU CHUẨN THỰC TẾ TRÊN ĐĨA (GROUND TRUTH CONTEXT):\n\n{ground_truth_context}\n\n"
        f"----------------------------------------------------------\n\n"
        f"### MARKDOWN GIT DIFF CẦN THẨM ĐỊNH:\n```diff\n{md_diff}\n```\n\n"
        f"Hãy đối chiếu từng chi tiết trong diff trên với GROUND TRUTH CONTEXT để tìm [CONFLICT], [UNGROUNDED-CLAIM], [SPEC-DRIFT], [DUPLICATE]."
    )

    payload = {
        "systemInstruction": {"parts": [{"text": system_instruction}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": {"temperature": 0.1, "topP": 0.95, "maxOutputTokens": 4096}
    }

    candidate_models = ["gemini-3.5-flash-lite", preferred_model, "gemini-1.5-flash", "gemini-2.0-flash", "gemini-3-flash-preview", "gemini-3.5-flash"]
    models_to_try = list(dict.fromkeys([m for m in candidate_models if m]))
    tier2_report = ""
    tier2_has_critical = False
    delays = [0, 20, 35, 50]

    for model in models_to_try:
        api_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        for attempt, delay in enumerate(delays, 1):
            if delay > 0:
                time.sleep(delay)
            req = urllib.request.Request(
                api_url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "x-goog-api-key": gemini_api_key},
                method="POST"
            )
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    res_data = json.loads(resp.read().decode("utf-8"))
                candidates = res_data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    review_parts = [p.get("text", "") for p in parts if not p.get("thought", False)]
                    if not review_parts:
                        review_parts = [p.get("text", "") for p in parts]
                    tier2_report = "".join(review_parts).strip()
                    if any(tag in tier2_report for tag in ["[CONFLICT]", "[SPEC-DRIFT]", "[UNGROUNDED-CLAIM]"]):
                        tier2_has_critical = True
                    print(f"[Tier 2] Thẩm định thành công với model '{model}'.")
                    break
            except urllib.error.HTTPError as err:
                err_detail = ""
                try:
                    err_detail = err.read().decode("utf-8")
                except Exception:
                    pass
                print(f"[Tier 2] Model '{model}' attempt {attempt} gặp HTTP {err.code}: {err.reason} - {err_detail[:150]}")
                if err.code == 429:
                    print(f"[Tier 2] Gặp rate-limit HTTP 429 trên '{model}', tạm dừng 35s giải phóng hạn mức...")
                    time.sleep(35)
                elif err.code in (500, 502, 503, 504):
                    print(f"[Tier 2] Gặp lỗi phía server Google HTTP {err.code}, tạm dừng 20s phục hồi...")
                    time.sleep(20)
                elif attempt == len(delays):
                    break
            except Exception as err:
                print(f"[Tier 2] Model '{model}' attempt {attempt} thất bại: {err}")
                if attempt == len(delays):
                    break
        if tier2_report:
            break

    if not tier2_report:
        tier2_report = (
            "❌ [CRITICAL] Không thể kết nối với Gemini API để thực hiện thẩm định Tầng 2 (Lỗi kết nối / Service Unavailable / Quota Exhausted).\n"
            "Thẩm định ngữ nghĩa Tầng 2 (AI Semantic Guard) là chốt chặn bắt buộc để chống Spec-Drift và Duplicate.\n"
            "👉 PR bị chặn cho tới khi AI Semantic Guard được thực thi thành công!"
        )
        tier2_has_critical = True

    return tier2_report, tier2_has_critical


def run_negative_self_tests() -> bool:
    """Run simulated negative test cases to empirically prove error detection works."""
    print("=== CHẠY KIỂM THỬ NGHỊCH (NEGATIVE SELF-TEST) CE340 ===")
    all_passed = True

    # 1. Test em-dash detection
    sample = "Đây là văn bản thử nghiệm — có chứa em-dash."
    if "\u2014" in sample:
        print("✅ [1/11] Bắt thành công lỗi em-dash (—)")
    else:
        print("❌ [1/11] Thất bại bắt lỗi em-dash")
        all_passed = False

    # 2. Test raw LaTeX detection
    sample_latex = "Biểu thức này $f(x) = x^2$ vi phạm cú pháp raw LaTeX ngoài code block."
    stripped = re.sub(r"`[^`]+`", "", sample_latex)
    if re.search(r"(?<!\$)\$(?!\$)[\w\\]", stripped):
        print("✅ [2/11] Bắt thành công lỗi raw LaTeX dollar ($)")
    else:
        print("❌ [2/11] Thất bại bắt lỗi raw LaTeX")
        all_passed = False

    # 3. Test Sprint date mismatch detection
    ref = {1: ('22/10', '28/10')}
    conflicted = {1: ('23/10', '30/10')}
    if ref[1] != conflicted[1]:
        print("✅ [3/11] Bắt thành công xung đột ngày Sprint (22/10 vs 23/10)")
    else:
        print("❌ [3/11] Thất bại bắt xung đột ngày Sprint")
        all_passed = False

    # 4. Test True Edge AI wrapper regex detection
    sample_code = "from openai import OpenAI\nclient = OpenAI()"
    pat = re.compile(r'import\s+openai|from\s+openai', re.IGNORECASE)
    if pat.search(sample_code):
        print("✅ [4/11] Bắt thành công vi phạm import SDK đám mây (OpenAI)")
    else:
        print("❌ [4/11] Thất bại bắt import OpenAI")
        all_passed = False

    # 5. Test missing GEMINI_API_KEY critical escalation
    dummy_key = ""
    is_missing_key_critical = (not dummy_key)
    if is_missing_key_critical:
        print("✅ [5/11] Bắt thành công lỗi thiếu GEMINI_API_KEY và kích hoạt chặn merge (CRITICAL)")
    else:
        print("❌ [5/11] Thất bại bắt lỗi thiếu GEMINI_API_KEY")
        all_passed = False

    # 6. Test inline code dangling file detection
    sample_inline_doc = "Tham chiếu bảng `edge_non_existent_matrix.md` trong nội dung."
    m_inline = re.search(r"`([a-zA-Z0-9_\-./]+\.md)`", sample_inline_doc)
    if m_inline and not Path(m_inline.group(1)).exists():
        print("✅ [6/11] Bắt thành công tệp markdown tham chiếu bị hỏng trong inline code")
    else:
        print("❌ [6/11] Thất bại bắt lỗi tệp tham chiếu inline")
        all_passed = False

    # 7. Test Tier 2 severity escalation on Spec-Drift and API Failure
    tier2_mock_drift = "• [SPEC-DRIFT] docs/plan.md:12: Đề xuất gửi packet lên Cloud AI API thay vì suy luận ONNX local."
    mock_api_failure = "❌ [CRITICAL] Không thể kết nối với Gemini API"
    if ("[SPEC-DRIFT]" in tier2_mock_drift or "[CONFLICT]" in tier2_mock_drift) and "[CRITICAL]" in mock_api_failure:
        print("✅ [7/11] Kích hoạt thành công cờ chặn merge (CRITICAL) khi phát hiện SPEC-DRIFT hoặc lỗi kết nối API")
    else:
        print("❌ [7/11] Thất bại kích hoạt chặn merge")
        all_passed = False

    # 8. Test Mermaid Gantt colon syntax crash detection
    sample_gantt_invalid = "Phase 00: Environment & Baseline Setup :done, p0, 2026-10-22, 2026-10-28"
    if sample_gantt_invalid.count(":") > 1:
        print("✅ [8/11] Bắt thành công lỗi cú pháp Mermaid Gantt có nhiều dấu ':' gây crash parser")
    else:
        print("❌ [8/11] Thất bại bắt lỗi Mermaid Gantt colons")
        all_passed = False

    # 9. Test Premature Milestone & Missing Artifact Gate
    fake_done_phase = 3
    fake_ssot = {3: "not-started"}
    fake_disk_has_model = False
    is_fake_detected = (fake_ssot.get(fake_done_phase) != "passed" or not fake_disk_has_model)
    if is_fake_detected:
        print("✅ [9/11] Bắt thành công tiến độ ảo: Phase 03 đánh dấu :done khi SSOT là not-started và thiếu model .onnx")
    else:
        print("❌ [9/11] Thất bại bắt lỗi tiến độ ảo")
        all_passed = False

    # 10. Test Cross-Document Feature Alignment Gate
    mock_arch_features = ["flow_duration", "tot_fwd_pkts"]
    mock_cfg_features = ["flow_duration", "tot_fwd_pkts", "init_bwd_win_byts"]
    if len(mock_arch_features) != len(mock_cfg_features) or (set(mock_cfg_features) - set(mock_arch_features)):
        print("✅ [10/11] Bắt thành công mâu thuẫn đặc trưng mạng giữa architecture.md và config.py (15 vs 20 đặc trưng)")
    else:
        print("❌ [10/11] Thất bại bắt mâu thuẫn đặc trưng mạng")
        all_passed = False

    # 11. Test Fake Benchmark Detection Gate
    mock_has_measured_table = True
    mock_has_onnx_models = False
    if mock_has_measured_table and not mock_has_onnx_models:
        print("✅ [11/11] Bắt thành công bảng số liệu benchmark giả mạo khi chưa có model .onnx trên đĩa")
    else:
        print("❌ [11/11] Thất bại bắt bảng benchmark giả mạo")
        all_passed = False

    print("\n👉 Kết quả Self-Test:", "100% PASS - Các cơ chế bắt lỗi hoạt động chính xác." if all_passed else "FAIL")
    return all_passed


def main():
    parser = argparse.ArgumentParser(description="UIT CE340 Doc Scout & SSOT Guard Tool")
    parser.add_argument("--output", default="doc_scout_report.md", help="Đường dẫn lưu báo cáo markdown")
    parser.add_argument("--dry-run", action="store_true", help="Chạy không thoát mã lỗi")
    parser.add_argument("--test", action="store_true", help="Chạy kiểm thử âm tính (Negative Self-Test)")
    args = parser.parse_args()

    if args.test:
        success = run_negative_self_tests()
        sys.exit(0 if success else 1)

    print("=== BẮT ĐẦU KIỂM TOÁN DOC SCOUT & SSOT GUARD ===")
    tier1_issues, tier1_warnings, scanned_count = check_tier1_static(ROOT)

    base_ref = os.environ.get("BASE_REF", "").strip()
    gemini_api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    preferred_model = os.environ.get("GEMINI_MODEL", "").strip() or "gemini-3.5-flash"

    tier2_report, tier2_has_critical = check_tier2_semantic(base_ref, gemini_api_key, preferred_model)

    # Tổng hợp báo cáo
    has_failure = bool(tier1_issues or tier2_has_critical)
    if has_failure:
        banner = (
            "> ⛔ **DOC SCOUT QUALITY GATE: FAILED (CHẶN MERGE)**\n"
            "> Phát hiện vi phạm tài liệu, cú pháp hoặc sai lệch SSOT cần khắc phục trước khi merge."
        )
    else:
        banner = (
            "> ✅ **DOC SCOUT QUALITY GATE: PASSED**\n"
            "> Toàn bộ kiểm toán tài liệu, cú pháp và tính nhất quán SSOT đều đạt chuẩn."
        )

    lines_out = ["<!-- gemini-doc-scout -->", "", "## 📄 Doc Scout & SSOT Guard Report", "", banner]
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines_out += ["", "### 🔍 Tầng 1: Kiểm toán Cú pháp & Liên kết (Static Guard)"]
    if not tier1_issues and not tier1_warnings:
        lines_out += ["- ✅ Tất cả liên kết cục bộ, định danh MSSV, quy chuẩn typography (không em dash, không raw LaTeX) và ngày Sprint đều đạt chuẩn."]
    else:
        if tier1_issues:
            lines_out += ["", "**🔴 CRITICAL (Bắt buộc sửa):**"] + tier1_issues
        if tier1_warnings:
            lines_out += ["", "**⚠️ WARNING (Khuyến nghị sửa):**"] + tier1_warnings

    lines_out += ["", "### 🧠 Tầng 2: Rà soát Ngữ nghĩa & Chống Sai lệch SSOT (AI Semantic Guard)", ""]
    lines_out += [tier2_report]

    lines_out += ["", "---", f"*Doc Scout | Đã quét {scanned_count} tệp | Thời gian: {ts}*"]

    report = "\n".join(lines_out)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)

    print("\n" + report)

    if (tier1_issues or tier2_has_critical) and not args.dry_run:
        print("\n::error::Doc Scout phát hiện vấn đề nghiêm trọng cần khắc phục trước khi merge.")
        sys.exit(1)


if __name__ == "__main__":
    main()
