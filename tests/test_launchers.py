"""Plain-assert tests for JVC launchers."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def test_launchers_do_not_open_windows():
    cmd = (REPO / "bin" / "jvc.cmd").read_text(encoding="utf-8")
    sh = (REPO / "bin" / "jvc").read_text(encoding="utf-8")
    assert "start " not in cmd.lower()
    assert "start " not in sh.lower()
    assert "jvc_cli.jvav" in cmd
    assert "jvc_web.jvav" in cmd
    assert "jvc_cli.jvav" in sh
    assert "jvc_web.jvav" in sh
    assert "findstr" in cmd
    assert "grep -v" in sh
    assert "web-root" in cmd
    assert "web-root" in sh
    assert ":jvc_web_collect" in cmd
    assert "JVC_WEB_ARGS" in cmd


def test_launcher_defaults_do_not_require_clone_from_user():
    cmd = (REPO / "bin" / "jvc.cmd").read_text(encoding="utf-8")
    assert "JVC_SRC" in cmd


if __name__ == "__main__":
    tests = [test_launchers_do_not_open_windows, test_launcher_defaults_do_not_require_clone_from_user]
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
