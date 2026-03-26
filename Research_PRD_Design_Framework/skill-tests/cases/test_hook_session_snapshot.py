#!/usr/bin/env python3
"""检查 session-snapshot hook 文档和脚本。"""
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).parent.parent.parent
HOOK_DIR = ROOT / ".claude" / "hooks" / "session-snapshot"
SCRIPT = HOOK_DIR / "write.py"


def make_framework_root(tmp: Path) -> Path:
    framework_root = tmp / "framework"
    (framework_root / "projects" / "demo" / "memory" / "sessions").mkdir(parents=True)
    (framework_root / "CLAUDE.md").write_text("PROJECT: demo\nPROJECT_PATH: projects/demo\n", encoding="utf-8")
    return framework_root


def run_script(framework_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = {"FRAMEWORK_ROOT": str(framework_root), **dict(**__import__("os").environ)}
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )


def test_hook_files_exist() -> None:
    assert (HOOK_DIR / "HOOK.md").exists(), "缺少 HOOK.md"
    assert SCRIPT.exists(), "缺少 write.py"


def test_session_script_lifecycle() -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        framework_root = make_framework_root(Path(temp_dir))
        start = run_script(framework_root, "start", "调研智能体", "research-intake")
        assert start.returncode == 0, start.stderr

        checkpoint = run_script(framework_root, "checkpoint", "完成调研", "得到结论", "RESEARCH 完成")
        assert checkpoint.returncode == 0, checkpoint.stderr

        end = run_script(framework_root, "end", "完成初版调研", "PRD 待整理", "继续写 PRD")
        assert end.returncode == 0, end.stderr

        session_files = list((framework_root / "projects" / "demo" / "memory" / "sessions").glob("*.md"))
        assert len(session_files) == 1, "应创建一个 session 文件"
        content = session_files[0].read_text(encoding="utf-8")
        for token in ["[SESSION-START]", "[CHECKPOINT", "[SESSION-END]", "status: completed"]:
            assert token in content, f"session 文件缺少: {token}"


if __name__ == "__main__":
    tests = [test_hook_files_exist, test_session_script_lifecycle]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
        except AssertionError as exc:
            print(f"  ❌ {test.__name__}: {exc}")
            failed += 1
    sys.exit(failed)
