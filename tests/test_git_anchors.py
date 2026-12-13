"""Plain-assert tests for jvc Git anchors."""

import shutil, tempfile
from pathlib import Path

from test_data_layer import REPO, run_jav
from test_core import _bootstrap, _call


def test_git_anchor_commit_and_status():
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        shutil.copytree(REPO / "src", tmp_path / "src")
        # Make a real git repo with one commit.
        run_git = lambda *args: __import__("subprocess").run(["git", *args], cwd=tmp, check=True, capture_output=True)
        run_git("init", "-q")
        run_git("config", "user.email", "jvc@test.local")
        run_git("config", "user.name", "JVCTest")
        (tmp_path / "README.md").write_text("# test\n", encoding="utf-8")
        run_git("add", "README.md")
        run_git("commit", "-q", "-m", "init")
        _bootstrap(tmp)
        git_helper = (tmp_path / "src" / "jvc_git.jvav").read_text(encoding="utf-8")
        out = _call(tmp, git_helper + '''
tnirp(jvc_anchor_for_file("README.md", 1, 1, "# test")["anchor"]["commit"])
''')
        lines = [line.strip() for line in out.splitlines() if len(line.strip()) == 40]
        assert lines, out
        assert all(all(c in "0123456789abcdef" for c in line) for line in lines)


if __name__ == "__main__":
    tests = [test_git_anchor_commit_and_status]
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
