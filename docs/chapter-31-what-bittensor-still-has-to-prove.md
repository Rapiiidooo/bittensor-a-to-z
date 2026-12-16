---
title: "Chapter 31. What Bittensor still has to prove"
---

**What you will learn:** how far Bittensor's bet had got by November 2026, measured against the three problems set out in Chapter 1, and how it compares with the way leading AI is built today.

Chapter 1 described Bittensor as a labour market that asks nobody's permission: anyone can compete, the work is judged on its results, and the network pays by its own rules. It also named three problems that such a market has to solve: measuring the work, stopping cheats, and paying with real money in the end. After thirty chapters, each can be given a provisional answer, as of November 2026.

### Measuring the work: workable where the work is easy to check

Where the work can be checked without anyone's opinion, Bittensor has found ways to measure it: testing the hardware, running the work again, or applying an exact test (Chapter 22). In November 2026, subnets relying mainly on one of those three checks received about 70% of all new TAO (hardware tests alone about 45%). Fresh tasks scored against a reference took about 22%, and waiting for reality or counting real usage about 8%. Subnets relying on a judge, or with no credible check, received about 2% between them.[^census] The census shows where the money went, not why: the largest subnets rent out computers, which are easy to test, and it cannot say whether checkable work attracts the money or the money attracts subnets to checkable work. Either way, work whose quality needs a judge is the part of the problem Bittensor has not yet shown it can pay for.

### Stopping cheats: managed, not solved

The chain limits what a single dishonest validator can do. Yuma Consensus trims scores that are more generous than the majority would give: in the worked example of Chapter 21, an illustration rather than a measurement, a dishonest validator with a quarter of the stake received about 7% of validators' pay. Commit-reveal makes copied scores out of date. But the chain never sees the work itself (Chapter 22), so the real defence lies in each subnet's own software, and miners keep looking for gaps: ORO published an account of how its miners abused its incentive mechanism and how it stopped them.[^oro-blog] Some newer rules give up the protection of the majority altogether: under Null consensus, used by five subnets in November 2026, a single participant sets all of the miners' pay.[^code-epoch] How well cheating is contained depends, in the end, on each owner.

### Paying with real money: not yet

This is the problem the bet stands or falls on, and in November 2026 it was the furthest from solved. The network's new TAO was worth about $249 million a year. The only public revenue figures, listed for seven subnets in mid-November, came to about $53.6 million a year: the new TAO was worth about 4.6 times that, and about 9.6 times what teams spent buying back their tokens.[^calc] The comparison is not like for like: other subnets with paying customers published no figures, so the true ratio is lower, by an amount nobody outside can measure. Among the seven, only Lium's and Almanac's revenue came close to the value of their own share of new TAO, at about 0.9 and 0.8 times; for the other five it ran from about 0.1 to 0.6.[^success] Gamma, the on-chain way for customers to pay, recorded about $45,600 of charges in its first week, nearly all in one payment: too short a record to show a trend.[^ts-gamma] Most participants are still paid in newly created tokens, whose value rests more on expectations of future revenue than on present revenue.

### A fourth test: who holds the power

Chapter 1 did not list it, but the history of Chapter 23 adds a fourth test. A network that asks nobody's permission to compete still had, in November 2026, a small group approving its upgrades, a fixed set of approved operators producing its blocks, and administrators able to switch off any subnet's new TAO.[^release-489][^docs-chain][^ts-switch] Most of the crises told in Chapter 23 turned on that power. A plan to decentralise within about eighteen months has been reported, but none of it was live.[^cryptobriefing]

### Bittensor and the way AI is built today

| | A leading AI company | Bittensor, November 2026 |
|---|---|---|
| Who does the work | Employees and contractors it chooses | Anyone who pays a small fee to compete |
| Who decides what gets built | Its managers and investors | Each subnet's owner sets the task; market prices decide which subnets receive new TAO |
| How the work is paid | Salaries, from investors' money and revenue | New tokens, by a public formula; customer revenue for a few subnets |
| Who sets the rules | The company | The chain's software, upgraded with a small group's approval; administrators hold switches |
| What outsiders can check | What the company chooses to publish: reports, test results, sometimes the model itself | Every stake, score and payment on the chain, and the code of most large subnets[^codesurvey] |

The comparison is not a race that one side must win. In this book's view, a useful parallel is Bitcoin and central banks. Bitcoin did not make central banks disappear; it offered money that runs on different rules, for those who want those rules. If Bittensor succeeds, it will probably be in a similar way: not by replacing the companies that build leading AI, but as a different way to organise and pay for useful work, open to anyone, judged on results and paid by code. It has not shown that yet. Whether it can depends on the third problem above: whether people outside Bittensor pay for what it produces. The five questions at the end of Chapter 30 are the way to follow it.

### Summary

- **Measuring the work:** workable where work can be checked without anyone's opinion (about 70% of new TAO went to subnets checked by hardware tests, recomputation or exact tests); work that needs a judge received very little.
- **Stopping cheats:** managed, not solved. The chain limits dishonest validators, but the defence against gamed tasks sits in each subnet's own software.
- **Paying with real money:** not yet. New TAO was worth about 4.6 times the revenue published for seven subnets; unpublished revenue would lower that ratio by an unknown amount.
- **Who holds the power:** in November 2026, a small group still approved upgrades and the administrators held switches over every subnet's new TAO.
- At best, Bittensor is an alternative way to organise and pay for work, not a replacement for AI companies; whether it becomes one depends on outside customers.

### What comes next

The appendices collect what a reader needs to keep at hand: a glossary, the key numbers with their dates, the common misconceptions, how to check facts yourself, and the sources.

### Over to you

This book described Bittensor as it stood in November 2026. Parts of it will be out of date by the time you read them, and some may have been wrong from the start. If you know which, you know something the next reader needs. This book is open: [correct it, or improve it](contribute.md).

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.

[^oro-blog]: ORO (subnet 15), "How we stop miners from abusing our incentive mechanism". https://oroagents.com/blog/how-we-stop-miners-from-abusing-our-incentive-mechanism

[^code-epoch]: Subtensor version 490, `epoch/run_epoch.rs` (Yuma Consensus and Null consensus); Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions) and "Null consensus" (https://www.bittensor.com/docs/guides/null-consensus).

[^calc]: Calculation by the author from the figures cited in the same passage.

[^success]: Study of successful and failed subnets, made during the research for this book on 17 November 2026 from Taostats pool histories (from March 2025), taopill, Const's posts and ecosystem press. Not published.

[^ts-gamma]: Chain events `GammaMinted` and `GammaSpent` and gamma storage, read through Taostats on 16 and 17 November 2026; subtensor version 490, `subnets/gamma.rs`.

[^release-489]: Subtensor release notes, version 489, 10 November 2026 (two-of-two deployment approval). https://github.com/RaoFoundation/subtensor/releases

[^docs-chain]: Bittensor documentation, "Chain consensus" (https://www.bittensor.com/docs/concepts/chain-consensus) (Proof of Authority today; Proof of Stake planned "within roughly the next year").

[^ts-switch]: Taostats event index, root's per-subnet TAO switch (284 `SubnetEmissionEnabledSet` events, 7 June to 16 November 2026), and chain storage read 16 November 2026.

[^cryptobriefing]: Crypto Briefing, report on Bittensor's 18-month decentralisation roadmap, 22 June 2026. https://cryptobriefing.com/bittensor-decentralization-roadmap-18-months/

[^codesurvey]: Survey of validator code in the public repositories of the 32 subnets receiving the most TAO, made during the research for this book on 17 November 2026 (30 of the 32 publish code). Not published.
