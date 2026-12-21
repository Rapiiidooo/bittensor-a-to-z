---
title: "Chapter 23. How Bittensor got here: rule changes and crises"
---

**What you will learn:** how Bittensor's rules have changed since 2020, the main conflicts and crises in its history, and what they have in common.

Chapter 11 showed who sets Bittensor's rules and how often they change. With the money (Part IV) and the inside of a subnet (Part V) explained, the history of those changes, and the fights they caused, can now be read in full.

### How the rules changed: a short history

The table lists the changes that matter most for understanding today's network. Unless stated otherwise, each date is the day the change went live on the chain, read from the chain's own record of its software versions.[^ts-runtime-hist] The chapter that explains each change is named in the table.

| When | Change | What it did |
|---|---|---|
| March 2020 | The first paper | "Yuma Rao", a pseudonym, and co-authors including Jacob Steeves (Const) describe a market where AI models rate each other and are paid in a token for being useful.[^whitepaper] |
| 2021 | Early networks | Two early networks, Kusanagi and then Nakamoto, ran. Little first-hand record survives; the usual account, from secondary sources, is that Kusanagi was halted in 2021 and replaced by Nakamoto.[^early-nets] |
| 20 March 2023 | Today's chain | The current chain, called Finney, produces its first block.[^ts-runtime-hist] |
| October 2023 | "Revolution" | Registering a subnet becomes open to anyone, and root is created; root's validators vote on how new TAO is shared between subnets.[^revolution] |
| June 2024 | Commit-reveal | Validators can hide their scores until a round ends, so others can copy only old scores (Chapter 6).[^rel-111] |
| February 2025 | Dynamic TAO ("dTAO") | Every subnet gets its own token and a pool where it trades against TAO; staking on a subnet becomes buying its token; root's vote on sharing out new TAO ends, and market prices take over (Chapters 13 and 14).[^rel-dtao] Const summed it up as "Root is dead, long live Bittensor".[^x-20250207] |
| September 2025 | 128 subnets; removal returns | The number of subnets is capped at 128 and each new subnet replaces the lowest-priced unprotected one; a subnet can run several competitions (Chapters 19 and 22).[^rel-320] |
| November 2025 | "TaoFlow" | Each subnet's share of new TAO follows the net amount of TAO staked into it (Chapter 14).[^rel-334] |
| 15 December 2025 | First halving | New TAO per block falls from 1 to 0.5, from 7,200 to 3,600 a day (Chapter 12).[^ts-halving] |
| 23 June 2026 | Sharing by price | Shares of new TAO follow each subnet's average price, reduced for owners who withhold miners' pay (Chapter 14).[^rel-421] |
| 27 July 2026 | The gate | Subnets below a demand threshold receive almost no new TAO (Chapter 14).[^bt-v440] |
| 3 August 2026 | Root Reborn | Root's earnings stop being sold for TAO and accumulate as subnet tokens in baskets (Chapter 9).[^bt-v441] |
| 14 August 2026 | Conviction | After a subnet's first year, holders who lock enough of its token can take over its ownership (Chapter 19).[^bt-v446] |
| 7 October 2026 | Null consensus | An optional rule under which the single largest validator sets miners' pay alone (Chapter 21).[^bt-null] |
| 19 October 2026 | Owner-set split ("eTAO") | Each owner chooses, within limits, how the subnet's new tokens are divided (Chapter 15).[^bt-etao] |
| 9 November 2026 | Gamma switched on | Anyone can give up a subnet's tokens for credits to pay for its services (Chapter 10).[^bt-gamma] |

Two changes have no clear date. Registration once required solving a computing puzzle ("proof of work", as in Bitcoin) and is now bought with a TAO fee, which is recycled; and a **Senate** of the largest root validators, which could veto proposals, has been removed from the software.[^docs-validating]

The rules kept moving after this book's snapshot. By 26 November 2026 the administrators had raised the limit on subnets from 128 to 160, and new subnets were being registered under numbers 129 and up.[^ts-limit] On 16 December, 139 subnets existed, and 135 of them had started.[^ts-open] On 3 December an upgrade let gamma credits be transferred between wallets.[^bt-releases] On 15 December another added a lending module, and bets on a falling price, called shorts, were switched on the same day (Chapter 7).[^code-lending]

### Conflicts and crises

