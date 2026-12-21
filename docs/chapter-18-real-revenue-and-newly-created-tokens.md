---
title: "Chapter 18. Real revenue and newly created tokens"
---

**What you will learn:** how much customers really pay subnets, how that money reaches the tokens, and how it compares with what the network creates.

### Two kinds of money

Two kinds of money flow through Bittensor, and they should never be added together.

- **Newly created tokens**, from the network: new TAO and new subnet tokens (Chapters 12 to 15).
- **Customer money**, from outside: what companies and people pay for what subnets produce.

Newly created tokens are guaranteed by the rules and paid whatever the subnet produces. Customer money exists only if the subnet produces something someone wants. Chapter 17 showed why the second matters: it is the most durable reason for anyone to buy a subnet's token.

### What customers paid, as far as anyone can tell

Public figures are partial and come in two kinds that must not be mixed.

- **Company revenue:** what the company behind a subnet says it earns from customers. The tracker taopill listed seven subnets in mid-November 2026, totalling about $53.6 million a year, based on 30 days annualised: Lium (subnet 51) $35.5 million, Targon (subnet 4) $7.8 million, SayGM (subnet 28) $6.0 million (estimated by taopill), Engy (subnet 53) $2.4 million, Almanac (subnet 41) $1.4 million, Bitcast (subnet 93) $383,000 and ReadyAI (subnet 33) $91,000. These figures are self-reported by the teams, and taopill says so.[^taopill]
- **Subnet revenue:** what teams spent buying back their own subnet's token. Taopill put this at $26.0 million a year across 16 subnets ($2.14 million over the 30 days). Buybacks happen on the chain, so they can be checked: for 11 of the 16 subnets, the chain matched taopill's figure within 10%.[^reconcile]

In September 2026, Const said that 23 of the 128 subnets had paying customers, without giving the full list.[^keynote]

### Buybacks

A buyback is a choice, not a rule. A company decides to spend part of its revenue on its subnet's token and, often, to burn what it buys. In the 30 days to 15 November 2026, Lium's owner spent a net 4,960 TAO, about $1.05 million, on its own token, roughly a third of the monthly revenue Lium reports.[^reconcile]

Checking buybacks needs care, because burning is not the same as buying. On one large subnet, a single account burned about $434,000 worth of tokens in a month without buying any in that period: it burned tokens it already held or had earned.[^reconcile] A burn reduces supply, but only a purchase brings new money into the pool.

### Gamma, in detail

**Gamma** lets a customer pay for a subnet's service on the chain itself. It works like a prepaid card:

1. **Buying credit.** The customer gives up some of the subnet's tokens, or pays TAO, which buys the subnet's tokens from the pool. Either way, those tokens are burned. In exchange the customer receives credits valued in US dollars.
2. **Spending credit.** As the customer uses the service, the credits are charged, and each charge is recorded on the chain. In mid-November 2026 the charge was made by an account the customer had authorised, normally the subnet's.
3. **The limits.** In mid-November 2026 credits could not be transferred or turned back into tokens; they could only be spent on that subnet's service.

Both rules changed within a month of these figures: since 20 November a charge is signed by the key that made the deposit, and since 3 December credits can be transferred between wallets.[^bt-releases]

The dollar value of credits uses the lower of the current price and a slowly adjusting price, so a sudden spike in the token's price does not buy more credit. A dollar price for TAO is supplied to the chain by a single account appointed by the network's administrators.[^docs-gamma]

For the token, a gamma purchase does two good things at once: buying tokens with TAO lifts the price, and burning them reduces supply. Owners can also devote up to 10% of their subnet's new tokens per target to buying and burning other subnets' tokens through gamma.

Gamma was switched on by the network's administrators on 9 November 2026.[^ts-gamma] In its first week, to 17 November, there were 84 purchases of credit and 108 charges on six subnets, totalling about $45,600 charged, of which $43,223 was a single charge on Lium. On subnet 80, all 81 charges were made by the customers themselves rather than by the subnet's account, so they show credit being used up but not a seller charging for a service. No subnet yet devoted part of its new tokens to buying other subnets' services.[^ts-gamma]

### The gap

