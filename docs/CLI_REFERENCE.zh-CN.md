# CLI 参考

命令格式：`jvc <command> [options]`喵。

| 命令 | 说明 |
|---|---|
| init | 初始化 `.jvav-comments/` 和索引 |
| status | 查看 Thread / Comment 数量和索引状态 |
| list | 列出未删除评论 |
| show | 查看 Thread 或 Comment |
| add | 创建目标 Thread 和首条 Comment |
| reply | 平铺回复，通过 `reply_to` 关联 |
| edit | 编辑 Comment 内容 |
| delete | 软删除；用 `--thread` 删除 Thread |
| restore | 恢复软删除实体 |
| resolve | 标记为 resolved |
| reopen | 标记为 open |
| search | 文本搜索 |
| sync | 重建索引并执行一致性检查 |
| export | 导出全部权威数据 |
| anchors | 列出待确认锚点 |
| confirm | 确认一个待选锚点位置 |

目标选项：`--repo`、`--directory <path>`、`--file <path>`、`--line <path>:<n>`、`--range <path>:<n>-<m>`。身份覆盖用 `--author`，内容用 `--message` 喵。喵喵喵
