# 架构说明

```text
.jvav-comments/
  config.json
  schema.json
  labels.json
  threads/<id>.json
  comments/<id>.json
  pending/<id>.json
  index.sqlite
```

JSON 文件是权威数据，随仓库版本控制；`index.sqlite` 是派生索引，不纳入 Git。运行 `jvc sync` 会从 JSON 重建索引并检查一致性。

分层：

1. 数据层：路径、JSON、原子写、ID、时间戳。
2. 业务层：Thread 与 Comment 生命周期。
3. Git 锚点层：commit / blob / 文本 / 上下文，支持迁移与人工确认。
4. 查询层：JSON 查询和可重建 SQLite 索引。
5. 接口层：CLI 和 Agent API，均返回结构化 JSON。

`plugin load <domain>` 是 JVAV 标准库的主要加载方式喵。喵喵喵
