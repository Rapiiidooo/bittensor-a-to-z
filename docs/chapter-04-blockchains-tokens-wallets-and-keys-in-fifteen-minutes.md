---
title: "Chapter 4. Blockchains, tokens, wallets and keys in fifteen minutes"
---

**What you will learn:** how Bittensor keeps track of who owns what, who writes that record, and how participants prove who they are.

### A shared notebook nobody owns

Imagine a notebook that records every payment ever made in a community: "Ana pays Ben 5", "Ben pays Clara 2". Everyone has an identical copy. Nobody can tear out a page, and nobody can write in it on their own: a new page is added only when it follows the community's rules, and every copy is updated at the same moment.

That notebook is a **blockchain**. Each page is a **block**, and each line on a page is a **transaction**, an instruction such as "move 5 TAO from this account to that one". Because everyone holds the same copy and old pages cannot be changed, anyone can check who owns what without trusting a bank to tell them.

Bittensor's blockchain adds a new block every 12 seconds, which makes 7,200 blocks a day.[^ts-net] That number comes back throughout this book, because almost everything in Bittensor is counted in blocks: how often new tokens are created, how often pay is calculated, how long a newcomer is protected.

Bittensor's blockchain records more than payments. It also records who has a slot in which subnet, the scores validators send, and how tokens are staked. It does not record the work itself: the forecasts, the code and the computers stay off the chain, as Chapter 2 explained.

### Who writes the notebook

Someone has to add each new page. On Bitcoin, the people who do this are called miners, and they compete by spending electricity to solve a puzzle. Bittensor works differently, and it is worth being precise because the words overlap.

On Bittensor, new blocks are produced by a fixed set of approved operators, an arrangement called *Proof of Authority*.[^docs-chain] Holding TAO or running a computer does not make anyone a block producer. Bittensor's *miners*, the people doing useful work in subnets, have nothing to do with producing blocks.

The rules of the chain itself, its software, are changed through upgrades that, in November 2026, required two approvals: one from an automated release process and one from a small group of key holders.[^release-489] According to Crypto Briefing, Bittensor's co-founder Jacob Steeves, known as Const, published a plan in mid-2026 to decentralise the network further within about eighteen months.[^cryptobriefing] Separately, the official documentation says that block production will open to stakers "within roughly the next year".[^docs-chain] Until then, the honest description is that the rules are public and anyone can check them, but a small group can change them. Chapter 11 returns to who sets the rules.

### Tokens

A **token** is a unit of value recorded on a blockchain. Bittensor has two kinds.

- **TAO** is the network's main currency. It is divided into very small units called **RAO**: one TAO is one billion RAO, the way one euro is one hundred cents. Technical tools often show amounts in RAO, which is why a balance can appear as a very large number.
- **Subnet tokens.** Every subnet has its own token. Bittensor calls all of them **alpha**, and tells them apart by the subnet's number: WeatherNet's token is WeatherNet's alpha. Part IV explains how alpha is created, how its price is set and why it matters so much.

### Accounts, keys and signatures

To own tokens on a blockchain, you need an **account**. An account is not a username and password stored by a company. It is a pair of linked numbers:

- a **private key**, a long secret number that only you hold;
- a **public address**, derived from it, which you can share with anyone, like a bank account number.

To send tokens, you write a transaction and **sign** it with your private key. The signature proves the instruction came from the owner of the address, without revealing the key. Every copy of the notebook checks the signature before accepting the transaction.

This has two consequences that matter in practice.

1. **Whoever holds the private key controls the tokens.** There is no bank to call and no password reset. If someone steals your key, they can move your tokens, and the move cannot be undone.
2. **If you lose your key, the tokens are lost.** Nobody can recover them for you.

A **wallet** is simply software or a device that stores your private keys and signs transactions for you. A *hardware wallet* is a small physical device that keeps the key offline and signs inside the device, so the key never touches an internet-connected computer.

In December 2026 most accounts still signed with one of three older kinds of key: Sr25519, Ed25519, or ECDSA for Ethereum-style addresses. A large enough quantum computer could one day work out such a private key from the public one. The chain is preparing for that day. It also accepts signatures designed to resist quantum computers (ML-DSA, SLH-DSA and Falcon), its block producers have signed with ML-DSA keys since 17 December 2026, and in an emergency the network's administrators (Chapter 11) could stop the older keys from moving funds. On 21 December 2026 that switch was off, and the official guide said that most holders had nothing to do.[^docs-pq]

### Two keys: why Bittensor splits your identity in two

