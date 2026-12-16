"""Build the book's PDF from the same pages as the site.

    python3 scripts/build_pdf.py            writes docs/assets/<extra.pdf in mkdocs.yml>
    python3 scripts/build_pdf.py out.pdf    writes elsewhere, to look at it first
    python3 scripts/build_pdf.py --cover    also redraws docs/assets/cover.png

Needs Google Chrome (or Chromium) and poppler-utils (pdftotext, pdftoppm).
The layout is in scripts/pdf/book.css: a 170 x 240 mm book, with its own fonts.
The book is laid out three times: to find the chapters that leave a few lines
alone on a last page, then the page of each title, then with those numbers in
the contents. A title that is not found, or not where the contents says, stops
the build.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

from book import BOOK, PAGES, ROOT

ASSETS = ROOT / "docs" / "assets"
STYLE = ROOT / "scripts" / "pdf"
SITE = re.search(r"^site_url:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), re.M).group(1)
NUMBERED = re.compile(r"^(Part [IVX]+|Chapter \d+|Appendix [A-Z])\. (.+)$")
# The sections that come back in most chapters, and how they look.
BOXES = {"In practice": "box practice", "Summary": "box summary", "A misconception to avoid": "box myth", "What comes next": "next"}


def assemble() -> str:
    """The whole book as one Markdown text: Parts, then pages, then each note once."""
    intro = {part["title"]: part.get("intro", "") for part in BOOK["parts"]}
    out, notes, part = [], {}, None
    for page in PAGES:
        if page.part != part:
            part = page.part
            out += [f"# {part}", intro[part]]
        body = re.sub(r"\]\((?!https?:|mailto:)([a-z0-9-]+)\.md\)", r"](#\1)", page.body)
        out += [f"## {page.title} {{ #{page.slug} }}", body]
        for label in page.references:
            notes.setdefault(label, page.notes[label])
    out += [f"[^{label}]: {text}" for label, text in notes.items()]
    return "\n\n".join(out)


def text_of(markup: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", markup)).strip()


def fit(block: re.Match) -> str:
    """A diagram at the size its longest line allows. One that is too wide would make Chrome shrink the whole book."""
    if not re.search("[\u2500-\u25ff\u2190-\u21ff]", block.group(1)):  # an example to copy, not a drawing: its lines may wrap
        return f'<pre class="wrap">{block.group(1)}</pre>'
    longest = max(len(line) for line in text_of(block.group(1)).splitlines())
    return f'<pre style="font-size: {min(7.8, 338 / (0.6 * longest)):.2f}pt">{block.group(1)}</pre>'


def dress(text: str) -> str:
    """One page of the book: its recurring sections in their boxes, and no title or first line left alone at the foot of a page."""
    text = re.sub(r"<p><strong>What you will learn:</strong>\s*(.)", lambda m: f'<p class="learn"><strong>What you will learn</strong>{m.group(1).upper()}', text)
    text = re.sub(r"<pre>(.*?)</pre>", fit, text, flags=re.S)
    pieces = re.split(r"(?=<h[23][ >])", text)
    out = []
    for piece in pieces:
        title = re.match(r"<h3[^>]*>(.*?)</h3>", piece)
        look = BOXES.get(text_of(title.group(1))) if title else None
        if look:
            short = " short" if len(text_of(piece)) < (1700 if look == "box summary" else 900) else ""
            piece = f'<section class="{look}{short}">{piece}</section>'
        # A short first line, or a line that ends with a colon, stays with what it introduces.
        piece = re.sub(r"(</h[23]>\s*)<p>(?=(.{0,160}?)</p>)", lambda m: m.group(1) + '<p class="keep">' if len(text_of(m.group(2))) < 110 else m.group(0), piece, flags=re.S)
        piece = re.sub(r"<p>((?:(?!</p>).)*:(?:<sup.*?</sup>)*)</p>", r'<p class="keep">\1</p>', piece, flags=re.S)
        out.append(piece)
    text = "".join(out)
    # Three lines or fewer can't be divided without leaving one alone: they stay whole.
    text = re.sub(r"<(p|li)>(?=(.*?)</\1>)", lambda m: f'<{m.group(1)} class="whole">' if len(text_of(m.group(2))) < 235 else m.group(0), text, flags=re.S)
    return re.sub(r"<table>.*?</table>", lambda m: m.group(0).replace("<table>", '<table class="whole">', 1) if m.group(0).count("<tr>") <= 13 and len(text_of(m.group(0))) < 1500 else m.group(0), text, flags=re.S)


def to_html() -> tuple[str, list, str]:
    """The book's body, its contents, and the page rules that name each chapter at the foot of its pages."""
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "footnotes", "sane_lists", "smarty", "attr_list", "md_in_html"],
        extension_configs={"footnotes": {"BACKLINK_TEXT": ""}})
    body = md.convert(assemble())
    body = re.sub(r'</sup>(?=<sup id="fnref)', ",</sup>", body)
    body, notes = body.split('<div class="footnote">', 1)
    slugs = {page.slug for page in PAGES}
    contents, sections, rules = [], [], []

    def foot(name: str, words: str) -> None:
        words = words.replace("\\", "").replace('"', "\\22 ")
        style = 'font: 400 7.6pt "Sans", sans-serif; color: #7a828c; vertical-align: top; padding-top: 5mm;'
        rules.append(f'@page {name} {{ @bottom-left {{ content: "{words}"; {style} white-space: nowrap; }} @bottom-right {{ content: counter(page); {style} }} }}')

    def heading(title: str, anchor: str) -> str:
        label = NUMBERED.match(title)
        return ((f'<div class="label">{html.escape(label.group(1))}</div>' if label else "")
                + f'<h2 id="{anchor}">{html.escape(label.group(2) if label else title)}</h2>')

    for piece in re.split(r"(?=<h1[ >]|<h2[ >])", body):
        found = re.match(r'<h([12])([^>]*)>(.*?)</h\1>(.*)', piece, re.S)
        if not found:
            continue
        level, attributes, title, rest = found.group(1), found.group(2), text_of(found.group(3)), found.group(4)
        anchor = (re.search(r'id="([^"]+)"', attributes) or [None, f"t{len(contents)}"])[1]
        if level == "1":
            contents.append((1, anchor, title))
            label = NUMBERED.match(title)
            pages = next(part["pages"] for part in BOOK["parts"] if part["title"] == title)
            listed = "".join(f'<li><a href="#{page.slug}">{html.escape(page.title)}</a></li>' for page in PAGES if page.slug in pages)
            sections.append(f'<section class="part"><div class="number">{html.escape(label.group(1)) if label else "&nbsp;"}</div>'
                            f'<h1 id="{anchor}">{html.escape(label.group(2) if label else title)}</h1>{rest}<ol>{listed}</ol></section>')
        elif anchor in slugs:
            contents.append((2, anchor, title))
            foot(f"p{len(rules)}", title)
            sections.append(f'<section class="chapter" style="page: p{len(rules) - 1}"><header>{heading(title, anchor)}</header>{dress(rest)}</section>')
        else:  # a title inside a page, such as "How to read this book"
            contents.append((2, anchor, title))
            sections[-1] = sections[-1].removesuffix("</section>") + f'<h2 class="inner" id="{anchor}">{html.escape(title)}</h2>{dress(rest)}</section>'
    contents.append((1, "notes", "Notes"))
    foot("notes", "Notes")
    foot("contents", "Contents")
    sections.append(f'<section class="chapter" style="page: notes"><header><h2 id="notes">Notes</h2></header><div class="footnote">{notes}</section>')
    return "".join(sections), contents, "\n".join(rules)


