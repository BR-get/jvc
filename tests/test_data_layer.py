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
_CI_JAV = REPO.parent / "jvav" / "src" / "jvav.py"
_JAV_CMD = shutil.which("jvav") or shutil.which("jvav.exe")
_candidates = []
if os.environ.get("JVAV_PY"):
    _candidates.append(Path(os.environ["JVAV_PY"]))
if _JAV_CMD:
    _candidates.append(Path(_JAV_CMD))
_candidates.extend([_CI_JAV, Path("src/jvav.py"), Path("../jvav/src/jvav.py")])
JAV = next((p for p in _candidates if p.is_file()), None)
if JAV is None:
    raise RuntimeError("JVAV runtime not found; set JVAV_PY or install jvav")


def jav_command():
    """Return the argv prefix for a JVAV source file or a frozen executable."""
    if JAV.suffix.lower() == ".py":
        return [sys.executable, str(JAV)]
    return [str(JAV)]


def run_jav(cwd, script):
    proc = subprocess.run([*jav_command(), "-f", str(script)],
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
