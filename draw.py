#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (1024x1024, supersampled x2)."""

from PIL import Image, ImageDraw, ImageFont

# =====================================================================
# === STAGE-2 SWAP BLOCK: all story text lives here. Edit and rerun. ===
# =====================================================================
DATE_LINE = "Thursday, 3 December 2026"
MASTHEAD = "THE WORLD TODAY"
KICKER = "WORLD NEWS  ·  DAILY BRIEFING"
EDITION = "Morning edition"
FOOTER = "Compiled from wire reports  ·  Thursday, 3 December 2026"

LEAD = {
    "tag": "ASIA · DIPLOMACY",
    "headline": "Kim Jong Un ends historic China visit",
    "facts": [
        "First North Korean state visit to China in 44 years",
        "Xi hails “important consensus” after Beijing summit",
        "Toured Tianjin, then took the train home Thursday",
    ],
    "stat_big": "44",
    "stat_small": "years since the last\nsuch state visit",
}

CARDS = [
    {
        "tag": "CLIMATE · SCIENCE",
        "headline": "November breaks the 2°C barrier",
        "fact": "2.05°C above pre-industrial levels (Copernicus); 15 days at or above 2°C.",
        "accent": (176, 42, 30),
        "icon": "thermo",
    },
    {
        "tag": "EUROPE · WAR",
        "headline": "Ukraine toll rises to 21",
        "fact": "Kyiv: 10 killed, 50+ injured; German embassy hit. Kyiv pleads for air defences.",
        "accent": (70, 90, 120),
        "icon": "drone",
    },
    {
        "tag": "SOUTH ASIA · POLITICS",
        "headline": "India votes on bigger parliament",
        "fact": "Vote today after debate past midnight: 850 seats, 33% women's quota.",
        "accent": (198, 110, 30),
        "icon": "dome",
    },
    {
        "tag": "MIDDLE EAST · ENERGY",
        "headline": "Hormuz mines push oil above $96",
        "fact": "Five tankers hit mines in two days; Brent $96.30, Gulf flows ~9m barrels a day.",
        "accent": (20, 110, 105),
        "icon": "tanker",
    },
]

BRIEF = {
    "tag": "ASIA-PACIFIC · ECONOMY",
    "headline": "Japan services growth slows",
    "fact": "Services PMI eased to 50.9 in November, a six-month low (S&P Global).",
    "accent": (90, 70, 150),
    "icon": "chart",
}
# ========================= END STAGE-2 SWAP BLOCK =========================

S = 2  # supersample factor
W = H = 1024 * S

BG = (250, 247, 242)
INK = (26, 24, 22)
MUTED = (92, 86, 78)
RED = (176, 42, 30)
CARD_BG = (255, 255, 255)
CARD_LINE = (222, 214, 200)
BODY = (44, 40, 36)

F_SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
F_SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS_XB = "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size * S))


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(draw, t, f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def tracked(draw, x, y, s, f, fill, tracking=3):
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill)
        x += text_w(draw, ch, f) + tracking * S
    return x


