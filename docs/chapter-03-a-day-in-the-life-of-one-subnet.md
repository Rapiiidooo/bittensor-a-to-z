---
title: "Chapter 3. A day in the life of one subnet"
---

**What you will learn:** how a subnet works in practice, by following one imaginary competition, WeatherNet, from morning to evening.

WeatherNet is invented for this book. It is deliberately simple: its task is easy to understand and easy to score, which makes it ideal for seeing how all the pieces move. A real subnet doing something similar is described at the end of the chapter.

### Meet WeatherNet

Clara is a data scientist who believes that small, specialised forecasting models could predict tomorrow's temperature in major cities better than the free forecasts people use today. Instead of building a company and hiring a team, she creates a subnet.

Creating a subnet means paying a registration cost in TAO and writing the rules of the competition. Clara's rules say three things:

1. **The task.** Every hour, forecast the temperature 24 hours ahead in 50 cities.
2. **The scoring.** When the 24 hours have passed, compare each forecast with the temperature actually measured. The smaller the error, the higher the score.
3. **The pay.** Miners whose forecasts were most accurate over recent days receive the largest share of the miners' prize money.

Clara is now WeatherNet's **owner**. Her subnet gets a number and its own token, which people can start buying if they think WeatherNet will be valuable.

### 6:00. The miners at work

Across the world, about a hundred people have joined WeatherNet as **miners**. Each has paid a small fee to take one of the subnet's slots, of which there are a fixed number. Among them:

- **Ana**, a meteorology student, runs a physics-based model on a rented server.
- **Ben**, a machine-learning engineer, trained a neural network on twenty years of weather records.
- **A team in Seoul** combines several public forecasts and corrects their known biases.

None of them know each other, and none of them need to. Each simply runs their own method and answers the questions they receive.

### 7:00. The validators ask their questions

WeatherNet has a few dozen **validators**. Each one sends the same question to every miner: *"What will the temperature be in Paris, Lagos, Tokyo and 47 other cities at 7:00 tomorrow?"* The miners reply within seconds, and each validator records every answer.

At this point no one knows who is right. The validators wait.

### 7:00 the next day. The truth arrives

Twenty-four hours later, the actual temperatures are published by weather stations. Each validator compares every miner's forecast with what really happened and calculates each miner's error. Ben's neural network did best this time. Ana was close behind. One miner, who simply repeated yesterday's temperature, did badly.

Each validator turns these results into a list of scores, one number per miner, and sends that list to the blockchain. That list is called the validator's **weights**: it says how much each miner deserves, in that validator's opinion.

### Every 72 minutes. The network pays out

About every 72 minutes, the network gathers the latest weights from all of WeatherNet's validators and runs its public formula.

The formula does something important before paying anyone. It does not simply trust each validator. It looks at what validators holding the majority of the subnet's backing (Chapter 6 explains what "backing" means) agree on, and it trims any score that is more generous than that majority would give. A single validator who tries to overpay a friend therefore gains little. Chapter 21 explains this rule, called *Yuma Consensus*, step by step.

Then it pays. Each 12-second step creates new units of WeatherNet's own token, one per step, which is 7,200 a day.[^code-coinbase] By default they are split in three:[^code-split]

| Who | Default share | Per day (7,200 tokens) |
|---|---|---|
| Miners, according to their scores | 41% | 2,952 |
| Validators, and the people who back them | 41% | 2,952 |
| Clara, the owner | 18% | 1,296 |

Part of the validators' share goes first to a special group of stakers, called *root*, which Chapter 9 introduces; the table ignores that detail for now. Owners can also change this split within limits (Chapter 15).

Within the miners' 2,952 tokens, Ben, Ana and the Seoul team receive the most, because their forecasts were the most accurate over recent days. The miner who copied yesterday's weather receives almost nothing. If it keeps doing badly, it will eventually lose its slot to a newcomer.

### Where TAO comes in

So far everyone has been paid in WeatherNet's own token, not in TAO. Where is the TAO?

