"""Make the share card, the favicon, the header logo and the arrow font.

Run with the system Python (needs Pillow and fontTools):
    python3 tools/make_images.py

Everything follows taogalaxy's own look, read from the landing page's
repository (taogalaxy-landing-page: app/globals.css, components/Logo.tsx),
which this script only reads:
- the page #fafaf8, ink #111111, grey #525252, borders #d6d6d2, one orange
  #c2410c;
- Geist for words, Geist Mono for small labels;
- the logo: the symbol public/logos/icon.png, then "taogalaxy" in Geist
  SemiBold, letters 0.03 em closer.

The book's cover keeps its own design: the card shows it as it is.
Redo the card when the cover changes.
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


def font(path, size):
    return ImageFont.truetype(str(path), size)


def tracked(draw, xy, text, face, fill, tracking):
    """Text with its letters `tracking` em closer (negative) or apart."""
    x, y = xy
    for char in text:
        draw.text((x, y), char, font=face, fill=fill)
        x += face.getlength(char) + tracking * face.size
    return x


def icon(height):
    image = Image.open(ICON).convert("RGBA")
    return image.resize((round(image.width * height / image.height), height), Image.LANCZOS)


def logo(card, xy, height):
    """The symbol, then the word, as components/Logo.tsx draws them."""
    symbol = icon(height)
    card.alpha_composite(symbol, xy)
    word = font(SANS_SEMIBOLD, round(height * 20 / 28))
    draw = ImageDraw.Draw(card)
    top = draw.textbbox((0, 0), "taogalaxy", font=word)
    x = xy[0] + symbol.width + round(height * 10 / 28)
    y = xy[1] + (height - (top[3] - top[1])) / 2 - top[1]
    tracked(draw, (x, y), "taogalaxy", word, INK, -0.03)


def card():
    card = Image.new("RGBA", (1200, 630), PAGE)
    draw = ImageDraw.Draw(card)
    left = 80

    logo(card, (left, 72), 44)

    tracked(draw, (left, 186), "EDITION 1 · OPEN REVIEW", font(MONO, 20), ORANGE, 0.08)
    title = font(SANS_SEMIBOLD, 76)
    tracked(draw, (left, 222), "Bittensor from", title, INK, -0.03)
    tracked(draw, (left, 310), "A to Z", title, INK, -0.03)
    subtitle = font(SANS, 30)
    draw.text((left, 428), "A book for readers who know nothing", font=subtitle, fill=GREY)
    draw.text((left, 470), "about Bittensor, and nothing about crypto", font=subtitle, fill=GREY)
    draw.text((left, 540), "Free to read. Open for anyone to improve.", font=font(SANS, 24), fill=GREY)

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


def favicon():
    """The symbol on a square, as taogalaxy.com's tab shows it."""
    symbol = icon(120)
    square = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    square.alpha_composite(symbol, ((128 - symbol.width) // 2, 4))
    square.save(ASSETS / "favicon.png", optimize=True)


def header_logo():
    """The symbol for the bar: shown 28 px tall, drawn at three times that."""
    icon(84).save(ASSETS / "taogalaxy-icon.png", optimize=True)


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
    favicon()
    header_logo()
    arrow_font()
    print("Wrote social-card.png, favicon.png, taogalaxy-icon.png and fonts/DejaVuSansMono-arrows.woff")