Bittensor's short history has had several public crises. The ones below have a documented record: each rests on at least two independent sources, accusations are quoted rather than stated as fact, and the chain's own records are used wherever they can confirm what happened. Much of the arguing happens in Discord and Telegram groups that cannot be searched afterwards, so this account leans towards what reached the press or X.[^turmoils]

| When | What happened | What came after |
|---|---|---|
| 2023 to 2024 | Validators copy each other's scores instead of testing miners | Commit-reveal, June 2024[^rel-111] |
| July 2024 | About $8 million stolen through a tampered copy of Bittensor's software; transfers stopped for about a week | The package was removed; the standard warning about installing software only from official sources[^block-2024b][^ts-turmoil] |
| May 2025 | The chain stops producing blocks for two and a half hours; we found no published cause | None found[^ts-turmoil] |
| November 2025 to January 2026 | Public dispute over TaoFlow, the rule that shared new TAO by net staking | The rule was replaced by sharing by price in June 2026[^x-20251204b] |
| January 2026 | Tenexium (subnet 67, known as Tenex), which offered leveraged bets on subnet tokens, collapses: its token falls 84% in a day | Its slot passes to a new owner two days later[^subnetedge][^ts-turmoil] |
| April 2026 | Covenant AI leaves Bittensor, calling its governance "decentralization theatre"; the tokens held under its three subnets' owner keys are sold for 37,202 TAO, mostly before the announcement, and the three tokens fall 52% to 63% in a day | Const announces ownership by locked commitment hours later, against "founders who rug their token holders"[^x-20260410b] |
| June 2026 | The administrators switch off new TAO to 57 subnets in one afternoon | Weekly reviews promised; every subnet switched back on in September[^hackernoon][^ts-turmoil] |
| August 2026 | Ownership of the three former Covenant subnets passes to new wallets | It happens the day conviction goes live[^x-20260814] |

Five of these are worth telling in more detail.

**July 2024: stolen keys and a frozen chain.** A tampered version of Bittensor's own software package (version 6.12.2) was placed on PyPI, the public library from which Python programs are installed. It sent users' private keys to an attacker; people who installed it between 22 and 29 May 2024 were exposed. On 2 July, about 32,000 TAO, then worth about $8 million, was taken from wallets.[^block-2024b] The Opentensor Foundation put the chain in "safe mode": blocks kept coming, but no one could move TAO. The chain's records show no transfers between late on 2 July and 10 July, apart from one.[^ts-turmoil] Const argued that "it was precisely because we had the ability to firewall the chain that we could mitigate the damage".[^x-20240703] The episode also showed that a small group could freeze transfers on the chain. Nearly three months later, Const conceded that the administrators' key "is a multi sig but it does have root privs which is dangerous -- ill admit that".[^x-20240922]

**November 2025: the TaoFlow dispute.** On 4 November 2025, the rule for sharing new TAO between subnets switched from following prices to following net staking, a rule called TaoFlow (Chapter 14).[^x-20251104] Subnets that people were leaving fell to zero new TAO.[^robin] Const listed eleven objections raised against the rule, among them that it "will death spiral low liq subs" and "kills subnet business models", answered each one, and concluded: "Inversely true statements from start to finish."[^x-20251204b] In January 2026 he said that subnets which "had a massive rise before taoflow" had underperformed, and that "this is by design".[^x-20260120] Seven months after it started, TaoFlow was replaced by sharing by price. The episode shows how much money a single rule change can move between teams.

**April 2026: Covenant AI sells and leaves.** Covenant AI ran three subnets, including Templar (subnet 3), which trained AI models across many miners. In March 2026 Templar's token nearly tripled in price, peaking on 25 March; on 9 April it was still about twice its early-March level.[^ts-turmoil] The chain's records show what happened next:

- **29 March, 07:53 to 08:02 UTC.** The owner keys of all three subnets, which had owned them since 2024 or 2025, each asked the chain to move ownership to a new wallet. The chain makes such a move wait five days (Chapter 4). The three keys asked again on 4 April.
- **9 April, 13:17 to 13:22 UTC.** The moves went through, each signed by the old owner key.
- **22:08 to 22:10 UTC.** The new owner wallets sent their holdings in the three subnets to a single other wallet.
- **22:55 to 23:21 UTC.** That wallet sold all of them, in 76 sales, for 37,202 TAO.
- **23:12 UTC.** Covenant announced on X, in a statement from its founder, Sam Dare, that it was leaving Bittensor.[^x-covenant-exit] By then 80% of that TAO had been raised, including everything from Templar.

