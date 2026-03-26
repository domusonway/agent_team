#!/usr/bin/env python3
"""检查 context-budget hook 文档和脚本。"""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).parent.parent.parent
HOOK_DIR = ROOT / ".claude" / "hooks" / "context-budget"
SCRIPT = HOOK_DIR / "handoff.py"


def test_hook_files_exist() -> None:
    assert (HOOK_DIR / "HOOK.md").exists(), "缺少 HOOK.md"
    assert SCRIPT.exists(), "缺少 handoff.py"


def test_handoff_script_generates_json() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        framework_root = Path(temp_dir) / "framework"
        (framework_root / "projects" / "demo").mkdir(parents=True)
        (framework_root / "CLAUDE.md").write_text("PROJECT: demo\nPROJECT_PATH: projects/demo\n", encoding="utf-8")
        env = {**os.environ, "FRAMEWORK_ROOT": str(framework_root)}
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "PRD", "继续完善方案", "需要补充来源矩阵"],
            capture_output=True,
            text=True,
            check=False,
            env=env,
        )
        assert result.returncode == 0, result.stderr

        handoff_path = framework_root / "projects" / "demo" / "HANDOFF.json"
        assert handoff_path.exists(), "应生成 HANDOFF.json"
        data = json.loads(handoff_path.read_text(encoding="utf-8"))
        assert data["project"] == "demo"
        assert data["stage"] == "PRD"
        assert data["next_action"] == "继续完善方案"


if __name__ == "__main__":
    tests = [test_hook_files_exist, test_handoff_script_generates_json]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
        except AssertionError as exc:
            print(f"  ❌ {test.__name__}: {exc}")
            failed += 1
    sys.exit(failed)
