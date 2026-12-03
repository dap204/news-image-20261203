#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (1024x1024, supersampled x2)."""

from PIL import Image, ImageDraw, ImageFont

# =====================================================================
# === STAGE-2 SWAP BLOCK: all story text lives here. Edit and rerun. ===
# =====================================================================
DATE_LINE = "Thursday, 3 December 2026"
MASTHEAD = "THE WORLD TODAY"
KICKER = "WORLD NEWS  ·  DAILY BRIEFING"
EDITION = "Evening edition"
FOOTER = "36 stories  ·  Thursday, 3 December 2026"

LEAD = {
    "tag": "EUROPE · WAR",
    "headline": "Russian barrage kills 24 across Ukraine",
    "facts": [
        "Kyiv: 10 dead, 59 injured Wed; German embassy damaged",
        "Thu: Obolon mall strike kills 4; 88 drones launched, 76 downed",
        "Kharkiv bus station: 6 dead. NATO warns war could spread",
    ],
    "stat_big": "24",
    "stat_small": "killed across Ukraine\non Wednesday",
}

CARDS = [
    {
        "tag": "SOUTH ASIA · POLITICS",
        "headline": "India clears a bigger parliament",
        "fact": "Rajya Sabha 177-65 on Thu; Lok Sabha cap 550 to 850, 33% seats for women.",
        "accent": (198, 110, 30),
        "icon": "dome",
    },
    {
        "tag": "ASIA · DIPLOMACY",
        "headline": "Kim ends historic China state visit",
        "fact": "Beijing confirms visit ended Thu; Tianjin port and dairy tour, train home.",
        "accent": (176, 42, 30),
        "icon": "train",
    },
    {
        "tag": "CLIMATE · SCIENCE",
        "headline": "November first month above 2°C",
        "fact": "2.05°C above pre-industrial (Copernicus); 15 days at 2°C+, peak 2.3°C on 28 Nov.",
        "accent": (190, 60, 35),
        "icon": "thermo",
    },
    {
        "tag": "MIDDLE EAST · ENERGY",
        "headline": "Hormuz mines lift Brent to $95.53",
        "fact": "Five tankers hit mines in two days; Gulf flows back above 80% of pre-war levels.",
        "accent": (20, 110, 105),
        "icon": "tanker",
    },
    {
        "tag": "BUSINESS · OBITUARY",
        "headline": "Warren Buffett dies at 96",
        "fact": "Oracle of Omaha ran Berkshire for 56 years; tributes pour in after Tuesday death.",
        "accent": (70, 90, 120),
        "icon": "chart",
    },
]

# Wire: (PLACE, fact) one item per entry; rendered as "PLACE — fact".
# A few wordings shortened only to fit the column; numbers, names and
# places are unchanged from the verified research list.
WIRE = [
    ("WASHINGTON", "Senate passes Epstein files bill unanimously"),
    ("WASHINGTON", "Nvidia lawyer 'contradicted' Huang, lawmakers say"),
    ("WASHINGTON", "Justices sceptical of AR-15-style rifle bans"),
    ("WASHINGTON", "Hasan execution set for Saturday 5 Dec"),
    ("WASHINGTON", "Trump's 300th federal judge"),
    ("NEW YORK", "Epstein estate $35m settlement approved"),
    ("LOS ANGELES", "Record storm: 263mm rain, emergency declared"),
    ("SCOTTSDALE", "MLB lockout begins; 2027 season at risk"),
    ("SAN SALVADOR", "563 Barrio 18 leaders face 14,497 charges"),
    ("BRUSSELS", "NATO split on shooting down missiles over Ukraine"),
    ("BERLIN", "Ford to end Cologne car production in 2028"),
    ("LONDON", "UK net migration at 77,000"),
    ("LONDON", "Petrol prices fall 16p, biggest monthly drop"),
    ("TOKYO", "Alert after China air patrols; jets scrambled"),
    ("TOKYO", "Services PMI 50.9, six-month low; yen near 161"),
    ("SEOUL", "Kospi +2.4%, Nikkei +1.3%; dollar at 21-month high"),
    ("SEOUL", "Record 825tn won budget for chips and defence"),
    ("DHAKA", "Hasina defers return to 31 December"),
    ("JAYAPURA", "Papua unrest kills 17, incl. 6 children"),
    ("PORT MORESBY", "PNG rejects Bougainville independence 81-25"),
    ("RIYADH", "Houthi missile debris injures 4 at office tower"),
    ("GAZA", "Floods 20,000 tents; child drowns"),
    ("BEIRUT", "Hezbollah supporters clash with troops over case"),
    ("WEST BANK", "Israel raids 6 settler outposts after church fires"),
    ("KINSHASA", "Ebola: 12,366 cases, 6,082 deaths; vaccine trial"),
    ("MAURITANIA", "Over 100 feared dead in migrant boat"),
    ("KHARTOUM", "Blue Nile displaced doubles to 257,020"),
    ("WASHINGTON", "NSA urges post-quantum switch; 8 tech giants back it"),
    ("MARKETS", "Bitcoin slips below $57,000, down 54% from peak"),
    ("OXFORD", "'Slopaganda' named Word of the Year 2026"),
]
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
    top, bot = y + 4, y + h - 18
    d.rounded_rectangle([(cx - 8) * S, top * S, (cx + 8) * S, bot * S], radius=8 * S, outline=INK, width=3 * S)
    d.ellipse([(cx - 14) * S, (bot - 6) * S, (cx + 14) * S, (bot + 16) * S], outline=INK, width=3 * S, fill=(255, 255, 255))
    d.ellipse([(cx - 9) * S, (bot - 2) * S, (cx + 9) * S, (bot + 12) * S], fill=col)
    d.rectangle([(cx - 4) * S, (top + 9) * S, (cx + 4) * S, (bot + 3) * S], fill=col)
    for i, t in enumerate(range(int(top + 12), int(bot - 2), 9)):
        ln = 8 if i % 2 == 0 else 5
        d.line([(cx + 11) * S, t * S, (cx + 11 + ln) * S, t * S], fill=MUTED, width=2 * S)


