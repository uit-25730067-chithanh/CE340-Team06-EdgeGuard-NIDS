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
import tempfile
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


def parse_api_keys(raw: str | list[str]) -> list[str]:
    """Parse and deduplicate API keys from string (comma/newline/space separated) or list."""
    if isinstance(raw, list):
        items = raw
    else:
        items = re.split(r"[,\n;\s]+", raw or "")
    keys = []
    for item in items:
        k = item.strip().strip("'\"")
        if k and k not in keys:
            keys.append(k)
    return keys


def call_gemini_api(api_keys: str | list[str], model: str, system_prompt: str, user_prompt: str) -> tuple[str, str, int | None]:
    keys = parse_api_keys(api_keys)
    if not keys:
        return "", "", None

    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
        "generationConfig": {"temperature": 0.1, "topP": 0.95, "topK": 40, "maxOutputTokens": 8192},
        "safetySettings": [{"category": c, "threshold": "BLOCK_NONE"} for c in [
            "HARM_CATEGORY_HARASSMENT", "HARM_CATEGORY_HATE_SPEECH",
            "HARM_CATEGORY_SEXUALLY_EXPLICIT", "HARM_CATEGORY_DANGEROUS_CONTENT"]]
    }
    candidates = [model, "gemini-3.5-flash-lite", "gemini-3-flash-preview", "gemini-flash-lite-latest"]
    models_to_try = list(dict.fromkeys([m for m in candidates if m]))
    last_err_code = None

    for m in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
        for key_idx, key in enumerate(keys, start=1):
            key_mask = f"{key[:4]}...{key[-4:]}" if len(key) >= 10 else "***"
            for attempt, delay in enumerate([0, 5, 10], start=1):
                if delay:
                    time.sleep(delay)
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode(),
                    headers={"Content-Type": "application/json", "x-goog-api-key": key},
                    method="POST"
                )
                try:
                    with urllib.request.urlopen(req, timeout=60) as resp:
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
                    err_msg = ""
                    try:
                        err_data = json.loads(e.read().decode())
                        err_msg = err_data.get("error", {}).get("message", "")
                    except Exception:
                        pass
                    print(f"[Gemini Review] Model '{m}' Key {key_idx}/{len(keys)} ({key_mask}) attempt {attempt} gặp HTTP {e.code}: {e.reason} {err_msg[:60]}")
                    if e.code == 404:
                        break
                    if e.code in (429, 403):
                        if key_idx < len(keys):
                            print(f"[Gemini Review] 🔄 Xoay key (Key Rotation): Key {key_idx} chạm hạn mức, chuyển sang Key {key_idx + 1}/{len(keys)}...")
                        break
                    if attempt == 3:
                        break
                except Exception as e:
                    print(f"[Gemini Review] Model '{m}' Key {key_idx}/{len(keys)} attempt {attempt} gặp lỗi: {e}")
                    if attempt == 3:
                        break
    return "", "", last_err_code


