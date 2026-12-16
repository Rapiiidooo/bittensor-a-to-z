---
title: "Chapter 16. What staking earns"
---

**What you will learn:** where a staker's return comes from, how staking in a subnet compares with staking on root, and the costs that are easy to overlook.

### Two sources of return

A staker's return has two parts, and they must be counted separately:

1. **Earnings in tokens.** The staker receives a share of their validator's earnings, after its take. These earnings arrive as more of the subnet's tokens.
2. **The change in price.** The tokens the staker holds, old and new, are worth whatever the pool's price is when they sell.

The first part is easy to see and is usually advertised as a yield. The second can outweigh it.

### Staking in a subnet

A subnet staker's earnings in tokens depend on four things:

- the size of the validators' slot after root's cut (Chapter 15);
- how much of that slot their validator wins, which depends on its stake and on how well it scores miners;
- their share of the validator's total stake;
- the validator's take.

Then there is price, and three costs that are easy to miss:

- **slippage on the way in and out,** which can be large on a small pool (Chapter 13);
- **the trade fee,** about 0.05% each way;
- **dilution.** The subnet creates new tokens every block, so the total number of tokens keeps growing. If a staker's earnings grow their holding more slowly than the subnet's total supply grows, they own a shrinking share of the subnet, and the price must rise for them simply to keep their value.

### Staking on root

Staking on root (Chapter 9) works differently, and since August 2026 it looks more like owning a share of a fund.

- **You stake TAO**, one for one, with no trade and no slippage, and can take it back one for one.
- **Each root validator runs one fund**, called a basket. Every time it earns its cut of a subnet's new tokens, those tokens are added to the basket, unsold.
- **Stakers own shares of the basket**, called beta (β). A share starts at 1 TAO and is valued at what selling the basket's contents would actually fetch, not at the pools' quoted prices.
- **To receive TAO, a staker claims.** Claiming sells the staker's slice of each holding in the basket at the pools' prices, and adds the TAO to their root stake. Nothing is claimed automatically, and unclaimed earnings do not expire.[^docs-root]
- **The validator can trade the basket,** within strict limits: at most 10% of the basket's value a day, no holding above 12% of the basket or 10% of a pool's tokens, and only at prices close to recent averages. Baskets of two validators therefore differ, and choosing a root validator is choosing a fund manager.[^docs-root]

So root stakers keep their TAO principal, but their earnings are a mix of subnet tokens, chosen partly by the formula and partly by their validator.

### The two compared

| | Staking in a subnet | Staking on root |
|---|---|---|
| What you hold | That subnet's tokens | TAO, plus a share of a basket of subnet tokens |
| Exposure | One subnet's price | The basket's subnets, through earnings only |
| Entry and exit | A trade: slippage and fee | One for one, no slippage |
| Earnings arrive as | More of the subnet's tokens | Basket growth, claimed as TAO when you choose |
| Main risk | The subnet's price falls | The basket's tokens lose value; the validator trades badly |

### WeatherNet

Lena, a staker, believes in WeatherNet. She stakes 1,000 TAO behind one of its validators. WeatherNet's pool holds 10,000 TAO and 500,000 tokens (Chapter 13), so her 1,000 TAO is a large trade for this pool. She receives about 45,455 tokens, an average of 0.022 TAO each instead of the quoted 0.02, and her purchase lifts the price to about 0.024. Slippage has cost her about 9% at entry.

Suppose that, with Lena's stake, her validator wins a share of the daily validator payout that gives her about 87 tokens a day after its take. That is about 31,800 tokens a year, or 70% of what she holds: an impressive-looking yield.

But WeatherNet's supply is growing far faster. It has issued about 1 million tokens and adds about 8,100 a day (7,200 to its participants and about 900 by injection), close to 3 million a year. If the subnet's total value stayed the same, the price would fall to about a quarter within a year, and Lena's 70% more tokens would be worth far less than her 1,000 TAO. Her stake pays off only if WeatherNet's value grows: more people buying, or revenue from customers.

If she had staked the same 1,000 TAO on root, she would hold 1,000 TAO of principal and earn a share of a root validator's basket, including a little WeatherNet among many other subnets' tokens.

### In practice

On 16 November 2026, 5.52 million TAO were staked on root and the equivalent of 1.96 million TAO in individual subnets' tokens. Basket trading was active but small: in the three days to 16 November, the latest 200 basket trades, by 8 root validators, moved 351 TAO, against 5.52 million TAO on root.[^ts-basket]

This book gives no typical yield, because yields change daily and differ widely between subnets and validators. Explorers such as Taostats show each validator's current figures; read them as earnings in tokens, before price changes and dilution.

### A misconception to avoid

*"A high staking yield means a high income."* Not necessarily. A yield is usually quoted in tokens. On a young subnet, the number of tokens grows very fast, and a high yield in tokens can coexist with a loss in TAO.

### Summary

- A staker's return has two parts: **earnings in tokens** and **the change in price**.
- Subnet staking depends on root's cut, the validator's performance, the staker's share and the take; it costs slippage and fees, and is diluted by the subnet's growing supply.
- Root staking keeps TAO principal one for one; earnings build up in the validator's **basket** of subnet tokens, owned through **β** shares and claimed as TAO.
- Root validators can trade their baskets within strict limits, so choosing one is choosing a fund manager.
- Read quoted yields as token yields, before price changes and dilution.

[^docs-root]: Bittensor documentation, "Root Reborn" (https://www.bittensor.com/docs/guides/root-reborn), "Beta tokens" (https://www.bittensor.com/docs/concepts/beta-tokens) and "Basket trading" (https://www.bittensor.com/docs/guides/basket-trading) guides; subtensor version 490.

[^ts-basket]: Taostats event index, `BasketSwapped` events, read 16 November 2026; chain storage (basket settings), same day.