At November 2026 prices, the network's new TAO was worth about $249 million a year. That is about 4.6 times the $53.6 million of self-reported company revenue, and about 9.6 times the $26.0 million that teams spent on buybacks.[^calc] Most of what Bittensor's participants earn today is paid by newly created tokens, and its value rests on people's expectations of future revenue more than on present revenue.

### What the earning subnets have in common

The subnets with the largest reported revenue sell things that are easy to price and easy to check: rented computing power, ordinary or sealed (Lium, Targon), AI model answers (Engy), and similar services. Customers already buy these things elsewhere, know what they should cost, and can verify that they got them. The best-documented case, Lium, also turns part of its revenue into buybacks on a scale that the chain confirms.

### What may change

The network today shares new TAO by token prices, which mix expectations and revenue. The proposal for early 2027 described in Chapter 14, measuring buying from outside Bittensor, would tie new TAO more directly to outside money.[^keynote] Gamma already records some customer payments on the chain. Both point the same way: towards rewarding subnets for money that comes from outside.

### WeatherNet

Clara's company signs the insurer for $20,000 a month. She chooses to spend half of it on WeatherNet's tokens and burn them: $10,000 a month, about 53 TAO, or under 2 TAO a day. Against the 144 TAO of tokens WeatherNet pays out every day (Chapter 17), that is small. It matters anyway, because it is a buyer that does not depend on anyone's expectations, and it can grow with each new customer. Later, the insurer could pay through gamma instead, which would make every payment visible on the chain.

### In practice

The largest subnets by reported revenue in November 2026 (Lium, Targon, Engy) were also among the largest by token value and share of new TAO (Chapter 24). The reverse does not always hold: several of the ten largest subnets by token value did not appear in taopill's company-revenue list at all.

### A misconception to avoid

*"Registration fees and owner burns are subnet revenue."* They are not. Registration fees buy the subnet's own tokens, which are recycled (Chapter 5), and an owner who routes miners' pay to their own keys is withholding newly created tokens, which are burned or recycled. Neither is money paid by customers. Revenue is customer money, and on the chain it shows up only as buybacks or gamma purchases.

### Summary

- Keep **newly created tokens** and **customer money** apart; only the second shows that a subnet produces something people want.
- In mid-November 2026, self-reported company revenue for seven subnets was about $53.6 million a year (Lium $35.5 million); teams' buybacks were about $26.0 million a year, mostly confirmed on the chain.
- **Buybacks** are a company's choice; burns are not buybacks unless the tokens were bought.
- **Gamma** lets customers pay on the chain with dollar-valued credits bought by burning the subnet's tokens; it went live on 9 November 2026 and was still small.
- The network's new TAO was worth about 4.6 times reported company revenue and 9.6 times buybacks.
- The subnets that earn sell things that are easy to price and check.

### What comes next

Part IV followed the money. The next question is what happens inside the competitions that receive it. Part V opens up a single subnet: its life from registration to removal, how its slots work, Yuma Consensus step by step, and the tools its owner has.

[^taopill]: taopill.ai (Unsupervised Capital), company revenue (self-reported by teams, not verified) and subnet revenue (buybacks), data through 15 November 2026, read 16 November 2026. https://taopill.ai

[^reconcile]: Reconciliation of taopill's buyback figures against trades and burns on the chain, 17 October to 15 November 2026, made during the research for this book from Taostats trade, burn and price data. Not published.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa

[^bt-releases]: Bittensor release notes index (versions 493, chain 20 November 2026; 494, chain 23 November; 498, chain 3 December; 502, chain 10 December), read 11 December 2026. https://www.bittensor.com/releases

[^docs-gamma]: Bittensor documentation, "Gamma" (https://www.bittensor.com/docs/guides/gamma) and "Services" (https://www.bittensor.com/docs/guides/services) guides; Taostats documentation, gamma protocol change (5 November 2026).

[^ts-gamma]: Chain events `GammaMinted` and `GammaSpent` and gamma storage, read through Taostats on 16 and 17 November 2026; subtensor version 490, `subnets/gamma.rs`.

[^calc]: Calculation by the author from the figures cited in the same passage.
