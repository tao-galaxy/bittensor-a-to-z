"""Make the share card, the favicon and the diagram font from local files.

Run with the system Python (needs Pillow and fontTools):
    python3 tools/make_images.py

The card follows the cover's design: its blue gradient, its serif type,
"EDITION 1", the title, and the publisher line. Redo it when the cover changes.
"""
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "docs" / "assets"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
TOP, BOTTOM = (0x11, 0x30, 0x46), (0x1D, 0x58, 0x81)  # sampled from the cover


def gradient(width, height):
    image = Image.new("RGB", (width, height))
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            t = (y / height) * 0.8 + (x / width) * 0.2
            pixels[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOTTOM))
    return image


def card():
    image = gradient(1200, 630)
    draw = ImageDraw.Draw(image)
    white, soft = (255, 255, 255), (220, 230, 240)
    left = 96
    draw.text((left, 150), "E D I T I O N   1", font=ImageFont.truetype(SERIF, 26), fill=soft)
    draw.text((left, 200), "Bittensor from A to Z", font=ImageFont.truetype(SERIF_BOLD, 92), fill=white)
    subtitle = ImageFont.truetype(SERIF, 36)
    draw.text((left, 330), "A book for readers who know nothing about", font=subtitle, fill=soft)
    draw.text((left, 376), "Bittensor, and nothing about crypto", font=subtitle, fill=soft)
    draw.line((left, 500, 1200 - left, 500), fill=(120, 160, 190), width=2)
    draw.text((left, 528), "Published by taogalaxy", font=ImageFont.truetype(SERIF, 34), fill=white)
    image.save(ASSETS / "social-card.png", optimize=True)


def favicon():
    image = gradient(128, 128)
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(SERIF_BOLD, 58)
    box = draw.textbbox((0, 0), "AZ", font=font)
    x = (128 - (box[2] - box[0])) / 2 - box[0]
    y = (128 - (box[3] - box[1])) / 2 - box[1]
    draw.text((x, y), "AZ", font=font, fill=(255, 255, 255))
    image.save(ASSETS / "favicon.png", optimize=True)


def font():
    (ASSETS / "fonts").mkdir(exist_ok=True)
    mono = TTFont(MONO)
    mono.flavor = "woff"
    mono.save(ASSETS / "fonts" / "DejaVuSansMono.woff")


if __name__ == "__main__":
    card()
    favicon()
    font()
    print("Wrote social-card.png, favicon.png and fonts/DejaVuSansMono.woff")
