#!/usr/bin/env python3
"""检查 verify-rules hook 脚本。"""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
from datetime import datetime

ROOT = Path(__file__).parent.parent.parent
SCRIPT = ROOT / ".claude" / "hooks" / "verify-rules" / "check.sh"


def test_script_exists() -> None:
    assert SCRIPT.exists(), "缺少 verify-rules/check.sh"


def test_script_syntax() -> None:
    result = subprocess.run(["bash", "-n", str(SCRIPT)], capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr


def test_script_runs_with_demo_project() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        framework_root = Path(temp_dir) / "framework"
        session_dir = framework_root / "projects" / "demo" / "memory" / "sessions"
        docs_dir = framework_root / "projects" / "demo" / "docs"
        session_dir.mkdir(parents=True)
        docs_dir.mkdir(parents=True)
        (framework_root / "CLAUDE.md").write_text("PROJECT: demo\nPROJECT_PATH: projects/demo\n", encoding="utf-8")
        today_file = session_dir / f"{datetime.now().strftime('%Y-%m-%d_%H-%M')}.md"
        today_file.write_text("status: completed\n", encoding="utf-8")
        for name in ["RESEARCH.md", "PRD.md", "SOLUTION.md", "PLAN.md"]:
            (docs_dir / name).write_text("# ok\n", encoding="utf-8")

        env = {**os.environ, "FRAMEWORK_ROOT": str(framework_root), "PROJECT": "demo"}
        result = subprocess.run(["bash", str(SCRIPT)], capture_output=True, text=True, check=False, env=env)
        assert result.returncode == 0, result.stdout + result.stderr
        assert "✅" in result.stdout


if __name__ == "__main__":
    tests = [test_script_exists, test_script_syntax, test_script_runs_with_demo_project]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
        except AssertionError as exc:
            print(f"  ❌ {test.__name__}: {exc}")
            failed += 1
    sys.exit(failed)
