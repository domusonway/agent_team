# /project:validate — 运行框架验证

## 用法

```text
/project:validate [layer]
```

## 执行步骤

```bash
python3 skill-tests/run_all.py
python3 skill-tests/run_all.py --layer 2
python3 skill-tests/run_all.py --layer 3
```

## 说明

- Layer 1：结构与文件校验
- Layer 2：技能路由触发校验
- Layer 3：关键行为约束校验
