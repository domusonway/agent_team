# HOOK: context-budget
> 触发时机：长时调研、多轮 PRD/方案迭代、准备跨会话交接时

---

## 为什么需要

这个框架会处理大量资料、来源矩阵、专家图谱和长文档。
当上下文过长时，模型更容易：

- 重复结论
- 混淆事实与假设
- 遗漏来源引用
- 丢失 PRD 与方案之间的对应关系

---

## 建议触发条件

满足任一条件时执行预算检查：

1. 单次对话超过 12 轮
2. 已完成 RESEARCH / PRD / SOLUTION 中任意一个大章节
3. 准备切换到新对话继续推进
4. 用户要求“总结当前进度”或“准备下次继续”

---

## 执行动作

1. 确认 `docs/TODO.md` 已更新当前进度
2. 记录一个 session checkpoint
3. 用 `handoff.py` 生成 `HANDOFF.json`
4. 告知用户下一次进入时优先读取交接文件

---

## handoff 内容

`HANDOFF.json` 至少包含：

- 当前项目
- 当前阶段
- 已完成交付物
- 当前中断点
- 下一步动作
- 关键来源或关键风险

---

## 执行脚本

```bash
python3 .claude/hooks/context-budget/handoff.py "<stage>" "<next_action>" "<notes>"
```
