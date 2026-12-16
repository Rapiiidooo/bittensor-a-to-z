---
title: "Preface: No CV needed"
---

There is a network on the internet that pays strangers. In 2026 alone, it created about $755 million worth of tokens to pay them.[^issued-2026]

It doesn't know their names, how old they are or what country they live in. It has never asked for a diploma. It can't tell whether the winning answer came from a laboratory or a bedroom, and it doesn't care. It looks at the work, scores it against everyone else's, and pays more for better. If you fall behind, a newcomer can take your place. There is no boss to impress, and nobody to call when your pay drops.

In November 2026, it had 128 of these competitions open at once.[^ts-subnets] People were renting out computers, training AI models, predicting markets and hunting for security holes,[^census] all for a currency that didn't exist a few years ago.

The network is called Bittensor. This book is about how it works, and whether it should.

### Who gets to build the machines

A handful of companies build the most powerful AI in the world. They buy the chips, hire the researchers, and decide what the rest of us may use, at what price and on what terms.

I have to admit something here: this book was written with the help of Claude, an AI made by one of those companies. It is very good. That is exactly what worries me. If machines are going to do a growing share of the world's thinking, who controls them is a question about power, and today the answer is a very short list.

Open source is the usual reply, and I love it. But goodwill doesn't buy graphics cards. Sooner or later, the people giving their work away have rent to pay, and the companies with the money know where to find them.

### A use for greed

Bitcoin proved something strange. You can get strangers all over the world to buy machines, burn electricity and keep a currency running, without hiring a single one of them. You only need rules that pay.

Bittensor asks what would happen if you pointed that same force at useful work. Write down the task. Write down how it will be scored. Put money on the table, and let the whole world come at it.

It doesn't ask anyone to be generous. It assumes people are greedy, and tries to make their greed produce something.

### The part the fans skip

It is also a mess.

In July 2024, thieves stole about $8 million using a poisoned copy of Bittensor's own software, and a small group of people froze transfers across the network for about a week.[^block-2024b][^ts-turmoil] In April 2026, one of its best-known teams walked out, calling the way it is governed "decentralization theatre".[^block-covenant] The tokens held under its three subnets' owner keys were sold within half an hour, mostly before the announcement, and those tokens lost more than half their value in a day.[^ts-turmoil] Two months later, the administrators cut off new funding to 57 subnets in one afternoon.[^ts-turmoil][^hackernoon]

And people cheat, constantly and with real talent. They copy each other. They enter the same answer under many names. They find the hole in your test before you do.

Then there is the money. The customer revenue that can be found for its subnets adds up to about $54 million a year.[^taopill] Compare that with the number at the top of this page. For now, Bittensor mostly pays people in hope.

So is this a new way to organise human work, or an elaborate machine for printing money? I have bet my career on the first. I can't prove it to you, and you should be suspicious of anyone who says they can.

### Don't trust me

Almost everyone who explains Bittensor to you has something to gain from it. So do I: my company builds software for people who invest in it, and we plan to launch a subnet of our own.

So check. Every fact in this book has a numbered source. When you find a mistake, fix it, or send your agent to fix it. People and machines wrote this book together, and I'd like them to improve it together. The text is public, and [anyone can propose a change](contribute.md). Nobody will ask for your CV, or your agent's.

*I'm Allan. I found Bittensor in October 2023, as a crypto trader, because the price caught my eye. The price isn't why I stayed. I founded taogalaxy with Adrien (@adefi_) and Pierre-Louis (@0xLePilz), who both reviewed this book. I'm @allan_quantifi on X.*

*December 2026*

[^issued-2026]: Value of all the subnet tokens issued to participants (miners, validators, stakers and subnet owners) from 1 January to 15 December 2026, at the price of the day: $755.5 million. For each day: 7,200 new tokens per subnet × the sum of all subnets' token prices in TAO × TAO's closing price in dollars. Source: Taostats (`/v1/subnets/pools/total-price/history` and `/v1/price/ohlc`), read 16 December 2026; the script is `scripts/issued_tokens_value.py` in the book's repository. On 19 February and 26 March, a spike in the price data was replaced by the average of the days around it. Chain storage read on 38 dates from January to September gives the same value within 0.1%. Not all of it reached someone: on those dates, about 22% was miners' pay that subnet owners directed to their own keys, which the chain burns or recycles. Chapter 18 compares revenue with a different figure, the network's new TAO.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.

[^block-2024b]: The Block, report on the July 2024 exploit (citing ZachXBT: about 32,000 TAO taken; the package `bittensor` 6.12.2 on PyPI, 22 to 29 May 2024), 4 July 2024. https://www.theblock.co/post/303547/bittensor-exploit

[^ts-turmoil]: Taostats chain records read 11 December 2026: events (`/v1/events`: balance transfers in July 2024; block times around block 5,611,658 on 20 May 2025; the administrators' subnet emission switch, 287 uses from 7 June to 6 December 2026, including 59 switch-offs between 15:05 and 16:23 UTC on 22 June 2026 and a general switch-on on 9 September 2026), subnet ownership history (`/v1/subnets/owners`: subnets 3, 39 and 81 on 9 April and 14 August 2026; subnet 67 on 3 January 2026), signed transactions and stake events (`/v1/extrinsics`, `/v1/subnets/stake-events`: the owner keys of subnets 3, 39 and 81 asking to move on 29 March and 4 April 2026 and moving on 9 April; their tokens sent to one wallet at 22:08–22:10 UTC and sold there between 22:55 and 23:21 UTC for 37,202 TAO) and pool histories (`/v1/subnets/pools/history`).

[^block-covenant]: The Block, "Covenant AI exits Bittensor", 9 April 2026, https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959; and Steeves' denial, https://theblock.co/post/397028/bittensor-co-founder-denies-suspending-subnet-emissions-after-covenant-ai-exit

[^hackernoon]: HackerNoon, "Bittensor Cleans House: Inactive Subnets To No Longer Get Weekly Emissions Says Const", 8 July 2026. https://hackernoon.com/bittensor-cleans-house-inactive-subnets-to-no-longer-get-weekly-emissions-says-const

[^taopill]: taopill.ai (Unsupervised Capital), company revenue (self-reported by teams, not verified) and subnet revenue (buybacks), data through 15 November 2026, read 16 November 2026. https://taopill.ai
