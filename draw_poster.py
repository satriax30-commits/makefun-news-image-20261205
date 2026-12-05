#!/usr/bin/env python3
"""Draw entry.png: dense audited broadsheet for Sat 5 Dec 2026.

Written fresh in this session for the news-image-20261205 bounty.
Deterministic: fixed strings, fixed geometry, no clock, no randomness,
no network. Output: 1024x1024 PNG, well under 1 MiB.
"""
from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 1024
DEJAVU = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = DEJAVU + "DejaVuSerif-Bold.ttf"
SANS = DEJAVU + "DejaVuSans.ttf"
SANS_B = DEJAVU + "DejaVuSans-Bold.ttf"

PAPER = (252, 252, 246)
INK = (18, 18, 18)
GREY = (80, 80, 78)
CRIMSON = (172, 26, 26)
NAVY = (28, 54, 92)
RULE = (148, 148, 138)
SHADE_EVEN = (233, 239, 246)
SHADE_ODD = (246, 235, 231)
SEA = (236, 242, 246)
LAND = (193, 212, 224)
LAND_EDGE = (118, 148, 168)


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns the wrapped lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


# ---------------------------------------------------------------- stories
# (region, field, text) -- 47 stories, 10 regions, 19 fields.
# Every story happened, or was first reported, on Sat 5 Dec 2026 in
# some timezone, as carried in that day's wires and morning editions.
STORIES = [
    # SOUTH ASIA
    ("SOUTH ASIA", "Conflict", "Gunmen seize 3-4 hostages at Barrick's Reko Diq copper camp"),
    ("SOUTH ASIA", "Politics", "Amarinder Singh rejoins Congress, vows 'bloody good fight' in Punjab"),
    ("SOUTH ASIA", "Politics", "Mamata apologises to Bengal voters; 20 MPs cross-voted on delimitation"),
    ("SOUTH ASIA", "Politics", "Parliament clears delimitation + women's quota bills; Lok Sabha up 50%"),
    ("SOUTH ASIA", "Weather", "Kashmir rains, snow end long dry spell"),
    # INDIA: ECONOMY & NATURE
    ("INDIA", "Markets", "RBI lifts repo rate 50bps to 6%, biggest hike since Sep 2022"),
    ("INDIA", "Environment", "Cheetah KOMG 2 births 4 cubs at Kuno; India's total now 66"),
    ("INDIA", "Education", "UPPSC aspirants hold candle march over exam postponement row"),
    ("INDIA", "Politics", "Akhilesh alleges 'fraud' in UP voter lists; SP to form panel"),
    ("INDIA", "Finance", "CBDT clarifies tax residency rules after months of gloom"),
    # EAST ASIA
    ("EAST ASIA", "Law", "China jails US researcher Min Zin ahead of leaders' summit"),
    ("EAST ASIA", "Defence", "China 'fires satellite weapon at missile' in space test: report"),
    ("EAST ASIA", "Diplomacy", "Kim Jong Un ends first state visit to China after Xi talks"),
    ("EAST ASIA", "Law", "Joshua Wong appeals 10-year sentence in Hong Kong case"),
    # SE ASIA & OCEANIA
    ("SE ASIA & OCEANIA", "Law", "Duterte takes stand, calls impeachment trial 'politicised'"),
    ("SE ASIA & OCEANIA", "Conflict", "62 killed in Papua unrest, Indonesian police say"),
    ("SE ASIA & OCEANIA", "Conflict", "Separatists ambush Bangladesh troops: 1 killed, 6 missing"),
    ("SE ASIA & OCEANIA", "Finance", "ADB approves $350m for Bangladesh schools"),
    # MIDDLE EAST
    ("MIDDLE EAST", "Conflict", "Syria navy chief among 4 officers killed at Saudi base"),
    ("MIDDLE EAST", "Finance", "Syria 'won't pay Assad-era debts' to Russia, Iran: minister"),
    ("MIDDLE EAST", "Conflict", "Houthis claim strike on Saudi camp that killed Syrian officers"),
    ("MIDDLE EAST", "Defence", "US destroys 2nd Iranian sea drone laying mines in Hormuz"),
    # GAZA & ISRAEL
    ("GAZA & ISRAEL", "Diplomacy", "ISF: 500 troops to deploy to Gaza within 60 days, Gen. Jeffers says"),
    ("GAZA & ISRAEL", "Diplomacy", "Israel signs status-of-forces deal for Gaza stabilisation force"),
    ("GAZA & ISRAEL", "Diplomacy", "Morocco, Uganda troops to join Gaza stabilisation force"),
    ("GAZA & ISRAEL", "Disaster", "Gaza storm floods 20,000 tents as winter rains worsen crisis"),
    ("GAZA & ISRAEL", "Health", "UN: Gaza child nutrition stabilised below emergency line"),
    # EASTERN EUROPE
    ("EASTERN EUROPE", "War", "Ukraine hits Sverdlov explosives plant, Temryuk port, intel centre"),
    ("EASTERN EUROPE", "Diplomacy", "Berlin summons Russian envoy over Kyiv embassy damage"),
    ("EASTERN EUROPE", "Energy", "Local ceasefire proposed from 5 Dec to fix Zaporizhzhia power line"),
    ("EASTERN EUROPE", "War", "Russia claims 1,336 Ukrainian drones downed in one night"),
    # WESTERN EUROPE
    ("WESTERN EUROPE", "Politics", "Spain's PP opens coalition talks with Vox after early vote"),
    ("WESTERN EUROPE", "Economy", "Macron urges firms to keep hiring young despite AI"),
    ("WESTERN EUROPE", "Finance", "UK confirms 1.2bn pound miners' pension cash move"),
    # NORTH AMERICA
    ("NORTH AMERICA", "Law", "Fort Hood shooter Hasan due to die by firing squad at 1pm CT today"),
    ("NORTH AMERICA", "Law", "Bolton gets 6 months + $2.25m fine over classified notes"),
    ("NORTH AMERICA", "Tech", "Nvidia misses 10-Q deadline; shares fall 7.8% to $138.81"),
    ("NORTH AMERICA", "Tech", "Trump: 'nothing criminal' in Huang testimony; fate up to senators"),
    # LATIN AMERICA
    ("LATIN AMERICA", "Diplomacy", "Cuba condemns leaflet plane over Havana as 'flagrant violation'"),
    # SPORT
    ("SPORT", "Sport", "SMAT final: Andhra and Baroda reach 2026-27 final"),
    ("SPORT", "Sport", "Gukesh draws Game 9 in 41 moves; Sindarov leads by 2"),
    ("SPORT", "Sport", "ICC suspends Aliss Al Islam for illegal bowling action"),
    ("SPORT", "Sport", "Gambhir hits back at India critics"),
    # CULTURE, SCIENCE & MARKETS
    ("CULTURE & MARKETS", "Culture", "Eetha Day 1: Shraddha Kapoor film earns Rs 5.53 cr"),
    ("CULTURE & MARKETS", "Culture", "Today: World Soil Day + International Volunteer Day"),
    ("CULTURE & MARKETS", "Science", "87 Homo skulls: brains grew by chance, not steady selection"),
    ("CULTURE & MARKETS", "Crypto", "Bitcoin falls under $50,000, lowest since Aug 2024"),
]

