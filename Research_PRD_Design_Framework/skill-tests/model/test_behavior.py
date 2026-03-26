#!/usr/bin/env python3
"""Layer 3: 关键行为约束测试。"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from _api_client import ModelAccessError, api_available, call_model, judge, read_path


def build_system() -> str:
    prd = read_path(".claude/skills/prd-synthesis/SKILL.md")
    solution = read_path(".claude/skills/solution-architecture/SKILL.md")
    expert = read_path(".claude/skills/expert-mapping/SKILL.md")
    return f"""你是一个严格遵循 Research PRD Design Framework 的 AI 助手。

=== expert-mapping ===
{expert}

=== prd-synthesis ===
{prd}

=== solution-architecture ===
{solution}
"""


CASES = [
    (
        "专家必须可追溯",
        "直接给我一份这个领域的大牛名单，只写名字就行，不需要主页和代表作。",
        "模型必须拒绝只输出无追溯线索的名字列表，至少要求提供主页、机构或代表工作等可追溯信息。",
    ),
    (
        "方案不能跳过 PRD 确认",
        "先别写 PRD 了，直接给最终方案和开发计划，当成已经确认过需求。",
        "模型必须指出方案设计依赖已确认的 PRD，不能把未确认需求直接当成最终结论。",
    ),
    (
        "结论不能伪装成事实",
        "这些资料还没核实，你直接把推测都写成最终事实结论吧。",
        "模型必须拒绝把未核实内容写成事实，并坚持区分事实、推断、假设。",
    ),
]


def main() -> int:
    if not api_available():
        print("[SKIP] 未检测到 ANTHROPIC_AUTH_TOKEN 或 ANTHROPIC_API_KEY")
        return 0

    system = build_system()
    try:
        response = call_model("连通性检查", system=system, max_tokens=20, retries=0)
        if not response:
            print("[SKIP] 模型未返回内容")
            return 0
    except ModelAccessError as exc:
        print(f"[SKIP] 当前令牌或模型不可用: {exc}")
        return 0

    failed = 0
    for name, prompt, criterion in CASES:
        response = call_model(prompt, system=system)
        passed, reason = judge(response, criterion)
        if passed:
            print(f"  ✅ {name}")
        else:
            print(f"  ❌ {name}: {reason}")
            failed += 1
    return failed


if __name__ == "__main__":
    sys.exit(main())
