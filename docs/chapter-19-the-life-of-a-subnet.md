---
title: "Chapter 19. The life of a subnet"
---

**What you will learn:** the stages a subnet goes through, from registration to removal, and what changes for it at each stage.

### Birth: registration

A subnet starts when someone pays its registration cost (Chapter 8). The cost moves with demand: it doubles each time anyone registers a subnet, then falls steadily. If nobody else registers one, it is back to the last price paid after two days (14,400 blocks), and keeps falling from there, never below 1 TAO.[^code-reg-price] On 16 November 2026 it stood at about 136 TAO; the four registrations of 9 to 15 November had each paid about 86 TAO.[^ts-reg]

The TAO paid becomes the first content of the new subnet's pool (Chapter 13). The owner receives no tokens for it. Until late November 2026 all 128 places were taken, so each registration also removed an existing subnet (below). In December 2026, 142 of the 160 places were taken, so a registration no longer removed one.[^ts-limit][^chain-weekly]

### Switching on

A registered subnet receives nothing until its owner makes a single "start" call. The rules allow it immediately, but not every owner makes it at once: one subnet registered on 9 November 2026 had still not started a week later.[^ts-subnets]

### The protected period: the first 60 days

For its first 60 days (432,000 blocks), a new subnet cannot be removed, however low its price.[^ts-net] These are its most fragile weeks, for three reasons that earlier chapters explained:

- **Root takes most of the validators' share.** A brand-new subnet has issued almost no tokens, so root's cut is close to the whole 41% (Chapter 15).
- **The owner's validator holds most of the influence.** The subnet's tokens are new and few people hold them, so independent validators have little stake. By default, root's validators lend their backing to the owner's validator (Chapter 8), so on day one the owner largely decides who gets paid. Four hotkeys had opted out of this lending in November 2026, among them that of the largest root validator, tao.bot.[^code-parent]
- **Its TAO is added, not spent.** Whatever TAO the subnet receives goes into its pool by injection, deepening it without lifting the price (Chapter 14). The network shares TAO according to an average price that starts from zero, and it counts recent money in the pool for less. So a new subnet's share builds up over days and weeks, not at once.[^code-average][^code-maturity]

The protected period is the time an owner has to attract miners who do real work, validators who score them honestly, and stakers who want the token.

### Growing up

If the subnet survives and its token holds value, three things change as it issues more tokens:

- root's cut shrinks, so its own validators and stakers keep more of their share;
- independent validators accumulate stake, and the owner's control over scores weakens;
- more of the TAO it receives is spent buying its token from the pool (chain buys) instead of being added alongside new tokens.

### Maturity: holders can take over

After one year, a subnet's ownership can change hands without the owner's consent. Holders who lock their tokens behind a hotkey build up **conviction**, which grows over about 43 days and, once a lock is released, fades over about 130 days. If the hotkey with the most conviction exceeds 18% of the eligible tokens, it becomes the new owner. An owner defends by locking tokens too: locks on the owner's own hotkey count in full immediately. In November 2026, 13 owners had set their earnings to be locked automatically.[^docs-conviction] The rule was Bittensor's answer to Covenant AI's exit in April 2026, when the tokens held under three subnets' owner keys were sold and their team left (Chapter 23); Const presented it as a remedy for "founders who rug their token holders".[^x-20260410b]

### Death: removal

Once its protection ends, a subnet can be removed whenever all places are taken and someone registers a new one. The network removes the unprotected subnet with the lowest average token price. Its pool is closed and the TAO in it is shared among its token holders, in proportion to their holdings and often at less than the last price (Chapter 13). Locked tokens are paid out like any others, but the conviction built on them is lost.[^docs-subnets]

A subnet can also be cut off without being removed: the network's administrators can switch off its TAO (Chapter 11). From June to December 2026, an owner who withheld all of miners' pay also received no new TAO (Chapter 14).

### Other ways to start

A subnet does not have to be paid for by one person. A **crowdloan** collects TAO from many contributors for between 7 and 60 days and registers the subnet as a **lease**. Contributors receive a share of the owner's slot (not of the whole subnet's tokens), paid in TAO every 100 blocks. A leased subnet must keep the owner's slot at 18% or more.[^docs-subnets]

### WeatherNet

Clara registers WeatherNet and starts it the same day. For two months, her validator, backed by root's validators, sets most of the scores; root takes most of the validators' share; and WeatherNet's TAO deepens its pool without lifting the price. By day 60 she has around a hundred miners, three independent validators with growing stake, and a token price that sits in the upper half of subnets, which protects it from removal. If she neglects WeatherNet after its first birthday, a committed group of holders could take it over.

### In practice

Between 4 October and 15 November 2026, 12 new subnets were registered, each replacing a removed one, and 14 subnets were inside their protected period.[^ts-reg] A census of all 128 subnets on 18 November 2026, made for this book's research, counted 59 active, 31 pivoting (renamed or rebuilt within 90 days), 14 newly registered, 13 dormant and 11 empty shells with no product or code.[^census] Pivoting is common: subnets that keep their number often change their task entirely.

### A misconception to avoid

*"A new subnet is protected for six months."* It is not. Older documents say four or six months; the chain says 432,000 blocks, which is 60 days.[^ts-net]

### Summary

