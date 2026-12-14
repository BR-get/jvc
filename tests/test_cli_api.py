"""Plain-assert CLI/API smoke tests for jvc."""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from test_data_layer import REPO, jav_command


def run_jav_script(cwd, script, *args):
    proc = subprocess.run([*jav_command(), "-f", str(script), "--", *args, "--json"],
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


def test_cli_help_and_unknown_command():
    with tempfile.TemporaryDirectory() as tmp:
        cli = REPO / "src" / "jvc_cli.jvav"
        help_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "--help"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert help_proc.returncode == 0, help_proc.stderr
        assert "用法: jvc" in help_proc.stdout
        assert not (Path(tmp) / ".jvav-comments").exists(), "help must not initialize data"

        version_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "--version"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert version_proc.returncode == 0, version_proc.stderr
        assert "jvc 27.9" in version_proc.stdout

        bad_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "not-a-command"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert "unknown command: not-a-command" in bad_proc.stdout
        assert "JVC_EXIT_CODE=2" in bad_proc.stdout
        assert not (Path(tmp) / ".jvav-comments").exists(), "unknown command must not initialize data"

        init_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "init"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert init_proc.returncode == 0, init_proc.stderr
        assert "Initialized .jvav-comments/" in init_proc.stdout
        status_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "status"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert status_proc.returncode == 0, status_proc.stderr
        assert "Threads:" in status_proc.stdout
        doctor_proc = subprocess.run(
            [*jav_command(), "-f", str(cli), "--", "doctor"],
            cwd=tmp, text=True, capture_output=True,
        )
        assert doctor_proc.returncode == 0, doctor_proc.stderr
        assert "healthy" in doctor_proc.stdout


if __name__ == "__main__":
    tests = [test_cli_full_lifecycle, test_agent_api_entrypoints_exist,
             test_cli_help_and_unknown_command]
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