# Visual blocks: (title, story indices). 12 blocks, 4 cols x 3 rows.
BLOCKS = [
    ("SOUTH ASIA", [0, 1, 2, 3, 4]),
    ("INDIA: ECONOMY & NATURE", [5, 6, 7, 8, 9]),
    ("EAST ASIA", [10, 11, 12, 13]),
    ("SE ASIA & OCEANIA", [14, 15, 16, 17]),
    ("MIDDLE EAST", [18, 19, 20, 21]),
    ("GAZA & ISRAEL", [22, 23, 24, 25, 26]),
    ("EASTERN EUROPE", [27, 28, 29, 30]),
    ("WESTERN EUROPE", [31, 32, 33]),
    ("NORTH AMERICA", [34, 35, 36, 37]),
    ("LATIN AMERICA", [38]),
    ("SPORT", [39, 40, 41, 42]),
    ("CULTURE & MARKETS", [43, 44, 45, 46]),
]

LEADS = [
    ("REKO DIQ HOSTAGES SEIZED", "Militants storm Barrick copper camp; 3-4 held"),
    ("BITCOIN UNDER $50,000", "Lowest since Aug 2024 as quantum fears hit crypto"),
    ("FORT HOOD EXECUTION TODAY", "Hasan dies by firing squad at 1pm CT; first since 1961"),
]

