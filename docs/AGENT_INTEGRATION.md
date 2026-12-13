# Agent Integration

Agents should call the structured API rather than parse CLI text.

1. Load `src/jvc_cli.jvav`.
2. Load `src/jvc_api.jvav`.
3. Call an `api_*` function.
4. Check `ok`.
5. Use `value`; report `code` and `error` on failure.

All outputs are JSON-compatible and avoid internal SQLite details. Future MCP wrapping can call these same functions without rewriting business logic.
