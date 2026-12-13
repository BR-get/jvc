# JVAV 27.7 Capability Audit for jvc

| jvc requirement | JVAV package | Status | Note |
|---|---|---|---|
| Repository path normalization and boundary check | `@jvav/path` | OK | join/normalize/relative/is_inside |
| Authoritative JSON reads/writes | `@jvav/jsonapi`, `@jvav/fs`, `@jvav/atomic` | OK | atomic_write available |
| UTF-8 and newline handling | `@jvav/text` | OK | normalize_newlines/join_lines |
| CLI argument parsing | `@jvav/cli` | ADAPTER | Basic parser; jvc CLI adapter needed |
| Git CLI helpers | `@jvav/git` | ADAPTER | Output parsing is minimal; use thin jvc adapter |
| SQLite index | `@jvav/sqlite` | ADAPTER | Query/transaction available; verify parameterized operations |
| SHA-256 | `@jvav/hash` | OK | text and file hashing |
| UUID | `@jvav/uuid` | OK | uuid4/uuid5 |
| ISO 8601 UTC | `@jvav/datetime` | OK | utc_now/parse_iso |
| File lock and atomic write | `@jvav/atomic` | OK | Windows and POSIX lock paths present |
| Regex | `@jvav/regex` | OK | match/search/findall/sub |
| Errors | `@jvav/errors` | OK | jvc error code mapping will wrap this |
| Logging | `@jvav/logging` | OK | JSON Lines |
| Testing helpers | `@jvav/testing` | OK | temp_dir/temp_git_repo |
| Platform helpers | `@jvav/platform` | OK | newlines/separator/windows detection |
| Programmatic API | `@jvav/programmatic` | OK | result_json |

No blocking GAP found for Phase 0. ADAPTER items are handled inside jvc and will produce JVAV issue notes if they reveal missing official API behavior.
