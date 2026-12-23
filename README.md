# May the Best Mind Win

**Bittensor, and the race to build AI in the open.** A free, open book that explains Bittensor from zero, to readers who know nothing about it and nothing about crypto. Anyone can correct it, and a weekly check against Bittensor's chain flags what has changed.

**[Read it online](https://taogalaxy-open.github.io/bittensor-a-to-z/)** · [Download the PDF](https://github.com/taogalaxy-open/bittensor-a-to-z/releases/latest/download/May-the-Best-Mind-Win-Edition-1.pdf) · **[Contribute](CONTRIBUTING.md)**

> **Status: Edition 1, December 2026, kept up to date every week.** We are looking for people who know a part of Bittensor well to read the chapter about it and correct it. Everyone whose change is accepted can be named in the book.

## Why this book exists

Bittensor pays strangers all over the world to compete at useful work. It is one of the more interesting experiments in AI and crypto, and it is hard to learn: the rules change often, and almost everyone who explains it has something to gain.

This book starts from nothing, gives a numbered source for every fact, and covers the crises and the criticism as openly as the promise. It doesn't tell you what to buy.

## Why it is updated continuously

Bittensor changes every few weeks. Between 16 November and 18 December 2026, its software went from version 490 to version 600, and those upgrades changed how transaction fees work, how a wallet's main key is replaced and what traders can do with subnet tokens. The first outside corrections to this book ([#13 to #16](https://github.com/taogalaxy-open/bittensor-a-to-z/pulls?q=is%3Apr+is%3Aclosed+author%3ARapiiidooo)) were mostly about rules that had changed since it was written.

A static book about Bittensor would be partly wrong within months. This one is meant to be updated continuously, like the protocol it describes, and its repository is built for that.

## How it stays up to date

The full process is a page of the book: [How this book is kept up to date](https://taogalaxy-open.github.io/bittensor-a-to-z/kept-up-to-date/) ([source](docs/kept-up-to-date.md)). Anyone can propose a better one with the form [Improve how the book is kept up to date](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=process.yml).

The book follows three sources. The chain decides what is true; the code and the announcements say where to look.

| Source | What it tells us | How it is followed |
|---|---|---|
| **Bittensor's chain** | What is true today: fees, limits, switches, timings, how many subnets exist | The rules and figures the book states about the network are listed in [`facts/checks.yml`](facts/checks.yml), with the sentences that state them, and read from a public node of the chain every Monday. The weekly review lists each rule that no longer holds and each figure that moved, with its sentences. Each page shows when its rules were last checked, and Appendix B shows the chain's value beside each figure. |
| **The chain's code**, [RaoFoundation/subtensor](https://github.com/RaoFoundation/subtensor), formerly opentensor/subtensor, on GitHub | What has changed, or is about to, and exactly how | Each new release is compared with the one before, and the names it touches are matched to the source notes, and so to the pages, that cite them. Each new version of the chain's software is also compared with the last: its stored items and their defaults, its constants and the names of its calls. A change in logic shows only in the code. |
| **Announcements on X**, from [@opentensor](https://x.com/opentensor) (the Opentensor Foundation's account) and [@const_reborn](https://x.com/const_reborn) (Jacob Steeves, known as Const) | What is planned and why, and how the community reads it | Read through [Desearch](https://desearch.ai) (Subnet 22), and the articles they hold through [FxTwitter](https://github.com/FxEmbed/FxEmbed). An announcement alone never changes a fact in the book: the chain or the code must confirm it, and X is cited only for who said what. |

The principles behind it:

- **Every fact has a date and a source.** A rule that holds today (a fee, a limit) is written without a date and checked every Monday. A figure that moves by itself carries the month it was read ("In December 2026 there were 142 subnets") and is rewritten when the chain shows a new one. [Appendix B](docs/appendix-b-key-numbers-with-dates.md) collects the key numbers with their dates.
- **The chain is the ground truth.** When the documentation, an announcement and the chain disagree, the book follows the chain and the code, and says so.
- **Subnets and trends are dated examples.** The chapters on revenue (18) and on today's subnets (24 to 26) use real subnets, each with its date, to show how subnets earn, succeed and fail. No script can check them. The mechanisms they illustrate change more slowly than the examples, and refreshing an example is one of the most useful contributions.
- **Anyone can do what we do.** Each step can be run by anyone, with the AI model and the keys of their choice. The chain check needs no key at all.
- **The site and the PDF always have the same text.** The PDF is rebuilt from the same text with every change, and its second page says the day that copy was made.

Every Monday, the chain is read and an issue labelled [weekly-review](https://github.com/taogalaxy-open/bittensor-a-to-z/issues?q=label%3Aweekly-review) brings everything together: the rules that no longer hold and the figures that moved, with their sentences; what changed in the code and on X during the week, with the pages it may affect; and the figures whose notes say they were read longest ago. The same morning, an agent run by the maintainers (Claude, by Anthropic) works from it, following [the weekly run in `AGENTS.md`](AGENTS.md#the-weekly-run), and opens a draft pull request, which Allan reviews like any other. Anyone can work from the review too, or produce it with their own AI and keys. Confirmed changes are listed in [Appendix H, What changed in Bittensor](docs/appendix-h-what-changed-in-bittensor.md).

## How you can help keep it current

| Role | What you do | Where to start |
|---|---|---|
| **Fixer** | Correct a sentence that no longer matches the chain, with a source | *On the chain* in the [weekly review](https://github.com/taogalaxy-open/bittensor-a-to-z/issues?q=label%3Aweekly-review) |
| **Watcher** | Spot a change first, such as a new release, a vote or an announcement, and say which pages it affects | The [weekly review](https://github.com/taogalaxy-open/bittensor-a-to-z/issues?q=label%3Aweekly-review), or [Report a problem](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=problem.yml) |
| **Refresher** | Bring a dated figure or subnet example up to date, with a new source | "Due for a refresh" in the weekly review, and [Appendix B](docs/appendix-b-key-numbers-with-dates.md) |
| **Fact checker** | Check one chapter against its sources, by hand or with your AI agent | [`AGENTS.md`](AGENTS.md) and its `check-facts` guide |
| **Expert reader** | If you build, mine, validate or invest on Bittensor, read the chapter about your part and correct it | **Edit this page**, at the bottom of each page |
| **Check writer** | Turn a rule or figure the book states into a check against the chain | [`facts/checks.yml`](facts/checks.yml) and [Keeping the book current](https://taogalaxy-open.github.io/bittensor-a-to-z/contribute/#keeping-the-book-current) |
| **Process improver** | Propose a better way to keep the book accurate | [Improve how the book is kept up to date](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=process.yml) |

Allan, who started the book, reads every pull request and decides what goes in.

## It is open

Bittensor is too large, and changes too fast, for one team to describe it alone. Anyone can correct or improve this book, through the same process as its founders: a pull request.

1. Click **Edit this page** at the bottom of any page of [the book](https://taogalaxy-open.github.io/bittensor-a-to-z/).
2. Make your change, with its source.
3. Send it. Automatic checks run, and a person answers.

No replacement text? [Report a problem](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=problem.yml). Something bigger, or a translation? [Propose it](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=proposal.yml). The rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Use it with your AI agent

People and AI agents wrote this book together, and yours is welcome to read it and improve it.

- **Ask about Bittensor:** give your agent [`llms.txt`](https://taogalaxy-open.github.io/bittensor-a-to-z/llms.txt), the map of the book.
- **Build on Bittensor:** install the book as a skill. In Claude Code: `/plugin install bittensor-book --marketplace taogalaxy-open/bittensor-a-to-z`
- **Improve the book:** fork this repository, open it with your agent, and ask it to check the facts of one chapter. It finds its instructions in [`AGENTS.md`](AGENTS.md). If it finds a real mistake, you're in the book.

[Use this book with your AI](https://taogalaxy-open.github.io/bittensor-a-to-z/use-with-ai/) explains each of these.

## Contents

**Before you start**

- [Preface](docs/preface.md)
- [Who this book is for](docs/who-this-book-is-for.md)
- [About this book](docs/about.md)
- [Contribute to this book](docs/contribute.md)
- [Use this book with your AI](docs/use-with-ai.md)

**Part I. The big idea**

- [Chapter 1. Why Bittensor exists](docs/chapter-01-why-bittensor-exists.md)
- [Chapter 2. The idea in one picture](docs/chapter-02-the-idea-in-one-picture.md)
- [Chapter 3. A day in the life of one subnet](docs/chapter-03-a-day-in-the-life-of-one-subnet.md)

**Part II. The crypto you need**

- [Chapter 4. Blockchains, tokens, wallets and keys in fifteen minutes](docs/chapter-04-blockchains-tokens-wallets-and-keys-in-fifteen-minutes.md)

**Part III. The participants**

- [Chapter 5. Miners](docs/chapter-05-miners.md)
- [Chapter 6. Validators](docs/chapter-06-validators.md)
- [Chapter 7. Stakers](docs/chapter-07-stakers.md)
- [Chapter 8. Subnet owners](docs/chapter-08-subnet-owners.md)
- [Chapter 9. Root](docs/chapter-09-root.md)
- [Chapter 10. Customers](docs/chapter-10-customers.md)
- [Chapter 11. Who sets the rules](docs/chapter-11-who-sets-the-rules.md)

**Part IV. The money**

- [Chapter 12. Where TAO comes from](docs/chapter-12-where-tao-comes-from.md)
- [Chapter 13. Subnet tokens, pools and prices](docs/chapter-13-subnet-tokens-pools-and-prices.md)
- [Chapter 14. How the network shares out new TAO](docs/chapter-14-how-the-network-shares-out-new-tao.md)
- [Chapter 15. How a subnet splits its own tokens](docs/chapter-15-how-a-subnet-splits-its-own-tokens.md)
- [Chapter 16. What staking earns](docs/chapter-16-what-staking-earns.md)
- [Chapter 17. Following the money: WeatherNet in numbers](docs/chapter-17-following-the-money-weathernet-in-numbers.md)
- [Chapter 18. Real revenue and newly created tokens](docs/chapter-18-real-revenue-and-newly-created-tokens.md)

**Part V. Inside a subnet**

- [Chapter 19. The life of a subnet](docs/chapter-19-the-life-of-a-subnet.md)
- [Chapter 20. Slots](docs/chapter-20-slots.md)
- [Chapter 21. Yuma Consensus, step by step](docs/chapter-21-yuma-consensus-step-by-step.md)
- [Chapter 22. The owner's toolbox](docs/chapter-22-the-owners-toolbox.md)

**Part VI. From theory to reality**

- [Chapter 23. How Bittensor got here: rule changes and crises](docs/chapter-23-how-bittensor-got-here-rule-changes-and-crises.md)
- [Chapter 24. A map of today's subnets](docs/chapter-24-a-map-of-todays-subnets.md)
- [Chapter 25. What successful subnets have in common](docs/chapter-25-what-successful-subnets-have-in-common.md)
- [Chapter 26. Why subnets fail](docs/chapter-26-why-subnets-fail.md)

**Part VII. Building on Bittensor**

- [Chapter 27. Designing an incentive mechanism](docs/chapter-27-designing-an-incentive-mechanism.md)
- [Chapter 28. Launching a subnet](docs/chapter-28-launching-a-subnet.md)
- [Chapter 29. How experienced people judge a subnet](docs/chapter-29-how-experienced-people-judge-a-subnet.md)

**Conclusion**

- [Chapter 30. Where Bittensor is heading](docs/chapter-30-where-bittensor-is-heading.md)
- [Chapter 31. What Bittensor still has to prove](docs/chapter-31-what-bittensor-still-has-to-prove.md)

**Appendices**

- [Appendix A. Glossary](docs/appendix-a-glossary.md)
- [Appendix B. Key numbers, with dates](docs/appendix-b-key-numbers-with-dates.md)
- [Appendix C. Common misconceptions](docs/appendix-c-common-misconceptions.md)
- [Appendix D. How to check facts yourself](docs/appendix-d-how-to-check-facts-yourself.md)
- [Appendix E. Sources](docs/appendix-e-sources.md)
- [Appendix F. Key resources for newcomers](docs/appendix-f-key-resources-for-newcomers.md)
- [Appendix G. How this book was made](docs/appendix-g-how-this-book-was-made.md)
- [Appendix H. What changed in Bittensor](docs/appendix-h-what-changed-in-bittensor.md)
- [Contributors](docs/contributors.md)

## Who made it

Allan started it, directing AI agents that researched and drafted the first edition ([how](docs/appendix-g-how-this-book-was-made.md)). Adrien and Pierre-Louis reviewed it. It is published by [taogalaxy](https://taogalaxy.com), which builds software for investors in Bittensor subnet tokens and whose founders plan to launch a subnet. [Contributors](docs/contributors.md) names everyone who improved it.

## Licence

The book (text, cover and PDF) is © 2026 taogalaxy and contributors, under [CC BY 4.0](LICENSE): share it, translate it and adapt it, with credit. Quotations from third parties remain the property of their authors. The code is under [MIT](LICENSE-CODE). The fonts are Geist and Geist Mono, and Source Serif 4 in the PDF, all under the SIL Open Font Licence (`docs/assets/fonts/LICENSE-Geist.txt`, `scripts/pdf/fonts/LICENSE-SourceSerif4.txt`), and part of DejaVu Sans Mono, under its own free licence (`docs/assets/fonts/LICENSE-DejaVu.txt`). taogalaxy's name and logo are not covered by these licences.

---

## For maintainers: what is in this repository

| Path | What it is |
|---|---|
| `docs/<slug>.md` | The pages of the book, one per chapter or appendix: this is the book's only master copy |
| `book/book.json` | The edition, the Parts and their introductions, and the order of the pages |
| `docs/index.md` | The landing page. Its `%%slots%%` are filled from `book/book.json` by `hooks.py` |
| `docs/assets/` | The cover, the share card, the book's mark (favicon), taogalaxy's symbol for the footer and the fonts; the PDF once built (not in git), and the first PDF, under the book's old title, kept for links already shared |
| `hooks.py` | Builds the menu, the landing page's contents and each page's description from `book/book.json`, names the cells of long tables so a phone shows them as cards, and shows the last check against the chain (the line under each title, Appendix B's column) |
| `overrides/main.html` | Page titles, share tags, the publisher bar, the part's name above each title, and the links under each page |
| `overrides/partials/header.html` | The theme's top bar, with the book's name on the left and no logo |
| `overrides/partials/copyright.html` | The foot of every page: "Published by", taogalaxy's symbol and name, then the licence line |
| `docs/stylesheets/book.css` | The look: taogalaxy.com's colours and fonts, reading width and size, diagrams |
| `scripts/check_text.py` | Checks the text: titles, source notes, page list. Runs first, on every pull request |
| `facts/checks.yml` | The rules and figures the book states about the network, each with its sentences: rules that must still hold, and figures with the value the book gives |
| `facts/watch.md` | The weekly run's memory from one Monday to the next: leads waiting for the chain, what it checked and left, gaps found in the book |
| `scripts/check_chain.py`, `scripts/chain.py` | Read those facts from a public node of the chain (no key) and check them: on every pull request, and every time the site is published (every Monday, and after every merge) |
| `scripts/runtimes.py` | Keeps a record of what each version of the chain's software offers, published at `facts/runtimes.json` on the site |
| `scripts/weekly_review.py`, `scripts/read_x.py`, `facts/x-accounts.txt` | Write the weekly review (`.github/workflows/weekly.yml`): the chain, the code's releases, the accounts' posts on X read through Desearch (their articles through FxTwitter), and the oldest figures |
| `scripts/build_pdf.py`, `scripts/pdf/` | Builds the PDF from the same pages as the site: its layout (`book.css`) and its typeface |
| `scripts/check_changes.py` | Lists, for the reviewer, each new site, command and change to a file that agents follow |
| `scripts/agent_files.py` | Writes `llms.txt`, `llms-full.txt` and each page as plain Markdown, beside the site |
| `AGENTS.md`, `.claude/skills/` | What an agent that wants to improve the book should know and do |
| `plugins/bittensor-book/`, `.claude-plugin/` | The skill that lets an agent use the book while building on Bittensor |
| `scripts/issued_tokens_value.py` | Recomputes the first figure of the preface |
| `scripts/book.py` | Reads the pages and `book/book.json` for the scripts above |
| `scripts/check_site.py` | Checks the built site; publishing stops if it fails |
| `tools/make_images.py` | Makes the share card, the book's mark, the footer's symbol and the arrow font (read from the landing page's repository) |

The text is edited here, in `docs/`, and nowhere else. Every pull request is
built and checked; merging one publishes it on the site. The site is also
rebuilt every Monday with a fresh check against the chain; the weekly review
reads the chain again itself. `main` accepts changes only through a pull
request, and Allan decides what goes in.

## Publishing a new edition

The PDF needs no step of its own: `publish.yml` rebuilds it from the same
text every time it publishes the site, and it is not kept in git. When it
publishes `main` and the newest change has no release yet, it attaches that
copy to one (tagged `pdf-` and the commit), and the site's "Download the PDF"
buttons lead to the latest release, so GitHub counts every download. The
total so far:

```
gh api --paginate repos/taogalaxy-open/bittensor-a-to-z/releases --jq '.[].assets[].download_count' | awk '{n += $1} END {print n + 0}'
```

It counts downloads, not people: a second download, a bot or a browser
opening the PDF each count once. The copy the site still serves at
`assets/`, for links shared before the releases, is not counted.

A new edition changes its label and its cover:

1. Set the edition and the date of the facts in `book/book.json`, and the
   edition words in `mkdocs.yml` (`copyright`, `site_description`) and
   `overrides/main.html` (titles, `bookEdition`, `datePublished`).
2. Run `python3 scripts/build_pdf.py --cover`, then
   `python3 tools/make_images.py`, to redraw the cover and the share card.
   For a PDF under a new name, change `extra.pdf` in `mkdocs.yml` and
   `.gitignore`, and add the last copy under the old name to `docs/assets/`
   (`git add -f`), so links people already shared keep working. Links to
   the latest release name the file too: a new name breaks those already
   shared, and needs the Download link at the top of this README changed.
3. Open a pull request with the result.

## Building locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/check_text.py
.venv/bin/mkdocs build --strict && .venv/bin/python scripts/check_site.py
.venv/bin/python scripts/build_pdf.py   # optional: the PDF, with Chrome and poppler-utils; build the site again to serve it
.venv/bin/python scripts/check_chain.py --status facts/status.json   # the site then shows the results
.venv/bin/mkdocs serve    # http://127.0.0.1:8000
```

## Hosting

GitHub Pages serves the site from this repository, at
`https://taogalaxy-open.github.io/bittensor-a-to-z/`, the address set as `site_url`
in `mkdocs.yml`. To move it to `book.taogalaxy.com`: add a CNAME record
`book` → `taogalaxy-open.github.io` in the taogalaxy.com DNS zone, set the custom
domain in the repository's Pages settings, and change `site_url`. GitHub then
redirects the old addresses to the new one.
The site sets no cookies, has no analytics and loads nothing from other
websites. It collects no personal data.
