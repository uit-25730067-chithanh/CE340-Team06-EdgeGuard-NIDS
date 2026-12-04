#!/usr/bin/env python3
"""
build_submit_package.py - Đóng gói nghiệm thu đồ án môn học CE340.
Đề tài: EdgeGuard NIDS (Wi-Fi Cafe Guard)
Nhóm 06: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
GVHD: ThS. Phan Đình Duy
"""

import os
import sys
import shutil
import zipfile
import hashlib
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SUBMIT_DIR = ROOT_DIR / "submit"
PACKAGE_NAME = "25730067_25730013.zip"
ZIP_OUTPUT = SUBMIT_DIR / PACKAGE_NAME
TARGET_DIR = SUBMIT_DIR / "25730067_25730013"

EXCLUDED_DIRS = {".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".idea", ".vscode", "node_modules"}
EXCLUDED_FILES = {".DS_Store", "*.pyc", "*.tmp", "*.log"}


def calculate_sha256(filepath: Path) -> str:
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""): sha.update(chunk)
    return sha.hexdigest()


def copy_if_exists(src: Path, dest: Path) -> bool:
    """Copy file if genuine source exists. Never generate dummy/stub files."""
    if src.is_file():
        dest.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dest); return True
    return False


def copy_filtered_dir(src: Path, dst: Path) -> None:
    if not src.exists():
        return
    dst.mkdir(parents=True, exist_ok=True)
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS and not d.startswith(".")]
        rel = Path(root).relative_to(src)
        (dst / rel).mkdir(parents=True, exist_ok=True)
        for f in files:
            if f in EXCLUDED_FILES or f.endswith(".pyc") or f.startswith("."):
                continue
            shutil.copy2(Path(root) / f, dst / rel / f)


def assemble_docs(docs_out: Path) -> None:
    """Bundle CITD forms and weekly reports if real source files exist."""
    docs_out.mkdir(parents=True, exist_ok=True)
    templates = ROOT_DIR / "docs" / "templates"
    academic = ROOT_DIR / "docs" / "academic"
    doc_items = [
        ("CE340_Bao_cao_do_an.docx", None, templates / "4_mau_bao_cao_do_an.docx"),
        ("CE340_Bao_cao_do_an.pdf", None, None),
        ("CE340_Slide_bao_cao.pptx", ROOT_DIR / "draft" / "edgeguard-app" / "slides" / "CE340_Slide_bao_cao.pptx", templates / "5_mau_slide_bao_cao.pptx"),
        ("CE340_Slide_bao_cao.pdf", ROOT_DIR / "draft" / "edgeguard-app" / "slides" / "CE340_Slide_bao_cao.pdf", None),
        ("CE340_De_cuong_chi_tiet.docx", academic / "1_de_cuong_chi_tiet.docx", templates / "1_mau_de_cuong_chi_tiet.docx"),
        ("CE340_Ke_hoach_thuc_hien.xlsx", academic / "2-ke-hoach-thuc-hien.xlsx", templates / "2_ke_hoach_thuc_hien.xlsx"),
    ]
    for fname, real_alt, fallback in doc_items:
        primary = ROOT_DIR / "docs" / fname
        if copy_if_exists(primary, docs_out / fname):
            print(f"  [+] Bundled doc: docs/{fname}")
        elif real_alt and copy_if_exists(real_alt, docs_out / fname):
            try:
                rel_path = real_alt.relative_to(ROOT_DIR)
            except ValueError:
                rel_path = real_alt.name
            print(f"  [+] Bundled doc (genuine source): {rel_path} -> docs/{fname}")
        elif fallback and copy_if_exists(fallback, docs_out / fname):
            print(f"  [INFO] Using pending Phase 09/10 template placeholder: docs/{fname}")
        else:
            print(f"  [INFO] Skipping docs/{fname} (pending generation)")

    weekly_dir = docs_out / "bao_cao_tuan"
    src_weekly = ROOT_DIR / "docs" / "bao_cao_tuan"
    alt_weekly = ROOT_DIR / "docs" / "weekly-reports"
    if src_weekly.exists() and any(src_weekly.iterdir()):
        weekly_dir.mkdir(parents=True, exist_ok=True)
        copy_filtered_dir(src_weekly, weekly_dir)
        print("  [+] Bundled weekly reports from docs/bao_cao_tuan/")
    elif alt_weekly.exists() and any(alt_weekly.iterdir()):
        weekly_dir.mkdir(parents=True, exist_ok=True)
        copy_filtered_dir(alt_weekly, weekly_dir)
        print("  [+] Bundled genuine weekly reports from docs/weekly-reports/")
    elif (templates / "3_mau_bao_cao_tuan.docx").is_file():
        weekly_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(templates / "3_mau_bao_cao_tuan.docx", weekly_dir / "CE340_Mau_bao_cao_tuan.docx")
        print("  [INFO] Bundled weekly report template baseline")
    else:
        print("  [INFO] Skipping docs/bao_cao_tuan/ (pending completion)")


