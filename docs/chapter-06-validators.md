---
title: "Chapter 6. Validators"
---

**What you will learn:** what validators do, who gets to be one, why their influence depends on stake, and how they are paid.

### What a validator does

A validator is a judge. It tests miners' work, decides how good each miner is, and sends its opinion to the chain as a list of scores, its **weights** (Chapter 3). How a validator tests depends on the subnet: WeatherNet's validators compare forecasts with real temperatures; a computer-rental subnet's validators check that machines exist and perform as claimed.

Validators do this repeatedly. In most subnets in November 2026, a validator could update its weights at most once every 100 blocks, about 20 minutes, and was considered inactive if it sent none for 5,000 blocks, about 17 hours.[^ts-subnets]

### Who gets to be a validator

Validators also occupy slots in the subnet, like miners. What makes a slot holder a validator is a **validator permit**, and permits go to the participants with the most **stake**: tokens committed behind their hotkey. In most subnets in November 2026, the 64 slot holders with the most stake received permits, provided they held more than a minimum amount (1,000 units of stake weight, which Part IV makes precise).[^ts-net]

Stake comes from two places: the validator's own tokens, and tokens that other people, called **stakers**, commit behind it (Chapter 7).

### Why influence follows stake

A validator's weights do not all count equally. A validator with more stake has more influence on how pay is shared out. The reasoning is that people who have committed more value to a subnet have more to lose if it is badly judged, and so have a reason to judge it well.

Stake alone would not stop a dishonest validator, so the network adds a second safeguard, introduced in Chapter 3. When it calculates pay, it looks at what validators holding at least half of the subnet's stake agree a miner deserves, and it cuts back any score that is more generous than that. A validator that tries to overpay a friend, against the judgement of the majority, sees its extra score trimmed away. Chapter 21 explains this rule, Yuma Consensus, step by step.

### How validators are paid

Validators, together with the stakers behind them, share a large slice of every subnet's new tokens: 41% by default. A validator's slice depends on its stake, and also on how well its past scores matched what the majority eventually agreed. Scoring good miners early, before others recognise them, is rewarded.

Validators also keep a commission, called their **take**, on what their stakers earn: between 0% and 18% in November 2026, set by each validator.[^ts-net]

### Two problems validators create

- **Lazy copying.** A validator could skip the expensive work of testing miners and simply copy the scores that others send, which are public. Many subnets therefore use **commit-reveal**: validators submit their scores in a hidden form, and the scores are revealed only after a delay, by which time copying them is stale. In November 2026, 93 subnets had it switched on.[^ts-subnets] Validators' pay pushes in the same direction. Each validator builds up **bonds**, a running record of the miners it backed, and backing a good miner before the others do earns more (Chapter 21).[^docs-validating] A copier, always a step behind, misses that.
- **Concentration.** Because influence follows stake, a few validators with large stake can dominate a subnet's judgement. This is especially true when a subnet is new, as Chapter 8 explains.

### In practice

Validation costs vary enormously. On some subnets a validator only needs an ordinary computer to check simple answers; on others it must run heavy tests on expensive hardware. That cost shapes who can afford to validate, and therefore who controls a subnet's judgement.

### A misconception to avoid

*"Every validator has an equal vote."* It does not. A validator's influence is proportional to the stake behind it, and scores far out of line with the majority are cut back.

### Summary

- Validators test miners' work and send scores, called **weights**, to the chain.
- Validator **permits** go to the slot holders with the most **stake**, typically the top 64 per subnet.
- Influence is proportional to stake, and scores more generous than what the majority (by stake) agrees are trimmed.
- Validators and their stakers share a large slice of each subnet's new tokens; validators keep a **take** of 0–18% on their stakers' earnings.
- **Commit-reveal** makes copied scores out of date, and **bonds** reward validators who find good miners first; copying can still pay where rankings rarely change, and concentration of stake remains a risk.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^docs-validating]: Bittensor documentation, "Validating" guide (https://www.bittensor.com/docs/guides/validating); Learn Bittensor, "Weight copying in Bittensor" (https://guides.learnbittensor.org/learn/weight-copying-in-bittensor).
