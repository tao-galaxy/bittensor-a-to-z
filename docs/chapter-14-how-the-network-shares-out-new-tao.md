---
title: "Chapter 14. How the network shares out new TAO"
---

**What you will learn:** how the network decides each subnet's share of the 3,600 new TAO a day, and what that TAO does when it reaches the subnet's pool.

### Price as the signal

The network needs a rule for dividing new TAO among its subnets, 142 in December 2026.[^chain-weekly] It cannot judge whether weather forecasts are worth more than computing power. Instead, it lets the market judge: since June 2026, a subnet's share of new TAO depends on the price of its token.[^runtime] The more people are willing to pay for a subnet's token, the larger its share.

### A moving average

The network does not use the price of the moment. It uses a **moving average** of the price, which follows the price with a delay. For a subnet started six months ago, the average covers half of the distance to a new price in about 9 hours, and 90% of it in about 30 hours. A younger subnet's average is slower. It starts from zero, and takes four to five days to reach half of the price.[^code-average] Three consequences follow:

- a surge that lasts an hour or two barely changes the subnet's share;
- a price that rises and stays high raises the share within a day or two;
- a fall in the price reaches the share just as fast. In December 2026, after a sharp fall in its token's price, the average of subnet 12 lost half its value in less than two days.[^code-average]

### Recent purchases count for less

Since 18 December 2026, the network lowers the average of a subnet whose pool was filled recently. It compares two amounts: the TAO of recent purchases, and all the TAO in the pool. If recent purchases make up 10% of the pool, the average counts for 10% less. The TAO paid to register the subnet counts as a recent purchase too. Sales cancel the latest purchases first, and what is left fades with time, by half in about two weeks.[^code-maturity] So someone who buys a large amount of a token to win the subnet more TAO gains only part of the effect within days, and the rest only if the purchase is held for weeks.

### Withheld miners' pay no longer counts

The average price, lowered for recent purchases, sets the subnet's **claim** on new TAO: the higher the average, the larger the claim. From June to December 2026, the claim was also reduced in proportion to any share of miners' pay that the owner routed to their own keys (Chapter 15). An owner who withheld half of what miners should earn saw their subnet's claim halved; an owner who withheld all of it received no new TAO at all.[^code-coinbase] Since 15 December 2026, withholding miners' pay no longer lowers the claim.[^code-withheld]

### The gate: small subnets get little or nothing

Since July 2026, each subnet's claim passes through a **gate** that favours larger subnets. Below a threshold, a subnet's share is pushed towards zero; above it, a subnet keeps nearly its full share. The threshold is the claim of the 48th largest subnet; until 23 November 2026, it was that of the 32nd. In December 2026 it was about 0.6% of all subnets' combined claims.[^code-gate-rank] The gate is smooth:[^code-coinbase]

| A subnet's claim, compared with the threshold | Share of its claim it keeps |
|---|---|
| Twice the threshold | about 89% |
| At the threshold | 50% |
| Half the threshold | about 11% |
| A quarter of the threshold | about 1.5% |

So the gate takes TAO away from most subnets: every subnet below the 48 largest. The network then divides the 3,600 TAO a day in proportion to the claims that remain after the gate, so the TAO taken from small subnets goes to the others, and the whole amount is always shared out.[^ts-subnets]

### Other conditions

A subnet also receives nothing unless all of the following are true:

- its owner has started it (a single action after registration, which can be made immediately);
- it is accepting new miners;
- the network's administrators have not switched off its TAO (Chapter 11). A switched-off subnet's share goes to the others, while its own token payments to miners and validators continue.[^code-coinbase]

### How the rule has changed

This rule is recent, and it changed at least six times between November 2025 and December 2026:

- from November 2025, shares followed **net flows**: how much TAO people staked into a subnet minus how much they took out;
- from 23 June 2026, shares followed the **average price**, reduced for withheld miners' pay;
- from 27 July 2026, the **gate** was added;[^runtime]
- from 23 November 2026, the gate's threshold was the claim of the 48th largest subnet instead of the 32nd;[^code-gate-rank]
- from 15 December 2026, withheld miners' pay no longer reduced a subnet's share;[^code-withheld]
- from 18 December 2026, recent purchases counted for less.[^code-maturity]

