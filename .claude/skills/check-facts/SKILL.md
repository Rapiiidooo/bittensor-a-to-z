---
name: check-facts
description: Check the facts of one chapter of the book against their sources and today's chain, and list what is wrong or out of date. Use when asked to check, verify, fact-check or update a chapter or a claim.
---

# Check the facts of a chapter

Work on one chapter at a time. If none was named, ask which.

1. Read `docs/contribute.md` and the chapter. List its checkable claims: numbers, dates, rules, quotes, who can do what.
2. For each claim, open the source in its note. Does it say what the book says? If the source can't be opened, look for a better one.
3. For claims that can change (limits, fees, shares, what is live), find today's value: Bittensor's documentation and release notes, the chain's code, or the chain through Taostats (`https://taostats.io/docs`; its API needs the person's own key, in an environment variable, never in a file here). Many settings can be read without a key from a public node of the chain.
4. Sort what you find:
   - **Wrong:** it was not true on the date the book gives.
   - **Out of date:** true then, different now. The fix keeps the old date or gives the new value with its new date.
   - **Weak source:** true, but the note doesn't support it.
   - **Could not check:** say why, for example no API key. Don't guess, and leave the claim in the book.
5. Try to prove yourself wrong on every "wrong" and "out of date": is it the same quantity, the same unit, the same date?

Report a short table: the sentence, the problem, the correct value, the source with its link and date. Then ask which ones to fix. Make each fix small, run `python3 scripts/check_text.py`, and use `prepare-pull-request`.

A chapter with no errors is a good result. Say so, and don't invent small ones.
