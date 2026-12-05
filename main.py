#!/usr/bin/env python3
"""The Sunday Ledger - one-page front page for Sunday 6 December 2026.

Draws a newspaper front page (PNG, 1024x1024) from the day's biggest
stories, researched on 6 December 2026 and baked into this file as data.
The program runs offline: no network, no clock, no randomness, so two
runs write byte-identical images.

Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Writes entry.png into MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
CARD = (255, 253, 247)
RULE = (26, 26, 26)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, w, weight=2, color=RULE):
    draw.rectangle([x, y, x + w, y + weight - 1], fill=color)


def kicker(draw, x, y, text, color=RED):
    f = SANS_B(12)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 18


def source_line(draw, x, y, text):
    draw.text((x, y), text, font=SANS(11), fill=MUTED)


# ------------------------- small drawn scenes -------------------------

def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 44))
    for i in range(1, 4):
        gy = y + h * i // 4
        d.line([x + 8, gy, x + w - 8, gy], fill=(58, 70, 88), width=1)
    pts = [(x + 10 + i * (w - 20) // 6, y + 14 + v)
           for i, v in enumerate([6, 22, 18, 46, 66, 58, 92])]
    d.line(pts, fill=(232, 72, 72), width=4, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 255, 255))
    d.text((x + 12, y + 8), "$59,700", font=SANS_B(15), fill=(200, 210, 225))
    d.text((x + w - 78, y + h - 26), "$40,907", font=SANS_B(15),
           fill=(232, 72, 72))


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 138))
    d.ellipse([x + w - 52, y + 8, x + w - 16, y + 44], fill=(240, 180, 60))
    d.polygon([(x, y + h), (x + w * 0.45, y + h * 0.25),
               (x + w, y + h)], fill=(196, 140, 82))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.75, y + h * 0.45),
               (x + w, y + h)], fill=(168, 112, 62))
    d.line([x + 26, y + h - 6, x + 46, y + 12, x + 66, y + h - 6],
           fill=(90, 60, 30), width=4)
    d.line([x + 46, y + 12, x + 46, y + h - 6], fill=(90, 60, 30), width=3)
    d.rectangle([x + 30, y + h - 26, x + 62, y + h - 6], fill=(120, 80, 40))


def scene_marbles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    for i, c in enumerate([(179, 32, 44), (31, 78, 121), (18, 110, 105),
                           (176, 132, 40)]):
        cx = x + 14 + i * 22
        d.ellipse([cx, y + 10, cx + 18, y + 28], fill=c)
    d.rectangle([x + 18, y + h - 34, x + w - 18, y + h - 6],
                fill=(120, 122, 130))
    d.rectangle([x + 18, y + h - 34, x + w - 18, y + h - 28],
                fill=(70, 72, 80))


def scene_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 78, 121))
    for i in range(3):
        wy = y + h - 14 - i * 12
        d.arc([x + 6, wy - 8, x + w - 6, wy + 14], 0, 180,
              fill=(255, 255, 255), width=2)
    d.polygon([(x + 14, y + h * 0.55), (x + w - 30, y + h * 0.30),
               (x + w - 14, y + h * 0.42), (x + w - 34, y + h * 0.62),
               (x + 30, y + h * 0.72)], fill=(240, 240, 240))
    d.polygon([(x + 40, y + h * 0.62), (x + 52, y + h * 0.85),
               (x + 62, y + h * 0.62)], fill=(200, 200, 200))


def scene_dove(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 235))
    d.ellipse([x + w - 46, y + 8, x + w - 14, y + 40], fill=(240, 200, 60))
    d.rectangle([x + 16, y + h - 30, x + w - 16, y + h - 24],
                fill=(18, 110, 105))
    for i in range(4):
        bx = x + 26 + i * 16
        d.rectangle([bx, y + h - 52, bx + 8, y + h - 30],
                    fill=(18, 110, 105))
    d.ellipse([x + w // 2 - 14, y + 12, x + w // 2 + 14, y + 40],
              fill=(255, 255, 255))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 44))
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(31, 78, 121),
                outline=(140, 180, 220), width=3)
    d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(232, 72, 72))
    for i in range(-1, 2):
        d.line([cx + i * 18, cy - 26, cx + i * 18, cy - 38],
               fill=(140, 180, 220), width=3)
        d.line([cx + i * 18, cy + 26, cx + i * 18, cy + 38],
               fill=(140, 180, 220), width=3)
        d.line([cx - 26, cy + i * 18, cx - 38, cy + i * 18],
               fill=(140, 180, 220), width=3)
        d.line([cx + 26, cy + i * 18, cx + 38, cy + i * 18],
               fill=(140, 180, 220), width=3)


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 90, 110))
    d.ellipse([x + 16, y + 12, x + 56, y + 40], fill=(220, 225, 230))
    d.ellipse([x + 38, y + 6, x + 84, y + 40], fill=(235, 238, 240))
    d.ellipse([x + 62, y + 14, x + 96, y + 40], fill=(220, 225, 230))
    for i in range(4):
        rx = x + 24 + i * 20
        d.line([rx, y + 48, rx - 6, y + 62], fill=(140, 190, 240), width=3)


# ------------------------------ stories ------------------------------

LEAD = {
    "kicker": "Markets — Lead story",
    "headline": "Bitcoin's worst week since 2020",
    "body": ("Bitcoin fell below $41,000 early on Saturday and traded near "
             "$42,750 on Sunday, heading for a drop of more than 25% in a "
             "week — its worst since March 2020. The rout followed a US "
             "advisory urging a move to post-quantum encryption; $3.5bn of "
             "leveraged positions were wiped out in a day."),
    "source": "Sources: TradingView / Seeking Alpha — 6 December 2026",
}

CARDS = [
    {"kicker": "Pakistan", "headline": "Siege at Reko Diq ends; 8 dead",
     "body": ("Pakistani forces ended the siege at the Reko Diq mine on "
              "Saturday night. Eight hostages were killed, two South "
              "African and one Australian."),
     "source": "Al Jazeera / AP — 6 Dec 2026", "scene": scene_mine},
    {"kicker": "The Gambia", "headline": "Gambia counts the marbles",
     "body": ("Gambians voted on Saturday in a presidential election decided "
              "by marbles dropped into drums. Results are expected today; "
              "Barrow seeks a third term."),
     "source": "AP — 6 Dec 2026", "scene": scene_marbles},
    {"kicker": "Strait of Hormuz", "headline": "Pilot rescued after F-16 crash",
     "body": ("A US Air Force F-16 crashed near the Strait of Hormuz on "
              "Friday. Its pilot was rescued by an unmanned boat, US "
              "officials said."),
     "source": "US Central Command / AP — 6 Dec 2026", "scene": scene_jet},
    {"kicker": "Gaza", "headline": "Gaza force 'due within a month'",
     "body": ("An international force could enter Gaza within a month, the "
              "Board of Peace told AP. Moroccan and Ugandan troops are "
              "expected first."),
     "source": "AP — 6 Dec 2026", "scene": scene_dove},
    {"kicker": "Technology", "headline": "Nvidia delays its accounts",
     "body": ("Nvidia delayed its quarterly 10-Q filing and disclosed "
              "material weaknesses in its financial controls after a "
              "hostile week in Congress."),
     "source": "Reuters — 6 Dec 2026", "scene": scene_chip},
    {"kicker": "Climate", "headline": "UN warns of record El Niño",
     "body": ("The UN warned the strongest El Niño on record will peak and "
              "persist into 2027. Its rains have already killed 34 people "
              "in Ecuador."),
     "source": "UN / AP — 6 Dec 2026", "scene": scene_storm},
]

BRIEFS = [
    ("Washington", "Mike Waltz will be White House press secretary on "
                   "1 January; ex-adviser John Bolton was jailed for six "
                   "months over classified material."),
    ("G20", "Trump says Putin is unlikely to attend the Florida summit on "
            "14–15 December; Lavrov will lead Russia's delegation."),
    ("Hong Kong", "Three men jailed for life for the murder of model "
                  "Abby Choi."),
    ("Beijing", "Kim Jong Un and Xi Jinping held talks; Xi pledged "
             "'steadfast support'."),
]


# ------------------------------ layout ------------------------------

def draw_card(d, x, y, w, h, story):
    """Horizontal card: drawn scene on the left, text on the right."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(200, 192, 175),
                width=1)
    sw = 100
    story["scene"](d, x + 1, y + 1, sw - 2, h - 2)
    tx = x + sw + 12
    tw = w - sw - 24
    ty = kicker(d, tx, y + 10, story["kicker"])
    ty = para(d, tx, ty + 2, story["headline"], SANS_B(20), tw, 24)
    ty = para(d, tx, ty + 4, story["body"], SANS(14), tw, 19)
    source_line(d, tx, y + h - 20, story["source"])


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28

    # Masthead
    d.text((m, 18), "THE SUNDAY LEDGER", font=SERIF_B(56), fill=INK)
    rule(d, m, 92, W - 2 * m, 3)
    d.text((m, 100), "SUNDAY, 6 DECEMBER 2026", font=SANS_B(14), fill=RED)
    right = "WORLD NEWS IN ONE PAGE  ·  12 STORIES, FIVE CONTINENTS"
    d.text((W - m - d.textlength(right, font=SANS_B(14)), 100), right,
           font=SANS_B(14), fill=INK)

    # Lead story
    ly, lh = 122, 274
    d.rectangle([m, ly, W - m, ly + lh], fill=CARD,
                outline=(200, 192, 175), width=1)
    lx = m + 16
    ty = kicker(d, lx, ly + 14, LEAD["kicker"])
    ty = para(d, lx, ty + 4, LEAD["headline"], SANS_B(38), 610, 44)
    ty = para(d, lx, ty + 6, LEAD["body"], SANS(17), 610, 24)
    source_line(d, lx, ly + lh - 24, LEAD["source"])
    scene_chart(d, W - m - 16 - 300, ly + 16, 300, 210)
    d.text((W - m - 16 - 300, ly + 232), "Bitcoin's slide, 2–6 Dec 2026",
           font=SANS(12), fill=MUTED)
    rule(d, m, ly + lh + 10, W - 2 * m, 2)

    # Three rows of two horizontal cards
    w2 = (W - 2 * m - 14) // 2
    rows = [(406, 156), (572, 156), (738, 156)]
    for r, (ry, rh) in enumerate(rows):
        draw_card(d, m, ry, w2, rh, CARDS[2 * r])
        draw_card(d, m + w2 + 14, ry, w2, rh, CARDS[2 * r + 1])

    # Also today strip
    y5 = 904
    rule(d, m, y5, W - 2 * m, 2)
    d.text((m, y5 + 10), "ALSO TODAY", font=SANS_B(13), fill=RED)
    bx = m + 118
    bw = (W - m - bx - 10) // 2
    for i, (tag, text) in enumerate(BRIEFS):
        cx = bx + (i % 2) * (bw + 10)
        cy = y5 + 10 + (i // 2) * 52
        para(d, cx, cy, tag + ": " + text, SANS(13), bw, 17)
    d.text((m, 1006), "All stories reported 6 December 2026 · Sources: AP, "
           "Reuters, BBC, Al Jazeera, TradingView, US Central Command",
           font=SANS(11), fill=MUTED)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