A further change has been proposed: Const said in September 2026 that the network would start measuring buying from outside Bittensor and use it in sharing out TAO, and to "expect it in early 2027".[^keynote]

### What the TAO does when it arrives

Once a subnet's share is decided, the TAO goes to its pool, where it does one of two things.

1. **It is added to the pool, together with new subnet tokens.** The network creates new subnet tokens worth the same amount at the current price and puts both into the pool's drawers. Because both drawers grow in the same proportion, the price does not change, but the pool becomes deeper, so future trades move the price less. This is called **injection**.
2. **It buys subnet tokens from the pool.** The TAO goes into the TAO drawer and subnet tokens come out, exactly as if someone had bought them. This raises the price. The tokens bought are kept by the network itself, not paid to anyone; buying them is what supports the price. This is called a **chain buy**.[^code-coinbase]

Which of the two happens depends on how young the subnet is. The number of new tokens the network may add to a pool is capped, and the cap is high for a young subnet and shrinks as the subnet issues more tokens over time. A young subnet's TAO therefore mostly goes in by injection, deepening its pool. An older subnet's TAO mostly buys its token, supporting its price. Here "young" means that the subnet has issued few of its own tokens so far; the same measure sets root's cut (Chapter 15).[^code-coinbase]

### WeatherNet

Over the past three months WeatherNet's average price has risen, but its claim is still below the gate's threshold, at about three quarters of it. The gate lets through about 30% of that claim; once the TAO taken from smaller subnets has been shared out, WeatherNet receives 0.5% of new TAO: 18 TAO a day.

WeatherNet is still young, so its injection cap is high. All 18 TAO a day go into its pool by injection, along with about 900 new WeatherNet tokens at 0.02 TAO each. WeatherNet's price does not move as a result, but its pool grows deeper every day.

### In practice

On 16 November 2026, sharing was highly concentrated:

- 32 of the 128 subnets received no new TAO at all. At the same time, 25 subnets were withholding all of their miners' pay, which by itself dropped a subnet's share to zero under the rule of the time; this probably explains most of the 32;
- the 10 largest recipients received 64.9% of new TAO, and the 20 largest 86.0%;
- the largest recipient, Lium (subnet 51), received 16.4%.[^ts-subnets]

Across the network, only 28% of new TAO was added to pools by injection; the other 72% bought subnet tokens from the pools, because most of the money goes to older subnets.[^ts-subnets]

### A misconception to avoid

*"All the TAO a subnet receives is added to its pool."* Only part of it is. In November 2026, 72% of new TAO was used to buy subnet tokens from the pools. Young subnets mostly receive injections; older ones mostly receive chain buys.

### Summary

- Each subnet's share of new TAO depends on a **moving average of its token's price**, which follows a lasting change within a day or two on all but young subnets. Since December 2026, recent purchases count for less, and miners' pay that the owner withholds no longer reduces the share.
- A **gate** pushes the share of subnets below a threshold (the claim of the 48th largest subnet) towards zero; the TAO taken goes to the others.
- A subnet receives nothing unless it has started, accepts miners and has not been switched off by the administrators.
- The rule changed at least six times between November 2025 and December 2026, and a further change is proposed for 2027.
- Arriving TAO is either **injected** with new tokens (price unchanged, pool deeper) or used for a **chain buy** (price supported). Young subnets mostly inject; older ones mostly buy.

[^runtime]: Taostats runtime history (software versions and their dates); Taostats documentation, "How emission works"; subtensor version 490, `coinbase/subnet_emissions.rs`.

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^keynote]: Jacob Steeves (Const), "Harness the Exploit, Fight the Cabal", keynote at Exploit 26, Montreal, 28 September 2026. Recording: https://stream.vidaio.io/vod.html?talk=agenda-50eab18502bea516b3b4422dcea635fa
[^chain-weekly]: Bittensor's chain, read by the book's weekly check in the month the text gives. The first readings were on 22 and 23 December 2026, at blocks 9,779,626 to 9,785,183 (software versions 601 and 602). Items read: `SubtensorModule.NetworksAdded` (the subnets, root not counted), `SubnetLimit`, `TotalIssuance`, and, for each subnet, `SubtokenEnabled` (started), `NetworkRegistrationAllowed`, `MaxAllowedUids` (slots), `ImmunityPeriod`, `MaxAllowedValidators` (validator permits), `Tempo` (round length), `CommitRevealWeightsEnabled`, `Yuma3On`, `LiquidAlphaOn`, `SubnetEpochConsensus` (Yuma or Null consensus), `CollateralLockShare` (collateral), `MechanismCountCurrent` (competitions) and `SubnetTAO` (the TAO in its pool). `facts/checks.yml` in the book's repository lists each sentence and the item it reads.

