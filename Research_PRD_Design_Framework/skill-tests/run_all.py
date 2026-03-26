#!/usr/bin/env python3
"""Research PRD Design Framework skill tests."""
from datetime import datetime
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).parent
CASES_DIR = ROOT / "cases"
MODEL_DIR = ROOT / "model"

LAYER1_FILES = [
    "test_framework_structure.py",
    "test_skill_docs.py",
    "test_command_docs.py",
    "test_hook_session_snapshot.py",
    "test_hook_context_budget.py",
    "test_hook_verify_rules.py",
]

LAYER2_FILES = [
    MODEL_DIR / "test_skill_trigger.py",
]

LAYER3_FILES = [
    MODEL_DIR / "test_behavior.py",
]


def run_python_file(path: Path) -> dict:
    if not path.exists():
        return {"name": path.name, "status": "MISSING", "stdout": "", "stderr": "文件不存在"}
    result = subprocess.run(
        [sys.executable, str(path)],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=str(ROOT.parent),
    )
    output = (result.stdout + result.stderr).strip()
    if result.returncode == 0 and "[SKIP]" in output:
        status = "SKIP"
    else:
        status = "PASS" if result.returncode == 0 else "FAIL"
    return {"name": path.name, "status": status, "stdout": result.stdout, "stderr": result.stderr}


def run_layer(title: str, files: list[Path]) -> list[dict]:
    print(f"\n{'─' * 56}")
    print(f"  {title}")
    print(f"{'─' * 56}")
    results = []
    for path in files:
        result = run_python_file(path)
        icon_map = {"PASS": "✅", "FAIL": "❌", "SKIP": "⏭️", "MISSING": "⚠️"}
        icon = icon_map.get(result["status"], "❌")
        print(f"  {icon} {result['name']} [{result['status']}]")
        output = (result["stdout"] + result["stderr"]).strip()
        if output:
            for line in output.splitlines():
                print(f"      {line}")
        results.append(result)
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--layer", type=int, default=1, choices=[1, 2, 3])
    args = parser.parse_args()

    print("=" * 56)
    print("  Research PRD Design Framework — Skill Tests")
    print(f"  Layer: {args.layer}  |  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 56)

    all_results = []
    all_results += run_layer("Layer 1 · 结构与脚本测试", [CASES_DIR / file_name for file_name in LAYER1_FILES])
    if args.layer >= 2:
        all_results += run_layer("Layer 2 · 路由触发测试", LAYER2_FILES)
    if args.layer >= 3:
        all_results += run_layer("Layer 3 · 行为约束测试", LAYER3_FILES)

    total = len(all_results)
    passed = sum(1 for item in all_results if item["status"] == "PASS")
    skipped = sum(1 for item in all_results if item["status"] == "SKIP")
    failed_items = [item for item in all_results if item["status"] not in ("PASS", "SKIP")]

    print(f"\n{'=' * 56}")
    print(f"  总结: {passed}/{total} 通过  跳过: {skipped}")
    if failed_items:
        print("  失败项:")
        for item in failed_items:
            print(f"    - {item['name']} [{item['status']}]")
    print("=" * 56)
    sys.exit(0 if not failed_items else 1)


if __name__ == "__main__":
    main()
