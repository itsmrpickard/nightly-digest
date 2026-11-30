#!/usr/bin/env python3
"""Build the Nightly Digest static site and RSS feed.

Each digest is a markdown file in digests/ named YYYY-MM-DD.md with a small
header block:

    ---
    title: Nightly Digest: 30 November 2026
    summary: One line describing tonight's edition.
    ---
    Body in markdown...

Running this script regenerates:
  posts/YYYY-MM-DD.html   one clean article page per digest
  index.html              list of recent editions
  feed.xml                RSS 2.0 feed with full text (for CrossPaper)
"""
import datetime as dt
import html
import json
import pathlib
import subprocess
import sys
from email.utils import format_datetime
from zoneinfo import ZoneInfo

try:
    import markdown
except ImportError:  # scheduled runs may start in a fresh environment
    subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                    "--break-system-packages", "markdown"], check=True)
    import markdown

ROOT = pathlib.Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "config.json").read_text())
SITE_URL = CONFIG["site_url"].rstrip("/")
SITE_TITLE = CONFIG.get("title", "Nightly Digest")
SITE_DESC = CONFIG.get("description", "")
TZ = ZoneInfo(CONFIG.get("timezone", "Europe/London"))
FEED_ITEMS = int(CONFIG.get("feed_items", 14))

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="alternate" type="application/rss+xml" title="{site}" href="{site_url}/feed.xml">
<style>
body{{max-width:38rem;margin:2rem auto;padding:0 1rem;font:18px/1.6 Georgia,serif;color:#111;background:#fff}}
h1{{font-size:1.6rem;line-height:1.25}} h2{{font-size:1.2rem;margin-top:2rem}}
.meta{{color:#555;font-size:.9rem}} a{{color:#111}}
</style>
</head>
<body>
{body}
</body>
</html>
"""


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if text.startswith("---"):
        _, head, text = text.split("---", 2)
        for line in head.strip().splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    day = dt.date.fromisoformat(path.stem)
    if meta.get("published"):
        published = dt.datetime.fromisoformat(meta["published"]).replace(tzinfo=TZ)
    else:
        published = dt.datetime.combine(day, dt.time(18, 0), TZ)
    body_html = markdown.markdown(text.strip(), extensions=["extra", "sane_lists"])
    return {
        "slug": path.stem,
        "date": day,
        "published": published,
        "title": meta.get("title", f"{SITE_TITLE}: {day:%-d %B %Y}"),
        "summary": meta.get("summary", ""),
        "html": body_html,
        "url": f"{SITE_URL}/posts/{path.stem}.html",
    }


def build():
    digests = sorted((parse(p) for p in (ROOT / "digests").glob("*.md")),
                     key=lambda d: d["date"], reverse=True)
    posts_dir = ROOT / "posts"
    posts_dir.mkdir(exist_ok=True)

    for d in digests:
        body = (f"<article>\n<h1>{html.escape(d['title'])}</h1>\n"
                f"<p class=\"meta\">{d['date']:%A %-d %B %Y}</p>\n"
                f"{d['html']}\n</article>")
        (posts_dir / f"{d['slug']}.html").write_text(
            PAGE.format(title=html.escape(d["title"]), site=html.escape(SITE_TITLE),
                        site_url=SITE_URL, body=body), encoding="utf-8")

    items = "\n".join(
        f"<li><a href=\"posts/{d['slug']}.html\">{html.escape(d['title'])}</a>"
        f"<br><span class=\"meta\">{html.escape(d['summary'])}</span></li>"
        for d in digests)
    index_body = (f"<h1>{html.escape(SITE_TITLE)}</h1>\n<p>{html.escape(SITE_DESC)}</p>\n"
                  f"<p class=\"meta\">RSS feed: <a href=\"feed.xml\">{SITE_URL}/feed.xml</a></p>\n"
                  f"<ul>\n{items}\n</ul>")
    (ROOT / "index.html").write_text(
        PAGE.format(title=html.escape(SITE_TITLE), site=html.escape(SITE_TITLE),
                    site_url=SITE_URL, body=index_body), encoding="utf-8")

    now = format_datetime(dt.datetime.now(TZ))
    rss_items = []
    for d in digests[:FEED_ITEMS]:
        rss_items.append(f"""  <item>
    <title>{html.escape(d['title'])}</title>
    <link>{d['url']}</link>
    <guid isPermaLink="true">{d['url']}</guid>
    <pubDate>{format_datetime(d['published'])}</pubDate>
    <description>{html.escape(d['summary'])}</description>
    <content:encoded><![CDATA[{d['html'].replace(']]>', ']]&gt;')}]]></content:encoded>
  </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{html.escape(SITE_TITLE)}</title>
  <link>{SITE_URL}/</link>
  <atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>{html.escape(SITE_DESC)}</description>
  <language>en-gb</language>
  <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(rss_items)}
</channel>
</rss>
"""
    (ROOT / "feed.xml").write_text(feed, encoding="utf-8")
    print(f"Built {len(digests)} digest(s); feed has {min(len(digests), FEED_ITEMS)} item(s).")


if __name__ == "__main__":
    build()
