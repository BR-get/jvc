"""Plain-assert tests for the JVC local WebUI."""

import json
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
JAV = Path(__import__("test_data_layer").JAV)


def test_webui_serves_api_and_page():
    proc = subprocess.Popen(
        [sys.executable, str(JAV), "-f", str(REPO / "src" / "jvc_web.jvav"),
         "--", "--host", "127.0.0.1", "--port", "0"],
        cwd=REPO, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    try:
        url = None
        deadline = time.time() + 15
        while time.time() < deadline and url is None:
            line = proc.stdout.readline()
            if not line:
                break
            if line.startswith("http://"):
                url = line.strip()
        assert url, "web server did not print URL"
        for path in ["/", "/api/threads", "/api/comments", "/api/pending"]:
            with urllib.request.urlopen(url + path.lstrip("/"), timeout=5) as r:
                assert r.status == 200
                body = r.read().decode("utf-8")
                if path.startswith("/api/"):
                    json.loads(body)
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
