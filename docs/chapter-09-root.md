---
title: "Chapter 9. Root"
---

**What you will learn:** what root is, why people stake there, and how root takes a share of every subnet.

### A subnet that is not a competition

Bittensor has a subnet number 0, called **root**. It is not a competition: no miners work there and nothing is produced. It is a place to stake TAO without choosing any particular subnet.

Staking on root works differently from staking in a subnet:

- **You stake TAO itself,** not a subnet's token, so your principal does not move with any one subnet's price. You can take it back one for one.
- **You back a root validator,** one of 64 seats on root, which are taken by the participants with the most stake.
- **You earn from every subnet at once,** as the next section explains.

On 16 November 2026, 5.52 million TAO were staked on root, far more than the equivalent of 1.96 million TAO staked in individual subnets.[^ts-net]

### How root earns from every subnet

Root's validators are paid a cut of every subnet's new tokens, taken off the top of the validators' share before the subnet's own validators are paid. The size of the cut depends on how young the subnet is:

- **On a young subnet,** which has issued few tokens so far, root's cut is large. By the formula, it is about 27% of the subnet's new tokens once half a million have been issued, about 20% at one million, and close to 41% on a brand-new subnet (estimates).
- **On a large, older subnet,** root's cut is small: about 5% on one of the largest.[^code-split]

Chapter 15 gives the exact formula. The idea is that root's TAO counts as backing in every subnet, and that backing matters most where a subnet's own stake is still thin.

### The Root Reborn update: root's earnings stay in subnet tokens

Root's way of being paid changed fundamentally in August 2026, with an update Bittensor called **Root Reborn**.

**Before.** When each subnet got its own token, in February 2025, root's cut of every subnet was sold for TAO automatically and paid to root stakers as TAO. That kept root stakers' earnings simple, but it meant that, every round, part of every subnet's new tokens was sold into that subnet's market, pushing its price down. Const had greeted the 2025 change with "Root is dead, long live Bittensor".[^x-20250207] From November 2025, a root staker could choose to keep their share in subnet tokens instead, but selling remained the default.[^rel-334]

**After.** Since 3 August 2026, root's cut is no longer sold.[^bt-v441][^docs-root] Each root validator runs a fund, called a **basket**, and its cut of every subnet's new tokens is added to that basket as subnet tokens. The validator's stakers own shares of the basket, called **beta** (β). A staker who wants TAO **claims**: their slice of each holding is sold at market prices at that moment, and the TAO is added to their root stake. Two later steps followed. From 27 August 2026 a root validator could set a target mix for its basket, with no more than one sixteenth in any one subnet; on 17 September 2026 that target-mix setting was removed again, so earnings stay in the tokens they were paid in, and from 21 September a validator could reshape its basket only by trading one holding for another, within limits on price, size and daily turnover.[^bt-baskets] Chapter 16 explains how this affects what root stakers earn.

**Why.** Const announced in June 2026 that "root is coming back, and it's going to be glorious"[^x-20260615], and gave his reasons in eight points.[^x-20260617] Three matter most for a newcomer: keeping root's earnings in subnet tokens removes a constant source of selling ("we keep more value in alpha by turning off net negative root sell pressure"); validators who hold weak subnets' tokens in their baskets expose themselves, and those subnets, to scrutiny; and the two kinds of validator now have distinct jobs: "subnet validators optimize commodities, root validators optimize TAO revenue."

**What changed in practice.** Root's earnings now sit, unsold, across many subnets' tokens until stakers claim them, and root validators have become something like fund managers. By mid-November 2026 basket trading was active but small: the latest 200 basket trades, over three days, moved 351 TAO, against 5.52 million TAO staked on root.[^ts-basket]

### Root's influence in subnets

Root's TAO also adds to its validators' influence inside every subnet: each TAO on root counts for 0.18 units of influence in each subnet, alongside that subnet's own tokens.[^ts-net] And by default, as Chapter 8 explained, root's validators lend their backing to every new subnet's owner.

### What root no longer does

Root used to decide how much new TAO each subnet received, by voting.[^code-rootweights] That is no longer the case: today each subnet's share depends on the market price of its token (Chapter 14). Root's role today is a TAO-denominated investment across all subnets and a source of influence in each of them. The network-wide switches of Chapter 11 share only the name: they belong to the chain's administrator key, which the software also calls "root", not to root's stakers or validators.

### A misconception to avoid

*"Root stakers choose which subnets get emissions."* Not any more. Today the market price of each subnet's token decides its share. Root earns from all subnets, but does not allocate between them.

### Summary

- **Root** (subnet 0) is not a competition: it is where TAO is staked without choosing a subnet.
- Root stakers back one of 64 root validators and earn a cut of every subnet's new tokens: large on young subnets (up to 41% on a brand-new one), small on the oldest (about 5%).
- Since the **Root Reborn** update (August 2026), root's earnings are no longer sold automatically: they accumulate as baskets of subnet tokens, which stakers claim in TAO when they choose. The aim was to remove constant selling of subnet tokens.
- Root TAO counts as influence in every subnet (0.18 per TAO), and root validators back new owners by default.
- Root no longer decides how new TAO is shared between subnets.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-split]: Subtensor version 490, `subnets/emission_weights.rs` (the five-slot split, root's share, gamma shares); Bittensor documentation, "eTAO" guide (https://www.bittensor.com/docs/guides/etao).

[^x-20250207]: Const on X, 7 February 2025. https://x.com/const_reborn/status/1887993127979344126

[^rel-334]: Subtensor releases v3.2.10-334 (flow emissions, root claims; live 4 November 2025) and v3.2.11-338 (live 5 November 2025). https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.10-334 ; https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.11-338

[^bt-v441]: Bittensor release notes, version 441, "Root Reborn" (live 3 August 2026, block 8,765,683). https://www.bittensor.com/releases/v441-upgrade ; https://github.com/RaoFoundation/subtensor/releases/tag/v441

[^docs-root]: Bittensor documentation, "Root Reborn" (https://www.bittensor.com/docs/guides/root-reborn), "Beta tokens" (https://www.bittensor.com/docs/concepts/beta-tokens) and "Basket trading" (https://www.bittensor.com/docs/guides/basket-trading) guides; subtensor version 490.

[^bt-baskets]: Bittensor release notes, versions 450 (curated baskets, live 27 August 2026) and 461 (basket trading; it reached the chain as version 464 on 17 September 2026 and was switched on by version 468 on 21 September 2026). https://www.bittensor.com/releases/v450-upgrade ; https://www.bittensor.com/releases/v461-upgrade ; Bittensor documentation, "Basket trading" (https://www.bittensor.com/docs/guides/basket-trading).

[^x-20260615]: Const on X, 15 June 2026. https://x.com/const_reborn/status/2066615306944917611

[^x-20260617]: Const on X, 17 June 2026 (eight-point rationale for Root Reborn). https://x.com/const_reborn/status/2067249077545324874

[^ts-basket]: Taostats event index, `BasketSwapped` events, read 16 November 2026; chain storage (basket settings), same day.

[^code-rootweights]: Subtensor version 490, `migrations/migrate_remove_root_weights.rs` (root no longer sets weights between subnets).
