"""Check the book's text before it is built. Fast, and needs nothing installed.

    python3 scripts/check_text.py

It fails (exit code 1), saying where and what to do, if:
  - a page has no title, or is missing from book/book.json, or the reverse;
  - a note is used but not written, or written but never used;
  - a note that appears on several pages has a different text on one of them;
  - a diagram's ``` fence is opened and never closed;
  - a page, or a file that agents follow, holds text a reader can't see:
    invisible characters, a comment, a link's tooltip, or an active HTML tag.
"""
import re
import sys
from collections import defaultdict

from book import DOCS, FENCE, PAGES, ROOT

# Characters that take no space, or that reorder the text around them.
INVISIBLE = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\U000e0000-\U000e007f]")
HIDDEN = re.compile(r"<!--|<\s*(script|iframe|object|embed|style|link|meta|form|details|img|svg)\b|\b(style|hidden|aria-hidden|on\w+)\s*="
                    r"|^\s*\[(?!\^)[^\]]+\]:|\]\([^)\s]+\s+[\"'(]", re.I)


def hidden_text(problems: list) -> None:
    agents = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md", *ROOT.glob(".claude/**/*.md"), *ROOT.glob("plugins/**/*.md")]
    for path in [*(page.path for page in PAGES if page.source), *agents, DOCS / "index.md", ROOT / "README.md", ROOT / "CONTRIBUTING.md"]:
        if not path.is_file():
            continue
        name, text = path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), 1):
            if found := INVISIBLE.search(line):
                problems.append(f"{name}:{number}: an invisible character (U+{ord(found.group()):04X}). Delete it, or type the line again.")
        if path.parent == DOCS and path.stem != "index":
            # Kept line by line, so that the numbers stay right; examples in ``` blocks are shown as they are.
            shown = FENCE.sub(lambda block: "\n" * block.group(0).count("\n"), text)
            for number, line in enumerate(re.sub(r"`[^`\n]*`", "", shown).splitlines(), 1):
                if HIDDEN.search(line):
                    problems.append(f"{name}:{number}: this hides text from the reader, or runs something. Pages are plain Markdown: remove it.")


def main() -> int:
    problems = []
    listed = {page.slug for page in PAGES}
    for path in sorted(DOCS.glob("*.md")):
        if path.stem != "index" and path.stem not in listed:
            problems.append(f"docs/{path.name}: not listed in book/book.json, so it is in no menu. Add it there.")

    texts = defaultdict(lambda: defaultdict(list))
    for page in PAGES:
        name = f"docs/{page.slug}.md"
        if not page.source:
            problems.append(f"{name}: listed in book/book.json, but the file is missing or empty.")
            continue
        if not page.title:
            problems.append(f'{name}: no title. The file must start with ---, title: "...", ---.')
        if page.text.count("\n```") % 2:
            problems.append(f"{name}: a diagram's ``` line is opened and never closed.")
        labels = [label for label, _ in page.definitions]
        for label in sorted({label for label in labels if labels.count(label) > 1}):
            problems.append(f"{name}: the note [^{label}] is written twice.")
        for label in page.references:
            if label not in page.notes:
                problems.append(f"{name}: [^{label}] is used, but its source is not at the end of the page. "
                                f"Add a line starting with [^{label}]: there.")
        for label in page.notes:
            if label not in page.references:
                problems.append(f"{name}: the note [^{label}] is written but never used in the text.")
            texts[label][page.notes[label].strip()].append(name)

    hidden_text(problems)
    for label, versions in texts.items():
        if len(versions) > 1:
            places = " / ".join(", ".join(names) for names in versions.values())
            problems.append(f"the note [^{label}] appears on several pages with different texts: {places}. "
                            "Make them the same, or give one a new label.")

    if problems:
        print(f"{len(problems)} problem(s) in the text:")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print(f"Text checked: {len(PAGES)} pages, {len(texts)} different notes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