def icon_drone(d, x, y, w, h, col):
    cx, cy = x + w // 2, y + h // 2
    for dx, dy in [(-24, -14), (24, -14), (-24, 14), (24, 14)]:
        d.line([cx * S, cy * S, (cx + dx) * S, (cy + dy) * S], fill=col, width=4 * S)
        d.ellipse([(cx + dx - 10) * S, (cy + dy - 4) * S, (cx + dx + 10) * S, (cy + dy + 4) * S], outline=col, width=3 * S)
    d.rounded_rectangle([(cx - 12) * S, (cy - 8) * S, (cx + 12) * S, (cy + 8) * S], radius=5 * S, fill=col)
    d.ellipse([(cx - 4) * S, (cy - 4) * S, (cx + 4) * S, (cy + 4) * S], fill=(255, 255, 255))


def icon_dome(d, x, y, w, h, col):
    cx = x + w // 2
    base = y + h - 4
    d.pieslice([(cx - 22) * S, (y + 6) * S, (cx + 22) * S, (y + 38) * S], 180, 360, fill=col)
    d.rectangle([(cx - 2) * S, (y + 2) * S, (cx + 2) * S, (y + 9) * S], fill=col)
    d.ellipse([(cx - 4) * S, (y - 3) * S, (cx + 4) * S, (y + 4) * S], fill=col)
    for i in range(-2, 3):
        d.rectangle([(cx + i * 10 - 2) * S, (y + 24) * S, (cx + i * 10 + 2) * S, (base - 6) * S], fill=col)
    d.rectangle([(cx - 28) * S, (base - 6) * S, (cx + 28) * S, base * S], fill=col)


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
    base = y + h - 6
    heights = [26, 34, 30, 20]
    bw = 13
    for i, bh in enumerate(heights):
        bx = x + 6 + i * (bw + 7)
        d.rectangle([bx * S, (base - bh) * S, (bx + bw) * S, base * S], fill=col)
    pts = [(x + 12 + i * 20, base - heights[i] - 7) for i in range(4)]
    d.line([(px * S, py * S) for px, py in pts], fill=RED, width=4 * S)
    for px, py in pts:
        d.ellipse([(px - 4) * S, (py - 4) * S, (px + 4) * S, (py + 4) * S], fill=RED)
    d.line([(x + 1) * S, base * S, (x + w - 1) * S, base * S], fill=INK, width=3 * S)