The three tokens fell by 52% to 63% that day, and TAO itself fell about 15% within two hours.[^ts-turmoil][^block-covenant] The records do not say who held these keys, and no comment from Covenant on the sales was found.

Dare's statement gave Covenant's reasons. As reported by The Block, Covenant called the triumvirate, the small group of key holders who approve upgrades, "decentralization theatre", said Const kept "effective control" over it, and accused him of four things: suspending new TAO to its subnets, removing its moderation rights, deprecating its infrastructure, and "large, visible token sales timed to coincide with operational conflicts".[^block-covenant] Dare wrote on X, as quoted by Decrypt, that it was "centralized control with decentralized branding".[^decrypt-covenant] Const answered point by point. He denied the first charge: "I do not have the ability to suspend emissions." He said he had sold "some of my alpha holdings on his three subnets, because they were not running, and were on near 100% burn code", less than 1% of what he had invested in Covenant's teams, and that this "changed the emission the same way all buys and sells on Bittensor do". He also said he had temporarily stopped Dare from deleting other people's posts in Covenant's Discord channels.[^x-20260410] His posts did not address the charge about the triumvirate. The chain's records show the administrators' switch for stopping a subnet's TAO first being used in June 2026, two months later; under the TaoFlow rule then in force, though, any sale of a subnet's token reduced its share of new TAO.[^ts-switch]

Many in the community read the exit the other way round: a team selling its holdings after a rally and leaving buyers with the loss. CryptoSlate reported that "crypto traders and analysts widely condemned the move as a blatant extraction of value",[^cryptoslate-covenant] and the Bittensor news site Intelligence wrote that "many Bittensor ecosystem participants described the exit as a rug pull",[^intelligence-covenant] crypto slang for founders who sell out and leave buyers holding a token that collapses. Three hours after Covenant's statement, Const announced "lock-based subnet ownership" as the answer to "founders who rug their token holders".[^x-20260410b] Until then nothing in the rules stopped an owner from selling everything and leaving; the only advance sign was the request to move the owner keys, visible on the chain eleven days earlier. By the TAO involved and the fall in prices, it is the largest crisis in Bittensor's history so far.

**June 2026: 57 subnets switched off.** On 22 June 2026, in 78 minutes, the network's administrators used their switch to stop new TAO to 59 subnets, and switched two of them back on the same day.[^ts-turmoil][^hackernoon] According to Our Crypto Talk, the targets were subnets with no miners' pay or no code, and Const promised weekly reviews, "removing dead subnets and bringing back active ones on a case by case basis". Some owners said their subnets were working and that they had not been contacted beforehand.[^ourcryptotalk] The switched-off subnets' own tokens kept being created; only their share of new TAO stopped (Chapter 14).[^code-coinbase] On 9 September the administrators switched every subnet back on, then switched two off again. No reason for any switch is recorded on the chain.[^ts-turmoil]

**August 2026: holders take over a subnet.** Const's proposal, that a subnet's ownership should depend on "a team's long term economic commitment to the project" so that investors would "see long in advance if an owner has unlocked their tokens", became conviction (Chapter 19): holders who lock enough of a subnet's token can take over its ownership.[^x-20260410b] On 14 August 2026, the day conviction went live, ownership of all three former Covenant subnets passed to new wallets, and Const wrote that subnet 3 "got retaken by holders through vote".[^x-20260814][^ts-turmoil] Subnet 3 now runs as Teutonic.

### What the conflicts have in common

- **Power used quickly in a crisis, then criticised as centralisation.** The 2024 freeze, the 2026 switch-offs and Covenant's charge are the same argument: a small group can act fast, which limits damage and worries those who want a neutral network. None of these episodes took that power away; the administrators' switches have grown in number.
- **Holders bearing the cost of owners' choices.** The largest case is Covenant's exit: the tokens held under three subnets' owner keys were sold within half an hour, mostly before the announcement, and holders took the fall. Some owners stop paying miners, which the chain records (Chapter 14): the withheld pay is burned or recycled rather than kept, but holders are left funding a competition that no longer runs. The collapse of Tenexium raised the same worry, though its cause is reported only by one partly paywalled newsletter. The responses were conviction ownership, a smaller share of new TAO for subnets that withhold miners' pay (Chapter 14), and the switch-offs.
- **Changes to how new TAO is shared create losers.** The TaoFlow change was followed by a public argument; the others changed the same balance of winners and losers.
- **The one large theft came from stolen keys, not from a flaw in the chain's code.** In August 2025, GitLab reported another campaign of look-alike software packages aimed at Bittensor users.[^gitlab]

