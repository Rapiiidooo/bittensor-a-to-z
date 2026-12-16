"""Check the built site before it is published.

Run after `mkdocs build`, from the root of this repository:

    python3 scripts/check_site.py

It fails (exit code 1) and lists every problem if any of these is wrong:
  - each page of the book and the landing page was built, and the sitemap lists
    them all;
  - every note is on its page, with a link back to its place in the text, and
    no raw "[^" is left;
  - every table, list item and diagram of the Markdown is in the page, so no
    construct was left as plain text, and every cell of a table shown as cards
    on a phone carries its column's name;
  - every bare web address in the notes became a link;
  - every page carries the licence, "Not financial advice", the canonical
    address, a description and the share image;
  - every link inside the site leads to a page that exists, and the landing
    page has no slot left unfilled;
  - the files for AI agents are there: llms.txt lists every page, and each
    page is also served as plain Markdown, with its notes.
"""
import html as html_text
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

from book import PAGES, ROOT, Page

SITE = ROOT / "site"
# The address in mkdocs.yml, which the share tags and the sitemap must use.
SITE_URL = re.search(r"^site_url:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), re.M).group(1)

FENCE = re.compile(r"^```.*?^```", re.M | re.S)
BARE_URL = re.compile(r"(?<!\]\()https?://[^\s)]+")


def article_of(html: str) -> str:
    match = re.search(r"<article[^>]*>(.*)</article>", html, re.S)
    return match.group(1) if match else ""


def source_counts(markdown: str) -> dict:
    body = re.sub(r"\A---\n.*?\n---\n", "", markdown, flags=re.S)
    diagrams = len(FENCE.findall(body))
    prose = FENCE.sub("", body)
    lines = prose.split("\n")
    tables = sum(
        1 for i, line in enumerate(lines)
        if line.startswith("|") and (i == 0 or not lines[i - 1].startswith("|"))
    )
    items = sum(1 for line in lines if re.match(r"^\s*([-*+]|\d+\.)\s", line))
    urls = len(BARE_URL.findall(prose))
    return {"diagrams": diagrams, "tables": tables, "items": items, "urls": urls}


def check_page(page: Page, problems: list[str]) -> None:
    slug, notes = page.slug, len(page.references)
    path = SITE / slug / "index.html"
    if not path.is_file():
        problems.append(f"{slug}: not built")
        return
    html = path.read_text(encoding="utf-8")
    article = article_of(html)
    want = source_counts(page.source)

    note_items = len(re.findall(r'<li id="fn:', article))
    back_links = len(re.findall(r'class="footnote-backref"', article))
    if note_items != notes:
        problems.append(f"{slug}: {note_items} notes shown, {notes} expected")
    if back_links < notes:
        problems.append(f"{slug}: {back_links} links back from notes, {notes} expected")
    if "[^" in re.sub(r"<pre.*?</pre>", "", article, flags=re.S):
        problems.append(f"{slug}: a raw [^ is left in the page")

    tables = article.count("<table")
    if tables != want["tables"]:
        problems.append(f"{slug}: {tables} tables, {want['tables']} in the Markdown")
    for table in re.findall(r"<table data-stack>(.*?)</table>", article, re.S):
        unnamed = len(re.findall(r"<td(?![^>]*data-label=)", table))
        if unnamed:
            problems.append(f"{slug}: {unnamed} cells of a card table have no column name")
    diagrams = len(re.findall(r"<pre[ >]", article))
    if diagrams != want["diagrams"]:
        problems.append(f"{slug}: {diagrams} diagrams, {want['diagrams']} in the Markdown")
    # Notes are list items too: the page's own items are the rest.
    items = article.count("<li") - note_items
    if items != want["items"]:
        problems.append(f"{slug}: {items} list items, {want['items']} in the Markdown")
    links = len(re.findall(rf'<a [^>]*href="(?!{re.escape(SITE_URL)})https?://', article))
    if links < want["urls"]:
        problems.append(f"{slug}: {links} web links, {want['urls']} bare addresses in the Markdown")


def check_every_page(path: Path, problems: list[str]) -> None:
    html = path.read_text(encoding="utf-8")
    name = path.relative_to(SITE).as_posix()
    required = {
        "licence link": 'rel="license" href="https://creativecommons.org/licenses/by/4.0/"',
        "not financial advice": "Not financial advice",
        "canonical address": '<link rel="canonical"',
        "description": '<meta name="description"',
        "share image": f'<meta property="og:image" content="{SITE_URL}assets/social-card.png"',
        "large share card": '<meta name="twitter:card" content="summary_large_image"',
        "link to taogalaxy.com": 'href="https://taogalaxy.com"',
    }
    for label, text in required.items():
        if text not in html:
            problems.append(f"{name}: no {label}")
    if "%%" in article_of(html):
        problems.append(f"{name}: a %%slot%% was left unfilled")

    # Links inside the site must lead to a file that was built.
    for raw in re.findall(r'href="([^"]+)"', html):
        href = html_text.unescape(raw).split("#")[0].split("?")[0]
        if not href or urlparse(href).scheme or href.startswith(("mailto:", "//")):
            continue
        target = (path.parent / unquote(href)).resolve()
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            problems.append(f"{name}: broken link to {href}")


def main() -> int:
    problems: list[str] = []

    for page in PAGES:
        check_page(page, problems)
    for path in [SITE / "index.html"] + [SITE / page.slug / "index.html" for page in PAGES]:
        if path.is_file():
            check_every_page(path, problems)

    landing = (SITE / "index.html").read_text(encoding="utf-8")
    if '"@type": "Book"' not in landing:
        problems.append("index.html: no schema.org Book data")
    for page in PAGES:
        if f'href="{page.slug}/"' not in landing:
            problems.append(f"index.html: the contents do not link to {page.slug}")

    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    expected = {SITE_URL} | {urljoin(SITE_URL, f"{page.slug}/") for page in PAGES}
    listed = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
    if listed != expected:
        problems.append(
            f"sitemap: missing {sorted(expected - listed)}, unexpected {sorted(listed - expected)}"
        )

    # For AI agents: the map lists every page, each page is there as plain text with its notes.
    map_ = (SITE / "llms.txt").read_text(encoding="utf-8") if (SITE / "llms.txt").is_file() else ""
    for page in PAGES:
        plain = SITE / page.slug / "index.md"
        if f"({SITE_URL}{page.slug}/index.md)" not in map_:
            problems.append(f"llms.txt: does not list {page.slug}")
        if not plain.is_file() or len(re.findall(r"^\[\^[^\]]+\]:", plain.read_text(encoding="utf-8"), re.M)) < len(page.notes):
            problems.append(f"{page.slug}/index.md: missing, or without its notes")
    if not (SITE / "llms-full.txt").is_file():
        problems.append("llms-full.txt: missing")

    robots = SITE / "robots.txt"
    if not robots.exists() or f"Sitemap: {SITE_URL}sitemap.xml" not in robots.read_text(encoding="utf-8"):
        problems.append(f"robots.txt: does not name {SITE_URL}sitemap.xml")

    total_notes = sum(len(page.references) for page in PAGES)
    if problems:
        print(f"{len(problems)} problems:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"Site checked: {len(PAGES) + 1} pages, {total_notes} notes, sitemap complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
