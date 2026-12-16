---
title: "Chapter 26. Why subnets fail"
---

**What you will learn:** the common ways subnets lose their value or their place, with real cases.

### Failure has several forms

A subnet can fail by being removed, by being starved of new TAO, by losing its token's value, or by quietly ceasing to do anything. The causes below often combine.

### 1. No customer revenue that can be found

The most common pattern among the declines studied: a working mechanism and a good story, but no customer. While the story holds, stakers buy the token on expectations; when the story fades, nothing else supports the price.

- **Ridges (subnet 62)** pays miners for coding agents that improve on real use. Its token value fell from about 238,000 TAO at its peak in October 2025 to about 42,000 in November 2026, down 82%. No revenue for its product could be found.[^success] Its peak came a week before the TaoFlow rule took effect (Chapter 23), and Const later named Ridges among the subnets that "had a massive rise before taoflow" and then underperformed, which he said was "by design".[^x-20260120]
- **Numinous (subnet 6)** runs a forecasting competition that Const called "perfect".[^x-20260209] Its token value fell from about 42,000 TAO in March 2026 to about 13,000, down 69%. Its forecasts are offered through its own product, Eversight, and through a feed for the OpenBB investment platform, but no revenue figure has been published.[^success]

### 2. The owner sells out and leaves

- **Templar (subnet 3)** trained AI models across many miners, a technical achievement, and its token nearly tripled in price in March 2026. On 9 April the tokens held under its owner key and those of Covenant AI's two other subnets were sold within half an hour for 37,202 TAO, most of it before Covenant announced that it was leaving Bittensor (Chapter 23).[^ts-turmoil][^x-covenant-exit] Templar's token fell 52% that day, and many in the community called the exit a rug pull: founders selling out and leaving buyers with a collapsing token.[^intelligence-covenant] By November 2026 it was 71% below its March peak, a period that also saw a change of owner, two changes in how new TAO is shared, and a fall in TAO's own price.[^success] Holders took the subnet over in August, and it is now called Teutonic.[^success][^x-20260814]

Until conviction, nothing in the rules stopped an owner from selling everything and leaving holders with a token whose value rested on trust in that team. Conviction (Chapter 19) was the answer: it ties ownership to tokens locked for the long term, and lets holders take over a subnet its owner has abandoned.

### 3. A commodity in a crowded market

- **Polaris (subnet 49)** rented out computing power, as Lium does, in a market where several subnets already did. According to TAO Daily, it lost its place after its protected period, and the number now belongs to a different project.[^polaris] No revenue figure for Polaris was found. In October 2025 Const wrote: "Polaris being a pure commodity play (compute) has a hard battle to offset cost with revenue. Compute is expensive and the margins are low."[^x-20251024]

The same product carries Lium. What differed, as far as public figures show, was customers, and Lium had them.

### 4. Withholding miners' pay

An owner who routes miners' pay to their own keys, where it is burned or recycled, stops the competition, and since June 2026 also loses the subnet's share of new TAO. In November 2026, 25 subnets were doing this with all of their miners' pay. Some do it deliberately while rebuilding; others have simply stopped. During his dispute with Covenant AI in April 2026 (Chapter 23), Const said he had sold "some of my alpha holdings" in its three subnets "because they were not running, and were on near 100% burn code".[^x-20260410]

### 5. Miners who game the test

Miners are paid for scoring well, which is not always the same as being useful, and they will find any gap between the two. One agent subnet, ORO, published an account of how its miners abused its incentive mechanism and how it stopped them.[^oro-blog] An owner who does not close such gaps quickly ends up paying for cleverness at the test rather than useful work, and customers notice.

### 6. Validators who do not test

Validators who copy others' weights, or test carelessly, make scores meaningless (Chapter 21). The protections help, but on subnets where rankings rarely change, copying remains profitable.

### 7. Too small for the gate

Since July 2026, subnets whose claim on new TAO falls below the gate's threshold receive little or nothing (Chapter 14). Small subnets with good mechanisms can be starved of TAO, which leaves them unable to pay miners much, which keeps them small. The forecasting subnets of Chapter 24 show the effect.

### 8. Removal

Once protected time ends, the subnet with the lowest average price is removed at the next registration. Between early October and mid-November 2026, twelve subnets were removed this way, one for each new registration.[^ts-reg]

### 9. The rules change under it

