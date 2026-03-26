#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import json
import os
import re
import sys


def find_framework_root() -> Path:
    env_root = os.environ.get("FRAMEWORK_ROOT")
    if env_root:
        return Path(env_root).resolve()
    current = Path.cwd().resolve()
    for parent in [current, *current.parents]:
        if (parent / "CLAUDE.md").exists():
            return parent
    return current


def get_project_name(root: Path) -> str:
    env_project = os.environ.get("PROJECT")
    if env_project:
        return env_project
    content = (root / "CLAUDE.md").read_text(encoding="utf-8")
    match = re.search(r"^PROJECT:\s*(.*)$", content, re.MULTILINE)
    value = match.group(1).strip() if match else ""
    return value or "default-research-project"


def main() -> None:
    root = find_framework_root()
    project = get_project_name(root)
    stage = sys.argv[1] if len(sys.argv) > 1 else "RESEARCH"
    next_action = sys.argv[2] if len(sys.argv) > 2 else "继续整理当前阶段输出"
    notes = sys.argv[3] if len(sys.argv) > 3 else ""

    handoff = {
        "timestamp": datetime.now().isoformat(),
        "reason": "context_budget",
        "project": project,
        "stage": stage,
        "next_action": next_action,
        "notes": notes,
    }
    target = root / "projects" / project / "HANDOFF.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(handoff, ensure_ascii=False, indent=2), encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
