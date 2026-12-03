#!/usr/bin/env python3
"""
Dedicated Progress Log Verifier for CE340 EdgeGuard NIDS.
Enforces Event Log schema, reverse chronological order, 8 PR lifecycle fields, and typography.
Course: CE340 - GVHD: ThS. Phan Đình Duy | Team: 25730067 & 25730013
"""

import re
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "docs" / "progress-log.md"

# Mandatory base PRs that MUST be present and verified as merged (PR #1 through PR #30)
MANDATORY_MERGED_PRS = set(range(1, 31))

# Any PR from #31 onward may appear (open, under review or merged): GitHub numbers PRs sequentially,
# so a new PR does not have to register itself here.
FIRST_OPEN_PR = 31

# Same-day order for PRs already logged (higher rank = newer event, placed higher). A PR missing from
# this table is only checked for reverse-chronological dates, so parallel PRs do not all edit this line.
PR_SAME_DAY_RANK = {
    43: 460,
    41: 450,
    39: 440, 40: 435, 38: 430, 42: 420, 37: 370, 36: 360, 35: 350, 34: 340, 33: 330, 32: 320, 30: 300, 29: 290, 28: 280, 27: 270, 26: 260, 25: 250, 24: 240, 23: 230, 22: 220, 21: 210, 20: 200,
    16: 160, 19: 159, 17: 158, 18: 157, 15: 150, 14: 149, 13: 148,
    12: 147, 11: 146, 10: 145, 8: 80, 7: 79, 9: 78, 6: 77, 4: 41,
    5: 40, 3: 30, 2: 20, 1: 10,
}

MANDATORY_FIELDS = [
    "* **Mã PR & Issue:**", "* **Thuộc Sprint & Phase:**",
    "* **Tác giả (Author):**", "* **Người phản biện (Reviewer):**",
    "* **Khởi đầu & Động lực (Initial Scope):**",
    "* **Diễn tiến Review & Sửa đổi (Revisions & Iterations):**",
    "* **Nhiệm vụ nghiệm thu cuối cùng (Final Merged Deliverables):**",
    "* **Kiểm chứng thực nghiệm (Empirical Verification):**",
]


def check_typography(content: str) -> bool:
    ok = True
    if "\u2014" in content:
        print("  [FAILED] Typography: Contains em-dash ('\\u2014')")
        ok = False
    cleaned = re.sub(r"```[\s\S]*?```", "", content)
    cleaned = re.sub(r"`[^`\n]*?`", "", cleaned)
    if re.search(r"(?<!\$)\$(?!\$)[\w\\]", cleaned):
        print("  [FAILED] Typography: Contains raw LaTeX dollar ($)")
        ok = False
    return ok


def check_headers_and_metadata(content: str) -> bool:
    ok = True
    h1_match = re.search(r"^#\s+NHẬT KÝ TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN CE340", content, re.M)
    h2_match = re.search(r"^##\s+DỰ ÁN: EDGEGUARD NIDS", content, re.M)
    if not (h1_match and h2_match):
        print("  [FAILED] Headers: Missing standard H1 or H2 title")
        ok = False

    meta_reqs = [
        ("Học phần", ["CE340", "CE340.G12.LT.TTNT"]), ("GVHD", ["Phan Đình Duy"]),
        ("Nhóm sinh viên", ["50% - 50%", "25730067", "25730013"]),
        ("Kế hoạch thực thi chi tiết", ["plans/edgeguard-nids-full-submit/plan.md"]),
    ]
    for label, keywords in meta_reqs:
        found = any(k in content for k in keywords)
        if not found:
            print(f"  [FAILED] Metadata: Missing mandatory '{label}' info")
            ok = False
    return ok


