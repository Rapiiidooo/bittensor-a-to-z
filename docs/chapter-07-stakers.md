---
title: "Chapter 7. Stakers"
---

**What you will learn:** what staking is, why people do it, and what they risk.

### Backing a validator

A **staker** is someone who commits tokens behind a validator without doing any validation themselves. They choose a validator they trust, in a subnet they believe in, and commit tokens behind its hotkey. Their tokens stay theirs, but they add to that validator's stake, and therefore to its influence.

In return, the staker receives a share of what that validator earns, after the validator's take.

A position is recorded as three things: whose tokens (the staker's coldkey), behind whom (the validator's hotkey), and in which subnet. A staker can hold positions in many subnets at once.

### Staking means buying the subnet's token

Here is the detail that surprises newcomers. To stake in a subnet, you do not simply lock up TAO. Your TAO is exchanged for that subnet's own token, its alpha, at the current market price, and it is the alpha that is staked. To leave, your alpha is exchanged back into TAO at the price of that moment. Part IV explains how these exchanges work.

Two consequences follow.

1. **A staker is exposed to the subnet's price.** If WeatherNet's token rises while you are staked, you get back more TAO than you put in, on top of your earnings. If it falls, you get back less.
2. **You can leave at any time.** In November 2026 there was no waiting period to unstake; each exchange carried only a small fee, about 0.05%.[^docs-pools] The exchange itself moves the price, though: on a small subnet, a large sale can cost far more than the fee (Chapter 13).

### What a staker is betting on

A staker is making two bets at once: that the validator will earn well, and that the subnet's token will hold or gain its value. For that reason, staking in a subnet is closer to investing in it than to putting money in a savings account. Stakers are, in effect, the subnet's investors, and their buying and selling is what moves its token's price.

Stakers can also stake TAO on a special subnet, called **root**, without choosing any individual subnet. That is a different kind of position, explained in Chapter 9.

### Why stakers matter to everyone else

Stakers do not do any work, yet they shape the system in two ways.

- **They decide which validators have influence,** by choosing whom to back. A validator known for honest, careful scoring should attract more stake.
- **They set each subnet's token price,** by deciding where to put their money. As Part IV shows, that price decides how much new TAO each subnet receives.

### In practice

On 16 November 2026, 7.48 million TAO were staked across Bittensor: 5.52 million on root, and the equivalent of 1.96 million TAO in individual subnets' tokens.[^ts-net]

### A misconception to avoid

*"Staking is a fixed-interest deposit."* It is not. Your return depends on what your validator earns and on the price of the subnet's token, which can fall as well as rise.

### Summary

- A **staker** commits tokens behind a validator in a subnet and receives a share of that validator's earnings, after its take.
- Staking in a subnet means exchanging TAO for that subnet's token, so stakers are exposed to its price.
- There is no waiting period to leave, only a small exchange fee.
- Stakers decide which validators have influence and, through their buying and selling, set each subnet's token price.
- Stakers can also stake on **root**, across all subnets at once (Chapter 9).

[^docs-pools]: Bittensor documentation, "Money" (https://www.bittensor.com/docs/concepts/money), "Staking pools" (https://www.bittensor.com/docs/concepts/staking-pools) and "Advanced" (https://www.bittensor.com/docs/concepts/advanced); the 0.05% fee was confirmed by simulating a swap on the chain on 17 November 2026.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io
