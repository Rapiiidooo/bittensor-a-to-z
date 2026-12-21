---
title: "Chapter 20. Slots"
---

**What you will learn:** what a slot is, how its price moves, who is protected, who gets removed, and how validator seats are allocated.

### What a slot is

Every subnet has a fixed number of numbered places, which Bittensor calls **UIDs** and this book calls slots. Every participant who does work in a subnet, miner or validator, occupies one slot with one hotkey.

In November 2026, 116 subnets had 256 slots, four had 64, and eight had between 82 and 2,500.[^ts-subnets] The largest number belongs to subnets using a different scoring system, Null consensus (Chapter 21), which allows more slots.

### The price of a slot

Taking a slot costs a registration fee in TAO. The fee buys the subnet's own tokens, which are recycled (Chapter 5), and it floats with demand:

- each registration multiplies the price, by 1.26 on most subnets;
- the price then halves every 360 blocks (72 minutes) on most subnets;[^ts-subnets]
- it never leaves the floor and the ceiling that the owner has set (Chapter 5).

So the price stays low when few people register and climbs quickly during a rush: ten registrations in quick succession make the next one about ten times dearer. In November 2026, slot prices ranged from 0.0005 to 3.16 TAO, with a median of 0.022 TAO, about four dollars.[^ts-subnets]

On three subnets, part of the price is a **deposit** (collateral) rather than a fee: it is returned gradually as the miner earns, and lost if the miner is removed first (Chapter 8).

### Protection for newcomers

A newcomer cannot be removed for a set period after registering, its **immunity**. On 67 subnets this was 5,000 blocks, about 17 hours; elsewhere it ranged from 3,600 to 65,535 blocks (12 hours to 9 days).[^ts-subnets] Immunity gives a new miner time to be tested and scored before competing for survival.

### Who gets removed

When a subnet is full and someone registers, someone must leave. The network removes the participant with the **lowest earnings** among those not immune. Two exceptions:

- if removal would leave fewer than 10 unprotected slots, an immune participant can be removed instead;[^code-prune]
- the owner's own hotkey is never removed, and owners can protect up to 10 of their hotkeys this way (most protect one).[^docs-reg]

Owners can also shrink their subnet, at most once every 30 days and never below 64 slots, which removes the lowest earners and renumbers the rest.[^docs-subnets]

### Validator seats

Validators occupy slots like miners. What makes a slot a validator is a **permit**, which the network grants to the participants with the most **stake weight**, up to a limit: 64 per subnet on 122 subnets.[^ts-subnets] A participant also needs a stake weight above 1,000. The owner's slot always gets a permit.

Stake weight combines two things: the subnet's own tokens staked behind the hotkey, plus 0.18 for every TAO staked behind the same hotkey on root (Chapter 9). Stake can also be lent: a validator can pass part of its stake weight in a subnet to up to five other hotkeys, its **children**, which is how root validators back new owners by default.[^code-parent]

Losing a permit has a cost beyond lost seats: the validator's accumulated record of scoring, its bonds (Chapter 21), is deleted.[^docs-validating]

### Several competitions, one set of slots

An owner can run several competitions in one subnet (Chapter 22). They share the same slots, the same stake and the same registration. A participant who wants to compete in two of them with different machines needs two hotkeys, because each hotkey publishes one address for validators to contact.[^code-mech]

### WeatherNet

WeatherNet has 256 slots. Diego registers on a quiet afternoon for 0.02 TAO. A week later, a popular blog post brings forty newcomers in one evening, and the slot price climbs above 1 TAO before falling back overnight. The Seoul team holds five slots, one per forecasting model: nothing in the rules ties a slot to a person, so anyone can compete with several entries if each earns enough to stay. Each new arrival is immune for 17 hours; then the lowest earner leaves whenever someone else registers.

### In practice

Slot design shapes behaviour. Cheap slots and short immunity mean constant turnover: a weak miner is replaced within hours. Expensive slots or deposits keep out casual entrants but also slow down newcomers with better ideas. Owners choose between these, and most keep the defaults.

### A misconception to avoid

*"A subnet has 256 miners."* Not necessarily. 256 is the most common number of slots, but validators occupy slots too, one person can hold many slots, and some subnets have far more (up to 2,500) or fewer (64).

### Summary

- A subnet has a fixed number of slots (**UIDs**), usually 256; miners and validators each occupy one per hotkey.
- The slot price floats: it rises with each registration and halves every 72 minutes on most subnets (median 0.022 TAO in November 2026). Three subnets take part of it as a deposit.
- Newcomers are **immune** for a set period, about 17 hours on most subnets; after that the lowest earner is removed when someone new registers. The owner's hotkey is never removed.
- **Validator permits** go to the slots with the most stake weight (subnet tokens plus 0.18 × root TAO), up to 64 on most subnets.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^docs-reg]: Bittensor documentation, hyperparameters for registration and immunity (https://www.bittensor.com/docs/hyperparameters/immunity-period) and owner-protected hotkeys (https://www.bittensor.com/docs/hyperparameters/owner-immune-neuron-limit).

[^docs-subnets]: Bittensor documentation, "Subnets" guide (https://www.bittensor.com/docs/guides/subnets) (registration, removal and dissolution, crowdloans and leases, trimming).

[^code-parent]: Subtensor version 490, `AutoParentDelegationEnabled` in `lib.rs` (root validators lend their backing to new owners by default); chain storage read 16 November 2026 (four opt-outs).

[^docs-validating]: Bittensor documentation, "Validating" guide (https://www.bittensor.com/docs/guides/validating); Learn Bittensor, "Weight copying in Bittensor" (https://guides.learnbittensor.org/learn/weight-copying-in-bittensor).

[^code-mech]: Subtensor version 490, `subnets/mechanism.rs` (several competitions per subnet); chain storage read 16 November 2026.

[^code-prune]: Subtensor version 490, `subnets/registration.rs`, `get_neuron_to_prune`: an unprotected participant is removed only if more than `MinNonImmuneUids` (10 by default) unprotected slots exist before the removal. Read 16 December 2026. https://github.com/RaoFoundation/subtensor/blob/v490/pallets/subtensor/src/subnets/registration.rs . The documentation page on the immunity period says "10 or fewer"; the code decides.
