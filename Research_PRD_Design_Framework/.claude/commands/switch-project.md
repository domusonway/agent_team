# /project:switch — 切换当前激活项目

## 用法

```text
/project:switch <project-name>
```

## 执行步骤

1. 确认 `projects/<project-name>/` 目录存在
2. 更新根 `CLAUDE.md` 中的 `PROJECT` 和 `PROJECT_PATH`
3. 读取项目 `CLAUDE.md`、`docs/TODO.md`、`memory/INDEX.md`
4. 若存在 session 记录，优先续接最近 in-progress 会话
