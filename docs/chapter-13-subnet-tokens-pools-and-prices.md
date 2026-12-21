---
title: "Chapter 13. Subnet tokens, pools and prices"
---

**What you will learn:** what a subnet's token is for, how its market works, how its price is set, and what happens when people stake and unstake.

### Why each subnet has its own token

Each subnet has its own token, its **alpha**. Bittensor calls this system *dynamic TAO*, or **dTAO**.[^docs-pools]

The idea is to give every subnet a price. A single shared token could not tell the network which subnets people value. With one token per subnet, anyone who believes WeatherNet will be useful can buy WeatherNet's token, and anyone who doubts it can sell. The price that results is the market's running opinion of WeatherNet, and, as Chapter 14 shows, it decides how much new TAO WeatherNet receives.

### The pool: a market with two drawers

Each subnet's token is traded in a single market run by the chain itself, called a **pool**. Picture an exchange booth with two drawers:

- one holds TAO;
- the other holds the subnet's tokens.

Anyone can come to the booth at any time. To buy subnet tokens, you put TAO into the TAO drawer and take tokens out of the other. To sell, you do the reverse. There is no person on the other side of the trade, no order book and no opening hours: the booth follows a fixed formula.

### How a price is set

In its simplest form, the price of a subnet token is the ratio between the two drawers:

> price = TAO in the pool ÷ subnet tokens in the pool

If WeatherNet's pool holds 1,000 TAO and 10,000 WeatherNet tokens, one WeatherNet token costs 0.1 TAO.

Bittensor's pools use a more general version of this formula, in which the two drawers can carry different weights, but the intuition is the same, and it is all you need: **prices move when people trade, because trades change what is in the drawers.**

### Buying moves the price

Suppose you put 100 TAO into that pool. The formula keeps the product of the two drawers constant (1,000 × 10,000 = 10 million), so after your trade the pool holds 1,100 TAO and about 9,091 tokens. You receive the difference: about 909 tokens.

Two things happened:

1. You paid an average of 0.11 TAO per token, not 0.1. The larger your trade compared with the pool, the more the price moves against you while you trade. This is called **slippage**.
2. The price for the next buyer is now 1,100 ÷ 9,091, about 0.121 TAO, 21% higher than before.

Selling works the same way in reverse: each sale lowers the price. A small pool is therefore easy to move, in both directions; a large pool is hard to move.

### Staking and unstaking are trades

Chapter 7 said that staking in a subnet means exchanging TAO for its token. Now it is clear what that means: staking is a purchase from the pool, and unstaking is a sale back to it. Every stake raises the subnet's price a little, and every unstake lowers it.

Each trade pays a small fee, about 0.05% in November 2026, which goes to the approved operator that produced the block (Chapter 4).[^docs-pools] Moving stake between validators within the same subnet is not a trade and pays no such fee. Large traders can set a worst acceptable price, so that a trade fails rather than fills at a bad price, and can hide a pending trade from others until it is included in a block.[^docs-pools]

### Where a pool's first funds come from

When an owner registers a subnet, the TAO they pay becomes the starting content of the pool's TAO drawer (Chapter 8). The owner does not receive tokens in exchange. From then on the pool changes in four ways, the last two since December 2026:

- **trades**, as people buy and sell;
- **the network's own additions**, as new TAO and new tokens arrive (Chapter 14);
- **loans**, when a trader's short or buying long (Chapter 7) takes TAO and tokens out of the pool, in its own ratio, and puts them back when it ends;[^code-lending]
- **a yearly tax**: every block, the chain removes the same tiny fraction of what each drawer holds, burning the TAO and recycling the tokens (Chapter 12), at a rate of 18% a year on 21 December 2026. The price does not move, but the pool becomes shallower unless new funds arrive.[^code-pooltax]

No outside party can deposit funds to deepen a pool, as is common on other crypto exchanges.[^docs-pools]

### What happens to the pool if the subnet is removed

When a subnet is removed to make room for a new one (Chapter 8), its pool is closed. The TAO in the pool is shared among all holders of its tokens, in proportion to how many they hold. Most of a subnet's tokens are not in the pool: they are held by the miners, validators, owner and stakers who earned or bought them. The rate is the pool's TAO divided by all the subnet's tokens in existence, inside the pool and out, so holders can receive far less than the token's last price suggested.[^docs-subnets]

