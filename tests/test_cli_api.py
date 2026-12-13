"""Plain-assert CLI/API smoke tests for jvc."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from test_data_layer import REPO, JAV


def run_jav_script(cwd, script, *args):
    proc = subprocess.run([sys.executable, str(JAV), "-f", str(script), "--", *args],
                          cwd=cwd, text=True, capture_output=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = [l.strip() for l in proc.stdout.splitlines() if l.strip().startswith("{")]
    parsed = None
    for line in lines:
        try:
            parsed = json.loads(line)
        except json.JSONDecodeError:
            continue
    assert parsed is not None, proc.stdout
    return parsed


def run_cli(cwd, *args):
    return run_jav_script(cwd, REPO / "src" / "jvc_cli.jvav", *args)


def test_cli_full_lifecycle():
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(REPO / "src", Path(tmp) / "src")
        assert run_cli(tmp, "init")["value"]["initialized"] is True
        added = run_cli(tmp, "add", "--message", "hello", "--author", "tester")
        cid = added["value"]["comment_id"]
        assert run_cli(tmp, "show", cid)["ok"] is True
        assert run_cli(tmp, "reply", cid, "--message", "reply")["ok"] is True
        assert run_cli(tmp, "edit", cid, "--message", "edited")["value"]["updated"] is True
        assert run_cli(tmp, "resolve", cid)["value"]["resolved"] is True
        assert run_cli(tmp, "reopen", cid)["value"]["reopened"] is True
        assert run_cli(tmp, "search", "--query", "edit")["ok"] is True
        assert run_cli(tmp, "delete", cid)["value"]["deleted"] is True
        assert run_cli(tmp, "restore", cid)["value"]["restored"] is True
        assert run_cli(tmp, "export")["ok"] is True
        assert run_cli(tmp, "status")["value"]["threads"] >= 1
        assert run_cli(tmp, "sync")["ok"] is True


def test_agent_api_entrypoints_exist():
    text = (REPO / "src" / "jvc_api.jvav").read_text(encoding="utf-8")
    for name in [
        "api_get_repository_comments", "api_get_directory_comments",
        "api_get_file_comments", "api_get_line_comments", "api_get_thread",
        "api_create_comment", "api_reply_comment", "api_edit_comment",
        "api_delete_comment", "api_restore_comment", "api_resolve_comment",
        "api_reopen_comment", "api_search_comments", "api_sync_comments",
    ]:
        assert f"def {name}" in text, name


if __name__ == "__main__":
    tests = [test_cli_full_lifecycle, test_agent_api_entrypoints_exist]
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
