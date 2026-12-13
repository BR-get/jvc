# Git Anchors

Line and range comments save commit and blob identity plus selected text and context. Current implementation creates commit-linked line/range anchors and stores `status: EXACT`.

Planned migration states:

- `EXACT`: original location remains valid
- `MOVED`: reliable new location found
- `AMBIGUOUS`: multiple candidates; requires human confirmation
- `ORPHANED`: original content cannot be found
- `PENDING`: migration awaits explicit confirmation

Original anchors must be preserved. Uncertain migrations must be written to `.jvav-comments/pending/` and never auto-applied.
