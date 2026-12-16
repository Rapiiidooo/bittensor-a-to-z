---
title: "Chapter 15. How a subnet splits its own tokens"
---

**What you will learn:** how many new tokens each subnet creates, how they are divided between miners, validators, owner and root, and what the owner can change.

### One new token per block

Separately from TAO, every subnet creates its own new tokens. Each block, a subnet creates one new token to pay its participants, 7,200 a day. Every subnet creates the same number, whatever its size or price; what differs is what each token is worth.

These tokens follow their own halving schedule, on the same pattern as TAO: the number per block halves when the subnet's own issuance reaches 10.5 million tokens, and so on. In November 2026 the oldest subnets had issued between 6.2 and 6.7 million tokens, so the first halvings of subnet tokens are expected around 2028.[^ts-subnets]

### The five slots

The new tokens are divided between five destinations, which Bittensor calls slots:

| Slot | What happens to these tokens | Default |
|---|---|---|
| Miners | Paid to miners according to their scores | 41% |
| Validators | Paid to validators and their stakers, after root's cut | 41% |
| Owner | Paid to the owner | 18% |
| Burn | Destroyed | 0% |
| Recycle | Returned, to be issued again later | 0% |

Since October 2026, an owner can change this split, within limits:

- the owner's share can be anywhere from 0 to 33%;
- miners must receive at least 33%;
- burn and recycle together can be at most 33%;
- validators can receive at most 50%, and must always receive more than root's cut (below).

In mid-November 2026 an owner could change the split at most once a week (50,400 blocks); a week later an upgrade cut the wait to 360 blocks, about 72 minutes, by default.[^code-split][^bt-releases] Owners can also give part of the split, up to 10% per target, to buying and destroying the tokens of other subnets, a feature called gamma shares (Chapter 18).

### Root's cut, off the top of the validators' slot

Chapter 9 said that root's validators receive a cut of every subnet's new tokens, larger on young subnets. Here is where it comes from. Root's cut is taken first from the validators' slot, before the subnet's own validators are paid. Its size is:

> root's cut = 41% × x ÷ (x + A)

where *A* is the number of tokens the subnet has issued so far, and *x* is root's total stake multiplied by 0.18. With 5.52 million TAO on root in November 2026, *x* was about 0.99 million.[^ts-net]

What the formula says in words: when a subnet has issued few tokens (*A* small compared with *x*), root takes almost the whole 41%. As the subnet issues more tokens, root's cut shrinks.

| Tokens the subnet has issued | Root's cut of all new tokens (November 2026) |
|---|---|
| Almost none (a brand-new subnet) | nearly 41% |
| 500,000 | about 27% |
| 1 million | about 20% |
| About 6.7 million (Chutes, subnet 64) | about 5% |

The subnet's own validators and their stakers share what is left of their slot. With the default 41% slot and 1 million tokens issued, root takes about 20% of all new tokens and the subnet's validators share about 21%.

Three details complete the picture.

- **The owner cannot reduce root's cut.** Lowering the validators' slot takes tokens away from the subnet's own validators and stakers, never from root. That is why the validators' slot must always stay above root's cut: if the cut later grows past it, the subnet's own validators receive nothing until the owner raises the slot.
- **Root's cut is paid in the subnet's tokens**, into root validators' baskets (Chapter 16).
- **Root is paid only while the sum of all subnets' average prices is above 1**; otherwise its cut is recycled.[^code-coinbase]

### Inside the miners' and validators' slots

The miners' slot is divided according to Yuma Consensus (Chapter 21): roughly, each miner's share of the validators' trimmed scores. The validators' slot (after root) is divided according to each validator's stake and its record of scoring well. Each validator then keeps its take, 0 to 18%, and passes the rest to its stakers.

Two rules close the obvious loopholes:

- if an owner points the miners' slot at their own key, those tokens are burned or recycled, and the subnet's share of new TAO falls in proportion (Chapter 14);
- if no miner earns anything in a given round, the validators receive the miners' slot as well.[^code-coinbase]

A subnet that runs several competitions at once (Chapter 22) divides all three budgets, miners', validators' and root's, between them in the same proportions.[^code-mech]

### WeatherNet

WeatherNet has issued about 1 million tokens, so root's cut is about 20%. Clara keeps the default split. Each day's 7,200 new WeatherNet tokens go:

| Who | Share | Tokens per day |
|---|---|---|
| Miners | 41% | 2,952 |
| Root's validators and stakers | about 20% | 1,440 |
| WeatherNet's validators and stakers | about 21% | 1,512 |
| Clara, the owner | 18% | 1,296 |

Six months from now, as WeatherNet issues more tokens, root's cut will have shrunk and WeatherNet's own validators will receive more of their slot.

### In practice

In November 2026, 24 subnets had moved away from the default split. A few examples, as owner / validators / miners: Lium (subnet 51) 9 / 41 / 50; subnets 8 and 74 0 / 50 / 50; subnets 20 and 98 33 / 7 / 60. Subnet 114 burned 11% of its new tokens.[^ts-subnets] In the opposite direction, 25 subnets were routing all of their miners' slot to the owner, at the cost of all of their new TAO.[^ts-subnets]

### A misconception to avoid

*"Root takes the same cut from every subnet."* It does not. Root's cut depends on how many tokens a subnet has issued: nearly all of the validators' 41% on a brand-new subnet, about 5% of all new tokens on the oldest ones.

### Summary

- Every subnet creates one new token per block, 7,200 a day, on its own halving schedule.
- The tokens are split between miners, validators, owner, burn and recycle; the default is 41 / 41 / 18 / 0 / 0.
- Owners can change the split: owner 0–33%, miners at least 33%, burn and recycle at most 33% together, validators at most 50% and above root's cut.
- **Root's cut** = 41% × x ÷ (x + A), taken off the top of the validators' slot: nearly 41% on a brand-new subnet, about 20% at 1 million tokens issued, about 5% on the oldest. Owners cannot reduce it.
- Miners are paid by Yuma Consensus; validators keep a take of 0–18% and pass the rest to stakers.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^code-split]: Subtensor version 490, `subnets/emission_weights.rs` (the five-slot split, root's share, gamma shares); Bittensor documentation, "eTAO" guide (https://www.bittensor.com/docs/guides/etao).

[^bt-releases]: Bittensor release notes index (versions 493, chain 20 November 2026; 494, chain 23 November; 498, chain 3 December; 502, chain 10 December), read 11 December 2026. https://www.bittensor.com/releases

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^code-mech]: Subtensor version 490, `subnets/mechanism.rs` (several competitions per subnet); chain storage read 16 November 2026.
