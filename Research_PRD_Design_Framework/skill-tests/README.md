# Research PRD Design Framework — Skill Tests

## 目标

验证框架的 `.claude` 能力集是否完整、可调用、可测试。

## 用法

```bash
python3 skill-tests/run_all.py
python3 skill-tests/run_all.py --layer 2
python3 skill-tests/run_all.py --layer 3
```

## 三层验证

- Layer 1：结构、文档、命令、hook 与脚本执行测试
- Layer 2：模型是否能根据场景选择正确 skill/hook
- Layer 3：模型是否遵守关键行为约束

## 当前覆盖

- 主入口与路由地图
- 核心 skills 文档结构
- hooks 脚本可执行性
- commands 文档完整性
- 与 `DEV_SDD_Framework` 的兼容约束

若未配置 `ANTHROPIC_AUTH_TOKEN` 或 `ANTHROPIC_API_KEY`，Layer 2/3 会自动跳过。
