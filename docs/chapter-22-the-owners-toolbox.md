---
title: "Chapter 22. The owner's toolbox"
---

**What you will learn:** what an owner can change, what they cannot, and the most important design choices they face.

### The two halves of the toolbox

An owner works with two kinds of tool:

- **settings on the chain**, which every participant can read and which the network enforces;
- **the subnet's own software**, run off the chain by miners and validators, which defines the task and how it is tested.

The chain enforces the first and knows nothing about the second. In practice, the second matters more.

### Settings on the chain

The settings an owner can change include:

| Setting | What it controls |
|---|---|
| Number of slots | How many miners and validators can take part (Chapter 20) |
| Slot price rules and deposit | The slot price's floor and ceiling, and how fast it rises and falls; what share is a deposit |
| Immunity | How long newcomers are protected |
| Round length (tempo) | How often pay is calculated (360 blocks on 124 subnets) |
| Commit-reveal | Whether weights are hidden until the round ends |
| Activity cutoff | How long a validator can go without sending weights before it counts as inactive |
| Yuma version | Yuma 3, liquid alpha, or Null consensus (Chapter 21) |
| Validator software version | Rejecting weights from validators running outdated code |
| Token split | The five slots of new tokens (Chapter 15) |
| Competitions | How many competitions run in the subnet, and how tokens divide between them |

Some settings are reserved for the network's administrators (Chapter 11), among them the majority threshold (kappa), the number of validator permits, and how often validators may send weights. Owner changes are rate-limited and blocked in the last 10 blocks of each round, so an owner cannot change the rules at the moment pay is calculated. Every change is public.[^code-admin]

### Several competitions in one subnet

An owner can run more than one competition, which Bittensor calls **mechanisms**. In November 2026 the chain allowed up to 8 per subnet, and 8 subnets used 2.[^code-mech] Each competition has its own weights and its own Yuma calculation, while sharing slots and stake. The owner sets how the subnet's new tokens divide between competitions, and that division applies equally to the miners', validators' and root's shares. A validator that ignores one competition loses that competition's share of its pay.

### Publishing data and selling services

Two further tools connect the subnet to the outside:

- **Commitments.** Participants can publish data on the chain, either openly or sealed until a set future time, after which it opens automatically and nobody, not even its author, can open it earlier.[^docs-commitments] Subnets use this, for example, to make miners commit to a forecast before the outcome is known.
- **Services and gamma.** An owner or validator can publish a description of what the subnet sells and how to pay for it, and accept gamma payments (Chapter 18). Six subnets had published one in November 2026.[^docs-gamma]

### The software: where the real design happens

The chain records only weights. Everything else happens off the chain, in software the owner writes: the tasks miners receive, how their answers are checked, and how checks become weights. This is where an owner defends the subnet against miners who try to earn without doing the work.

In a survey of the public code of the 32 subnets receiving the most TAO in November 2026 (30 of them publish code), made for this book's research, 17 showed at least one of three defences in their validator code:

- **hidden tasks or held-back data**, so miners cannot prepare for the test (5 subnets);
- **an AI model acting as judge** of miners' answers (3, possibly 4);
- **anti-cheating checks**, such as detecting copied submissions or verifying hardware (13, possibly 14).[^codesurvey]

Most of the judges were not AI models but exact rules: does the answer match, do the tests pass, does the proof verify.

### Design choices that matter most

The settings and software leave an owner with a handful of decisions that shape everything else:

1. **What miners produce,** and whether someone outside Bittensor will pay for it (Chapters 25 and 26).
2. **How a validator checks it** without trusting the miner: by measuring hardware, recomputing, waiting for reality, running an exact test, setting fresh tasks, or asking a judge (Chapter 24).
3. **How hard the task is to fake.** Miners will try every shortcut that earns. The owner's job is to make cheating cost more than honest work.
4. **How the token split is set,** including the owner's own share.
5. **How the owner's own power is limited.** On day one the owner largely controls the scores (Chapter 19). Owners who publish their code, use commit-reveal and let independent validators gain weight make their subnet more credible to stakers.

### What an owner must not do

Routing miners' pay to the owner's own keys is allowed by the rules but penalised: the subnet loses its share of new TAO in the same proportion (Chapter 14), and the tokens are burned or recycled. In November 2026, 25 subnets were doing this with all of their miners' pay, and 39 with some of it.[^ts-subnets]

### WeatherNet

Clara turns on commit-reveal from day one, keeps 256 slots and 17 hours of immunity, and publishes her validator code. Her main design work happens in the software: validators send the same cities to all miners, but at random times, so miners cannot pre-compute answers; forecasts are committed on the chain, sealed until the measured temperature is known; and a miner who submits a copy of another miner's forecast is scored as if it had submitted nothing. When she later adds a second competition for rainfall forecasts, she gives it 20% of WeatherNet's new tokens.

### In practice

Owners have gained tools quickly. Between June and November 2026 the chain added an owner-set token split, Null consensus, deposits on slots and gamma payments; running several competitions in one subnet had been possible since September 2025. Over the same period, the administrators' own switches also multiplied (Chapter 11).[^code-admin]

### A misconception to avoid

*"The chain checks that miners do good work."* It does not. The chain checks only that weights follow its rules. Whether miners did good work is decided by the validators' software, which the owner writes and the chain never sees.

### Summary

- An owner works with **settings on the chain** (slots, slot price, immunity, round length, commit-reveal, Yuma version, token split, competitions) and the **subnet's software**, which defines and tests the task.
- The administrators reserve some settings; owner changes are rate-limited, frozen near the end of each round, and public.
- Up to 8 **competitions** can share a subnet's slots; a validator that skips one loses its share.
- **Commitments** let participants seal data until a set time; **services** and gamma let a subnet sell on the chain.
- The real defence against cheating is in the software: hidden tasks, judges and anti-cheating checks.
- Routing miners' pay to the owner costs the subnet its new TAO.

### What comes next

Parts I to V explained how Bittensor is designed to work. The next question is whether it does. Part VI looks back at how the rules changed and the crises they caused, maps what today's subnets actually do, and asks what separates those that succeed from those that fail.

[^code-admin]: Subtensor version 490, `pallets/admin-utils/src/lib.rs` (which settings owners and root may change, rate limits, freeze window).

[^code-mech]: Subtensor version 490, `subnets/mechanism.rs` (several competitions per subnet); chain storage read 16 November 2026.

[^docs-commitments]: Bittensor documentation, "Timelock" guide (https://www.bittensor.com/docs/guides/timelock); chain storage (commitments), 16 November 2026.

[^docs-gamma]: Bittensor documentation, "Gamma" (https://www.bittensor.com/docs/guides/gamma) and "Services" (https://www.bittensor.com/docs/guides/services) guides; Taostats documentation, gamma protocol change (5 November 2026).

[^codesurvey]: Survey of validator code in the public repositories of the 32 subnets receiving the most TAO, made during the research for this book on 17 November 2026 (30 of the 32 publish code). Not published.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.
