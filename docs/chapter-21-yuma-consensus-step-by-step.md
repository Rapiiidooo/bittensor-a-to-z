---
title: "Chapter 21. Yuma Consensus, step by step"
---

**What you will learn:** exactly how a subnet turns validators' scores into miners' and validators' pay, why a dishonest validator gains little, and the variants subnets use.

### The problem it solves

Each validator sends a list of scores, its weights, one per miner. Validators disagree, some honestly and some not. The network must turn these lists into one division of pay, without knowing which validator is right. **Yuma Consensus** is its rule for doing so. It runs once per round, which on most subnets is every 360 blocks, about 72 minutes.[^ts-subnets]

The rule rests on one idea: **trust what validators holding a majority of the stake agree on, and trim anything more generous than that.**

### Step 1: find what the majority will support

For each miner, the network looks at the weights all validators gave it and finds the highest weight that validators holding at least half of the stake gave or exceeded. That number is the miner's **consensus weight**. The "half" is a setting called kappa, 0.5 on all subnets in November 2026, and only the network's administrators can change it.[^code-admin]

### Step 2: trim

Any weight above the miner's consensus weight is cut down to it. A validator that scored a miner more generously than the majority would support simply sees the excess removed.

### Step 3: pay the miners

Each miner's share of the miners' slot is its share of all the trimmed weights, each validator's weights counted in proportion to its stake.

### Step 4: pay the validators

Validators are paid for having given weight to the miners who turned out to earn. Each validator builds up **bonds** in the miners it scored, from its trimmed weights and its stake. Bonds are a running average over past rounds, not just the latest one, so a validator that spotted a good miner early holds more of that miner's bonds. A validator's share of the validators' slot comes from its bonds multiplied by each miner's pay. Weights that were trimmed earn no bonds.[^code-epoch]

### A worked example

WeatherNet has three validators and three miners. Validator A holds 40% of the stake, B 35% and C 25%. C has a friend among the miners and tries to favour him.

| Weights given | Ben | Ana | C's friend |
|---|---|---|---|
| A (40% of stake) | 0.6 | 0.4 | 0 |
| B (35%) | 0.5 | 0.5 | 0 |
| C (25%) | 0.1 | 0.1 | 0.8 |

**Step 1.** For Ben, a weight of 0.6 is backed only by A, 40% of the stake: not enough. A weight of 0.5 is met or exceeded by A and B together, 75%: enough. Ben's consensus weight is 0.5. In the same way, Ana's is 0.4 (A and B both gave at least 0.4), and the friend's is 0 (only C, with 25%, gave him anything).

**Step 2.** A's 0.6 for Ben becomes 0.5; B's 0.5 for Ana becomes 0.4; C's 0.8 for his friend becomes 0.

**Step 3.** Adding up the trimmed weights, each counted by stake, Ben gets 0.40 and Ana 0.325. Shares of the miners' slot: **Ben about 55%, Ana about 45%, C's friend nothing.**

**Step 4.** A and B gave their weight to the miners who earned; C gave most of its weight to a miner who earned nothing. Ignoring the memory that bonds carry from earlier rounds, the validators' slot divides roughly: **A about 50%, B about 43%, C about 7%,** although C holds 25% of the stake.

C's attempt failed twice: his friend received nothing, and C lost most of his own pay.

### What it does not prevent

Yuma Consensus protects against a minority. It does not protect against:

- **a majority acting together.** Validators holding more than half of the stake decide the consensus, so concentrated stake means concentrated power (Chapter 6);
- **validators who copy the majority** instead of testing miners themselves. A copier agrees with the consensus by construction and is paid well for no work. **Commit-reveal** (Chapter 6) counters this by keeping each round's weights encrypted until the round is over, so copiers can copy only stale weights. It was on in 93 subnets in November 2026.[^ts-subnets] It works best when rankings change often; where the same miners stay on top for weeks, stale weights are still good enough to copy;[^docs-validating]
- **validators who test badly.** The rule rewards agreement, not accuracy. If most stake backs careless validators, careless scores become the consensus.

### Variants

Owners can choose among several versions of the rule:

- **Yuma 3** keeps bonds separately for each validator-miner pair, which pays validators who discover good miners early more fairly. It was on in 34 subnets in November 2026.[^ts-subnets]
- **Liquid alpha** lets the speed at which bonds update change with circumstances. It works only with Yuma 3 and was on in 8 subnets.[^ts-subnets]
- **Null consensus**, introduced in October 2026, replaces the whole rule on the subnets that choose it: the single participant with the most stake weight sets all of the miners' pay, with no trimming and no bonds, and every staked participant shares the validators' slot in proportion to stake. It allows up to 2,500 slots. Five subnets used it in November 2026, including Const's own subnet, Affine. By the rule as written, anyone who registered a hotkey with more stake weight than the current leader would take sole control of miners' pay; this had not been seen in practice.[^code-epoch]

### A misconception to avoid

*"Yuma Consensus finds the truth."* It finds what validators holding a majority of the stake agree on. That is the truth only if most stake backs validators who test miners carefully.

### Summary

- **Yuma Consensus** turns validators' weights into pay once per round (about 72 minutes on most subnets).
- For each miner it finds the highest weight backed by validators with at least half the stake (**consensus weight**), trims anything above it, and pays miners by their share of trimmed, stake-weighted weights.
- Validators are paid through **bonds** in the miners they backed; trimmed weights earn none. In the example, a dishonest validator with 25% of the stake received about 7% of validator pay.
- It does not stop a colluding majority, weight copying (countered by **commit-reveal**) or careless testing.
- Variants: **Yuma 3** (34 subnets), **liquid alpha** (8), and **Null consensus** (5), where one top-staked participant sets all miners' pay.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^code-admin]: Subtensor version 490, `pallets/admin-utils/src/lib.rs` (which settings owners and root may change, rate limits, freeze window).

[^code-epoch]: Subtensor version 490, `epoch/run_epoch.rs` (Yuma Consensus and Null consensus); Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions) and "Null consensus" (https://www.bittensor.com/docs/guides/null-consensus).

[^docs-validating]: Bittensor documentation, "Validating" guide (https://www.bittensor.com/docs/guides/validating); Learn Bittensor, "Weight copying in Bittensor" (https://guides.learnbittensor.org/learn/weight-copying-in-bittensor).
