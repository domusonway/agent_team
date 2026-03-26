#!/usr/bin/env python3
"""检查框架关键文件和结构是否存在。"""
from pathlib import Path
import sys

ROOT = Path(__file__).parent.parent.parent

REQUIRED_FILES = [
    "README.md",
    "CLAUDE.md",
    "AGENTS.md",
    "docs/PROJECT_RULES.md",
    "memory/INDEX.md",
    ".claude/settings.local.json",
    ".claude/skills/research-intake/SKILL.md",
    ".claude/skills/source-discovery/SKILL.md",
    ".claude/skills/expert-mapping/SKILL.md",
    ".claude/skills/prd-synthesis/SKILL.md",
    ".claude/skills/solution-architecture/SKILL.md",
    ".claude/skills/output-validation/SKILL.md",
    ".claude/agents/researcher.md",
    ".claude/agents/product-manager.md",
    ".claude/agents/architect.md",
    ".claude/agents/project-manager.md",
    ".claude/hooks/session-snapshot/HOOK.md",
    ".claude/hooks/session-snapshot/write.py",
    ".claude/hooks/context-budget/HOOK.md",
    ".claude/hooks/context-budget/handoff.py",
    ".claude/hooks/verify-rules/check.sh",
    ".claude/commands/new-project.md",
    ".claude/commands/switch-project.md",
    ".claude/commands/validate-framework.md",
    "projects/_template/CLAUDE.md",
    "projects/_template/docs/RESEARCH.md",
    "projects/_template/docs/PRD.md",
    "projects/_template/docs/SOLUTION.md",
    "projects/_template/docs/PLAN.md",
    "projects/_template/docs/TODO.md",
]


def test_required_files_exist():
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    assert not missing, f"缺少文件: {missing}"


def test_claude_contains_routing_and_compatibility():
    content = (ROOT / "CLAUDE.md").read_text()
    required = [
        "research-intake",
        "source-discovery",
        "expert-mapping",
        "prd-synthesis",
        "solution-architecture",
        "output-validation",
        "session-snapshot",
        "context-budget",
        ".claude/commands/new-project.md",
        "DEV_SDD_Framework",
    ]
    missing = [item for item in required if item not in content]
    assert not missing, f"CLAUDE.md 缺少关键内容: {missing}"


def test_prd_template_has_required_sections():
    content = (ROOT / "projects/_template/docs/PRD.md").read_text()
    required = ["产品目标", "目标用户", "核心场景", "范围", "非目标", "成功指标", "验收标准"]
    missing = [item for item in required if item not in content]
    assert not missing, f"PRD 模板缺少章节: {missing}"


def test_plan_template_mentions_dev_sdd_framework():
    content = (ROOT / "projects/_template/docs/PLAN.md").read_text()
    assert "DEV_SDD_Framework" in content, "PLAN 模板应声明交接给 DEV_SDD_Framework"


def test_research_template_has_source_matrix_and_experts():
    content = (ROOT / "projects/_template/docs/RESEARCH.md").read_text()
    required = ["来源矩阵", "专家图谱", "竞品与生态", "事实", "推断", "假设", "待验证"]
    missing = [item for item in required if item not in content]
    assert not missing, f"RESEARCH 模板缺少章节: {missing}"


if __name__ == "__main__":
    tests = [
        test_required_files_exist,
        test_claude_contains_routing_and_compatibility,
        test_prd_template_has_required_sections,
        test_plan_template_mentions_dev_sdd_framework,
        test_research_template_has_source_matrix_and_experts,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"  ✅ {test.__name__}")
        except AssertionError as exc:
            print(f"  ❌ {test.__name__}: {exc}")
            failed += 1
    sys.exit(failed)
