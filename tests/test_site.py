"""Plain-assert tests for the JVC documentation site experience."""

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def html_files():
    return [REPO / "index.html", *sorted((REPO / "docs").glob("*.html"))]


def local_targets(text):
    return re.findall(r'(?:href|src)="([^"#][^"]*)"', text)


def test_site_shell_and_assets_exist():
    assert (REPO / "index.html").is_file()
    assert (REPO / ".nojekyll").exists()
    css = REPO / "docs" / "_assets" / "docs-v4.css"
    assert css.is_file() and css.stat().st_size > 0


def test_all_local_html_links_exist():
    broken = []
    for page in html_files():
        text = page.read_text(encoding="utf-8")
        for target in local_targets(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path = (page.parent / target).resolve()
            if not path.exists():
                broken.append(f"{page.relative_to(REPO)} -> {target}")
    assert not broken, "broken links: " + "; ".join(broken)


def test_pages_use_unified_style():
    for page in html_files():
        text = page.read_text(encoding="utf-8")
        assert "doc-nav-shell" in text, page
        assert "doc-card" in text, page
        assert "_assets/docs-v4.css" in text or "docs/_assets/docs-v4.css" in text, page


def test_homepage_is_install_first():
    text = (REPO / "index.html").read_text(encoding="utf-8")
    assert "irm https://jvc.jvav-with-u.top/install.ps1 | iex" in text
    assert "jvc-site-v4-light-20261214" in text
    assert "clone https://github.com/BR-get/jvc.git" not in text


if __name__ == "__main__":
    tests = [
        test_site_shell_and_assets_exist,
        test_all_local_html_links_exist,
        test_pages_use_unified_style,
        test_homepage_is_install_first,
    ]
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
