---
title: "Chapter 2. The idea in one picture"
slug: "chapter-02-the-idea-in-one-picture"
order: 3
part: "Part I. The big idea"
prev: "chapter-01-why-bittensor-exists"
next: "chapter-03-a-day-in-the-life-of-one-subnet"
words: 1002
notes: 3
---

**What you will learn:** the five words you need for the rest of Part I (token, subnet, miner, validator, owner), and how they fit together.

### The token: TAO

Bittensor has its own currency, called **TAO**. Like dollars or euros, TAO can be bought, sold and sent from one person to another. Unlike dollars, nobody prints it at will: new TAO is created automatically, at a fixed pace written into the network's rules, and there will never be more than 21 million.[^code-coinbase]

New TAO appears every 12 seconds. In November 2026, each of those 12-second steps created half a TAO, which adds up to 3,600 new TAO every day.[^ts-net] That pace is cut in half at set milestones, as Bitcoin's is, so the supply grows more and more slowly over time. Chapter 12 explains this in detail.

These newly created TAO are the prize money of the whole system. They are what Bittensor uses to pay for work.

### The competitions: subnets

The work is organised into separate competitions called **subnets**. Each subnet is about one kind of task. One might pay for weather forecasts, another for renting out computers, another for writing code. In November 2026 there were 128 subnets, each with a number, from 1 to 128.[^ts-subnets]

Each subnet has its own rules, written by whoever created it, and its own share of the prize money. How the network decides each subnet's share is one of the most important questions in this book; for now, it is enough to know that subnets which the market values more receive more.

Each subnet also has its own token, alongside TAO. Its price goes up when people want to own a piece of that particular competition and down when they do not. That price is how the network "sees" which subnets people value. Part IV explains this mechanism, called *dynamic TAO*, from scratch.

### The three roles inside a subnet

Inside every subnet, three kinds of participant play three different roles.

| Role | What they do | What they want |
|---|---|---|
| **Miner** | Does the work: produces the forecasts, rents out the computer, writes the code | To be paid for good work |
| **Validator** | Tests the miners' work and scores each miner | To be paid for honest, accurate scoring |
| **Owner** | Created the subnet and wrote its rules: what the task is and how it is scored | A competition that attracts good miners and that people value |

The names can mislead. A Bittensor *miner* is paid for work, like a Bitcoin miner, but the work is different: a Bitcoin miner solves a useless puzzle to secure the network, while a Bittensor miner does whatever useful job its subnet asks for. And a *validator* is not a passive checker: it is an active examiner that sends tasks, collects answers and decides scores.

### The picture

Put together, the whole system looks like this:

```text
   New TAO, created every 12 seconds
                 │
                 ▼
   Shared between the subnets, according to how much the market values each one
                 │
       ┌─────────┼─────────┐
       ▼         ▼         ▼
   Subnet 1   Subnet 2  ...  Subnet 128      each one a separate competition
       │
       ├─ Validators test the miners' work and send scores to the network
       ├─ The network turns the scores into pay
       └─ Pay is split between miners, validators and the owner
```

The blockchain, the shared public record that keeps track of everyone's tokens (Part II explains it), plays a modest but essential role. It does not see the forecasts or the code. It sees only the scores that validators send it, and it uses a fixed public formula to turn those scores into pay. Everything else happens off the blockchain, between miners and validators.

### Why this design can work

The design has three properties that make it plausible.

- **Anyone can join.** No one needs permission to compete as a miner. If you can do the work better than the current participants, you will be paid more than them.
- **The rules are public.** The formula that turns scores into pay is the same for everyone and can be checked by anyone.
- **Effort follows value.** Because subnets that the market values more receive more prize money, competitions that produce something valued attract more miners, which should make their output better still.

### And why it can fail

Each of those properties has a weakness, which later parts examine.

- **Anyone can join, including cheats.** Open competitions attract people who game the scoring rule.
- **Validators can be wrong or dishonest.** If they score badly, the wrong miners get paid. Chapter 21 explains how the network limits the damage.
- **"Valued by the market" is not the same as "useful".** A subnet's token can rise on hype and fall for reasons unrelated to its work. Chapter 18 looks at how much real revenue the subnets earn compared with the tokens they receive.

### A misconception to avoid

*"The blockchain runs the AI."* It does not. The heavy work (training models, running forecasts, serving computers) happens on miners' own machines. The blockchain only records scores and balances and pays out according to its formula. This is why Bittensor can host very different kinds of work: the blockchain never needs to understand the work itself.

### Summary

- **TAO** is Bittensor's currency. New TAO is created every 12 seconds, with a hard cap of 21 million, and is used as prize money.
- **Subnets** are separate competitions, each about one kind of task, 128 of them in November 2026. Each has its own token, whose price reflects how much people value that subnet.
- **Miners** do the work, **validators** score it, **owners** write the rules.
- The blockchain sees only the scores and turns them into pay with a public formula.
- The design rewards whoever does the work best, but it can be fooled by cheats, bad scoring and hype, which the rest of the book explains how Bittensor fights.

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.
