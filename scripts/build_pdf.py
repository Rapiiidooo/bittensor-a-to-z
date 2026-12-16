"""Build the book's PDF from the same pages as the site.

    python3 scripts/build_pdf.py            writes docs/assets/<extra.pdf in mkdocs.yml>
    python3 scripts/build_pdf.py out.pdf    writes elsewhere, to look at it first
    python3 scripts/build_pdf.py --cover    also redraws docs/assets/cover.png

Needs Google Chrome (or Chromium) and poppler-utils (pdftotext, pdftoppm).
The pages are laid out twice: once to find the page of each title, once with
those numbers in the contents. A title that is not found stops the build.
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
FONT = "'Times New Roman', 'Nimbus Roman', 'Liberation Serif', Times, serif"
CSS = """
:root { --ink:#1d1f23; --muted:#5f6670; --rule:#d9dde3; --accent:#1f5f8b; --soft:#f3f6f9; }
@page { size: A4; margin: 22mm 20mm;
  @bottom-center { content: counter(page); font-family: FONT; font-size: 8.5pt; color: #8a9099; } }
@page :first { margin: 0; @bottom-center { content: none; } }
html { font-family: FONT; font-size: 11.5pt; line-height: 1.45; color: var(--ink); }
body { margin: 0; }
.cover { height: 296.5mm; box-sizing: border-box; padding: 70mm 24mm 24mm; color: #fff; break-after: page;
  background: linear-gradient(160deg, #0f2a3d 0%, #1f5f8b 100%); display: flex; flex-direction: column; }
.cover .kicker { letter-spacing: .18em; text-transform: uppercase; font-size: 9pt; opacity: .8; }
.cover h1 { font-size: 34pt; line-height: 1.12; margin: 10mm 0 6mm; color: #fff; padding: 0; border: 0; }
.cover .subtitle { font-size: 15pt; line-height: 1.4; opacity: .92; max-width: 140mm; }
.cover .author { margin-top: 16mm; font-size: 14pt; line-height: 1.5; }
.cover .open { margin-top: 3mm; font-size: 12pt; opacity: .92; }
.cover .meta { margin-top: auto; font-size: 10pt; opacity: .85; border-top: 1px solid rgba(255,255,255,.35); padding-top: 5mm; }
nav { break-after: page; }
nav h2 { margin-top: 0; }
nav ol { list-style: none; padding: 0; margin: 0; }
nav li { display: flex; }
nav li.l1 { font-weight: 600; margin: 3.2mm 0 1mm; font-size: 10.5pt; }
nav li.l2 { margin: .6mm 0 .6mm 7mm; font-size: 9.6pt; color: var(--muted); }
nav a { color: inherit; flex: 1; }
nav .pg { color: var(--muted); font-size: 9pt; padding-left: 4mm; }
h1, h2, h3, h4 { line-height: 1.25; break-after: avoid; }
h1 { font-size: 21pt; font-weight: 700; margin: 0 0 6mm; padding-bottom: 3mm; border-bottom: 2px solid var(--accent); }
h1.brk { break-before: page; }
h2 { font-size: 14pt; font-weight: 600; margin: 9mm 0 3mm; color: var(--accent); }
h3 { font-size: 11.5pt; font-weight: 600; margin: 6mm 0 2mm; }
h4 { font-size: 10.5pt; font-weight: 600; margin: 4mm 0 1.5mm; color: var(--muted); }
p { margin: 0 0 3.2mm; hyphens: auto; orphans: 3; widows: 3; }
a { color: var(--accent); text-decoration: none; }
strong { font-weight: 600; }
blockquote { margin: 4mm 0; padding: 3mm 5mm; background: var(--soft); border-left: 3px solid var(--accent); font-style: italic; break-inside: avoid; }
blockquote p:last-child { margin-bottom: 0; }
ul, ol { margin: 0 0 3.2mm; padding-left: 6mm; }
li { margin: .8mm 0; }
table { width: 100%; border-collapse: collapse; margin: 4mm 0 5mm; font-size: 9.5pt; line-height: 1.35; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { text-align: left; font-weight: 600; background: var(--soft); border-bottom: 1.5px solid var(--accent); padding: 2mm 2.2mm; vertical-align: bottom; }
td { border-bottom: 1px solid var(--rule); padding: 1.8mm 2.2mm; vertical-align: top; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.6pt; background: var(--soft); padding: 0 1mm; border-radius: 2px; }
pre { background: var(--soft); padding: 3mm; font-size: 8.4pt; line-height: 1.4; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; }
sup { line-height: 0; font-size: 70%; }
.footnote { font-size: 8.4pt; line-height: 1.42; color: #3a3f46; overflow-wrap: anywhere; }
.footnote hr, .footnote-backref { display: none; }
.footnote ol { padding-left: 7mm; }
.footnote li { margin: 1mm 0; }
.footnote li p { margin: 0; }
""".replace("FONT", FONT)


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


def to_html() -> tuple[str, list]:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "footnotes", "sane_lists", "smarty", "attr_list", "md_in_html"],
        extension_configs={"footnotes": {"BACKLINK_TEXT": ""}})
    body = md.convert(assemble())
    body = re.sub(r'</sup>(?=<sup id="fnref)', ",</sup>", body)
    contents = []

    def title(match):
        level, attributes, inner = match.groups()
        found = re.search(r'id="([^"]+)"', attributes)
        anchor = found.group(1) if found else f"t{len(contents)}"
        contents.append((int(level), anchor, re.sub(r"<[^>]+>", "", inner)))
        new_page = ' class="brk"' if level == "1" else ""
        return f'<h{level} id="{anchor}"{new_page}>{inner}</h{level}>'

    body = re.sub(r"<h([12])([^>]*)>(.*?)</h\1>", title, body)
    contents.append((1, "notes", "Notes"))
    return body.replace('<div class="footnote">', '<h1 id="notes" class="brk">Notes</h1><div class="footnote">', 1), contents


def document(body: str, contents: list, pages: dict) -> str:
    esc = html.escape
    items = "".join(f'<li class="l{level}"><a href="#{anchor}">{text}</a><span class="pg">{pages.get(anchor, "000")}</span></li>'
                    for level, anchor, text in contents)
    edition, _, date = BOOK["edition"].rpartition(", ")
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(BOOK["title"])}</title><style>{CSS}</style></head><body>'
            f'<section class="cover"><div class="kicker">{esc(edition)}</div><h1>{esc(BOOK["title"])}</h1>'
            f'<div class="subtitle">{esc(BOOK["subtitle"])}</div><div class="author">Published by {esc(BOOK["publisher"])}</div>'
            + (f'<div class="open">{esc(BOOK["cover_line"])}</div>' if BOOK.get("cover_line") else "")
            + f'<div class="meta">{esc(date)} · facts as of {esc(BOOK["facts_as_of"])}</div></section>'
            f'<nav><h2>Contents</h2><ol>{items}</ol></nav>{body}</body></html>')


def print_to(out: Path, text: str) -> None:
    chrome = next((path for name in ("google-chrome", "chromium", "chromium-browser") if (path := shutil.which(name))), None)
    if not chrome:
        sys.exit("Google Chrome or Chromium is needed to build the PDF.")
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "book.html"
        source.write_text(text, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}",
                        source.as_uri()], check=True, capture_output=True, timeout=300)


def plain(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", html.unescape(text).lower())


def find_pages(pdf: Path, contents: list) -> dict:
    """The page of each title: a whole line (or two or three, if it wraps) equal to it, in reading order."""
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    sheets = [[plain(line) for line in sheet.splitlines() if plain(line)] for sheet in text.split("\f")]
    # The contents list every title too, with a number after it; the text starts after the last "Notes 000".
    sheet = next(i for i, lines in enumerate(sheets) if i and any(re.fullmatch(r"notes\d+", line) for line in lines)) + 1
    start, found = 0, {}
    for _, anchor, text in contents:
        want = plain(text)
        place = next(((i, n) for i in range(sheet, len(sheets)) for n in range(start if i == sheet else 0, len(sheets[i]))
                      if want in ("".join(sheets[i][n:n + k]) for k in (1, 2, 3))), None)
        if not place:
            sys.exit(f'"{text}" was not found in the PDF.')
        sheet, start = place[0], place[1] + 1
        found[anchor] = sheet + 1
    return found


def main() -> None:
    arguments = [a for a in sys.argv[1:] if a != "--cover"]
    name = re.search(r"^\s+pdf:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), re.M).group(1)
    out = Path(arguments[0]).resolve() if arguments else ASSETS / name
    body, contents = to_html()
    print_to(out, document(body, contents, {}))
    pages = find_pages(out, contents)
    print_to(out, document(body, contents, pages))
    if find_pages(out, contents) != pages:
        sys.exit("The titles moved between the two layouts: the contents would be wrong.")
    if "--cover" in sys.argv:
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "150", "-png", "-singlefile", str(out), str(ASSETS / "cover")], check=True)
    print(f"Wrote {out}: {len(contents)} titles in the contents, all on the page given.")


if __name__ == "__main__":
    main()
