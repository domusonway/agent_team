#!/usr/bin/env bash

set -eu

FRAMEWORK_ROOT="${FRAMEWORK_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../" && pwd)}"
CLAUDE_MD="$FRAMEWORK_ROOT/CLAUDE.md"
PROJECT="${PROJECT:-}"

if [ -z "$PROJECT" ] && [ -f "$CLAUDE_MD" ]; then
    PROJECT=$(grep -E "^PROJECT:" "$CLAUDE_MD" | head -1 | sed 's/PROJECT://' | tr -d ' ')
fi

if [ -z "$PROJECT" ]; then
    echo "⚠️  未检测到激活项目"
    exit 1
fi

SESSION_DIR="$FRAMEWORK_ROOT/projects/$PROJECT/memory/sessions"
PROJECT_DOCS="$FRAMEWORK_ROOT/projects/$PROJECT/docs"
TODAY=$(date +%Y-%m-%d)

PASS=0
WARN=0
FAIL=0

echo "Research PRD Design Framework 验证报告"
echo "项目: $PROJECT"
echo "日期: $TODAY"
echo ""

if [ -d "$SESSION_DIR" ] && ls "$SESSION_DIR"/${TODAY}_*.md >/dev/null 2>&1; then
    echo "✅ 今日 session 文件存在"
    PASS=$((PASS + 1))
else
    echo "❌ 今日没有 session 记录"
    FAIL=$((FAIL + 1))
fi

if [ -f "$PROJECT_DOCS/RESEARCH.md" ]; then
    echo "✅ RESEARCH.md 存在"
    PASS=$((PASS + 1))
else
    echo "⚠️  RESEARCH.md 尚未创建"
    WARN=$((WARN + 1))
fi

if [ -f "$PROJECT_DOCS/PRD.md" ]; then
    echo "✅ PRD.md 存在"
    PASS=$((PASS + 1))
else
    echo "⚠️  PRD.md 尚未创建"
    WARN=$((WARN + 1))
fi

if [ -f "$PROJECT_DOCS/SOLUTION.md" ]; then
    echo "✅ SOLUTION.md 存在"
    PASS=$((PASS + 1))
else
    echo "⚠️  SOLUTION.md 尚未创建"
    WARN=$((WARN + 1))
fi

if [ -f "$PROJECT_DOCS/PLAN.md" ]; then
    echo "✅ PLAN.md 存在"
    PASS=$((PASS + 1))
else
    echo "⚠️  PLAN.md 尚未创建"
    WARN=$((WARN + 1))
fi

echo ""
echo "结果: ✅ $PASS  ⚠️  $WARN  ❌ $FAIL"

if [ "$FAIL" -gt 0 ]; then
    exit 1
fi
