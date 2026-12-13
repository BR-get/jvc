# Architecture

```text
.jvav-comments/
  config.json
  schema.json
  labels.json
  threads/<id>.json
  comments/<id>.json
  pending/<id>.json
  index.sqlite
```

JSON files are authoritative and tracked by Git. `index.sqlite` is derived and excluded from Git. `jvc sync` rebuilds the index from JSON and reports consistency issues.

Core layers:

- data layer: paths, JSON, atomic writes, IDs, timestamps
- business: Thread and Comment lifecycle
- Git: commit/blob anchors and migration scaffolding
- query: JSON query plus rebuildable SQLite index
- interface: CLI and Agent API, both returning structured JSON
