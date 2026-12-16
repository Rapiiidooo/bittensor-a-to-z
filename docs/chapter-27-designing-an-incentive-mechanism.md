---
title: "Chapter 27. Designing an incentive mechanism"
---

**What you will learn:** what an incentive mechanism is, the decisions that make one work, and how real subnets have made them.

### What an incentive mechanism is

A subnet's **incentive mechanism** is the full set of rules that decides who earns what. It has four parts:

1. **the task:** what miners are asked to produce;
2. **the check:** how a validator measures what they produced, without trusting them;
3. **the score:** how measurements become a number per miner;
4. **the pay rule:** how scores become weights, and therefore pay (Chapter 21).

Const describes the idea this way: the subnet defines how to verify a result and how much to pay for it, and leaves the method entirely to the miners.[^keynote] Bitcoin works the same way: it does not care how a miner finds a valid block, only that the block is valid.

### Decision 1: say what you measure, in one sentence

The first test is whether the owner can state what the mechanism measures in a single sentence. Const's published template for subnet builders asks exactly this, "What am I actually measuring?", and adds: if the answer contains "and", simplify.[^chi] A mechanism that measures two things at once invites miners to trade one off against the other in ways the owner did not intend.

For WeatherNet: *the error of a 24-hour temperature forecast against the measured temperature.*

### Decision 2: choose a check that cannot be faked cheaply

Chapter 24 listed the checks subnets use. Each has strengths and a typical weakness:

| Check | Strength | Typical weakness |
|---|---|---|
| Test the hardware | Certain and cheap | Measures supply, not whether anyone wants it |
| Recompute | Exact | Only works if the work is repeatable and affordable to repeat |
| Wait for reality | Nobody can argue with it | Slow, and noisy over short periods |
| Exact test | Pass or fail, no opinions | Only for tasks with a mechanical answer |
| Fresh tasks | Miners cannot prepare for them | Someone must generate good tasks, continuously |
| Real usage | Measures what customers want | Can be faked by fake users |
| A judge | Can score open-ended work | The judge itself can be gamed |

Two questions sharpen the choice.

- **Could a miner have seen this task before?** A fixed set of test questions, public or secret, is eventually learned or leaked, and miners then score well without being good. The answer most experienced designers give is tasks generated fresh at the moment of testing, from a space too large to memorise.
- **Does the test have the same shape as the real use?** If customers will use WeatherNet's forecasts for farms in Kenya, but validators only test major European cities, miners will become excellent at European cities. Const put it in 2024: the craft is to make the test and the real use "the same shape"; otherwise "you can't use the network".[^x-20240331]

### Decision 3: assume every miner is an attacker

Miners are paid for scoring well, and they will find every way to score well cheaply. The designer's job is to make cheating cost more than honest work. The attacks that come up again and again:

| Attack | What it looks like | Common answers |
|---|---|---|
| Copying | Submitting another miner's work as your own | Copies only tie: the earliest submission wins, identical work earns once |
| Many identities | One person registering many slots to collect many rewards | Design so that N copies of the same work earn no more than one |
| Memorising the test | Hard-coding answers to known questions | Fresh tasks; banning hard-coded answers |
| Gaming the judge | Writing answers that please the judge instead of being right | Exact checks where possible; published judge rules; several judges |
| Luck | A weak miner scoring well by chance once | Require a margin over the leader, or a repeat win, before paying |
| Lazy validators | Copying weights instead of testing | Commit-reveal; rankings that change often |

The "luck" row matters more than it seems. On a noisy task, a challenger with no real advantage will sometimes beat the leader by chance. One subnet, Affine, passed challengers whose gain over the leader exceeded about one standard error; by the usual statistics, a challenger with no real advantage clears that bar about one time in six.[^precedents]

### Decision 4: choose the pay rule

Three choices shape the pay rule:

- **Winner takes all, or shared?** Paying only the best is simple and attracts the strongest miners, but leaves most miners unpaid and can make the winner's pay swing wildly. Sharing among the top few is gentler and noisier.
- **How long does a winner keep earning?** If the leader is paid forever for an old win, nobody needs to improve. Several subnets reduce a leader's pay over time: one reduced it from 10% to 2% of miners' weight over 201,600 blocks, about 28 days,[^precedents] so a leader must keep improving to keep earning.
- **What happens to unearned pay?** Many subnets route pay that nobody earned to the owner's key, where it is burned. That is safe for the competition but, under the rules since June 2026, reduces the subnet's share of new TAO (Chapter 14).