def board() -> str:
    """The cover's drawing: 256 dots, the places in most subnets. A few shine, for those the network pays; one is the best."""
    import random
    chance, dots = random.Random(256), []
    places = [(x, y) for y in range(16) for x in range(16)]
    best = (11, 5)
    paid = set(chance.sample([place for place in places if abs(place[0] - best[0]) + abs(place[1] - best[1]) > 3], 22))
    for x, y in places:
        cx, cy = 4 + 8 * x, 4 + 8 * y
        if (x, y) == best:
            dots.append(f'<circle cx="{cx}" cy="{cy}" r="7.6" fill="#ff7a2f" opacity=".13"/><circle cx="{cx}" cy="{cy}" r="5" fill="#ff7a2f" opacity=".24"/><circle cx="{cx}" cy="{cy}" r="2.7" fill="#ff8a45"/>')
        elif (x, y) in paid:
            dots.append(f'<circle cx="{cx}" cy="{cy}" r="{chance.uniform(1.35, 1.9):.2f}" fill="#bfe0f5" opacity="{chance.uniform(.7, 1):.2f}"/>')
        else:
            dots.append(f'<circle cx="{cx}" cy="{cy}" r="1.05" fill="#7fa9c6" opacity="{chance.uniform(.28, .46):.2f}"/>')
    return f'<svg class="board" viewBox="0 0 128 128" aria-hidden="true">{"".join(dots)}</svg>'


def imprint() -> str:
    """The page behind the cover: what a copy of the PDF must say when it travels alone."""
    esc = html.escape
    return (f'<section class="imprint"><p class="name">{esc(BOOK["title"])}</p><p><em>{esc(BOOK["subtitle"])}</em></p><p>{esc(BOOK["edition"])}. Facts as of {esc(BOOK["facts_as_of"])}, unless the text gives another date.</p>'
            f'<p><strong>This is an open book.</strong> Anyone can correct it or improve it. The latest text, and how to contribute, are at<br><a href="{SITE}">{SITE.removeprefix("https://").rstrip("/")}</a></p>'
            f'<p>Published by {esc(BOOK["publisher"])}, which builds software for investors in Bittensor subnet tokens and whose founders plan to launch a subnet. This book explains a technology and its economy. It is not financial, investment, legal or tax advice.</p>'
            f'<p>© 2026 {esc(BOOK["publisher"])} and contributors. Licensed under <a href="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 (CC BY 4.0)</a>: you may copy, share and adapt this book, including for commercial use, with credit and a link to the original. Quotations from third parties remain the property of their authors.</p>'
            f'<p>Set in Source Serif 4, Geist and Geist Mono.</p></section>')


