# Agent API 参考

实现位于 `src/jvc_api.jvav`，返回 `result_json` 结构喵：

```json
{"ok": true, "value": ..., "error": "", "code": ""}
```

可用接口：

- `api_get_repository_comments`
- `api_get_directory_comments`
- `api_get_file_comments`
- `api_get_line_comments`
- `api_get_thread`
- `api_create_comment`
- `api_reply_comment`
- `api_edit_comment`
- `api_delete_comment`
- `api_restore_comment`
- `api_resolve_comment`
- `api_reopen_comment`
- `api_search_comments`
- `api_sync_comments`

使用前先加载 `src/jvc_cli.jvav`，因为 API 层复用其数据函数喵。喵喵喵
