# HOOK: session-snapshot
> 触发时机：① 对话开始 ② 关键结论或关键决策完成后 ③ 对话结束前

---

## 文件路径规则

```text
projects/<PROJECT>/memory/sessions/YYYY-MM-DD_HH-MM.md
```

---

## 触发一：对话开始

启动协议完成后创建 session 文件，记录：

- 当前项目
- 当前任务
- 已加载技能或规则
- 续接信息

---

## 触发二：检查点

满足任一条件时追加检查点：

- 完成一轮重要调研结论
- 形成专家图谱
- 完成 PRD 初稿或确认稿
- 完成方案设计关键决策
- 完成可交付给 DEV_SDD_Framework 的 PLAN.md 批次

记录格式：

```text
[CHECKPOINT HH:MM]
事件: <一句话事件>
结果: <本次结论或产物>
当前状态: <RESEARCH/PRD/SOLUTION/PLAN 的进度>
[/CHECKPOINT]
```

---

## 触发三：对话结束

当用户表达暂停、收工、下次继续时，必须写入：

```text
[SESSION-END]
时间: HH:MM
完成了: <本次完成内容>
未完成: <中断点>
下次继续: <明确的下一步>
记忆候选: <值得沉淀的经验，无则写无>
[/SESSION-END]
```

并将状态改为 `completed`。

---

## 执行脚本

```bash
python3 .claude/hooks/session-snapshot/write.py start "<task>" "<loaded>"
python3 .claude/hooks/session-snapshot/write.py checkpoint "<event>" "<result>" "<state>"
python3 .claude/hooks/session-snapshot/write.py end "<completed>" "<interrupted>" "<next>"
python3 .claude/hooks/session-snapshot/write.py list
```
