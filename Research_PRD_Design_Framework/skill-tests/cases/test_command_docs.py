#!/usr/bin/env python3
"""检查命令文档是否齐备。"""
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent

COMMAND_REQUIREMENTS = {
    ".claude/commands/new-project.md": ["/project:new", "用法", "执行步骤"],
    ".claude/commands/switch-project.md": ["/project:switch", "用法", "执行步骤"],
    ".claude/commands/validate-framework.md": ["/project:validate", "用法", "执行步骤", "Layer 1", "Layer 2", "Layer 3"],
}


def test_command_docs_complete() -> None:
    missing_messages = []
    for relative_path, required_tokens in COMMAND_REQUIREMENTS.items():
        content = (ROOT / relative_path).read_text(encoding="utf-8")
        missing = [token for token in required_tokens if token not in content]
        if missing:
            missing_messages.append(f"{relative_path}: {missing}")
    assert not missing_messages, " ; ".join(missing_messages)


if __name__ == "__main__":
    failed = 0
    try:
        test_command_docs_complete()
        print("  ✅ test_command_docs_complete")
    except AssertionError as exc:
        print(f"  ❌ test_command_docs_complete: {exc}")
        failed += 1
    sys.exit(failed)