def document(body: str, contents: list, rules: str, pages: dict) -> str:
    esc = html.escape
    items = "".join(f'<li class="l{level}"><a href="#{anchor}">{esc(text)}</a><span class="dots"></span><span class="pg">{pages.get(anchor, "000")}</span></li>'
                    for level, anchor, text in contents)
    edition, _, date = BOOK["edition"].rpartition(", ")
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="{STYLE.as_uri()}/"><title>{esc(BOOK["title"])}</title>'
            f'<link rel="stylesheet" href="book.css"><style>{rules}</style></head><body>'
            f'<section class="cover"><div class="kicker">{esc(BOOK["series"])}</div><h1>{esc(BOOK["title"]).replace("Best Mind", "Best<br>Mind")}</h1>'
            f'<div class="subtitle">{esc(BOOK["subtitle"])}</div>{board()}'
            f'<div class="meta"><span>{esc(BOOK["publisher"])}</span><span>{esc(edition)}</span></div></section>'
            f'{imprint()}<nav class="contents"><h2>Contents</h2><ol>{items}</ol></nav>{body}</body></html>')


def print_to(out: Path, text: str) -> None:
    chrome = next((path for name in ("google-chrome", "chromium", "chromium-browser") if (path := shutil.which(name))), None)
    if not chrome:
        sys.exit("Google Chrome or Chromium is needed to build the PDF.")
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "book.html"
        source.write_text(text, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        "--allow-file-access-from-files", "--virtual-time-budget=10000", f"--print-to-pdf={out}",
                        source.as_uri()], check=True, capture_output=True, timeout=300)


def plain(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", html.unescape(text).lower())


def lines_of(pdf: Path) -> list:
    """The PDF's text: for each page, its lines, without spaces or signs."""
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return [[plain(line) for line in sheet.splitlines() if plain(line)] for sheet in text.split("\f")]


def nearly_empty(pdf: Path, contents: list) -> list:
    """The pages of the book that end with four lines or fewer alone on their last sheet."""
    sheets, found = lines_of(pdf), []
    for page in PAGES:
        own = [i for i, lines in enumerate(sheets) if f"{plain(page.title)}{i + 1}" in lines]
        if len(own) > 1 and len(sheets[own[-1]]) <= 5:  # the foot is a line too
            found.append(page.slug)
    return found


def find_pages(pdf: Path, contents: list) -> dict:
    """The page of each title, read back from the PDF, in reading order.

    A chapter's first page is the first whose foot says its title and that page's own number. A Part's
    opener has no foot: it is the page that starts with the Part's number and name.
    """
    sheets = lines_of(pdf)
    slugs = {page.slug for page in PAGES} | {"notes"}
    at, found = 0, {}
    for level, anchor, title in contents:
        want = plain(title)
        if anchor in slugs:
            fits = lambda i: f"{want}{i + 1}" in sheets[i]
        elif level == 1:
            fits = lambda i: want in ("".join(sheets[i][:n]) for n in (1, 2, 3))
        else:
            fits = lambda i: want in sheets[i]
        at = next((i for i in range(at, len(sheets)) if fits(i)), None)
        if at is None:
            sys.exit(f'"{title}" was not found in the PDF.')
        found[anchor] = at + 1
    return found


def main() -> None:
    arguments = [a for a in sys.argv[1:] if a != "--cover"]
    name = re.search(r"^\s+pdf:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), re.M).group(1)
    out = Path(arguments[0]).resolve() if arguments else ASSETS / name
    body, contents, rules = to_html()
    print_to(out, document(body, contents, rules, {}))
    for slug in nearly_empty(out, contents):
        body = re.sub(rf'<section class="chapter"(?=[^>]*><header>(?:<div class="label">[^<]*</div>)?<h2 id="{slug}")', '<section class="chapter tight"', body)
    print_to(out, document(body, contents, rules, {}))
    pages = find_pages(out, contents)
    print_to(out, document(body, contents, rules, pages))
    if find_pages(out, contents) != pages:
        sys.exit("The titles moved between the two layouts: the contents would be wrong.")
    if "--cover" in sys.argv:
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "185.27", "-png", "-singlefile", str(out), str(ASSETS / "cover")], check=True)
    size = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True, check=True).stdout
    starts = [pages[anchor] for _, anchor, _ in contents if anchor in {page.slug for page in PAGES}]
    if len(set(starts)) != len(starts):
        sys.exit("Two chapters start on the same page.")
    print(f"Wrote {out}: {re.search(r'Pages:\s+(\d+)', size).group(1)} pages, {len(contents)} titles in the contents, all on the page given.")


if __name__ == "__main__":
    main()
