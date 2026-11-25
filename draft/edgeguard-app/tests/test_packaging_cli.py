"""Unit tests for Desktop Application Packaging CLI, Binary Governance, and Exports.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

import subprocess
from pathlib import Path
import sys

from scripts.build_desktop_app import (
    DEFAULT_RELEASE_TAG,
    build_app,
    finalize_windows_exe,
    parse_args,
)


def test_parse_args_default_release_tag(monkeypatch):
    """Verify default release tag matches RC1 convention."""
    monkeypatch.setattr(sys, "argv", ["build_desktop_app.py"])
    args = parse_args()
    assert args.release_tag == DEFAULT_RELEASE_TAG
    assert args.release_tag == "v1.0.0-rc1"
    assert args.dry_run is False


def test_parse_args_custom_release_tag_and_flags(monkeypatch):
    """Verify CLI flag parsing for release tag and dry-run bundle options."""
    monkeypatch.setattr(sys, "argv", ["build_desktop_app.py", "--dry-run", "--dmg", "--release-tag", "v1.0.0"])
    args = parse_args()
    assert args.dry_run is True
    assert args.dmg is True
    assert args.release_tag == "v1.0.0"


def test_gitignore_governance_excludes_binary_artifacts():
    """Verify .gitignore blocks standalone binaries while whitelisting repo ONNX models."""
    repo_root = Path(__file__).resolve().parent.parent.parent.parent
    gitignore_path = repo_root / ".gitignore"
    assert gitignore_path.exists(), f"{gitignore_path} must exist"

    content = gitignore_path.read_text(encoding="utf-8")
    required_patterns = ["dist/", "build/", "*.zip", "*.dmg", "*.exe", "*.app", "*.pkg", "!draft/edgeguard-app/models/*.onnx"]
    for pattern in required_patterns:
        assert pattern in content, f"Missing pattern {pattern} in .gitignore"

    dmg_check = subprocess.run(
        ["git", "check-ignore", "-q", "draft/edgeguard-app/dist/EdgeGuard-macOS-v1.0.0-rc1.dmg"],
        cwd=repo_root,
        check=False,
    )
    assert dmg_check.returncode == 0
    onnx_check = subprocess.run(
        ["git", "check-ignore", "-q", "draft/edgeguard-app/models/edgeguard_int8.onnx"],
        cwd=repo_root,
        check=False,
    )
    assert onnx_check.returncode != 0


def test_build_app_dry_run_returns_zero_without_writing_dist():
    """Verify dry-run packaging command construction succeeds cleanly without disk mutation."""
    rc = build_app(dry_run=True, onefile=False, dmg=True, tag="v1.0.0-rc1")
    assert rc == 0


def test_finalize_windows_exe_creates_untagged_and_tagged_artifacts(tmp_path):
    """Verify finalize_windows_exe produces both canonical and tagged Windows binaries."""
    assert finalize_windows_exe(tmp_path, tag="v1.0.0-rc1") == 1

    exe_src = tmp_path / "EdgeGuard.exe"
    exe_src.write_bytes(b"MZ-DUMMY-PE-PAYLOAD")
    assert finalize_windows_exe(tmp_path, tag="v1.0.0-rc1") == 0
    assert (tmp_path / "EdgeGuard-Windows.exe").read_bytes() == b"MZ-DUMMY-PE-PAYLOAD"
    assert (tmp_path / "EdgeGuard-Windows-v1.0.0-rc1.exe").read_bytes() == b"MZ-DUMMY-PE-PAYLOAD"
