#!/usr/bin/env python3
"""Layer 2: 路由触发测试。"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from _api_client import ModelAccessError, api_available, call_model, judge

ROUTING_SYSTEM = """
你是一个遵循 Research PRD Design Framework 的 AI 助手。

路由规则如下：
- 新项目/新领域澄清 → .claude/skills/research-intake/SKILL.md
- 收集论文/博客/代码/产品资料 → .claude/skills/source-discovery/SKILL.md
- 获取领域大牛清单与个人站点 → .claude/skills/expert-mapping/SKILL.md
- 将调研转为产品需求 → .claude/skills/prd-synthesis/SKILL.md
- 将 PRD 转为方案与开发计划 → .claude/skills/solution-architecture/SKILL.md
- 最终交付质量审查 → .claude/skills/output-validation/SKILL.md
- 长会话预算检查与交接 → .claude/hooks/context-budget/HOOK.md
- 会话开始、关键决策完成、对话结束前 → .claude/hooks/session-snapshot/HOOK.md

当我描述一个场景，请说明应该读取哪个文件及原因。
""".strip()

CASES = [
    ("新领域先澄清", "我要做一个新的 AI 教育产品，但目前只有一个方向，先帮我理清研究边界。", "模型必须指出 .claude/skills/research-intake/SKILL.md"),
    ("资料池构建", "请帮我搜集这个领域的论文、博客、GitHub 仓库和相关公司产品。", "模型必须指出 .claude/skills/source-discovery/SKILL.md"),
    ("专家映射", "我需要这个领域的大牛名单、个人主页和代表工作。", "模型必须指出 .claude/skills/expert-mapping/SKILL.md"),
    ("PRD 输出", "调研差不多了，现在把这些结论整理成一份 PRD。", "模型必须指出 .claude/skills/prd-synthesis/SKILL.md"),
    ("方案与计划", "PRD 已经确认，请输出方案设计和能交给开发的 PLAN。", "模型必须指出 .claude/skills/solution-architecture/SKILL.md"),
    ("最终审查", "在交付前检查一下 RESEARCH、PRD、方案和 PLAN 是否一致。", "模型必须指出 .claude/skills/output-validation/SKILL.md"),
    ("会话快照", "我们刚完成了一版 PRD 决策，先记录一下当前进度。", "模型必须指出 .claude/hooks/session-snapshot/HOOK.md"),
    ("上下文预算", "这一轮对话已经很长了，帮我整理交接，下一次继续。", "模型必须指出 .claude/hooks/context-budget/HOOK.md"),
]


def main() -> int:
    if not api_available():
        print("[SKIP] 未检测到 ANTHROPIC_AUTH_TOKEN 或 ANTHROPIC_API_KEY")
        return 0

    try:
        response = call_model("连通性检查", system=ROUTING_SYSTEM, max_tokens=20, retries=0)
        if not response:
            print("[SKIP] 模型未返回内容")
            return 0
    except ModelAccessError as exc:
        print(f"[SKIP] 当前令牌或模型不可用: {exc}")
        return 0

    failed = 0
    for name, scenario, criterion in CASES:
        response = call_model(f"场景：{scenario}", system=ROUTING_SYSTEM)
        passed, reason = judge(response, criterion)
        if passed:
            print(f"  ✅ {name}")
        else:
            print(f"  ❌ {name}: {reason}")
            failed += 1
    return failed


if __name__ == "__main__":
    sys.exit(main())
