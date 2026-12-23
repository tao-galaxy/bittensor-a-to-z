---
title: "How this book is kept up to date"
---

Bittensor keeps changing: its software is upgraded several times a month, subnets come and go, and settings change. This page explains how the book follows those changes, what you can rely on, and what the process does not cover.

### What the book says, and how each kind is kept current

| What the book says | Example | How it is written | How it is kept current |
|---|---|---|---|
| A figure about the network | how many subnets exist, how much TAO has been issued | With the month it was read | Compared with the chain every Monday, and rewritten when it changes |
| A rule that holds today | a new block every 12 seconds, a fee, a limit | Without a date | Checked against the chain every Monday, and rewritten when it stops holding |
| How something works | how scores become pay | With a source note to the code | Reviewed when a new release of the chain's software changes the code it cites |
| A market figure | a token's price, a subnet's revenue | With the day it was read | Not updated. It shows the scale of things on that day |
| History | what happened, who said what | With its date | Does not change |

A figure about the network looks like this:

> In December 2026 there were 142 subnets.

When the figure changes, the sentence gets the new figure and the new month. For the figures the weekly check reads (listed in `facts/checks.yml`), an older month means the chain still showed the same figure at the last Monday check.

### Every Monday

1. **The chain is read.** A script reads the figures and rules listed in the file `facts/checks.yml` from a public node of the chain, and compares each one with what the book says.
2. **A public review opens.** An issue labelled *weekly-review* lists what changed during the week:
    - figures that moved and rules that no longer hold, with the sentences that state them;
    - new releases of the chain's software, with the pages that cite what they change;
    - announcements on X from the Opentensor Foundation and Const.
3. **An AI agent prepares the changes.** The same morning, an AI agent (Claude, by Anthropic), run by taogalaxy, works through the review. It confirms each change on the chain or in the code before writing anything, because an announcement or a release note is a lead, not proof. It starts from what earlier runs left in `facts/watch.md`, its memory from one week to the next. It then:
    - rewrites each affected sentence with the new figure and month;
    - records changes to Bittensor's rules in [Appendix H](appendix-h-what-changed-in-bittensor.md);
    - notes in `facts/watch.md` the announcements not confirmed yet, what it checked and left, and the gaps it found;
    - proposes everything as one pull request.

    If nothing needs changing, it says so on the review.

4. **A person decides.** Allan reads the pull request. He either accepts it or explains in public why not. The next Monday's run starts from `facts/watch.md` as accepted. The agent never accepts its own changes.
5. **The book is republished.** A few minutes after a change is accepted, the website and the PDF are rebuilt from the same text. The first pages of the PDF give the day it was made.

A change on the chain reaches the book within a week, plus the time the review takes.

### Between Mondays

Anyone can correct the book at any time, through the same process, and a fix doesn't wait for Monday. See [Contribute to this book](contribute.md).

### What this process does not catch

- Only the figures and rules listed in `facts/checks.yml` are compared with the chain. Any other figure is checked only when someone notices it.
- Market figures are not refreshed.
- A change to how a mechanism works is caught only if a release changes code the book cites. A change elsewhere in the code can be missed.
- Chapter 24's map of the subnets describes each one as of the date it gives.
- On X, the words of every post are read, with the post each one quotes or reposts when Desearch returns it. So are the words of the articles they hold, through FxTwitter, a free service that shows posts on X, but not the images and posts an article embeds. An article by another account is cut after about 500 characters, and any article after about 10,000, or sooner if the review runs out of room; a cut article says so. Images, videos and Spaces are not read, nor an article FxTwitter does not return: the review only says that a post has one. In a week with more posts than one issue can hold (about 60,000 characters, with the rest of the review), the posts least likely to announce a change are listed by their link only, or only counted, and the review says how many.

If you find something the process missed, click **Report a problem** at the bottom of the page, or fix it yourself.

### Everything is public

| What | Where |
|---|---|
| Each week's review | [Issues labelled *weekly-review*](https://github.com/taogalaxy-open/bittensor-a-to-z/issues?q=label%3Aweekly-review) |
| The figures and rules checked against the chain | [`facts/checks.yml`](https://github.com/taogalaxy-open/bittensor-a-to-z/blob/main/facts/checks.yml) |
| The agent's instructions | [`AGENTS.md`](https://github.com/taogalaxy-open/bittensor-a-to-z/blob/main/AGENTS.md) |
| What the agent is waiting on, what it checked and left, and the gaps it found | [`facts/watch.md`](https://github.com/taogalaxy-open/bittensor-a-to-z/blob/main/facts/watch.md) |
| Every proposed change, and every decision | [Pull requests](https://github.com/taogalaxy-open/bittensor-a-to-z/pulls?q=is%3Apr) |
| Changes to Bittensor's rules | [Appendix H](appendix-h-what-changed-in-bittensor.md) |
| Every change ever made to the book | [The history of the text](https://github.com/taogalaxy-open/bittensor-a-to-z/commits/main) |

### Know a better way?

This process is new, and it can be improved. You may know a source we should read, a check we should add, or a step that could be simpler. If so, [open an issue with the form *Improve how the book is kept up to date*](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=process.yml). Say what you would change, why it would be better, and what it would cost to run. Allan answers in the issue, where everyone can read the answer. An idea that is accepted changes this page and is listed below.

### Changes to this process

- **December 2026:** first version. The chain is checked once a week, and every figure about the network carries the month it was read.
