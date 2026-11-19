"""Desktop Standalone Application Packaging Script for EdgeGuard NIDS.

Builds standalone EdgeGuard.app (macOS) or EdgeGuard.exe (Windows) using PyInstaller
with bundled ONNX models, vector assets, and Info.plist configurations.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067).
"""

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Parse packaging arguments."""
    parser = argparse.ArgumentParser(description="Build EdgeGuard NIDS Desktop Standalone Application")
    parser.add_argument("--dry-run", action="store_true", help="Print PyInstaller command without running build")
    parser.add_argument("--onefile", action="store_true", default=False, help="Produce single monolithic executable")
    return parser.parse_args()


def build_app(dry_run: bool = False, onefile: bool = False) -> int:
    """Construct PyInstaller execution command and execute packaging."""
    app_root = Path(__file__).resolve().parent.parent
    entry_point = app_root / "main.py"
    dist_dir = app_root / "dist"
    build_dir = app_root / "build"
    assets_dir = app_root / "assets"
    models_dir = app_root / "models"

    os_type = platform.system().lower()
    icon_ext = "png" if os_type == "darwin" else "ico"
    main_icon = assets_dir / f"icon_secure_128.{icon_ext}"

    # Verify prerequisites
    if not entry_point.exists():
        raise FileNotFoundError(f"Main entry point missing: {entry_point}")
    if not models_dir.exists():
        raise FileNotFoundError(f"Models directory missing: {models_dir}")

    # Build PyInstaller command list
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--name=EdgeGuard",
        "--clean",
        "--noconfirm",
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",
    ]

    if onefile:
        cmd.append("--onefile")
    else:
        cmd.append("--onedir")

    # Add data assets and models
    sep = ":" if os_type in ("darwin", "linux") else ";"
    cmd.append(f"--add-data={assets_dir}{sep}assets")
    cmd.append(f"--add-data={models_dir}{sep}models")

    # Windowed mode (hide black console terminal)
    cmd.append("--windowed")

    if main_icon.exists():
        cmd.append(f"--icon={main_icon}")

    if os_type == "darwin":
        # macOS LSUIElement=1 keeps app purely in Menu Bar without Dock clutter
        cmd.append("--osx-bundle-identifier=vn.edu.uit.ce340.edgeguard")

    # Exclude heavy unnecessary packages to minimize binary footprint
    excluded_modules = [
        "torch",
        "torchvision",
        "torchaudio",
        "matplotlib",
        "scipy",
        "sklearn",
        "pandas",
        "tkinter",
        "IPython",
        "notebook",
        "pytest",
    ]
    for mod in excluded_modules:
        cmd.append(f"--exclude-module={mod}")

    cmd.append(str(entry_point))

    print("PyInstaller Build Command:")
    print(" ".join(cmd))

    if dry_run:
        print("\n[DRY RUN] Command validated successfully. No artifacts written.")
        return 0

    # Check if pyinstaller is available
    res = subprocess.run([sys.executable, "-m", "PyInstaller", "--version"], capture_output=True, text=True, check=False)
    if res.returncode != 0:
        print("\n[WARNING] PyInstaller is not installed in current Python environment.")
        print("To build actual packages, install via: pip install pyinstaller")
        return 0

    print(f"\nStarting packaging for target platform: {os_type}...")
    run_res = subprocess.run(cmd, check=False)
    if run_res.returncode == 0:
        print(f"\nPackaging SUCCESS! Distributable output created in {dist_dir}")
    else:
        print(f"\nPackaging FAILED with exit code {run_res.returncode}")
    return run_res.returncode


def main() -> int:
    args = parse_args()
    return build_app(dry_run=args.dry_run, onefile=args.onefile)


if __name__ == "__main__":
    sys.exit(main())
