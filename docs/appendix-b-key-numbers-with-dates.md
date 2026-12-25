---
title: "Appendix B. Key numbers, with dates"
---

Rules (timings, fees, limits) are written without a date and checked against the chain every week. Figures carry the date they were read; a figure whose row gives no date was read on 16–18 November 2026. They change; check them before relying on them.

| Number | Value | Chapter |
|---|---|---|
| Time per block | 12 seconds; 7,200 blocks a day | 4 |
| New TAO per block | 0.5 (3,600 a day) | 12 |
| TAO supply cap | 21 million | 12 |
| TAO issued | about 11.9 million (December 2026) | 12 |
| Next TAO halving | expected around late 2029 | 12 |
| TAO price | $189.67 (down 29% over 30 days) | 12 |
| Value of new TAO | about $683,000 a day; about $249 million a year | 12, 18 |
| Number of subnets | 142 (December 2026); at most 160, a limit raised from 128 by 26 November 2026[^ts-limit][^chain-weekly] | 8, 23 |
| Subnet registration cost | about 86 TAO paid (9–15 November); asking price about 136 TAO on 16 November | 8, 19 |
| Protection of a new subnet | 60 days (432,000 blocks) | 8, 19 |
| New subnet tokens per block | 1 per subnet (7,200 a day) | 15 |
| Default split of new subnet tokens | miners 41%, validators 41%, owner 18% | 15 |
| Owner's allowed share | 0–33%; no minimum for miners since 15 December 2026[^code-withheld] | 15 |
| Root's cut | nearly 41% on a brand-new subnet; about 20% at 1 million tokens issued; about 5% on the oldest | 15 |
| TAO staked | 7.48 million: 5.52 million on root, 1.96 million equivalent in subnet tokens | 7, 9 |
| Combined value of all subnet tokens | 4.87 million TAO | 13 |
| Trade fee | about 0.05% | 13 |
| Yearly tax on pools | 18% a year of both sides | 12, 13 |
| Share of new TAO used for chain buys | 72% | 14 |
| Gate threshold | the claim of the 48th largest subnet; about 0.6% of all subnets' combined claims (December 2026)[^code-gate-rank] | 14 |
| Concentration of new TAO | top 10 subnets 64.9%, top 20 86.0%; 32 subnets none | 14 |
| Slots per subnet | 256 on 127 subnets (December 2026) | 20 |
| Slot price | 0.0005–3.16 TAO; median 0.022 | 20 |
| Newcomer immunity | 5,000 blocks (about 17 hours) on 80 subnets (December 2026) | 20 |
| Validator permits | 64 on 130 subnets (December 2026); stake weight above 1,000 | 6, 20 |
| Weight of root TAO in each subnet | 0.18 per TAO | 9, 20 |
| Validator take | 0–18% | 6 |
| Round length | 360 blocks (about 72 minutes) on 138 subnets (December 2026) | 21 |
| Commit-reveal | on in 101 subnets (December 2026) | 21 |
| Coldkey swap delay | 5 days (36,000 blocks); none since 10 December 2026 | 4 |
| Subnets with paying customers | 23, according to Const (September 2026) | 10 |
| Self-reported company revenue | about $53.6 million a year for 7 subnets (Lium $35.5 million) | 10, 18 |
| Buybacks by teams | about $26.0 million a year across 16 subnets | 18 |
| Gamma, first week | about $45,600 charged, $43,223 of it in one payment | 18 |
| Subnets withholding all miners' pay | 25 | 15, 26 |
| Subnet status (census, 18 November) | 59 active, 31 pivoting, 14 new, 13 dormant, 11 shells | 19, 24 |
| Live software version | 490 on 16 November 2026; each later version is listed in Appendix H | 11 |

[^ts-limit]: Chain storage `SubtensorModule.SubnetLimit` = 160, read through the Taostats RPC on 11 December 2026; Taostats subnet registrations (`/v1/subnets/registrations`), read 11 December 2026: subnets 129 to 136 registered from 26 November to 9 December 2026.
[^chain-weekly]: Bittensor's chain, read by the book's weekly check in the month the text gives. The first readings were on 22 and 23 December 2026, at blocks 9,779,626 to 9,785,183 (software versions 601 and 602). Items read: `SubtensorModule.NetworksAdded` (the subnets, root not counted), `SubnetLimit`, `TotalIssuance`, and, for each subnet, `SubtokenEnabled` (started), `NetworkRegistrationAllowed`, `MaxAllowedUids` (slots), `ImmunityPeriod`, `MaxAllowedValidators` (validator permits), `Tempo` (round length), `CommitRevealWeightsEnabled`, `Yuma3On`, `LiquidAlphaOn`, `SubnetEpochConsensus` (Yuma or Null consensus), `CollateralLockShare` (collateral), `MechanismCountCurrent` (competitions) and `SubnetTAO` (the TAO in its pool). `facts/checks.yml` in the book's repository lists each sentence and the item it reads.

[^code-withheld]: Subtensor version 506, `pallets/subtensor/src/coinbase/subnet_emissions.rs`, `get_shares` (withheld miners' pay "does not lower its share"; until version 502, `scale_price_shares_by_miner_burn` lowered it), https://github.com/RaoFoundation/subtensor/blob/v506/pallets/subtensor/src/coinbase/subnet_emissions.rs ; and `pallets/subtensor/src/subnets/emission_weights.rs`, `validate_subnet_emission_weights` (no lowest share for miners and no highest share for burn and recycle; version 502 had both), https://github.com/RaoFoundation/subtensor/blob/v506/pallets/subtensor/src/subnets/emission_weights.rs ; both unchanged on these points in version 602, which the chain ran at block 9,801,668. Chain: the runtime version is 502 at block 9,729,424 and 506 at block 9,729,425 (15 December 2026). Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions) and "Emission weights" (https://www.bittensor.com/docs/concepts/emission-weights), agrees; its guide "eTAO" (https://www.bittensor.com/docs/guides/etao) still gave the old limits. Read 25 December 2026.

[^code-gate-rank]: Subtensor version 602, `pallets/subtensor/src/coinbase/subnet_emissions.rs`, `effective_emission_gate_bar` (the threshold is the claim ranked at `EmissionBarRank`), https://github.com/RaoFoundation/subtensor/blob/v602/pallets/subtensor/src/coinbase/subnet_emissions.rs ; chain storage `EmissionBarRank`: not set at block 9,571,332, so the code's default of 32 held; 48 from block 9,571,333 (23 November 2026, 18:54 UTC). `EmissionGateBar` (the threshold): 0.88% at block 9,520,400 (16 November 2026) and 0.61% at block 9,801,758 (25 December 2026). Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions), still gave the 32nd. Read 25 December 2026.
