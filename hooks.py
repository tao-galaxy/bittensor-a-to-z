"""MkDocs hooks: the book's structure comes from book/manifest.json alone.

- The menu: About, each Part with its chapters, then the Appendices, in the
  manifest's order. Nothing about the order is written in mkdocs.yml.
- The landing page (docs/index.md): its %%...%% slots are filled from the
  manifest and the About page, so a new edition updates them with no edit.
- Each page's description for search engines and shared links: its "What you
  will learn" line, or its first paragraph when it has none (About, appendices).

Book pages are never changed: only their metadata is set.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "book" / "manifest.json").read_text(encoding="utf-8"))
PAGES = MANIFEST["pages"]

LEARN_LINE = re.compile(r"^\*\*What you will learn:\*\*\s*(.+)$", re.M)
DESCRIPTION_LIMIT = 300


def on_config(config):
    nav = [{"Home": "index.md"}]
    for page in PAGES:
        entry = {page["title"]: f"{page['slug']}.md"}
        part = page["part"]
        if part is None:
            nav.append(entry)
        elif isinstance(nav[-1], dict) and part in nav[-1] and isinstance(nav[-1][part], list):
            nav[-1][part].append(entry)
        else:
            nav.append({part: [entry]})
    config["nav"] = nav
    return config


def plain(markdown: str) -> str:
    """Markdown inline text as plain words: no notes, links, bold or italics."""
    text = re.sub(r"\[\^[^\]]+\]", "", markdown)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"(\*\*|\*|`)", "", text)
    return re.sub(r"\s+", " ", text).strip()


def body_of(markdown: str) -> str:
    """The page without its front matter."""
    return re.sub(r"\A---\n.*?\n---\n", "", markdown, flags=re.S)


def first_paragraph(markdown: str) -> str:
    for block in body_of(markdown).split("\n\n"):
        block = block.strip()
        if block and not block.startswith(("#", "|", "```", "-", "[^")):
            return block
    return ""


def without_bold_label(paragraph: str) -> str:
    """'**What it is.** A guide...' becomes 'A guide...'."""
    return re.sub(r"^\*\*[^*]+\*\*\s*", "", paragraph)


def description_of(markdown: str) -> str:
    learn = LEARN_LINE.search(markdown)
    text = plain(learn.group(1) if learn else without_bold_label(first_paragraph(markdown)))
    # "who writes and changes..." follows "What you will learn:" on the page;
    # alone, in a search result, it starts with a capital.
    text = text[:1].upper() + text[1:]
    if len(text) > DESCRIPTION_LIMIT:
        text = text[:DESCRIPTION_LIMIT].rsplit(" ", 1)[0] + "…"
    return text


def contents() -> str:
    lines = ["## Contents", ""]
    part = "start"
    for page in PAGES:
        if page["part"] != part:
            part = page["part"]
            if part is not None:
                lines += ["", f"### {part}", ""]
                intro = MANIFEST["part_intros"].get(part)
                if intro:
                    lines += [intro, ""]
        lines.append(f"- [{page['title']}]({page['slug']}.md)")
    return "\n".join(lines)


def about_paragraph() -> str:
    about = next(p for p in PAGES if p["slug"] == "about")
    text = (ROOT / "docs" / f"{about['slug']}.md").read_text(encoding="utf-8")
    return without_bold_label(first_paragraph(text))


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "index.md":
        first_chapter = next(p for p in PAGES if p["part"] is not None)
        slots = {
            "%%subtitle%%": MANIFEST["subtitle"],
            "%%edition%%": f"{MANIFEST['edition']}. Facts as of {MANIFEST['facts_as_of']}.",
            "%%about%%": about_paragraph(),
            "%%first_chapter%%": f"{first_chapter['slug']}.md",
            "%%pdf%%": f"assets/{config['extra']['pdf']}",
            "%%contents%%": contents(),
        }
        for slot, value in slots.items():
            if slot not in markdown:
                raise ValueError(f"docs/index.md has no {slot} slot")
            markdown = markdown.replace(slot, value)
        return markdown

    page.meta["description"] = description_of(markdown)
    return markdown
