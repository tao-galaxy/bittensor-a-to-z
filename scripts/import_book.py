"""Copy a book package from the research project into this site.

Usage, from the root of this repository:

    python3 scripts/import_book.py /home/allan/Bureau/subnet-research/report/book/web

The page texts are copied byte for byte. Corrections are made in the research
project and a new package is generated there; nothing is edited here.

The script refuses a package whose manifest and pages disagree: page order,
previous and next links, Parts in one block each, and every note reference
with its definition. Nothing is copied unless every check passes.

What it writes:
  book/manifest.json       the package's manifest, as given
  docs/<slug>.md           one file per page, named after its slug
  docs/assets/cover.png    the cover
  docs/assets/<name>.pdf   the PDF, under its own name; older PDFs stay, so a
                           link someone already shared keeps working
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"

NOTE_DEFINITION = re.compile(r"^\[\^([^\]]+)\]:", re.M)
NOTE_REFERENCE = re.compile(r"\[\^([^\]]+)\](?!:)")
FRONT_MATTER_SLUG = re.compile(r'^slug: "([^"]+)"$', re.M)


def problems_in(package: Path, manifest: dict) -> list[str]:
    pages = manifest["pages"]
    slugs = [p["slug"] for p in pages]
    found = []

    if [p["order"] for p in pages] != list(range(1, len(pages) + 1)):
        found.append(f"the pages' order is not 1 to {len(pages)}")
    if len(set(slugs)) != len(slugs):
        found.append("two pages share a slug")
    if "index" in slugs:
        found.append('a page has the slug "index", which is the landing page\'s')

    # Each Part must be one block of pages, or the contents would show it twice.
    parts = [p["part"] for p in pages if p["part"] is not None]
    blocks = [part for i, part in enumerate(parts) if i == 0 or parts[i - 1] != part]
    if len(blocks) != len(set(blocks)):
        found.append("a Part's pages are not all together")
    for part in set(parts) - set(manifest["part_intros"]) - {"Appendices"}:
        found.append(f"{part} has no introduction in part_intros")

    for i, page in enumerate(pages):
        name = page["slug"]
        expected_prev = slugs[i - 1] if i > 0 else None
        expected_next = slugs[i + 1] if i + 1 < len(slugs) else None
        if page["prev"] != expected_prev or page["next"] != expected_next:
            found.append(f"{name}: previous/next links do not follow the order")

        path = package / page["file"]
        if not path.is_file():
            found.append(f"{name}: {page['file']} is missing")
            continue
        text = path.read_text(encoding="utf-8")
        slug_line = FRONT_MATTER_SLUG.search(text)
        if not slug_line or slug_line.group(1) != name:
            found.append(f"{name}: the file's front matter names another slug")
        definitions = NOTE_DEFINITION.findall(text)
        references = set(NOTE_REFERENCE.findall(text))
        if len(definitions) != page["notes"]:
            found.append(f"{name}: {len(definitions)} notes, the manifest says {page['notes']}")
        if references != set(definitions):
            missing = sorted(references - set(definitions))
            unused = sorted(set(definitions) - references)
            found.append(f"{name}: notes without text {missing}, unused notes {unused}")

    pdfs = list(package.glob("*.pdf"))
    if len(pdfs) != 1:
        found.append(f"the package should hold one PDF, it holds {len(pdfs)}")
    if not (package / "cover.png").is_file():
        found.append("cover.png is missing")
    return found


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    package = Path(sys.argv[1]).resolve()
    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))

    found = problems_in(package, manifest)
    if found:
        print("Package refused, nothing was copied:")
        for problem in found:
            print(f"  - {problem}")
        return 1

    # Remove the previous edition's pages, so a renamed page leaves no orphan.
    for old in DOCS.glob("*.md"):
        if old.name != "index.md":
            old.unlink()
    for page in manifest["pages"]:
        shutil.copyfile(package / page["file"], DOCS / f"{page['slug']}.md")

    (ROOT / "book").mkdir(exist_ok=True)
    shutil.copyfile(package / "manifest.json", ROOT / "book" / "manifest.json")
    ASSETS.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(package / "cover.png", ASSETS / "cover.png")
    pdf = next(package.glob("*.pdf"))
    shutil.copyfile(pdf, ASSETS / pdf.name)

    print(f"Imported {len(manifest['pages'])} pages, the cover and {pdf.name}.")
    print("If the PDF's name changed, set extra.pdf in mkdocs.yml to it, and redo")
    print("docs/assets/social-card.png if the cover changed (see README).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
