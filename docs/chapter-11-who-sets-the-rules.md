---
title: "Chapter 11. Who sets the rules"
slug: "chapter-11-who-sets-the-rules"
order: 12
part: "Part III. The participants"
prev: "chapter-10-customers"
next: "chapter-12-where-tao-comes-from"
words: 2782
notes: 44
---

**What you will learn:** who writes and changes Bittensor's rules, what powers they hold, how the rules have changed since 2020, and the main conflicts and crises in Bittensor's history.

### The rules live in the chain's software

Bittensor's rules (how many subnets are allowed, how new TAO is shared, how pay is calculated) are written in the software that every copy of the chain runs. Changing a rule means upgrading that software or, for settings the software leaves adjustable, a decision by the network's administrators. Upgrades are numbered: on 16 November 2026 the live version was number 490, in place since 10 November; by 10 December it was 502.[^runtime][^bt-releases]

### Who maintains the software

The chain's software is developed in the open: anyone can read it and propose changes. Releases are prepared by Bittensor's core developers. In November 2026, an upgrade went live only after two approvals: one from an automated release process and one from a small group of key holders, called the **triumvirate**.[^release-489]

### The administrators' switches

Some powers are reserved for the network's administrators. They act through a key that the software calls "root", but it is not the root of Chapter 9: root's stakers and validators have no say over these switches. The administrators control:

- a few subnet settings that owners cannot change, such as the share of stake that counts as a majority in Yuma Consensus;
- a **per-subnet switch** that stops a subnet from receiving new TAO, in which case its share goes to the other subnets. It was used 284 times between June and mid-November 2026;[^ts-switch]
- the switches that control **gamma**, the on-chain payment system (Chapter 10).

### The rules change often

Rules that seem fundamental have changed several times in a short period. The chain has run 192 versions of its software between its first block in March 2023 and December 2026, roughly one a week.[^ts-runtime-hist] Most versions are small, but some rewrote how the whole economy works. How new TAO is shared between subnets alone changed three times between late 2025 and July 2026 (Chapter 14). Anyone building on Bittensor should expect the rules to keep moving, and should read the current version rather than rely on older explanations, including this book's.

### How the rules changed: a short history

The table lists the changes that matter most for understanding today's network. Unless stated otherwise, each date is the day the change went live on the chain, read from the chain's own record of its software versions.[^ts-runtime-hist] Several terms in the table are explained in later chapters, which the table names.

| When | Change | What it did |
|---|---|---|
| March 2020 | The first paper | "Yuma Rao", a pseudonym, and co-authors including Jacob Steeves (Const) describe a market where AI models rate each other and are paid in a token for being useful.[^whitepaper] |
| 2021 | Early networks | Two early networks, Kusanagi and then Nakamoto, ran. Little first-hand record survives; the usual account, from secondary sources, is that Kusanagi was halted in 2021 and replaced by Nakamoto.[^early-nets] |
| 20 March 2023 | Today's chain | The current chain, called Finney, produces its first block.[^ts-runtime-hist] |
| October 2023 | "Revolution" | Registering a subnet becomes open to anyone, and root is created; root's validators vote on how new TAO is shared between subnets.[^revolution] |
| June 2024 | Commit-reveal | Validators can hide their scores until a round ends, so others can copy only old scores (Chapter 6).[^rel-111] |
| February 2025 | Dynamic TAO ("dTAO") | Every subnet gets its own token and a pool where it trades against TAO; staking on a subnet becomes buying its token; root's vote on sharing out new TAO ends, and market prices take over (Chapters 13 and 14).[^rel-dtao] Const summed it up as "Root is dead, long live Bittensor".[^x-20250207] |
| September 2025 | 128 subnets; removal returns | The number of subnets is capped at 128 and each new subnet replaces the lowest-priced unprotected one; a subnet can run several competitions (Chapters 19 and 22).[^rel-320] |
| November 2025 | "TaoFlow" | Each subnet's share of new TAO follows the net amount of TAO staked into it (Chapter 14).[^rel-334] |
| 15 December 2025 | First halving | New TAO per block falls from 1 to 0.5, from 7,200 to 3,600 a day (Chapter 12).[^ts-halving] |
| 23 June 2026 | Sharing by price | Shares of new TAO follow each subnet's average price, reduced for owners who withhold miners' pay (Chapter 14).[^rel-421] |
| 27 July 2026 | The gate | Subnets below a demand threshold receive almost no new TAO (Chapter 14).[^bt-v440] |
| 3 August 2026 | Root Reborn | Root's earnings stop being sold for TAO and accumulate as subnet tokens in baskets (Chapter 9).[^bt-v441] |
| 14 August 2026 | Conviction | After a subnet's first year, holders who lock enough of its token can take over its ownership (Chapter 19).[^bt-v446] |
| 7 October 2026 | Null consensus | An optional rule under which the single largest validator sets miners' pay alone (Chapter 21).[^bt-null] |
| 19 October 2026 | Owner-set split ("eTAO") | Each owner chooses, within limits, how the subnet's new tokens are divided (Chapter 15).[^bt-etao] |
| 9 November 2026 | Gamma switched on | Anyone can give up a subnet's tokens for credits to pay for its services (Chapter 10).[^bt-gamma] |

