# CLI Reference

`jvc <command> [options]`

Run `jvc --help` for the command list, `jvc --version` for the CLI version, and `jvc <command> --help` for command-specific usage. Unknown commands print an error and exit with code 2. Commands print human-readable text by default; add `--json` for the machine-readable envelope.

| Command | Status | Notes |
|---|---|---|
| init | available | Initializes `.jvav-comments/` and index |
| status | available | Counts threads/comments and reports index presence |
| list | available | Lists non-deleted comments as JSON |
| show | available | Shows a Thread or Comment |
| add | available | Creates a target Thread and initial Comment |
| reply | available | Flat reply via `reply_to` |
| edit | available | Edits Comment content |
| delete | available | Soft delete; use `--thread` for Thread |
| restore | available | Restores soft-deleted entity |
| resolve | available | Sets status to resolved |
| reopen | available | Sets status to open |
| search | available | Text search skeleton |
| sync | available | Rebuilds index and runs consistency checks |
| doctor | available | Checks config, SQLite index, and comment consistency |
| export | available | Exports all authority data as JSON |

Target options for `add`: `--repo`, `--directory`, `--file`, `--line`, `--range`. Use `--author` for identity override and `--message` for content.