### Decision 5: decide who pays for the work

Evaluation costs money: computers to run tasks, AI models to answer them. In the agent subnets studied for this book in November 2026, the owner usually paid for running the tests; where miners' programs called AI models, the miners usually paid for those calls. One subnet made every validator pay for its own test runs, the exception.[^precedents] Pushing too much cost onto validators discourages independent validators from joining.

### Decision 6: decide what miners submit

There are two broad designs.

- **Miners run a service.** Each miner runs a server that validators query: a forecast, an AI answer, a rented computer. Miners keep their methods secret. This suits work that needs the miner's own hardware or data.
- **Miners submit code.** Each miner uploads a program, often a single file, and validators run it themselves in a sealed environment (a **sandbox**) on tasks the miner never sees. The work can be re-run, inspected and, once published, built upon. Const encouraged this design in 2025: "have miners publish agent code rather than host a black-box endpoint."[^x-20250621]

Most subnets that pay for AI agents use the second design.

### Decision 7: publish, and plan to change

A mechanism that stakers cannot inspect asks them to trust the owner. Good practice is to publish the scoring code, the rules for changing the rules, and a way for anyone to recompute the weights. And the first version will be gamed: expect to change it, and say in advance how changes will be made.

### WeatherNet

Clara's mechanism, in full:

- **Task:** forecast the temperature 24 hours ahead in 50 cities, chosen at random from 2,000 each round, including the regions her insurer covers.
- **Check:** wait for reality; measured temperatures arrive the next day.
- **Score:** average error over the last 14 days, so a single lucky day matters little.
- **Copying:** forecasts are committed on the chain, sealed until the measurement is known; identical forecasts from different slots split one reward.
- **Pay:** the top ten miners share the miners' slot, weighted by score; a miner must beat the current tenth by a clear margin over several days to enter.
- **Costs:** miners pay for their own models and data; validators need only weather-station data, which is free.
- **Publication:** scoring code open, rule changes announced a week ahead.

### In practice

A study of five subnets that pay for AI agents or code, made for this book's research on 20 November 2026, found a common shape and real differences. Four of them:[^precedents]

| Subnet | What miners submit | Tasks | Who becomes leader |
|---|---|---|---|
| Affine (120) | Training data for the next model | Drawn fresh from a public pool of 21,574 maths tasks | Beats the current model by more than about one standard error |
| Pareton (10) | A code change to make AI serving faster | A prompt set drawn with a random seed | Beats the leader by 1% in the same round |
| ORO (15) | One Python file: a shopping agent | A fresh, sealed simulated world for each race | Leads by a margin over three races |
| Ridges (62) | One Python file: a coding agent | Repository tasks with hidden tests | Paid in proportion to improvement, decaying over time |

All five had one thing in common that newcomers often miss: the owner's own servers ran or controlled the scoring, and other validators largely followed. Decentralised in principle, these competitions were centrally scored in practice.

### A misconception to avoid

*"A hidden test set protects a subnet."* Only for a while. A fixed set is eventually leaked or memorised. Tasks generated fresh at testing time protect better.

### Summary

- An **incentive mechanism** is the task, the check, the score and the pay rule.
- State what you measure in one sentence; choose a check that is cheap and hard to fake; ask whether a miner could have seen the task, and whether the test has the shape of the real use.
- Assume every miner is an attacker: plan for copying, many identities, memorising, gaming the judge, luck and lazy validators.
- Decide whether the winner takes all, how long a leader keeps earning, and what happens to unearned pay.
- Most agent subnets have miners submit code that validators run in a **sandbox**.
- Publish the rules and expect to change them.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa

[^chi]: Jacob Steeves, "Chi", a subnet template repository with design rules, commit 126080c, 16 March 2026. https://github.com/unconst/Chi

[^x-20240331]: Const on X, 31 March 2024. https://x.com/const_reborn/status/1774552917464514592

[^precedents]: Study of five subnets that pay for AI agents or code (Affine, Pareton, TrajectoryRL, ORO, Ridges), made during the research for this book from their public repositories and documentation, 20 November 2026. Not published.

[^x-20250621]: Const on X, 21 June 2025. https://x.com/const_reborn/status/1936408577671036929
