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
import re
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
<meta name="color-scheme" content="light dark">
<script>
/* Pick the theme before the page paints, so there's no white flash in bed.
   A saved choice wins; otherwise follow the phone's own light/dark setting. */
(function(){{
  var t=null;
  try{{t=localStorage.getItem("theme");}}catch(e){{}}
  if(t!=="light"&&t!=="dark"){{t=(window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";}}
  document.documentElement.setAttribute("data-theme",t);
}})();
</script>
<style>
:root{{--bg:#fff;--text:#111;--muted:#555;--rule:#888;--btn:#f1f1f1}}
[data-theme="dark"]{{--bg:#141210;--text:#d9d1c3;--muted:#958c7e;--rule:#6f675c;--btn:#24211d}}
html{{background:var(--bg)}}
body{{max-width:38rem;margin:2rem auto;padding:0 1rem;font:18px/1.6 Georgia,serif;color:var(--text);background:var(--bg)}}
h1{{font-size:1.6rem;line-height:1.25;padding-right:3rem}} h2{{font-size:1.05rem;letter-spacing:.06em;margin:.5rem 0 0}}
.kicker{{margin:.1rem 0 1.2rem;color:var(--muted)}}
.divider{{text-align:center;color:var(--rule);margin:2.2rem 0 1.4rem;white-space:nowrap}}
.divider.small{{margin:1.6rem 0 1rem}}
.source{{font-size:.85rem;color:var(--muted)}}
.meta{{color:var(--muted);font-size:.9rem}} a{{color:var(--text)}}
#theme-toggle{{position:fixed;top:.75rem;right:.75rem;width:2.6rem;height:2.6rem;border:0;border-radius:50%;
  background:var(--btn);color:var(--text);font-size:1.15rem;line-height:1;cursor:pointer;opacity:.85}}
</style>
</head>
<body>
<button id="theme-toggle" type="button" aria-label="Switch to dark mode"></button>
{body}
<script>
(function(){{
  var root=document.documentElement, btn=document.getElementById("theme-toggle");
  function paint(){{
    var dark=root.getAttribute("data-theme")==="dark";
    btn.textContent=dark?"☀":"☾";
    btn.setAttribute("aria-label",dark?"Switch to light mode":"Switch to dark mode");
  }}
  btn.addEventListener("click",function(){{
    var next=root.getAttribute("data-theme")==="dark"?"light":"dark";
    root.setAttribute("data-theme",next);
    try{{localStorage.setItem("theme",next);}}catch(e){{}}
    paint();
  }});
  paint();
}})();
</script>
</body>
</html>
"""


# Layout marks. They are plain text, not images or CSS, so they survive
# CrossPaper's clean-up (which drops images, links and styling). Only
# Latin-1 characters plus the em dash are used, so any e-reader font can
# draw them. The "×" echoes the "AI × photography" section.
SECTION_DIVIDER = '<p class="divider">——————  ×  ——————</p>'
ITEM_DIVIDER = '<p class="divider small">·   ·   ·</p>'
END_MARK = '<p class="divider">——————  end  ——————</p>'


def style_body(body):
    """Give the plain markdown HTML a magazine-style hierarchy.

    - Each section heading ("Name: subtitle") becomes a numbered, upper-case
      heading ("01 · NAME") with the subtitle as an italic line beneath it.
    - A long rule with a "×" separates sections; a short "· · ·" separates
      items within a section.
    - Source lines are set in italics so they recede.
    - The edition ends with an end mark.
    """
    parts = re.split(r"(<h2>.*?</h2>)", body, flags=re.S)
    out, section = [], 0
    for part in parts:
        heading = re.fullmatch(r"<h2>(.*?)</h2>", part, flags=re.S)
        if heading:
            section += 1
            title = html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))).strip()
            name, _, subtitle = title.partition(":")
            if section > 1:
                out.append(SECTION_DIVIDER)
            out.append(f"<h2>{section:02d} · {html.escape(name.strip().upper(), quote=False)}</h2>")
            subtitle = subtitle.strip()
            if subtitle:
                subtitle = subtitle[0].upper() + subtitle[1:]
                out.append(f'<p class="kicker"><em>{html.escape(subtitle, quote=False)}</em></p>')
            continue
        items = [0]

        def mark_item(match):
            items[0] += 1
            return (ITEM_DIVIDER if items[0] > 1 else "") + match.group(0)

        part = re.sub(r"<h3>", mark_item, part)
        part = re.sub(r"<p>(Sources?:.*?)</p>", r'<p class="source"><em>\1</em></p>', part, flags=re.S)
        out.append(part)
    out.append(END_MARK)
    return "\n".join(p for p in out if p.strip())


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
    body_html = style_body(markdown.markdown(text.strip(), extensions=["extra", "sane_lists"]))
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
