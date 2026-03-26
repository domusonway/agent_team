# /project:new — 从模板创建新的调研/PRD/方案项目

## 用法

```text
/project:new <project-name>
```

## 执行步骤

1. 检查 `projects/<project-name>/` 是否存在
2. 复制 `projects/_template/` 到新项目目录
3. 替换模板占位符与创建日期
4. 在根 `CLAUDE.md` 中设置激活项目
5. 初始化 `memory/sessions/`
6. 从 `docs/RESEARCH.md` 开始进入调研阶段