Two changes have no clear date. Registration once required solving a computing puzzle ("proof of work", as in Bitcoin) and is now bought with a TAO fee, which is recycled; and a **Senate** of the largest root validators, which could veto proposals, has been removed from the software.[^docs-validating]

The rules kept moving after this book's snapshot. By 26 November 2026 the administrators had raised the limit on subnets from 128 to 160, and new subnets were being registered under numbers 129 and up.[^ts-limit] On 3 December an upgrade let gamma credits be transferred between wallets, and on 10 December another added a lending module, switched off for now.[^bt-releases]

### Conflicts and crises

Bittensor's short history has had several public crises. The ones below have a documented record: each rests on at least two independent sources, accusations are quoted rather than stated as fact, and the chain's own records are used wherever they can confirm what happened. Much of the arguing happens in Discord and Telegram groups that cannot be searched afterwards, so this account leans towards what reached the press or X.[^turmoils]

| When | What happened | What came after |
|---|---|---|
| 2023 to 2024 | Validators copy each other's scores instead of testing miners | Commit-reveal, June 2024[^rel-111] |
| July 2024 | About $8 million stolen through a tampered copy of Bittensor's software; transfers stopped for about a week | The package was removed; the standard warning about installing software only from official sources[^block-2024b][^ts-turmoil] |
| May 2025 | The chain stops producing blocks for two and a half hours; we found no published cause | None found[^ts-turmoil] |
| November 2025 to January 2026 | Public dispute over TaoFlow, the rule that shared new TAO by net staking | The rule was replaced by sharing by price in June 2026[^x-20251204b] |
| January 2026 | Tenexium (subnet 67, known as Tenex), which offered leveraged bets on subnet tokens, collapses: its token falls 84% in a day | Its slot passes to a new owner two days later[^subnetedge][^ts-turmoil] |
| April 2026 | Covenant AI leaves Bittensor, calling its governance "decentralization theatre"; its three subnets' tokens fall 52% to 63% in a day | Ownership by locked commitment announced the next day[^block-covenant] |
| June 2026 | The administrators switch off new TAO to 57 subnets in one afternoon | Weekly reviews promised; every subnet switched back on in September[^hackernoon][^ts-turmoil] |
| August 2026 | Ownership of the three former Covenant subnets passes to new wallets | It happens the day conviction goes live[^x-20260814] |

Five of these are worth telling in more detail.

**July 2024: stolen keys and a frozen chain.** A tampered version of Bittensor's own software package (version 6.12.2) was placed on PyPI, the public library from which Python programs are installed. It sent users' private keys to an attacker; people who installed it between 22 and 29 May 2024 were exposed. On 2 July, about 32,000 TAO, then worth about $8 million, was taken from wallets.[^block-2024b] The Opentensor Foundation put the chain in "safe mode": blocks kept coming, but no one could move TAO. The chain's records show no transfers between late on 2 July and 10 July, apart from one.[^ts-turmoil] Const argued that "it was precisely because we had the ability to firewall the chain that we could mitigate the damage".[^x-20240703] The episode also showed that a small group could freeze transfers on the chain. Nearly three months later, Const conceded that the administrators' key "is a multi sig but it does have root privs which is dangerous -- ill admit that".[^x-20240922]

