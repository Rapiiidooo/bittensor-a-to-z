---
title: "Chapter 25. What successful subnets have in common"
---

**What you will learn:** how to judge whether a subnet is succeeding, which subnets pass that test, and what they share.

### What "success" means

A rising token price alone is a poor measure: prices move with the rules for sharing TAO, with the price of TAO itself (down 29% over the 30 days to mid-November 2026) and with sentiment. A study made for this book's research in November 2026 used five measures together:

1. revenue from customers, keeping self-reported company revenue apart from buybacks visible on the chain (Chapter 18);
2. token value and its trend;
3. evidence of real use;
4. survival;
5. public praise from Const, as a signal of attention, not of revenue.

A subnet counted as successful if at least two of the first, second, third and fifth were clearly positive.[^success]

### The subnets that pass

Twelve subnets passed. The seven with a company revenue figure were:

| Subnet | What it sells | Revenue signal, November 2026 | Token price over 180 days |
|---|---|---|---|
| Lium (51) | GPU rental | $35.5 million a year self-reported; buybacks confirmed on the chain | +120% |
| Targon (4) | Confidential computers | $7.8 million self-reported; buybacks confirmed | +2% |
| Chutes (64) | AI models on demand | Secondary reports of $3–5 million a year; no buybacks in the last 30 days | −12% |
| Engy (53) | AI answers with proof of model | $2.4 million self-reported; burns of matching value found on the chain | +575% |
| SayGM (28) | Private, low-cost AI routing | $6.0 million estimated by taopill; buybacks not confirmed | +135% |
| Almanac (41) | A prediction-market terminal | $1.4 million self-reported; burns of matching value found on the chain | +53% |
| Bitcast (93) | Sponsored video content | $383,000 self-reported; buybacks not confirmed | +6% |

Self-reported revenue is not audited.[^taopill] Even so, the pattern is consistent enough to learn from. The table describes these subnets against the study's measures in November 2026; it is not a ranking of investments, and prices have moved since.

### What they have in common

**1. A unit that people already buy at a known price.** A GPU-hour, an AI answer, a gigabyte stored, a trade. The customer can compare with alternatives, and the subnet can price its output. The largest revenues all come from computing power, AI answers or routing.

**2. A check that is cheap and certain.** Lium's and Targon's validators test the hardware; Engy's verify which model produced an answer; Almanac's miners trade with real money, so their profit is the score. None of these four depends on someone's opinion.

**3. A company in front.** Every revenue figure in the table is a company's: the subnet is its supply chain, and the company provides the website, the billing and the customer support. Customers rarely touch Bittensor.

**4. Something a central provider cannot easily promise.** Several winners sell privacy or proof, not only a lower price: sealed computers (Targon), private routing (SayGM), proof of which model answered (Engy). A pure commodity with no such edge struggled (Chapter 26).

**5. Revenue that reaches the token visibly.** Lium and Targon buy back their tokens from identifiable accounts, and the purchases can be read on the chain. For Engy and Almanac, burns of the same value were found; whether those tokens were bought in the period was not checked. Stakers can see the outside money arriving.

### What they do not have in common

Two ideas often repeated did not hold up in the study:

- **"Start with an existing business."** No winner was found to have had a paying customer before launch. Several found their product by changing course: Engy began as a trading subnet, Almanac as a sports-prediction subnet.[^success]
- **"Be cheaper than the big providers."** Some winners are cheaper, others are not, and some do not compete on price at all.

### Even winners depend on new tokens

For most subnets in the table, the network's new TAO was worth far more than reported revenue. Only Lium's and Almanac's self-reported revenue came close to the value of their share of new TAO: about 0.9 and 0.8 times. For the other five, the ratio ran from about 0.1 to 0.6 (estimates).[^success] Successful subnets in November 2026 were still largely paid for by the network.

### The intelligence subnets

Subnets that produce trained models, forecasts or research agents, the work closest to Bittensor's original promise, had no verified customer revenue in November 2026. Some still held large token values on expectations about their results: Affine, Const's own subnet, was valued at about 185,000 TAO.[^ts-pools] Their tokens rest on expectations, and Chapter 26 shows what happens when expectations change.

### WeatherNet

Measured against the five points, WeatherNet scores well on the check (reality settles every forecast) and on having a company in front (Clara's). It is weaker on the unit: a forecast has no posted market price the way a GPU-hour does, and the insurer must be convinced that WeatherNet's forecasts are worth more than free ones. Clara's strongest move is to sell what a central provider struggles to promise: forecasts whose accuracy is recorded publicly, round after round, on the chain.

### In practice

The clearest success, Lium, combines most of these points: a unit people already rent by the hour, a hardware test, a company with billing, and buybacks that the chain confirms within 1% of what the tracker reports.[^reconcile]

### A misconception to avoid

*"The best subnets are the ones with the cleverest incentive mechanism."* Not by the evidence. Several of the most admired mechanisms had no customers; the subnets with real revenue mostly sell something simple that customers already buy.

### Summary

- Judge a subnet by several measures together: revenue (self-reported and on-chain apart), token trend, real use, survival.
- The subnets with the most revenue in November 2026 sold computing power, AI answers or routing.
- What they shared: a unit with a known outside price, a cheap and certain check, a company in front, something a central provider cannot easily promise, and buybacks visible on the chain.
- Even the winners were mostly paid by new tokens; only Lium's and Almanac's revenue approached the value of their share of new TAO.
- Intelligence-producing subnets had no verified customer revenue and held value on expectations.

[^success]: Study of successful and failed subnets, made during the research for this book on 17 November 2026 from Taostats pool histories (from March 2025), taopill, Const's posts and ecosystem press. Not published.

[^taopill]: taopill.ai (Unsupervised Capital), company revenue (self-reported by teams, not verified) and subnet revenue (buybacks), data through 15 November 2026, read 16 November 2026. https://taopill.ai

[^ts-pools]: Taostats, subnet pool data (token prices, market values, trading volume), read 16 November 2026, block about 9,520,300.

[^reconcile]: Reconciliation of taopill's buyback figures against trades and burns on the chain, 17 October to 15 November 2026, made during the research for this book from Taostats trade, burn and price data. Not published.
