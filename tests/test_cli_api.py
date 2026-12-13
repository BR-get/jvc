"""Plain-assert CLI/API smoke tests for jvc."""

import json
import os
import shutil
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


def run_cli(cwd, *args):
    proc = subprocess.run([sys.executable, str(JAV), "-f", str(REPO / "src" / "jvc_cli.jvav"), "--", *args],
                          cwd=cwd, text=True, capture_output=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    candidates = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("{")]
    parsed = None
    for line in candidates:
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError:
            continue
    assert parsed is not None, proc.stdout
    return parsed


def test_cli_init_and_list_json():
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(REPO / "src", Path(tmp) / "src")
        init = run_cli(tmp, "init")
        assert init["ok"] is True
        assert init["value"] == [] or init["value"].get("initialized") is True
        listed = run_cli(tmp, "list")
        assert listed["ok"] is True and listed["value"] == []


if __name__ == "__main__":
    tests = [test_cli_init_and_list_json]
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