### In practice

For anyone choosing a subnet to stake in, work for or build on, these episodes suggest four checks, all visible on Taostats: whether the administrators have ever switched off the subnet's TAO; whether its owner withholds miners' pay; how much of the subnet's token the owner's wallets hold, and whether they have been selling; and whether the owner key has asked to move to a new wallet, as the Covenant subnets' keys did eleven days before their tokens were sold.

### A misconception to avoid

*"Bittensor's crises came from flaws in its code."* Mostly they did not. The one large theft came from a tampered copy of its software package that users installed, not from a flaw in the chain. Only the two-and-a-half-hour halt of May 2025 may have been technical, and no cause was published. The other crises turned on rule changes, and on who holds power over the rules and the money.

### Summary

- The biggest rule changes since 2023: open subnet registration (2023), subnet tokens (2025), the halving (2025), sharing by price and the gate, Root Reborn, conviction and the owner-set split (2026).
- The rules kept moving after November 2026: the limit on subnets rose to 160, gamma credits became transferable, and a lending module went live.
- Bittensor's crises, from the 2024 key theft to Covenant's exit and the mass switch-offs of 2026, mostly turned on who holds power over the rules and the money.
- The largest, Covenant's exit in April 2026, showed that an owner could sell out and leave; conviction ownership was the answer.
- Before staking in, working for or building on a subnet, check whether its TAO has ever been switched off, whether its owner withholds miners' pay, what the owner's wallets hold and sell, and whether the owner key has asked to move.

[^ts-runtime-hist]: Taostats, chain runtime-version history (`/v1/network/runtime-version/history`): 192 software versions from block 0 (20 March 2023) to block 9,695,241, read 11 December 2026. https://taostats.io

[^whitepaper]: Yuma Rao et al., "BitTensor: A Peer-to-Peer Intelligence Market", arXiv 2003.03917, first version 9 March 2020; arXiv lists Yuma Rao, Jacob Steeves, Ala Shaabana, Daniel Attevelt and Matthew McAteer. https://arxiv.org/abs/2003.03917 ; current copy https://www.bittensor.com/whitepaper

[^early-nets]: Secondary sources only; no first-hand record from the Opentensor Foundation was found. AI Wiki, "Bittensor", https://aiwiki.ai/wiki/bittensor (read 11 December 2026).

[^revolution]: Date: Taostats runtime history (version 133, block 1,404,224, 2 October 2023). Contents: a third-party repost of the Discord announcement (DePIN Hub), https://9o1hbtdj3x.depinhub.io/news/bittensor-upgrade-to-revolution-major-changes-and-new-features-1999 ; the original announcement was not found.

[^rel-111]: Subtensor release v1.1.0 (pre-release, 29 May 2024): commit-reveal "to mitigate the effects of weight copying"; live on the chain 11 June 2024 (version 151). https://github.com/RaoFoundation/subtensor/releases/tag/v1.1.0-pre-release

[^rel-dtao]: Subtensor release v2.0.0 ("DTAO"), live 13 February 2025 at block 4,920,350. https://github.com/RaoFoundation/subtensor/releases/tag/v2.0.0 ; Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions).

[^x-20250207]: Const on X, 7 February 2025. https://x.com/const_reborn/status/1887993127979344126

[^rel-320]: Subtensor release v3.2.8-320, live 25 September 2025 ("SubnetLimit is being introduced starting at 128"; "Subnet Mechanisms"). https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.8-320

[^rel-334]: Subtensor releases v3.2.10-334 (flow emissions, root claims; live 4 November 2025) and v3.2.11-338 (live 5 November 2025). https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.10-334 ; https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.11-338

[^ts-halving]: Taostats tokenomics data, emission per block around the first halving: 1 TAO at block 7,103,974, 0.5 TAO from block 7,103,975 (15 December 2025, 13:31 UTC), when total issuance passed 10.5 million; read 11 December 2026.

