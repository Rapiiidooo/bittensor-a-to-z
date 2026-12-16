---
title: "Appendix F. Key resources for newcomers"
---

These are the places worth knowing when you start. Each was checked and working on 11 December 2026. The right column says what to be careful about: no single source is complete or always up to date, and on a network that changes this often, the live chain is the final word.

**A suggested path.** Read this book's Parts I to III. Then read the official documentation's concepts pages. Then pick one subnet you find interesting and look it up on Taostats: its token's price, its split, its validators. Finally, follow the release notes to see what changes next.

### To learn

| Resource | Where | What it is for | Be careful |
|---|---|---|---|
| Bittensor documentation | bittensor.com/docs | The official reference: concepts, guides, every setting and transaction. Start with the "Concepts" pages. | Some pages lag the chain; in November 2026 one still gave new subnets about six months of protection, against 60 days on the chain. |
| Learn Bittensor | learnbittensor.org | A beginner site that assumes no prior knowledge, with guides and a subnet directory. | Not checked for accuracy for this book. |
| Learn Bittensor developer guides | guides.learnbittensor.org | Gentler explanations of how new tokens are created and shared, Yuma Consensus, weight copying and fees. | Older than the official documentation; where figures differ, prefer bittensor.com/docs. |
| The whitepaper | bittensor.com/whitepaper (original: arxiv.org/abs/2003.03917) | The founding idea: AI models rating each other and being paid in a token for being useful. | Written in 2020, before subnets, subnet tokens and almost everything in Chapter 23's history table. |

### To look at the chain

| Resource | Where | What it is for | Be careful |
|---|---|---|---|
| Taostats | taostats.io | The main explorer: every subnet, wallet, validator, block and transaction, with price histories and staking tools. | Some derived figures need care; for example, "recycled" amounts count registration fees, not buybacks. |
| Taostats documentation | taostats.io/docs | Plain explanations of how emission and consensus work, and a tracker of protocol changes. Also documents Taostats' data service, which needs a key. | Explanations are Taostats' own reading of the rules. |
| TaoMarketCap | taomarketcap.com | A second explorer, useful to cross-check figures from Taostats. | Not checked against the chain for this book. |
| taopill | taopill.ai | Revenue reported by subnet companies, and their token buybacks on the chain. | Company revenue is self-reported and unverified, as taopill itself says. Buybacks can be checked on the chain. |

### To follow changes

| Resource | Where | What it is for | Be careful |
|---|---|---|---|
| Release notes | bittensor.com/releases | A plain summary of what each software upgrade changed. | Status labels go stale (some versions were live while still marked "upcoming"), and some version numbers never ran on the chain. Check the live version on Taostats. |
| Jacob Steeves (Const) on X | x.com/const_reborn | Where many changes are first announced and argued for. | These are statements, not code; at least once, on gamma, his description differed from the code. |
| The TAO Daily | taodaily.io | News on TAO and individual subnets. | Secondary journalism; some articles are undated. |

### To build

| Resource | Where | What it is for | Be careful |
|---|---|---|---|
| The chain's code (subtensor) | github.com/RaoFoundation/subtensor | The code that actually runs, with the command-line tool, the Python library and the documentation in one place. When the documentation and the code disagree, the code wins. | The newest code may be ahead of what is live; read the version that matches the chain. The older separate repositories for the library and the command-line tool were archived in July 2026. |
| Release history | github.com/RaoFoundation/subtensor/releases | Every software release with the changes it contains, back to May 2024. | A release's date is not the day it went live on the chain. |

### To meet people

| Resource | Where | What it is for | Be careful |
|---|---|---|---|
| Bittensor Discord | The "Discord" link on bittensor.com | Subnet channels, help for developers, and announcements. About 48,800 members in December 2026. | Join only through the link on bittensor.com, never through an invitation sent to you. |

### Staying safe

- **Install software only from official links** (the documentation and the code repository above). In July 2024, about $8 million was stolen from users who had installed a tampered copy of Bittensor's own software package (Chapter 23).
- **Never share your coldkey's private key**, or the list of words most wallets use to back it up, with anyone, and never type them into a website. No genuine support person will ask for them (Chapter 4).
- **Check before you trust a figure.** Any number in a post, an article or this book can be checked on the chain; note its date.
