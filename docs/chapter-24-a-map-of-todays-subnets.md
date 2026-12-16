---
title: "Chapter 24. A map of today's subnets"
---

**What you will learn:** what the 128 subnets actually produce, how their work is checked, and where the money goes.

All figures in this chapter come from a census of the 128 subnets made for this book's research on 18 November 2026, unless stated otherwise. Each subnet was classified by what its miners produce and how validators check it, from its code, documents and on-chain data. Classifications are judgements, of medium confidence on average.[^census]

### What subnets produce

The 128 subnets fall into five broad groups.

| Group | What miners produce | Subnets | Share of new TAO |
|---|---|---|---|
| Raw resources | Computing power, storage, network capacity, sealed (confidential) computers | 13 | 34% |
| Transformations | AI answers, model training, data collection and generation, search, media, code | 64 | 48% |
| Judgements | Forecasts, evaluations, security findings, optimised solutions, trading signals, science | 30 | 13% |
| Coordination | Routing requests to the best supplier | 2 | 1% |
| Other or none | Nothing identifiable, or something unclassifiable | 19 | 4% |

Three things stand out. A small number of resource subnets receive a third of all new TAO. Transformations are the most numerous. And judgements, the work closest to "intelligence" in the sense of Chapter 1, are numerous but receive little.

### How the work is checked

Chapter 22 listed the ways a validator can check work without trusting the miner. Here is how often subnets used each as their main check:

| Main check | Example | Subnets | Share of new TAO |
|---|---|---|---|
| Test the hardware | Prove the computer exists and ran the job | 14 | 45% |
| Fresh tasks | Questions the miner cannot have seen, scored against a reference | 24 | 22% |
| Recompute | Run the work again, or compare duplicate runs | 21 | 17% |
| Exact test | Tests pass, a proof verifies, an exploit works | 23 | 8% |
| Wait for reality | Prices, events or weather settle the answer | 10 | 6% |
| Real usage | Paying users or organic demand | 6 | 2% |
| A judge | An AI model or a person scores quality | 9 | 1% |
| None found | No credible check identified | 21 | 1% |

Hardware tests carry almost half of all new TAO, because the largest subnets rent out computers and serve AI models. Subnets relying on a judge, or with no credible check, receive almost nothing.

### The largest subnets

On 16 November 2026, the ten largest subnets by token value were:[^ts-pools]

| Subnet | Name | Token value (TAO) | Share of new TAO | What it does |
|---|---|---|---|---|
| 51 | Lium | 585,642 | 16.4% | Rents out computers with graphics cards (GPUs) |
| 64 | Chutes | 392,542 | 8.8% | Serves AI models on demand |
| 4 | Targon | 334,396 | 8.1% | Rents out sealed, confidential computers |
| 8 | Vanta | 204,664 | 5.1% | Scores traders' signals on their results |
| 53 | Engy | 186,079 | 4.3% | Serves AI models with proof of which model answered |
| 120 | Affine | 184,968 | 5.8% | Improves AI models through competitions; Const's subnet |
| 44 | Score | 176,298 | 4.2% | Computer vision: models that turn video into structured data, starting with sport |
| 28 | SayGM | 151,161 | 3.9% | Routes AI requests privately to the cheapest source |
| 9 | iota | 123,130 | 3.2% | Trains one shared AI model across many miners |
| 3 | Teutonic | 116,151 | 2.6% | Trains AI models; formerly Covenant AI's Templar |

Five of the ten sell computing power or AI answers.

### How alive they are

| Status | Subnets | Share of new TAO |
|---|---|---|
| Active: a working task and recent development | 59 | 82% |
| Pivoting: renamed or rebuilt within 90 days | 31 | 15% |
| New: registered within 90 days | 14 | 2% |
| Dormant: no development for 60 days, or a single active miner | 13 | under 0.5% |
| Shell: no product or code | 11 | under 0.5% |

About a fifth of subnets were dormant or empty shells, and they received almost no new TAO. The gate (Chapter 14) and the price-based sharing of TAO do what they were designed to do: they starve subnets that nobody values.

### WeatherNet

WeatherNet would sit among the judgements, as a forecasting subnet, with "wait for reality" as its check. That places it in a group with an excellent check, since the temperature cannot be argued with, but, as the next two chapters show, a group that in November 2026 received little TAO and had few customers.

### In practice

WeatherNet's real-life cousin, Zeus (subnet 18), was active in November 2026, with a token valued at about 18,800 TAO, but its share of new TAO was close to zero.[^census] So were the shares of the forecasting subnets Synth (subnet 50) and MANTIS (subnet 123). A good check and an active community are not enough to attract the market's money.

### A misconception to avoid

*"Bittensor's subnets are mostly about artificial intelligence research."* By count, many are; by money, most new TAO goes to subnets selling computing power and AI answers, whose work can be checked cheaply by testing hardware or recomputing.

### Summary

- By group: raw resources (13 subnets, 34% of new TAO), transformations (64, 48%), judgements (30, 13%), coordination (2, 1%), other or none (19, 4%).
- By main check: hardware tests carry 45% of new TAO; judges and subnets with no credible check carry about 2% between them.
- Five of the ten largest subnets sell computing power or AI answers.
- 59 subnets were active, 31 pivoting, 14 new, 13 dormant and 11 shells; dormant and shell subnets received almost nothing.

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.

[^ts-pools]: Taostats, subnet pool data (token prices, market values, trading volume), read 16 November 2026, block about 9,520,300.