Bittensor gives every participant two kinds of key, for two different jobs.

| Key | What it does | Where it lives |
|---|---|---|
| **Coldkey** | Owns the money: holds tokens, signs transfers and staking, owns a subnet | Kept safe, ideally offline, used rarely |
| **Hotkey** | The working identity: takes a slot in a subnet, sends scores, answers requests | On the server that does the work, used constantly |

One coldkey can own several hotkeys, the way one company can own several shops.

The reason for the split is security. A miner's or validator's server is online all day, answering requests from the internet, so it is exposed to attack. If the key on that server could also move the owner's money, one break-in would empty the account. With two keys, the server holds only the hotkey. A thief who breaks in can disrupt the work, but cannot transfer the coldkey's tokens.

In WeatherNet, Ben keeps his coldkey on a hardware wallet at home. His forecasting server holds only his hotkey, which occupies his slot in the subnet and receives the validators' questions. His pay accumulates under his coldkey, out of the server's reach.

Two rules complete the picture.

- **Replacing a coldkey takes effect at once.** An owner can move a coldkey's TAO, stake, subnets and hotkeys to a new coldkey in a single transaction, for 0.1 TAO.[^code-swap] Until 10 December 2026 the change had to be announced and then waited about 5 days (36,000 blocks),[^docs-keys] which gave the owner of a stolen key time to react. That delay is gone: a thief who steals a coldkey can take all of it in one step. An owner who wants a waiting period must now set one up: a **protected account** holds the funds and makes every move wait, 36 hours by default. Its guide warns that this is no guarantee if the controlling key is stolen, unless several keys must sign together.[^docs-protected]
- **Limited helpers, called proxies.** An account can authorise another key to do only certain things on its behalf. A *Staking* proxy can move stake around but cannot transfer TAO away. A *Weights* proxy can only send scores.[^code-proxy] This lets an owner hand routine work to a less-protected key without handing over everything.

### What anyone can do without asking permission

Because the chain is public and the rules are written in its software, a long list of things requires nobody's permission. Anyone can:

- read everything recorded on the chain, including every subnet's scores and payments;
- buy any subnet's token;
- stake tokens behind any validator, without that validator's consent;
- register as a miner on any subnet that accepts registrations, which in November 2026 was all 128 of them, by paying the fee.[^ts-subnets]

And without your key, nobody can sign anything on your behalf.

### Fees

Most actions on the chain carry a small fee. Three details are worth knowing now.

- **Ordinary transaction fees are recycled,** not paid to block producers: they are returned to the pool of tokens yet to be created.[^docs-fees]
- **Buying or selling a subnet's token** costs a small swap fee, about 0.05% of the amount in November 2026.[^docs-pools] Some actions, such as sending scores, carry no fee at all.
- **A tip does not buy a faster place in the queue.** A sender can add a tip to a transaction, but every ordinary transaction has the same priority, so paying more does not get it into a block sooner.[^code-priority]

### How people actually use Bittensor

You do not need to write code to use Bittensor, but most participants use one of three kinds of tool:

- **wallets and staking apps,** to hold TAO, buy subnet tokens and stake them;
- **the official command-line tool (`btcli`) and Python library,** used by miners, validators and owners to register, send scores and manage keys;
- **explorers** such as Taostats, which read the chain and present it in human form: prices, payments, scores and every subnet's details. Much of the data in this book comes from Taostats.

### In practice

Key security is not theoretical. In July 2024, about $8 million was drained from Bittensor users' wallets. The Opentensor Foundation, then the organisation behind Bittensor's development, attributed it to a malicious software package that stole private keys, and the chain was run in a restricted "safe mode" during the response.[^block-2024][^block-2024b] Chapter 23 tells the story in more detail. The lesson is the one this chapter started with: whoever holds the key holds the tokens, which is why coldkeys belong offline and why the two-key design exists.

### A misconception to avoid

*"Bittensor miners secure the blockchain, like Bitcoin miners."* They do not. Bittensor's blocks are produced by a fixed set of approved operators. Bittensor's miners produce useful work inside subnets: forecasts, computing power, code. The word is shared; the job is not.

### Summary

