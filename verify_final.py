#!/usr/bin/env python3
"""
Comprehensive 7-Layer Verification Script for CE340 Final Project Repository.
Author: Đặng Chí Thanh (25730067) & Bùi Thị Mỷ Cẩm (25730013)
Course: Trí tuệ nhân tạo cho hệ thống nhúng (CE340) - ThS. Phan Đình Duy

Layers:
1. Directory Structure Integrity
2. Required Files Presence (including 12-phase modular roadmap)
3. Student IDs & Metadata Consistency (25730067 & 25730013)
4. Markdown Relative Link Audit (Zero broken relative links)
5. Test Suite & Code Execution (Pytest on edgeguard-app)
6. Packaging & Zip Archive Validation (with clean-up)
7. Milestone SSOT & Physical Artifact Grounding Gate
"""

import os
import re
import sys
import zipfile
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def run_utf8(cmd):
    """Run a child Python step and decode its output as UTF-8 (Windows defaults to cp1252, which left stdout None)."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(cmd, cwd=BASE_DIR, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)


def print_header(title: str):
    print("\n" + "=" * 65)
    print(f"  {title}")
    print("=" * 65)


def check_layer_1_directories():
    print_header("LAYER 1: Directory Structure Integrity")
    required_dirs = [
        "docs",
        "plans",
        "plans/edgeguard-nids-full-submit",
        "draft",
        "draft/edgeguard-app",
        "draft/edgeguard-app/src",
        "draft/edgeguard-app/models",
        "draft/edgeguard-app/tests",
        "draft/edgeguard-app/data",
        "draft/edgeguard-app/notebooks",
        "draft/edgeguard-app/reports",
        "scripts",
        "submit",
    ]
    all_ok = True
    for d in required_dirs:
        path = BASE_DIR / d
        if path.is_dir():
            print(f"  [PASSED] Directory exists: {d}")
        else:
            print(f"  [FAILED] Missing directory: {d}")
            all_ok = False
    return all_ok


def check_layer_2_files():
    print_header("LAYER 2: Required Files Presence")
    required_files = [
        "README.md",
        "AGENTS.md",
        "BRAINSTORM.md",
        "LICENSE",
        "pytest.ini",
        "requirements.txt",
        "build_submit_package.py",
        "docs/topic-proposal.md",
        "docs/edge-nids-architecture.md",
        "docs/progress-log.md",
        "docs/cover.png",
        "submit/README.md",
        "plans/plan.md",
        "plans/edgeguard-nids-full-submit/plan.md",
        "plans/edgeguard-nids-full-submit/phase-00-env-and-repo-scaffold.md",
        "plans/edgeguard-nids-full-submit/phase-01-dataset-acquisition-and-profiling.md",
        "plans/edgeguard-nids-full-submit/phase-02-feature-engineering-and-pipeline.md",
        "plans/edgeguard-nids-full-submit/phase-03-baseline-model-training-fp32.md",
        "plans/edgeguard-nids-full-submit/phase-04-int8-quantization-and-onnx-export.md",
        "plans/edgeguard-nids-full-submit/phase-05-scapy-sniffer-and-engine.md",
        "plans/edgeguard-nids-full-submit/phase-06-desktop-tray-ui-application.md",
        "plans/edgeguard-nids-full-submit/phase-07-empirical-benchmarking-ablation.md",
        "plans/edgeguard-nids-full-submit/phase-08-automated-testing-and-verification.md",
        "plans/edgeguard-nids-full-submit/phase-09-academic-report-documentation.md",
        "plans/edgeguard-nids-full-submit/phase-10-presentation-slides-and-demo.md",
        "plans/edgeguard-nids-full-submit/phase-11-submit-packaging-and-audit.md",
        "draft/edgeguard-app/requirements.txt",
        "draft/edgeguard-app/README.md",
        "draft/edgeguard-app/data/README.md",
        "draft/edgeguard-app/notebooks/README.md",
        "draft/edgeguard-app/reports/README.md",
        "draft/edgeguard-app/models/README.md",
        "draft/edgeguard-app/src/__init__.py",
        "draft/edgeguard-app/src/config.py",
        "draft/edgeguard-app/tests/__init__.py",
        "draft/edgeguard-app/tests/test_environment.py",
        "scripts/verify_progress_log.py",
        "scripts/measure_latency.py",
        ".github/workflows/release.yml",
        "draft/edgeguard-app/scripts/simulate_cafe_traffic.py",
        "draft/edgeguard-app/scripts/run_demo_recording_scenario.py",
        "draft/edgeguard-app/reports/demo_script_5min.md",
        "draft/edgeguard-app/reports/video/README.md",
        "draft/edgeguard-app/reports/empirical_benchmark_metrics.json",
        "draft/edgeguard-app/reports/empirical_benchmark_report.md",
    ]
    all_ok = True
    for f in required_files:
        path = BASE_DIR / f
        if path.is_file():
            print(f"  [PASSED] File exists: {f}")
        else:
            print(f"  [FAILED] Missing file: {f}")
            all_ok = False
    return all_ok


def check_layer_3_student_ids():
    print_header("LAYER 3: Student IDs & Team Identity (25730067 & 25730013)")
    files_to_check = [
        "README.md",
        "AGENTS.md",
        "BRAINSTORM.md",
        "docs/topic-proposal.md",
        "docs/progress-log.md",
        "plans/edgeguard-nids-full-submit/plan.md",
    ]
    all_ok = True
    for rel_f in files_to_check:
        path = BASE_DIR / rel_f
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        has_thanh = "25730067" in content
        has_cam = "25730013" in content
        has_duy = "Phan Đình Duy" in content

        if has_thanh and has_cam and has_duy:
            print(f"  [PASSED] Identity confirmed in: {rel_f} (Thanh, Cẩm, ThS. Duy)")
        else:
            print(f"  [FAILED] Identity missing in: {rel_f} (Thanh:{has_thanh}, Cẩm:{has_cam}, Duy:{has_duy})")
            all_ok = False

    # Audit Dedicated Progress Log Schema & PR Lifecycle
    res = run_utf8([sys.executable, "scripts/verify_progress_log.py"])
    if res.returncode == 0:
        print("  [PASSED] Progress Log Schema & Reverse Chrono Audit (scripts/verify_progress_log.py)")
    else:
        print("  [FAILED] Progress Log Schema Audit failed:")
        print(res.stdout)
        all_ok = False

    return all_ok


def check_layer_4_markdown_links():
    print_header("LAYER 4: Markdown Relative Link Audit")
    link_regex = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    all_ok = True
    audited_links = 0
    scanned_files = 0

    for root, dirs, files in os.walk(BASE_DIR):
        rel_parts = Path(root).relative_to(BASE_DIR).parts
        if any(p in [".git", ".venv", "venv", "__pycache__", ".pytest_cache", "tmp", "node_modules"] for p in rel_parts):
            continue
        dirs[:] = [d for d in dirs if d not in [".git", ".venv", "venv", "__pycache__", ".pytest_cache", "tmp", "node_modules"]]
        for file in files:
            if not file.endswith(".md"):
                continue
            scanned_files += 1
            file_path = Path(root) / file
            rel_file_path = file_path.relative_to(BASE_DIR)

            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            for match in link_regex.finditer(content):
                link_text, link_target = match.group(1), match.group(2)
                if link_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                clean_target = link_target.split("#")[0]
                if not clean_target:
                    continue
                audited_links += 1

                resolved_path = (file_path.parent / clean_target).resolve()
                if not resolved_path.exists():
                    print(f"  [BROKEN LINK] in {rel_file_path}: [{link_text}]({link_target}) -> Target not found: {resolved_path}")
                    all_ok = False

    print(f"  [SUMMARY] Audited {audited_links} relative links across {scanned_files} markdown files.")
    if all_ok:
        print("  [PASSED] 100% of relative links are valid and resolve on disk.")
    return all_ok


def check_layer_5_pytest():
    print_header("LAYER 5: Test Suite & Code Execution")
    cmd = [sys.executable, "-m", "pytest", "draft/edgeguard-app/tests", "-rs", "-W", "error::ResourceWarning"]
    res = run_utf8(cmd)
    if res.returncode == 0:
        print("  [PASSED] pytest draft/edgeguard-app/tests (-rs -W error::ResourceWarning) succeeded!")
        lines = [line for line in res.stdout.splitlines() if "passed" in line and " in " in line]
        if lines:
            print(f"  [DETAILS] {lines[-1].strip()}")
        return True
    else:
        print(f"  [FAILED] pytest failed with return code {res.returncode}")
        print(res.stdout)
        print(res.stderr)
        return False


def check_layer_6_packaging():
    print_header("LAYER 6: Packaging & Zip Archive Validation")
    cmd = [sys.executable, "build_submit_package.py"]
    res = run_utf8(cmd)
    if res.returncode != 0:
        print(f"  [FAILED] build_submit_package.py returned code {res.returncode}")
        print(res.stdout)
        print(res.stderr)
        return False

    zip_path = BASE_DIR / "submit" / "25730067_25730013.zip"
    if not zip_path.is_file():
        print(f"  [FAILED] Package file does not exist: {zip_path}")
        return False

    all_ok = True
    with zipfile.ZipFile(zip_path, "r") as zf:
        namelist = zf.namelist()

        # 1. Verify all entries are enclosed inside root directory 25730067_25730013/
        for name in namelist:
            if not name.startswith("25730067_25730013/"):
                print(f"  [FAILED] Entry not enclosed in root folder: {name}")
                all_ok = False

        # 2. Required core deliverables that must exist in current repo state
        required_in_zip = [
            "25730067_25730013/SUBMIT.md",
            "25730067_25730013/docs/CE340_Bao_cao_do_an.docx",
            "25730067_25730013/docs/CE340_Slide_bao_cao.pptx",
            "25730067_25730013/docs/CE340_De_cuong_chi_tiet.docx",
            "25730067_25730013/docs/CE340_Ke_hoach_thuc_hien.xlsx",
            "25730067_25730013/docs/bao_cao_tuan/3.1-bao-cao-tuan-1.docx",
            "25730067_25730013/docs/bao_cao_tuan/3.4-bao-cao-tuan-4.docx",
            "25730067_25730013/code/src/config.py",
            "25730067_25730013/code/requirements.txt",
        ]
        for item in required_in_zip:
            if item in namelist:
                print(f"  [PASSED] Zip archive contains core deliverable: {item}")
            else:
                print(f"  [FAILED] Zip archive missing core deliverable: {item}")
                all_ok = False

        # 3. Conditional validation: If genuine completed artifacts exist on disk, ensure they are bundled
        conditional_files = [
            (BASE_DIR / "docs" / "CE340_Bao_cao_do_an.pdf", "25730067_25730013/docs/CE340_Bao_cao_do_an.pdf"),
            (BASE_DIR / "docs" / "CE340_Slide_bao_cao.pdf", "25730067_25730013/docs/CE340_Slide_bao_cao.pdf"),
            (BASE_DIR / "release" / "EdgeGuard-Windows.exe", "25730067_25730013/release/EdgeGuard-Windows.exe"),
            (BASE_DIR / "release" / "EdgeGuard-macOS.dmg", "25730067_25730013/release/EdgeGuard-macOS.dmg"),
            (BASE_DIR / "release" / "Install_Guide.txt", "25730067_25730013/release/Install_Guide.txt"),
            (BASE_DIR / "scripts" / "setup_macos_bpf_perms.sh", "25730067_25730013/code/scripts/setup_macos_bpf_perms.sh"),
            (BASE_DIR / "draft/edgeguard-app/models/edgeguard_int8.onnx", "25730067_25730013/code/models/edgeguard_int8.onnx"),
            (BASE_DIR / "draft/edgeguard-app/models/edgeguard_fp32.onnx", "25730067_25730013/code/models/edgeguard_fp32.onnx"),
            (BASE_DIR / "demo" / "Link_video_demo.txt", "25730067_25730013/demo/Link_video_demo.txt"),
        ]
        for disk_path, zip_rel in conditional_files:
            if disk_path.is_file():
                if zip_rel in namelist:
                    print(f"  [PASSED] Real artifact bundled into archive: {zip_rel}")
                else:
                    print(f"  [FAILED] Real artifact on disk was not bundled: {zip_rel}")
                    all_ok = False

        size_mb = zip_path.stat().st_size / (1024 * 1024)
        print(f"  [PASSED] Archive integrity verified: {zip_path} ({size_mb:.2f} MB, {len(namelist)} files)")

    # 4. Clean up generated archive so submit/ stays clean on disk without committed binary
    if zip_path.exists():
        zip_path.unlink()
        print("  [PASSED] Cleaned up temporary zip archive: submit/ directory preserved clean.")

    # 5. Strict check: submit/ MUST ONLY contain submit/README.md!
    submit_files = [f.name for f in (BASE_DIR / "submit").iterdir() if not f.name.startswith(".")]
    if submit_files == ["README.md"]:
        print("  [PASSED] submit/ directory strictly contains only README.md!")
    else:
        print(f"  [FAILED] submit/ directory contains unexpected files: {submit_files}")
        all_ok = False

    return all_ok


def check_layer_7_milestones_and_artifacts():
    print_header("LAYER 7: Milestone SSOT & Physical Artifact Grounding Gate")
    all_ok = True

    # 1. Check Mermaid Gantt diagram syntax in all markdown files
    for root, dirs, files in os.walk(BASE_DIR):
        rel_parts = Path(root).relative_to(BASE_DIR).parts
        if any(p in [".git", ".venv", "venv", "__pycache__", ".pytest_cache", "tmp", "node_modules"] for p in rel_parts):
            continue
        dirs[:] = [d for d in dirs if d not in [".git", ".venv", "venv", "__pycache__", ".pytest_cache", "tmp", "node_modules"]]
        for file in files:
            if not file.endswith(".md"):
                continue
            fp = Path(root) / file
            rel_p = fp.relative_to(BASE_DIR)
            content = fp.read_text(encoding="utf-8", errors="ignore")
            for match in re.finditer(r"```mermaid\s*\n(.*?)```", content, re.DOTALL):
                block = match.group(1)
                if "gantt" in block:
                    for line_idx, line in enumerate(block.splitlines(), 1):
                        l = line.strip()
                        if not l or l.startswith(("gantt", "title", "dateFormat", "section", "%%")):
                            continue
                        if l.count(":") > 1:
                            print(f"  [MERMAID SYNTAX ERROR] {rel_p}: Task line has multiple colons (crashes Mermaid lexer): {l}")
                            all_ok = False

    # 2. Check SSOT plan status vs README Gantt :done vs physical artifacts
    ssot_plan_path = BASE_DIR / "plans/edgeguard-nids-full-submit/plan.md"
    readme_path = BASE_DIR / "README.md"

    if ssot_plan_path.exists() and readme_path.exists():
        ssot_text = ssot_plan_path.read_text(encoding="utf-8")
        ssot_status = {}
        for line in ssot_text.splitlines():
            m = re.search(r"\|\s*(\d{2})\s*\|.*?\|\s*(?:Sprint\s*\d+)?\s*\|\s*`?([a-z\-]+)`?.*?\|", line)
            if m:
                ssot_status[int(m.group(1))] = m.group(2).strip()

        readme_text = readme_path.read_text(encoding="utf-8")
        gantt_done_phases = set()
        for line in readme_text.splitlines():
            m = re.search(r"Phase\s*(\d{2})\s*-[^:]+:\s*(?:crit,\s*)?done,\s*p\d+", line)
            if m:
                gantt_done_phases.add(int(m.group(1)))
        gantt_done_list = sorted(gantt_done_phases)

        phase_artifacts = {
            0: ["draft/edgeguard-app/requirements.txt", "pytest.ini"],
            1: ["draft/edgeguard-app/data/raw/cicids2017_sample_flows.csv", "draft/edgeguard-app/notebooks/01_eda_cicids2017_flow_analysis.ipynb"],
            2: ["draft/edgeguard-app/data/processed/features_15_dim.csv"],
            3: ["draft/edgeguard-app/models/edgeguard_fp32.onnx"],
            4: ["draft/edgeguard-app/models/edgeguard_int8.onnx"],
            5: ["draft/edgeguard-app/src/capture/sniffer.py"],
            6: ["draft/edgeguard-app/src/ui/tray_app.py", "draft/edgeguard-app/main.py"],
            7: [
                "scripts/measure_latency.py",
                "draft/edgeguard-app/reports/empirical_benchmark_metrics.json",
                "draft/edgeguard-app/reports/empirical_benchmark_report.md",
                "draft/edgeguard-app/notebooks/05_latency_memory_benchmark.ipynb",
                "draft/edgeguard-app/reports/phase07_extended_evaluation.json",
            ],
            8: [
                "verify_final.py",
                "scripts/verify_progress_log.py",
                "draft/edgeguard-app/tests/test_notification.py",
                "draft/edgeguard-app/tests/test_packaging_cli.py",
                "draft/edgeguard-app/tests/test_benchmark_stress.py",
            ],
            9: ["docs/CE340_Bao_cao_do_an.docx", "draft/edgeguard-app/reports/report_source.md"],
            10: [
                "draft/edgeguard-app/slides/CE340_Slide_bao_cao.pptx",
                "draft/edgeguard-app/scripts/run_demo_recording_scenario.py",
                "draft/edgeguard-app/scripts/simulate_cafe_traffic.py",
                "draft/edgeguard-app/reports/demo_script_5min.md",
                "demo/Link_video_demo.txt",
            ],
            11: ["build_submit_package.py", "submit/README.md"],
        }

        for p in gantt_done_list:
            stat = ssot_status.get(p, "unknown")
            if stat not in ("passed", "done", "completed"):
                print(f"  [PREMATURE MILESTONE] Phase {p:02d} is marked :done in README Gantt, but SSOT status is '{stat}'!")
                all_ok = False
            for art in phase_artifacts.get(p, []):
                if not (BASE_DIR / art).exists():
                    print(f"  [MISSING ARTIFACT] Phase {p:02d} is marked :done in README Gantt, but required artifact '{art}' does not exist on disk!")
                    all_ok = False

        if all_ok:
            print(f"  [PASSED] All {len(gantt_done_list)} completed milestones verified against SSOT plan and physical disk artifacts.")
            print("  [PASSED] 100% of Mermaid Gantt diagram blocks have valid token separation.")

    return all_ok


def main():
    print("=" * 65)
    print("  CE340 FINAL PROJECT REPOSITORY VERIFIER (7 LAYERS)")
    print("=" * 65)

    l1 = check_layer_1_directories()
    l2 = check_layer_2_files()
    l3 = check_layer_3_student_ids()
    l4 = check_layer_4_markdown_links()
    l5 = check_layer_5_pytest()
    l6 = check_layer_6_packaging()
    l7 = check_layer_7_milestones_and_artifacts()

    print("\n" + "=" * 65)
    print("                    FINAL VERIFICATION SUMMARY")
    print("=" * 65)
    print(f"  Layer 1: Directory Structure         : [{'PASSED' if l1 else 'FAILED'}]")
    print(f"  Layer 2: Required Files Presence     : [{'PASSED' if l2 else 'FAILED'}]")
    print(f"  Layer 3: Student IDs & Metadata      : [{'PASSED' if l3 else 'FAILED'}]")
    print(f"  Layer 4: Markdown Links Integrity    : [{'PASSED' if l4 else 'FAILED'}]")
    print(f"  Layer 5: Test Suite Execution        : [{'PASSED' if l5 else 'FAILED'}]")
    print(f"  Layer 6: Packaging & Zip Archive     : [{'PASSED' if l6 else 'FAILED'}]")
    print(f"  Layer 7: Milestone SSOT & Artifacts  : [{'PASSED' if l7 else 'FAILED'}]")
    print("=" * 65)

    if all([l1, l2, l3, l4, l5, l6, l7]):
        print("  🎉 100% CHECKS PASSED! REPOSITORY IS 100% READY FOR SUBMISSION!")
        print("=" * 65 + "\n")
        sys.exit(0)
    else:
        print("  ❌ VERIFICATION FAILED! PLEASE RESOLVE ISSUES ABOVE.")
        print("=" * 65 + "\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
