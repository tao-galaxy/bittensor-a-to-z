# Bittensor from A to Z

The website of the book *Bittensor from A to Z*, published by taogalaxy:
**https://tao-galaxy.github.io/bittensor-a-to-z/**

Anyone can read the whole book online, with no sign-up, or download the PDF.

## What is in this repository

| Path | What it is |
|---|---|
| `docs/<slug>.md` | The pages of the book, one per chapter or appendix, copied unchanged from the book package |
| `book/manifest.json` | The book's metadata: edition, Parts and their introductions, page order |
| `docs/index.md` | The landing page. Its `%%slots%%` are filled from the manifest by `hooks.py` |
| `docs/assets/` | The cover, the PDF, the share card, the favicon, taogalaxy's symbol and the fonts |
| `hooks.py` | Builds the menu, the landing page's contents and each page's description from the manifest, and names the cells of long tables so a phone shows them as cards |
| `overrides/main.html` | Page titles, share tags, the publisher bar, the part's name above each title, and the links under each page |
| `overrides/partials/header.html` | The theme's top bar with taogalaxy's logo, linking to taogalaxy.com |
| `docs/stylesheets/book.css` | The look: taogalaxy.com's colours and fonts, reading width and size, diagrams |
| `scripts/import_book.py` | Copies a new book package in, after checking it |
| `scripts/check_site.py` | Checks the built site; publishing stops if it fails |
| `tools/make_images.py` | Makes the share card, the favicon, the bar's symbol and the arrow font, from the landing page's repository (read only) |

The book's text is never edited here. Corrections are made in the research
project, which generates a new package.

## Publishing a new edition or a correction

1. In the research project, generate the package:
   `python3 tools/book/split_web.py work/19-book/book.md report/book/web`
2. Here, import it:
   `python3 scripts/import_book.py ../subnet-research/report/book/web`
   It refuses a package whose pages, order or notes do not agree with its manifest.
3. If the PDF has a new name, set `extra.pdf` in `mkdocs.yml` to it. Older PDFs
   stay in `docs/assets/`, so links people already shared keep working.
4. If the edition or the cover changed, update the edition words in
   `mkdocs.yml` (`copyright`, `site_description`), `overrides/main.html`
   (titles, `bookEdition`, `datePublished`) and `tools/make_images.py`, then run
   `python3 tools/make_images.py`.
5. Check locally, then push to `main`. GitHub builds, checks and publishes the
   site in about a minute (Actions tab, workflow "Publish").

## Building locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs build --strict && .venv/bin/python scripts/check_site.py
.venv/bin/mkdocs serve    # http://127.0.0.1:8000
```

## Hosting

GitHub Pages serves the site from this repository, at
`https://tao-galaxy.github.io/bittensor-a-to-z/`, the address set as `site_url`
in `mkdocs.yml`. To move it to `book.taogalaxy.com`: add a CNAME record
`book` → `tao-galaxy.github.io` in the taogalaxy.com DNS zone, set the custom
domain in the repository's Pages settings, and change `site_url`. GitHub then
redirects the old addresses to the new one.
The site sets no cookies, has no analytics and loads nothing from other
websites. It collects no personal data.

## Licence

The book, its text and the PDF are © 2026 taogalaxy, published under the
[Creative Commons Attribution 4.0 licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
Quotations from third parties remain the property of their authors.
The fonts are Geist and Geist Mono, taogalaxy.com's, under the SIL Open Font
Licence (`docs/assets/fonts/LICENSE-Geist.txt`), and, for two diagram arrows
Geist Mono lacks, part of DejaVu Sans Mono, under its own free licence
(`docs/assets/fonts/LICENSE-DejaVu.txt`).
