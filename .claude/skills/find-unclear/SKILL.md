---
name: find-unclear
description: Read one chapter as a newcomer who knows nothing about Bittensor or crypto, and find the passages that lose them. Use when asked to review clarity, simplify or improve the writing of a chapter.
---

# Find what is unclear

1. Read the chapters before this one in `book/book.json`'s order, at least their summaries, so you know what the reader has been told.
2. Read the chapter once, from the top, knowing only that. Stop at each sentence that needs something not yet explained, has two possible meanings, or has to be read twice.
3. For each stop, write what the reader would think, and the smallest change that fixes it. Prefer a shorter sentence or an example to a longer explanation.
4. Keep the facts, the dates and the notes exactly as they are. A clearer sentence that says something slightly different is an error.

Report the five most important, worst first, with the sentence before and after. Then ask which ones to change, run `python3 scripts/check_text.py`, and use `prepare-pull-request`.
