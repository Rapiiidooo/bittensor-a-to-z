---
title: "Preface"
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

Then there is the money. The customer revenue that can be found for its subnets adds up to about $54 million a year.[^taopill] Compare that with the number at the top of this page.

So is this a new way to organise human work, or an elaborate machine for printing money? I believe it is the first. I have bet my career on it.

### Why I believe in Bittensor

You should know where your author stands, so here it is: I absolutely believe in Bittensor. Who will control artificial intelligence is one of the biggest and most pressing problems of our time, and Bittensor is, in my view, the best attempt anyone has made at solving it. If I turn out to be wrong, I will own it.

In March 2026, a team on Bittensor published a large AI model that at least seventy participants had trained together over the internet. Nobody had picked them. There was no list to be on and no interview to pass. On a standard test of knowledge, their model did about as well as the one Meta had released less than three years earlier, trained the usual way, inside its own walls.[^covenant-72b]

The team behind it is the one that walked out a month later. The model is still there for anyone to download, and so is the proof that it can be done. Jack Clark, one of the founders of Anthropic, called it "a meaningful win". He also said it was "a long way from the frontier". It is. What excites me is the direction.[^clark]

People use what gets built here. Researchers from Harvard and the University of Chicago, working with the team of one subnet, Chutes, studied a year of its traffic: 6.1 billion requests, from 315,000 users.[^chutes-year] I doubt many of them know what a subnet is. I like that.

And you don't have to care about crypto to see why this matters. This year the Pope wrote about who controls data and computing power: "When such power is concentrated in the hands of a few, it tends to become opaque and evade public oversight."[^pope] Yann LeCun, one of the scientists who made modern AI possible, said that keeping AI under lock and key would be "as if only 3 companies in the world could print books and newspapers".[^lecun] Even the head of OpenAI warns that "we could end up in a world with too much concentration of power".[^altman] None of them was talking about Bittensor, and none of them was asking for a blockchain. They were describing the problem. Bittensor is the solution I am betting on.

Here is what I believe. Talent is everywhere, and the doors are in a few cities. Somewhere there is a student who could improve the way machines think, and who will never get a visa, an interview or a reply. Give that student a task, a fair score and a way to be paid, and nobody has to be convinced to let them in. Do it a thousand times over, and intelligence becomes something people everywhere build, and own a part of, instead of something they rent.

The head of Epoch AI, a research institute that measures these things, doesn't expect networks like this to catch up with the giants this decade.[^epoch] Maybe so. I am not betting on a date. I am betting that a competition open to everyone will find the people that closed labs never meet, and that in the end this counts for more than a head start.

That is my conviction, and I won't hide it behind a neutral tone. The chapters are a different matter. There, I have tried to be as neutral as I can, and to give you everything you need to disagree with me.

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

[^covenant-72b]: Covenant AI, "Covenant-72B" (technical report, March 2026, https://arxiv.org/html/2603.08163v2): 72 billion parameters, trained on subnet 3; at least 70 different participants over the run, at most 20 at a time, each with at least eight data-centre graphics cards; no approved list of participants. MMLU, a test of general knowledge: 67.1, against 65.6 for Meta's LLaMA-2-70B, released in July 2023. The scores are the team's own; we found no independent re-test. The model was still public on Hugging Face (1Covenant/Covenant-72B) on 16 December 2026.

[^clark]: Jack Clark, Import AI 449, 16 March 2026, read 16 December 2026. https://jack-clark.net/2026/03/16/importai-449-llms-training-other-llms-72b-distributed-training-run-computer-vision-is-harder-than-generative-text/

[^chutes-year]: William Nixon and others, "A Year in LLM Serving: Workload Evolution, Caching and Load-Balancing" (July 2026, https://arxiv.org/abs/2608.13573), read 16 December 2026: 6.12 billion requests from 314,970 users over twelve months. Two of its five authors work for Chutes (subnet 64). The paper calls the company "CompanyX"; its public dataset names Chutes. Users are not all paying customers.

[^pope]: Leo XIV, encyclical *Magnifica Humanitas*, paragraph 95, 15 May 2026, read 16 December 2026. https://www.vatican.va/content/leo-xiv/en/encyclicals/documents/20260515-magnifica-humanitas.html

[^lecun]: Yann LeCun on X, 5 December 2026. He runs an AI company and advises a project that trains open models. https://x.com/ylecun/status/2129226970374234555

[^altman]: Sam Altman on X, 14 September 2026. https://x.com/sama/status/2099352016988614852

[^epoch]: Jaime Sevilla, "How far can decentralized training over the internet scale?", Epoch AI, 29 December 2025: "we won't see decentralized training runs catch up to the frontier of training in scale this decade". He also sees room for such networks to grow 30 to 3,000 times. https://epoch.ai/gradient-updates/how-far-can-decentralized-training-over-the-internet-scale
