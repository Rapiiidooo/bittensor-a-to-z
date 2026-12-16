---
name: prepare-pull-request
description: Check a change to the book and prepare its pull request for the person to approve. Use when a change is ready, or when asked to send, submit or propose it.
---

# Prepare a pull request

1. Look at the whole difference (`git diff`). One subject only: put anything else aside for another pull request. Nothing off limits in `AGENTS.md`.
2. Every new or changed fact has a note with a source you opened, and the date you read it. A shared note is the same on every page that has it.
3. Run `python3 scripts/check_text.py`. Fix what it says.
4. Ask the person:
   - Is the passage about their own subnet, company or investment?
   - Do they want to be named in `docs/contributors.md`, and how? Add their line if so, with the AI used if they like.
5. Show them the difference in plain words, the sources, and the text of the pull request, following `.github/PULL_REQUEST_TEMPLATE.md`. Say which AI was used and what they checked themselves. Don't write that they checked something they didn't.
6. Wait for their yes. Then push a branch to their fork and open the pull request: `gh pr create --repo tao-galaxy/bittensor-a-to-z`. Without `gh`, give them the link to open it in the browser.