**November 2025: the TaoFlow dispute.** On 4 November 2025, the rule for sharing new TAO between subnets switched from following prices to following net staking, a rule called TaoFlow (Chapter 14).[^x-20251104] Subnets that people were leaving fell to zero new TAO.[^robin] Const listed eleven objections raised against the rule, among them that it "will death spiral low liq subs" and "kills subnet business models", answered each one, and concluded: "Inversely true statements from start to finish."[^x-20251204b] In January 2026 he said that subnets which "had a massive rise before taoflow" had underperformed, and that "this is by design".[^x-20260120] Seven months after it started, TaoFlow was replaced by sharing by price. The episode shows how much money a single rule change can move between teams.

**April 2026: Covenant AI leaves.** Covenant AI ran three subnets, including Templar (subnet 3), which trained AI models across many miners. On 9 April 2026 its founder, Sam Dare, announced that it was leaving Bittensor. As reported by The Block, Covenant called the triumvirate, the small group of key holders who approve upgrades, "decentralization theatre", said Const kept "effective control" over it, and accused him of four things: suspending new TAO to its subnets, removing its moderation rights, deprecating its infrastructure, and "large, visible token sales timed to coincide with operational conflicts".[^block-covenant] Dare wrote on X, as quoted by Decrypt, that it was "centralized control with decentralized branding".[^decrypt-covenant] Const answered point by point. He denied the first charge: "I do not have the ability to suspend emissions." He said he had sold "some of my alpha holdings on his three subnets, because they were not running, and were on near 100% burn code", less than 1% of what he had invested in Covenant's teams, and that this "changed the emission the same way all buys and sells on Bittensor do". He also said he had temporarily stopped Dare from deleting other people's posts in Covenant's Discord channels.[^x-20260410] His posts did not address the charge about the triumvirate. The chain's records show the administrators' switch for stopping a subnet's TAO first being used in June 2026, two months later; under the TaoFlow rule then in force, though, any sale of a subnet's token reduced its share of new TAO.[^ts-switch] The records also show that early that afternoon (UTC) the owner keys of the three subnets passed to new wallets, which then sold tokens for about 47,400 TAO. Who controlled those wallets is not public, and no comment from Covenant on these sales was found. The three tokens fell by 52% to 63% that day, and TAO itself fell about 15%.[^ts-turmoil][^block-covenant]

**June 2026: 57 subnets switched off.** On 22 June 2026, in 78 minutes, the network's administrators used their switch to stop new TAO to 59 subnets, and switched two of them back on the same day.[^ts-turmoil][^hackernoon] According to Our Crypto Talk, the targets were subnets with no miners' pay or no code, and Const promised weekly reviews, "removing dead subnets and bringing back active ones on a case by case basis". Some owners said their subnets were working and that they had not been contacted beforehand.[^ourcryptotalk] The switched-off subnets' own tokens kept being created; only their share of new TAO stopped (Chapter 14).[^code-coinbase] On 9 September the administrators switched every subnet back on, then switched two off again. No reason for any switch is recorded on the chain.[^ts-turmoil]

**August 2026: holders take over a subnet.** Within hours of Covenant's announcement, Const announced that a subnet's ownership would come to depend on "a team's long term economic commitment to the project", so that investors would "see long in advance if an owner has unlocked their tokens".[^x-20260410b] This became conviction (Chapter 19). On 14 August 2026, the day conviction went live, ownership of all three former Covenant subnets passed to new wallets, and Const wrote that subnet 3 "got retaken by holders through vote".[^x-20260814][^ts-turmoil] Subnet 3 now runs as Teutonic.

### What the conflicts have in common

