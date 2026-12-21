---
title: "Chapter 5. Miners"
---

**What you will learn:** what miners do, how they get a place in a subnet, how they can lose it, and what drives them.

### What a miner does

A miner is whoever does the work a subnet asks for. The work depends entirely on the subnet. In WeatherNet it is forecasting. In other subnets a miner might rent out a computer with powerful graphics cards, run an AI model that answers questions, store files, write code, or submit a trained model for testing.

What all miners share is their position: they are competitors. They are paid according to how their work scores against everyone else's in the same subnet, not according to how hard they work or how much they spend.

### Getting a slot

Each subnet has a limited number of places, called **slots**. The owner sets that number, within limits: at least 64, and at most 256 divided by the number of competitions the subnet runs (Chapter 22), or up to 2,500 on a subnet that uses Null consensus (Chapter 21).[^code-owner-slots] In November 2026, 116 of the 128 subnets had 256 slots each.[^ts-subnets] Every slot is identified by a number, its **UID**, and is held by one hotkey (Chapter 4).

To take a slot, a miner pays a **registration fee** in TAO. The fee floats with demand: each registration makes the next one more expensive, and the price then decays back down over time. The owner sets the limits it moves between: a floor, always below 1 TAO, and a ceiling, always above 0.1 TAO.[^code-owner-slots] On 16 November 2026 it ranged from 0.0005 TAO to 3.16 TAO depending on the subnet, with a median of about 0.022 TAO.[^ts-subnets] This fee is not paid to anyone. The TAO buys the subnet's own tokens from its market, where the TAO stays (Chapter 13), and the tokens it buys are recycled, that is, returned to the pool of tokens yet to be created (Chapter 12).[^code-registration] On a few subnets, part of those tokens is kept as the miner's deposit instead (Chapter 20).

### Losing a slot

Slots are scarce, so a subnet that is full makes room for each newcomer by removing someone. The rule is simple: the participant earning the least, among those not currently protected, loses their slot.

The protection is called **immunity**. A newly registered participant cannot be removed for a set period, which gives them time to show what they can do. On most subnets in November 2026 this was 5,000 blocks, about 17 hours; others set it shorter or longer.[^ts-subnets]

In WeatherNet, a newcomer, Diego, registers with a new forecasting model. For his first 17 hours he cannot be removed. If his forecasts score well, he earns enough to stay. If they do not, he becomes the lowest earner once his immunity ends, and the next newcomer takes his place.

### What drives a miner

A miner's decision is economic. They compare what they expect to earn, which depends on their score and on the value of the subnet's token, with what the work costs them: hardware, electricity, cloud fees, AI model costs, and their own time. Part IV explains why the token's value matters as much as the score.

This creates healthy pressure: a miner who improves earns more, and a miner who stops improving is eventually pushed out. It also creates temptations. A miner who can earn the same score without doing the work, by copying another miner's answers, by registering many slots with the same answer, or by exploiting a flaw in the scoring, will be tempted to. Much of subnet design (Part VII) is about making the honest path the most profitable one.

### In practice

Miner pay is not always what the rules suggest. Some owners have routed part or all of their miners' share to their own keys, where it is burned or recycled (Chapter 22), so that little reaches actual miners. In one measurement in November 2026, 25 subnets had withheld all of their miners' share in the latest payout period, and 39 had withheld some.[^ts-subnets] The network now penalises this (Chapter 14), but a prospective miner should always check how much a subnet really pays out, not just its stated rules.

### A misconception to avoid

*"Once you have a slot, you keep it."* A slot is never permanent. On a full subnet, anyone who becomes the lowest earner after their protection period ends can be replaced at any moment by a newcomer willing to pay the fee.

### Summary

- A miner does whatever work a subnet asks for and is paid according to how that work scores against other miners.
- A miner takes a **slot** (identified by a **UID**) by paying a floating registration fee; most subnets have 256 slots, and the owner sets both the number and the fee's limits.
- New miners are protected for an **immunity** period; afterwards, on a full subnet, the lowest earner is replaced by the next newcomer.
- Miners weigh expected pay, which depends on their score and on the token's value, against their costs.
- The temptation to fool the scoring rule is permanent, which is why subnet design matters so much.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^code-owner-slots]: Subtensor version 600, `pallets/admin-utils/src/lib.rs`, `sudo_set_max_allowed_uids`, `sudo_set_min_burn` and `sudo_set_max_burn` (open to the subnet's owner and to the administrators), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/admin-utils/src/lib.rs , with the limits `MinBurnUpperBound` (1 TAO) and `MaxBurnLowerBound` (0.1 TAO) in `runtime/src/lib.rs`, https://github.com/RaoFoundation/subtensor/blob/v600/runtime/src/lib.rs , and `pallets/subtensor/src/subnets/mechanism.rs`, `epoch_uid_budget` and `ensure_max_uids_over_all_mechanisms` (256 slots shared among a subnet's competitions, or 2,500 under Null consensus), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/subnets/mechanism.rs ; chain storage `MinAllowedUids` (64, the default, on every subnet), read 21 December 2026, block 9,770,526.

[^code-registration]: Subtensor version 490, `pallets/subtensor/src/subnets/collateral.rs`, `pay_registration`, and version 600, `pay_registration_with_result` (the fee buys the subnet's tokens from its pool, and the tokens bought are taken off the subnet's issued total, except the part held as a deposit), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/subnets/collateral.rs . Read 21 December 2026. The documentation says that the TAO itself is recycled; the code decides.
