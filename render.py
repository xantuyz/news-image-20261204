#!/usr/bin/env python3
"""Render the 4 December 2026 world-news image (1024x1024) for make.fun.

Early edition compiled from stories first reported late 3 Dec UTC, which is
4 Dec in Asia-Pacific time zones; the footer says so honestly. All copy was
verified against Reuters / BBC / AP / WMO reporting on 3 Dec 2026.
Build-time only: requires Pillow. The entrypoint (main.py) never imports this.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

TEAL_DARK = (11, 43, 51)      # #0B2B33 background
TEAL_PANEL = (14, 58, 68)     # #0E3A44 panels
TEAL_EDGE = (26, 74, 85)      # panel edge
AMBER = (232, 163, 61)        # #E8A33D accent
CREAM = (245, 239, 227)       # #F5EFE3 main text
MUTED = (185, 207, 201)       # secondary text
INK = (11, 43, 51)            # dark text on light fills
RED = (198, 74, 52)           # damage / heat accent
SEA = (27, 107, 122)          # ocean blue for El Nino panel
STEEL = (122, 154, 148)       # APC / building grey-green

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, label, size=16):
    """Amber pill with dark bold text; returns width used."""
    fnt = font(BOLD, size)
    tw = draw.textlength(label, font=fnt)
    pad_x, pad_y = 10, 5
    w, h = int(tw) + 2 * pad_x, size + 2 * pad_y + 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=AMBER)
    draw.text((x + pad_x, y + pad_y), label, font=fnt, fill=INK)
    return w


def chip_outline(draw, x, y, label, size=16):
    """Amber outline pill with amber text; returns width used."""
    fnt = font(BOLD, size)
    tw = draw.textlength(label, font=fnt)
    pad_x, pad_y = 10, 5
    w, h = int(tw) + 2 * pad_x, size + 2 * pad_y + 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2,
                           outline=AMBER, width=2)
    draw.text((x + pad_x, y + pad_y), label, font=fnt, fill=AMBER)
    return w


def panel(draw, box, radius=10):
    draw.rounded_rectangle(box, radius=radius, fill=TEAL_PANEL,
                           outline=TEAL_EDGE, width=2)


# ---------------------------------------------------------------- illustrations
def draw_document(draw, x, y, w, h):
    """Lead: a constitutional document with an amendment stamp."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CREAM)
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           outline=AMBER, width=3)
    # heading bar + text lines
    draw.rectangle([x + 18, y + 20, x + w - 18, y + 34], fill=TEAL_DARK)
    ly = y + 52
    for lw in (w - 60, w - 36, w - 52, w - 44, w - 60):
        draw.rectangle([x + 18, ly, x + 18 + lw, ly + 7], fill=(120, 130, 125))
        ly += 20
    # signature line
    draw.line([x + 18, y + h - 78, x + 110, y + h - 78], fill=INK, width=2)
    # round amendment stamp, bottom right
    cx, cy, r = x + w - 62, y + h - 62, 52
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=5)
    draw.ellipse([cx - r + 9, cy - r + 9, cx + r - 9, cy + r - 9],
                 outline=RED, width=2)
    sf = font(BOLD, 17)
    for i, word in enumerate(["AMENDED", "2026"]):
        tw = draw.textlength(word, font=sf)
        draw.text((cx - tw / 2, cy - 20 + i * 22), word, font=sf, fill=RED)


def draw_mall(draw, x, y, w, h):
    """Kyiv: a damaged shopping centre, smoke rising, windows lit."""
    # smoke
    for cx, cy, r in ((x + 52, y + 26, 22), (x + 88, y + 12, 26),
                      (x + 128, y + 28, 18)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 155, 150))
    # building body with jagged broken roofline
    top = [(x + 10, y + h - 8), (x + 10, y + 78), (x + 48, y + 62),
           (x + 78, y + 84), (x + 112, y + 58), (x + 148, y + 76),
           (x + w - 10, y + 66), (x + w - 10, y + h - 8)]
    draw.polygon(top, fill=(52, 84, 94))
    draw.line(top, fill=AMBER, width=2)
    # lit windows
    for wx in (x + 28, x + 68, x + 108):
        draw.rectangle([wx, y + 108, wx + 24, y + 138], fill=AMBER)
    # crack
    draw.line([x + 92, y + 84, x + 80, y + 130, x + 96, y + 160],
              fill=INK, width=3)


