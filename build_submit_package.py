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
import zipfile
import hashlib
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
SUBMIT_DIR = ROOT_DIR / "submit"
PACKAGE_NAME = "25730067_25730013.zip"
ZIP_OUTPUT = SUBMIT_DIR / PACKAGE_NAME
ZIP_ROOT_FOLDER = "25730067_25730013"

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


def should_exclude(path: Path) -> bool:
    for part in path.parts:
        if part in EXCLUDED_DIRS:
            return True
    if path.name in EXCLUDED_FILES or path.name.endswith(".pyc"):
        return True
    return False


def calculate_sha256(filepath: Path) -> str:
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def build_package():
    SUBMIT_DIR.mkdir(parents=True, exist_ok=True)
    if ZIP_OUTPUT.exists():
        ZIP_OUTPUT.unlink()

    include_targets = [
        (ROOT_DIR / "draft" / "edgeguard-app", Path("edgeguard-app")),
        (ROOT_DIR / "docs", Path("docs")),
        (ROOT_DIR / "plans", Path("plans")),
        (ROOT_DIR / "scripts", Path("scripts")),
        (ROOT_DIR / "README.md", Path("README.md")),
        (ROOT_DIR / "AGENTS.md", Path("AGENTS.md")),
        (ROOT_DIR / "BRAINSTORM.md", Path("BRAINSTORM.md")),
        (ROOT_DIR / "LICENSE", Path("LICENSE")),
        (ROOT_DIR / "pytest.ini", Path("pytest.ini")),
        (ROOT_DIR / "requirements.txt", Path("requirements.txt")),
    ]

    print(f"[*] Creating submission archive: {ZIP_OUTPUT}")
    total_files = 0

    with zipfile.ZipFile(ZIP_OUTPUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for src_path, arc_prefix in include_targets:
            if not src_path.exists():
                print(f"[!] Warning: target path not found: {src_path}")
                continue

            if src_path.is_file():
                arc_name = str(Path(ZIP_ROOT_FOLDER) / arc_prefix)
                zf.write(src_path, arc_name)
                total_files += 1
            else:
                for root, dirs, files in os.walk(src_path):
                    dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS]
                    for f in sorted(files):
                        file_path = Path(root) / f
                        if should_exclude(file_path):
                            continue
                        rel = file_path.relative_to(src_path)
                        arc_name = str(Path(ZIP_ROOT_FOLDER) / arc_prefix / rel)
                        zf.write(file_path, arc_name)
                        total_files += 1

    size_mb = ZIP_OUTPUT.stat().st_size / (1024 * 1024)
    sha256_hash = calculate_sha256(ZIP_OUTPUT)

    print(f"[+] Successfully bundled {total_files} files into: {ZIP_OUTPUT}")
    print(f"[+] Archive Size: {size_mb:.2f} MB")
    print(f"[+] SHA-256: {sha256_hash}")
    print(f"[+] Package name conforms to: <MSSV1>_<MSSV2>.zip ({PACKAGE_NAME})")


if __name__ == "__main__":
    build_package()