def parse_and_validate_entries(main_body: str) -> tuple[bool, set[int]]:
    entry_pattern = re.compile(r"^### [🟢🟡] Ngày (\d{2}/\d{2}/\d{4}): (.+)$", re.M)
    matches = list(entry_pattern.finditer(main_body))
    if not matches:
        print("  [FAILED] Entries: No entries matching '### [🟢🟡] Ngày DD/MM/YYYY:' found")
        return False, set()

    ok = True
    found_prs = set()
    prev_date = None
    prev_rank = 999999

    for i, m in enumerate(matches):
        date_str = m.group(1)
        title = m.group(2)
        curr_date = datetime.strptime(date_str, "%d/%m/%Y")
        start_pos = m.end()
        end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(main_body)
        entry_text = main_body[start_pos:end_pos]

        pr_m = re.search(r"\bPR #?(\d+)\b", title) or re.search(r"\* \*\*Mã PR & Issue:\*\*.*?PR #?(\d+)", entry_text)
        pr_num = int(pr_m.group(1)) if pr_m else None
        curr_rank = PR_SAME_DAY_RANK.get(pr_num) if pr_num else 0

        if prev_date is not None:
            if curr_date > prev_date:
                print(f"  [FAILED] Reverse Chrono: {date_str} appears after earlier date {prev_date.strftime('%d/%m/%Y')}")
                ok = False
            elif curr_date == prev_date and pr_num and None not in (curr_rank, prev_rank) and curr_rank > prev_rank:
                print(f"  [FAILED] Same-day order: PR #{pr_num} (rank {curr_rank}) placed below lower rank {prev_rank}")
                ok = False

        prev_date = curr_date
        prev_rank = curr_rank

        if pr_num:
            found_prs.add(pr_num)
            for f in MANDATORY_FIELDS:
                if f not in entry_text:
                    print(f"  [FAILED] PR #{pr_num}: Missing field '{f}'")
                    ok = False

            auth_m = re.search(r"\* \*\*Tác giả \(Author\):\*\*(.+)", entry_text)
            if not auth_m or not ("25730067" in auth_m.group(1) or "25730013" in auth_m.group(1)):
                print(f"  [FAILED] PR #{pr_num}: Author must contain 25730067 or 25730013")
                ok = False

            rev_m = re.search(r"\* \*\*Người phản biện \(Reviewer\):\*\*(.+)", entry_text)
            if not rev_m or not any(x in rev_m.group(1) for x in ["25730067", "25730013", "Gemini", "Phan Đình Duy"]):
                print(f"  [FAILED] PR #{pr_num}: Reviewer must contain 25730067, 25730013, or Gemini")
                ok = False

            rev_sec = re.search(r"\* \*\*Diễn tiến Review & Sửa đổi \(Revisions & Iterations\):\*\*([\s\S]*?)(?=\* \*\*|$)", entry_text)
            if rev_sec:
                bullets = [ln.strip() for ln in rev_sec.group(1).splitlines() if ln.strip().startswith(("-", "*", "1.", "2."))]
                if len(bullets) < 2:
                    print(f"  [FAILED] PR #{pr_num}: Revisions & Iterations has fewer than 2 detail lines")
                    ok = False

    return ok, found_prs


def check_appendix_and_closed_prs(appendix: str, main_body: str) -> bool:
    ok = True
    if "## 📌 PHỤ LỤC:" not in appendix and "## 📌 PHỤ LỤC:" not in main_body:
        print("  [FAILED] Appendix: Missing section '## 📌 PHỤ LỤC:'")
        ok = False
    return ok


def verify_progress_log() -> bool:
    if not LOG_FILE.is_file():
        print(f"  [FAILED] File does not exist: {LOG_FILE}")
        return False

    content = LOG_FILE.read_text(encoding="utf-8")
    app_split = content.split("## 📌 PHỤ LỤC:")
    main_body = app_split[0]
    appendix = ("## 📌 PHỤ LỤC:" + app_split[1]) if len(app_split) > 1 else ""

    typo_ok = check_typography(content)
    hdr_ok = check_headers_and_metadata(main_body)
    entries_ok, found_prs = parse_and_validate_entries(main_body)
    app_ok = check_appendix_and_closed_prs(appendix, main_body)

    missing_mandatory = MANDATORY_MERGED_PRS - found_prs
    if missing_mandatory:
        print(f"  [FAILED] Coverage: Missing mandatory merged PRs {sorted(missing_mandatory)}")
        return False

    unexpected_prs = {n for n in found_prs if n not in MANDATORY_MERGED_PRS and n < FIRST_OPEN_PR}
    if unexpected_prs:
        print(f"  [FAILED] Coverage: Unexpected PRs found {sorted(unexpected_prs)}")
        return False

    if typo_ok and hdr_ok and entries_ok and app_ok:
        print(f"  [PASSED] progress-log.md valid: {len(found_prs)} PRs verified in reverse chronological order.")
        return True
    return False


if __name__ == "__main__":
    print("=" * 65 + "\n  VERIFY PROGRESS LOG (CE340 EDGEGUARD NIDS)\n" + "=" * 65)
    success = verify_progress_log()
    print("=" * 65)
    sys.exit(0 if success else 1)