def draw_apc(draw, x, y, w, h):
    """Gaza: one armoured personnel carrier, no insignia."""
    # hull
    draw.rounded_rectangle([x + 8, y + 62, x + w - 8, y + 118],
                           radius=10, fill=STEEL)
    # turret + barrel
    draw.rounded_rectangle([x + 58, y + 34, x + 118, y + 66],
                           radius=6, fill=(92, 122, 116))
    draw.line([x + 118, y + 46, x + w - 2, y + 38], fill=(92, 122, 116),
              width=7)
    # amber stripe
    draw.rectangle([x + 8, y + 92, x + w - 8, y + 100], fill=AMBER)
    # wheels
    for wx in (x + 34, x + 78, x + 122):
        draw.ellipse([wx - 15, y + 112, wx + 15, y + 142], fill=INK)
        draw.ellipse([wx - 6, y + 121, wx + 6, y + 133], fill=STEEL)


def draw_bridge(draw, x, y, w, h):
    """Nepal: Himalayan peaks and a bridge broken in the middle."""
    # mountains
    draw.polygon([(x, y + h), (x + 52, y + 34), (x + 104, y + h)],
                 fill=(52, 84, 94))
    draw.polygon([(x + 62, y + h), (x + 118, y + 14), (x + 176, y + h)],
                 fill=(38, 66, 76))
    # snow caps
    draw.polygon([(x + 40, y + 52), (x + 52, y + 34), (x + 64, y + 52),
                  (x + 58, y + 58), (x + 46, y + 58)], fill=CREAM)
    draw.polygon([(x + 106, y + 34), (x + 118, y + 14), (x + 130, y + 34),
                  (x + 124, y + 40), (x + 112, y + 40)], fill=CREAM)
    # broken bridge deck: two halves with a gap
    by = y + 118
    draw.line([x + 6, by, x + 78, by], fill=AMBER, width=7)
    draw.line([x + 104, by, x + w - 6, by], fill=AMBER, width=7)
    # dangling cables
    draw.line([x + 78, by, x + 88, by + 26], fill=AMBER, width=3)
    draw.line([x + 104, by, x + 94, by + 26], fill=AMBER, width=3)
    # river below
    draw.line([x + 10, y + h - 12, x + 60, y + h - 18, x + 110, y + h - 12,
               x + 160, y + h - 18, x + w - 10, y + h - 12],
              fill=SEA, width=5)


