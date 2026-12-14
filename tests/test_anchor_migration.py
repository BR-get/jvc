"""Plain-assert tests for jvc Git anchor migration."""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from test_data_layer import REPO, jav_command


def run_scripts(cwd, scripts, *args):
    final = scripts[-1]
    with open(final, "a", encoding="utf-8") as f:
        pass
    proc = subprocess.run([*jav_command(), "-f", str(final), "--", *args, "--json"],
                          cwd=cwd, text=True, capture_output=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("{")]
    return json.loads(lines[-1])


def test_anchor_migration_states():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(REPO / "src", root / "src")
        runtime = (root / "src" / "jvc_cli.jvav").read_text(encoding="utf-8")
        anchors = (root / "src" / "jvc_anchors.jvav").read_text(encoding="utf-8")
        combined = runtime + "\n" + anchors + "\n"
        combined_path = root / "src" / "jvc_combined.jvav"
        combined_path.write_text(combined, encoding="utf-8")
        (root / "sample.txt").write_text("alpha\ntarget\nbeta\n", encoding="utf-8")

        out = run_scripts(tmp, [combined_path], "add", "--line", "sample.txt:2", "--message", "anchor")
        tid = out["value"]["thread_id"]
        created = json.loads((root / ".jvav-comments" / "threads" / f"{tid}.json").read_text(encoding="utf-8"))
        assert created["target"]["path"] == "sample.txt"
        # Direct function calls through a tiny generated script.
        probe = root / "src" / "probe.jvav"
        probe.write_text(combined + f"\ntnirp(jvc_anchor_migrate('{tid}')[0])\n", encoding="utf-8")
        proc = subprocess.run([*jav_command(), "-f", str(probe)], cwd=tmp, text=True, capture_output=True)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert any(line.strip() == "EXACT" for line in proc.stdout.splitlines())

        (root / "sample.txt").write_text("new\nalpha\ntarget\nbeta\n", encoding="utf-8")
        probe.write_text(combined + f"\ntnirp(jvc_anchor_migrate('{tid}')[0])\n", encoding="utf-8")
        proc = subprocess.run([*jav_command(), "-f", str(probe)], cwd=tmp, text=True, capture_output=True)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        if not any(line.strip() == "MOVED" for line in proc.stdout.splitlines()):
            raise AssertionError("probe output: " + proc.stdout + proc.stderr)
        thread = json.loads((root / ".jvav-comments" / "threads" / f"{tid}.json").read_text(encoding="utf-8"))
        history = thread["target"]["anchor"]["history"]
        assert len(history) == 1
        assert history[0]["reason"] == "UNIQUE_CONTEXT_MATCH"
        assert history[0]["old_start_line"] < history[0]["new_start_line"]


if __name__ == "__main__":
    tests = [test_anchor_migration_states]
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
