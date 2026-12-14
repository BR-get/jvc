"""Plain-assert tests for jvc core business logic."""

import json
from pathlib import Path

from test_data_layer import REPO, JAV, run_jav


def _bootstrap(tmp):
    boot = Path(tmp) / "src" / "jvc_boot.jvav"
    txt = boot.read_text(encoding="utf-8")
    txt = txt.replace("tnirp(jvc_init())", "")
    txt = txt.replace("tnirp(jvc_index_rebuild())", "")
    txt = txt.replace("tnirp(jvc_index_path())", "")
    boot.write_text(txt, encoding="utf-8")


def _call(tmp, calls):
    boot = Path(tmp) / "src" / "jvc_boot.jvav"
    original = boot.read_text(encoding="utf-8")
    boot.write_text(original + "\n" + calls + "\n", encoding="utf-8")
    out = run_jav(tmp, boot)
    boot.write_text(original, encoding="utf-8")
    return out


def test_thread_comment_reply_soft_delete_and_resolve():
    import shutil, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(REPO / "src", Path(tmp) / "src")
        _bootstrap(tmp)
        out = _call(tmp, '''
tid = jvc_create_thread("file", "src/app.py", 0, 0, "")
cid = jvc_create_comment(tid, "first", "agent", "Agent", ["BUG"])
rid = jvc_reply(cid, "reply", "", "")
jvc_set_resolved("comment", cid, True)
jvc_soft_delete("thread", tid)
tnirp("AUTHOR=" + jvc_author("", "Custom Author")[1])
tnirp(tid)
tnirp(cid)
tnirp(rid)
jvc_restore("thread", tid)
''')
        assert "AUTHOR=Custom Author" in out
        lines = [line.strip() for line in out.splitlines() if line.startswith(("thread-", "comment-"))]
        assert len(lines) == 3
        tid, cid, rid = lines
        root = Path(tmp) / ".jvav-comments"
        thread = json.loads((root / "threads" / (tid + ".json")).read_text(encoding="utf-8"))
        comment = json.loads((root / "comments" / (cid + ".json")).read_text(encoding="utf-8"))
        reply = json.loads((root / "comments" / (rid + ".json")).read_text(encoding="utf-8"))
        assert thread["deleted_at"] is None
        assert comment["thread_id"] == tid and comment["status"] == "resolved"
        assert comment["deleted_at"] is not None
        assert reply["reply_to"] == cid and reply["thread_id"] == tid
        assert reply["deleted_at"] is not None


if __name__ == "__main__":
    tests = [test_thread_comment_reply_soft_delete_and_resolve]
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
