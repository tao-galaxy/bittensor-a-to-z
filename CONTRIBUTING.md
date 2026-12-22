# Contributing

Anyone can improve this book, and everyone goes through the same process: a pull request. You don't need an invitation.

**The full guide is a page of the book: [Contribute to this book](https://taogalaxy-open.github.io/bittensor-a-to-z/contribute/)** ([source](docs/contribute.md)). In short:

| You want to | Do this |
|---|---|
| Fix or improve something | Click **Edit this page** at the bottom of any page of the book, or edit the file in [`docs/`](docs) here. GitHub makes your copy and opens the pull request |
| Do it with your AI agent | Fork this repository and open it with your agent: it reads [`AGENTS.md`](AGENTS.md). Ask for one thing, such as "check the facts in Chapter 14" |
| Keep a fact current | Fix an item in the [weekly review](https://github.com/taogalaxy-open/bittensor-a-to-z/issues?q=label%3Aweekly-review), or refresh a dated figure or example with a new source. Bittensor changes every few weeks, so this is the most common kind of help |
| Point at a problem without fixing it | [Report a problem](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=problem.yml) |
| Add a chapter, reorganise, translate | [Propose it first](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=proposal.yml) |
| Improve how the book is kept up to date | [Propose a better way](https://github.com/taogalaxy-open/bittensor-a-to-z/issues/new?template=process.yml). The process is described in [How this book is kept up to date](https://taogalaxy-open.github.io/bittensor-a-to-z/kept-up-to-date/) |

**The rules.** Every fact has a source and a date. Plain words, for a reader who knows nothing about crypto. Say if the passage is about your own subnet, company or investment. AI is welcome, and you are responsible for what you send. One subject per pull request. No promotion, no price predictions.

**What happens next.** Automatic checks run, and Allan, who started the book, answers, within two days if he can. If he refuses a change, he says why on the pull request. Once merged, your change is on the site within minutes.

**Credit.** Add your name or pseudonym to [`docs/contributors.md`](docs/contributors.md) in the same pull request.

**Licence.** Text is contributed under [CC BY 4.0](LICENSE), code under [MIT](LICENSE-CODE).

## Checking your change on your computer (optional)

The checks run by themselves on every pull request. To run them yourself:

```bash
python3 scripts/check_text.py                      # needs nothing installed
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs build --strict && .venv/bin/python scripts/check_site.py
.venv/bin/python scripts/check_chain.py            # checks the book's rules and figures against the chain: no key
.venv/bin/mkdocs serve                             # http://127.0.0.1:8000
```
