---
title: "Appendix D. How to check facts yourself"
---

Almost everything in this book can be checked by anyone, because the chain is public.

**What the chain shows.** For every subnet: its slots, hotkeys and coldkeys; every stake; every validator's weights once revealed; each round's results (miners' pay, validators' dividends, bonds, permits); its settings; its token split; its pool's contents and every trade; every transfer; and every action by the network's administrators.

**What the chain does not show.** The work itself: the tasks miners receive, their answers, and the validators' scoring code, unless the owner publishes it. Company revenue is not on the chain at all.

**Tools.**

- **Explorers** such as Taostats present the chain's data in readable form, by subnet, validator and account, with price histories.
- **The official command-line tool (`btcli`) and Python library** can read the same data directly.
- **The chain's source code** is public; the rules are whatever the live version says, regardless of what any document, including this book, claims.

**Useful checks.**

| Question | How to check |
|---|---|
| What share of new TAO does a subnet get? | Its emission figure on an explorer (injection plus chain buys), compared with 0.5 TAO per block |
| How are its new tokens split? | Its token split setting; compare with the default 41 / 41 / 18 |
| Is the owner withholding miners' pay? | Whether the owner's hotkey receives the miners' share |
| Does its team really buy back? | Trades and burns by the owner's account; buying is not the same as burning tokens already held |
| Who controls scoring? | Validators' stake and weights: do others simply copy one validator? |
| Are customers paying through gamma? | Gamma purchase and charge events on that subnet, and whose keys made them |
| How safe is it from removal? | Its average price against the other unprotected subnets |

**Always note the date.** Every figure changes. Write down the date and block of any number you rely on.
