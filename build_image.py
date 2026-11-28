#!/usr/bin/env python3
"""Build the front page image for news-image-20261128.

Draws a newspaper front page ("The World Ledger") summing up the world
news of Saturday 28 November 2026. All art is drawn programmatically
with PIL; no photos, no copied artwork, no real logos.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
RED = (163, 22, 33)
GREY = (90, 88, 80)
RULE = (180, 174, 158)
SKY = (168, 205, 232)
SMOKE = (120, 118, 112)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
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


def text_block(draw, x, y, lines, fnt, fill, spacing=4):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, label, fnt):
    draw.text((x, y), label, font=fnt, fill=RED)
    return y + fnt.size + 2


# ---------------------------------------------------------------- icons
def icon_ballot(d, x, y, s):
    # ballot box with a ticked slip
    d.rectangle([x, y + s * 0.45, x + s, y + s], fill=NAVY)
    d.rectangle([x + s * 0.1, y + s * 0.55, x + s * 0.9, y + s * 0.62],
                fill=(255, 255, 255))
    d.polygon([(x + s * 0.3, y), (x + s * 0.75, y + s * 0.1),
               (x + s * 0.6, y + s * 0.5), (x + s * 0.15, y + s * 0.4)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + s * 0.3, y + s * 0.22), (x + s * 0.42, y + s * 0.34),
            (x + s * 0.62, y + s * 0.12)], fill=RED, width=4)


def icon_drone(d, x, y, s):
    cx, cy = x + s / 2, y + s / 2
    d.rectangle([x + s * 0.3, cy - s * 0.08, x + s * 0.7, cy + s * 0.08],
                fill=INK)
    d.rectangle([cx - s * 0.06, cy - s * 0.18, cx + s * 0.06, cy + s * 0.18],
                fill=INK)
    for px, py in [(x + s * 0.15, y + s * 0.15), (x + s * 0.85, y + s * 0.15),
                   (x + s * 0.15, y + s * 0.85), (x + s * 0.85, y + s * 0.85)]:
        d.ellipse([px - s * 0.14, py - s * 0.05, px + s * 0.14, py + s * 0.05],
                  fill=GREY)
        d.line([px, py, cx, cy], fill=INK, width=3)


def icon_parliament(d, x, y, s):
    d.polygon([(x, y + s * 0.45), (x + s / 2, y + s * 0.1),
               (x + s, y + s * 0.45)], fill=NAVY)
    d.rectangle([x + s * 0.08, y + s * 0.45, x + s * 0.92, y + s * 0.55],
                fill=NAVY)
    for i in range(4):
        cx = x + s * (0.2 + i * 0.2)
        d.rectangle([cx - s * 0.05, y + s * 0.55, cx + s * 0.05, y + s * 0.88],
                    fill=NAVY)
    d.rectangle([x, y + s * 0.88, x + s, y + s], fill=NAVY)


def icon_cross(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], fill=(255, 255, 255), outline=RED, width=4)
    d.rectangle([x + s * 0.42, y + s * 0.2, x + s * 0.58, y + s * 0.8],
                fill=RED)
    d.rectangle([x + s * 0.2, y + s * 0.42, x + s * 0.8, y + s * 0.58],
                fill=RED)


def icon_shield(d, x, y, s):
    d.polygon([(x + s * 0.1, y + s * 0.05), (x + s * 0.9, y + s * 0.05),
               (x + s * 0.9, y + s * 0.55), (x + s * 0.5, y + s * 0.95),
               (x + s * 0.1, y + s * 0.55)], fill=NAVY)
    d.polygon([(x + s * 0.5, y + s * 0.2), (x + s * 0.62, y + s * 0.32),
               (x + s * 0.62, y + s * 0.55), (x + s * 0.5, y + s * 0.72),
               (x + s * 0.38, y + s * 0.55), (x + s * 0.38, y + s * 0.32)],
              fill=(255, 255, 255))


def icon_gavel(d, x, y, s):
    # gavel head and handle, drawn as thick diagonal strokes
    d.line([(x + s * 0.12, y + s * 0.22), (x + s * 0.58, y + s * 0.62)],
           fill=INK, width=14)
    d.line([(x + s * 0.42, y + s * 0.5), (x + s * 0.88, y + s * 0.88)],
           fill=INK, width=9)
    d.rectangle([x + s * 0.05, y + s * 0.88, x + s * 0.95, y + s * 0.97],
                fill=NAVY)


def icon_rugby(d, x, y, s):
    # rugby ball: brown ellipse with two white stripes, tilted 45 degrees
    import math
    cx, cy = x + s / 2, y + s / 2
    a, b = s * 0.46, s * 0.26
    ang = math.radians(45)
    pts = []
    for i in range(40):
        t = 2 * math.pi * i / 40
        px, py = a * math.cos(t), b * math.sin(t)
        pts.append((cx + px * math.cos(ang) - py * math.sin(ang),
                    cy + px * math.sin(ang) + py * math.cos(ang)))
    d.polygon(pts, fill=(122, 72, 32))
    # white stripes across the short axis
    for f in (-0.45, 0.45):
        mx, my = cx + f * a * math.cos(ang), cy + f * a * math.sin(ang)
        dx, dy = -math.sin(ang), math.cos(ang)
        d.line([(mx - b * 0.9 * dx, my - b * 0.9 * dy),
                (mx + b * 0.9 * dx, my + b * 0.9 * dy)],
               fill=(255, 255, 255), width=4)


def icon_blast(d, x, y, s):
    cx, cy = x + s / 2, y + s / 2
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = s * 0.48 if i % 2 == 0 else s * 0.22
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(232, 120, 30))
    d.ellipse([cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14],
              fill=(255, 220, 90))


def icon_chart(d, x, y, s):
    d.line([(x + s * 0.05, y + s * 0.9), (x + s * 0.95, y + s * 0.9)],
           fill=INK, width=3)
    pts = [(x + s * 0.08, y + s * 0.7), (x + s * 0.3, y + s * 0.55),
           (x + s * 0.5, y + s * 0.62), (x + s * 0.72, y + s * 0.35),
           (x + s * 0.92, y + s * 0.15)]
    d.line(pts, fill=RED, width=5, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)


def lead_art(d, x, y, w, h):
    """School building with a smoke plume: flat illustration."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # distant hills
    d.polygon([(x, y + h), (x, y + h * 0.72), (x + w * 0.45, y + h * 0.6),
               (x + w, y + h * 0.78), (x + w, y + h)], fill=(150, 178, 140))
    # sun
    d.ellipse([x + w * 0.78, y + h * 0.08, x + w * 0.92, y + h * 0.22],
              fill=(255, 214, 90))
    # school building
    bx, by = x + w * 0.08, y + h * 0.52
    bw, bh = w * 0.56, h * 0.38
    d.rectangle([bx, by, bx + bw, by + bh], fill=(214, 196, 160))
    d.polygon([(bx - w * 0.03, by), (bx + bw / 2, by - h * 0.14),
               (bx + bw + w * 0.03, by)], fill=RED)
    d.rectangle([bx + bw * 0.42, by + bh * 0.55, bx + bw * 0.58, by + bh],
                fill=(90, 60, 40))
    for i in range(4):
        wx = bx + bw * (0.08 + i * 0.22)
        d.rectangle([wx, by + bh * 0.18, wx + bw * 0.12, by + bh * 0.45],
                    fill=(120, 170, 205), outline=INK)
    # flag on roof
    d.line([bx + bw / 2, by - h * 0.14, bx + bw / 2, by - h * 0.3],
           fill=INK, width=3)
    d.polygon([(bx + bw / 2, by - h * 0.3), (bx + bw / 2 + w * 0.09,
               by - h * 0.26), (bx + bw / 2, by - h * 0.22)], fill=NAVY)
    # smoke plume rising from the depot behind the school
    sx = x + w * 0.78
    for r, dx, dy in [(30, 0, 0.62), (38, -8, 0.48), (44, -18, 0.32),
                      (50, -30, 0.16), (54, -44, 0.02)]:
        d.ellipse([sx + dx - r, y + h * dy, sx + dx + r,
                   y + h * dy + r * 1.15], fill=SMOKE)
    # blast glow at depot base, at ground level
    d.ellipse([sx - 24, y + h * 0.74, sx + 24, y + h * 0.9],
              fill=(232, 120, 30))
    d.ellipse([sx - 11, y + h * 0.78, sx + 11, y + h * 0.9],
              fill=(255, 220, 90))
    # ground
    d.rectangle([x, y + h * 0.9, x + w, y + h], fill=(120, 140, 100))


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((W / 2, 14), "THE WORLD LEDGER", font=font(SERIF_B, 62),
           fill=(255, 255, 255), anchor="ma")
    d.text((W / 2, 84), "SATURDAY 28 NOVEMBER 2026",
           font=font(SANS_B, 26), fill=(255, 214, 90), anchor="ma")
    d.line([mx, 126, W - mx, 126], fill=INK, width=2)

    # ---- lead story ----
    ly = 140
    lead_art(d, mx, ly, 400, 268)
    tx = mx + 424
    y = kicker(d, tx, ly + 2, "AFGHANISTAN  ·  DISASTER", font(SANS_B, 19))
    head = wrap(d, "Blast beside school kills seven pupils",
                font(SERIF_B, 44), W - mx - tx)
    y = text_block(d, tx, y, head, font(SERIF_B, 44), INK, spacing=2)
    y += 6
    stand = wrap(d, "An explosion at a depot storing mining explosives "
                    "beside a middle school in Asadabad, Kunar, killed "
                    "seven students and hurt nearly 100. Officials blame "
                    "negligence at the depot.",
                 font(SANS, 21), W - mx - tx)
    text_block(d, tx, y, stand, font(SANS, 21), INK, spacing=3)

    # ---- grid of stories ----
    gy = 436
    d.line([mx, gy - 12, W - mx, gy - 12], fill=RULE, width=2)
    stories = [
        ("TAIWAN  ·  ELECTION", "Taiwan votes as China sends warplanes",
         "Local polls in 22 cities and counties, plus a vote on restarting "
         "nuclear power, as 33 Chinese warplanes fly near the island.",
         icon_ballot),
        ("UKRAINE  ·  WAR", "Russia claims record drone haul; Kyiv offers truce",
         "Moscow says it downed 1,246 drones overnight. Kyiv proposes a "
         "Black Sea ceasefire to let grain ships sail.",
         icon_drone),
        ("AUSTRALIA  ·  POLITICS", "Labor loses Victoria after 12 years",
         "Premier Ben Carroll concedes. Liberal Jess Wilson becomes the "
         "state's first popularly elected woman premier.",
         icon_parliament),
        ("SPAIN  ·  ELECTION", "Spain votes tomorrow as right leads polls",
         "Snap election: conservatives ahead of PM Sánchez's Socialists, "
         "with far-right Vox in third place.",
         icon_ballot),
        ("GAZA  ·  CONFLICT", "Israeli strike kills two MSF staff",
         "The army confirms the Gaza City strike that killed two guards "
         "of the medical charity Doctors Without Borders.",
         icon_cross),
        ("GULF  ·  CONFLICT", "Missile over Riyadh shot down; US stops ship",
         "Saudi defences destroy a Houthi cruise missile. US forces "
         "disable a ship it says tried to break the Iran blockade.",
         icon_shield),
        ("KENYA  ·  JUSTICE", "Cult leader guilty over 123 deaths",
         "Paul Mackenzie convicted of manslaughter after telling his "
         "followers to fast to death in Shakahola forest.",
         icon_gavel),
        ("MYANMAR  ·  CONFLICT", "Airstrike on wedding kills about 20",
         "Witnesses say a venue was hit in Myanmar, as the war's toll "
         "on civilians keeps growing.",
         icon_blast),
    ]
    col_w = (W - 2 * mx - 24) // 2
    row_h = 108
    for i, (kick, head, stand, icon) in enumerate(stories):
        col = i % 2
        row = i // 2
        cx = mx + col * (col_w + 24)
        cy = gy + row * row_h
        if row > 0:
            d.line([mx, cy - 8, W - mx, cy - 8], fill=RULE, width=1)
        icon(d, cx, cy + 6, 72)
        tx2 = cx + 84
        y2 = kicker(d, tx2, cy, kick, font(SANS_B, 15))
        hlines = wrap(d, head, font(SANS_B, 20), col_w - 84)
        y2 = text_block(d, tx2, y2, hlines, font(SANS_B, 20), INK, spacing=1)
        slines = wrap(d, stand, font(SANS, 15), col_w - 84)
        text_block(d, tx2, y2, slines, font(SANS, 15), (60, 58, 50),
                   spacing=1)

    # ---- bottom strip ----
    by = gy + 4 * row_h + 6
    d.rectangle([mx, by, W - mx, by + 118], fill=(235, 229, 210))
    d.line([mx, by, W - mx, by], fill=NAVY, width=3)
    strip_w = (W - 2 * mx - 24) // 2
    items = [
        ("MARKETS & TECH",
         "Stocks rebound: S&P 500 +1.6%, Nasdaq +2.3% as AI fears ease. "
         "OpenAI countersues Apple over trade secrets and suppliers.",
         icon_chart),
        ("SCIENCE & SPORT",
         "Denisovan remains found in China; Uganda starts Africa's first "
         "Ebola mRNA vaccine trial. Wales beat Japan 40–10 at Twickenham.",
         icon_rugby),
    ]
    for i, (kick, txt, icon) in enumerate(items):
        sx = mx + 10 + i * (strip_w + 24)
        icon(d, sx, by + 12, 56)
        y3 = kicker(d, sx + 66, by + 10, kick, font(SANS_B, 15))
        tlines = wrap(d, txt, font(SANS, 15), strip_w - 76)
        text_block(d, sx + 66, y3, tlines, font(SANS, 15), INK, spacing=2)

    # ---- footer ----
    d.text((W / 2, H - 26), "The World Ledger  ·  One day, one page  ·  "
           "All stories first reported on Saturday 28 November 2026",
           font=font(SANS, 14), fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size)
