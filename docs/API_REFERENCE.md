# Agent API Reference

Implementations live in `src/jvc_api.jvav` and return `result_json` objects:

```json
{"ok": true, "value": ..., "error": "", "code": ""}
```

Available entry points:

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

Load `src/jvc_cli.jvav` first because the API layer reuses its data helpers.
