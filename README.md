# Bittensor from A to Z

The website of the book *Bittensor from A to Z*, published by taogalaxy:
**https://tao-galaxy.github.io/bittensor-a-to-z/**

Anyone can read the whole book online, with no sign-up, or download the PDF.

## What is in this repository

| Path | What it is |
|---|---|
| `docs/<slug>.md` | The pages of the book, one per chapter or appendix: this is the book's only master copy |
| `book/book.json` | The edition, the Parts and their introductions, and the order of the pages |
| `docs/index.md` | The landing page. Its `%%slots%%` are filled from `book/book.json` by `hooks.py` |
| `docs/assets/` | The cover, the PDF, the share card, the favicon, taogalaxy's symbol and the fonts |
| `hooks.py` | Builds the menu, the landing page's contents and each page's description from `book/book.json`, and names the cells of long tables so a phone shows them as cards |
| `overrides/main.html` | Page titles, share tags, the publisher bar, the part's name above each title, and the links under each page |
| `overrides/partials/header.html` | The theme's top bar with taogalaxy's logo, linking to taogalaxy.com |
| `docs/stylesheets/book.css` | The look: taogalaxy.com's colours and fonts, reading width and size, diagrams |
| `scripts/check_text.py` | Checks the text: titles, source notes, page list. Runs first, on every pull request |
| `scripts/build_pdf.py` | Builds the PDF from the same pages as the site |
| `scripts/book.py` | Reads the pages and `book/book.json` for the scripts above |
| `scripts/check_site.py` | Checks the built site; publishing stops if it fails |
| `tools/make_images.py` | Makes the share card, the favicon, the bar's symbol and the arrow font, from the landing page's repository (read only) |

The text is edited here, in `docs/`, and nowhere else. Every pull request is
built and checked; merging one publishes it on the site.

## Publishing a new edition

The site always shows the latest text. The PDF is rebuilt for each edition:

1. Set the edition and the date of the facts in `book/book.json`, and the
   edition words in `mkdocs.yml` (`copyright`, `site_description`),
   `overrides/main.html` (titles, `bookEdition`, `datePublished`) and
   `tools/make_images.py`.
2. Run `python3 scripts/build_pdf.py --cover`, then
   `python3 tools/make_images.py`. For a PDF under a new name, change
   `extra.pdf` in `mkdocs.yml` first; keep the older PDFs in `docs/assets/`, so
   links people already shared keep working.
3. Open a pull request with the result.

## Building locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/check_text.py
.venv/bin/mkdocs build --strict && .venv/bin/python scripts/check_site.py
.venv/bin/mkdocs serve    # http://127.0.0.1:8000
```

## Hosting

GitHub Pages serves the site from this repository, at
`https://tao-galaxy.github.io/bittensor-a-to-z/`, the address set as `site_url`
in `mkdocs.yml`. To move it to `book.taogalaxy.com`: add a CNAME record
`book` → `tao-galaxy.github.io` in the taogalaxy.com DNS zone, set the custom
domain in the repository's Pages settings, and change `site_url`. GitHub then
redirects the old addresses to the new one.
The site sets no cookies, has no analytics and loads nothing from other
websites. It collects no personal data.

## Licence

The book, its text and the PDF are © 2026 taogalaxy, published under the
[Creative Commons Attribution 4.0 licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
Quotations from third parties remain the property of their authors.
The fonts are Geist and Geist Mono, taogalaxy.com's, under the SIL Open Font
Licence (`docs/assets/fonts/LICENSE-Geist.txt`), and, for two diagram arrows
Geist Mono lacks, part of DejaVu Sans Mono, under its own free licence
(`docs/assets/fonts/LICENSE-DejaVu.txt`).
