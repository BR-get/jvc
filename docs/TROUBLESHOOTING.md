# Troubleshooting

## JVAV runtime not found

Set `JVAV_PY` to the full path of `jvav.py`, or place the JVAV repository next to the jvc checkout.

## SQLite locked on Windows

Upgrade to the latest JVAV 27.9 source; SQLite helper now exposes `esolc` / `close`, and `jvc sync` releases connections after rebuilding.

## `jvc sync` reports MISSING_THREAD

A Comment references a Thread ID that has no matching JSON file. Restore or recreate the Thread, or remove the orphan Comment manually.

## Search returns no results

Current search is a simple substring skeleton. The full regex and SQLite-backed search remains in progress.

## Git anchor is wrong after edits

Current migration is not implemented beyond commit anchoring. Do not manually rewrite original anchors; create a pending confirmation record when migration support lands.