The way TAO is shared changed three times in less than a year (Chapter 14), and the split of new tokens changed in October 2026 (Chapter 15). A subnet whose economics depended on the old rules can find them gone. Some of the falls above may owe as much to these changes, and to TAO's own fall in price, as to the subnets themselves.

### WeatherNet

WeatherNet's main risks are the first and seventh: forecasts without a paying customer, and a share of new TAO too small to keep good miners. Clara's insurer contract addresses the first; growing her token's value beyond the gate's threshold depends on it. Her own exposure to the second risk on the list is real too: if stakers see WeatherNet as Clara's project alone, her departure would sink it, which is one more reason to let independent validators gain weight.

### In practice

The census of 18 November 2026 found 13 dormant subnets and 11 empty shells, about a fifth of the total, together receiving almost no new TAO (Chapter 24). The declines studied had one thing in common: no paying customer could be found for any of them.

### A misconception to avoid

*"A subnet fails because its incentive mechanism is badly designed."* Sometimes. More often, in November 2026, failing subnets had working mechanisms and no buyers, or depended on one team, or sold a commodity with no edge.

### Summary

- The commonest pattern: a working mechanism with **no customer revenue that can be found**; the token holds while the story holds (Ridges −82%, Numinous −69% from their peaks).
- **An owner selling out and leaving** (Templar fell 52% the day the tokens held under its owner key were sold), **a commodity in a crowded market** (Polaris lost its place) and **withholding miners' pay** (25 subnets at 100%) are the next most visible.
- Gamed tests, copying validators, the gate and removal finish off weak subnets.
- Rule changes and TAO's own price explain part of every decline.

### What comes next

Part VI showed Bittensor as it was in November 2026, not as it was designed. Part VII is for readers who want to build on it: how to design the rules of a competition, how to launch a subnet, and how experienced people judge one.

[^success]: Study of successful and failed subnets, made during the research for this book on 17 November 2026 from Taostats pool histories (from March 2025), taopill, Const's posts and ecosystem press. Not published.

[^x-20260120]: Const on X, 20 January 2026. https://x.com/const_reborn/status/2013424282970263854

[^x-20260209]: Const on X, 9 February 2026. https://x.com/const_reborn/status/2020941921578094970

[^ts-turmoil]: Taostats chain records read 11 December 2026: events (`/v1/events`: balance transfers in July 2024; block times around block 5,611,658 on 20 May 2025; the administrators' subnet emission switch, 287 uses from 7 June to 6 December 2026, including 59 switch-offs between 15:05 and 16:23 UTC on 22 June 2026 and a general switch-on on 9 September 2026), subnet ownership history (`/v1/subnets/owners`: subnets 3, 39 and 81 on 9 April and 14 August 2026; subnet 67 on 3 January 2026), signed transactions and stake events (`/v1/extrinsics`, `/v1/subnets/stake-events`: the owner keys of subnets 3, 39 and 81 asking to move on 29 March and 4 April 2026 and moving on 9 April; their tokens sent to one wallet at 22:08–22:10 UTC and sold there between 22:55 and 23:21 UTC for 37,202 TAO) and pool histories (`/v1/subnets/pools/history`).

[^x-covenant-exit]: Covenant AI on X, statement by Sam Dare, 9 April 2026, 23:12 UTC (the time is encoded in the post's ID). https://x.com/covenant_ai/status/2042380152831951300

[^intelligence-covenant]: Intelligence (tao.media), "Covenant AI's Bittensor Exit: What Happened, How Bittensor Responded, and What's Next for the Network", 14 May 2026. https://www.tao.media/covenant-ais-bittensor-exit-what-happened-how-bittensor-responded-and-whats-next-for-the-network/

[^x-20260814]: Const on X, 14 August 2026 ("Subnet 3 ... got retaken by holders through vote"). https://x.com/const_reborn/status/2088349997645312205

[^polaris]: TAO Daily, reports on Polaris (subnet 49), cited in this book's success study; their dates could not be established.

[^x-20251024]: Const on X, 24 October 2025. https://x.com/const_reborn/status/1981636498345902327

[^x-20260410]: Const on X, 10 April 2026. https://x.com/const_reborn/status/2042508660723581079

[^oro-blog]: ORO (subnet 15), "How we stop miners from abusing our incentive mechanism". https://oroagents.com/blog/how-we-stop-miners-from-abusing-our-incentive-mechanism

[^ts-reg]: Taostats, subnet registration history and registration cost, 4 October to 16 November 2026.
