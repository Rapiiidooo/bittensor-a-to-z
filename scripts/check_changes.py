"""Point a reviewer at what could harm a reader, or a reader's AI agent.

    python3 scripts/check_changes.py <commit the change starts from>

People's agents read this book, and some of them can run commands. So for each
pull request this lists every new link to a site the book didn't use before,
every new command, and every change to a file that agents follow. It blocks
nothing: a person decides. Hidden text is refused by check_text.py.
"""
import os
import re
import subprocess
import sys
from urllib.parse import urlparse

URL = re.compile(r"https?://[^\s<>)\]\"'`]+")
COMMAND = re.compile(r"(?<![\w-])(sudo|curl|wget|pip3?|pipx|uvx?|npm|npx|pnpm|yarn|brew|apt(-get)?|docker|bash|sh|powershell|chmod|btcli|git clone|"
                     r"eval|/plugin|claude mcp)(?=\s+[\w./~$-])")
FOLLOWED = re.compile(r"^(AGENTS\.md|CLAUDE\.md|\.claude/|\.claude-plugin/|plugins/|\.github/|scripts/|hooks\.py|overrides/|requirements\.txt|mkdocs\.yml)")


def git(*arguments: str) -> str:
    return subprocess.run(["git", *arguments], capture_output=True, text=True, check=True).stdout


def main() -> int:
    base = git("merge-base", sys.argv[1], "HEAD").strip()
    known = {urlparse(url).netloc.lower() for url in URL.findall(git("grep", "-hoE", "https?://[^ )>]+", base, "--", "docs", "README.md"))}
    notes, file, line = [], "", 0

    def note(title: str, text: str) -> None:
        notes.append((title, file, line, text))

    for row in git("diff", "--unified=0", "--no-color", base, "HEAD").splitlines():
        if row.startswith("+++ "):
            file = row[6:] if row.startswith("+++ b/") else ""
        elif row.startswith("@@"):
            line = int(re.search(r"\+(\d+)", row).group(1)) - 1
        elif row.startswith("+") and file:
            line += 1
            if not file.endswith((".md", ".json", ".yml")):
                continue
            for url in URL.findall(row):
                if urlparse(url).netloc.lower() not in known:
                    note("New site", url)
            if file.endswith(".md") and (command := COMMAND.search(row)):
                note("Command", row[1:].strip()[:160] if len(row) < 400 else f"… {command.group(0)} …")

    changed = git("diff", "--name-only", base, "HEAD").split()
    line = 1
    for file in (name for name in changed if FOLLOWED.match(name)):
        note("Followed by agents, or runs on our side", "read every line of this file's change")
    for file in (name for name in changed if name == "docs/preface.md"):
        note("Signed text", "only its author changes the preface")
    for file in (name for name in changed if name.startswith("docs/chapter-23-")):
        note("Names people", "this chapter tells the story of conflicts: check that each claim about a person has strong sources")

    report = ["## What to look at closely", ""]
    if notes:
        report += ["| | File | |", "|---|---|---|"]
        report += [f"| {title} | `{name}:{number}` | {text.replace('|', chr(92) + '|').replace('<', '&lt;')} |" for title, name, number, text in notes]
    else:
        report.append("No new site, no command, and no change to a file that agents follow.")
    print("\n".join(report))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            summary.write("\n".join(report) + "\n")
        for title, name, number, text in notes[:40]:
            clean = text.replace("%", "%25").replace("\r", "").replace("\n", " ")
            print(f"::warning file={name},line={number},title={title}::{clean}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