[^code-withheld]: Subtensor version 506, `pallets/subtensor/src/coinbase/subnet_emissions.rs`, `get_shares` (withheld miners' pay "does not lower its share"; until version 502, `scale_price_shares_by_miner_burn` lowered it), https://github.com/RaoFoundation/subtensor/blob/v506/pallets/subtensor/src/coinbase/subnet_emissions.rs ; and `pallets/subtensor/src/subnets/emission_weights.rs`, `validate_subnet_emission_weights` (no lowest share for miners and no highest share for burn and recycle; version 502 had both), https://github.com/RaoFoundation/subtensor/blob/v506/pallets/subtensor/src/subnets/emission_weights.rs ; both unchanged on these points in version 602, which the chain ran at block 9,801,668. Chain: the runtime version is 502 at block 9,729,424 and 506 at block 9,729,425 (15 December 2026). Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions) and "Emission weights" (https://www.bittensor.com/docs/concepts/emission-weights), agrees; its guide "eTAO" (https://www.bittensor.com/docs/guides/etao) still gave the old limits. Read 25 December 2026.

[^code-average]: Subtensor version 602, `pallets/subtensor/src/staking/stake_utils.rs`, `moving_price_step_with` and `update_moving_price_with_spot` (each block, the average moves towards the price by `SubnetMovingAlpha` × age ÷ (age + `EMAPriceHalvingBlocks`), where age is the number of blocks since the subnet was started), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/staking/stake_utils.rs ; chain storage `SubnetMovingAlpha` (1,288,490 ÷ 2^32, that is, 0.0003) and `EMAPriceHalvingBlocks` (201,600 blocks, about four weeks, for every subnet), block 9,801,758; `SubnetMovingAlpha` had the same value at block 6,921,749. The hours and days in the text are worked out from these. The code's default for `SubnetMovingAlpha`, 0.000003, is 100 times slower and is not what the chain uses; a window of about 93 days, given by one guide (https://guides.learnbittensor.org/learn/emissions), matches that default. Subnet 12: chain storage `SubnetMovingPrice`, 0.00443 TAO at block 9,780,400 (22 December 2026) and 0.00210 at block 9,792,400 (24 December 2026). Read 25 December 2026.

[^code-maturity]: Subtensor version 602, `pallets/subtensor/src/coinbase/subnet_emissions.rs` (the average price is multiplied by 1 − `FlowPriceMaturityLambda` × recent purchases and registration funding ÷ the pool's TAO, never below zero), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/subnet_emissions.rs ; and `pallets/subtensor/src/coinbase/credited_flow.rs` (`flow_buy`, `flow_out` and `aging`: purchases are added, sales take away the most recent first, and what is left fades on two clocks, 216,000 and 432,000 blocks, so by half in about 14 days), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/credited_flow.rs ; chain storage `FlowPriceMaturityLambda`: not set at block 9,752,063, 1 from block 9,752,064 (18 December 2026, 21:27 UTC, software version 600). Taostats documentation, "TAO flow" (https://taostats.io/docs/concepts/how-emission-works/tao-flow), agrees. Read 25 December 2026.

[^code-gate-rank]: Subtensor version 602, `pallets/subtensor/src/coinbase/subnet_emissions.rs`, `effective_emission_gate_bar` (the threshold is the claim ranked at `EmissionBarRank`), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/subnet_emissions.rs ; chain storage `EmissionBarRank`: not set at block 9,571,332, so the code's default of 32 held; 48 from block 9,571,333 (23 November 2026, 18:54 UTC). `EmissionGateBar` (the threshold): 0.88% at block 9,520,400 (16 November 2026) and 0.61% at block 9,801,758 (25 December 2026). Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions), still gave the 32nd. Read 25 December 2026.
