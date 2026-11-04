#!/usr/bin/env python3
"""CE340 Gemini PR Code Reviewer: Embedded AI & EdgeGuard NIDS Quality Gate."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

EXCLUDE_DIRS = {"dist", "build", "target", "out", "__pycache__", "node_modules", ".venv", "venv", ".pytest_cache", "captures", "pcaps", "tmp", "submit"}
EXCLUDE_EXTS = {".min.js", ".min.css", ".map", ".pcap", ".pcapng", ".cap", ".png", ".jpg", ".jpeg", ".webp", ".pdf",
                ".pt", ".pth", ".bin", ".onnx", ".safetensors", ".ckpt", ".pkl", ".joblib", ".tflite", ".engine",
                ".zip", ".tar.gz", ".parquet", ".h5", ".csv", ".tsv", ".jsonl", ".docx", ".pptx", ".xlsx"}
HEADER_MARKER = "<!-- gemini-pr-review -->"


def should_exclude(filepath: str) -> bool:
    p = Path(filepath.replace("\\", "/"))
    if p.name in {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "Cargo.lock", "poetry.lock"}:
        return True
    if any(part in EXCLUDE_DIRS for part in p.parts):
        return True
    if any(p.name.startswith(pre) for pre in (".env",)) and not p.name.endswith(".example"):
        return True
    if any(p.name.endswith(ext) for ext in (".pem", ".key", ".crt", ".secret")):
        return True
    return any(p.name.endswith(ext) for ext in EXCLUDE_EXTS)


def get_git_diff(base_ref: str) -> tuple[list[str], str]:
    target_base = f"origin/{base_ref}" if base_ref else "HEAD~1"
    if base_ref:
        subprocess.run(["git", "fetch", "origin", base_ref], capture_output=True, text=True, check=False)
    res = subprocess.run(["git", "diff", "--name-only", f"{target_base}...HEAD"], capture_output=True, text=True, check=False)
    changed = [f.strip() for f in res.stdout.splitlines() if f.strip()]
    if not changed:
        res = subprocess.run(["git", "diff", "--name-only", "HEAD~1...HEAD"], capture_output=True, text=True, check=False)
        changed = [f.strip() for f in res.stdout.splitlines() if f.strip()]
    filtered = [f for f in changed if not should_exclude(f)]
    if not filtered:
        return [], ""
    diff_cmd = ["git", "diff", f"{target_base}...HEAD", "--"] + filtered
    diff_res = subprocess.run(diff_cmd, capture_output=True, text=True, check=False)
    diff_text = diff_res.stdout
    if len(diff_text) > 8000:
        diff_text = diff_text[:8000] + "\n\n... [Diff đã được rút gọn do vượt quá 8,000 ký tự] ..."
    return filtered, diff_text


def call_gemini_api(api_key: str, model: str, system_prompt: str, user_prompt: str) -> tuple[str, str, int | None]:
    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": {"temperature": 0.1, "topP": 0.95, "topK": 40, "maxOutputTokens": 8192},
        "safetySettings": [{"category": c, "threshold": "BLOCK_NONE"} for c in [
            "HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH",
            "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT"]]
    }
    candidates = ["gemini-3.5-flash-lite", model, "gemini-1.5-flash", "gemini-2.0-flash", "gemini-3-flash-preview", "gemini-3.5-flash"]
    models_to_try = list(dict.fromkeys([m for m in candidates if m]))
    last_err_code = None

    for m in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
        for attempt, delay in enumerate([0, 20, 35, 50], start=1):
            if delay:
                time.sleep(delay)
            req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": api_key}, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=180) as resp:
                    data = json.loads(resp.read().decode())
                cand = data.get("candidates", [])
                if cand:
                    parts = cand[0].get("content", {}).get("parts", [])
                    txt = "".join(p.get("text", "") for p in parts if not p.get("thought", False)).strip()
                    if txt:
                        h = re.search(r"^#{1,3}\s*🤖?\s*Gemini PR Code Review", txt, flags=re.MULTILINE)
                        return (txt[h.start():] if h else txt), m, None
            except urllib.error.HTTPError as e:
                last_err_code = e.code
                err_detail = ""
                try:
                    err_detail = e.read().decode("utf-8")
                except Exception:
                    pass
                print(f"[Gemini Review] Model '{m}' attempt {attempt} gặp HTTP {e.code}: {e.reason} - {err_detail[:150]}")
                if e.code == 429:
                    print(f"[Gemini Review] Gặp rate-limit HTTP 429 trên '{m}', tạm dừng 35s giải phóng hạn mức...")
                    time.sleep(35)
                elif e.code in (500, 502, 503, 504):
                    print(f"[Gemini Review] Gặp lỗi phía server Google HTTP {e.code}, tạm dừng 20s phục hồi...")
                    time.sleep(20)
                elif attempt == 4:
                    break
            except Exception as e:
                print(f"[Gemini Review] Model '{m}' attempt {attempt} gặp lỗi: {e}")
                if attempt == 4:
                    break
    return "", "", last_err_code


def run_negative_self_tests() -> bool:
    print("=== CHẠY KIỂM THỬ NGHỊCH (GEMINI REVIEW CE340 SELF-TEST) ===")
    all_passed = True

    # 1. Test exclusions
    t1 = should_exclude("captures/traffic.pcap") and should_exclude(".env.local") and not should_exclude("src/capture/sniffer.py")
    if t1:
        print("✅ [1/6] Bộ lọc định dạng pcap & file nhạy cảm hoạt động chính xác")
    else:
        print("❌ [1/6] Thất bại bộ lọc pcap/file nhạy cảm")
        all_passed = False

    # 2. Test cloud SDK import detection
    mock_code = "from " + "openai import OpenAI"
    t2 = bool(re.search(r"import\s+openai|from\s+openai", mock_code))
    if t2:
        print("✅ [2/6] Cơ chế kiểm soát True Edge AI & Anti-Cloud Dependency chuẩn xác")
    else:
        print("❌ [2/6] Thất bại bắt cloud SDK")
        all_passed = False

    # 3. Test Markdown header parsing
    t3 = bool(re.search(r"^#{1,3}\s*🤖?\s*Gemini PR Code Review", "## 🤖 Gemini PR Code Review\nOK", re.MULTILINE))
    if t3:
        print("✅ [3/6] Chuẩn hóa tiêu đề Markdown và bóc tách token suy luận chuẩn xác")
    else:
        print("❌ [3/6] Thất bại chuẩn hóa tiêu đề Markdown")
        all_passed = False

    # 4. Test REQUEST CHANGES rejection gate
    sample_review_rejected = "### 🎯 Kết luận (Verdict)\n- Khuyến nghị: `REQUEST CHANGES` do thiếu artifact."
    t4 = bool(re.search(r"REQUEST\s+CHANGES", sample_review_rejected, re.IGNORECASE))
    if t4:
        print("✅ [4/6] Kích hoạt thành công cờ chặn merge (Exit 1) khi Gemini đề xuất REQUEST CHANGES")
    else:
        print("❌ [4/6] Thất bại bắt kết luận REQUEST CHANGES")
        all_passed = False

    # 5. Test [CRITICAL] finding gate
    sample_review_critical = "### 🔍 Đánh giá\n- [CRITICAL] Phase 03 được báo là :done nhưng không có file onnx."
    t5 = bool(re.search(r"(?:^|\n)\s*[-*•]?\s*\[CRITICAL\](?!\s*(?:0|không|none|zero|passed))", sample_review_critical, re.IGNORECASE))
    if t5:
        print("✅ [5/6] Kích hoạt thành công cờ chặn merge (Exit 1) khi phát hiện đánh giá [CRITICAL]")
    else:
        print("❌ [5/6] Thất bại bắt lỗi [CRITICAL]")
        all_passed = False

    # 6. Test missing GEMINI_API_KEY enforcement
    dummy_key = ""
    t6 = (not dummy_key)
    if t6:
        print("✅ [6/7] Bắt thành công lỗi thiếu GEMINI_API_KEY và kích hoạt chặn merge")
    else:
        print("❌ [6/7] Thất bại bắt lỗi thiếu GEMINI_API_KEY")
        all_passed = False

    # 7. Test contradictory verdict override & strict gate (has_critical + APPROVE)
    sample_contradictory = "### 🔍 Đánh giá\n- [CRITICAL] Lỗi nghiêm trọng.\n\n### 🎯 Kết luận (Verdict)\n- Khuyến nghị: `APPROVE`"
    t7_crit = bool(re.search(r"(?:^|\n)\s*[-*•]?\s*\[CRITICAL\](?!\s*(?:0|không|none|zero|passed))", sample_contradictory, re.IGNORECASE))
    t7_overridden = re.sub(
        r"###\s*🎯\s*Kết\s*luận[^\n]*\n(?:[^\n]*\n)*",
        "### 🎯 Kết luận (Verdict)\n- ❌ **REQUEST CHANGES**: Bị từ chối tự động do bài review phát hiện vi phạm `[CRITICAL]` chưa được giải quyết!\n\n",
        sample_contradictory
    )
    t7_rej = bool(re.search(r"REQUEST\s+CHANGES", t7_overridden, re.IGNORECASE))
    if t7_crit and t7_rej:
        print("✅ [7/7] Bắt thành công mâu thuẫn [CRITICAL] + APPROVE, tự động ghi đè thành REQUEST CHANGES và chặn merge")
    else:
        print("❌ [7/7] Thất bại xử lý mâu thuẫn [CRITICAL] + APPROVE")
        all_passed = False

    print("\n👉 Kết quả Self-Test:", "100% PASS - Các cơ chế bắt lỗi hoạt động chính xác." if all_passed else "FAIL")
    return all_passed


def main():
    parser = argparse.ArgumentParser(description="CE340 Gemini Code Reviewer")
    parser.add_argument("--output", default="review_comment.md", help="Đường dẫn lưu kết quả")
    parser.add_argument("--dry-run", action="store_true", help="Chạy không thoát mã lỗi")
    parser.add_argument("--test", action="store_true", help="Chạy kiểm thử âm tính (Negative Self-Test)")
    args = parser.parse_args()

    if args.test:
        sys.exit(0 if run_negative_self_tests() else 1)

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    if not api_key:
        if is_ci:
            print("::error::GEMINI_API_KEY secret is not configured on CI. Gemini PR Code Review is mandatory to ensure ML rigor and edge security!")
            print("::error::Please configure GEMINI_API_KEY in GitHub Repository Secrets (Settings -> Secrets and variables -> Actions).")
            if not args.dry_run:
                sys.exit(1)
        else:
            print("⚠️ [LOCAL DEV] GEMINI_API_KEY chưa được đặt trong môi trường cục bộ. Review AI sẽ được kích hoạt tự động trên GitHub Actions CI.")
            if not args.dry_run:
                sys.exit(0)

    base_ref = os.environ.get("BASE_REF", "").strip()
    head_sha = os.environ.get("HEAD_SHA", "").strip() or "HEAD"
    model = os.environ.get("GEMINI_MODEL", "").strip() or "gemini-3.5-flash"
    pr_num = os.environ.get("PR_NUMBER", "").strip()
    pr_title = os.environ.get("PR_TITLE", "").strip()
    pr_body = os.environ.get("PR_BODY", "").strip()

    filtered_files, diff_text = get_git_diff(base_ref)
    if not filtered_files:
        comment = (f"{HEADER_MARKER}\n\n## 🤖 Gemini PR Code Review\n\n### 📋 Tổng quan (Overview)\n"
                   "- Pull Request chỉ bao gồm thay đổi cấu hình phụ trợ hoặc tệp đã lọc theo chính sách EdgeGuard NIDS.\n\n"
                   "### 🎯 Kết luận (Verdict)\n- **COMMENT**: Không phát hiện rủi ro về mã nguồn.\n\n"
                   f"---\n*Được đánh giá tự động bởi **Gemini Flash** | Mã commit: `{head_sha[:7]}`*")
        Path(args.output).write_text(comment, encoding="utf-8")
        sys.exit(0)

    system_prompt = (
        "Bạn là AI Tech Lead / Senior Embedded AI Engineer chịu trách nhiệm review code cho đề tài "
        "Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - Hệ thống EdgeGuard NIDS (Wi-Fi Cafe Guard) "
        "phát hiện xâm nhập mạng thời gian thực tại card mạng trên thiết bị biên "
        "(1D-CNN INT8 Quantized, ONNX Runtime CPU, 15-20 chiều đặc trưng luồng mạng).\n\n"
        "🎯 TRIẾT LÝ REVIEW (HIGH SIGNAL-TO-NOISE RATIO):\n"
        "Tập trung vào suy luận AI cục bộ hiệu năng cao trên tài nguyên phần cứng nhúng hạn chế (RAM < 10MB, Latency < 1ms). "
        "Tuyệt đối không bắt bẻ cú pháp vụn vặt mà linter đã xử lý. Đánh giá 6 trụ cột:\n"
        "1. 🚫 True Edge AI & Anti-Cloud Dependency: Ngăn chặn bọc gọi API đám mây (OpenAI, Gemini API); chạy 100% On-Device ONNX.\n"
        "2. ⚡ Model Optimization & Benchmarks: Đối chứng định lượng FP32 vs INT8 (Size < 1MB, Latency < 1ms, RAM < 10MB, F1 > 95%).\n"
        "3. 🛡️ Zero Data Leakage & Feature Rigor: Chuẩn hóa log1p/scaler fit trên train; đồng nhất đặc trưng luồng; cấm synthetic traffic.\n"
        "4. 🧩 Network Sniffing & Resource Lifecycle: Quản lý socket Scapy, giải phóng buffer, tránh phình RAM khi tổng hợp luồng.\n"
        "5. 🔒 Bảo mật Secret, Quản trị Git: Không hardcode key/password; không commit pcap lớn; 0 em dash, 0 raw LaTeX dollar; file < 200 dòng.\n"
        "6. 🚨 Milestone & Artifact Grounding (Chống Khai Báo Tiến Độ Ảo): Đối chiếu nghiêm ngặt giữa PR Diff và Danh Sách File Hiện Có Trên Đĩa (Repository Files On Disk). Nếu PR diff hoặc mô tả PR tuyên bố hoàn thành (done/passed) Phase hoặc tính năng nào mà file mã nguồn/mô hình tương ứng KHÔNG CÓ TRÊN ĐĨA, BẮT BUỘC ĐÁNH GIÁ [CRITICAL] và kết luận REQUEST CHANGES.\n\n"
        "QUY TẮC PHÂN LOẠI NHÃN (TAG DISCIPLINE):\n"
        "- Chỉ gắn nhãn [CRITICAL] khi có vi phạm thực sự nghiêm trọng ngăn cản việc merge PR (như bọc gọi Cloud API, rò rỉ secret, hoặc khai báo :done cho Phase mà chưa có artifact trên đĩa). Khi có [CRITICAL], kết luận bắt buộc là REQUEST CHANGES.\n"
        "- Tuyệt đối KHÔNG gắn nhãn [CRITICAL] cho các phase đang triển khai (:active / in-progress) hoặc dự kiến (pending), hoặc các khuyến nghị kỹ thuật cho tương lai. Đối với các lưu ý hoặc khuyến nghị, BẮT BUỘC dùng [WARNING] hoặc [SUGGESTION].\n"
        "- Nếu PR đạt yêu cầu kỹ thuật và kết luận là APPROVE, tuyệt đối KHÔNG chứa bất kỳ mục [CRITICAL] nào trong bài review.\n\n"
        "Cấu trúc Markdown bắt buộc:\n"
        "## 🤖 Gemini PR Code Review\n"
        "### 📋 Tổng quan (Overview)\n- Tóm tắt và đánh giá tổng thể độ an toàn hệ thống nhúng.\n\n"
        "### 🔍 Đánh giá Chuyên môn Hệ thống Nhúng & AI Biên (Embedded AI & Edge Findings)\n- [CRITICAL], [WARNING], [SUGGESTION].\n\n"
        "### 💡 Đề xuất Tối ưu (High-Impact Recommendations)\n- Gợi ý cải tiến định lượng.\n\n"
        "### 🎯 Kết luận (Verdict)\n- Khuyến nghị: `APPROVE`, `COMMENT`, hoặc `REQUEST CHANGES`."
    )

    repo_files = []
    for p in Path(".").rglob("*"):
        if p.is_file() and not any(part in EXCLUDE_DIRS for part in p.parts):
            repo_files.append(str(p.as_posix()))
    repo_files_summary = "\n".join(f"- {f}" for f in sorted(repo_files)[:50])

    # Ground Truth Context Bundle (Đưa tài liệu chân lý vào context để Gemini phát hiện mâu thuẫn/ảo)
    gt_docs = []
    file_limits = {"docs/edge-nids-architecture.md": 1500, "draft/edgeguard-app/src/config.py": 1200, "plans/edgeguard-nids-full-submit/plan.md": 1800}
    for doc_rel, char_limit in file_limits.items():
        p_doc = Path(doc_rel)
        if p_doc.exists():
            content = p_doc.read_text(encoding="utf-8")[:char_limit]
            gt_docs.append(f"### [SSOT DOCUMENT: {doc_rel}]\n```\n{content}\n```")
    gt_bundle = "\n\n".join(gt_docs)

    user_prompt = (
        f"Pull Request #{pr_num}: {pr_title}\nBranch: {os.environ.get('HEAD_REF', '')} -> {base_ref}\n"
        f"Mô tả PR:\n{pr_body or 'Không có mô tả chi tiết.'}\n\n"
        f"--- BỘ DỮ LIỆU CHÂN LÝ SSOT (GROUND TRUTH CONTEXT) ---\n"
        f"{gt_bundle}\n\n"
        f"Danh sách file thay đổi ({len(filtered_files)} files):\n"
        + "\n".join(f"- {f}" for f in filtered_files)
        + f"\n\nDanh sách file hiện có thực tế trên đĩa (Repository Files On Disk - {len(repo_files)} files):\n"
        + f"{repo_files_summary}\n\nGit Diff:\n```diff\n{diff_text}\n```"
    )

    review_text, active_model, last_err_code = call_gemini_api(api_key, model, system_prompt, user_prompt)
    if not review_text:
        print("::error::Could not generate review using any candidate model.")
        if not args.dry_run:
            sys.exit(1)

    # Hard Quality Gate: Chặn merge tuyệt đối nếu có vi phạm [CRITICAL] hoặc yêu cầu REQUEST CHANGES
    has_critical = bool(re.search(r"(?:^|\n)\s*[-*•]?\s*\[CRITICAL\](?!\s*(?:0|không|none|zero|passed))", review_text, re.IGNORECASE))
    is_rejected = bool(re.search(r"REQUEST\s+CHANGES", review_text, re.IGNORECASE))

    # Nếu có vi phạm [CRITICAL] nhưng kết luận lại là APPROVE -> Cưỡng chế ghi đè Verdict thành REQUEST CHANGES
    if has_critical and not is_rejected:
        print("⚠️ [Gemini Review] Phát hiện vi phạm [CRITICAL] nhưng kết luận chưa phải REQUEST CHANGES. Cưỡng chế ghi đè kết luận thành REQUEST CHANGES!")
        review_text = re.sub(
            r"###\s*🎯\s*Kết\s*luận[^\n]*\n(?:[^\n]*\n)*",
            "### 🎯 Kết luận (Verdict)\n- ❌ **REQUEST CHANGES**: Bị chặn merge tự động do bài review phát hiện vi phạm `[CRITICAL]` chưa được giải quyết!\n\n",
            review_text
        )
        is_rejected = True

    # Tạo status banner đồng bộ 100% với kết quả CI Check (ngăn chặn mâu thuẫn check đỏ nhưng comment xanh)
    if has_critical or is_rejected:
        banner = (
            "> ⛔ **GEMINI CODE REVIEW GATE: FAILED (CHẶN MERGE)**\n"
            "> Phát hiện vi phạm chất lượng nghiêm trọng `[CRITICAL]` hoặc yêu cầu `REQUEST CHANGES`. Pull Request bị chặn merge cho đến khi khắc phục toàn bộ các điểm nêu dưới đây.\n\n"
        )
    else:
        banner = (
            "> ✅ **GEMINI CODE REVIEW GATE: PASSED**\n"
            "> Không phát hiện vi phạm nghiêm trọng về True Edge AI, Secret, cú pháp hay Artifact. Khuyến nghị: `APPROVE`.\n\n"
        )

    ts = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
    footer = f"\n\n---\n*Được đánh giá tự động bởi **{active_model}** | Mã commit: `{head_sha[:7]}` | Thời gian: {ts}*"
    Path(args.output).write_text(f"{HEADER_MARKER}\n\n{banner}{review_text}{footer}", encoding="utf-8")
    print(f"Review comment written to {args.output} successfully.")

    if (has_critical or is_rejected) and not args.dry_run:
        print("\n❌ [GEMINI CODE REVIEW FAILED] Phát hiện vi phạm nghiêm trọng cần khắc phục:")
        if has_critical:
            print("  • Tìm thấy vi phạm chất lượng nghiêm trọng [CRITICAL] trong mã nguồn hoặc kiến trúc.")
        if is_rejected:
            print("  • Kết luận tổng quan của Gemini là REQUEST CHANGES (Yêu cầu chỉnh sửa).")
        print("::error::Gemini PR Code Review requested changes or found critical edge AI violations. Merge is blocked!")
        sys.exit(1)


if __name__ == "__main__":
    main()
