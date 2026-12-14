"""Plain-assert tests for the JVC local WebUI."""

import json
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

from test_data_layer import jav_command

REPO = Path(__file__).resolve().parent.parent


def post_json(url, payload):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def test_webui_serves_api_and_page():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        root = Path(tmp) / "repo"
        root.mkdir()
        (root / "src" / "deep").mkdir(parents=True)
        (root / "src" / "deep" / "nested.jvav").write_text('tnirp("nested")\n', encoding="utf-8")
        (root / "sample.jvav").write_text('tnirp("hello")\ntnirp("world")\n', encoding="utf-8")
        (root / "sample.js").write_text('const answer = 42;\n', encoding="utf-8")
        (root / "sample.py").write_text('print("hello")\n', encoding="utf-8")
        (root / "notes.txt").write_text("plain text\n", encoding="utf-8")
        (root / ".git").mkdir()
        (root / ".git" / "secret").write_text("hidden\n", encoding="utf-8")
        out_path = Path(tmp) / "web.out"
        err_path = Path(tmp) / "web.err"
        with out_path.open("wb") as out, err_path.open("wb") as err:
            proc = subprocess.Popen(
                [*jav_command(), "-f", str(REPO / "src" / "jvc_web.jvav"),
                 "--", "--host", "127.0.0.1", "--port", "0",
                 "--web-root", str(REPO / "web")],
                cwd=root, stdout=out, stderr=err,
            )
        try:
            url = None
            deadline = time.time() + 20
            while time.time() < deadline and url is None:
                text = out_path.read_text(encoding="utf-8", errors="replace")
                for line in text.splitlines():
                    if line.startswith("http://127.0.0.1:"):
                        url = line.strip()
                        break
                if url is None and proc.poll() is not None:
                    break
                time.sleep(0.25)
            assert url, "web server did not print URL: " + out_path.read_text(encoding="utf-8", errors="replace")
            base = url.rstrip("/") + "/"

            with urllib.request.urlopen(base, timeout=5) as response:
                html = response.read().decode("utf-8")
            assert "JVC WebUI" in html
            assert "评论选中行" in html
            assert "CodeMirror" in html
            assert "inline-composer" in html
            assert "自动保存" in html
            assert "MODE_BY_LANGUAGE" in html
            assert "api/thread" in html
            assert "file-tree" in html

            for path in ["/api/threads", "/api/comments", "/api/pending", "/favicon.ico"]:
                with urllib.request.urlopen(base + path.lstrip("/"), timeout=5) as response:
                    assert response.status in (200, 204)
                    if path.startswith("/api/"):
                        json.loads(response.read().decode("utf-8"))

            for asset in [
                "vendor/codemirror/lib/codemirror.js",
                "vendor/codemirror/lib/codemirror.css",
                "vendor/codemirror/mode/jvav/jvav.js",
                "vendor/codemirror/mode/javascript/javascript.js",
                "vendor/codemirror/mode/python/python.js",
                "vendor/codemirror/mode/clike/clike.js",
                "vendor/codemirror/mode/htmlmixed/htmlmixed.js",
            ]:
                with urllib.request.urlopen(base + asset, timeout=5) as response:
                    assert response.status == 200
                    assert response.read()

            with urllib.request.urlopen(base + "api/files", timeout=5) as response:
                files = json.loads(response.read().decode("utf-8"))
            names = {item["name"] for item in files["value"]}
            assert "sample.jvav" in names
            assert "notes.txt" in names
            assert "src" in names
            assert ".git" not in names

            with urllib.request.urlopen(base + "api/files?path=src", timeout=5) as response:
                src_items = json.loads(response.read().decode("utf-8"))["value"]
            assert any(item["name"] == "deep" and item["type"] == "directory" for item in src_items)
            with urllib.request.urlopen(base + "api/files?path=src/deep", timeout=5) as response:
                deep_items = json.loads(response.read().decode("utf-8"))["value"]
            assert any(item["name"] == "nested.jvav" and item["type"] == "file" for item in deep_items)

            with urllib.request.urlopen(base + "api/file?path=sample.jvav", timeout=5) as response:
                file_data = json.loads(response.read().decode("utf-8"))["value"]
            assert file_data["language"] == "jvav"
            assert "hello" in file_data["content"]
            assert file_data["lines"] == 3
            with urllib.request.urlopen(base + "api/file?path=sample.js", timeout=5) as response:
                js_data = json.loads(response.read().decode("utf-8"))["value"]
            assert js_data["language"] == "javascript"
            with urllib.request.urlopen(base + "api/file?path=sample.py", timeout=5) as response:
                py_data = json.loads(response.read().decode("utf-8"))["value"]
            assert py_data["language"] == "python"

            try:
                urllib.request.urlopen(base + "api/file?path=../secret", timeout=5)
                raise AssertionError("path traversal should fail")
            except urllib.error.HTTPError as exc:
                assert exc.code == 404

            try:
                urllib.request.urlopen(base + "not-a-page", timeout=5)
                raise AssertionError("unknown route should return 404")
            except urllib.error.HTTPError as exc:
                assert exc.code == 404
                data = json.loads(exc.read().decode("utf-8"))
                assert data.get("ok") is False

            status, created = post_json(base + "api/thread", {
                "target_type": "repository",
                "path": "",
                "author": "tester",
                "content": "first comment",
            })
            assert status == 201, created
            assert created.get("ok") is True
            thread_id = created["value"]["thread_id"]
            comment_id = created["value"]["comment_id"]

            with urllib.request.urlopen(base + "api/threads", timeout=5) as response:
                threads = json.loads(response.read().decode("utf-8"))
            assert any(t["id"] == thread_id for t in threads)
            with urllib.request.urlopen(base + "api/comments", timeout=5) as response:
                comments = json.loads(response.read().decode("utf-8"))
            assert any(c["id"] == comment_id for c in comments)

            status, second = post_json(base + "api/comment", {
                "thread_id": thread_id,
                "reply_to": comment_id,
                "author": "tester",
                "content": "second comment",
            })
            assert status == 201, second
            assert second.get("id")
            assert second.get("reply_to") == comment_id
            status, resolved = post_json(base + f"api/comment/{second['id']}/resolve", {})
            assert status == 200, resolved
            assert resolved["value"]["status"] == "resolved"
            status, reopened = post_json(base + f"api/comment/{second['id']}/reopen", {})
            assert status == 200, reopened
            assert reopened["value"]["status"] == "open"

            with urllib.request.urlopen(
                urllib.request.Request(
                    base + f"api/comment/{second['id']}",
                    method="DELETE",
                ),
                timeout=5,
            ) as response:
                assert response.status == 200
            with urllib.request.urlopen(base + f"api/comments?thread_id={thread_id}", timeout=5) as response:
                visible = json.loads(response.read().decode("utf-8"))
            assert all(item["id"] != second["id"] for item in visible)
            with urllib.request.urlopen(
                base + f"api/comments?thread_id={thread_id}&include_deleted=true",
                timeout=5,
            ) as response:
                everything = json.loads(response.read().decode("utf-8"))
            assert any(item["id"] == second["id"] for item in everything)

            status, thread_resolved = post_json(base + f"api/thread/{thread_id}/resolve", {})
            assert status == 200, thread_resolved
            assert thread_resolved["value"]["status"] == "resolved"
            with urllib.request.urlopen(base + "api/threads", timeout=5) as response:
                thread_list = json.loads(response.read().decode("utf-8"))
            assert next(item for item in thread_list if item["id"] == thread_id)["status"] == "resolved"
            status, thread_reopened = post_json(base + f"api/thread/{thread_id}/reopen", {})
            assert status == 200, thread_reopened
            assert thread_reopened["value"]["status"] == "open"

            status, missing = post_json(base + "api/comment", {
                "thread_id": "thread-missing",
                "content": "nope",
            })
            assert status == 404
            assert missing.get("ok") is False

            status, invalid = post_json(base + "api/thread", {
                "target_type": "file",
                "content": "missing path",
            })
            assert status == 400
            assert invalid.get("ok") is False

            status, line_thread = post_json(base + "api/thread", {
                "target_type": "line",
                "path": "sample.jvav",
                "start_line": 1,
                "end_line": 2,
                "author": "tester",
                "content": "line anchor",
            })
            assert status == 201, line_thread
            line_thread_id = line_thread["value"]["thread_id"]
            line_data = json.loads((root / ".jvav-comments" / "threads" / f"{line_thread_id}.json").read_text(encoding="utf-8"))
            assert line_data["target"]["anchor"]["status"] == "EXACT"
            assert line_data["target"]["anchor"]["blob_algo"] == "sha256"
            assert "hello" in line_data["target"]["anchor"]["selected_text"]
            assert line_data["target"]["anchor"]["history"] == []
            pending_path = root / ".jvav-comments" / "pending" / "pending-test.json"
            pending_path.write_text(json.dumps({
                "id": "pending-test",
                "thread_id": line_thread_id,
                "kind": "anchor",
                "candidates": [[2, 2, 0]],
                "created_at": "2026-01-01T00:00:00Z",
                "status": "PENDING",
            }), encoding="utf-8")
            status, confirmed = post_json(base + "api/anchors/confirm", {
                "pending_id": "pending-test",
                "index": 0,
            })
            assert status == 200, confirmed
            assert confirmed.get("value", {}).get("confirmed") is True
            thread_data = json.loads((root / ".jvav-comments" / "threads" / f"{line_thread_id}.json").read_text(encoding="utf-8"))
            anchor = thread_data["target"]["anchor"]
            assert anchor["status"] == "MOVED"
            assert anchor["start_line"] == 2
            assert "world" in anchor["selected_text"]
            assert anchor["context_before"]
            assert anchor["blob"]
            assert anchor["blob_algo"] == "sha256"
            assert anchor["history"] and anchor["history"][0]["reason"] == "MANUAL_CONFIRM"

            status, missing_anchor = post_json(base + "api/anchors/confirm", {
                "pending_id": "pending-missing",
                "index": 0,
            })
            assert status == 404
            assert missing_anchor.get("ok") is False
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    tests = [test_webui_serves_api_and_page]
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
