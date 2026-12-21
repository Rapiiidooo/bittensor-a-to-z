---
title: "Chapter 30. Where Bittensor is heading"
---

**What you will learn:** what has been announced or proposed, the trends of 2026, and the questions that will decide whether Bittensor's bet pays off.

Everything in this chapter is either a proposal, not yet live in November 2026, or an interpretation of trends. Treat it as a map of what to watch, not a forecast.

### What has been announced or proposed

| Change | Status in November 2026 |
|---|---|
| Sharing new TAO partly by money arriving from outside Bittensor | Announced by Const for "early 2027"; not in the code[^keynote] |
| Full decentralisation within about 18 months: more validator competition, two-way markets, conviction-weighted voting, changes to emission | Reported by Crypto Briefing in June 2026 as Const's plan; the text itself was not found; not live[^cryptobriefing] |
| Block production opened to stakers (Proof of Stake) | Planned "within roughly the next year"[^docs-chain] |
| Borrowing and lending against subnet tokens, letting traders bet on prices falling as well as rising | A proposal in code review in November 2026.[^pr-3268] Partly live since 15 December 2026: shorts, then buying longs, were switched on (Chapter 7); loans of TAO against tokens were still off on 21 December[^code-lending] |
| A dollar price for TAO taken from a basket of stablecoins, for gamma | Proposed[^docs-gamma] |
| First halving of subnet tokens | Expected around 2028 for the oldest subnets |
| Second halving of TAO, to 0.25 per block | Expected around late 2029 |

### The trends of 2026

Between June and November 2026, three trends ran side by side:

- **Owners gained levers:** an owner-set token split, Null consensus, deposits on slots, gamma.
- **Sharing of new TAO became more price-driven and more concentrated:** the average-price rule, then the gate; by November the top 20 subnets received 86% of new TAO.[^ts-subnets]
- **The administrators' switches multiplied:** the per-subnet TAO switch, the controls over gamma, a few settings reserved to the administrators.

Const himself described his role in September 2026 as "pretty heavy-headed ... to really realign the ship", before "the ship truly sails without me as a captain".[^keynote] In October 2026 he wrote: "We are taking a less opinionated stance on how subnets run. That is in the direction of decentralization."[^x-20261016]

### Const's stated priorities

In November 2026, Const listed what he believes the network needs: "permissionless compute, non KYC inference, encrypted model storage, decentralized pretraining, and collaborative RL."[^x-20261112] (**KYC**, "know your customer", means identity checks; **RL**, reinforcement learning, is training AI models by trial and reward.) He has also said repeatedly that agents, AI programs acting on their own, will become both Bittensor's miners and its customers.

### The questions that will decide it

Chapter 1 described Bittensor's bet: that open competition, paid in tokens, can produce useful AI and computing at scale. Five questions will show whether the bet is paying off. Each can be checked with public data.

1. **Is revenue catching up with new tokens?** In November 2026 new TAO was worth about 4.6 times reported company revenue. A falling ratio would mean subnets are being paid more by customers and less by the network.
2. **Does gamma grow?** In its first week it recorded about $45,600 of charges, nearly all in one payment.[^ts-gamma] Growing, regular charges by many independent customers would be the clearest on-chain sign of real demand.
3. **Do independent validators gain weight?** Many competitions were still scored by their owners in practice. More independent scoring would make the network's claims of decentralisation real.
4. **Does control of the rules decentralise?** In November 2026, a small group approved upgrades and the administrators held switches over emission and gamma. Live, holder-controlled governance would change the risk of building on Bittensor.
5. **Do intelligence subnets find customers?** The subnets with revenue sold computing power and AI answers. The work closest to Bittensor's original promise, models, forecasts, research agents, had no verified customers. If that changes, the bet of Chapter 1 will look very different.

### WeatherNet

A year after launch, Clara's WeatherNet faces the same questions in miniature. Her insurer either renews or does not. Her buybacks either grow or stay symbolic. Her independent validators either outweigh her own or do not. And the rules she built on will have changed at least once. Bittensor gave her what it promises: a way to pay a hundred strangers for forecasts without hiring any of them. Whether that becomes a business depends on whether someone outside wants the forecasts.

### A misconception to avoid

*"Announced changes will happen as announced."* Bittensor's rules change often, and announced changes have arrived later, differently, or not at all. Check the live rules, and the date of every announcement.

### Summary

- Proposed, not live in November 2026: TAO shared partly by outside money (early 2027), full decentralisation within about 18 months, staker-run block production, lending on subnet tokens (partly live since December 2026).
- 2026 trends: more levers for owners, more price-driven and concentrated sharing of TAO, more administrator switches.
- Five questions to watch: revenue against new tokens, gamma growth, independent validators, decentralised control, and customers for intelligence subnets.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa

[^cryptobriefing]: Crypto Briefing, report on Bittensor's 18-month decentralisation roadmap, 22 June 2026. https://cryptobriefing.com/bittensor-decentralization-roadmap-18-months/

[^docs-chain]: Bittensor documentation, "Chain consensus" (https://www.bittensor.com/docs/concepts/chain-consensus) (Proof of Authority today; Proof of Stake planned "within roughly the next year").

[^pr-3268]: Subtensor pull request 3268, "Lift lending", opened 19 October 2026, still open on 16 November 2026. https://github.com/RaoFoundation/subtensor/pull/3268

[^docs-gamma]: Bittensor documentation, "Gamma" (https://www.bittensor.com/docs/guides/gamma) and "Services" (https://www.bittensor.com/docs/guides/services) guides; Taostats documentation, gamma protocol change (5 November 2026).

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^x-20261016]: Const on X, 16 October 2026. https://x.com/const_reborn/status/2111145962291028143

[^x-20261112]: Const on X, 12 November 2026. https://x.com/const_reborn/status/2120878685876047892

[^ts-gamma]: Chain events `GammaMinted` and `GammaSpent` and gamma storage, read through Taostats on 16 and 17 November 2026; subtensor version 490, `subnets/gamma.rs`.

[^code-lending]: Bittensor release notes, version 503 (the lending module: shorts, loans of TAO, and buying longs, each with its own switch), https://www.bittensor.com/releases/v503-upgrade ; version 503 never ran on the chain, which went from 502 to 506; code: subtensor version 506, `pallets/lending/src/lib.rs` (the three switches) and `types.rs` (`ShortKind`: shorts take tokens from the pool unless root chooses minting; `Lending.ShortFunding` was `Lift` on 21 December), https://github.com/RaoFoundation/subtensor/tree/v506/pallets/lending ; documentation, "open-short" (https://www.bittensor.com/docs/tx/open-short) and "open-buy-long" (https://www.bittensor.com/docs/tx/open-buy-long); chain, version 506 live on 15 December 2026 from block 9,729,425, and storage of the `Lending` module: shorts on by block 9,729,834 the same day; shorts and buying longs on, loans of TAO off, 106 open positions and a longest duration of 2,628,000 blocks (the documentation gives 7 days, the code's default of 50,400 blocks; root raised it on 18 December, block 9,751,856), read 21 December 2026, blocks 9,770,526 and 9,770,571.
