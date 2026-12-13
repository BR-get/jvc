"""Plain-assert tests for jvc data layer."""

import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
_LOCAL_JAV = Path(r"D:\Doc\jvav\src\jvav.py")
_CI_JAV = REPO.parent / "jvav" / "src" / "jvav.py"
JAV = Path(os.environ.get("JVAV_PY", str(_CI_JAV if _CI_JAV.is_file() else _LOCAL_JAV)))
if not JAV.is_file():
    raise RuntimeError(f"JVAV runtime not found: {JAV}; set JVAV_PY")


def run_jav(cwd, script):
    proc = subprocess.run([sys.executable, str(JAV), "-f", str(script)],
                          cwd=cwd, text=True, capture_output=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout


def test_init_creates_authoritative_files():
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(REPO / "src", Path(tmp) / "src")
        out = run_jav(tmp, Path(tmp) / "src" / "jvc_boot.jvav")
        assert "Loaded plugin: sqlite" in out
        root = Path(tmp) / ".jvav-comments"
        for rel in ["config.json", "schema.json", "labels.json", ".gitignore"]:
            assert (root / rel).is_file(), rel
        cfg = json.loads((root / "config.json").read_text(encoding="utf-8"))
        assert cfg["schema_version"] == 1
        assert "index.sqlite" in (root / ".gitignore").read_text(encoding="utf-8")


def test_sqlite_index_is_rebuildable():
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(REPO / "src", Path(tmp) / "src")
        run_jav(tmp, Path(tmp) / "src" / "jvc_boot.jvav")
        db = Path(tmp) / ".jvav-comments" / "index.sqlite"
        assert db.is_file()
        con = sqlite3.connect(db)
        tables = {r[0] for r in con.execute("select name from sqlite_master where type='table'")}
        con.close()
        assert {"threads", "comments"} <= tables


if __name__ == "__main__":
    tests = [test_init_creates_authoritative_files, test_sqlite_index_is_rebuildable]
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
