````markdown
# Research PRD Design Framework · 主入口

> 版本: v1.0 | 调研优先 | 证据驱动 | PRD/方案一体化

***

## ⚡ 启动协议

```
Step 1: 读取 memory/INDEX.md
        → 激活框架级 CRITICAL 规则

Step 2: 检查下方「当前激活项目」字段
        有值 → 读取 projects/<PROJECT>/CLAUDE.md
               读取 projects/<PROJECT>/memory/INDEX.md
               读取 projects/<PROJECT>/docs/TODO.md
        无值 → 跳过，纯框架模式

Step 2.5: 检查 projects/<PROJECT>/memory/sessions/ 最新文件
          若存在 status: in-progress 的文件 →
              输出 [RESUME]
          若不存在 →
              输出 [NEW SESSION]
          开始会话后，按 `.claude/hooks/session-snapshot/HOOK.md` 记录 session-start

Step 3: 根据用户意图路由
        新领域/新方向 → .claude/skills/research-intake/SKILL.md
        找资料/建来源池 → .claude/skills/source-discovery/SKILL.md
        找领域大牛/个人站 → .claude/skills/expert-mapping/SKILL.md
        输出或修订 PRD → .claude/skills/prd-synthesis/SKILL.md
        PRD 确认后输出方案与计划 → .claude/skills/solution-architecture/SKILL.md
        最终交付前校验 → .claude/skills/output-validation/SKILL.md
        多轮调研/长文档整理/准备跨会话交接 → .claude/hooks/context-budget/HOOK.md

Step 4: 输出确认语
        "[RPD就绪] 框架v1.0 | 项目:<名称或无> | 等待调研/PRD/方案任务"
```

> 未输出确认语，视为启动未完成。

***

## 当前激活项目

```
PROJECT: ai-fake-project-detector
PROJECT_PATH: projects/ai-fake-project-detector
```

***

## 框架级强制规则

1. **先证据后结论** — 任何结论都必须标明来源类别与访问时间
2. **事实、推断、假设分离** — 禁止把猜测写成事实
3. **专家图谱必须可追溯** — 个人简介、主页、机构、代表作至少给出两类证据
4. **PRD 必须可验证** — 用户、场景、目标、指标、范围、验收缺一不可
5. **方案必须服务 PRD** — 每个核心设计项都要能回溯到明确需求或约束
6. **PLAN.md 必须可开发** — 任务拆分、依赖顺序、里程碑可直接交给 DEV_SDD_Framework 使用

***

## 按需加载地图

| 当前任务 | 读取路径 |
|---------|---------|
| 任何任务开始 | `memory/INDEX.md` |
| 新项目/新领域澄清 | `.claude/skills/research-intake/SKILL.md` |
| 收集论文/博客/代码/产品资料 | `.claude/skills/source-discovery/SKILL.md` |
| 获取领域大牛清单与个人站点 | `.claude/skills/expert-mapping/SKILL.md` |
| 将调研转为产品需求 | `.claude/skills/prd-synthesis/SKILL.md` |
| 将 PRD 转为方案与开发计划 | `.claude/skills/solution-architecture/SKILL.md` |
| 最终交付质量审查 | `.claude/skills/output-validation/SKILL.md` |
| 单次会话开始/关键决策后/对话结束前 | `.claude/hooks/session-snapshot/HOOK.md` |
| 长会话预算检查与交接 | `.claude/hooks/context-budget/HOOK.md` |
| 高复杂度多角色协作 | `.claude/agents/researcher.md` |
| 产品目标建模 | `.claude/agents/product-manager.md` |
| 架构与模块设计 | `.claude/agents/architect.md` |
| 计划与里程碑编排 | `.claude/agents/project-manager.md` |

***

## 工作模式

| 分数 | 模式 | 适用场景 | 最低交付要求 |
|-----|------|---------|-------------|
| 0–3 | L 轻量 | 已有明确目标，只补充少量资料 | RESEARCH 摘要 + PRD 精简版 |
| 4–7 | M 标准 | 常规新项目，需要完整 PRD 与方案 | RESEARCH + PRD + SOLUTION + PLAN |
| 8+ | H 完整 | 新领域、高不确定性、多角色协同 | 全套文档 + 专家图谱 + 分阶段计划 |

评分维度：
- 领域陌生度
- 资料分散度
- 竞品复杂度
- 技术不确定性
- 跨团队协同程度

***

## 标准输出包

```
projects/<name>/docs/RESEARCH.md
projects/<name>/docs/PRD.md
projects/<name>/docs/SOLUTION.md
projects/<name>/docs/PLAN.md
projects/<name>/docs/TODO.md
```

其中 `PLAN.md` 需满足以下要求：
- 有里程碑与批次
- 每个批次包含目标、输入、输出、风险
- 能映射到开发模块或工作流
- 不写空泛动作，例如“继续完善”

***

## Hook 触发规则

| 时机 | Hook | 目的 |
|------|------|------|
| 会话开始、关键决策完成、对话结束前 | `session-snapshot` | 记录进度，支持续接 |
| 对话轮次较长、文档已较大、准备跨会话切换 | `context-budget` | 防止上下文退化，生成交接文件 |

***

## Commands

可使用以下命令文档辅助操作：

```
.claude/commands/new-project.md
.claude/commands/switch-project.md
.claude/commands/validate-framework.md
```

***

## 角色协作原则

- Researcher 负责资料搜集、趋势判断、证据整理
- Product Manager 负责问题定义、用户价值、范围控制
- Architect 负责方案结构、关键权衡、可扩展性
- Project Manager 负责阶段计划、依赖和交付节奏

多角色输出时，最终汇总必须回到统一文档，不得出现互相冲突的目标和术语。

***

## 对 DEV_SDD_Framework 的兼容要求

交付给开发框架的 `PLAN.md` 至少应包含：

1. 项目目标与验收口径
2. 模块拆分与依赖关系
3. 每批次开发范围
4. 风险与预验证项
5. 建议优先级

若需要进一步落地到 `DEV_SDD_Framework/projects/<project>/modules/*/SPEC.md`，应在 `SOLUTION.md` 中提前给出模块接口与边界。

````
