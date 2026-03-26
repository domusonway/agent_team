#!/usr/bin/env python3
from __future__ import annotations

from datetime import datetime
from pathlib import Path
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
    project = match.group(1).strip() if match else ""
    return project or "default-research-project"


def get_session_dir(root: Path, project: str) -> Path:
    session_dir = root / "projects" / project / "memory" / "sessions"
    session_dir.mkdir(parents=True, exist_ok=True)
    return session_dir


def get_latest_in_progress(session_dir: Path) -> Path | None:
    files = sorted(session_dir.glob("*.md"), reverse=True)
    for file_path in files:
        content = file_path.read_text(encoding="utf-8")
        if "status: in-progress" in content:
            return file_path
    return None


def create_session_file(session_dir: Path, session_id: str) -> Path:
    return session_dir / f"{session_id}.md"


def cmd_start(task: str, loaded: str) -> None:
    root = find_framework_root()
    project = get_project_name(root)
    session_dir = get_session_dir(root, project)
    previous = get_latest_in_progress(session_dir)

    now = datetime.now()
    session_id = now.strftime("%Y-%m-%d_%H-%M")
    filepath = create_session_file(session_dir, session_id)
    resume_note = f"续接 {previous.stem}" if previous else "新会话"

    content = f"""---
status: in-progress
session_id: {session_id}
project: {project}
task: {task}
---

[SESSION-START]
时间: {now.strftime("%H:%M")}
加载内容: {loaded}
续接: {resume_note}
[/SESSION-START]
"""
    filepath.write_text(content, encoding="utf-8")
    print(filepath)


def cmd_checkpoint(event: str, result: str, state: str) -> None:
    root = find_framework_root()
    project = get_project_name(root)
    session_dir = get_session_dir(root, project)
    filepath = get_latest_in_progress(session_dir)
    if filepath is None:
        raise SystemExit("无进行中的 session，请先执行 start")
    block = f"""
[CHECKPOINT {datetime.now().strftime("%H:%M")}]
事件: {event}
结果: {result}
当前状态: {state}
[/CHECKPOINT]
"""
    with filepath.open("a", encoding="utf-8") as handle:
        handle.write(block)
    print(filepath)


def cmd_end(completed: str, interrupted: str, next_step: str) -> None:
    root = find_framework_root()
    project = get_project_name(root)
    session_dir = get_session_dir(root, project)
    filepath = get_latest_in_progress(session_dir)
    if filepath is None:
        now = datetime.now()
        session_id = now.strftime("%Y-%m-%d_%H-%M")
        filepath = create_session_file(session_dir, session_id)
        filepath.write_text(
            f"---\nstatus: in-progress\nsession_id: {session_id}\nproject: {project}\ntask: 未记录\n---\n",
            encoding="utf-8",
        )
    block = f"""
[SESSION-END]
时间: {datetime.now().strftime("%H:%M")}
完成了: {completed}
未完成: {interrupted}
下次继续: {next_step}
记忆候选: 无
[/SESSION-END]
"""
    with filepath.open("a", encoding="utf-8") as handle:
        handle.write(block)
    content = filepath.read_text(encoding="utf-8")
    content = content.replace("status: in-progress", "status: completed", 1)
    filepath.write_text(content, encoding="utf-8")
    print(filepath)


def cmd_list() -> None:
    root = find_framework_root()
    project = get_project_name(root)
    session_dir = get_session_dir(root, project)
    files = sorted(session_dir.glob("*.md"), reverse=True)
    for file_path in files:
        content = file_path.read_text(encoding="utf-8")
        status = "completed" if "status: completed" in content else "in-progress"
        print(f"{file_path.name}\t{status}")


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("用法: write.py <start|checkpoint|end|list> [args...]")
    command = sys.argv[1]
    if command == "start":
        task = sys.argv[2] if len(sys.argv) > 2 else "待明确"
        loaded = sys.argv[3] if len(sys.argv) > 3 else "memory/INDEX.md"
        cmd_start(task, loaded)
        return
    if command == "checkpoint":
        event = sys.argv[2] if len(sys.argv) > 2 else "未命名事件"
        result = sys.argv[3] if len(sys.argv) > 3 else "无"
        state = sys.argv[4] if len(sys.argv) > 4 else "进行中"
        cmd_checkpoint(event, result, state)
        return
    if command == "end":
        completed = sys.argv[2] if len(sys.argv) > 2 else "未记录"
        interrupted = sys.argv[3] if len(sys.argv) > 3 else "无"
        next_step = sys.argv[4] if len(sys.argv) > 4 else "待定"
        cmd_end(completed, interrupted, next_step)
        return
    if command == "list":
        cmd_list()
        return
    raise SystemExit(f"未知命令: {command}")


if __name__ == "__main__":
    main()
