---
title: "Chapter 11. Who sets the rules"
---

**What you will learn:** who writes and changes Bittensor's rules, what powers they hold, and how often the rules change.

### The rules live in the chain's software

Bittensor's rules (how many subnets are allowed, how new TAO is shared, how pay is calculated) are written in the software that every copy of the chain runs. Changing a rule means upgrading that software or, for settings the software leaves adjustable, a decision by the network's administrators. Upgrades are numbered: on 16 November 2026 the live version was number 490, in place since 10 November; by 10 December it was 502.[^runtime][^bt-releases]

### Who maintains the software

The chain's software is developed in the open: anyone can read it and propose changes. Releases are prepared by Bittensor's core developers. In November 2026, an upgrade went live only after two approvals: one from an automated release process and one from a small group of key holders, called the **triumvirate**.[^release-489]

### The administrators' switches

Some powers are reserved for the network's administrators. They act through a key that the software calls "root", but it is not the root of Chapter 9: root's stakers and validators have no say over these switches. The administrators control:

- a few subnet settings that owners cannot change, such as the share of stake that counts as a majority in Yuma Consensus;
- a **per-subnet switch** that stops a subnet from receiving new TAO, in which case its share goes to the other subnets. It was used 284 times between June and mid-November 2026;[^ts-switch]
- the switches that control **gamma**, the on-chain payment system (Chapter 10).

### The rules change often

Rules that seem fundamental have changed several times in a short period. The chain has run 192 versions of its software between its first block in March 2023 and December 2026, roughly one a week.[^ts-runtime-hist] Most versions are small, but some rewrote how the whole economy works. How new TAO is shared between subnets alone changed three times between late 2025 and July 2026 (Chapter 14). Anyone building on Bittensor should expect the rules to keep moving, and should read the current version rather than rely on older explanations, including this book's. Chapter 23 tells the history of these changes, and the crises that came with them, once the rest of the economy has been explained.

### Towards decentralisation

According to Crypto Briefing, Const published a plan in June 2026 to fully decentralise Bittensor within about eighteen months: more competition among validators, two-way liquidity pools, conviction-weighted voting, and changes to how new TAO is shared. The plan's own text could not be found. Separately, the official documentation says that block production will open to stakers "within roughly the next year". In November 2026 none of this was live.[^cryptobriefing][^docs-chain]

### In practice

The administrators' powers are used, not just held. On 22 June 2026 they stopped new TAO to 59 subnets in 78 minutes, and on 9 September they switched every subnet back on (Chapter 23 tells the story). Every use of their switches is recorded on the chain and visible on Taostats; the reasons are not.[^ts-turmoil]

### A misconception to avoid

*"Bittensor's rules are fixed, like Bitcoin's."* They are not. Bittensor's rules are upgraded frequently, by a small group, and important mechanisms have changed several times within a year.

### Summary

- Bittensor's rules are written in the chain's software and change through numbered upgrades (version 490 live on 16 November 2026) or, for adjustable settings, decisions by the administrators.
- Upgrades are prepared by the core developers and, in November 2026, required approval from a small group of key holders (the triumvirate).
- The administrators hold a few network-wide switches, including one that can stop a subnet's new TAO. Their key is called "root" in the software but is not the staking subnet of Chapter 9.
- Core rules change often, roughly one software version a week since 2023; always check the current version. Chapter 23 tells the history.
- A plan to decentralise within about eighteen months was published in 2026 and was not yet live in November 2026.

### What comes next

Part III introduced everyone in Bittensor's economy and who sets its rules. The next question is how the money moves between them. Part IV follows it: how TAO is created, how each subnet's token and market work, how the network decides each subnet's share of new TAO, how each subnet splits its own tokens, and how the whole flow looks for WeatherNet, in numbers.

[^runtime]: Taostats runtime history (software versions and their dates); Taostats documentation, "How emission works"; subtensor version 490, `coinbase/subnet_emissions.rs`.

[^bt-releases]: Bittensor release notes index (versions 493, chain 20 November 2026; 494, chain 23 November; 498, chain 3 December; 502, chain 10 December), read 11 December 2026. https://www.bittensor.com/releases

[^release-489]: Subtensor release notes, version 489, 10 November 2026 (two-of-two deployment approval). https://github.com/RaoFoundation/subtensor/releases

[^ts-switch]: Taostats event index, root's per-subnet TAO switch (284 `SubnetEmissionEnabledSet` events, 7 June to 16 November 2026), and chain storage read 16 November 2026.

[^ts-runtime-hist]: Taostats, chain runtime-version history (`/v1/network/runtime-version/history`): 192 software versions from block 0 (20 March 2023) to block 9,695,241, read 11 December 2026. https://taostats.io

[^cryptobriefing]: Crypto Briefing, report on Bittensor's 18-month decentralisation roadmap, 22 June 2026. https://cryptobriefing.com/bittensor-decentralization-roadmap-18-months/

[^docs-chain]: Bittensor documentation, "Chain consensus" (https://www.bittensor.com/docs/concepts/chain-consensus) (Proof of Authority today; Proof of Stake planned "within roughly the next year").

[^ts-turmoil]: Taostats chain records read 11 December 2026: events (`/v1/events`: balance transfers in July 2024; block times around block 5,611,658 on 20 May 2025; the administrators' subnet emission switch, 287 uses from 7 June to 6 December 2026, including 59 switch-offs between 15:05 and 16:23 UTC on 22 June 2026 and a general switch-on on 9 September 2026), subnet ownership history (`/v1/subnets/owners`: subnets 3, 39 and 81 on 9 April and 14 August 2026; subnet 67 on 3 January 2026), signed transactions and stake events (`/v1/extrinsics`, `/v1/subnets/stake-events`: the owner keys of subnets 3, 39 and 81 asking to move on 29 March and 4 April 2026 and moving on 9 April; their tokens sent to one wallet at 22:08–22:10 UTC and sold there between 22:55 and 23:21 UTC for 37,202 TAO) and pool histories (`/v1/subnets/pools/history`).
