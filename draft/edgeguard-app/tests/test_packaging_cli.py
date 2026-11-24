"""Unit tests for Desktop Packaging Script and Binary Exclusion Governance.
Course: CE340 - AI for Embedded Systems, UIT.
Lead: Dang Chi Thanh (25730067) & Bui Thi My Cam (25730013).
"""

import sys
from pathlib import Path
from unittest.mock import patch
import pytest

# Add scripts directory to path to test build_desktop_app
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))
import build_desktop_app  # noqa: E402


def test_build_desktop_app_default_release_tag():
    """Verify default release candidate tag is v1.0.0-rc1."""
    with patch("sys.argv", ["build_desktop_app.py"]):
        args = build_desktop_app.parse_args()
        assert args.release_tag == "v1.0.0-rc1"
        assert args.dry_run is False
        assert args.dmg is False


def test_build_desktop_app_custom_tag_and_flags():
    """Verify custom release tag, dry-run, and dmg flags parse correctly."""
    cmd = ["build_desktop_app.py", "--dry-run", "--dmg", "--release-tag", "v1.0.0-rc2"]
    with patch("sys.argv", cmd):
        args = build_desktop_app.parse_args()
        assert args.release_tag == "v1.0.0-rc2"
        assert args.dry_run is True
        assert args.dmg is True


def test_gitignore_governance_excludes_binary_artifacts():
    """Verify .gitignore blocks standalone binaries, preventing binary pollution in Git."""
    repo_root = Path(__file__).resolve().parent.parent.parent.parent
    gitignore_path = repo_root / ".gitignore"
    assert gitignore_path.exists(), f"{gitignore_path} must exist"

    content = gitignore_path.read_text(encoding="utf-8")
    required_patterns = ["dist/", "build/", "*.zip"]
    for pattern in required_patterns:
        assert pattern in content, f"Missing pattern {pattern} in .gitignore"
