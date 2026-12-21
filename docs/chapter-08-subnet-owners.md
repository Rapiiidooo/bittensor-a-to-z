---
title: "Chapter 8. Subnet owners"
---

**What you will learn:** how someone creates a subnet, what an owner controls, how owners are paid, and what can make them lose their subnet.

### Creating a subnet

An owner creates a subnet by paying a **registration cost** in TAO. The cost rises each time someone registers a subnet and then falls back gradually over a few days. The four registrations of 9 to 15 November 2026 each cost about 86 TAO, and the price stood at about 136 TAO on 16 November; in the two weeks before, registrations cost 227 to 253 TAO.[^ts-reg] That TAO is not paid to anyone: it becomes the starting funds of the new subnet's market (Part IV).[^docs-subnets]

The oldest subnets paid on other terms. Before subnets had their own tokens, the TAO was locked, not spent. When those tokens arrived, on 13 February 2025 (Chapter 23), the chain gave each owner their locked TAO back, except 1 TAO that started the subnet's market. Of the 64 subnets that existed that day, 50 still held their place on 21 December 2026, and 49 of them had been refunded this way (subnet 1 had nothing locked): in the end, registering had cost their owners 1 TAO.[^chain-refund]

The owner then writes the subnet's rules, usually as software that miners and validators run: what the task is, how validators test it, and how scores are calculated.

### The 128-place limit

In mid-November 2026 Bittensor allowed at most 128 subnets, and all 128 places were taken. So every new subnet had to replace an existing one. (At the end of November the limit was raised to 160, so for a while new subnets could be added without removing any; Chapter 23.) When someone registers a new subnet, the network removes the existing subnet whose token has had the lowest price, among those not currently protected.

New subnets are protected for 60 days (432,000 blocks).[^ts-net] After that, a subnet whose token sinks to the bottom of the rankings can be removed the next time anyone registers. Between early October and mid-November 2026, twelve new subnets were registered, each replacing a removed one.[^ts-reg]

### What an owner controls

An owner has real power over their subnet:

- **The rules of the competition,** through the software miners and validators run.
- **Many settings,** such as the number of slots, how long newcomers are protected, and whether commit-reveal is on. A few settings are reserved for the network's administrators, including how often validators can send scores (Chapter 11).
- **How the subnet's new tokens are split,** within limits. By default the owner receives 18%, validators and their stakers 41%, and miners 41%. Since October 2026 an owner can set their own share anywhere from 0 to 33%, and must leave miners at least 33% (Chapter 15).[^code-split]

### How owners are paid

An owner receives their share of the subnet's new tokens. Like every other share, its real value depends on the price of the subnet's token. An owner can also run a company around the subnet that sells what it produces to customers (Chapter 10).

### What can make an owner lose their subnet

- **Removal at the bottom of the rankings,** once the 60-day protection ends.
- **Penalties for withholding miners' pay.** An owner who routes miners' share to their own keys now loses part of the subnet's share of new TAO in proportion.[^code-coinbase]
- **A change of owner by the holders.** Since August 2026, holders of a subnet's token can lock it behind a hotkey to build up "conviction". After a subnet is a year old, ownership can pass to the hotkey with the most conviction, if it exceeds 18% of the eligible tokens.[^docs-conviction] In other words, an owner who neglects a subnet can, in principle, be replaced by its committed holders.

### Who controls a new subnet on day one

There is a subtlety that surprises many new owners. When a subnet starts, its token has just been created and few people hold it, so its validators have little stake of their own. To avoid a subnet with no credible judges, the network by default lends the backing of root's validators (Chapter 9) to the owner's own validator. In practice, on day one, the owner's validator holds most of the influence, and the owner effectively decides who gets paid until independent validators build up their own stake.[^code-parent]

### In practice

A subnet can be financed collectively: a **crowdloan** lets many people contribute TAO towards the registration cost, and contributors then receive a share of the owner's earnings. Others turn part of the miners' registration fee into a deposit, called **collateral**, which is returned gradually as the miner earns and is lost if the miner is removed before earning it back: in November 2026, three subnets did this.[^ts-subnets]

### A misconception to avoid

*"Owning a subnet is permanent."* It is not. A subnet can be removed after 60 days if its token falls to the bottom, an owner who takes miners' pay is penalised, and after a year committed token holders can take ownership.

### Summary

- An owner creates a subnet by paying a registration cost in TAO (about 86–136 TAO in mid-November 2026) and writes its rules.
- In November 2026 there were only 128 places, so each new subnet replaced the lowest-priced unprotected one; new subnets are protected for 60 days.
- Owners control the rules, many settings, and how new tokens are split (owner share 0–33%, miners at least 33%).
- Owners can lose their subnet through removal, penalties for withholding miners' pay, or a transfer of ownership to committed holders after a year.
- On day one, the owner's validator holds most of the influence, by default.

[^ts-reg]: Taostats, subnet registration history and registration cost, 4 October to 16 November 2026.

[^docs-subnets]: Bittensor documentation, "Subnets" guide (https://www.bittensor.com/docs/guides/subnets) (registration, removal and dissolution, crowdloans and leases, trimming).

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-split]: Subtensor version 490, `subnets/emission_weights.rs` (the five-slot split, root's share, gamma shares); Bittensor documentation, "eTAO" guide (https://www.bittensor.com/docs/guides/etao).

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^docs-conviction]: Bittensor documentation, "Conviction" (https://www.bittensor.com/docs/guides/conviction); Taostats documentation, "Conviction"; chain storage read 16 November 2026.

[^code-parent]: Subtensor version 490, `AutoParentDelegationEnabled` in `lib.rs` (root validators lend their backing to new owners by default); chain storage read 16 November 2026 (four opt-outs).

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^chain-refund]: Chain storage read through archive nodes on 21 December 2026: `SubnetLocked` at block 4,920,350, and each owner's balance at blocks 4,920,350 and 4,920,351 (it rose by exactly the TAO locked on their subnet minus 1 TAO; subnet 1 had nothing locked); `NetworkRegisteredAt` then and at block 9,770,526 (unchanged for 50 subnets). Subtensor, `migrations/migrate_rao.rs`, https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/migrations/migrate_rao.rs .
