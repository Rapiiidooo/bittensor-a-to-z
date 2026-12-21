---
title: "Chapter 12. Where TAO comes from"
---

**What you will learn:** how new TAO is created, why there will never be more than 21 million, and where every new TAO goes.

### New TAO every block

Every 12 seconds, when a new block is added to the chain, the network creates new TAO out of nothing. Nobody pays for it: it is written into the record by the chain's own rules. This creation of new tokens is called **emission**.

In November 2026 each block created 0.5 TAO.[^ts-net] With 7,200 blocks a day, that is 3,600 new TAO a day.

### A fixed limit and halvings

There will never be more than 21 million TAO. To approach that limit without reaching it suddenly, emission is cut in half at set points, a rule borrowed from Bitcoin and called a **halving**:

- the first halving happens when half of the 21 million, 10.5 million, has been issued;
- the next when 15.75 million has been issued, halfway between 10.5 million and 21 million;[^code-coinbase]
- and so on, each time halfway to the limit.

By 16 November 2026 about 11.73 million TAO had been issued,[^ts-net] so the first halving had already happened: emission had fallen from 1 TAO per block to 0.5. At 3,600 TAO a day, the next halving, to 0.25 TAO per block, would come around late 2029.[^calc]

### Recycled and burned

Two words describe tokens that leave circulation, and they mean different things.

- **Recycled** tokens are subtracted from the total issued, and will be created again later. In November 2026 ordinary transaction fees were recycled.[^docs-fees] Recycling TAO therefore pushes the next halving slightly later. When a miner registers, it is the subnet's own tokens that are recycled: the TAO paid buys them from the subnet's market and stays there (Chapter 5).[^code-registration]
- **Burned** tokens are destroyed for good. They still count as issued, but nobody can ever use them. Since an upgrade on 16 December 2026, ordinary transaction fees are burned.[^code-removal]

The difference matters when you read statistics. A subnet that "recycles" its fees is not removing tokens permanently; one that "burns" tokens is.

### Where the new TAO goes

Here is the most important fact in this chapter, and the one most often misunderstood: **nobody receives newly created TAO directly.** Not the miners, not the validators, not the owners.[^code-coinbase]

All 3,600 new TAO a day are shared between subnets, and each subnet's share goes into that subnet's market, where its own token is traded (Chapter 13). There it does one of two things: it is added to the market alongside new subnet tokens, or it is used to buy the subnet's token from the market (Chapter 14).

Participants are paid in subnet tokens. When a miner wants TAO, they sell their subnet tokens in that subnet's market, and receive TAO that is sitting there, some of which arrived as new emission. So the new TAO reaches participants only indirectly, through the subnet's market.

### In practice

On 16 November 2026, one TAO was worth $189.67, down 29% over the previous 30 days, and all TAO in existence were worth about $2.23 billion.[^ts-net] At that price, the 3,600 new TAO a day were worth about $683,000 a day, or about $249 million a year.[^calc] That last figure returns in Chapter 18, where it is compared with what customers actually pay.

### A misconception to avoid

*"Miners are paid in TAO, from the network's emission."* They are not. Miners are paid in their subnet's own token. The subnet's share of new TAO goes into the subnet's market, and the value of a miner's pay depends on the price of the subnet's token in that market.

### Summary

- The network creates 0.5 TAO per block, 3,600 a day (November 2026). This is **emission**.
- Supply is capped at 21 million. Emission halves at 10.5 million, 15.75 million, and so on; the first halving has happened, and the next is expected around late 2029.
- **Recycled** tokens will be issued again later; **burned** tokens are gone for good.
- Nobody receives new TAO directly. It all goes into subnets' markets, and participants are paid in subnet tokens.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^calc]: Calculation by the author from the figures cited in the same passage.

[^docs-fees]: Bittensor documentation, "Transactions" (https://www.bittensor.com/docs/concepts/transactions) (fees are recycled).

[^code-registration]: Subtensor version 490, `pallets/subtensor/src/subnets/collateral.rs`, `pay_registration`, and version 600, `pay_registration_with_result` (the fee buys the subnet's tokens from its pool, and the tokens bought are taken off the subnet's issued total, except the part held as a deposit), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/subnets/collateral.rs . Read 21 December 2026. The documentation says that the TAO itself is recycled; the code decides.

[^code-removal]: Subtensor version 600, `pallets/subtensor/src/coinbase/tao.rs`, `note_tao_removal` (one switch decides whether TAO taken out of circulation is burned or recycled), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/coinbase/tao.rs ; chain storage `RemovalMode` (set to burn) and `TotalTaoRecycled` (zero), read 21 December 2026, block 9,770,571. The switch arrived in version 508 (`migrations/migrate_tao_removal_accounting.rs`, https://github.com/RaoFoundation/subtensor/blob/v508/pallets/subtensor/src/migrations/migrate_tao_removal_accounting.rs), live on the chain from block 9,737,440 (16 December 2026). The documentation still says that these fees are recycled; the code decides.