# ---------------- pictograms (final-px coords, scaled by S) ----------------
def icon_train(d, x, y, w, h):
    sky = (238, 232, 222)
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=10 * S, fill=sky)
    d.ellipse([(x + w - 74) * S, (y + 20) * S, (x + w - 28) * S, (y + 66) * S], fill=RED)
    base = y + h - 52
    for bx, bw, bh in [(16, 32, 60), (54, 24, 40), (148, 28, 52), (192, 22, 36), (234, 34, 66)]:
        d.rectangle([(x + bx) * S, (base - bh) * S, (x + bx + bw) * S, base * S], fill=(196, 186, 168))
    d.rectangle([x * S, base * S, (x + w) * S, (y + h) * S], fill=(216, 206, 188))
    tx, ty, tw, th = x + 28, base - 32, w - 56, 28
    d.rounded_rectangle([tx * S, ty * S, (tx + tw) * S, (ty + th) * S], radius=8 * S, fill=(40, 48, 64))
    for i in range(6):
        wx = tx + 11 + i * ((tw - 22) // 6)
        d.rounded_rectangle([wx * S, (ty + 6) * S, (wx + 21) * S, (ty + 16) * S], radius=2 * S, fill=(250, 240, 200))
    d.rectangle([tx * S, (ty + th - 5) * S, (tx + tw) * S, (ty + th) * S], fill=RED)
    for cx in (tx + 24, tx + tw - 24):
        d.ellipse([(cx - 6) * S, (ty + th - 2) * S, (cx + 6) * S, (ty + th + 10) * S], fill=INK)


def icon_thermo(d, x, y, w, h, col):
    cx = x + w // 2
    top, bot = y + 6, y + h - 24
    d.rounded_rectangle([(cx - 10) * S, top * S, (cx + 10) * S, bot * S], radius=10 * S, outline=INK, width=3 * S)
    d.ellipse([(cx - 18) * S, (bot - 8) * S, (cx + 18) * S, (bot + 28) * S], outline=INK, width=3 * S, fill=(255, 255, 255))
    d.ellipse([(cx - 12) * S, (bot - 2) * S, (cx + 12) * S, (bot + 22) * S], fill=col)
    d.rectangle([(cx - 5) * S, (top + 12) * S, (cx + 5) * S, (bot + 4) * S], fill=col)
    for i, t in enumerate(range(top + 16, bot - 4, 13)):
        ln = 11 if i % 2 == 0 else 6
        d.line([(cx + 13) * S, t * S, (cx + 13 + ln) * S, t * S], fill=MUTED, width=2 * S)


def icon_drone(d, x, y, w, h, col):
    cx, cy = x + w // 2, y + h // 2
    for dx, dy in [(-24, -14), (24, -14), (-24, 14), (24, 14)]:
        d.line([cx * S, cy * S, (cx + dx) * S, (cy + dy) * S], fill=col, width=4 * S)
        d.ellipse([(cx + dx - 10) * S, (cy + dy - 4) * S, (cx + dx + 10) * S, (cy + dy + 4) * S], outline=col, width=3 * S)
    d.rounded_rectangle([(cx - 12) * S, (cy - 8) * S, (cx + 12) * S, (cy + 8) * S], radius=5 * S, fill=col)
    d.ellipse([(cx - 4) * S, (cy - 4) * S, (cx + 4) * S, (cy + 4) * S], fill=(255, 255, 255))


def icon_dome(d, x, y, w, h, col):
    cx = x + w // 2
    base = y + h - 8
    d.pieslice([(cx - 28) * S, (y + 4) * S, (cx + 28) * S, (y + 60) * S], 180, 360, fill=col)
    d.rectangle([(cx - 3) * S, (y - 2) * S, (cx + 3) * S, (y + 8) * S], fill=col)
    d.ellipse([(cx - 5) * S, (y - 10) * S, (cx + 5) * S, (y - 1) * S], fill=col)
    for i in range(-2, 3):
        d.rectangle([(cx + i * 13 - 3) * S, (y + 34) * S, (cx + i * 13 + 3) * S, (base - 8) * S], fill=col)
    d.rectangle([(cx - 36) * S, (base - 8) * S, (cx + 36) * S, base * S], fill=col)


def icon_tanker(d, x, y, w, h, col):
    base = y + h - 14
    d.polygon([(x + 4) * S, (base - 20) * S, (x + w - 4) * S, (base - 20) * S,
               (x + w - 16) * S, base * S, (x + 16) * S, base * S], fill=col)
    d.rectangle([(x + 14) * S, (base - 31) * S, (x + 40) * S, (base - 20) * S], fill=col)
    d.rectangle([(x + w - 32) * S, (base - 37) * S, (x + w - 13) * S, (base - 20) * S], fill=col)
    for i in range(4):
        wx = x + 8 + i * 21
        d.arc([wx * S, (base + 1) * S, (wx + 19) * S, (base + 10) * S], 0, 180, fill=col, width=3 * S)
    dx = x + w // 2
    d.polygon([(dx - 7) * S, (y + 20) * S, (dx + 7) * S, (y + 20) * S, dx * S, (y + 2) * S], fill=INK)
    d.ellipse([(dx - 8) * S, (y + 16) * S, (dx + 8) * S, (y + 32) * S], fill=INK)


def icon_chart(d, x, y, w, h, col):
    base = y + h - 8
    heights = [40, 48, 44, 30]
    bw = 13
    for i, bh in enumerate(heights):
        bx = x + 6 + i * (bw + 7)
        d.rectangle([bx * S, (base - bh) * S, (bx + bw) * S, base * S], fill=col)
    pts = [(x + 12 + i * 20, base - heights[i] - 7) for i in range(4)]
    d.line([(px * S, py * S) for px, py in pts], fill=RED, width=4 * S)
    for px, py in pts:
        d.ellipse([(px - 4) * S, (py - 4) * S, (px + 4) * S, (py + 4) * S], fill=RED)
    d.line([(x + 1) * S, base * S, (x + w - 1) * S, base * S], fill=INK, width=3 * S)


ICONS = {"thermo": icon_thermo, "drone": icon_drone, "dome": icon_dome,
         "tanker": icon_tanker, "chart": icon_chart}


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 48

    # ---------- masthead ----------
    f_kick = font(F_SANS_XB, 17)
    tracked(d, M * S, 32 * S, KICKER, f_kick, RED, tracking=4)
    f_ed = font(F_SANS_BOLD, 19)
    d.text(((1024 - M) * S - text_w(d, EDITION, f_ed), 30 * S), EDITION, font=f_ed, fill=MUTED)

    f_mast = font(F_SERIF_BLACK, 64)
    d.text(((1024 * S - text_w(d, MASTHEAD, f_mast)) / 2, 54 * S), MASTHEAD, font=f_mast, fill=INK)

    f_date = font(F_SANS_BOLD, 25)
    d.text(((1024 * S - text_w(d, DATE_LINE, f_date)) / 2, 134 * S), DATE_LINE, font=f_date, fill=INK)

    d.rectangle([M * S, 174 * S, (1024 - M) * S, 178 * S], fill=INK)
    d.rectangle([M * S, 182 * S, (1024 - M) * S, 183.5 * S], fill=INK)

    # ---------- lead ----------
    ly = 202
    f_tag = font(F_SANS_XB, 18)
    tracked(d, M * S, ly * S, LEAD["tag"], f_tag, RED, tracking=3)
    f_lead_h = font(F_SERIF_BLACK, 52)
    hy = ly + 30
    for line in wrap(d, LEAD["headline"], f_lead_h, 612 * S):
        d.text((M * S, hy * S), line, font=f_lead_h, fill=INK)
        hy += 60
    f_fact = font(F_SANS, 23.5)
    fy = hy + 12
    for fact in LEAD["facts"]:
        d.ellipse([(M + 2) * S, (fy + 9) * S, (M + 9) * S, (fy + 16) * S], fill=RED)
        lines = wrap(d, fact, f_fact, 600 * S)
        for j, line in enumerate(lines):
            d.text(((M + 22) * S, (fy + j * 29) * S), line, font=f_fact, fill=BODY)
        fy += 29 * len(lines) + 9

    px, py, pw, ph = 692, 202, 284, 168
    icon_train(d, px, py, pw, ph)
    f_stat = font(F_SERIF_BLACK, 66)
    d.text(((px + pw / 2) * S - text_w(d, LEAD["stat_big"], f_stat) / 2, (py + ph + 4) * S),
           LEAD["stat_big"], font=f_stat, fill=RED)
    f_ss = font(F_SANS_BOLD, 19)
    for i, line in enumerate(LEAD["stat_small"].split("\n")):
        d.text(((px + pw / 2) * S - text_w(d, line, f_ss) / 2, (py + ph + 80 + i * 24) * S),
               line, font=f_ss, fill=MUTED)

    lead_bottom = max(fy, py + ph + 128) + 8
    d.rectangle([M * S, lead_bottom * S, (1024 - M) * S, (lead_bottom + 1.5) * S], fill=CARD_LINE)

    # ---------- 2x2 cards ----------
    gy = lead_bottom + 14
    gap = 16
    cw = (1024 - 2 * M - gap) // 2
    chh = 162
    f_card_h = font(F_SERIF_BOLD, 27)
    f_card_f = font(F_SANS, 21.5)
    for i, card in enumerate(CARDS):
        cx = M + (i % 2) * (cw + gap)
        cyy = gy + (i // 2) * (chh + gap)
        d.rounded_rectangle([cx * S, cyy * S, (cx + cw) * S, (cyy + chh) * S],
                            radius=12 * S, fill=CARD_BG, outline=CARD_LINE, width=2 * S)
        d.rectangle([cx * S, cyy * S, (cx + 6) * S, (cyy + chh) * S], fill=card["accent"])
        ICONS[card["icon"]](d, cx + cw - 100, cyy + 16, 84, 60, card["accent"])
        tx = cx + 22
        tracked(d, tx * S, (cyy + 14) * S, card["tag"], f_tag, card["accent"], tracking=2)
        hy = cyy + 40
        for line in wrap(d, card["headline"], f_card_h, (cw - 118) * S):
            d.text((tx * S, hy * S), line, font=f_card_h, fill=INK)
            hy += 32
        fy = max(hy + 6, cyy + 106)
        f_fit = f_card_f
        size = 21.5
        while len(wrap(d, card["fact"], f_fit, (cw - 44) * S)) > 2 and size > 17:
            size -= 0.5
            f_fit = font(F_SANS, size)
        for line in wrap(d, card["fact"], f_fit, (cw - 44) * S):
            d.text((tx * S, fy * S), line, font=f_fit, fill=BODY)
            fy += 26

    # ---------- brief strip ----------
    by = gy + 2 * chh + gap + 12
    bh = 94
    d.rounded_rectangle([M * S, by * S, (1024 - M) * S, (by + bh) * S],
                        radius=12 * S, fill=CARD_BG, outline=CARD_LINE, width=2 * S)
    d.rectangle([M * S, by * S, (M + 6) * S, (by + bh) * S], fill=BRIEF["accent"])
    ICONS[BRIEF["icon"]](d, 1024 - M - 100, by + 18, 84, 60, BRIEF["accent"])
    tx = M + 22
    tracked(d, tx * S, (by + 13) * S, BRIEF["tag"], f_tag, BRIEF["accent"], tracking=2)
    d.text((tx * S, (by + 38) * S), BRIEF["headline"], font=f_card_h, fill=INK)
    d.text((tx * S, (by + 68) * S), BRIEF["fact"], font=f_card_f, fill=BODY)

    # ---------- footer ----------
    foot_y = by + bh + 12
    d.rectangle([M * S, foot_y * S, (1024 - M) * S, (foot_y + 1.5) * S], fill=CARD_LINE)
    f_foot = font(F_SANS_BOLD, 19)
    d.text(((1024 * S - text_w(d, FOOTER, f_foot)) / 2, (foot_y + 12) * S), FOOTER, font=f_foot, fill=MUTED)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
