---
title: "Chapter 19. The life of a subnet"
---

**What you will learn:** the stages a subnet goes through, from registration to removal, and what changes for it at each stage.

### Birth: registration

A subnet starts when someone pays its registration cost (Chapter 8). The cost moves with demand: it doubles each time anyone registers a subnet, then falls back steadily over the next four days (28,800 blocks). On 16 November 2026 it stood at about 136 TAO; the four registrations of 9 to 15 November had each paid about 86 TAO.[^ts-reg]

The TAO paid becomes the first content of the new subnet's pool (Chapter 13). The owner receives no tokens for it. Because all 128 places were taken in November 2026, each registration also removed an existing subnet (below).

### Switching on

A registered subnet receives nothing until its owner makes a single "start" call. The rules allow it immediately, but not every owner makes it at once: one subnet registered on 9 November 2026 had still not started a week later.[^ts-subnets]

### The protected period: the first 60 days

For its first 60 days (432,000 blocks), a new subnet cannot be removed, however low its price.[^ts-net] These are its most fragile weeks, for three reasons that earlier chapters explained:

- **Root takes most of the validators' share.** A brand-new subnet has issued almost no tokens, so root's cut is close to the whole 41% (Chapter 15).
- **The owner's validator holds most of the influence.** The subnet's tokens are new and few people hold them, so independent validators have little stake. By default, root's validators lend their backing to the owner's validator (Chapter 8), so on day one the owner largely decides who gets paid. Four hotkeys had opted out of this lending in November 2026, among them that of the largest root validator, tao.bot.[^code-parent]
- **Its TAO is added, not spent.** Whatever TAO the subnet receives goes into its pool by injection, deepening it without lifting the price (Chapter 14). Because the network shares TAO according to a slow average price, a new subnet's share builds up over weeks rather than days.

The protected period is the time an owner has to attract miners who do real work, validators who score them honestly, and stakers who want the token.

### Growing up

If the subnet survives and its token holds value, three things change as it issues more tokens:

- root's cut shrinks, so its own validators and stakers keep more of their share;
- independent validators accumulate stake, and the owner's control over scores weakens;
- more of the TAO it receives is spent buying its token from the pool (chain buys) instead of being added alongside new tokens.

### Maturity: holders can take over

After one year, a subnet's ownership can change hands without the owner's consent. Holders who lock their tokens behind a hotkey build up **conviction**, which grows over about 43 days and, once a lock is released, fades over about 130 days. If the hotkey with the most conviction exceeds 18% of the eligible tokens, it becomes the new owner. An owner defends by locking tokens too: locks on the owner's own hotkey count in full immediately. In November 2026, 13 owners had set their earnings to be locked automatically.[^docs-conviction] The rule was Bittensor's answer to Covenant AI's exit in April 2026, when the tokens held under three subnets' owner keys were sold and their team left (Chapter 23); Const presented it as a remedy for "founders who rug their token holders".[^x-20260410b]

### Death: removal

Once its protection ends, a subnet can be removed whenever someone registers a new one. The network removes the unprotected subnet with the lowest average token price. Its pool is closed and the TAO in it is shared among its token holders, in proportion to their holdings and often at less than the last price (Chapter 13). Locked tokens are paid out like any others, but the conviction built on them is lost.[^docs-subnets]

A subnet can also be cut off without being removed: the network's administrators can switch off its TAO (Chapter 11), and an owner who withholds all of miners' pay receives no new TAO (Chapter 14).

### Other ways to start

A subnet does not have to be paid for by one person. A **crowdloan** collects TAO from many contributors for between 7 and 60 days and registers the subnet as a **lease**. Contributors receive a share of the owner's slot (not of the whole subnet's tokens), paid in TAO every 100 blocks. A leased subnet must keep the owner's slot at 18% or more.[^docs-subnets]

### WeatherNet

Clara registers WeatherNet and starts it the same day. For two months, her validator, backed by root's validators, sets most of the scores; root takes most of the validators' share; and WeatherNet's TAO deepens its pool without lifting the price. By day 60 she has around a hundred miners, three independent validators with growing stake, and a token price that sits in the upper half of subnets, which protects it from removal. If she neglects WeatherNet after its first birthday, a committed group of holders could take it over.

### In practice

Between 4 October and 15 November 2026, 12 new subnets were registered, each replacing a removed one, and 14 subnets were inside their protected period.[^ts-reg] A census of all 128 subnets on 18 November 2026, made for this book's research, counted 59 active, 31 pivoting (renamed or rebuilt within 90 days), 14 newly registered, 13 dormant and 11 empty shells with no product or code.[^census] Pivoting is common: subnets that keep their number often change their task entirely.

### A misconception to avoid

*"A new subnet is protected for six months."* It is not. Older documents say four or six months; the chain says 432,000 blocks, which is 60 days.[^ts-net]

### Summary

- Registration costs about 86–136 TAO (November 2026), doubling with each registration and falling back over four days; the TAO seeds the pool.
- A subnet earns nothing until its owner starts it.
- For 60 days it cannot be removed; during that time root takes most of the validators' share, the owner's validator holds most of the influence, and its TAO deepens its pool.
- As it issues more tokens, root's cut shrinks, independent validators gain weight, and more of its TAO buys its token.
- After a year, holders with enough conviction can take ownership.
- When protection ends, the lowest-priced subnet is removed whenever someone registers a new one; its pool is shared among its holders.

[^ts-reg]: Taostats, subnet registration history and registration cost, 4 October to 16 November 2026.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-parent]: Subtensor version 490, `AutoParentDelegationEnabled` in `lib.rs` (root validators lend their backing to new owners by default); chain storage read 16 November 2026 (four opt-outs).

[^docs-conviction]: Bittensor documentation, "Conviction" (https://www.bittensor.com/docs/guides/conviction); Taostats documentation, "Conviction"; chain storage read 16 November 2026.

[^x-20260410b]: Const on X, 10 April 2026, 02:20 UTC (lock-based subnet ownership). https://x.com/const_reborn/status/2042427496751063191

[^docs-subnets]: Bittensor documentation, "Subnets" guide (https://www.bittensor.com/docs/guides/subnets) (registration, removal and dissolution, crowdloans and leases, trimming).

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.
