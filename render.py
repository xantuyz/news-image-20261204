#!/usr/bin/env python3
"""Render the v3 front page for news-image-20261204.

Layout (1024x1024, broadsheet front page, drawn from scratch):
  - navy masthead with the title and the date
  - one dominant lead story on the left, with a drawn rate-chart panel
    on the right, so the reader sees at once what the day's big story is
  - a horizontal strip of five smaller stories underneath, each with a
    small drawn glyph, a country kicker, a headline and one short line
  - a navy footer band with the first-published / checked line

All copy is written here, from the verified facts, in my own words.
Pillow is only used at build time; grading runs main.py (stdlib only).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (246, 241, 231)
NAVY = (20, 38, 63)
NAVY_DARK = (12, 25, 44)
INK = (30, 30, 28)
MUTED = (96, 92, 82)
RED = (176, 32, 22)
GOLD = (201, 162, 39)
LIGHT_LINE = (205, 198, 184)
FOOTER_TEXT = (232, 230, 222)
PANEL_TEXT = (178, 190, 205)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y


# ---------------------------------------------------------------- icons
def glyph_papua(d, cx, cy, col):
    # two mountain peaks and a small sun
    d.polygon([(cx - 52, cy + 30), (cx - 12, cy - 26), (cx + 18, cy + 30)],
              fill=col)
    d.polygon([(cx + 2, cy + 30), (cx + 30, cy - 8), (cx + 54, cy + 30)],
              fill=col)
    d.ellipse([cx + 34, cy - 34, cx + 52, cy - 16], fill=RED)


def glyph_korea(d, cx, cy, col):
    # a judge's gavel: tilted head with a red band, long handle, base
    import math
    ang = math.radians(38)
    ca, sa = math.cos(ang), math.sin(ang)

    def rot(px, py):
        return (cx + px * ca - py * sa, cy + px * sa + py * ca)

    head_c = (-16, -22)
    # head: dark block 58x26 centred at head_c, tilted by ang
    hx, hy = head_c
    corners = [(-29, -13), (29, -13), (29, 13), (-29, 13)]
    pts = []
    for px, py in corners:
        qx = px * ca - py * sa + hx
        qy = px * sa + py * ca + hy
        pts.append((cx + qx, cy + qy))
    d.polygon(pts, fill=col)
    # red band across the middle of the head
    band = [(-8, -13), (8, -13), (8, 13), (-8, 13)]
    pts = []
    for px, py in band:
        qx = px * ca - py * sa + hx
        qy = px * sa + py * ca + hy
        pts.append((cx + qx, cy + qy))
    d.polygon(pts, fill=RED)
    # handle from the head's lower end down to the right
    hx2, hy2 = rot(6, -12)
    hx3, hy3 = rot(6, 58)
    d.line([hx2, hy2, hx3, hy3], fill=col, width=9)
    # sounding block under the handle
    d.line([(cx - 38, cy + 46), (cx + 46, cy + 46)], fill=col, width=6)


def glyph_venezuela(d, cx, cy, col):
    # tricolour flag on a pole
    d.line([(cx - 46, cy - 36), (cx - 46, cy + 40)], fill=col, width=6)
    d.rectangle([cx - 44, cy - 36, cx + 46, cy - 14], fill=(224, 178, 30))
    d.rectangle([cx - 44, cy - 14, cx + 46, cy + 8], fill=(38, 84, 160))
    d.rectangle([cx - 44, cy + 8, cx + 46, cy + 30], fill=RED)
    d.ellipse([cx - 6, cy - 8, cx + 6, cy + 4], fill=PAPER)


def glyph_sarov(d, cx, cy, col):
    # shield with a check mark: protected, no danger
    d.polygon([(cx - 34, cy - 30), (cx + 34, cy - 30), (cx + 34, cy + 4),
               (cx, cy + 40), (cx - 34, cy + 4)], outline=col, width=6)
    d.line([(cx - 20, cy - 2), (cx - 6, cy + 12), (cx + 22, cy - 18)],
           fill=RED, width=7)


def glyph_jobs(d, cx, cy, col):
    # three falling bars and a down arrow
    d.rectangle([cx - 48, cy - 26, cx - 28, cy + 30], fill=col)
    d.rectangle([cx - 14, cy - 8, cx + 6, cy + 30], fill=col)
    d.rectangle([cx + 20, cy + 10, cx + 40, cy + 30], fill=col)
    d.line([(cx - 52, cy - 34), (cx + 46, cy + 6)], fill=RED, width=7)
    d.polygon([(cx + 46, cy + 6), (cx + 26, cy - 2), (cx + 40, cy + 20)],
              fill=RED)


GLYPHS = [glyph_papua, glyph_korea, glyph_venezuela, glyph_sarov, glyph_jobs]

TINTS = [
    (216, 231, 226),  # Papua: green tint
    (224, 228, 236),  # Korea: slate tint
    (240, 228, 200),  # Venezuela: ochre tint
    (238, 220, 212),  # Russia: brick tint
    (220, 230, 214),  # US: pale green tint
]

STRIP = [
    ("PAPUA", "62 killed in Papua unrest",
     "Reuters: one of the region's deadliest days."),
    ("SOUTH KOREA", "Yoon's term cut to 23 years",
     "High court cut his 30-year sentence."),
    ("VENEZUELA", "Gonz\u00e1lez returns to Venezuela",
     "Opposition leader home Thursday night."),
    ("RUSSIA", "Five die in Sarov blast",
     "No fissile material; radiation normal."),
    ("UNITED STATES", "US jobs fall; jobless 4.0%",
     "6,000 jobs lost; 90,000 expected."),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------- masthead
    d.rectangle([0, 0, W, 150], fill=NAVY)
    centre(d, W // 2, 24, "THE WORLD TODAY", SERIF_B(76), (250, 247, 240))
    d.line([(312, 118), (712, 118)], fill=GOLD, width=2)
    centre(d, W // 2, 126, "F R I D A Y   \u00b7   4   D E C E M B E R   2 0 2 6",
           SANS(21), GOLD)

    # ---------------------------------------------------------- lead zone
    lx, lw = 44, 556
    y = 182
    d.text((lx, y), "INDIA  \u2014  LEAD", font=SANS_B(24), fill=RED)
    y = 224
    y = text_block(d, lx, y, "India hikes rates half a point",
                   SERIF_B(56), INK, lw, 66)
    y += 16
    y = text_block(d, lx, y,
                   "Repo rate up 50 points to 6.00% \u2014 double "
                   "expectations. Vote 5\u20131.",
                   SANS(28), INK, lw, 40)
    y += 26
    d.text((lx, y), "Reserve Bank of India  \u00b7  04:30 UTC",
           font=SANS(20), fill=MUTED)

    # lead chart panel (right): the rate, drawn as rising bars + arrow
    px0, py0, px1, py1 = 624, 170, 980, 545
    d.rounded_rectangle([px0, py0, px1, py1], radius=12, fill=NAVY)
    centre(d, (px0 + px1) // 2, py0 + 26, "R E P O   R A T E", SANS_B(22),
           GOLD)
    centre(d, (px0 + px1) // 2, py0 + 62, "6.00%", SERIF_B(88),
           (250, 247, 240))
    # rising bars
    base = py1 - 78
    heights = [34, 58, 84, 112, 142]
    bw, gap = 34, 18
    x = px0 + 52
    for i, hgt in enumerate(heights):
        col = RED if i == len(heights) - 1 else (110, 132, 165)
        d.rectangle([x, base - hgt, x + bw, base], fill=col)
        x += bw + gap
    # gold arrow over the bars
    d.line([(px0 + 52, base - 30), (px1 - 46, base - 148)], fill=GOLD,
           width=6)
    d.polygon([(px1 - 46, base - 148), (px1 - 78, base - 142),
               (px1 - 56, base - 118)], fill=GOLD)
    centre(d, (px0 + px1) // 2, py1 - 52,
           "was 5.50%  \u00b7  vote 5\u20131", SANS(20), PANEL_TEXT)

    # ---------------------------------------------------------- divider
    d.line([(44, 572), (980, 572)], fill=GOLD, width=3)

    # ---------------------------------------------------------- strip
    col_w, gap = 176, 14
    x0 = 44
    for i, (kicker, head, copy) in enumerate(STRIP):
        cx = x0 + i * (col_w + gap)
        # icon panel
        d.rounded_rectangle([cx, 592, cx + col_w, 692], radius=8,
                            fill=TINTS[i])
        GLYPHS[i](d, cx + col_w // 2, 642, NAVY)
        # kicker
        d.text((cx, 706), kicker, font=SANS_B(19), fill=RED)
        # headline
        y = 734
        y = text_block(d, cx, y, head, SERIF_B(26), INK, col_w, 32)
        y += 8
        # one-line copy
        text_block(d, cx, y, copy, SANS(20), MUTED, col_w, 26)
        # hairline divider between columns
        if i < len(STRIP) - 1:
            dx = cx + col_w + gap // 2
            d.line([(dx, 592), (dx, 940)], fill=LIGHT_LINE, width=1)

    # ---------------------------------------------------------- footer
    d.rectangle([0, 956, W, H], fill=NAVY)
    centre(d, W // 2, 980,
           "Reports first published 4 Dec 2026 UTC  \u00b7  Checked 13:35 UTC",
           SANS(21), FOOTER_TEXT)

    return img


def main():
    img = render()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
