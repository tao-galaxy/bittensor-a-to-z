---
title: "Contribute to this book"
---

**This book is open.** Anyone can correct it or improve it: a miner, a student, a subnet owner, or someone who started reading yesterday. You don't need an invitation. The text is public at [github.com/taogalaxy-open/bittensor-a-to-z](https://github.com/taogalaxy-open/bittensor-a-to-z), and everyone goes through the same process, including the people who started it.

Bittensor is too large, and changes too fast, for one team to describe it alone. The people who know a part of it best are the ones who work in it every day.

### What helps most

- A fact that is wrong, or that was right and has changed since.
- A passage that is unclear. If you had to read it twice, so will others.
- Something important that is missing.
- A better source for something the book already says.
- A typo. Small fixes are a good first contribution.

Three things don't fit: promoting a subnet, a token or a product; price predictions or investment advice; and claims without a source.

### How to propose a change

There are two ways: by hand, below, or with your own AI agent, which [Use this book with your AI](use-with-ai.md) explains. They lead to the same pull request and the same rules.

You need a web browser and a free GitHub account. There is nothing to install.

1. Open the page on the book's website and click **Edit this page**, at the bottom.
2. The first time, GitHub asks to make your own copy of the book. Click **Fork this repository**. Your changes happen in that copy.
3. Change the text. If you add or change a fact, add its source (see below).
4. Click **Commit changes**, then **Propose changes**, then **Create pull request**. A *pull request* is a proposed change that everyone can read and discuss.
5. Fill in the short form: what you changed, why, the source, and the AI you used, if any.

Automatic checks then look for broken notes and links, and someone from the team reads your proposal. Keep each pull request to one subject, so it can be accepted quickly.

**Something bigger?** For a new chapter or a reorganisation, [open an issue](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new/choose) first, so you don't write something that can't be used.

**No replacement text?** Click **Report a problem** at the bottom of the page. Pointing at a problem is a contribution too.

### How to write a source

Put a label in the text where the fact is, and the source at the end of the page with the same label:

```text
Most subnets have 256 slots.[^slots-jan]

[^slots-jan]: Taostats, subnet data, read 12 January 2027.
```

A good source lets a stranger check the fact: the chain itself, Bittensor's code or documentation, a statement by the person concerned, or a published article. Give a link when there is one, and the date you read it.

### Facts checked against the chain

Some facts in this book are rules that hold today: a block every 12 seconds, a validator's take between 0 and 18%, how shorts are funded. Bittensor's software is upgraded several times a month, and an upgrade can change them. Each of these rules is listed in `facts/checks.yml`, with the sentences known to state it, and is read from the chain every day. Under a page's title, a line says when its rules were last checked and whether they still hold. Appendix B shows the chain's value beside the book's. When a rule stops holding, an issue opens by itself, labelled *out-of-date*, and anyone can fix it.

To run the check yourself, with Python installed (it reads a public node of the chain and needs no key and no account):

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/check_chain.py
```

Every Monday, an issue labelled *weekly-review* lists what changed during the week: new versions of the chain's software, new releases of its code (github.com/RaoFoundation/subtensor) with the pages that cite what they touch, announcements on X from the Opentensor Foundation and Const, read through Desearch, and the figures whose notes say they were read longest ago. Pick one item, check it against the chain or the code, and correct the page. A confirmed change goes into [Appendix H](appendix-h-what-changed-in-bittensor.md).

If you change a sentence that `facts/checks.yml` names, the check tells you, so that the sentence and its check change together. If you write a new rule that holds today, add a check for it. A figure with a date ("142 subnets on 21 December 2026") stays true, and needs none.

### The rules

1. **Every fact has a source and a date.** Bittensor's rules change often, so nobody can tell whether an undated fact still holds.
2. **Plain words.** The reader knows nothing about Bittensor or crypto. Explain a new term the first time it appears.
3. **Say where you stand.** If the passage is about your own subnet, your company or your investment, say so in the pull request. It doesn't rule you out: you may be the best person to write it.
4. **AI is welcome, and you are responsible.** This book was written with AI, and we are proud of it. Say which one you used. Check the result yourself before you send it: open the source, and find the fact in it.
5. **When good sources disagree, the book gives both.**
6. **Your contribution is under the book's licence,** CC BY 4.0. You keep the rights to your own words. Anyone may reuse them, with credit.

### Who decides

Allan, who started this book, reads every pull request and decides what goes in. His own changes are proposed the same way, in public, so anyone can read and question them. Chapter 23 tells the story of conflicts and names people, so a change there needs especially strong sources.

He aims to give a first answer within two days. When he refuses a change, he says why in the pull request, where everyone can read it. The preface is his own signed text, so only he changes it.

### What you get

Your name in [Contributors](contributors.md), in the book itself, if you want it there. Being listed means you improved the book. It doesn't mean you agree with all of it.