- **Power used quickly in a crisis, then criticised as centralisation.** The 2024 freeze, the 2026 switch-offs and Covenant's charge are the same argument: a small group can act fast, which limits damage and worries those who want a neutral network. None of these episodes took that power away; the administrators' switches have grown in number.
- **Holders bearing the cost of owners' choices.** Some owners stop paying miners, which the chain records (Chapter 14): the withheld pay is burned or recycled rather than kept, but holders are left funding a competition that no longer runs. Two other episodes raised the same worry without a settled account: the collapse of Tenexium, whose cause is reported only by one partly paywalled newsletter, and the heavy selling by the Covenant subnets' owner wallets on the day Covenant left, whose controllers are not public. The responses were a smaller share of new TAO for subnets that withhold miners' pay (Chapter 14), the switch-offs, and conviction ownership.
- **Changes to how new TAO is shared create losers.** The TaoFlow change was followed by a public argument; the others changed the same balance of winners and losers.
- **The one large theft came from stolen keys, not from a flaw in the chain's code.** In August 2025, GitLab reported another campaign of look-alike software packages aimed at Bittensor users.[^gitlab]

### Towards decentralisation

According to Crypto Briefing, Const published a plan in June 2026 to fully decentralise Bittensor within about eighteen months: more competition among validators, two-way liquidity pools, conviction-weighted voting, and changes to how new TAO is shared. The plan's own text could not be found. Separately, the official documentation says that block production will open to stakers "within roughly the next year". In November 2026 none of this was live.[^cryptobriefing][^docs-chain]

### In practice

For anyone choosing a subnet to stake in, work for or build on, these episodes suggest three checks, all visible on Taostats: whether the administrators have ever switched off the subnet's TAO; whether its owner withholds miners' pay; and how much of the subnet's token the owner's wallets hold, and whether they have been selling.

### A misconception to avoid

*"Bittensor's rules are fixed, like Bitcoin's."* They are not. Bittensor's rules are upgraded frequently, by a small group, and important mechanisms have changed several times within a year.

### Summary

- Bittensor's rules are written in the chain's software and change through numbered upgrades (version 490 live on 16 November 2026) or, for adjustable settings, decisions by the administrators.
- Upgrades are prepared by the core developers and, in November 2026, required approval from a small group of key holders (the triumvirate).
- The administrators hold a few network-wide switches, including one that can stop a subnet's new TAO. Their key is called "root" in the software but is not the staking subnet of Chapter 9.
- Core rules change often; always check the current version. The biggest changes since 2023: open subnet registration (2023), subnet tokens (2025), the halving (2025), Root Reborn, conviction and the owner-set split (2026).
- Bittensor's crises, from the 2024 key theft to Covenant's exit and the mass switch-offs of 2026, mostly turned on who holds power over the rules and the money.
- A plan to decentralise within about eighteen months was published in 2026 and was not yet live in November 2026.

### What comes next

Part III introduced everyone in Bittensor's economy. Part IV follows the money between them: how TAO is created, how each subnet's token and market work, how the network decides each subnet's share of new TAO, how each subnet splits its own tokens, and how the whole flow looks for WeatherNet, in numbers.

[^runtime]: Taostats runtime history (software versions and their dates); Taostats documentation, "How emission works"; subtensor version 490, `coinbase/subnet_emissions.rs`.

[^bt-releases]: Bittensor release notes index (versions 493, chain 20 November 2026; 494, chain 23 November; 498, chain 3 December; 502, chain 10 December), read 11 December 2026. https://www.bittensor.com/releases

[^release-489]: Subtensor release notes, version 489, 10 November 2026 (two-of-two deployment approval). https://github.com/RaoFoundation/subtensor/releases

[^ts-switch]: Taostats event index, root's per-subnet TAO switch (284 `SubnetEmissionEnabledSet` events, 7 June to 16 November 2026), and chain storage read 16 November 2026.

[^ts-runtime-hist]: Taostats, chain runtime-version history (`/v1/network/runtime-version/history`): 192 software versions from block 0 (20 March 2023) to block 9,695,241, read 11 December 2026. https://taostats.io

[^whitepaper]: Yuma Rao et al., "BitTensor: A Peer-to-Peer Intelligence Market", arXiv 2003.03917, first version 9 March 2020; arXiv lists Yuma Rao, Jacob Steeves, Ala Shaabana, Daniel Attevelt and Matthew McAteer. https://arxiv.org/abs/2003.03917 ; current copy https://www.bittensor.com/whitepaper

