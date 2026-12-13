# Storage Format

Authority: UTF-8 JSON files under `.jvav-comments/`.

Thread fields: `id`, `target`, `status`, `created_at`, `updated_at`, `deleted_at`.

Comment fields: `id`, `thread_id`, `reply_to`, `author`, `content`, `status`, `labels`, `created_at`, `updated_at`, `deleted_at`.

Deletion uses `deleted_at`; files are not removed by delete commands. Thread deletion cascades soft deletion to its comments. Thread and Comment `status` are independent: `open` or `resolved`.

Targets: `repository`, `directory`, `file`, `line`, `range`. Line and range targets include an anchor with commit, blob, path, line bounds, selected text, and context.
