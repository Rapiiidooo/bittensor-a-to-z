---
title: "Chapter 28. Launching a subnet"
---

**What you will learn:** what it costs to launch a subnet, what to do in what order, and the traps of the first year.

### What it costs

- **Registration:** about 86–136 TAO in November 2026 (Chapter 19), which becomes the pool's starting TAO. The owner receives no tokens for it, and gets the pool's TAO back only in the form of the pool's depth.
- **Running costs:** the owner's validator, the computers that generate tasks and check answers, websites and data. These are paid in dollars, every month, from the start.
- **People:** building and maintaining the mechanism is continuous work, because miners keep finding gaps.

The owner's income is their share of the subnet's new tokens: 18% by default, adjustable from 0 to 33%. Its value depends entirely on the token's price, and every token the owner sells to pay bills is sold into the same small pool that miners are selling into. In a 2026 interview about gamma, Const (as we read the recording, whose speakers are not labelled) said that spending a subnet's tokens "isn't free":[^gammatalk] it is selling pressure that stakers must be convinced is worthwhile.

### Funding

An owner can pay the registration cost alone, or raise it through a **crowdloan** (Chapter 19), in which contributors receive part of the owner's share. Teams that build a company in front of the subnet usually also raise money in the ordinary way, as a company.

### Before registering

- **Write and test the mechanism first.** The protected period is only 60 days, and the clock starts at registration. Bittensor's developers provide tools to run a copy of the main chain on one's own computer, with the real rules, so that a mechanism can be tested on realistic conditions before launch.[^code-clone]
- **Prepare the miners' side:** clear instructions, a working example miner, a description of the scoring. Miners choose among 128 subnets; the clearest ones attract them first.
- **Prepare the product side:** who will buy the output, and how revenue will reach the token (buybacks, gamma). Stakers increasingly ask.

### Launch week

1. **Register and start.** Remember the start call: without it the subnet receives nothing.
2. **Set the settings** (Chapter 22): slots, immunity, commit-reveal, round length, token split.
3. **Run the owner's validator.** On day one it carries most of the influence, backed by root's validators by default.
4. **Publish the subnet's identity on the chain:** name, website, code repository. Explorers display it.
5. **Secure the keys.** The owner's coldkey controls the subnet. Keep it offline, and use a limited **Owner proxy** (Chapter 4) for day-to-day settings: it can change the subnet's identity and settings, but cannot rotate keys or move funds.[^code-proxy]

### The first 60 days

Three things decide whether a subnet survives its protected period.

- **Miners doing real work.** Watch for the first exploit, which usually comes within days, and close it quickly.
- **Independent validators.** They earn little at first, because root takes most of the validators' share of a young subnet (Chapter 15), so they join only if they expect the subnet to grow. Making validation cheap to run helps.
- **A token price out of the bottom.** When protection ends, the lowest-priced subnet is removed at the next registration, and subnets below the gate's threshold receive little TAO (Chapter 14). The price rests on stakers, and stakers judge by what the subnet produces.

### The first year

- **Hand over control gradually.** An owner who keeps all the influence makes the subnet look like a company with a token attached. Publishing code, using commit-reveal and attracting independent validators make it more credible.
- **Make revenue visible.** Name the wallet that buys back tokens, publish a gamma service, report usage. Chapter 25 showed that visible buybacks separate the credible revenue claims from the rest.
- **Prepare for the first birthday.** After one year, holders with enough conviction can take ownership (Chapter 19). Owners who lock their own tokens defend against this; 13 owners had set their share to lock automatically in November 2026.[^docs-conviction]

### WeatherNet's launch, as a timeline

| When | What Clara does |
|---|---|
| Three months before | Writes the mechanism and tests it on a local copy of the chain; recruits five friendly miners to try it |
| Launch day | Registers, starts the subnet, turns on commit-reveal, publishes code and identity, moves day-to-day settings to an Owner proxy |
| First week | Closes the first exploit: two miners submitting the same forecast from many slots |
| First two months | Signs the insurer for a pilot; two independent validators join |
| Month three | Publishes the wallet her company uses to buy back WeatherNet tokens |
| Month twelve | Locks part of her own tokens to secure ownership; adds the rainfall competition |

### In practice

Twelve subnets were registered between 4 October and 15 November 2026, each replacing a removed one. Launching is common; surviving is the hard part. One subnet registered on 9 November had still not made its start call a week later, and so had received nothing.[^ts-subnets]

### A misconception to avoid

*"Registering a subnet is the expensive part."* It is the easy part. About 100 TAO, roughly $19,000 in November 2026, buys a place; keeping it requires a mechanism that withstands constant attack, a token that stakers want, and, increasingly, customers.

### Summary

- Registration costs about 86–136 TAO (November 2026) and seeds the pool; running costs are monthly and in dollars; the owner's income is their share of new tokens, whose value depends on the price.
- Test the mechanism before registering: the 60-day clock starts at registration.
- At launch: start the subnet, set the settings, run the owner's validator, publish identity and code, keep the coldkey offline and use an **Owner proxy**.
- In the first 60 days: close exploits quickly, attract independent validators, and get the token out of the bottom.
- In the first year: hand over control, make revenue visible, and prepare for holders' right to take ownership.

[^gammatalk]: "OpenDev: Gamma Deep Dive", Jacob Steeves interviewed by Keith Singery, 29 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-3f3697f3beb5ba88af702a1a7800f334

[^code-clone]: Subtensor repository, mainnet clone scripts (`clones/scripts/clone-mainnet.sh`); Bittensor documentation, "Mainnet clone" (https://www.bittensor.com/docs/internals/mainnet-clone).

[^code-proxy]: Subtensor version 490, `common/src/proxy.rs` and the proxy filters (what each kind of proxy may sign).

[^docs-conviction]: Bittensor documentation, "Conviction" (https://www.bittensor.com/docs/guides/conviction); Taostats documentation, "Conviction"; chain storage read 16 November 2026.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.
