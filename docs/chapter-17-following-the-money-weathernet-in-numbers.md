---
title: "Chapter 17. Following the money: WeatherNet in numbers"
---

**What you will learn:** how all the flows of Part IV fit together, followed through one day of WeatherNet, and what holds a subnet token's price up.

All the numbers in this chapter are invented to make the arithmetic easy to follow. The rules they illustrate are the real ones, as of November 2026.

### The starting point

| | WeatherNet today |
|---|---|
| Tokens issued so far | about 1 million |
| Pool | 10,000 TAO and 500,000 tokens |
| Price | 0.02 TAO per token |
| Share of new TAO | 0.5%, 18 TAO a day |
| Root's cut | about 20% |
| Split | default: miners 41%, validators 41%, owner 18% |

### One day of new tokens

| Who | Tokens | Worth, at 0.02 TAO |
|---|---|---|
| Miners | 2,952 | 59 TAO |
| Root's validators and stakers | 1,440 | 29 TAO |
| WeatherNet's validators and stakers | 1,512 | 30 TAO |
| Clara | 1,296 | 26 TAO |
| **Total** | **7,200** | **144 TAO, about $27,300** |

### One day of new TAO

WeatherNet's 18 TAO a day go into its pool by injection, with about 900 new tokens. The price stays at 0.02 TAO; the pool grows from 10,000 to 10,018 TAO.

### The gap

Put the two tables side by side. Each day, WeatherNet pays out new tokens worth about 144 TAO. Each day, the network adds 18 TAO to its pool, and even that TAO does not buy anything: it deepens the pool without lifting the price.

So when Ben sells his tokens to pay for his servers, someone else must be buying, or the price falls. The new TAO from the network does not, on its own, cover the value of what the subnet pays out.

How fast would the price fall? If WeatherNet's miners sold all their tokens every day for a month and nobody bought, the price would fall from 0.02 to about 0.0146 TAO, 27% lower. If the owner and WeatherNet's own validators and stakers sold everything too, it would fall to about 0.011, 44% lower. In both cases the daily injection keeps adding depth, but it does not stop the decline.

### What holds the price up

Four things can be on the other side of those sales.

1. **Stakers** who buy WeatherNet's token because they expect it to be worth more later. This is the main buyer on most subnets today, and it rests on expectations.
2. **Buybacks by Clara's company**, using money the insurer pays for forecasts (Chapter 18).
3. **Gamma purchases** by customers who pay for WeatherNet's service on the chain, burning WeatherNet's tokens (Chapter 18).
4. **The network's chain buys**, once WeatherNet is older (below).

The first depends on belief; the second and third depend on customers. This is the central fact of Bittensor's economy: a subnet token holds its value over time only if people keep wanting to own it, and the most durable reason to want it is that the subnet earns real money.

### WeatherNet grown up

Fast forward a few years. WeatherNet has become one of the largest subnets.

| | WeatherNet today | WeatherNet, a few years later |
|---|---|---|
| Tokens issued so far | about 1 million | about 6.7 million |
| Root's cut | about 20% | about 5% |
| WeatherNet's own validators' share | about 21% | about 36% |
| Share of new TAO | 0.5%, 18 TAO a day | 5%, 180 TAO a day |
| Price | 0.02 TAO | 0.05 TAO |
| New tokens the network may add to the pool | about 3,600 a day | about 930 a day |
| TAO added by injection | 18 a day (all of it) | about 47 a day |
| TAO used for chain buys | none | about 133 a day (74%) |

Two things have changed. Root's cut has shrunk, so WeatherNet's own validators and stakers keep most of their slot. And most of WeatherNet's TAO now buys its token from the pool, so the network itself has become a steady buyer, about 133 TAO a day against 7,200 new tokens worth 360 TAO.

### The flow in one picture

```text
                   NETWORK: 3,600 new TAO a day
                                  │
          shared by each subnet's average token price, after the gate
                                  │
                                  ▼  WeatherNet's share (18 TAO a day)
   ┌──────────────────── WeatherNet's pool ─────────────────────┐
   │   TAO drawer  ◄── injection (young) or chain buys (older)  │
   │   token drawer                                             │
   └─────▲───────────────────────────────────────────▲──────────┘
         │ sell tokens for TAO                       │ buy tokens with TAO
         │                                           │
  Miners, validators, owner,              Stakers; buybacks from revenue;
  root stakers when they claim            gamma purchases by customers
         ▲
         │ 7,200 new WeatherNet tokens a day
         │ (miners 41%, validators 41% incl. root's cut, owner 18%)
   SUBNET: WeatherNet creates its own tokens
```

### A misconception to avoid

*"The network's TAO pays the miners."* Only indirectly, and only partly. Miners are paid in new subnet tokens; the TAO they receive when they sell comes from whoever buys those tokens in the pool. The network's TAO deepens the pool of a young subnet and buys tokens for an older one, but the value of what a subnet pays out usually exceeds the TAO it receives.

### Summary

- A young WeatherNet pays out 7,200 tokens a day, worth about 144 TAO, while receiving 18 TAO a day, all of it injected.
- Injected TAO deepens the pool but does not lift the price, so participants' sales must be met by buyers or the price falls.
- The buyers are stakers (on expectations), the owner's buybacks and customers' gamma purchases (on revenue), and, for older subnets, the network's chain buys.
- As a subnet grows, root's cut shrinks, its own validators keep more, and most of its new TAO becomes chain buys.
- In the long run, a subnet token holds its value only if people keep wanting it; real revenue is the most durable reason.