The network continuously decides how much of the newly created TAO each subnet receives, mainly according to the market price of each subnet's own token, averaged over several months. If many people want to own WeatherNet tokens, its price rises, and WeatherNet receives a larger share of the new TAO. That TAO flows into WeatherNet's market, where its token is bought and sold, and supports its price. Miners who want TAO, or dollars, sell their WeatherNet tokens in that market.

So the miners' real pay depends on two things: how many WeatherNet tokens they earn, and what each WeatherNet token is worth. The second depends on how much people value WeatherNet. Part IV explains this whole flow, which is the heart of Bittensor's economy.

### Backers: the stakers

Some people take part in WeatherNet without forecasting or validating anything. They buy WeatherNet tokens and lend their weight to a validator they trust, which is called **staking**. In return they receive part of that validator's earnings. Validators with more backing have more influence on the scores, so stakers have a reason to back validators who score honestly. Chapters 6 and 7 explain this relationship.

### The customer

Finally, Clara wants WeatherNet to earn real money, not only tokens. She signs up an agricultural insurer that needs accurate local forecasts. The insurer pays Clara's small company for access to the best forecasts the competition produces. If Clara uses part of that revenue to buy WeatherNet tokens on the market, the token's price is supported by real outside money, not only by hope. Chapter 18 shows how few subnets have reached this stage, and what the ones that have did right.

### The day in one picture

```text
   Clara (owner) writes the rules
        │
        ▼
   Miners forecast  ──►  Validators score, 24 hours later  ──►  Scores go on chain
                                                                       │
                                                                       ▼
                                                       The formula turns scores into pay
                                                                       │
          ┌────────────────────────────────────────────────────────────┤
          ▼                              ▼                             ▼
   Miners, 41%           Validators and their stakers, 41%       Clara, 18%
          │
          ▼
   Sold for TAO in WeatherNet's market (its price: how much people value it)
                                                                       ▲
   An insurer pays for forecasts  ──►  revenue can be used to buy WeatherNet tokens
```

### In practice

A real subnet does something close to WeatherNet. **Zeus (subnet 18)** pays miners to forecast weather variables hours ahead, and its validators score the forecasts against the weather data that follows.[^census] It shows that WeatherNet is not far-fetched: weather forecasting is a natural fit, because the truth arrives on its own and can be measured exactly.

Most real subnets do something quite different. In November 2026 the subnet receiving the largest share of new TAO, 16.4%, was **Lium (subnet 51)**, whose miners rent out computers with graphics cards (GPUs) to people who need computing power.[^ts-subnets] Its validators check that the machines exist and perform as claimed. Renting computers is far from "AI research", but it is easy to measure and people already pay for it, which, as Part VI shows, is exactly why it works.

### A misconception to avoid

*"Miners are paid for being online."* They are not. A miner is paid only for the share of the work the validators score highly. A miner that is online but forecasts badly earns almost nothing, and eventually loses its slot.

### Summary

- An **owner** creates a subnet by paying a registration cost and writing the rules: the task, how it is scored, and how pay follows scores.
- **Miners** do the work on their own machines; **validators** test it and send scores, called weights, to the blockchain.
- About every 72 minutes, the network turns the scores into pay with a public formula that limits the influence of any single dishonest validator.
- Each subnet creates its own token, by default 41% to miners, 41% to validators and their stakers, and 18% to the owner.
- How much that pay is worth depends on how much people value the subnet. The network gives more new TAO to subnets whose tokens are valued more, and outside customers can add real money to the system.

### What comes next

Part I has shown what Bittensor does without explaining how it keeps track of who owns what, or how it can pay strangers all over the world, automatically, under rules that anyone can check. Ordinary money is not built for this: opening a bank account and sending money abroad both go through institutions that can refuse or delay them. A currency kept on a blockchain is built for it. Part II covers exactly the blockchain ideas this requires (what a blockchain is, what a wallet and a key are, and why Bittensor gives each participant two different keys), and nothing more, before Part III introduces each participant in depth.

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^code-split]: Subtensor version 490, `subnets/emission_weights.rs` (the five-slot split, root's share, gamma shares); Bittensor documentation, "eTAO" guide (https://www.bittensor.com/docs/guides/etao).

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.
