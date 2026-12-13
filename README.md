# JVAV Comments (jvc)

Local-first, repository-scoped structured comments for Git repositories.

`jvc` stores authoritative comment data as human-readable JSON inside `.jvav-comments/`. SQLite is only a rebuildable query index. The project is implemented primarily in JVAV using official `@jvav/<domain>` packages.

## Status

Phase 0–5 implementation in progress.

## Design baseline

- Git coexistence, no central server.
- JSON is authoritative; SQLite is derived.
- Repository, directory, file, line, and range comments.
- Thread and Comment status are independent.
- Flat replies through `reply_to`.
- Soft delete through `deleted_at`.
- Git anchors retain original commit/blob and support explicit pending migration.
- Structured CLI and Agent API with machine-readable output.

## License

Apache-2.0. See `LICENSE`.
