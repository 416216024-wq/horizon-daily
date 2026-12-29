#!/usr/bin/env python3
"""Render Horizon zh digests into a tiny static, mobile-friendly website."""

from __future__ import annotations

import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SUMMARY_DIR = ROOT / "data" / "summaries"
DOCS_DIR = ROOT / "docs"
PATTERN = re.compile(r"horizon-(\d{4}-\d{2}-\d{2})-zh\.md$")
COUNT_RE = re.compile(r"从\s*(\d+)\s*条内容中筛选出\s*(\d+)\s*条")

CSS = """
:root { color-scheme: light dark; }
* { box-sizing: border-box; }
body {
  margin: 0 auto; padding: 18px 16px 48px; max-width: 760px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC",
    "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  font-size: 16px; line-height: 1.8; background: #fff; color: #1f2328;
  word-wrap: break-word; -webkit-text-size-adjust: 100%;
}
@media (prefers-color-scheme: dark) {
  body { background: #0d1117; color: #e6edf3; }
  a { color: #7ab7ff !important; }
  code, pre { background: #161b22 !important; }
  h1, h2, h3 { border-color: #30363d !important; }
  .meta, .nav { color: #8b949e !important; }
  details { background: #161b22; }
}
a { color: #0969da; text-decoration: none; }
a:active { opacity: .7; }
h1 { font-size: 1.5em; line-height: 1.35; margin: .2em 0 .6em; }
h2 { font-size: 1.25em; margin-top: 1.8em; padding-bottom: .3em; border-bottom: 1px solid #d0d7de; }
h3 { font-size: 1.1em; line-height: 1.45; margin-top: 1.4em; }
h3 + p a, h3 a, p a { word-break: break-all; }
blockquote { margin: .8em 0; padding: 2px 12px; border-left: 4px solid #0969da; color: inherit; }
blockquote p { margin: .3em 0; }
hr { border: 0; border-top: 1px solid #d0d7de; margin: 1.2em 0; }
code { background: #f6f8fa; padding: 1px 5px; border-radius: 4px; font-size: .9em; }
pre { background: #f6f8fa; padding: 10px; overflow-x: auto; border-radius: 6px; }
pre code { padding: 0; }
img { max-width: 100%; height: auto; }
table { border-collapse: collapse; width: 100%; display: block; overflow-x: auto; }
th, td { border: 1px solid #d0d7de; padding: 6px 10px; }
details { margin: 10px 0; padding: 8px 12px; background: #f6f8fa; border-radius: 8px; }
summary { cursor: pointer; font-weight: 600; }
.nav { font-size: 14px; color: #57606a; margin-bottom: 6px; }
.meta { font-size: 13px; color: #57606a; margin-top: 2px; }
.list { list-style: none; padding: 0; }
.list li { padding: 12px 0; border-bottom: 1px solid #d0d7de; }
.list a { font-size: 17px; font-weight: 600; }
.footer { margin-top: 36px; font-size: 12px; color: #8b949e; text-align: center; }
"""

PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<base target="_blank">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
<div class="nav"><a href="index.html">← 全部简报</a></div>
{body}
<div class="footer">由 Horizon + DeepSeek 自动生成</div>
</body>
</html>
"""

INDEX = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Horizon 每日速递</title>
<style>{css}</style>
</head>
<body>
<h1>🌅 Horizon 每日速递</h1>
<p class="meta">每天 10:00 / 16:00 / 20:00 自动更新</p>
<ul class="list">
{items}
</ul>
<div class="footer">由 Horizon + DeepSeek 自动生成</div>
</body>
</html>
"""


def render_markdown(text: str) -> str:
    md = markdown.Markdown(extensions=["extra", "sane_lists", "nl2br"])
    return md.convert(text)


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for old in DOCS_DIR.glob("*-zh.html"):
        old.unlink()

    entries: list[tuple[str, str, str, str]] = []
    for path in sorted(SUMMARY_DIR.glob("horizon-*-zh.md")):
        match = PATTERN.search(path.name)
        if not match:
            continue
        date = match.group(1)
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        title = title_match.group(1).strip() if title_match else f"Horizon 每日速递 {date}"
        display_title = title if "速递" in title or "Daily" in title else title
        body = render_markdown(text)
        page = PAGE.format(title=html.escape(display_title), css=CSS, body=body)
        page_name = f"{date}-zh.html"
        (DOCS_DIR / page_name).write_text(page, encoding="utf-8")

        count_match = COUNT_RE.search(text)
        if count_match:
            meta = f"{date} · 从 {count_match.group(1)} 条中精选 {count_match.group(2)} 条"
        else:
            meta = date
        entries.append((date, page_name, display_title, meta))

    entries.sort(reverse=True)
    if entries:
        items = "\n".join(
            f'<li><a href="{page_name}">{html.escape(title)}</a><div class="meta">{html.escape(meta)}</div></li>'
            for _date, page_name, title, meta in entries
        )
    else:
        items = '<li><div class="meta">还没有生成简报。</div></li>'

    (DOCS_DIR / "index.html").write_text(INDEX.format(css=CSS, items=items), encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print("published pages:")
    for date, page_name, _title, _meta in entries:
        print(f"  {page_name}")
    if not entries:
        raise SystemExit("no zh summary found in data/summaries")


if __name__ == "__main__":
    main()
