#!/usr/bin/env python3
# You may not change this file without first getting Jack or Aansh's approval.
"""Structural invariant floor for Silicon Valley Journal.

Enforces site-wide laws (single shell, Times New Roman 6-step type scale,
strict 4px spacing grid, code-native SVG visuals only, minimal post contract,
banned punctuation/chrome, and single-TCP-packet byte budgets).
"""

from __future__ import annotations

import gzip
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RASTER_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".bmp", ".ico"}
LEGACY_POST_KEYS = {
    "featured",
    "reading_time",
    "dek",
    "short_dek",
    "review_status",
    "illustration",
    "category",
    "format",
}
ALLOWED_FONT_VALUES = {
    "var(--t-sm)",
    "var(--t-body)",
    "var(--t-h3)",
    "var(--t-h2)",
    "var(--t-h1)",
    "var(--t-name)",
    "inherit",
    "14px/20px var(--mono)",
}
BANNED_CSS_TOKENS = (
    "@import",
    "fonts.googleapis",
    "Newsreader",
    "Georgia",
    "DM Sans",
    "Inter",
    "Arial",
    "Helvetica",
    "-apple-system",
    "clamp(",
)
SKIP_DIRS = {".git", "_site", ".jekyll-cache", ".bundle", "vendor", "node_modules"}


def parse_front_matter(text: str) -> tuple[dict[str, str] | None, str]:
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.DOTALL)
    if not m:
        return None, text
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        km = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if km:
            fm[km.group(1)] = km.group(2).strip().strip('"').strip("'")
    return fm, m.group(2)


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)


def check_shell_and_pages(errors: list[str]) -> None:
    default_layout = ROOT / "_layouts/default.html"
    article_layout = ROOT / "_layouts/article.html"
    if not default_layout.exists():
        errors.append("Law 1: missing _layouts/default.html")
        return

    default_text = default_layout.read_text(encoding="utf-8")
    if "<style>{% include style.css %}</style>" not in default_text:
        errors.append("Law 1: _layouts/default.html must inline <style>{% include style.css %}</style>")
    if "<script>{% include search.js %}</script>" not in default_text:
        errors.append("Law 1: _layouts/default.html must inline <script>{% include search.js %}</script>")
    if re.search(r'<link[^>]+rel=["\'](?:stylesheet|preconnect|preload)["\']', default_text, re.I):
        errors.append("Law 1: _layouts/default.html must not link external stylesheets or font preconnects")
    if re.search(r"<script[^>]+src=", default_text, re.I):
        errors.append("Law 1: _layouts/default.html must not load external script files")

    if article_layout.exists():
        fm, _ = parse_front_matter(article_layout.read_text(encoding="utf-8"))
        if not fm or fm.get("layout") != "default":
            errors.append("Law 1: _layouts/article.html must declare layout: default")

    for page in sorted(ROOT.glob("*.html")):
        text = page.read_text(encoding="utf-8")
        fm, _ = parse_front_matter(text)
        if not fm or fm.get("layout") not in {"default", "article"}:
            errors.append(f"Law 1: {page.name} must declare layout: default (or article)")

    html_and_posts = list(ROOT.glob("*.html")) + list((ROOT / "_layouts").glob("*.html")) + list((ROOT / "_posts").glob("*.md"))
    for path in sorted(html_and_posts):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if re.search(r'\bstyle\s*=\s*["\']', text, re.I):
            errors.append(f"Law 1: inline style= attribute forbidden in {rel}")
        style_tags = re.findall(r"<style\b", text, re.I)
        allowed = 1 if path == default_layout else 0
        if len(style_tags) > allowed:
            errors.append(f"Law 1: unexpected <style> tag in {rel}")


