"""MkDocs hooks: the book's structure comes from book/book.json alone.

- The menu: About, each Part with its chapters, then the Appendices, in the
  order of book.json. Nothing about the order is written in mkdocs.yml.
- The landing page (docs/index.md): its %%...%% slots are filled from the
  book.json and the About page, so a new edition updates them with no edit.
- Each page's description for search engines and shared links: its "What you
  will learn" line, or its first paragraph when it has none (About, appendices).
- Tables with long text: each cell is given its column's name, so that on a
  phone book.css can show each row as a card instead of narrow columns.
- robots.txt, pointing to the sitemap at the site's address (site_url).
- For AI agents: llms.txt, the whole book in one file, and every page as plain
  Markdown (scripts/agent_files.py), with the line of buttons that use them.

The book's words are never changed: only metadata and markup are added.
"""
import html
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
import agent_files  # noqa: E402
from book import BOOK, PAGES  # noqa: E402

LEARN_LINE = re.compile(r"^\*\*What you will learn:\*\*\s*(.+)$", re.M)
DESCRIPTION_LIMIT = 300

TABLE = re.compile(r"<table>(.*?)</table>", re.S)
# A table with a cell longer than this is shown as cards on a phone. Shorter
# ones, mostly figures, fit a phone's width and keep their grid.
STACK_ABOVE = 40


def on_config(config):
    nav = [{"Home": "index.md"}]
    for page in PAGES:
        entry = {page.title: f"{page.slug}.md"}
        part = page.part
        if part is None:
            nav.append(entry)
        elif isinstance(nav[-1], dict) and part in nav[-1] and isinstance(nav[-1][part], list):
            nav[-1][part].append(entry)
        else:
            nav.append({part: [entry]})
    config["nav"] = nav
    return config


def plain(markdown: str) -> str:
    """Markdown inline text as plain words: no notes, links, bold or italics."""
    text = re.sub(r"\[\^[^\]]+\]", "", markdown)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"(\*\*|\*|`)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def body_of(markdown: str) -> str:
    """The page without its front matter."""
    return re.sub(r"\A---\n.*?\n---\n", "", markdown, flags=re.S)


def first_paragraph(markdown: str) -> str:
    for block in body_of(markdown).split("\n\n"):
        block = block.strip()
        if block and not block.startswith(("#", "|", "```", "-", "[^")):
            return block
    return ""


def without_bold_label(paragraph: str) -> str:
    """'**What it is.** A guide...' becomes 'A guide...'."""
    return re.sub(r"^\*\*[^*]+\*\*\s*", "", paragraph)


def description_of(markdown: str) -> str:
    learn = LEARN_LINE.search(markdown)
    text = plain(learn.group(1) if learn else without_bold_label(first_paragraph(markdown)))
    # "who writes and changes..." follows "What you will learn:" on the page;
    # alone, in a search result, it starts with a capital.
    text = text[:1].upper() + text[1:]
    if len(text) > DESCRIPTION_LIMIT:
        text = text[:DESCRIPTION_LIMIT].rsplit(" ", 1)[0] + "…"
    return text


def contents() -> str:
    title = {page.slug: page.title for page in PAGES}
    lines = ["## Contents", ""]
    for part in BOOK["parts"]:
        if part["title"]:
            lines += ["", f"### {part['title']}", ""]
            if part.get("intro"):
                lines += [part["intro"], ""]
        lines += [f"- [{title[slug]}]({slug}.md)" for slug in part["pages"]]
    return "\n".join(lines)


def about_paragraph() -> str:
    about = next(page for page in PAGES if page.slug == "about")
    return without_bold_label(first_paragraph(about.text))


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "index.md":
        first_chapter = next(page for page in PAGES if page.part)
        slots = {
            "%%subtitle%%": BOOK["subtitle"],
            "%%edition%%": f"{BOOK['edition']}. Facts as of {BOOK['facts_as_of']}.",
            "%%about%%": about_paragraph(),
            "%%first_chapter%%": f"{first_chapter.slug}.md",
            "%%pdf%%": f"assets/{config['extra']['pdf']}",
            "%%contents%%": contents(),
        }
        for slot, value in slots.items():
            if slot not in markdown:
                raise ValueError(f"docs/index.md has no {slot} slot")
            markdown = markdown.replace(slot, value)
        return markdown

    page.meta["description"] = description_of(markdown)
    return markdown


def cell_text(cell: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()


def stackable(match):
    """The table, marked data-stack with each cell named, if it has long text."""
    head, _, body = match.group(1).partition("</thead>")
    labels = [cell_text(c) for c in re.findall(r"<th[^>]*>(.*?)</th>", head, re.S)]
    cells = [cell_text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", body, re.S)]
    if not labels or max(map(len, cells), default=0) <= STACK_ABOVE:
        return match.group(0)

    def named(row):
        names = iter(labels)
        return re.sub(
            r"<td(\s[^>]*)?>",
            lambda td: f'<td data-label="{html.escape(next(names, ""), quote=True)}"{td.group(1) or ""}>',
            row.group(0),
        )

    body = re.sub(r"<tr>.*?</tr>", named, body, flags=re.S)
    return f"<table data-stack>{head}</thead>{body}</table>"


# Under each page's title. "Copy for your AI" needs the script in main.html;
# without it, the link opens the same plain text.
ASK = "Read {url}index.md, a page of the open book Bittensor from A to Z. The map of the whole book is {site}llms.txt. Then help me understand it, starting by asking what I want to know."
AGENT_LINE = (
    '<p class="book-agent">With your AI: <a class="book-copy" href="index.md">Copy this page</a> · '
    '<a href="https://claude.ai/new?q={ask}">Ask Claude</a> · <a href="https://chatgpt.com/?q={ask}">Ask ChatGPT</a> · '
    '<a href="../use-with-ai/">More</a></p>')


def on_page_content(content, page, config, files):
    content = TABLE.sub(stackable, content)
    if page.file.src_uri == "index.md":
        return content.replace("%%site%%", config["site_url"])
    ask = quote(ASK.format(url=page.canonical_url, site=config["site_url"]))
    return AGENT_LINE.format(ask=ask) + content


def on_post_build(config):
    """robots.txt, naming the sitemap at the site's address (site_url), and the files for agents."""
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {config['site_url']}sitemap.xml\n"
    (Path(config["site_dir"]) / "robots.txt").write_text(robots, encoding="utf-8")
    agent_files.write(config["site_dir"], config["site_url"], config["extra"]["repository"])