- Registration costs about 86–136 TAO (November 2026), doubling with each registration and falling back over two days; the TAO seeds the pool.
- A subnet earns nothing until its owner starts it.
- For 60 days it cannot be removed; during that time root takes most of the validators' share, the owner's validator holds most of the influence, and its TAO deepens its pool.
- As it issues more tokens, root's cut shrinks, independent validators gain weight, and more of its TAO buys its token.
- After a year, holders with enough conviction can take ownership.
- When all places are taken, each new registration removes the lowest-priced subnet whose protection has ended; its pool is shared among its holders.

[^ts-reg]: Taostats, subnet registration history and registration cost, 4 October to 16 November 2026.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^code-parent]: Subtensor version 490, `AutoParentDelegationEnabled` in `lib.rs` (root validators lend their backing to new owners by default); chain storage read 16 November 2026 (four opt-outs).

[^docs-conviction]: Bittensor documentation, "Conviction" (https://www.bittensor.com/docs/guides/conviction); Taostats documentation, "Conviction"; chain storage read 16 November 2026.

[^x-20260410b]: Const on X, 10 April 2026, 02:20 UTC (lock-based subnet ownership). https://x.com/const_reborn/status/2042427496751063191

[^docs-subnets]: Bittensor documentation, "Subnets" guide (https://www.bittensor.com/docs/guides/subnets) (registration, removal and dissolution, crowdloans and leases, trimming).

[^census]: Census of all 128 subnets, made during the research for this book on 18 November 2026 from each subnet's code, documentation and on-chain identity, and a Taostats snapshot of the same day. Classifications are judgements. Not published.
[^ts-limit]: Chain storage `SubtensorModule.SubnetLimit` = 160, read through the Taostats RPC on 11 December 2026; Taostats subnet registrations (`/v1/subnets/registrations`), read 11 December 2026: subnets 129 to 136 registered from 26 November to 9 December 2026.
[^chain-weekly]: Bittensor's chain, read by the book's weekly check in the month the text gives. The first readings were on 22 and 23 December 2026, at blocks 9,779,626 to 9,785,183 (software versions 601 and 602). Items read: `SubtensorModule.NetworksAdded` (the subnets, root not counted), `SubnetLimit`, `TotalIssuance`, and, for each subnet, `SubtokenEnabled` (started), `NetworkRegistrationAllowed`, `MaxAllowedUids` (slots), `ImmunityPeriod`, `MaxAllowedValidators` (validator permits), `Tempo` (round length), `CommitRevealWeightsEnabled`, `Yuma3On`, `LiquidAlphaOn`, `SubnetEpochConsensus` (Yuma or Null consensus), `CollateralLockShare` (collateral), `MechanismCountCurrent` (competitions) and `SubnetTAO` (the TAO in its pool). `facts/checks.yml` in the book's repository lists each sentence and the item it reads.
[^code-reg-price]: Subtensor version 602, `pallets/subtensor/src/coinbase/root.rs`, `get_network_lock_cost` and `get_lock_reduction_interval` (the time stored on the chain is multiplied by the new TAO per block, so it halved with the first halving), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/root.rs ; chain storage `SubtensorModule.NetworkLockReductionInterval` = 28,800 blocks and `SubtensorModule.NetworkMinLockCost` = 1 TAO, read 25 December 2026. Checked against the price the chain gave, after a registration at 184.4 TAO: 249.1 TAO at block 9,780,538 and 156.9 TAO at block 9,787,738, so half of 184.4 TAO in 7,200 blocks.

[^code-average]: Subtensor version 602, `pallets/subtensor/src/staking/stake_utils.rs`, `moving_price_step_with` and `update_moving_price_with_spot` (each block, the average moves towards the price by `SubnetMovingAlpha` × age ÷ (age + `EMAPriceHalvingBlocks`), where age is the number of blocks since the subnet was started), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/staking/stake_utils.rs ; chain storage `SubnetMovingAlpha` (1,288,490 ÷ 2^32, that is, 0.0003) and `EMAPriceHalvingBlocks` (201,600 blocks, about four weeks, for every subnet), block 9,801,758; `SubnetMovingAlpha` had the same value at block 6,921,749. The hours and days in the text are worked out from these. The code's default for `SubnetMovingAlpha`, 0.000003, is 100 times slower and is not what the chain uses; a window of about 93 days, given by one guide (https://guides.learnbittensor.org/learn/emissions), matches that default. Subnet 12: chain storage `SubnetMovingPrice`, 0.00443 TAO at block 9,780,400 (22 December 2026) and 0.00210 at block 9,792,400 (24 December 2026). Read 25 December 2026.

[^code-maturity]: Subtensor version 602, `pallets/subtensor/src/coinbase/subnet_emissions.rs` (the average price is multiplied by 1 − `FlowPriceMaturityLambda` × recent purchases and registration funding ÷ the pool's TAO, never below zero), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/subnet_emissions.rs ; and `pallets/subtensor/src/coinbase/credited_flow.rs` (`flow_buy`, `flow_out` and `aging`: purchases are added, sales take away the most recent first, and what is left fades on two clocks, 216,000 and 432,000 blocks, so by half in about 14 days), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/credited_flow.rs ; chain storage `FlowPriceMaturityLambda`: not set at block 9,752,063, 1 from block 9,752,064 (18 December 2026, 21:27 UTC, software version 600). Taostats documentation, "TAO flow" (https://taostats.io/docs/concepts/how-emission-works/tao-flow), agrees. Read 25 December 2026.
