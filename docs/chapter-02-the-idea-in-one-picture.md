---
title: "Chapter 2. The idea in one picture"
slug: "chapter-02-the-idea-in-one-picture"
order: 3
part: "Part I. The big idea"
prev: "chapter-01-why-bittensor-exists"
next: "chapter-03-a-day-in-the-life-of-one-subnet"
words: 1364
notes: 3
---

**What you will learn:** the five words you need for the rest of Part I (subnet, miner, validator, owner and token), and how they fit together.

### The competitions: subnets

The work is organised into separate competitions called **subnets**. Each subnet is about one kind of task. One might pay for weather forecasts, another for renting out computers, another for writing code. In November 2026 there were 128 subnets, each with a number, from 1 to 128.[^ts-subnets] Each subnet has its own rules, written by whoever created it.

### The three roles inside a subnet

Inside every subnet, three kinds of participant play three different roles.

| Role | What they do | What they want |
|---|---|---|
| **Miner** | Does the work: produces the forecasts, rents out the computer, writes the code | To be paid for good work |
| **Validator** | Tests the miners' work and scores each miner | To be paid for honest, accurate scoring |
| **Owner** | Created the subnet and wrote its rules: what the task is and how it is scored | A competition that attracts good miners and that people value |

The names can mislead. A Bittensor *miner* is paid for work, like a Bitcoin miner, but the work is different: a Bitcoin miner spends electricity solving puzzles whose only use is to keep Bitcoin's shared record secure (Chapter 4), while a Bittensor miner does whatever useful job its subnet asks for. And a *validator* is not a passive checker: it is an active examiner that sends tasks, collects answers and decides scores.

### Competition at every level

Competition does not stop at the miners. Miners compete inside each subnet for the miners' share of its pay. Validators compete too: they are paid for having given high scores to the miners who turned out to earn, so those who score accurately earn more than those who score carelessly (Chapter 21). And subnets compete with each other for a share of the prize money the network creates, which goes mostly to the subnets people value most (Chapter 14).

### Who pays them?

This raises the questions every labour market has to answer: who pays the participants, how often, and who decides what their work is worth? In Bittensor there is no employer and no client in the middle. The answer has two parts: a currency that the network creates itself, and a public rule for sharing it out.

### The token: TAO

Bittensor has its own currency, called **TAO**. Like dollars or euros, TAO can be bought, sold and sent from one person to another. Unlike dollars, nobody prints it at will: new TAO is created automatically, at a fixed pace written into the network's rules, and there will never be more than 21 million.[^code-coinbase]

New TAO appears every 12 seconds. In November 2026, each of those 12-second steps created half a TAO, which adds up to 3,600 new TAO every day.[^ts-net] That pace is cut in half at set milestones, as Bitcoin's is, so the supply grows more and more slowly over time. Chapter 12 explains this in detail.

These newly created TAO are the prize money of the whole system. They do not go straight into anyone's pocket, though: they reach the participants in two steps.

### Shared in two steps

**First, the new TAO is shared between the subnets.** Each subnet has its own token, which people can buy and sell for TAO in that subnet's own market. The price of a subnet's token goes up when people want to own a piece of that particular competition and down when they do not, and that price is how the network "sees" which subnets people value: this is what the book means when it says the market values a subnet. Subnets whose tokens are priced higher receive a larger share of the new TAO. That TAO is not handed to anyone; it is added to the subnet's market, where it supports the token's price. How the network decides each subnet's share is one of the most important questions in this book, and Part IV explains it, under the name *dynamic TAO*, from scratch.

**Second, inside each subnet, participants are paid in the subnet's own token.** Every subnet creates new units of its token and splits them between its miners, validators and owner according to the scores. A participant who wants TAO sells those tokens in the subnet's market. So a miner's pay is the number of subnet tokens earned times the price of each: 100 tokens earned in a day, at 0.01 TAO each, are worth 1 TAO. Chapter 3 follows this on an example.

### The picture

Put together, the whole system looks like this:

```text
   New TAO, created every 12 seconds
                 │
                 ▼
   Shared between the subnets, according to the price of each subnet's token
                 │
       ┌─────────┼─────────┐
       ▼         ▼         ▼
   Subnet 1   Subnet 2  ...  Subnet 128      each one a separate competition
       │
       ├─ Its share of new TAO goes into its token's market
       ├─ Validators test the miners' work and send scores to the network
       ├─ The network turns the scores into pay
       └─ Pay, in the subnet's own new tokens, goes to miners, validators, owner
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

- **Subnets** are separate competitions, each about one kind of task, 128 of them in November 2026.
- **Miners** do the work, **validators** score it, **owners** write the rules, and all of them compete: miners for pay, validators for accurate scoring, subnets for a share of new TAO.
- **TAO** is Bittensor's currency. New TAO is created every 12 seconds, with a hard cap of 21 million, and is used as prize money.
- Pay comes in two steps: new TAO is shared between subnets according to the price of each subnet's token and goes into that subnet's market; each subnet then pays its participants in its own token, so a participant's pay is the tokens earned times their price.
- The blockchain sees only the scores and turns them into pay with a public formula.
- The design rewards whoever does the work best, but it can be fooled by cheats, bad scoring and hype, which the rest of the book explains how Bittensor fights.

[^ts-subnets]: Taostats, subnet data (each subnet's settings, emission, token split, registration prices), read 16 November 2026, blocks about 9,520,200 to 9,520,750, with chain storage read the same day.

[^code-coinbase]: Subtensor (Bittensor's chain software), version 490, emission code: `coinbase/run_coinbase.rs`, `coinbase/subnet_emissions.rs`, `coinbase/block_emission.rs`. https://github.com/RaoFoundation/subtensor/tree/v490

[^ts-net]: Taostats, network statistics and parameters (supply, emission per block, staking totals, TAO price, network settings), read 16 November 2026, blocks 9,520,195 to 9,520,258. https://taostats.io
