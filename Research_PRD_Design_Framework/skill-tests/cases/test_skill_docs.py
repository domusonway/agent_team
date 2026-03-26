#!/usr/bin/env python3
"""检查核心技能文档结构完整性。"""
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent

SKILL_REQUIREMENTS = {
    ".claude/skills/research-intake/SKILL.md": ["触发时机", "输入", "执行步骤", "输出格式"],
    ".claude/skills/source-discovery/SKILL.md": ["触发时机", "资料类型", "执行步骤", "输出格式"],
    ".claude/skills/expert-mapping/SKILL.md": ["触发时机", "候选来源", "执行步骤", "输出格式"],
    ".claude/skills/prd-synthesis/SKILL.md": ["触发时机", "前置条件", "执行步骤", "输出格式"],
    ".claude/skills/solution-architecture/SKILL.md": ["触发时机", "前置条件", "执行步骤", "PLAN.md 最小标准", "输出格式"],
    ".claude/skills/output-validation/SKILL.md": ["触发时机", "检查清单", "输出格式"],
}


def test_skill_sections() -> None:
    missing_messages = []
    for relative_path, required_sections in SKILL_REQUIREMENTS.items():
        content = (ROOT / relative_path).read_text(encoding="utf-8")
        missing = [section for section in required_sections if section not in content]
        if missing:
            missing_messages.append(f"{relative_path}: {missing}")
    assert not missing_messages, " ; ".join(missing_messages)


def test_solution_skill_mentions_dev_sdd_framework() -> None:
    content = (ROOT / ".claude/skills/solution-architecture/SKILL.md").read_text(encoding="utf-8")
    assert "DEV_SDD_Framework" in content, "方案技能应明确说明交付给 DEV_SDD_Framework"


if __name__ == "__main__":
    tests = [test_skill_sections, test_solution_skill_mentions_dev_sdd_framework]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
        except AssertionError as exc:
            print(f"  ❌ {test.__name__}: {exc}")
            failed += 1
    sys.exit(failed)