def check_css_invariants(errors: list[str]) -> None:
    css_path = ROOT / "_includes/style.css"
    if not css_path.exists():
        errors.append("Law 2/3: missing _includes/style.css")
        return

    raw = css_path.read_text(encoding="utf-8")
    css = strip_css_comments(raw)

    if "--serif: 'Times New Roman', Times, serif;" not in css:
        errors.append("Law 2: _includes/style.css must lock --serif to 'Times New Roman', Times, serif")

    for token in BANNED_CSS_TOKENS:
        if token in css:
            errors.append(f"Law 2: forbidden CSS font/scaling token {token!r} in _includes/style.css")

    expected_type = {
        "--t-sm": "14px/20px var(--serif)",
        "--t-body": "18px/28px var(--serif)",
        "--t-h3": "700 20px/28px var(--serif)",
        "--t-h2": "700 24px/32px var(--serif)",
        "--t-h1": "700 36px/44px var(--serif)",
        "--t-name": "400 56px/64px var(--serif)",
    }
    for var, val in expected_type.items():
        if f"{var}: {val};" not in css:
            errors.append(f"Law 2: _includes/style.css must define {var}: {val};")

    if re.search(r"\bfont-size\s*:", css):
        errors.append("Law 2: direct font-size declarations forbidden; use the --t-* tokens")

    # Strip :root block before checking rule declarations
    non_root = re.sub(r":root\s*\{[^}]*\}", "", css, flags=re.DOTALL)

    for m in re.finditer(r"(?<![a-z-])font\s*:\s*([^;{}]+);", non_root):
        val = m.group(1).strip()
        if val not in ALLOWED_FONT_VALUES:
            errors.append(f"Law 2: off-scale font declaration '{val}' in _includes/style.css")

    spacing_prop = re.compile(
        r"(?<![a-z-])(margin(?:-[a-z-]+)?|padding(?:-[a-z-]+)?|(?:row-|column-)?gap|line-height)\s*:\s*([^;{}]+);"
    )
    for m in spacing_prop.finditer(non_root):
        prop, val = m.group(1), m.group(2).strip()
        if re.search(r"\d+(?:\.\d+)?(?:vw|vh|vmin|vmax)\b", val):
            errors.append(f"Law 3: viewport-unit spacing forbidden in '{prop}: {val}'")
        for px in re.finditer(r"(-?\d+(?:\.\d+)?)px\b", val):
            num = float(px.group(1))
            if not num.is_integer() or int(num) % 4 != 0:
                errors.append(f"Law 3: non-4px spacing '{px.group(0)}' in '{prop}: {val}'")

    if not re.search(r"\.post-item\s*\{[^}]*content-visibility\s*:\s*auto", css, re.DOTALL):
        errors.append("Law 3: .post-item must set content-visibility: auto for archive scaling")


