"""Desktop Standalone Application Packaging Script for EdgeGuard NIDS.

Builds standalone EdgeGuard.app and EdgeGuard-macOS.dmg (macOS) or
EdgeGuard-Windows.exe (Windows) using PyInstaller with bundled ONNX models,
vector assets, and Info.plist configurations.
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

DEFAULT_RELEASE_TAG = "v1.0.0-rc1"


def parse_args() -> argparse.Namespace:
    """Parse packaging arguments."""
    parser = argparse.ArgumentParser(
        description="Build EdgeGuard NIDS Desktop Standalone Application"
    )
    parser.add_argument("--dry-run", action="store_true", help="Print build commands without packaging")
    parser.add_argument("--onefile", action="store_true", default=False, help="Produce single monolithic executable")
    parser.add_argument("--dmg", action="store_true", default=False, help="Produce macOS .dmg disk image")
    parser.add_argument("--release-tag", type=str, default=DEFAULT_RELEASE_TAG, help="Release candidate tag")
    return parser.parse_args()


def create_macos_dmg(dist_dir: Path, tag: str = DEFAULT_RELEASE_TAG) -> int:
    """Create compressed macOS DMG with Drag-and-Drop symlink to /Applications."""
    app_bundle = dist_dir / "EdgeGuard.app"
    if not app_bundle.exists():
        print(f"[ERROR] Cannot build DMG: {app_bundle} not found.")
        return 1
    staging_dir = dist_dir / "dmg_staging"
    if staging_dir.exists():
        shutil.rmtree(staging_dir, ignore_errors=True)
    staging_dir.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copytree(app_bundle, staging_dir / "EdgeGuard.app", symlinks=True)
        os.symlink("/Applications", staging_dir / "Applications")
        dmg_path = dist_dir / "EdgeGuard-macOS.dmg"
        cmd = [
            "hdiutil", "create",
            "-volname", f"EdgeGuard-NIDS-{tag}",
            "-srcfolder", str(staging_dir),
            "-ov",
            "-format", "UDZO",
            "-imagekey", "zlib-level=9",
            str(dmg_path),
        ]
        print(f"\nCreating macOS DMG image ({tag}) via hdiutil...")
        res = subprocess.run(cmd, check=False)
        if res.returncode == 0:
            tagged_dmg = dist_dir / f"EdgeGuard-macOS-{tag}.dmg"
            shutil.copy2(dmg_path, tagged_dmg)
            size_mb = dmg_path.stat().st_size / (1024 * 1024)
            print(f"[SUCCESS] Created macOS DMG: {dmg_path} ({size_mb:.2f} MB)")
            print(f"[SUCCESS] Tagged release copy: {tagged_dmg}")
            return 0
        print(f"[FAILED] hdiutil failed with exit code {res.returncode}")
        return res.returncode
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)


def finalize_windows_exe(dist_dir: Path, tag: str = DEFAULT_RELEASE_TAG) -> int:
    """Ensure Windows executable is exported as EdgeGuard-Windows.exe and tagged copy."""
    exe_src = dist_dir / "EdgeGuard.exe"
    target = dist_dir / "EdgeGuard-Windows.exe"
    tagged = dist_dir / f"EdgeGuard-Windows-{tag}.exe"
    if exe_src.exists():
        shutil.copy2(exe_src, target)
        shutil.copy2(exe_src, tagged)
        size_mb = target.stat().st_size / (1024 * 1024)
        print(f"[SUCCESS] Created Windows Executable: {target} ({size_mb:.2f} MB)")
        return 0
    if target.exists():
        if not tagged.exists():
            shutil.copy2(target, tagged)
        return 0
    print(f"[WARNING] Windows executable not found at {exe_src}")
    return 1


def build_app(dry_run: bool = False, onefile: bool = False, dmg: bool = False, tag: str = DEFAULT_RELEASE_TAG) -> int:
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

    if not entry_point.exists():
        raise FileNotFoundError(f"Main entry point missing: {entry_point}")
    if not models_dir.exists():
        raise FileNotFoundError(f"Models directory missing: {models_dir}")

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--name=EdgeGuard",
        "--clean",
        "--noconfirm",
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",
    ]

    if onefile or os_type == "windows":
        cmd.append("--onefile")
    else:
        cmd.append("--onedir")

    sep = ":" if os_type in ("darwin", "linux") else ";"
    cmd.append(f"--add-data={assets_dir}{sep}assets")
    cmd.append(f"--add-data={models_dir}{sep}models")
    cmd.append("--windowed")

    if main_icon.exists():
        cmd.append(f"--icon={main_icon}")

    if os_type == "darwin":
        cmd.append("--osx-bundle-identifier=vn.edu.uit.ce340.edgeguard")

    excluded_modules = [
        "torch", "torchvision", "torchaudio", "matplotlib",
        "scipy", "sklearn", "pandas", "tkinter", "IPython", "notebook", "pytest",
        "cryptography", "PIL", "Pillow", "zstandard",
        "PySide6.QtNetwork", "PySide6.QtDBus", "prompt_toolkit", "wcwidth",
    ]
    for mod in excluded_modules:
        cmd.append(f"--exclude-module={mod}")

    cmd.append(str(entry_point))
    print(f"PyInstaller Build Command [{tag}]:\n" + " ".join(cmd))

    if dry_run:
        if dmg and os_type == "darwin":
            print(f"[DRY RUN] Would execute hdiutil to create {dist_dir / 'EdgeGuard-macOS.dmg'} [{tag}]")
        if os_type == "windows":
            print(f"[DRY RUN] Would copy EdgeGuard.exe to {dist_dir / 'EdgeGuard-Windows.exe'} [{tag}]")
        print("\n[DRY RUN] Command validated successfully. No artifacts written.")
        return 0

    res = subprocess.run([sys.executable, "-m", "PyInstaller", "--version"], capture_output=True, text=True, check=False)
    if res.returncode != 0:
        print("\n[ERROR] PyInstaller is not installed in current Python environment.")
        return 1

    print(f"\nStarting packaging for target platform: {os_type} [{tag}]...")
    run_res = subprocess.run(cmd, check=False)
    if run_res.returncode != 0:
        print(f"\nPackaging FAILED with exit code {run_res.returncode}")
        return run_res.returncode

    print(f"\nPackaging SUCCESS! Distributable output created in {dist_dir}")
    if os_type == "darwin":
        plist_path = dist_dir / "EdgeGuard.app" / "Contents" / "Info.plist"
        if plist_path.is_file():
            import plistlib
            with plist_path.open("rb") as fh:
                plist_data = plistlib.load(fh)
            plist_data["NSLocalNetworkUsageDescription"] = (
                "EdgeGuard NIDS inspects local network packet headers on the selected interface to detect PortScan activity."
            )
            with plist_path.open("wb") as fh:
                plistlib.dump(plist_data, fh)
            subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(dist_dir / "EdgeGuard.app")], check=False)
    if dmg and os_type == "darwin":
        dmg_ret = create_macos_dmg(dist_dir, tag=tag)
        if dmg_ret != 0:
            return dmg_ret
    if os_type == "windows":
        win_ret = finalize_windows_exe(dist_dir, tag=tag)
        if win_ret != 0:
            return win_ret
    return 0


def main() -> int:
    args = parse_args()
    return build_app(dry_run=args.dry_run, onefile=args.onefile, dmg=args.dmg, tag=args.release_tag)


if __name__ == "__main__":
    sys.exit(main())