def draw_elnino(draw, x, y, w, h):
    """Climate: ocean band with one dominant red equatorial band."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=SEA)
    # sun, small, top right
    draw.ellipse([x + w - 44, y + 12, x + w - 14, y + 42], fill=AMBER)
    # red equatorial band: one smooth sine wave, not a zigzag
    pts = []
    for i in range(0, w + 1, 8):
        pts.append((x + i, y + h // 2 + int(12 * math.sin(i / 26.0))))
    draw.line(pts, fill=RED, width=26)
    draw.line(pts, fill=(232, 120, 80), width=10)
    # label
    lf = font(BOLD, 17)
    label = "PACIFIC +3.6°C"
    tw = draw.textlength(label, font=lf)
    draw.text((x + (w - tw) / 2, y + h - 34), label, font=lf, fill=CREAM)


def draw_bank(draw, x, y, w, h):
    """Strip: a central-bank building with columns."""
    # pediment
    draw.polygon([(x + 4, y + int(h * 0.42)), (x + w // 2, y + 2),
                  (x + w - 4, y + int(h * 0.42))], fill=AMBER)
    # columns
    for cx in (x + 8, x + w // 2 - 6, x + w - 20):
        draw.rectangle([cx, y + int(h * 0.48), cx + 12,
                        y + int(h * 0.86)], fill=CREAM)
    # base
    draw.rectangle([x + 4, y + int(h * 0.88), x + w - 4, y + h - 2],
                   fill=CREAM)


# ------------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), TEAL_DARK)
    d = ImageDraw.Draw(img)

    # masthead 0-118
    mh = font(BOLD, 62)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mh)
    d.text(((W - tw) / 2, 26), title, font=mh, fill=CREAM)
    d.rectangle([16, 106, W - 16, 112], fill=AMBER)

    # date line 118-150
    df = font(BOLD, 29)
    date = "FRIDAY, 4 DECEMBER 2026"
    tw = d.textlength(date, font=df)
    d.text(((W - tw) / 2, 120), date, font=df, fill=AMBER)

    # ---- lead hero 150-520
    panel(d, [16, 158, 1008, 512])
    draw_document(d, 44, 182, 250, 300)
    tx = 330
    chip(d, tx, 190, "AFRICA", 17)
    lf = font(BOLD, 40)
    lines = wrap(d, "Ethiopia Changes Charter; Abiy To Become President",
                 lf, 1008 - tx - 24)
    ly = 234
    for ln in lines:
        d.text((tx, ly), ln, font=lf, fill=CREAM)
        ly += 48
    deckf = font(REG, 24)
    d.text((tx, ly + 8), "Term begins 9 April 2027.", font=deckf, fill=MUTED)
    deck2f = font(REG, 22)
    d.text((tx, ly + 44), "Land ownership eased; working languages rise to five.",
           font=deck2f, fill=MUTED)

    # ---- grid 2x2 520-884 (cells 492x182)
    cells = [
        # (x, y, chip, headline, deck, illustration)
        (16, 528, "EUROPE", "Russian Strike Hits Kyiv Mall",
         "Four killed, Kyiv mayor says.", draw_mall),
        (516, 528, "MIDDLE EAST", "Gaza Force Plans Up To 500 Troops",
         "Deployment could begin within 60 days.", draw_apc),
        (16, 710, "ASIA", "Nepal Declares 3,915 Flood Missing Dead",
         "Official toll now 5,366.", draw_bridge),
        (516, 710, "CLIMATE", "Record El Niño Forecast To Peak Dec-Jan",
         "Almost certain through March 2027.", draw_elnino),
    ]
    hf = font(BOLD, 29)
    dkf = font(REG, 21)
    for (cx, cy, label, head, deck, illu) in cells:
        panel(d, [cx, cy, cx + 492, cy + 182])
        illu(d, cx + 14, cy + 16, 168, 150)
        tx = cx + 196
        chip(d, tx, cy + 16, label, 15)
        lines = wrap(d, head, hf, cx + 492 - tx - 14)
        ly = cy + 48
        for ln in lines[:2]:
            d.text((tx, ly), ln, font=hf, fill=CREAM)
            ly += 35
        dlines = wrap(d, deck, dkf, cx + 492 - tx - 14)
        for ln in dlines[:2]:
            d.text((tx, ly + 4), ln, font=dkf, fill=MUTED)
            ly += 26

    # ---- strip 884-952
    panel(d, [16, 892, 1008, 952], radius=8)
    draw_bank(d, 36, 900, 62, 44)
    sf = font(BOLD, 24)
    d.text((116, 897), "India Awaits Central Bank Decision", font=sf,
           fill=CREAM)
    sdf = font(REG, 18)
    d.text((116, 924), "Decision due 10:00 IST; pending.", font=sdf,
           fill=MUTED)
    chip_outline(d, 852, 912, "PENDING", 16)

    # ---- footer 952-1024
    ff = font(REG, 17)
    f1 = ("EARLY EDITION · Compiled 00:27 UTC · Stories reported "
          "3 Dec UTC / 4 Dec Asia-Pacific")
    tw = d.textlength(f1, font=ff)
    d.text(((W - tw) / 2, 962), f1, font=ff, fill=MUTED)
    f2 = "Sources: Reuters, BBC, AP, WMO · India rate decision pending"
    tw = d.textlength(f2, font=ff)
    d.text(((W - tw) / 2, 986), f2, font=ff, fill=MUTED)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
