#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster (1024x1024 PNG).

Pure Pillow, no network, no downloaded images. Run:
    python3 draw_poster.py            # writes entry.png next to this file
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()

F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_SUB = font("DejaVuSans-Bold.ttf", 19)
F_HERO_H = font("DejaVuSans-Bold.ttf", 21)
F_HERO_S = font("DejaVuSans.ttf", 15)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_HEAD = font("DejaVuSans-Bold.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 13)

W, H = 1024, 1024
NAVY = (11, 31, 58)
NAVY2 = (16, 44, 82)
GOLD = (245, 197, 66)
INK = (18, 24, 33)
MUTED = (90, 100, 115)
CARD = (255, 255, 255)
BORDER = (205, 214, 224)
BG = (238, 242, 246)

CAT = {
    "politics": (11, 31, 58),
    "war": (178, 34, 34),
    "disaster": (204, 102, 0),
    "business": (20, 110, 70),
    "science": (96, 48, 160),
    "sport": (10, 130, 140),
    "culture": (150, 110, 0),
}

HERO = [
    ("INDIA", "politics",
     "Parliament passes women's reservation bills",
     "Rajya Sabha votes 177-65"),
    ("WORLD", "disaster",
     "UN appeals for $2.8bn to fight famine",
     "Horn of Africa hunger crisis"),
    ("SCIENCE", "science",
     "AI-assisted proof of Riemann Hypothesis",
     "Clay Institute weighs the $1m prize"),
]

# (headline, region tag, category, icon)
STORIES = [
    ("UAE quits the Quad on Sudan", "MIDEAST", "politics", "flag"),
    ("Russia strikes Ukraine for a third straight day", "EUROPE", "war", "burst"),
    ("Israel approves limited Gaza stabilisation force", "MIDEAST", "politics", "flag"),
    ("UN: Israel likely committed war crimes in Lebanon", "MIDEAST", "war", "doc"),
    ("Heavy rain hits displaced families in Gaza", "MIDEAST", "disaster", "rain"),
    ("Hasina says she will return to Bangladesh", "ASIA", "politics", "plane"),
    ("Rubio warns of war spillover at NATO meeting", "USA", "politics", "flag"),
    ("Schumer re-elected Senate Democratic leader", "USA", "politics", "dome"),
    ("Nvidia chief Jensen Huang grilled in US Senate", "USA", "business", "chip"),
    ("Nepal declares 3,915 flood missing dead", "ASIA", "disaster", "flood"),
    ("Sweden PM signals deeper partnership with India", "EUROPE", "politics", "shake"),
    ("ADB approves $350m education aid for Bangladesh", "ASIA", "business", "money"),
    ("India-Bangladesh hold boundary talks in Delhi", "ASIA", "politics", "shake"),
    ("India-US trade agreement talks continue", "ASIA", "business", "shake"),
    ("Indian Navy deploys ships in Arabian Sea", "ASIA", "war", "ship"),
    ("Norway moves to axe Nobel committee chief", "EUROPE", "politics", "gavel"),
    ("Russia summons French and British envoys", "EUROPE", "politics", "flag"),
    ("Magnitude 5.5 quake strikes Corum, Turkey", "EUROPE", "disaster", "quake"),
    ("Magnitude 7.5 quake near Alaska; tsunami warning", "AMERICAS", "disaster", "quake"),
    ("Magnitude 6.8 quake rattles southern Mexico", "AMERICAS", "disaster", "quake"),
    ("Bus crash in Myanmar kills at least 24", "ASIA", "disaster", "warn"),
    ("Migrant boat capsizes off Mauritania coast", "AFRICA", "disaster", "boat"),
    ("Strongest El Nino on record set to peak", "WORLD", "disaster", "sun"),
    ("Extreme rain and rescues in Southern California", "AMERICAS", "disaster", "rain"),
    ("Sensex falls ahead of RBI policy decision", "INDIA", "business", "chart"),
    ("India GDP +7.9%; manufacturing PMI 55.7", "INDIA", "business", "chart"),
    ("US shuts United Fidelity Bank", "USA", "business", "bank"),
    ("Flipkart names Rohit Bhagat as new CEO", "INDIA", "business", "money"),
    ("German EV sales pass hybrids in November", "EUROPE", "business", "car"),
    ("South Korea unveils EV plan: 2m cars by 2030", "ASIA", "business", "car"),
    ("IndiaAI launches CATCH 2.0 for cancer care", "INDIA", "science", "chip"),
    ("Vijay Raghavan named Royal Society Foreign Sec.", "INDIA", "science", "book"),
    ("Gukesh draws Game 7 vs Sindarov in Geneva", "SPORT", "sport", "chess"),
    ("Gagan Narang set to lead Indian Olympic body", "SPORT", "sport", "medal"),
    ("Indian women boxers reach World Cup finals", "SPORT", "sport", "medal"),
    ("Atiqa Mir wins FIA Rising Stars - first Asian", "SPORT", "sport", "trophy"),
    ("Tanvi Sharma advances at Guwahati Masters", "SPORT", "sport", "trophy"),
    ("Haaland milestone as Man City win", "SPORT", "sport", "trophy"),
    ("Four tigers found dead in Maharashtra sanctuary", "INDIA", "culture", "paw"),
    ("KPK marks Anti-Corruption Day in five provinces", "INDONESIA", "culture", "gavel"),
]


def star_points(cx, cy, r_out, r_in, n=5):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_icon(d, kind, x, y, s, color):
    """Draw a tiny pictogram of size s inside a box at (x, y)."""
    if kind == "flag":
        d.line([x + 3, y + 1, x + 3, y + s - 1], fill=color, width=2)
        d.polygon([(x + 3, y + 2), (x + s - 1, y + 5), (x + 3, y + 9)], fill=color)
    elif kind == "burst":
        d.polygon(star_points(x + s / 2, y + s / 2, s / 2, s / 5, 8), fill=color)
    elif kind == "doc":
        d.rectangle([x + 3, y + 1, x + s - 3, y + s - 1], outline=color, width=2)
        for i, yy in enumerate([y + 6, y + 10, y + 14]):
            d.line([x + 6, yy, x + s - 6, yy], fill=color, width=2)
    elif kind == "rain":
        d.ellipse([x + 2, y + 2, x + s - 6, y + s - 8], fill=color)
        d.ellipse([x + 6, y + 1, x + s - 2, y + s - 9], fill=color)
        for xx in (x + 5, x + 11, x + 17):
            d.line([xx, y + s - 6, xx - 2, y + s - 1], fill=color, width=2)
    elif kind == "plane":
        d.polygon([(x + 1, y + s // 2), (x + s - 2, y + 2), (x + s - 6, y + s // 2),
                   (x + s - 2, y + s - 3)], fill=color)
    elif kind == "dome":
        d.pieslice([x + 3, y + 2, x + s - 3, y + s - 4], 180, 360, fill=color)
        d.rectangle([x + 2, y + s - 5, x + s - 2, y + s - 2], fill=color)
    elif kind == "chip":
        d.rectangle([x + 5, y + 5, x + s - 5, y + s - 5], outline=color, width=2)
        d.rectangle([x + 8, y + 8, x + s - 8, y + s - 8], fill=color)
        for xx in (x + 8, x + s // 2, x + s - 8):
            d.line([xx, y + 1, xx, y + 5], fill=color, width=2)
            d.line([xx, y + s - 5, xx, y + s - 1], fill=color, width=2)
    elif kind == "flood":
        for yy in (y + 5, y + 11, y + 17):
            pts = []
            for i in range(5):
                pts.append((x + 1 + i * (s - 2) / 4, yy + (3 if i % 2 else -3)))
            d.line(pts, fill=color, width=2, joint="curve")
    elif kind == "shake":
        d.ellipse([x + 1, y + 6, x + s // 2 + 1, y + s - 6], outline=color, width=2)
        d.ellipse([x + s // 2 - 1, y + 6, x + s - 1, y + s - 6], outline=color, width=2)
        d.line([x + 3, y + 4, x + s - 3, y + 4], fill=color, width=2)
    elif kind == "money":
        d.ellipse([x + 1, y + 1, x + s - 1, y + s - 1], outline=color, width=2)
        d.text((x + s // 2, y + s // 2), "$", font=font("DejaVuSans-Bold.ttf", s - 6),
               fill=color, anchor="mm")
    elif kind == "ship":
        d.polygon([(x + 2, y + s - 6), (x + s - 2, y + s - 6), (x + s - 5, y + s - 1),
                   (x + 5, y + s - 1)], fill=color)
        d.line([x + s // 2, y + 2, x + s // 2, y + s - 7], fill=color, width=2)
        d.polygon([(x + s // 2, y + 2), (x + s - 3, y + 8), (x + s // 2, y + 8)], fill=color)
    elif kind == "gavel":
        d.line([x + 3, y + s - 4, x + s - 3, y + 4], fill=color, width=3)
        d.rectangle([x + 2, y + 2, x + 10, y + 8], fill=color)
        d.line([x + 2, y + s - 2, x + s - 2, y + s - 2], fill=color, width=2)
    elif kind == "quake":
        pts = [(x + 1, y + s // 2), (x + 5, y + 3), (x + 9, y + s - 4),
               (x + 13, y + 4), (x + 17, y + s // 2 - 2), (x + s - 1, y + s // 2 + 2)]
        d.line(pts, fill=color, width=2, joint="curve")
        d.line([x + 4, y + s - 2, x + s - 4, y + s - 2], fill=color, width=2)
    elif kind == "warn":
        d.polygon([(x + s // 2, y + 1), (x + s - 1, y + s - 2), (x + 1, y + s - 2)],
                  outline=color, width=2)
        d.line([x + s // 2, y + 7, x + s // 2, y + 13], fill=color, width=2)
        d.point((x + s // 2, y + 16), fill=color)
    elif kind == "boat":
        d.polygon([(x + 2, y + s - 7), (x + s - 2, y + s - 7), (x + s - 5, y + s - 1),
                   (x + 5, y + s - 1)], fill=color)
        d.line([x + s // 2, y + 1, x + s // 2, y + s - 7], fill=color, width=2)
        d.polygon([(x + s // 2, y + 1), (x + s - 4, y + 10), (x + s // 2, y + 10)], fill=color)
        d.line([x + 1, y + s - 1, x + s - 1, y + s - 1], fill=color, width=2)
    elif kind == "sun":
        d.ellipse([x + 5, y + 5, x + s - 5, y + s - 5], fill=color)
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line([x + s / 2 + 9 * math.cos(r), y + s / 2 + 9 * math.sin(r),
                    x + s / 2 + 12 * math.cos(r), y + s / 2 + 12 * math.sin(r)],
                   fill=color, width=2)
    elif kind == "chart":
        d.line([x + 2, y + s - 2, x + s - 1, y + s - 2], fill=color, width=2)
        d.line([x + 2, y + s - 2, x + 2, y + 2], fill=color, width=2)
        for i, hh in enumerate((6, 11, 8, 14)):
            xx = x + 5 + i * 5
            d.rectangle([xx, y + s - 3 - hh, xx + 3, y + s - 3], fill=color)
    elif kind == "bank":
        d.polygon([(x + 1, y + 7), (x + s // 2, y + 1), (x + s - 1, y + 7)], fill=color)
        for xx in (x + 4, x + 9, x + 14):
            d.rectangle([xx, y + 9, xx + 2, y + s - 4], fill=color)
        d.rectangle([x + 2, y + s - 3, x + s - 2, y + s - 1], fill=color)
    elif kind == "car":
        d.rectangle([x + 1, y + 8, x + s - 1, y + 14], fill=color)
        d.polygon([(x + 4, y + 8), (x + 7, y + 3), (x + 14, y + 3), (x + 17, y + 8)], fill=color)
        d.ellipse([x + 3, y + 13, x + 7, y + 17], fill=INK)
        d.ellipse([x + 13, y + 13, x + 17, y + 17], fill=INK)
    elif kind == "book":
        d.rectangle([x + 3, y + 1, x + s - 3, y + s - 1], outline=color, width=2)
        d.line([x + 7, y + 1, x + 7, y + s - 1], fill=color, width=2)
        d.line([x + 10, y + 5, x + s - 6, y + 5], fill=color, width=1)
        d.line([x + 10, y + 9, x + s - 6, y + 9], fill=color, width=1)
    elif kind == "chess":
        d.ellipse([x + 6, y + 2, x + 14, y + 10], fill=color)
        d.polygon([(x + 4, y + 10), (x + 16, y + 10), (x + 18, y + s - 2), (x + 2, y + s - 2)],
                  fill=color)
    elif kind == "medal":
        d.polygon([(x + 6, y + 1), (x + 10, y + 1), (x + 13, y + 8), (x + 7, y + 8)], fill=color)
        d.ellipse([x + 4, y + 8, x + 16, y + s - 1], outline=color, width=2)
        d.polygon(star_points(x + 10, y + 13, 4, 2), fill=color)
    elif kind == "trophy":
        d.polygon([(x + 5, y + 2), (x + 15, y + 2), (x + 14, y + 9), (x + 11, y + 12),
                   (x + 11, y + 15), (x + 15, y + 15), (x + 15, y + 17), (x + 5, y + 17),
                   (x + 5, y + 15), (x + 9, y + 15), (x + 9, y + 12), (x + 6, y + 9)], fill=color)
        d.arc([x + 1, y + 3, x + 7, y + 10], 90, 270, fill=color, width=2)
        d.arc([x + 13, y + 3, x + 19, y + 10], 270, 90, fill=color, width=2)
    elif kind == "paw":
        d.ellipse([x + 7, y + 9, x + 13, y + 16], fill=color)
        for cx, cy in ((x + 4, y + 5), (x + 9, y + 3), (x + 14, y + 3), (x + 17, y + 6)):
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=color)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- Header ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    title = "FRIDAY 4 DECEMBER 2026"
    d.text((W // 2, 18), title, font=F_TITLE, fill=(255, 255, 255), anchor="ma")
    sub = "THE WORLD IN ONE DAY  \u2022  43 STORIES FROM EVERY REGION"
    d.text((W // 2, 84), sub, font=F_SUB, fill=GOLD, anchor="ma")

    # ---- Hero row: 3 biggest stories ----
    hx, hy, hw, hh = 16, 132, 320, 104
    gap = 8
    for i, (region, cat, head, subline) in enumerate(HERO):
        x = hx + i * (hw + gap)
        color = CAT[cat]
        d.rounded_rectangle([x, hy, x + hw, hy + hh], radius=10, fill=CARD,
                            outline=BORDER, width=1)
        d.rounded_rectangle([x, hy, x + hw, hy + 8], radius=4, fill=color)
        d.text((x + 14, hy + 16), region, font=F_TAG, fill=color)
        d.text((x + hw - 14, hy + 16), "TOP STORY", font=F_TAG, fill=MUTED, anchor="ra")
        lines = wrap(d, head, F_HERO_H, hw - 28)
        y = hy + 36
        for ln in lines[:2]:
            d.text((x + 14, y), ln, font=F_HERO_H, fill=INK)
            y += 24
        d.text((x + 14, hy + hh - 24), subline, font=F_HERO_S, fill=MUTED)

    # ---- Grid: 5 cols x 8 rows = 40 stories ----
    gx, gy = 16, 244
    tw, th, tgap = 192, 84, 6
    for idx, (head, region, cat, icon) in enumerate(STORIES):
        col, row = idx % 5, idx // 5
        x = gx + col * (tw + tgap)
        y = gy + row * (th + tgap)
        color = CAT[cat]
        d.rounded_rectangle([x, y, x + tw, y + th], radius=8, fill=CARD,
                            outline=BORDER, width=1)
        d.rectangle([x, y, x + 4, y + th], fill=color)
        draw_icon(d, icon, x + 10, y + 8, 20, color)
        tag_w = d.textlength(region, font=F_TAG)
        d.text((x + tw - 8, y + 12), region, font=F_TAG, fill=color, anchor="ra")
        lines = wrap(d, head, F_HEAD, tw - 16)
        ly = y + 29
        for ln in lines[:3]:
            d.text((x + 8, ly), ln, font=F_HEAD, fill=INK)
            ly += 16

    # ---- Footer ----
    fy = 968
    d.line([16, fy - 4, W - 16, fy - 4], fill=BORDER, width=1)
    foot = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 The Hindu \u00b7 Al Jazeera \u00b7 UN News \u00b7 "
            "Hindustan Times \u2014 every story first reported on Friday 4 December 2026.")
    d.text((W // 2, fy + 4), foot, font=F_FOOT, fill=MUTED, anchor="ma")
    d.text((W // 2, fy + 24), "One day. One image. The world, 4 December 2026.",
           font=F_FOOT, fill=MUTED, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
