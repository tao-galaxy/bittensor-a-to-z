"""Make the share card, the book's mark (favicon), the footer's symbol and the arrow font.

Run with the system Python (needs Pillow and fontTools):
    python3 tools/make_images.py

Everything follows taogalaxy's own look, read from the landing page's
repository (taogalaxy-landing-page: app/globals.css, components/Logo.tsx),
which this script only reads:
- the page #fafaf8, ink #111111, grey #525252, borders #d6d6d2, one orange
  #c2410c;
- Geist for words, Geist Mono for small labels;
- the book carries its own mark, the cover's orange light
  (scripts/build_pdf.py, board()); taogalaxy's symbol (public/logos/icon.png)
  appears only at the foot of every page, small, beside "Published by".

The book's cover keeps its own design: the card shows it as it is.
Redo the card and the mark when the cover changes.
"""
from pathlib import Path

from fontTools import subset
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets"
# The landing page's repository, cloned next to this one.
LANDING = ROOT.parent / "taogalaxy-landing-page"
GEIST = LANDING / "node_modules/geist/dist/fonts"
SANS = GEIST / "geist-sans/Geist-Regular.ttf"
SANS_SEMIBOLD = GEIST / "geist-sans/Geist-SemiBold.ttf"
MONO = GEIST / "geist-mono/GeistMono-Regular.ttf"
ICON = LANDING / "public/logos/icon.png"
DEJAVU_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

PAGE, INK, GREY, BORDER, ORANGE = "#fafaf8", "#111111", "#525252", "#d6d6d2", "#c2410c"
# The cover's own colours (scripts/build_pdf.py): its black and its light.
COVER_BLACK, LIGHT = "#111111", (240, 88, 28)


def font(path, size):
    return ImageFont.truetype(str(path), size)


def tracked(draw, xy, text, face, fill, tracking):
    """Text with its letters `tracking` em closer (negative) or apart."""
    x, y = xy
    for char in text:
        draw.text((x, y), char, font=face, fill=fill)
        x += face.getlength(char) + tracking * face.size
    return x


def card():
    card = Image.new("RGBA", (1200, 630), PAGE)
    draw = ImageDraw.Draw(card)
    left, top = 80, 158

    tracked(draw, (left, top), "A FREE, OPEN BOOK", font(MONO, 20), ORANGE, 0.08)
    title = font(SANS_SEMIBOLD, 80)
    tracked(draw, (left, top + 32), "May the Best", title, INK, -0.035)
    tracked(draw, (left, top + 118), "Mind Win", title, INK, -0.035)
    subtitle = font(SANS, 31)
    draw.text((left, top + 240), "Bittensor, and the race", font=subtitle, fill=GREY)
    draw.text((left, top + 282), "to build AI in the open", font=subtitle, fill=GREY)

    cover = Image.open(ASSETS / "cover.png").convert("RGBA")
    height = 486
    cover = cover.resize((round(cover.width * height / cover.height), height), Image.LANCZOS)
    x, y = 1200 - 72 - cover.width, (630 - height) // 2
    shadow = Image.new("RGBA", card.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((x + 4, y + 10, x + cover.width + 4, y + height + 10), fill=(17, 17, 17, 46))
    card.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14)))
    card.alpha_composite(cover, (x, y))
    draw.rectangle((x - 1, y - 1, x + cover.width, y + height), outline=BORDER)

    card.convert("RGB").save(ASSETS / "social-card.png", optimize=True)


def mark():
    """The book's mark: the cover's best dot, its light and its two halos, on
    the cover's black. The tab's icon, and the menu's on a phone. Drawn four
    times larger, then reduced, for smooth edges."""
    size, scale = 128, 4
    big = Image.new("RGBA", (size * scale, size * scale), (0, 0, 0, 0))
    draw = ImageDraw.Draw(big)
    draw.rounded_rectangle((0, 0, size * scale - 1, size * scale - 1), radius=24 * scale, fill=COVER_BLACK)
    centre = size * scale / 2
    # The cover's radii (7.6, 5 and 2.7 for a dot spacing of 8), times 8.
    for radius, opacity in ((60.8, 0.13), (40, 0.25), (21.6, 1)):
        layer = Image.new("RGBA", big.size, (0, 0, 0, 0))
        r = radius * scale
        ImageDraw.Draw(layer).ellipse((centre - r, centre - r, centre + r, centre + r), fill=LIGHT + (round(255 * opacity),))
        big.alpha_composite(layer)
    big.resize((size, size), Image.LANCZOS).save(ASSETS / "favicon.png", optimize=True)


def publisher_symbol():
    """taogalaxy's symbol for the foot of the page: shown 18 px tall, drawn at
    three times that."""
    image = Image.open(ICON).convert("RGBA")
    height = 54
    image.resize((round(image.width * height / image.height), height), Image.LANCZOS).save(
        ASSETS / "taogalaxy-icon.png", optimize=True)


def arrow_font():
    """The signs Geist Mono lacks, for the text diagrams (► and ◄ today).

    DejaVu Sans Mono, cut down to arrows, box lines and shapes; book.css
    calls it only for those characters (unicode-range), so its letters
    never mix with Geist Mono's. Both are 0.6 em wide, so columns hold.
    """
    (ASSETS / "fonts").mkdir(exist_ok=True)
    options = subset.Options()
    options.flavor = "woff"
    options.layout_features = []
    face = subset.load_font(DEJAVU_MONO, options)
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=list(range(0x2190, 0x2200)) + list(range(0x2500, 0x2600)))
    cutter.subset(face)
    subset.save_font(face, str(ASSETS / "fonts" / "DejaVuSansMono-arrows.woff"), options)


if __name__ == "__main__":
    card()
    mark()
    publisher_symbol()
    arrow_font()
    print("Wrote social-card.png, favicon.png, taogalaxy-icon.png and fonts/DejaVuSansMono-arrows.woff")
