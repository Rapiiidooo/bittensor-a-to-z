---
title: "Chapter 10. Customers"
---

**What you will learn:** who pays real money for what subnets produce, how that money can reach the token, and why this matters.

### Why customers matter

Everything described so far runs on newly created tokens. That is enough to start a subnet, but not to sustain it: tokens are only worth something if someone values them. In the long run, the strongest reason to value a subnet's token is that the subnet produces something customers pay for, with money that comes from outside Bittensor.

### Who the customers are

A **customer** is anyone who pays for a subnet's output: a company renting computers, a developer paying for AI model answers, an insurer buying weather forecasts. Most customers never touch Bittensor directly. They pay a company, usually run by the subnet's owner, which sells the output of the subnet as a service.

In September 2026, Const said that 23 of the 128 subnets had paying customers.[^keynote] Public figures are partial. One tracker, taopill, listed company revenue for seven subnets in mid-November 2026, six figures self-reported and one estimated by taopill: about $53.6 million a year if the latest 30 days repeated all year. One subnet accounted for most of it: Lium (subnet 51), which rents out computers with graphics cards, at about $35.5 million a year.[^taopill]

### How customer money reaches the token

Customer money arrives in a company's bank account, not on the chain. It reaches the subnet's token only in two ways:

- **Buybacks.** The company chooses to use part of its revenue to buy its subnet's token on the market, which supports its price. This is a choice, not a rule, and companies make it to very different degrees.
- **Gamma.** Since 9 November 2026, a customer can pay for a service directly on the chain by giving up some of the subnet's token in exchange for dollar-valued credits to spend on that service. The tokens given up are removed from circulation. In mid-November 2026 nine subnets had it enabled.[^ts-gamma] Chapter 18 explains it in detail.

### The gap between rewards and revenue

The new TAO the network creates is worth far more than the revenue subnets report. In mid-November 2026, the network's 3,600 new TAO a day were worth about $249 million a year at the price of the time, roughly 4.6 times the $53.6 million a year of revenue that taopill listed.[^calc] Put differently, most of what participants earn today is paid by the network's newly created tokens, not by customers. Chapter 18 examines what that means.

### In practice

The subnets with the largest reported revenue in November 2026 all sell something easy to price and easy to check: computing power, AI model answers, or routing requests between AI providers. Part VI explores why.

### A misconception to avoid

*"A subnet with large rewards must have large revenue."* Not necessarily. A subnet's rewards come from the network and depend on its token's price; its revenue comes from customers. The two can be very far apart.

### Summary

- **Customers** pay for what subnets produce, usually through a company that sells the subnet's output as a service.
- In mid-November 2026, reported revenue was concentrated in a few subnets selling computing power and AI services, led by Lium (about $35.5 million a year).
- Customer money reaches a subnet's token through **buybacks**, a company's choice, or **gamma**, payment on the chain that removes tokens from circulation.
- Today the network's newly created tokens are worth several times what subnets report as revenue.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa

[^taopill]: taopill.ai (Unsupervised Capital), company revenue (self-reported by teams, not verified) and subnet revenue (buybacks), data through 15 November 2026, read 16 November 2026. https://taopill.ai

[^ts-gamma]: Chain events `GammaMinted` and `GammaSpent` and gamma storage, read through Taostats on 16 and 17 November 2026; subtensor version 490, `subnets/gamma.rs`.

[^calc]: Calculation by the author from the figures cited in the same passage.