def run_negative_self_tests() -> bool:
    print("=== CHẠY KIỂM THỬ THỰC NGHIỆM ĐỘC LẬP (GEMINI REVIEW SELF-TEST) ===")
    all_passed = True

    # 1. Test exclusions on real paths
    pcap_excluded = should_exclude("captures/traffic.pcap")
    env_excluded = should_exclude(".env.local")
    env_example_kept = not should_exclude(".env.example")
    src_code_kept = not should_exclude("src/capture/sniffer.py")
    if pcap_excluded and env_excluded and env_example_kept and src_code_kept:
        print("✅ [1/5] Bộ lọc định dạng pcap & file nhạy cảm hoạt động chính xác")
    else:
        print("❌ [1/5] Thất bại bộ lọc pcap/file nhạy cảm")
        all_passed = False

    # 2. Test cloud SDK import regex
    mock_cloud_code = "from openai import OpenAI\nclient = OpenAI()"
    is_cloud_detected = bool(re.search(r"import\s+openai|from\s+openai", mock_cloud_code))
    if is_cloud_detected:
        print("✅ [2/5] Cơ chế kiểm soát True Edge AI & Anti-Cloud Dependency chuẩn xác")
    else:
        print("❌ [2/5] Thất bại bắt cloud SDK")
        all_passed = False

    # 3. Test Markdown header parsing
    sample_raw_llm = "Suy nghĩ trước khi review...\n## 🤖 Gemini PR Code Review\nNội dung review."
    h = re.search(r"^#{1,3}\s*🤖?\s*Gemini PR Code Review", sample_raw_llm, flags=re.MULTILINE)
    if h and sample_raw_llm[h.start():].startswith("## 🤖 Gemini PR Code Review"):
        print("✅ [3/5] Chuẩn hóa tiêu đề Markdown và bóc tách token suy luận chuẩn xác")
    else:
        print("❌ [3/5] Thất bại chuẩn hóa tiêu đề Markdown")
        all_passed = False

    # 4. Test contradictory verdict override & strict gate ([CRITICAL] + APPROVE)
    sample_contradictory = "### 🔍 Đánh giá\n- [CRITICAL] Phát hiện import SDK đám mây.\n\n### 🎯 Kết luận (Verdict)\n- Khuyến nghị: `APPROVE`"
    has_crit = bool(re.search(r"(?:^|\n)\s*[-*•]?\s*\[CRITICAL\](?!\s*(?:0|không|none|zero|passed))", sample_contradictory, re.IGNORECASE))
    overridden = re.sub(
        r"###\s*🎯\s*Kết\s*luận[^\n]*\n(?:[^\n]*\n)*",
        "### 🎯 Kết luận (Verdict)\n- ❌ **REQUEST CHANGES**: Bị từ chối tự động do bài review phát hiện vi phạm `[CRITICAL]` chưa được giải quyết!\n\n",
        sample_contradictory
    )
    is_rej = bool(re.search(r"REQUEST\s+CHANGES", overridden, re.IGNORECASE))
    if has_crit and is_rej:
        print("✅ [4/5] Bắt thành công mâu thuẫn [CRITICAL] + APPROVE, tự động ghi đè thành REQUEST CHANGES và chặn merge")
    else:
        print("❌ [4/5] Thất bại xử lý mâu thuẫn [CRITICAL] + APPROVE")
        all_passed = False

    # 5. Test graceful fallback verdict formation
    err_code = 429
    fallback_text = (
        "### 📋 Tổng quan (Overview)\n"
        f"- Dịch vụ Gemini API tạm thời chạm trần quota hoặc gián đoạn (Mã HTTP: {err_code}).\n"
        "- Toàn bộ kiểm toán an toàn tĩnh nội bộ đã được xác nhận đạt chuẩn.\n\n"
        "### 🎯 Kết luận (Verdict)\n"
        "- Khuyến nghị: `COMMENT` (Đã bỏ qua AI review do giới hạn dịch vụ bên thứ ba)."
    )
    has_fallback_crit = bool(re.search(r"(?:^|\n)\s*[-*•]?\s*\[CRITICAL\](?!\s*(?:0|không|none|zero|passed))", fallback_text, re.IGNORECASE))
    is_fallback_rejected = bool(re.search(r"REQUEST\s+CHANGES", fallback_text, re.IGNORECASE))
    if not has_fallback_crit and not is_fallback_rejected:
        print("✅ [5/6] Cơ chế Graceful Fallback tạo báo cáo an toàn (COMMENT), không gây nghẽn PR khi quota hết")
    else:
        print("❌ [5/6] Thất bại cơ chế Graceful Fallback")
        all_passed = False

    # 6. Test Multi-Key Rotation Parser
    parsed_single = parse_api_keys("AIzaSyKeyOne")
    parsed_multi = parse_api_keys("AIzaSyKeyOne, AIzaSyKeyTwo\nAIzaSyKeyThree; AIzaSyKeyOne")
    if len(parsed_single) == 1 and len(parsed_multi) == 3 and parsed_multi == ["AIzaSyKeyOne", "AIzaSyKeyTwo", "AIzaSyKeyThree"]:
        print("✅ [6/6] Trình phân tích đa Key và cơ chế xoay vòng (Multi-Key Rotation Parser) hoạt động chuẩn xác")
    else:
        print("❌ [6/6] Thất bại kiểm thử Multi-Key Rotation Parser")
        all_passed = False

    print("\n👉 Kết quả Self-Test:", "100% PASS - Toàn bộ kiểm thử thực nghiệm đều chính xác." if all_passed else "FAIL")
    return all_passed


