---
title: "Chapter 14. How the network shares out new TAO"
---

**What you will learn:** how the network decides each subnet's share of the 3,600 new TAO a day, and what that TAO does when it reaches the subnet's pool.

### Price as the signal

The network needs a rule for dividing new TAO among 128 subnets. It cannot judge whether weather forecasts are worth more than computing power. Instead, it lets the market judge: since June 2026, a subnet's share of new TAO depends on the price of its token.[^runtime] The more people are willing to pay for a subnet's token, the larger its share.

### A slow average

The network does not use the price of the moment. It uses a slow **moving average** of the price, which reacts over a period of months (one guide puts its window at about 93 days).[^lb-ema] Three consequences follow:

- a sudden surge in a token's price barely changes the subnet's share the same day;
- someone who buys a large amount of a token for a few hours to win more TAO gains almost nothing;
- a subnet whose price rises and stays high sees its share grow gradually, over weeks.

### A penalty for withholding miners' pay

The average price is then reduced in proportion to any share of miners' pay that the owner routed to their own keys (Chapter 8). The result is the subnet's **claim** on new TAO: a number that rises with its average price and falls if its owner withholds miners' pay. An owner who withholds half of what miners should earn sees their subnet's claim halved; an owner who withholds all of it receives no new TAO at all.[^code-coinbase]

### The gate: small subnets get little or nothing

Since July 2026, each subnet's claim passes through a **gate** that favours larger subnets. Below a threshold, a subnet's share is pushed towards zero; above it, a subnet keeps nearly its full share. The threshold was about 0.9% of all subnets' combined claims, and the gate is smooth:[^code-coinbase]

| A subnet's claim, compared with the threshold | Share of its claim it keeps |
|---|---|
| Twice the threshold | about 89% |
| At the threshold | 50% |
| Half the threshold | about 11% |
| A quarter of the threshold | about 1.5% |

For comparison, an equal split among 128 subnets would give each about 0.8%, just below the threshold. So the gate takes TAO away from most subnets: about three quarters of them in November 2026. The network then divides the 3,600 TAO a day in proportion to the claims that remain after the gate, so the TAO taken from small subnets goes to the others, and the whole amount is always shared out.[^ts-subnets]

### Other conditions

A subnet also receives nothing unless all of the following are true:

- its owner has started it (a single action after registration, which can be made immediately);
- it is accepting new miners;
- the network's administrators have not switched off its TAO (Chapter 11). A switched-off subnet's share goes to the others, while its own token payments to miners and validators continue.[^code-coinbase]

### How the rule has changed

This rule is recent, and it has changed three times in less than a year:

- from November 2025, shares followed **net flows**: how much TAO people staked into a subnet minus how much they took out;
- from 23 June 2026, shares followed the **average price**, reduced for withheld miners' pay;
- from 27 July 2026, the **gate** was added.[^runtime]

A further change has been proposed: Const said in September 2026 that the network would start measuring buying from outside Bittensor and use it in sharing out TAO, and to "expect it in early 2027".[^keynote]

### What the TAO does when it arrives

Once a subnet's share is decided, the TAO goes to its pool, where it does one of two things.

1. **It is added to the pool, together with new subnet tokens.** The network creates new subnet tokens worth the same amount at the current price and puts both into the pool's drawers. Because both drawers grow in the same proportion, the price does not change, but the pool becomes deeper, so future trades move the price less. This is called **injection**.
2. **It buys subnet tokens from the pool.** The TAO goes into the TAO drawer and subnet tokens come out, exactly as if someone had bought them. This raises the price. The tokens bought are kept by the network itself, not paid to anyone; buying them is what supports the price. This is called a **chain buy**.[^code-coinbase]

Which of the two happens depends on how young the subnet is. The number of new tokens the network may add to a pool is capped, and the cap is high for a young subnet and shrinks as the subnet issues more tokens over time. A young subnet's TAO therefore mostly goes in by injection, deepening its pool. An older subnet's TAO mostly buys its token, supporting its price. Here "young" means that the subnet has issued few of its own tokens so far; the same measure sets root's cut (Chapter 15).[^code-coinbase]

### WeatherNet

Over the past three months WeatherNet's average price has risen, but its claim is still below the gate's threshold, at about three quarters of it. The gate lets through about 30% of that claim; once the TAO taken from smaller subnets has been shared out, WeatherNet receives 0.5% of new TAO: 18 TAO a day.

WeatherNet is still young, so its injection cap is high. All 18 TAO a day go into its pool by injection, along with about 900 new WeatherNet tokens at 0.02 TAO each. WeatherNet's price does not move as a result, but its pool grows deeper every day.

### In practice

On 16 November 2026, sharing was highly concentrated:

- 32 of the 128 subnets received no new TAO at all. At the same time, 25 subnets were withholding all of their miners' pay, which by itself drops a subnet's share to zero; this probably explains most of the 32;
- the 10 largest recipients received 64.9% of new TAO, and the 20 largest 86.0%;
- the largest recipient, Lium (subnet 51), received 16.4%.[^ts-subnets]

Across the network, only 28% of new TAO was added to pools by injection; the other 72% bought subnet tokens from the pools, because most of the money goes to older subnets.[^ts-subnets]

### A misconception to avoid

*"All the TAO a subnet receives is added to its pool."* Only part of it is. In November 2026, 72% of new TAO was used to buy subnet tokens from the pools. Young subnets mostly receive injections; older ones mostly receive chain buys.

### Summary

- Each subnet's share of new TAO depends on a **slow moving average of its token's price**, reduced in proportion to any miners' pay the owner withholds.
- A **gate** pushes the share of subnets below a threshold (about 0.9% of combined claims) towards zero; the TAO taken goes to the others.
- A subnet receives nothing unless it has started, accepts miners and has not been switched off by the administrators.
- The rule changed three times between November 2025 and July 2026, and a further change is proposed for 2027.
- Arriving TAO is either **injected** with new tokens (price unchanged, pool deeper) or used for a **chain buy** (price supported). Young subnets mostly inject; older ones mostly buy.

[^runtime]: Taostats runtime history (software versions and their dates); Taostats documentation, "How emission works"; subtensor version 490, `coinbase/subnet_emissions.rs`.

[^lb-ema]: Learn Bittensor guides, emissions (https://guides.learnbittensor.org/learn/emissions) (moving-average window of about 92.6 days).

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa
