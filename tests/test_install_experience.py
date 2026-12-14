"""Plain-assert tests for clean-user JVC install experience."""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INSTALLER = REPO / "install.ps1"


def test_installer_exists_and_is_install_first():
    assert INSTALLER.is_file(), "install.ps1 is missing"
    text = INSTALLER.read_text(encoding="utf-8")
    assert "install.ps1" in text
    lowered = text.lower()
    assert "clone" not in lowered or "without requiring the user to clone" in lowered
    assert "Get-Command jvav" in text
    assert "jvc_web_collect" in text
    assert "IsNullOrWhiteSpace" in text


def test_clean_install_into_temp_home():
    # install.ps1 is a Windows PowerShell installer. Other platforms verify the
    # installer contract in the first test and run the CLI/WebUI suite normally.
    if os.name != "nt" or not INSTALLER.is_file():
        return
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "home"
        home.mkdir()
        env = os.environ.copy()
        env["JVC_HOME"] = str(home)
        env["JVC_SRC"] = str(REPO)
        proc = subprocess.run([
            "pwsh", "-NoProfile", "-ExecutionPolicy", "Bypass",
            "-File", str(INSTALLER), "-InstallDir", str(home / "bin"),
            "-LocalSource", str(REPO), "-NoPath",
        ], text=True, capture_output=True, env=env)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert (home / "bin" / "jvc.cmd").is_file() or (home / "bin" / "jvc").is_file()


if __name__ == "__main__":
    tests = [test_installer_exists_and_is_install_first, test_clean_install_into_temp_home]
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
