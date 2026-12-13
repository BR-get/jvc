# Agent 集成

Agent 应调用结构化 API，不要解析 CLI 文本喵。

流程：

1. 加载 `src/jvc_cli.jvav`。
2. 加载 `src/jvc_api.jvav`。
3. 调用 `api_*` 函数。
4. 检查 `ok`。
5. 成功时使用 `value`，失败时读取 `code` 和 `error` 喵。

所有输出都是 JSON 兼容结构。未来接入 MCP 时可直接包装这些函数，不需要重写业务逻辑喵。喵喵喵
