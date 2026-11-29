#!/usr/bin/env python3
"""Render entry.png: one-image summary of the world news of Saturday 28 November 2026.

Deterministic: fixed palette, fixed fonts, fixed layout, no timestamps, no
randomness. Running it twice must produce byte-identical output.
Usage: python3 tools/render.py  (writes entry.png next to the repo root)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 33, 61)
NAVY = (16, 27, 46)
RED = (178, 34, 34)
GOLD = (201, 138, 28)
MUTED = (90, 96, 110)
CARD = (255, 255, 255)
BORDER = (214, 208, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_SUB = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 20)
F_SRC = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 17)
F_NUM = font("DejaVuSans-Bold.ttf", 26)

# (tag, accent colour, headline, detail, source, glyph)
STORIES = [
    ("AFGHANISTAN", (178, 34, 34), "School blast kills 7 in Kunar",
     "Explosives depot beside a middle school explodes; about 97 hurt, toll may rise.",
     "AP / Reuters", "burst"),
    ("UKRAINE WAR", (29, 78, 137), "Record drone night over Russia",
     "Moscow claims 1,246 Ukrainian drones downed; Kyiv proposes a Black Sea ceasefire.",
     "Reuters / RFE-RL", "drone"),
    ("GAZA", (178, 34, 34), "Strike kills two MSF medics",
     "Two aid workers killed outside a Gaza City clinic; 17 MSF staff now dead in Gaza.",
     "Medecins Sans Frontieres", "cross"),
    ("TAIWAN", (29, 78, 137), "Taiwan votes as jets circle",
     "Local elections and a nuclear referendum held as China sends 33 warplanes, 8 ships.",
     "The Hindu", "ballot"),
    ("AUSTRALIA", (46, 125, 87), "Victoria turns conservative",
     "Landslide win ends 12 years of Labor rule in Australia's second-biggest state.",
     "Reports, 28 Nov", "columns"),
    ("GERMANY", (46, 125, 87), "Record \u20ac556bn budget passes",
     "Bundestag approves the 2027 budget 317-260, with \u20ac210.4bn in new borrowing.",
     "Reports, 28 Nov", "bars"),
    ("KENYA", (122, 63, 120), "Cult leader guilty over 123 deaths",
     "Paul Mackenzie convicted of manslaughter of followers told to fast to death.",
     "Court, Mombasa", "gavel"),
    ("SAUDI ARABIA", (201, 138, 28), "Missile aimed at Riyadh stopped",
     "Saudi defences intercept a Houthi cruise missile, the third weapon type in 72 hours.",
     "Saudi-led coalition", "shield"),
]

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def glyph(draw, kind, cx, cy, r, colour):
    """Simple white pictogram inside a coloured disc centred at (cx, cy)."""
    if kind == "burst":
        pts = []
        import math
        for i in range(16):
            ang = math.pi * i / 8
            rad = r * 0.95 if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=(255, 255, 255))
        draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                     fill=colour)
    elif kind == "drone":
        draw.ellipse([cx - r * 0.28, cy - r * 0.22, cx + r * 0.28, cy + r * 0.22],
                     fill=(255, 255, 255))
        for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            ex, ey = cx + sx * r * 0.8, cy + sy * r * 0.6
            draw.line([cx, cy, ex, ey], fill=(255, 255, 255), width=4)
            draw.line([ex - r * 0.35, ey, ex + r * 0.35, ey],
                      fill=(255, 255, 255), width=4)
    elif kind == "cross":
        t = r * 0.34
        draw.rectangle([cx - t, cy - r * 0.8, cx + t, cy + r * 0.8], fill=(255, 255, 255))
        draw.rectangle([cx - r * 0.8, cy - t, cx + r * 0.8, cy + t], fill=(255, 255, 255))
    elif kind == "ballot":
        draw.rectangle([cx - r * 0.7, cy - r * 0.35, cx + r * 0.7, cy + r * 0.8],
                       outline=(255, 255, 255), width=5)
        draw.line([cx - r * 0.7, cy - r * 0.35, cx + r * 0.7, cy - r * 0.35],
                  fill=(255, 255, 255), width=5)
        draw.line([cx - r * 0.55, cy + r * 0.1, cx - r * 0.1, cy + r * 0.55,
                   cx + r * 0.65, cy - r * 0.45], fill=(255, 255, 255), width=6)
    elif kind == "columns":
        draw.rectangle([cx - r * 0.8, cy - r * 0.75, cx + r * 0.8, cy - r * 0.5],
                       fill=(255, 255, 255))
        for i in (-1, 0, 1):
            x = cx + i * r * 0.55
            draw.rectangle([x - r * 0.12, cy - r * 0.45, x + r * 0.12, cy + r * 0.55],
                           fill=(255, 255, 255))
        draw.rectangle([cx - r * 0.8, cy + r * 0.55, cx + r * 0.8, cy + r * 0.75],
                       fill=(255, 255, 255))
    elif kind == "bars":
        for i, h in enumerate((0.45, 0.75, 1.0)):
            x0 = cx - r * 0.75 + i * r * 0.55
            draw.rectangle([x0, cy + r * 0.7 - r * 1.3 * h, x0 + r * 0.38,
                            cy + r * 0.7], fill=(255, 255, 255))
    elif kind == "gavel":
        draw.line([cx - r * 0.6, cy + r * 0.6, cx + r * 0.6, cy - r * 0.6],
                  fill=(255, 255, 255), width=7)
        draw.line([cx - r * 0.15, cy - r * 0.75, cx + r * 0.75, cy + r * 0.15],
                  fill=(255, 255, 255), width=12)
        draw.line([cx - r * 0.85, cy + r * 0.55, cx - r * 0.05, cy + r * 0.85],
                  fill=(255, 255, 255), width=7)
    elif kind == "shield":
        pts = [(cx, cy - r * 0.85), (cx + r * 0.8, cy - r * 0.5),
               (cx + r * 0.8, cy + r * 0.1), (cx, cy + r * 0.85),
               (cx - r * 0.8, cy + r * 0.1), (cx - r * 0.8, cy - r * 0.5)]
        draw.polygon(pts, outline=(255, 255, 255), width=5)
        draw.line([cx - r * 0.4, cy, cx - r * 0.05, cy + r * 0.35,
                   cx + r * 0.5, cy - r * 0.35], fill=(255, 255, 255), width=6)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    # small globe motif: circle + meridians
    gx, gy, gr = 62, 74, 42
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=3)
    d.ellipse([gx - gr * 0.45, gy - gr, gx + gr * 0.45, gy + gr], outline=GOLD, width=2)
    d.line([gx - gr, gy, gx + gr, gy], fill=GOLD, width=2)
    d.line([gx, gy - gr, gx, gy + gr], fill=GOLD, width=2)
    d.text((122, 26), "THE WORLD IN ONE IMAGE", font=F_TITLE, fill=(255, 255, 255))
    d.text((122, 92), "SATURDAY, 28 NOVEMBER 2026", font=F_DATE, fill=(216, 164, 65))
    d.text((W - 330, 100), "8 stories  -  1 day", font=F_SUB, fill=(180, 190, 205))

    # ---- story grid: 2 columns x 4 rows ----
    margin, gutter = 24, 16
    top, bottom = 170, H - 52
    cw = (W - 2 * margin - gutter) // 2
    ch = (bottom - top - 3 * gutter) // 4
    for i, (tag, accent, head, body, src, kind) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gutter)
        y0 = top + row * (ch + gutter)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=BORDER, width=2)
        d.rectangle([x0, y0, x0 + 8, y1], fill=accent)
        # pictogram disc, right side
        cx, cy, r = x1 - 52, y0 + 46, 34
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=accent)
        glyph(d, kind, cx, cy, r, accent)
        d.text((x0 + 22, y0 + 14), tag, font=F_TAG, fill=accent)
        # headline, up to 2 lines, text width stops before the disc
        hl = wrap(d, head, F_HEAD, cw - 22 - 92)
        hy = y0 + 44
        for ln in hl[:2]:
            d.text((x0 + 22, hy), ln, font=F_HEAD, fill=INK)
            hy += 32
        # body, up to 2 lines, full width
        bl = wrap(d, body, F_BODY, cw - 44)
        by = y0 + 44 + 32 * len(hl[:2]) + 2
        for ln in bl[:2]:
            d.text((x0 + 22, by), ln, font=F_BODY, fill=(52, 60, 74))
            by += 25
        d.text((x0 + 22, y1 - 26), "Source: " + src, font=F_SRC, fill=MUTED)

    # ---- footer ----
    d.text((margin, H - 42),
           "Events of 28 November 2026  |  Sources: AP, Reuters, MSF, The Hindu, SCMP, Japan Times",
           font=F_FOOT, fill=MUTED)
    out = os.path.join(ROOT, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