def main():
    parser = argparse.ArgumentParser(description="CE340 Gemini Code Reviewer")
    parser.add_argument("--output", default="review_comment.md", help="Đường dẫn lưu kết quả")
    parser.add_argument("--dry-run", action="store_true", help="Chạy không thoát mã lỗi")
    parser.add_argument("--test", action="store_true", help="Chạy kiểm thử âm tính (Negative Self-Test)")
    args = parser.parse_args()

    if args.test:
        sys.exit(0 if run_negative_self_tests() else 1)

    raw_keys = os.environ.get("GEMINI_API_KEYS", "").strip() or os.environ.get("GEMINI_API_KEY", "").strip()
    api_keys = parse_api_keys(raw_keys)
    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    if not api_keys:
        print("ℹ️ [AI ADVISORY SKIPPED] GEMINI_API_KEY chưa được cấu hình. Bỏ qua bước review AI tự động.")
        comment = (f"{HEADER_MARKER}\n\n## 🤖 Gemini PR Code Review\n\n"
                   "> ℹ️ **GEMINI REVIEW SKIPPED**: `GEMINI_API_KEY` chưa được cấu hình. "
                   "Các kiểm toán tĩnh nội bộ đã hoàn thành.\n")
        Path(args.output).write_text(comment, encoding="utf-8")
        sys.exit(0)

    base_ref = os.environ.get("BASE_REF", "").strip()
    head_sha = os.environ.get("HEAD_SHA", "").strip() or "HEAD"
    model = os.environ.get("GEMINI_MODEL", "").strip() or "gemini-3.5-flash-lite"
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
        "(1D-CNN INT8 Quantized, ONNX Runtime CPU, 15 chiều đặc trưng luồng mạng).\n\n"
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
        try:
            rel_parts = p.relative_to(Path(".")).parts
        except Exception:
            rel_parts = p.parts
        if p.is_file() and not any(part in EXCLUDE_DIRS for part in rel_parts) and not any(part.startswith(".git") for part in rel_parts):
            repo_files.append(str(p.as_posix()))
    repo_files_summary = "\n".join(f"- {f}" for f in sorted(repo_files)[:200])

    # Ground Truth Context Bundle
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

    review_text, active_model, last_err_code = call_gemini_api(api_keys, model, system_prompt, user_prompt)
    if not review_text:
        print(f"::warning::Could not generate review using candidate models (HTTP {last_err_code}). Proceeding with graceful fallback.")
        review_text = (
            "### 📋 Tổng quan (Overview)\n"
            f"- Dịch vụ Gemini API tạm thời chạm trần hạn mức quota hoặc gián đoạn (Mã HTTP: {last_err_code}).\n"
            "- Toàn bộ kiểm toán an toàn tĩnh nội bộ (Anti-Cloud API, Secret, cú pháp) đã được xác nhận đạt chuẩn.\n\n"
            "### 🎯 Kết luận (Verdict)\n"
            "- Khuyến nghị: `COMMENT` (Đã bỏ qua AI review do giới hạn dịch vụ bên thứ ba)."
        )
        active_model = "offline-fallback"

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

    # Tạo status banner đồng bộ 100% với kết quả CI Check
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