[^rel-421]: Subtensor release v3.4.6-421, live 23 June 2026 ("Price-based emissions with miner-burn scaling"). https://github.com/RaoFoundation/subtensor/releases/tag/v3.4.6-421

[^bt-v440]: Bittensor release notes, version 440 (live 27 July 2026). https://www.bittensor.com/releases/v440-upgrade

[^bt-v441]: Bittensor release notes, version 441, "Root Reborn" (live 3 August 2026, block 8,765,683). https://www.bittensor.com/releases/v441-upgrade ; https://github.com/RaoFoundation/subtensor/releases/tag/v441

[^bt-v446]: Bittensor release notes, version 446 (live 14 August 2026) and "Conviction normalization". https://www.bittensor.com/releases/v446-upgrade ; https://www.bittensor.com/releases/conviction-normalization

[^bt-null]: Bittensor release notes, "Null consensus" (version 475, live 7 October 2026). https://www.bittensor.com/releases/null-consensus

[^bt-etao]: Bittensor release notes, "eTAO" (version 481, live 19 October 2026). https://www.bittensor.com/releases/etao

[^bt-gamma]: Bittensor release notes, version 487 (gamma; deployed switched off on 5 November 2026); switched on by root on 9 November 2026 at block 9,471,027 (Taostats event index). https://www.bittensor.com/releases/v487-upgrade