[^early-nets]: Secondary sources only; no first-hand record from the Opentensor Foundation was found. AI Wiki, "Bittensor", https://aiwiki.ai/wiki/bittensor (read 11 December 2026).

[^revolution]: Date: Taostats runtime history (version 133, block 1,404,224, 2 October 2023). Contents: a third-party repost of the Discord announcement (DePIN Hub), https://9o1hbtdj3x.depinhub.io/news/bittensor-upgrade-to-revolution-major-changes-and-new-features-1999 ; the original announcement was not found.

[^rel-111]: Subtensor release v1.1.0 (pre-release, 29 May 2024): commit-reveal "to mitigate the effects of weight copying"; live on the chain 11 June 2024 (version 151). https://github.com/RaoFoundation/subtensor/releases/tag/v1.1.0-pre-release

[^rel-dtao]: Subtensor release v2.0.0 ("DTAO"), live 13 February 2025 at block 4,920,350. https://github.com/RaoFoundation/subtensor/releases/tag/v2.0.0 ; Bittensor documentation, "Emissions" (https://www.bittensor.com/docs/concepts/emissions).

[^x-20250207]: Const on X, 7 February 2025. https://x.com/const_reborn/status/1887993127979344126

[^rel-320]: Subtensor release v3.2.8-320, live 25 September 2025 ("SubnetLimit is being introduced starting at 128"; "Subnet Mechanisms"). https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.8-320

[^rel-334]: Subtensor releases v3.2.10-334 (flow emissions, root claims; live 4 November 2025) and v3.2.11-338 (live 5 November 2025). https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.10-334 ; https://github.com/RaoFoundation/subtensor/releases/tag/v3.2.11-338

[^ts-halving]: Taostats tokenomics data, emission per block around the first halving: 1 TAO at block 7,103,974, 0.5 TAO from block 7,103,975 (15 December 2025, 13:31 UTC), when total issuance passed 10.5 million; read 11 December 2026.

[^rel-421]: Subtensor release v3.4.6-421, live 23 June 2026 ("Price-based emissions with miner-burn scaling"). https://github.com/RaoFoundation/subtensor/releases/tag/v3.4.6-421

[^bt-v440]: Bittensor release notes, version 440 (live 27 July 2026). https://www.bittensor.com/releases/v440-upgrade

[^bt-v441]: Bittensor release notes, version 441, "Root Reborn" (live 3 August 2026, block 8,765,683). https://www.bittensor.com/releases/v441-upgrade ; https://github.com/RaoFoundation/subtensor/releases/tag/v441

[^bt-v446]: Bittensor release notes, version 446 (live 14 August 2026) and "Conviction normalization". https://www.bittensor.com/releases/v446-upgrade ; https://www.bittensor.com/releases/conviction-normalization

[^bt-null]: Bittensor release notes, "Null consensus" (version 475, live 7 October 2026). https://www.bittensor.com/releases/null-consensus

[^bt-etao]: Bittensor release notes, "eTAO" (version 481, live 19 October 2026). https://www.bittensor.com/releases/etao

[^bt-gamma]: Bittensor release notes, version 487 (gamma; deployed switched off on 5 November 2026); switched on by root on 9 November 2026 at block 9,471,027 (Taostats event index). https://www.bittensor.com/releases/v487-upgrade