### WeatherNet

Clara paid about 100 TAO to register WeatherNet, and that TAO became the first content of its pool. A few months later, WeatherNet's pool holds 10,000 TAO and 500,000 WeatherNet tokens, so one token costs 0.02 TAO. That is the price at which Ben's earnings are valued, the price at which Lena (Chapter 16) will buy when she stakes, and the price the network watches when it decides WeatherNet's share of new TAO. Chapter 17 continues from these numbers.

### In practice

On 16 November 2026, the tokens of all 128 subnets were worth a combined 4.87 million TAO at their pools' prices, about 107,600 TAO worth of subnet tokens changed hands in 24 hours, and the largest subnet by token value, Lium (subnet 51), was valued at about 586,000 TAO.[^ts-pools]

### A misconception to avoid

*"A subnet's market value is money that holders could take out."* It is not. Market value is the number of tokens multiplied by the last price. Because every sale lowers the price, holders trying to sell a large share of the tokens would receive far less than that value.

### Summary

- Every subnet has its own token (**alpha**), so that the market can put a price on each subnet. The system is called **dTAO**.
- Each token trades in one **pool** run by the chain, holding TAO and the subnet's tokens. The price is, in essence, the ratio between them.
- Every purchase raises the price and every sale lowers it; large trades in small pools suffer **slippage**.
- Staking is a purchase from the pool; unstaking is a sale. Each trade pays about 0.05%.
- A pool starts with the owner's registration TAO and changes through trades, the network's own additions and, since December 2026, loans and a yearly tax.
- If a subnet is removed, its pool's TAO is shared among its holders, often at well below the last price.

[^docs-pools]: Bittensor documentation, "Money" (https://www.bittensor.com/docs/concepts/money), "Staking pools" (https://www.bittensor.com/docs/concepts/staking-pools) and "Advanced" (https://www.bittensor.com/docs/concepts/advanced); the 0.05% fee was confirmed by simulating a swap on the chain on 17 November 2026.

[^docs-subnets]: Bittensor documentation, "Subnets" guide (https://www.bittensor.com/docs/guides/subnets) (registration, removal and dissolution, crowdloans and leases, trimming).

[^ts-pools]: Taostats, subnet pool data (token prices, market values, trading volume), read 16 November 2026, block about 9,520,300.

[^code-lending]: Bittensor release notes, version 503 (the lending module: shorts, loans of TAO, and buying longs, each with its own switch), https://www.bittensor.com/releases/v503-upgrade ; version 503 never ran on the chain, which went from 502 to 506; code: subtensor version 506, `pallets/lending/src/lib.rs` (the three switches) and `types.rs` (`ShortKind`: shorts take tokens from the pool unless root chooses minting; `Lending.ShortFunding` was `Lift` on 21 December), https://github.com/RaoFoundation/subtensor/tree/v506/pallets/lending ; documentation, "open-short" (https://www.bittensor.com/docs/tx/open-short) and "open-buy-long" (https://www.bittensor.com/docs/tx/open-buy-long); chain, version 506 live on 15 December 2026 from block 9,729,425, and storage of the `Lending` module: shorts on by block 9,729,834 the same day; shorts and buying longs on, loans of TAO off, 106 open positions and a longest duration of 2,628,000 blocks (the documentation gives 7 days, the code's default of 50,400 blocks; root raised it on 18 December, block 9,751,856), read 21 December 2026, blocks 9,770,526 and 9,770,571.

[^code-pooltax]: Subtensor version 600, `pallets/subtensor/src/coinbase/pool_liquidity_tax.rs` (each block, every pool except root's loses the same fraction of its TAO and of its tokens, and nothing is paid to anyone), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/coinbase/pool_liquidity_tax.rs ; chain storage `PoolLiquidityTaxBps` (1,800, that is, 18% a year), set to 1,800 on 16 December 2026, block 9,737,500; the TAO is burned (`RemovalMode` = `Burn`) and the tokens recycled (`recycle_subnet_alpha` in `coinbase/alpha.rs`); read 21 December 2026, block 9,770,526.
