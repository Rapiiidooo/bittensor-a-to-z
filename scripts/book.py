"""The book as data: what the site, the PDF and the checks all read.

The text is in docs/<slug>.md, one file per page. The order of the pages, the
Parts and their introductions are in book/book.json. Everything else (counts,
previous and next, the menu) is worked out from those two.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
TITLE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.M)
FENCE = re.compile(r"^```.*?^```[ \t]*$", re.M | re.S)
NOTE_DEFINITION = re.compile(r"^\[\^([^\]]+)\]:[ \t]*(.*)$", re.M)
NOTE_REFERENCE = re.compile(r"\[\^([^\]]+)\](?!:)")


class Page:
    def __init__(self, slug: str, part: str | None):
        self.slug, self.part = slug, part
        self.path = DOCS / f"{slug}.md"
        self.source = self.path.read_text(encoding="utf-8") if self.path.is_file() else ""
        head = FRONT_MATTER.match(self.source)
        title = TITLE.search(head.group(1)) if head else None
        self.title = title.group(1) if title else ""
        self.text = self.source[head.end():] if head else self.source
        prose = FENCE.sub("", self.text)
        self.definitions = NOTE_DEFINITION.findall(prose)
        self.notes = dict(self.definitions)
        # Labels in the order a reader meets them, each once.
        self.references = list(dict.fromkeys(NOTE_REFERENCE.findall(NOTE_DEFINITION.sub("", prose))))

    @property
    def body(self) -> str:
        """The text without its source notes. An example inside a ``` block stays."""
        out, end = [], 0
        for block in FENCE.finditer(self.text):
            out += [NOTE_DEFINITION.sub("", self.text[end:block.start()]), block.group(0)]
            end = block.end()
        return "".join(out + [NOTE_DEFINITION.sub("", self.text[end:])]).strip()


BOOK = json.loads((ROOT / "book" / "book.json").read_text(encoding="utf-8"))
PAGES = [Page(slug, part["title"]) for part in BOOK["parts"] for slug in part["pages"]]