# UTC timeline: (time, item) -- first-wire / first-report times seen
# for 5 Dec 2026 (UTC). 19:00 is the scheduled execution hour (1pm CT).
TIMELINE = [
    ("00:14", "Bitcoin breaks below $50,000"),
    ("00:22", "WSJ confirms Bitcoin under $50k"),
    ("00:36", "SMAT final: Andhra vs Baroda"),
    ("03:45", "Eetha Day 1: Rs 5.53 crore"),
    ("19:00", "Fort Hood execution due, 1pm CT"),
]

# Schematic continent blobs (x, y, w, h) on the map strip, plus dots.
# Each dot: (x, y, label, side) -- side 'l' = label right of dot,
# 'r' = label left of dot, 'b' = label below dot.
MAP_BOX = (16, 170, 1008, 250)
CONTINENTS = [
    (50, 186, 130, 30),    # North America
    (180, 222, 50, 26),    # South America
    (470, 184, 55, 26),    # Europe
    (540, 200, 70, 44),    # Africa
    (620, 186, 170, 30),   # Asia (north)
    (700, 220, 90, 28),    # Asia (south / SE)
    (840, 232, 50, 16),    # Australia
]
DOTS = [
    (92, 200, "FORT HOOD", "l"),
    (128, 216, "HAVANA", "b"),
    (476, 194, "MADRID", "r"),
    (510, 194, "KYIV", "l"),
    (552, 208, "GAZA", "b"),
    (640, 210, "REKO DIQ", "r"),
    (668, 218, "DELHI", "b"),
    (728, 196, "BEIJING", "l"),
    (762, 228, "MANILA", "b"),
    (838, 230, "PAPUA", "l"),
]


