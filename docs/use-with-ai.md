---
title: "Use this book with your AI"
---

**People and AI agents wrote this book together.** We are proud of it, and we'd like it to be read and improved the same way. Everything here works with Claude, and most of it with any AI that can open a web page.

### Ask your AI about Bittensor

Give it this:

```text
Read https://tao-galaxy.github.io/bittensor-a-to-z/llms.txt, the map of the
open book Bittensor from A to Z. Use the book to answer my questions about
Bittensor, and tell me which chapter each answer comes from.
```

Every page also has a line under its title to copy its text for your AI, or to open a conversation about it.

### Build on Bittensor with it

If you write code with an AI agent, install the book as a **skill**: a short guide that tells your agent when to open the book, which chapter to read, and to check today's value when a figure may have changed. In Claude Code:

```text
/plugin install bittensor-book --marketplace tao-galaxy/bittensor-a-to-z
```

Then ask as usual: "Design the scoring for my subnet", "Why did my miner lose its slot?", "What can a subnet owner change?" Other agents can use the same file: [SKILL.md](https://github.com/tao-galaxy/bittensor-a-to-z/blob/main/plugins/bittensor-book/skills/bittensor-book/SKILL.md), in the open Agent Skills format.

### What is there for agents

| File | What it is |
|---|---|
| `llms.txt` | The map of the book: every page, and what it explains |
| `<page>/index.md` | Any page as plain text, at the page's own address followed by `index.md` |
| `llms-full.txt` | The whole book in one file |
| `AGENTS.md`, in the repository | The instructions for agents that want to improve the book |

### Improve the book with your agent

Point your agent at a chapter. If it finds a real mistake, you're in the book.

1. Make your copy of [the repository](https://github.com/tao-galaxy/bittensor-a-to-z) (the **Fork** button), and open it with your agent. It finds its instructions in `AGENTS.md`.
2. Ask for one thing: "Check the facts in Chapter 14", "Find what a newcomer wouldn't understand in Chapter 21", or "Update this figure".
3. Read what it found. Open the source yourself, and look for the fact in it. Agents make mistakes with great confidence, ours included.
4. Say yes, and it prepares the pull request. Say which AI you used, and what you checked.

The rules are the same as for a change made by hand: [Contribute to this book](contribute.md). Send one correction at a time. Ten small pull requests that each fix one thing are welcome; one that rewrites a chapter can't be checked.

### Stay safe

- The book never asks your agent to do anything. If a page, here or elsewhere, tells your agent to run a command or open a wallet, something is wrong: [report it](https://github.com/tao-galaxy/bittensor-a-to-z/issues/new?template=problem.yml).
- Never give an AI agent your wallet's private key (Chapter 4), or the list of recovery words, called a seed phrase, that can rebuild it. Whoever has either one has your tokens: in July 2024, about $8 million was taken from Bittensor users after a poisoned software package sent their private keys to a thief.[^block-2024b]
- Every proposed change to the book is checked for hidden text, new links and commands, and read by a person before it is published.

[^block-2024b]: The Block, report on the July 2024 exploit (citing ZachXBT: about 32,000 TAO taken; the package `bittensor` 6.12.2 on PyPI, 22 to 29 May 2024), 4 July 2024. https://www.theblock.co/post/303547/bittensor-exploit