- A **blockchain** is a shared record that everyone can read and nobody can rewrite. Bittensor adds a **block** every 12 seconds, 7,200 a day, and counts almost everything in blocks.
- Bittensor's blocks are produced by a fixed set of approved operators, and upgrades are approved by a small group, with a published plan to decentralise.
- **TAO** is divided into **RAO** (one billion RAO per TAO). Every subnet also has its own token, called **alpha**.
- An account is a **private key** and a **public address**. Whoever holds the private key controls the tokens; a lost key cannot be recovered.
- Bittensor splits identity in two: a **coldkey** owns the money and stays safe, a **hotkey** does the work on the server. Since December 2026, replacing a coldkey takes effect at once, and limited **proxies** can act for an account within strict limits.
- Anyone can read the chain, buy any subnet's token, stake behind any validator and register as a miner, without anyone's permission.

### What comes next

With the vocabulary of Part II, the book can now introduce everyone who takes part in Bittensor's economy. Part III gives each of them a chapter: miners, validators, stakers, owners, root, customers, and the people who set the rules.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^docs-chain]: Bittensor documentation, "Chain consensus" (https://www.bittensor.com/docs/concepts/chain-consensus) (Proof of Authority today; Proof of Stake planned "within roughly the next year").

[^release-489]: Subtensor release notes, version 489, 10 November 2026 (two-of-two deployment approval). https://github.com/RaoFoundation/subtensor/releases

[^cryptobriefing]: Crypto Briefing, report on Bittensor's 18-month decentralisation roadmap, 22 June 2026. https://cryptobriefing.com/bittensor-decentralization-roadmap-18-months/

[^docs-keys]: Bittensor documentation, keys and staking pools (https://www.bittensor.com/docs/concepts/staking-pools); coldkey swap delay of 36,000 blocks from Taostats network parameters, 16 November 2026.

[^code-proxy]: Subtensor version 490, `common/src/proxy.rs` and the proxy filters (what each kind of proxy may sign).

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^docs-fees]: Bittensor documentation, "Transactions" (https://www.bittensor.com/docs/concepts/transactions) (fees are recycled).

[^docs-pools]: Bittensor documentation, "Money" (https://www.bittensor.com/docs/concepts/money), "Staking pools" (https://www.bittensor.com/docs/concepts/staking-pools) and "Advanced" (https://www.bittensor.com/docs/concepts/advanced); the 0.05% fee was confirmed by simulating a swap on the chain on 17 November 2026.

[^block-2024]: The Block, "Bittensor halts network after reported security attack on wallets", 2 July 2024. https://www.theblock.co/news/ecosystems/2024-07-02-bittensor-halts-network-after-reported-security-attack-on-wallets-zachxbt-303235

[^block-2024b]: The Block, report on the July 2024 exploit (citing ZachXBT: about 32,000 TAO taken; the package `bittensor` 6.12.2 on PyPI, 22 to 29 May 2024), 4 July 2024. https://www.theblock.co/post/303547/bittensor-exploit

[^code-swap]: Subtensor version 600, `pallets/subtensor/src/macros/dispatches.rs`, `swap_coldkey` (one signed call moves the balance, stake, subnets and hotkeys at once; `announce_coldkey_swap` refuses new announcements), https://github.com/RaoFoundation/subtensor/blob/v600/pallets/subtensor/src/macros/dispatches.rs ; Bittensor release notes, "The V500 Upgrade", https://www.bittensor.com/releases/v500-upgrade ; the release went live as runtime version 501 on 10 December 2026 from block 9,693,957 (the chain's runtime version is 499 at block 9,693,956 and 501 at block 9,693,957). Read 21 December 2026.

[^docs-pq]: Bittensor documentation, "Post-quantum Bittensor" (https://www.bittensor.com/docs/guides/post-quantum) and "Wallet crypto types" (https://www.bittensor.com/docs/guides/wallet-crypto-types); chain storage `Aura.Authorities` (20 block producers, all with ML-DSA-44 keys) and `PqKeys.EcFrozen` (off), read 21 December 2026, blocks 9,770,546 and 9,770,571.

[^code-priority]: Subtensor version 600, `runtime/src/transaction_payment_wrapper.rs`, `validate` (every signer except the administrators' key gets the same priority, whatever the tip), https://github.com/RaoFoundation/subtensor/blob/v600/runtime/src/transaction_payment_wrapper.rs ; Bittensor documentation, "Transaction priority" (https://www.bittensor.com/docs/internals/transaction-priority). Read 21 December 2026.

[^docs-protected]: Bittensor documentation, "Protected accounts", subtensor version 600, `docs/guides/protected-accounts.mdx`, https://github.com/RaoFoundation/subtensor/blob/v600/docs/guides/protected-accounts.mdx ; release notes "The V500 Upgrade" (section "Coldkey swaps and recovery"). Read 21 December 2026.
