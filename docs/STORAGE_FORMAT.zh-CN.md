# 存储格式

权威数据使用 UTF-8 JSON 文件喵。

Thread 字段：`id`、`target`、`status`、`created_at`、`updated_at`、`deleted_at`。

Comment 字段：`id`、`thread_id`、`reply_to`、`author`、`content`、`status`、`labels`、`created_at`、`updated_at`、`deleted_at`。

删除采用 `deleted_at` 软删除，不删除文件。Thread 的删除会级联软删除其 Comment，恢复时按实体单独恢复。Thread 和 Comment 的 `status` 相互独立，支持 `open` 和 `resolved`。

目标类型：`repository`、`directory`、`file`、`line`、`range`。行和区间目标包含锚点：commit、blob、起止行、选中文本、前后文和状态喵。喵喵喵
