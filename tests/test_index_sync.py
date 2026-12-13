"""Plain-assert tests for jvc SQLite rebuild and consistency checks."""

import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from test_data_layer import REPO, JAV


def run_cli(cwd, *args):
    proc = subprocess.run([sys.executable, str(JAV), "-f", str(REPO / "src" / "jvc_cli.jvav"), "--", *args],
                          cwd=cwd, text=True, capture_output=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("{")]
    return json.loads(lines[-1])


def test_init_populates_index_and_sync_detects_orphans():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(REPO / "src", root / "src")
        assert run_cli(tmp, "init")["ok"]

        comments_dir = root / ".jvav-comments" / "comments"
        comments_dir.mkdir(parents=True, exist_ok=True)
        bad = {
            "id": "comment-bad", "thread_id": "missing-thread", "reply_to": None,
            "author": {"id": "a", "name": "A"}, "content": "bad", "status": "open",
            "labels": [], "created_at": "2026-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z", "deleted_at": None,
        }
        (comments_dir / "bad.json").write_text(json.dumps(bad), encoding="utf-8")

        result = run_cli(tmp, "sync")
        assert result["ok"] is False
        assert "MISSING_THREAD" in [item[0] for item in result["value"]]

        db = root / ".jvav-comments" / "index.sqlite"
        con = sqlite3.connect(db)
        rows = con.execute("select id from comments").fetchall()
        con.close()
        assert ("comment-bad",) in rows


if __name__ == "__main__":
    tests = [test_init_populates_index_and_sync_detects_orphans]
    passed = 0
    for t in tests:
        try:
            t()
            print(f"  PASS  {t.__name__}")
            passed += 1
        except Exception as exc:
            print(f"  FAIL  {t.__name__}: {exc}")
    print(f"\n{passed}/{len(tests)} passed")
    raise SystemExit(0 if passed == len(tests) else 1)