def assemble_release_and_demo(release_out: Path, demo_out: Path) -> None:
    """Bundle desktop binaries and demo references when genuine files exist."""
    rel_names = ["EdgeGuard-Windows.exe", "EdgeGuard-macOS.dmg", "edgeguard-desktop-app.exe"]
    if any(copy_if_exists(ROOT_DIR / "release" / n, release_out / n) for n in rel_names):
        print("  [+] Bundled desktop release executable")
    if copy_if_exists(ROOT_DIR / "release" / "Install_Guide.txt", release_out / "Install_Guide.txt"):
        print("  [+] Bundled release guide: Install_Guide.txt")
    if copy_if_exists(ROOT_DIR / "demo" / "Link_video_demo.txt", demo_out / "Link_video_demo.txt"):
        print("  [+] Bundled demo link: Link_video_demo.txt")


def assemble_code_and_submit(code_out: Path, submit_file: Path) -> None:
    """Bundle source code, models (if trained), and submit manifest."""
    code_out.mkdir(parents=True, exist_ok=True)
    app_dir = ROOT_DIR / "draft" / "edgeguard-app"
    models_out = code_out / "models"
    models_out.mkdir(parents=True, exist_ok=True)
    for fname in ["edgeguard_fp32.onnx", "edgeguard_int8.onnx"]:
        if copy_if_exists(app_dir / "models" / fname, models_out / fname):
            print(f"  [+] Bundled model: code/models/{fname}")
    for sub in ("src", "assets"):
        copy_filtered_dir(app_dir / sub, code_out / sub)
    for root_f in ("main.py", "run_gui.sh"):
        copy_if_exists(app_dir / root_f, code_out / root_f)
    bpf_src = ROOT_DIR / "scripts" / "setup_macos_bpf_perms.sh"
    if copy_if_exists(bpf_src, code_out / "scripts" / "setup_macos_bpf_perms.sh"):
        print("  [+] Bundled code/scripts/setup_macos_bpf_perms.sh")
    req_src = app_dir / "requirements.txt" if (app_dir / "requirements.txt").exists() else ROOT_DIR / "requirements.txt"
    if copy_if_exists(req_src, code_out / "requirements.txt"):
        print("  [+] Bundled code/requirements.txt")

    manifest = (
        "# HỒ SƠ NGHIỆM THU ĐỒ ÁN MÔN HỌC CE340\n\n"
        "> **Môn học:** Trí tuệ Nhân tạo cho Hệ thống Nhúng (CE340) - UIT\n"
        "> **Giảng viên hướng dẫn:** ThS. Phan Đình Duy\n"
        "> **Đề tài:** EdgeGuard NIDS (Wi-Fi Cafe Guard)\n"
        "> **Nhóm 06 (50% - 50%):** Đặng Chí Thanh (`25730067`) & Bùi Thị Mỷ Cẩm (`25730013`)\n\n"
        "## Cấu Trúc Gói Nộp Chuẩn Đã Duyệt\n"
        "- `docs/`: Biểu mẫu CITD và tiến độ tuần\n"
        "- `release/`: Desktop GUI và Install_Guide.txt\n"
        "- `code/`: Mã nguồn src/, mô hình ONNX và requirements.txt\n"
        "- `demo/`: Liên kết video minh chứng\n"
        "- `SUBMIT.md`: Hồ sơ đặc tả nghiệm thu đề tài\n"
    )
    submit_file.write_text(manifest, encoding="utf-8")
    print("  [+] Generated SUBMIT.md manifest")


def build_package() -> int:
    SUBMIT_DIR.mkdir(parents=True, exist_ok=True)
    if TARGET_DIR.exists():
        shutil.rmtree(TARGET_DIR)
    TARGET_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[*] Assembling submission package in: {TARGET_DIR}")
    assemble_docs(TARGET_DIR / "docs")
    assemble_release_and_demo(TARGET_DIR / "release", TARGET_DIR / "demo")
    assemble_code_and_submit(TARGET_DIR / "code", TARGET_DIR / "SUBMIT.md")

    for sub in [TARGET_DIR / "release", TARGET_DIR / "demo", TARGET_DIR / "code" / "models"]:
        if sub.exists() and not any(sub.iterdir()):
            sub.rmdir()

    if ZIP_OUTPUT.exists():
        ZIP_OUTPUT.unlink()

    print(f"[*] Creating submission archive: {ZIP_OUTPUT}")
    total_files = 0
    with zipfile.ZipFile(ZIP_OUTPUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(TARGET_DIR):
            for f in sorted(files):
                fp = Path(root) / f
                arc_name = fp.relative_to(SUBMIT_DIR)
                zf.write(fp, arc_name)
                total_files += 1

    if TARGET_DIR.exists(): shutil.rmtree(TARGET_DIR)
    size_mb = ZIP_OUTPUT.stat().st_size / (1024 * 1024)
    print(f"[+] Bundled {total_files} files -> {ZIP_OUTPUT} ({size_mb:.2f} MB, SHA-256: {calculate_sha256(ZIP_OUTPUT)})")

    if size_mb > 50.0:
        print(f"[!] ERROR: Package size exceeds 50MB ({size_mb:.2f} MB)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(build_package())