[^docs-validating]: Bittensor documentation, "Validating" guide (https://www.bittensor.com/docs/guides/validating); Learn Bittensor, "Weight copying in Bittensor" (https://guides.learnbittensor.org/learn/weight-copying-in-bittensor).

[^ts-limit]: Chain storage `SubtensorModule.SubnetLimit` = 160, read through the Taostats RPC on 11 December 2026; Taostats subnet registrations (`/v1/subnets/registrations`), read 11 December 2026: subnets 129 to 136 registered from 26 November to 9 December 2026.

[^turmoils]: Study of Bittensor's conflicts and crises made during the research for this book, 11 December 2026: own research files, Const's posts on X, press reports, and chain records read through Taostats. Rules: two independent sources per episode; accusations quoted with speaker, place and date; no claims about motives. Not published.

[^block-2024b]: The Block, report on the July 2024 exploit (citing ZachXBT: about 32,000 TAO taken; the package `bittensor` 6.12.2 on PyPI, 22 to 29 May 2024), 4 July 2024. https://www.theblock.co/post/303547/bittensor-exploit

[^ts-turmoil]: Taostats chain records read 11 December 2026: events (`/v1/events`: balance transfers in July 2024; block times around block 5,611,658 on 20 May 2025; the administrators' subnet emission switch, 287 uses from 7 June to 6 December 2026, including 59 switch-offs between 15:05 and 16:23 UTC on 22 June 2026 and a general switch-on on 9 September 2026), subnet ownership history (`/v1/subnets/owners`: subnets 3, 39 and 81 on 9 April and 14 August 2026; subnet 67 on 3 January 2026), stake events (`/v1/subnets/stake-events`: 47,409 TAO of sales by the owner wallets of subnets 3, 39 and 81 on 9 April 2026) and pool histories (`/v1/subnets/pools/history`).

[^x-20251204b]: Const on X, 4 December 2025 (reply to eleven objections to TaoFlow). https://x.com/const_reborn/status/1996627976813678853

[^subnetedge]: SubnetEdge newsletter on the Tenex (subnet 67) collapse, 2 January 2026 (partly paywalled). https://subnetedge.substack.com/p/exploit

[^block-covenant]: The Block, "Covenant AI exits Bittensor", 9 April 2026, https://www.theblock.co/news/ecosystems/2026-04-09-covenant-ai-exits-bittensor-tao-396959; and Steeves' denial, https://theblock.co/post/397028/bittensor-co-founder-denies-suspending-subnet-emissions-after-covenant-ai-exit

[^hackernoon]: HackerNoon, "Bittensor Cleans House: Inactive Subnets To No Longer Get Weekly Emissions Says Const", 8 July 2026. https://hackernoon.com/bittensor-cleans-house-inactive-subnets-to-no-longer-get-weekly-emissions-says-const

[^x-20260814]: Const on X, 14 August 2026 ("Subnet 3 ... got retaken by holders through vote"). https://x.com/const_reborn/status/2088349997645312205

[^x-20240703]: Const on X, 3 July 2024. https://x.com/const_reborn/status/1808602219551600658

[^x-20240922]: Const on X, 22 September 2024, replying to Matt Maximo. https://x.com/const_reborn/status/1837985092301422799

[^x-20251104]: Const on X, 4 November 2025 ("Taoflow is live on the Bittensor mainnet"). https://x.com/const_reborn/status/1985840412653678605

[^robin]: Criticism of TaoFlow on X, for example Robin_T100, 5 December 2025 ("Some big account here with Zero $TAO emissions. This TAOFlow is a bit rough"). https://x.com/Robin_T100/status/1996919123776098742

[^x-20260120]: Const on X, 20 January 2026. https://x.com/const_reborn/status/2013424282970263854

[^decrypt-covenant]: Decrypt, "BitTensor AI Token Plunges as Top Builder Departs Over Decentralization Doubts", 10 April 2026. https://decrypt.co/363926

[^x-20260410]: Const on X, 10 April 2026. https://x.com/const_reborn/status/2042508660723581079

[^ourcryptotalk]: Our Crypto Talk, "Bittensor Subnet Emissions Halted for 57 Subnets", 23 June 2026 (quotes Const's Discord message). https://ourcryptotalk.com/news/bittensor-subnet-emissions-halted-57-subnets

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^x-20260410b]: Const on X, 10 April 2026 (lock-based subnet ownership). https://x.com/const_reborn/status/2042427496751063191

[^gitlab]: GitLab, "GitLab uncovers Bittensor theft campaign via PyPI", 6 August 2025. https://about.gitlab.com/blog/gitlab-uncovers-bittensor-theft-campaign-via-pypi

[^cryptobriefing]: Crypto Briefing, report on Bittensor's 18-month decentralisation roadmap, 22 June 2026. https://cryptobriefing.com/bittensor-decentralization-roadmap-18-months/

[^docs-chain]: Bittensor documentation, "Chain consensus" (https://www.bittensor.com/docs/concepts/chain-consensus) (Proof of Authority today; Proof of Stake planned "within roughly the next year").