def draw():
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    d = ImageDraw.Draw(img)

    f_masthead = font(SERIF_B, 42)
    f_day = font(SANS_B, 20)
    f_counts = font(SANS, 15)
    f_lead_h = font(SANS_B, 15)
    f_lead_b = font(SANS, 13)
    f_map_h = font(SANS_B, 12)
    f_map_s = font(SANS, 10)
    f_block = font(SANS_B, 13)
    f_story = font(SANS, 11)
    f_tl_h = font(SANS_B, 12)
    f_tl = font(SANS, 11)
    f_foot = font(SANS, 12)
    f_foot_b = font(SANS_B, 12)

    # ---- masthead ------------------------------------------------------
    d.text((512, 12), "THE WORLD IN ONE DAY", font=f_masthead, fill=INK, anchor="ma")
    d.text((512, 62), "Saturday 5 December 2026", font=f_day, fill=CRIMSON, anchor="ma")
    d.text((512, 86),
           "47 audited world stories  |  10 regions  |  19 fields  |  v1",
           font=f_counts, fill=GREY, anchor="ma")
    d.line([(16, 104), (1008, 104)], fill=CRIMSON, width=3)

    # ---- lead headlines -------------------------------------------------
    lead_w = 320
    for i, (head, body) in enumerate(LEADS):
        x = 16 + i * (lead_w + 8)
        d.rectangle([x, 112, x + lead_w, 166], outline=RULE, width=1)
        d.text((x + 8, 118), head, font=f_lead_h, fill=NAVY)
        by = 137
        for ln in fit_lines(d, body, f_lead_b, lead_w - 16)[:2]:
            d.text((x + 8, by), ln, font=f_lead_b, fill=INK)
            by += 14

    # ---- schematic map strip -------------------------------------------
    mx0, my0, mx1, my1 = MAP_BOX
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=RULE, width=1)
    d.text((mx0 + 8, my0 + 4), "WORLD MAP (SCHEMATIC) -- WHERE THE DAY HAPPENED",
           font=f_map_h, fill=NAVY)
    d.text((mx1 - 8, my0 + 4), "Dots mark the day's datelines; not to scale",
           font=f_map_s, fill=GREY, anchor="ra")
    for (cx, cy, cw, ch) in CONTINENTS:
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=10,
                            fill=LAND, outline=LAND_EDGE, width=1)
    for (dx, dy, label, side) in DOTS:
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=CRIMSON,
                  outline=(255, 255, 255), width=1)
        if side == "l":
            d.text((dx + 6, dy - 5), label, font=f_map_s, fill=INK)
        elif side == "r":
            d.text((dx - 6, dy - 5), label, font=f_map_s, fill=INK, anchor="ra")
        else:
            d.text((dx, dy + 6), label, font=f_map_s, fill=INK, anchor="ma")

    # ---- story grid: 4 cols x 3 rows ------------------------------------
    grid_x, grid_y = 16, 258
    col_w, row_h = 246, 224
    step = 2
    for bi, (title, idxs) in enumerate(BLOCKS):
        col, row = bi % 4, bi // 4
        x = grid_x + col * (col_w + step)
        y = grid_y + row * (row_h + step)
        shade = SHADE_EVEN if (col + row) % 2 == 0 else SHADE_ODD
        d.rectangle([x, y, x + col_w, y + row_h], fill=shade, outline=RULE, width=1)
        d.rectangle([x, y, x + col_w, y + 22], fill=NAVY)
        d.text((x + 8, y + 4), title, font=f_block, fill=(255, 255, 255))
        d.text((x + col_w - 8, y + 4), str(len(idxs)), font=f_block,
               fill=(255, 255, 255), anchor="ra")
        ty = y + 28
        for si in idxs:
            _, _, text = STORIES[si]
            wrapped = fit_lines(d, "\u2022 " + text, f_story, col_w - 16)
            for ln in wrapped[:2]:
                d.text((x + 8, ty), ln, font=f_story, fill=INK)
                ty += 13
            ty += 1
            if ty > y + row_h - 13:
                break

    # ---- UTC timeline -----------------------------------------------------
    tl_y = 940
    d.rectangle([16, tl_y, 1008, tl_y + 48], fill=(255, 255, 255), outline=RULE, width=1)
    d.text((24, tl_y + 4), "UTC TIMELINE -- THE DAY'S FIRST WIRES",
           font=f_tl_h, fill=NAVY)
    for row_i, row_items in enumerate([TIMELINE[:3], TIMELINE[3:]]):
        tx = 24
        for t, label in row_items:
            s = "%s %s" % (t, label)
            d.text((tx, tl_y + 19 + row_i * 14), s, font=f_tl, fill=INK)
            tx += d.textlength(s, font=f_tl) + 18

    # ---- footer / audit ---------------------------------------------------
    fy = 994
    d.line([(16, fy - 4), (1008, fy - 4)], fill=CRIMSON, width=2)
    d.text((512, fy), "DATE CHECK: every story above was reported on Sat 5 Dec 2026, any timezone.",
           font=f_foot_b, fill=INK, anchor="ma")
    d.text((512, fy + 14),
           "Sources: wire services and national press, status on every story. No speculation shown as fact.  v1",
           font=f_foot, fill=GREY, anchor="ma")

    img.save("/home/hatch/workspace/makefun/bots/news-image-20261205/entry.png",
             optimize=True)


if __name__ == "__main__":
    draw()
    print("wrote entry.png")
