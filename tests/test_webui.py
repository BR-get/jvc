"""Plain-assert tests for the JVC local WebUI."""

import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
JAV = Path(__import__("test_data_layer").JAV)


def test_webui_serves_api_and_page():
    with tempfile.TemporaryDirectory() as tmp:
        out_path = Path(tmp) / "web.out"
        err_path = Path(tmp) / "web.err"
        with out_path.open("wb") as out, err_path.open("wb") as err:
            proc = subprocess.Popen(
                [sys.executable, str(JAV), "-f", str(REPO / "src" / "jvc_web.jvav"),
                 "--", "--host", "127.0.0.1", "--port", "0"],
                cwd=REPO, stdout=out, stderr=err,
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
            for path in ["/", "/api/threads", "/api/comments", "/api/pending", "/favicon.ico", "/not-a-page"]:
                req = urllib.request.Request(url + path.lstrip("/"), method="GET")
                with urllib.request.urlopen(req, timeout=5) as r:
                    body = r.read().decode("utf-8")
                    if path == "/favicon.ico":
                        assert r.status in (200, 204)
                    else:
                        assert r.status == 200
                    if path.startswith("/api/") or path == "/not-a-page":
                        data = json.loads(body) if body else {}
                        if path == "/not-a-page":
                            assert data.get("ok") is True
                            assert "not found" not in data
            html = urllib.request.urlopen(url, timeout=5).read().decode("utf-8")
            assert "JVC WebUI" in html and "api/search" in html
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