def check_visuals(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in RASTER_EXTS:
            errors.append(f"Law 4: raster image forbidden: {path.relative_to(ROOT)}")

    img_dir = ROOT / "assets/images"
    if not img_dir.exists():
        return
    for svg in sorted(img_dir.glob("*.svg")):
        rel = svg.relative_to(ROOT)
        size = svg.stat().st_size
        text = svg.read_text(encoding="utf-8")
        try:
            tree = ET.fromstring(text)
        except ET.ParseError as exc:
            errors.append(f"Law 4: invalid SVG XML in {rel}: {exc}")
            continue

        for elem in tree.iter():
            tag = elem.tag.split("}")[-1].lower()
            if tag == "image":
                errors.append(f"Law 4: embedded raster <image> forbidden in {rel}")
            ff = elem.attrib.get("font-family")
            if ff and "Times New Roman" not in ff:
                errors.append(f"Law 4: SVG font-family must use Times New Roman in {rel} (got {ff!r})")

        if svg.name != "favicon.svg":
            if tree.attrib.get("viewBox") != "0 0 640 400":
                errors.append(f"Law 4: {rel} must use viewBox='0 0 640 400'")
            if size > 8192:
                errors.append(f"Law 4: {rel} is {size} bytes (max 8192 bytes)")


def check_posts(errors: list[str]) -> None:
    posts_dir = ROOT / "_posts"
    if not posts_dir.exists():
        return
    for post in sorted(posts_dir.iterdir()):
        if post.name.startswith("."):
            continue
        rel = post.relative_to(ROOT)
        if not re.match(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$", post.name):
            errors.append(f"Law 5: invalid post filename {rel} (expected YYYY-MM-DD-slug.md)")
        fm, _ = parse_front_matter(post.read_text(encoding="utf-8"))
        if not fm:
            errors.append(f"Law 5: missing YAML front matter in {rel}")
            continue
        if not fm.get("title"):
            errors.append(f"Law 5: missing title in {rel}")
        bad_keys = sorted(LEGACY_POST_KEYS.intersection(fm.keys()))
        if bad_keys:
            errors.append(f"Law 5: forbidden legacy front-matter keys {bad_keys} in {rel}")
        img = fm.get("image")
        if img:
            if not img.endswith(".svg"):
                errors.append(f"Law 4: post image must be an .svg in {rel} (got {img!r})")
            target = ROOT / img.lstrip("/")
            if not target.exists():
                errors.append(f"Law 4: post image does not exist: {img} (referenced by {rel})")


def check_banned_punctuation_and_chrome(errors: list[str]) -> None:
    em_dash_files = (
        list(ROOT.glob("*.html"))
        + list((ROOT / "_layouts").glob("*"))
        + list((ROOT / "_includes").glob("*"))
        + list((ROOT / "_posts").glob("*.md"))
        + list((ROOT / "assets/images").glob("*.svg"))
        + list((ROOT / "templates").glob("*"))
        + list((ROOT / "research").glob("*"))
        + [ROOT / "README.md"]
    )
    dot_files = (
        list(ROOT.glob("*.html"))
        + list((ROOT / "_layouts").glob("*"))
        + list((ROOT / "_includes").glob("*"))
        + list((ROOT / "_posts").glob("*.md"))
        + list((ROOT / "assets/images").glob("*.svg"))
    )

    for path in sorted({p for p in em_dash_files if p.is_file()}):
        text = path.read_text(encoding="utf-8")
        if "\u2014" in text:
            errors.append(f"Law 6: em dash forbidden in {path.relative_to(ROOT)}")

    for path in sorted({p for p in dot_files if p.is_file()}):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if "\u00b7" in text:
            errors.append(f"Law 6: middle dot separator forbidden in {rel}")
        if re.search(r"\bmin read\b", text, re.I):
            errors.append(f"Law 6: 'min read' filler forbidden in {rel}")


def check_byte_budgets(errors: list[str]) -> dict[str, int]:
    css_b = (ROOT / "_includes/style.css").read_bytes()
    js_b = (ROOT / "_includes/search.js").read_bytes()
    shell_b = (ROOT / "_layouts/default.html").read_bytes()

    css_gz = len(gzip.compress(css_b, compresslevel=9))
    js_gz = len(gzip.compress(js_b, compresslevel=9))
    shell_gz = len(gzip.compress(shell_b + css_b + js_b, compresslevel=9))

    if len(css_b) > 6144 or css_gz > 2560:
        errors.append(f"Law 7: _includes/style.css exceeds budget ({len(css_b)} B raw / {css_gz} B gz; max 6144/2560)")
    if len(js_b) > 2560 or js_gz > 1280:
        errors.append(f"Law 7: _includes/search.js exceeds budget ({len(js_b)} B raw / {js_gz} B gz; max 2560/1280)")
    if shell_gz > 4096:
        errors.append(f"Law 7: inlined page shell exceeds budget ({shell_gz} B gz; max 4096 B gz)")

    return {
        "css_raw": len(css_b),
        "css_gz": css_gz,
        "js_raw": len(js_b),
        "js_gz": js_gz,
        "shell_gz": shell_gz,
    }


def main() -> int:
    errors: list[str] = []
    check_shell_and_pages(errors)
    check_css_invariants(errors)
    check_visuals(errors)
    check_posts(errors)
    check_banned_punctuation_and_chrome(errors)
    stats = check_byte_budgets(errors)

    if errors:
        print(f"INVARIANT CHECK FAILED ({len(errors)} violation{'s' if len(errors) != 1 else ''}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        "Invariants passed: "
        f"css={stats['css_raw']}B ({stats['css_gz']}B gz), "
        f"js={stats['js_raw']}B ({stats['js_gz']}B gz), "
        f"inlined-shell={stats['shell_gz']}B gz (14KB TCP budget)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
