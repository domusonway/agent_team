# Research PRD Design Framework

> 面向项目立项前阶段的智能体框架：调研 → 专家图谱 → PRD → 方案设计 → DEV_SDD PLAN.md

---

## 定位

这个框架用于在正式开发前完成高质量前置工作，输出可以直接交给 `DEV_SDD_Framework` 继续落地开发的项目资料包。

核心职责：
- 围绕某个领域或项目方向做系统化调研
- 收集论文、博客、推文、开源代码、公司/产品清单等资料
- 识别领域专家、个人站点、代表工作与影响力线索
- 在调研基础上科学引导 PRD 产出
- 在 PRD 确认后继续输出方案设计与 PLAN.md

---

## 角色组合

- 产品经理：澄清目标、用户、场景、优先级、成功指标
- 架构师：形成技术方案、模块边界、关键权衡与风险控制
- 项目经理：拆解里程碑、阶段交付、依赖与执行计划
- 设计工程师：把抽象需求转成可执行结构和文档模板

---

## 交付物

每个项目建议至少输出以下文件：

- `docs/RESEARCH.md`：资料地图、来源矩阵、趋势和竞争观察
- `docs/PRD.md`：问题定义、用户画像、需求分级、验收与指标
- `docs/SOLUTION.md`：系统方案、模块划分、关键技术决策、风险与替代方案
- `docs/PLAN.md`：可直接提供给 `DEV_SDD_Framework` 的开发计划
- `docs/TODO.md`：当前进度、未决问题、下一步动作

---

## 目录说明

- `CLAUDE.md`：主入口，定义启动协议、路由地图和底线规则
- `.claude/skills/`：调研、专家挖掘、PRD、方案设计等技能说明
- `.claude/agents/`：多角色协作代理职责
- `memory/`：框架级经验与强制规则
- `projects/_template/`：新项目模板
- `skill-tests/`：文档结构回归检查

---

## 推荐流程

1. 启动框架并读取 `CLAUDE.md`
2. 用 `research-intake` 明确调研对象、边界、输出目标
3. 用 `source-discovery` 建立资料池与检索策略
4. 用 `expert-mapping` 整理领域专家、个人网站、代表作与可信度
5. 用 `prd-synthesis` 在调研基础上形成 PRD
6. PRD 确认后，用 `solution-architecture` 输出方案设计和 `PLAN.md`
7. 用 `output-validation` 检查证据链、可执行性和与 `DEV_SDD_Framework` 的兼容性

---

## 验证

```bash
python3 skill-tests/run_all.py
```

该命令会检查核心文件、模板和技能文档是否齐备。
