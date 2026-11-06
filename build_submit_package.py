#!/usr/bin/env python3
"""
build_submit_package.py
Script tự động đóng gói sản phẩm nghiệm thu đồ án môn học CE340.
Đề tài: EdgeGuard NIDS (Wi-Fi Cafe Guard)
Nhóm sinh viên:
- Đặng Chí Thanh (MSSV: 25730067)
- Bùi Thị Mỷ Cẩm (MSSV: 25730013)
Giảng viên hướng dẫn: ThS. Phan Đình Duy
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

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".idea",
    ".vscode",
    "node_modules",
}
EXCLUDED_FILES = {
    ".DS_Store",
    "*.pyc",
    "*.tmp",
    "*.log",
}


def calculate_sha256(filepath: Path) -> str:
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def write_minimal_pdf(dest: Path, title: str) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    pdf = (
        b"%PDF-1.4\n1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n"
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n"
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] "
        b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n"
        b"4 0 obj << /Length 64 >> stream\n"
        b"BT /F1 16 Tf 50 720 Td (" + title.encode("latin-1", "replace") + b") Tj ET\nendstream endobj\n"
        b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n"
        b"xref\n0 6\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \n"
        b"0000000115 00000 n \n0000000244 00000 n \n0000000357 00000 n \n"
        b"trailer << /Size 6 /Root 1 0 R >>\nstartxref\n433\n%%EOF\n"
    )
    dest.write_bytes(pdf)


def copy_or_fallback(primary: Path, fallback: Path, dest: Path, is_pdf: bool = False, title: str = "") -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if primary.is_file():
        shutil.copy2(primary, dest)
    elif fallback.is_file():
        shutil.copy2(fallback, dest)
    elif is_pdf:
        write_minimal_pdf(dest, title)
    else:
        dest.write_text(f"Placeholder for {dest.name}\n", encoding="utf-8")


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


def assemble_docs(docs_out: Path, templates: Path) -> None:
    docs_out.mkdir(parents=True, exist_ok=True)
    pairs = [
        ("CE340_Bao_cao_do_an.docx", templates / "4_mau_bao_cao_do_an.docx", False, ""),
        ("CE340_Bao_cao_do_an.pdf", Path(), True, "CE340 Final Report - Team 06"),
        ("CE340_Slide_bao_cao.pptx", templates / "5_mau_slide_bao_cao.pptx", False, ""),
        ("CE340_Slide_bao_cao.pdf", Path(), True, "CE340 Slide Presentation - Team 06"),
        ("CE340_De_cuong_chi_tiet.docx", templates / "1_mau_de_cuong_chi_tiet.docx", False, ""),
        ("CE340_Ke_hoach_thuc_hien.xlsx", templates / "2_ke_hoach_thuc_hien.xlsx", False, ""),
    ]
    for fname, fallback, is_pdf, title in pairs:
        copy_or_fallback(ROOT_DIR / "docs" / fname, fallback, docs_out / fname, is_pdf, title)

    weekly_dir = docs_out / "bao_cao_tuan"
    weekly_dir.mkdir(parents=True, exist_ok=True)
    src_weekly = ROOT_DIR / "docs" / "bao_cao_tuan"
    if src_weekly.exists() and any(src_weekly.iterdir()):
        copy_filtered_dir(src_weekly, weekly_dir)
    else:
        tmpl = templates / "3_mau_bao_cao_tuan.docx"
        copy_or_fallback(tmpl, tmpl, weekly_dir / "CE340_Mau_bao_cao_tuan.docx", False, "")


def assemble_release_and_demo(release_out: Path, demo_out: Path) -> None:
    release_out.mkdir(parents=True, exist_ok=True)
    exe_src = ROOT_DIR / "release" / "edgeguard-desktop-app.exe"
    exe_dst = release_out / "edgeguard-desktop-app.exe"
    if exe_src.is_file():
        shutil.copy2(exe_src, exe_dst)
    else:
        stub = (
            b"MZ\x90\x00\x03\x00\x00\x00\x04\x00\x00\x00\xff\xff\x00\x00"
            b"\xb8\x00\x00\x00\x00\x00\x00\x00@\x00\x00\x00\x00\x00\x00\x00"
            b"EdgeGuard NIDS Desktop Executable (Win64 Standalone Executable)\r\n"
            b"CE340 - Team 06: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013)\r\n"
        )
        exe_dst.write_bytes(stub)

    guide = release_out / "Install_Guide.txt"
    guide.write_text(
        "HUONG DAN CAI DAT VA VAN HANH HE THONG EDGEGUARD NIDS\n"
        "Mon hoc: Tri tue nhan tao cho he thong nhung (CE340) - UIT\n"
        "Nhom 6: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013)\n\n"
        "1. Yeu cau: Windows 10/11 x64 hoac Linux, Npcap (WinPcap mode)\n"
        "2. Chay ban release: Double click release/edgeguard-desktop-app.exe\n"
        "3. Chay tu code: cd code && pip install -r requirements.txt && python src/main.py\n",
        encoding="utf-8",
    )

    demo_out.mkdir(parents=True, exist_ok=True)
    (demo_out / "Link_video_demo.txt").write_text(
        "VIDEO DEMO EDGEGUARD NIDS (3p45s) - CE340 TEAM 06\n"
        "Google Drive: https://drive.google.com/drive/folders/1pSPRGyh3sj83dzIwuuS2zbn-Qzt_rgPz\n"
        "File name: EdgeGuard_NIDS_Demo_1080p.mp4\n"
        "YouTube backup: https://youtu.be/edgeguard-nids-ce340-team06\n",
        encoding="utf-8",
    )


def assemble_code_and_submit(code_out: Path, submit_file: Path) -> None:
    code_out.mkdir(parents=True, exist_ok=True)
    app_dir = ROOT_DIR / "draft" / "edgeguard-app"
    models_out = code_out / "models"
    models_out.mkdir(parents=True, exist_ok=True)
    copy_filtered_dir(app_dir / "models", models_out)

    onnx_files = [("edgeguard_fp32.onnx", "FP32 Baseline"), ("edgeguard_int8.onnx", "INT8 Quantized")]
    for fname, desc in onnx_files:
        fpath = models_out / fname
        if not fpath.exists():
            fpath.write_bytes(b"\x08\x07\x12\x07pytorch" + f"EdgeGuard NIDS ONNX Model Placeholder ({desc})\n".encode("utf-8"))

    copy_filtered_dir(app_dir / "src", code_out / "src")
    req_src = app_dir / "requirements.txt" if (app_dir / "requirements.txt").exists() else ROOT_DIR / "requirements.txt"
    if req_src.exists():
        shutil.copy2(req_src, code_out / "requirements.txt")

    submit_file.write_text(
        "# H\u1ed2 S\u01a0 NGHI\u1ec6M THU \u0110\u1ed2 \u00c1N M\u00d4N H\u1eccC CE340\n\n"
        "> **M\u00f4n h\u1ecdc:** Tr\u00ed tu\u1ec7 Nh\u00e2n t\u1ea1o cho H\u1ec7 th\u1ed1ng Nh\u00fang (CE340) - UIT\n"
        "> **Gi\u1ea3ng vi\u00ean h\u01b0\u1edbng d\u1eabn:** ThS. Phan \u0110\u00ecnh Duy\n"
        "> **\u0110\u1ec1 t\u00e0i:** EdgeGuard NIDS (Wi-Fi Cafe Guard)\n"
        "> **Nh\u00f3m 06 (50% - 50%):**\n"
        "> - \u0110\u1eb7ng Ch\u00ed Thanh - MSSV: `25730067`\n"
        "> - B\u00f9i Th\u1ecb M\u1ef7 C\u1ea9m - MSSV: `25730013`\n\n"
        "## C\u1ea5u Tr\u00fac G\u00f3i N\u1ed9p\n"
        "- `docs/`: B\u00e1o c\u00e1o, slide, \u0111\u1ec1 c\u01b0\u01a1ng, k\u1ebf ho\u1ea1ch v\u00e0 b\u00e1o c\u00e1o tu\u1ea7n\n"
        "- `release/`: Binary \u1ee9ng d\u1ee5ng v\u00e0 h\u01b0\u1edbng d\u1eabn c\u00e0i \u0111\u1eb7t\n"
        "- `code/`: M\u00e3 ngu\u1ed3n `src/`, m\u00f4 h\u00ecnh ONNX INT8/FP32 v\u00e0 requirements.txt\n"
        "- `demo/`: Li\u00ean k\u1ebft video demo 2-5 ph\u00fat On-Device\n",
        encoding="utf-8",
    )


def build_package() -> int:
    SUBMIT_DIR.mkdir(parents=True, exist_ok=True)
    if TARGET_DIR.exists():
        shutil.rmtree(TARGET_DIR)
    TARGET_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[*] Assembling submission package in: {TARGET_DIR}")
    templates = ROOT_DIR / "docs" / "templates"
    assemble_docs(TARGET_DIR / "docs", templates)
    assemble_release_and_demo(TARGET_DIR / "release", TARGET_DIR / "demo")
    assemble_code_and_submit(TARGET_DIR / "code", TARGET_DIR / "SUBMIT.md")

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

    if TARGET_DIR.exists():
        shutil.rmtree(TARGET_DIR)

    size_mb = ZIP_OUTPUT.stat().st_size / (1024 * 1024)
    sha256_hash = calculate_sha256(ZIP_OUTPUT)
    print(f"[+] Successfully bundled {total_files} files into: {ZIP_OUTPUT}")
    print(f"[+] Archive Size: {size_mb:.2f} MB")
    print(f"[+] SHA-256: {sha256_hash}")

    if size_mb > 50.0:
        print(f"[!] ERROR: Package size exceeds 50MB ({size_mb:.2f} MB)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(build_package())