[^docs-validating]: Bittensor documentation, "Validating" guide (https://www.bittensor.com/docs/guides/validating); Learn Bittensor, "Weight copying in Bittensor" (https://guides.learnbittensor.org/learn/weight-copying-in-bittensor).

[^ts-limit]: Chain storage `SubtensorModule.SubnetLimit` = 160, read through the Taostats RPC on 11 December 2026; Taostats subnet registrations (`/v1/subnets/registrations`), read 11 December 2026: subnets 129 to 136 registered from 26 November to 9 December 2026.

[^bt-releases]: Bittensor release notes index (versions 493, chain 20 November 2026; 494, chain 23 November; 498, chain 3 December; 502, chain 10 December), read 11 December 2026. https://www.bittensor.com/releases

[^turmoils]: Study of Bittensor's conflicts and crises made during the research for this book, 11 December 2026: own research files, Const's posts on X, press reports, and chain records read through Taostats. Rules: two independent sources per episode; accusations quoted with speaker, place and date; no claims about motives. Not published.

[^block-2024b]: The Block, report on the July 2024 exploit (citing ZachXBT: about 32,000 TAO taken; the package `bittensor` 6.12.2 on PyPI, 22 to 29 May 2024), 4 July 2024. https://www.theblock.co/post/303547/bittensor-exploit

[^ts-turmoil]: Taostats chain records read 11 December 2026: events (`/v1/events`: balance transfers in July 2024; block times around block 5,611,658 on 20 May 2025; the administrators' subnet emission switch, 287 uses from 7 June to 6 December 2026, including 59 switch-offs between 15:05 and 16:23 UTC on 22 June 2026 and a general switch-on on 9 September 2026), subnet ownership history (`/v1/subnets/owners`: subnets 3, 39 and 81 on 9 April and 14 August 2026; subnet 67 on 3 January 2026), signed transactions and stake events (`/v1/extrinsics`, `/v1/subnets/stake-events`: the owner keys of subnets 3, 39 and 81 asking to move on 29 March and 4 April 2026 and moving on 9 April; their tokens sent to one wallet at 22:08–22:10 UTC and sold there between 22:55 and 23:21 UTC for 37,202 TAO) and pool histories (`/v1/subnets/pools/history`).

[^x-20251204b]: Const on X, 4 December 2025 (reply to eleven objections to TaoFlow). https://x.com/const_reborn/status/1996627976813678853

[^subnetedge]: SubnetEdge newsletter on the Tenex (subnet 67) collapse, 2 January 2026 (partly paywalled). https://subnetedge.substack.com/p/exploit

[^x-20260410b]: Const on X, 10 April 2026, 02:20 UTC (lock-based subnet ownership). https://x.com/const_reborn/status/2042427496751063191

[^hackernoon]: HackerNoon, "Bittensor Cleans House: Inactive Subnets To No Longer Get Weekly Emissions Says Const", 8 July 2026. https://hackernoon.com/bittensor-cleans-house-inactive-subnets-to-no-longer-get-weekly-emissions-says-const

[^x-20260814]: Const on X, 14 August 2026 ("Subnet 3 ... got retaken by holders through vote"). https://x.com/const_reborn/status/2088349997645312205

[^x-20240703]: Const on X, 3 July 2024. https://x.com/const_reborn/status/1808602219551600658

[^x-20240922]: Const on X, 22 September 2024, replying to Matt Maximo. https://x.com/const_reborn/status/1837985092301422799

[^x-20251104]: Const on X, 4 November 2025 ("Taoflow is live on the Bittensor mainnet"). https://x.com/const_reborn/status/1985840412653678605

[^robin]: Criticism of TaoFlow on X, for example Robin_T100, 5 December 2025 ("Some big account here with Zero $TAO emissions. This TAOFlow is a bit rough"). https://x.com/Robin_T100/status/1996919123776098742

[^x-20260120]: Const on X, 20 January 2026. https://x.com/const_reborn/status/2013424282970263854

[^x-covenant-exit]: Covenant AI on X, statement by Sam Dare, 9 April 2026, 23:12 UTC (the time is encoded in the post's ID). https://x.com/covenant_ai/status/2042380152831951300

[^block-covenant]: The Block, "Covenant AI exits Bittensor", 9 April 2026, https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959; and Steeves' denial, https://theblock.co/post/397028/bittensor-co-founder-denies-suspending-subnet-emissions-after-covenant-ai-exit

[^decrypt-covenant]: Decrypt, "BitTensor AI Token Plunges as Top Builder Departs Over Decentralization Doubts", 10 April 2026. https://decrypt.co/363926

[^x-20260410]: Const on X, 10 April 2026. https://x.com/const_reborn/status/2042508660723581079

[^ts-switch]: Taostats event index, root's per-subnet TAO switch (284 `SubnetEmissionEnabledSet` events, 7 June to 16 November 2026), and chain storage read 16 November 2026.

[^cryptoslate-covenant]: CryptoSlate, "Bittensor sheds $900 million in market value as key AI developer exits amid in-fighting", 10 April 2026. https://cryptoslate.com/bittensors-tao-plunges-27-after-top-ai-builder-exit/

[^intelligence-covenant]: Intelligence (tao.media), "Covenant AI's Bittensor Exit: What Happened, How Bittensor Responded, and What's Next for the Network", 14 May 2026. https://www.tao.media/covenant-ais-bittensor-exit-what-happened-how-bittensor-responded-and-whats-next-for-the-network/

[^ourcryptotalk]: Our Crypto Talk, "Bittensor Subnet Emissions Halted for 57 Subnets", 23 June 2026 (quotes Const's Discord message). https://ourcryptotalk.com/news/bittensor-subnet-emissions-halted-57-subnets

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^gitlab]: GitLab, "GitLab uncovers Bittensor theft campaign via PyPI", 6 August 2025. https://about.gitlab.com/blog/gitlab-uncovers-bittensor-theft-campaign-via-pypi

[^ts-open]: Chain storage read through the Taostats RPC on 16 December 2026, block 9,735,719: `NetworksAdded` (139 subnets, root not counted), `FirstEmissionBlockNumber` and `SubnetAlphaOutEmission` (135 started and issuing their token; subnets 109, 134, 138 and 139 had not started).

[^code-lending]: Bittensor release notes, version 503 (the lending module: shorts, loans of TAO, and buying longs, each with its own switch), https://www.bittensor.com/releases/v503-upgrade ; version 503 never ran on the chain, which went from 502 to 506; code: subtensor version 506, `pallets/lending/src/lib.rs` (the three switches) and `types.rs` (`ShortKind`: shorts take tokens from the pool unless root chooses minting; `Lending.ShortFunding` was `Lift` on 21 December), https://github.com/RaoFoundation/subtensor/tree/v506/pallets/lending ; documentation, "open-short" (https://www.bittensor.com/docs/tx/open-short) and "open-buy-long" (https://www.bittensor.com/docs/tx/open-buy-long); chain, version 506 live on 15 December 2026 from block 9,729,425, and storage of the `Lending` module: shorts on by block 9,729,834 the same day; shorts and buying longs on, loans of TAO off, 106 open positions and a longest duration of 2,628,000 blocks (the documentation gives 7 days, the code's default of 50,400 blocks; root raised it on 18 December, block 9,751,856), read 21 December 2026, blocks 9,770,526 and 9,770,571.