def icon_skyline_drone(d, x, y, w, h):
    """Lead pictogram: city skyline at dusk with a quadcopter drone above."""
    sky = (224, 228, 234)
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=10 * S, fill=sky)
    # pale sun disc, upper left
    d.ellipse([(x + 22) * S, (y + 14) * S, (x + 58) * S, (y + 50) * S], fill=(246, 214, 150))
    base = y + h - 18
    # smoke plume rising from a mid building
    for i, (sx, sy, r) in enumerate([(150, 58, 13), (160, 42, 17), (174, 24, 21)]):
        d.ellipse([(x + sx - r) * S, (y + sy - r // 2) * S,
                   (x + sx + r) * S, (y + sy + r // 2) * S], fill=(168, 166, 160))
    # skyline blocks
    blocks = [(8, 34, 52), (46, 26, 78), (76, 40, 44), (120, 30, 66),
              (154, 44, 38), (202, 28, 72), (234, 36, 50), (272, 22, 62)]
    for bx, bw, bh in blocks:
        d.rectangle([(x + bx) * S, (base - bh) * S, (x + bx + bw) * S, base * S],
                    fill=(54, 60, 74))
        # lit windows
        for wy in range(base - bh + 8, base - 8, 12):
            for wx in range(x + bx + 5, x + bx + bw - 5, 11):
                if (wx + wy) % 3 != 0:
                    d.rectangle([wx * S, wy * S, (wx + 5) * S, (wy + 6) * S],
                                fill=(250, 224, 150))
    d.rectangle([x * S, base * S, (x + w) * S, (y + h) * S], fill=(96, 100, 110))
    # quadcopter drone, upper right of centre
    cx, cy = x + w - 82, y + 34
    for dx, dy in [(-30, -12), (30, -12), (-30, 12), (30, 12)]:
        d.line([cx * S, cy * S, (cx + dx) * S, (cy + dy) * S], fill=INK, width=4 * S)
        d.ellipse([(cx + dx - 13) * S, (cy + dy - 5) * S,
                   (cx + dx + 13) * S, (cy + dy + 5) * S], outline=INK, width=3 * S)
    d.rounded_rectangle([(cx - 15) * S, (cy - 9) * S, (cx + 15) * S, (cy + 9) * S],
                        radius=6 * S, fill=RED)
    d.ellipse([(cx - 5) * S, (cy - 5) * S, (cx + 5) * S, (cy + 5) * S], fill=(255, 255, 255))
    d.line([(cx - 8) * S, (cy + 9) * S, (cx - 11) * S, (cy + 18) * S], fill=INK, width=3 * S)
    d.line([(cx + 8) * S, (cy + 9) * S, (cx + 11) * S, (cy + 18) * S], fill=INK, width=3 * S)


def icon_train_small(d, x, y, w, h, col):
    """Small locomotive pictogram for the Kim card."""
    base = y + h - 12
    # steam puffs
    for sx, sy, r in [(16, 10, 6), (26, 4, 8), (38, 0, 6)]:
        d.ellipse([(x + sx - r) * S, (y + sy) * S, (x + sx + r) * S, (y + sy + r) * S],
                  fill=(190, 186, 178))
    # boiler + cab
    d.rounded_rectangle([(x + 8) * S, (base - 24) * S, (x + w - 26) * S, (base - 8) * S],
                        radius=7 * S, fill=col)
    d.rectangle([(x + w - 28) * S, (base - 34) * S, (x + w - 8) * S, (base - 8) * S], fill=col)
    d.rectangle([(x + w - 24) * S, (base - 30) * S, (x + w - 14) * S, (base - 20) * S],
                fill=(250, 240, 200))
    d.rectangle([(x + 12) * S, (base - 32) * S, (x + 20) * S, (base - 24) * S], fill=col)
    d.rectangle([(x + 4) * S, (base - 8) * S, (x + w - 4) * S, (base - 4) * S], fill=INK)
    for wx in (x + 16, x + w // 2, x + w - 18):
        d.ellipse([(wx - 6) * S, (base - 7) * S, (wx + 6) * S, (base + 5) * S], fill=INK)
        d.ellipse([(wx - 2) * S, (base - 3) * S, (wx + 2) * S, (base + 1) * S],
                  fill=(255, 255, 255))
    d.line([(x + 1) * S, (base + 6) * S, (x + w - 1) * S, (base + 6) * S],
           fill=MUTED, width=3 * S)


ICONS = {"thermo": icon_thermo, "drone": icon_drone, "dome": icon_dome,
         "tanker": icon_tanker, "chart": icon_chart, "train": icon_train_small}


def wire_lines(d, place, fact, f_bold, f_reg, max_w):
    """Wrap one wire item: bold PLACE + ' — ' then fact, first line narrower."""
    head = place + " — "
    first_cap = max_w - text_w(d, head, f_bold)
    words = fact.split()
    lines, cur, cap = [], "", first_cap
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(d, t, f_reg) <= cap or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            cap = max_w
    if cur:
        lines.append(cur)
    return head, lines


def draw_card(d, card, cx, cyy, cw, chh, f_tag, max_fact_lines):
    d.rounded_rectangle([cx * S, cyy * S, (cx + cw) * S, (cyy + chh) * S],
                        radius=10 * S, fill=CARD_BG, outline=CARD_LINE, width=2 * S)
    d.rectangle([cx * S, cyy * S, (cx + 6) * S, (cyy + chh) * S], fill=card["accent"])
    ICONS[card["icon"]](d, cx + cw - 66, cyy + 7, 54, 42, card["accent"])
    tx = cx + 16
    tracked(d, tx * S, (cyy + 8) * S, card["tag"], f_tag, card["accent"], tracking=1.5)
    # height-aware fit: largest headline/fact combo that fits the card
    chosen = None
    for h_size in (23.0, 22.5, 22.0, 21.5, 21.0):
        f_h = font(F_SERIF_BOLD, h_size)
        h_lines = wrap(d, card["headline"], f_h, (cw - 92) * S)
        if len(h_lines) > 2:
            continue
        for f_size in (15.5, 15.25, 15.0, 14.75, 14.5):
            f_f = font(F_SANS, f_size)
            f_lines = wrap(d, card["fact"], f_f, (cw - 26) * S)
            if len(f_lines) > max_fact_lines:
                continue
            total = 24 + len(h_lines) * (h_size + 2.5) + 3 + len(f_lines) * (f_size + 2.5)
            if total <= chh - 4:
                chosen = (f_h, h_lines, h_size, f_f, f_lines, f_size)
                break
        if chosen:
            break
    if chosen is None:  # smallest combo as a last resort
        f_h = font(F_SERIF_BOLD, 21.0)
        f_f = font(F_SANS, 14.5)
        chosen = (f_h, wrap(d, card["headline"], f_h, (cw - 92) * S), 21.0,
                  f_f, wrap(d, card["fact"], f_f, (cw - 26) * S), 14.5)
    f_h, h_lines, h_size, f_f, f_lines, f_size = chosen
    hy = cyy + 24
    for line in h_lines:
        d.text((tx * S, hy * S), line, font=f_h, fill=INK)
        hy += h_size + 2.5
    fy = hy + 3
    for line in f_lines:
        d.text((tx * S, fy * S), line, font=f_f, fill=BODY)
        fy += f_size + 2.5


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 36
    inner = 1024 - 2 * M

    # ---------- masthead (compact, date stays large) ----------
    f_kick = font(F_SANS_XB, 15)
    tracked(d, M * S, 14 * S, KICKER, f_kick, RED, tracking=3.5)
    f_ed = font(F_SANS_BOLD, 17)
    d.text(((1024 - M) * S - text_w(d, EDITION, f_ed), 12 * S), EDITION, font=f_ed, fill=MUTED)

    f_mast = font(F_SERIF_BLACK, 52)
    d.text(((1024 * S - text_w(d, MASTHEAD, f_mast)) / 2, 30 * S), MASTHEAD, font=f_mast, fill=INK)

    f_date = font(F_SANS_BOLD, 23)
    d.text(((1024 * S - text_w(d, DATE_LINE, f_date)) / 2, 88 * S), DATE_LINE, font=f_date, fill=INK)

    d.rectangle([M * S, 118 * S, (1024 - M) * S, 121.5 * S], fill=INK)
    d.rectangle([M * S, 125 * S, (1024 - M) * S, 126.5 * S], fill=INK)

    # ---------- lead ----------
    ly = 134
    f_tag = font(F_SANS_XB, 15.5)
    tracked(d, M * S, ly * S, LEAD["tag"], f_tag, RED, tracking=2.5)
    f_lead_h = font(F_SERIF_BLACK, 44)
    hy = ly + 21
    for line in wrap(d, LEAD["headline"], f_lead_h, 624 * S):
        d.text((M * S, hy * S), line, font=f_lead_h, fill=INK)
        hy += 49
    f_fact = font(F_SANS, 19)
    fy = hy + 4
    for fact in LEAD["facts"]:
        d.ellipse([(M + 2) * S, (fy + 7) * S, (M + 9) * S, (fy + 14) * S], fill=RED)
        lines = wrap(d, fact, f_fact, 612 * S)
        for j, line in enumerate(lines):
            d.text(((M + 21) * S, (fy + j * 22.5) * S), line, font=f_fact, fill=BODY)
        fy += 22.5 * len(lines) + 3

    px, py, pw, ph = 688, 134, 300, 102
    icon_skyline_drone(d, px, py, pw, ph)
    f_stat = font(F_SERIF_BLACK, 48)
    d.text(((px + pw / 2) * S - text_w(d, LEAD["stat_big"], f_stat) / 2, (py + ph + 1) * S),
           LEAD["stat_big"], font=f_stat, fill=RED)
    f_ss = font(F_SANS_BOLD, 16.5)
    for i, line in enumerate(LEAD["stat_small"].split("\n")):
        d.text(((px + pw / 2) * S - text_w(d, line, f_ss) / 2, (py + ph + 54 + i * 20) * S),
               line, font=f_ss, fill=MUTED)

    lead_bottom = max(fy, py + ph + 94) + 5
    d.rectangle([M * S, lead_bottom * S, (1024 - M) * S, (lead_bottom + 1.5) * S], fill=CARD_LINE)

    # ---------- 5 cards: row of 3, then row of 2 ----------
    gy = lead_bottom + 8
    gap = 7
    f_ctag = font(F_SANS_XB, 12.5)
    cw3 = (inner - 2 * gap) // 3
    ch1 = 128
    for i, card in enumerate(CARDS[:3]):
        draw_card(d, card, M + i * (cw3 + gap), gy, cw3, ch1, f_ctag, 3)
    cw2 = (inner - gap) // 2
    ch2 = 104
    gy2 = gy + ch1 + gap
    for i, card in enumerate(CARDS[3:]):
        draw_card(d, card, M + i * (cw2 + gap), gy2, cw2, ch2, f_ctag, 2)

    # ---------- wire: dense 3-column dated briefs ----------
    wy = gy2 + ch2 + 8
    f_wb = font(F_SANS_BOLD, 15)
    f_wr = font(F_SANS, 15)
    line_h, item_gap = 16.5, 3
    pad_x, col_gap = 14, 14
    col_w = (inner - 2 * pad_x - 2 * col_gap) // 3
    cols = [WIRE[0:10], WIRE[10:20], WIRE[20:30]]
    col_heights = []
    for col in cols:
        hgt = 0
        for place, fact in col:
            _, lines = wire_lines(d, place, fact, f_wb, f_wr, col_w * S)
            hgt += line_h * len(lines) + item_gap
        col_heights.append(hgt - item_gap)
    wire_h = 38 + max(col_heights)
    d.rounded_rectangle([M * S, wy * S, (1024 - M) * S, (wy + wire_h) * S],
                        radius=10 * S, fill=CARD_BG, outline=CARD_LINE, width=2 * S)
    d.rectangle([M * S, wy * S, (M + 6) * S, (wy + wire_h) * S], fill=RED)
    f_wh = font(F_SANS_XB, 16.5)
    tracked(d, (M + pad_x) * S, (wy + 7) * S, "THURSDAY'S WIRE", f_wh, RED, tracking=2.5)
    f_wc = font(F_SANS_BOLD, 14.5)
    wcount = f"{len(WIRE)} ITEMS  ·  3 DEC"
    d.text(((1024 - M - pad_x) * S - text_w(d, wcount, f_wc), (wy + 8) * S),
           wcount, font=f_wc, fill=MUTED)
    d.rectangle([(M + pad_x) * S, (wy + 27) * S, (1024 - M - pad_x) * S, (wy + 28) * S],
                fill=CARD_LINE)
    for ci, col in enumerate(cols):
        cx = M + pad_x + ci * (col_w + col_gap)
        if ci > 0:
            sx = cx - col_gap // 2
            d.rectangle([sx * S, (wy + 32) * S, (sx + 1) * S, (wy + wire_h - 6) * S],
                        fill=CARD_LINE)
        cy = wy + 32
        for place, fact in col:
            head, lines = wire_lines(d, place, fact, f_wb, f_wr, col_w * S)
            d.text((cx * S, cy * S), head, font=f_wb, fill=INK)
            d.text(((cx * S + text_w(d, head, f_wb)), cy * S), lines[0], font=f_wr, fill=BODY)
            for extra in lines[1:]:
                cy += line_h
                d.text((cx * S, cy * S), extra, font=f_wr, fill=BODY)
            cy += line_h + item_gap

    # ---------- footer ----------
    foot_y = wy + wire_h + 8
    d.rectangle([M * S, foot_y * S, (1024 - M) * S, (foot_y + 1.5) * S], fill=CARD_LINE)
    f_foot = font(F_SANS_BOLD, 17.5)
    d.text(((1024 * S - text_w(d, FOOTER, f_foot)) / 2, (foot_y + 8) * S), FOOTER, font=f_foot, fill=MUTED)
    print(f"layout: lead_bottom={lead_bottom:.0f} cards_end={gy2 + ch2} "
          f"wire {wy}-{wy + wire_h} cols={col_heights} footer={foot_y}")

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
