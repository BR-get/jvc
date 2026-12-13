# 身份

身份优先级喵：

1. 调用覆盖：`--author` 或 API 传入的作者字段。
2. 仓库身份：`.jvav-comments/config.json` 中的 `identity`。
3. 全局身份：用户级 JVAV 配置中的 `jvc/identity.json`。

每条 Comment 都会在创建时保存作者快照（`id` 和 `name`），后续修改配置不会改写历史评论喵。

作者字段用于归属记录，不代表身份认证喵。喵喵喵
