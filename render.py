#!/usr/bin/env python3
"""Render entry.png for news-image-20261206: 'THE WORLD TODAY — SUNDAY 6 DECEMBER 2026'.
Fresh artwork + fresh copy for 6 Dec 2026 only. 1024x1024, all body text >=24px.
Built with PIL (build-time only); the graded entrypoint is a Node stdlib copy program.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

F44 = font(FB, 44); F36 = font(FB, 36); F32 = font(FB, 32); F30 = font(FB, 30)
F26 = font(FB, 26); F24B = font(FB, 24); F24 = font(FR, 24)

NAVY = (13, 43, 69); NAVY2 = (18, 58, 90); AMBER = (245, 185, 66)
CREAM = (247, 242, 231); WHITE = (255, 255, 255); INK = (20, 24, 30)
RED = (198, 47, 38); TEAL = (15, 118, 110); SKY = (135, 190, 220)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def text(x, y, s, f, fill, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def fit(s, f, maxw):
    """Return True if s fits in maxw at font f."""
    return d.textlength(s, font=f) <= maxw

def vgrad(box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, (y1 - y0 - 1))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(x0, y), (x1, y)], fill=c)

def sun(cx, cy, r, col=(250, 204, 92)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

def waves(x0, y0, x1, y1, col, n=4, amp=5):
    for i in range(n):
        yy = y0 + (y1 - y0) * (i + 0.5) / n
        pts = []
        for x in range(x0, x1 + 1, 8):
            pts.append((x, yy + amp * math.sin((x - x0) / 22.0 + i)))
        d.line(pts, fill=col, width=3)

def jet(cx, cy, s, col=(30, 34, 42)):
    # simple fighter-jet silhouette, nose to the right
    body = [(cx - 3.4*s, cy), (cx - 1.2*s, cy - 0.55*s), (cx + 2.6*s, cy - 0.12*s),
            (cx + 3.4*s, cy), (cx + 2.6*s, cy + 0.12*s), (cx - 1.2*s, cy + 0.55*s)]
    d.polygon(body, fill=col)
    d.polygon([(cx - 0.6*s, cy - 0.5*s), (cx + 0.4*s, cy - 1.7*s), (cx + 0.9*s, cy - 1.7*s),
               (cx + 0.2*s, cy - 0.4*s)], fill=col)  # tail fin
    d.polygon([(cx - 1.6*s, cy - 0.3*s), (cx - 2.6*s, cy - 1.3*s), (cx - 2.1*s, cy - 1.3*s),
               (cx - 1.0*s, cy - 0.2*s)], fill=col)  # wing

def tanker(x, y, w, h, hull=(150, 40, 30)):
    d.rectangle([x, y, x + w, y + h], fill=hull)
    d.rectangle([x + w*0.62, y - h*0.55, x + w*0.82, y], fill=(230, 230, 225))
    d.rectangle([x + w*0.68, y - h*0.95, x + w*0.76, y - h*0.55], fill=(200, 200, 195))
    d.rectangle([x, y + h*0.55, x + w, y + h], fill=(90, 25, 20))

def boat(x, y, w, h):
    d.polygon([(x, y), (x + w, y), (x + w*0.82, y + h), (x + w*0.18, y + h)], fill=(245, 150, 40))
    d.rectangle([x + w*0.35, y - h*0.7, x + w*0.55, y], fill=(60, 60, 70))

def flag_us(x, y, w, h):
    for i in range(7):
        d.rectangle([x, y + i*h/7, x + w, y + (i+1)*h/7],
                    fill=(178, 34, 52) if i % 2 == 0 else WHITE)
    d.rectangle([x, y, x + w*0.4, y + h*4/7], fill=(25, 50, 110))
    for r in range(3):
        for c in range(4):
            d.ellipse([x + 6 + c*14, y + 5 + r*10, x + 11 + c*14, y + 10 + r*10], fill=WHITE)

def crowd(x, y, w, n, col=INK, gap=None):
    gap = gap or w / n
    for i in range(n):
        cx = x + gap * (i + 0.5)
        d.ellipse([cx - 7, y, cx + 7, y + 14], fill=col)
        d.rectangle([cx - 8, y + 15, cx + 8, y + 34], fill=col)

def flames(x, y, w, h):
    cols = [(255, 120, 20), (255, 190, 40), (230, 60, 20)]
    for i, c in enumerate(cols):
        fw = w * (1 - i * 0.22); fh = h * (1 - i * 0.18)
        d.polygon([(x, y + h), (x + fw*0.25, y + h - fh*0.7), (x + fw*0.5, y),
                   (x + fw*0.75, y + h - fh*0.7), (x + fw, y + h)], fill=c)

def globe(cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(46, 120, 190))
    d.ellipse([cx - r*0.55, cy - r*0.75, cx - r*0.05, cy - r*0.15], fill=(74, 160, 90))
    d.ellipse([cx + r*0.1, cy + r*0.25, cx + r*0.7, cy + r*0.8], fill=(74, 160, 90))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=2)
    d.arc([cx - r, cy - r*0.45, cx + r, cy + r*0.45], 0, 360, fill=(255, 255, 255), width=2)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 84], fill=NAVY)
d.rectangle([0, 84, W, 88], fill=AMBER)
text(16, 8, "THE WORLD TODAY", F44, WHITE)
globe(968, 36, 24)
text(16, 54, "SUNDAY  6 DECEMBER 2026", F30, AMBER)
text(1008, 56, "23 STORIES, ONE DAY", F24B, WHITE, anchor="ra")

# ---------------------------------------------------------------- hero: Strait of Hormuz, F-16 down
HX0, HY0, HX1, HY1 = 8, 96, 1016, 260
vgrad((HX0, HY0, HX1, 150), (250, 170, 90), (150, 80, 95))  # dusk sky
sun(880, 128, 24)
d.polygon([(HX0, 150), (HX1, 150), (HX1, 196), (HX0, 196)], fill=(16, 60, 96))  # sea
waves(HX0 + 10, 162, HX1 - 10, 190, (90, 160, 210), n=3, amp=4)
tanker(80, 156, 210, 24)
boat(640, 168, 90, 16)
jet(430, 128, 16)
# smoke trail from the jet
d.line([(390, 122), (330, 110), (280, 102)], fill=(220, 220, 220), width=5)
d.line([(330, 110), (280, 102)], fill=(180, 180, 180), width=3)
d.rectangle([HX0, HY0, HX1, HY1], outline=INK, width=2)
# headline band over the hero
d.rectangle([HX0, 196, HX1, HY1], fill=(10, 28, 46))
text(24, 202, "F-16 DOWN IN THE STRAIT", F32, WHITE)
text(24, 236, "Pentagon probes friendly fire — pilot rescued", F24, (200, 220, 235))

# ---------------------------------------------------------------- tiles: 3 rows x 4 cols, 13 scenes total incl. hero
TX0, TY0, TW, TH, GAP = 8, 268, 244, 124, 8
# (title line1 bold, line2 regular, scene fn)
def scene_forthood(x, y, w, h):
    vgrad((x, y, x + w, y + h), (30, 60, 100), (16, 30, 55))
    flag_us(x + 14, y + 10, 84, 46)
    # rifle, horizontal, at rest
    d.rectangle([x + 118, y + 30, x + 178, y + 35], fill=(210, 210, 210))
    d.polygon([(x + 118, y + 30), (x + 108, y + 44), (x + 118, y + 44)], fill=(160, 160, 160))
    d.rectangle([x + 150, y + 35, x + 158, y + 48], fill=(140, 140, 140))
    d.rectangle([x + 150, y + 58, x + w - 14, y + 62], fill=(245, 185, 66))
    # small star
    cx, cy, r = x + w - 26, y + 20, 9
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=AMBER)

def scene_space(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 26))
    import random
    rnd = random.Random(7)
    for _ in range(26):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h - 2)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    d.ellipse([x + 12, y + h - 18, x + w - 12, y + h + 14], fill=(46, 120, 190))
    d.ellipse([x + 30, y + h - 14, x + 90, y + h - 2], fill=(74, 160, 90))
    # satellite
    sx, sy = x + w - 78, y + 12
    d.rectangle([sx, sy, sx + 26, sy + 14], fill=(200, 200, 210))
    d.rectangle([sx - 26, sy + 3, sx, sy + 11], fill=(60, 90, 200))
    d.rectangle([sx + 26, sy + 3, sx + 52, sy + 11], fill=(60, 90, 200))
    # laser down to a missile
    d.line([(sx + 13, sy + 14), (x + 60, y + h - 34)], fill=(255, 60, 40), width=3)
    d.polygon([(x + 52, y + h - 30), (x + 68, y + h - 30), (x + 60, y + h - 44)], fill=(230, 230, 230))

def scene_mine(x, y, w, h):
    vgrad((x, y, x + w, y + h), (222, 178, 110), (170, 110, 60))
    d.polygon([(x + 30, y + h), (x + 80, y + 8), (x + 130, y + h)], fill=(90, 60, 35))
    d.rectangle([x + 72, y + 30, x + 88, y + h], fill=(60, 40, 22))
    d.rectangle([x + 150, y + 46, x + 210, y + 66], fill=(70, 70, 78))
    d.ellipse([x + 158, y + 66, x + 172, y + 80], fill=INK)
    d.ellipse([x + 188, y + 66, x + 202, y + 80], fill=INK)
    # blast burst
    cx, cy = x + 190, y + 22
    for r, c in [(16, (255, 190, 40)), (10, (255, 120, 20))]:
        pts = []
        for k in range(12):
            ang = k * math.pi / 6
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=c)

def scene_tunnel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 30))
    d.pieslice([x + 30, y + 6, x + w - 30, y + h + 40], 180, 360, fill=(60, 60, 70))
    d.rectangle([x + 52, y + 44, x + w - 52, y + h], fill=(40, 40, 48))
    flames(x + 70, y + 30, 60, 34)
    d.rectangle([x + 150, y + 44, x + 205, y + 62], fill=(150, 150, 155))
    d.ellipse([x + 158, y + 62, x + 170, y + 74], fill=INK)
    d.ellipse([x + 186, y + 62, x + 198, y + 74], fill=INK)

def scene_gambia(x, y, w, h):
    vgrad((x, y, x + w, y + h), (240, 230, 200), (210, 190, 140))
    # ballot drum
    d.rectangle([x + 84, y + 26, x + 160, y + 66], fill=(30, 120, 70))
    d.ellipse([x + 84, y + 18, x + 160, y + 34], fill=(46, 160, 95))
    d.ellipse([x + 84, y + 58, x + 160, y + 74], fill=(20, 90, 52))
    # marbles dropping in
    for i, (mx, my, c) in enumerate([(110, 8, RED), (128, 2, (40, 90, 200)), (146, 10, AMBER)]):
        d.ellipse([x + mx, y + my, x + mx + 10, y + my + 10], fill=c)
    # marbles on the ground
    for i, c in enumerate([RED, (40, 90, 200), AMBER, (30, 120, 70), (150, 60, 160)]):
        d.ellipse([x + 20 + i * 14, y + h - 16, x + 30 + i * 14, y + h - 6], fill=c)

def scene_nvidia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 24, 40))
    # falling chart
    pts = [(x + 12, y + 14), (x + 60, y + 22), (x + 100, y + 16), (x + 150, y + 40), (x + 200, y + 58)]
    d.line(pts, fill=(255, 70, 55), width=4)
    d.polygon(pts + [(x + 200, y + 58)], fill=(255, 70, 55))
    d.polygon([(x + 196, y + 50), (x + 214, y + 58), (x + 196, y + 66)], fill=(255, 70, 55))
    # chip
    d.rectangle([x + 24, y + 40, x + 74, y + 72], fill=(40, 130, 80), outline=(140, 220, 160), width=2)
    d.rectangle([x + 38, y + 50, x + 60, y + 64], fill=(20, 80, 50))
    for px in (30, 42, 54, 66):
        d.line([(x + px, y + 34), (x + px, y + 40)], fill=(140, 220, 160), width=2)
        d.line([(x + px, y + 72), (x + px, y + 78)], fill=(140, 220, 160), width=2)
    text(x + 92, y + 44, "BTC", F24B, (245, 185, 66))
    text(x + 92, y + 66, "< $42,000", F24B, WHITE)

def scene_waltz(x, y, w, h):
    vgrad((x, y, x + w, y + h), (200, 210, 225), (150, 165, 185))
    flag_us(x + 8, y + 8, 56, 32)
    flag_us(x + w - 64, y + 8, 56, 32)
    # podium + speaker
    d.rectangle([x + 96, y + 34, x + 148, y + 72], fill=(30, 45, 70))
    d.ellipse([x + 106, y + 16, x + 138, y + 48], fill=(220, 180, 140))
    d.rectangle([x + 104, y + 40, x + 140, y + 72], fill=(40, 55, 85))
    d.line([(x + 112, y + 40), (x + 100, y + 26)], fill=INK, width=3)
    d.line([(x + 132, y + 40), (x + 144, y + 26)], fill=INK, width=3)
    d.ellipse([x + 96, y + 22, x + 104, y + 30], fill=INK)
    d.ellipse([x + 140, y + 22, x + 148, y + 30], fill=INK)

def scene_beirut(x, y, w, h):
    vgrad((x, y, x + w, y + h), (235, 200, 150), (190, 140, 95))
    crowd(x + 16, y + 34, w - 32, 6, col=(40, 40, 50))
    d.rectangle([x + 30, y + 12, x + 62, y + 26], fill=WHITE, outline=INK)
    d.rectangle([x + 170, y + 8, x + 202, y + 22], fill=WHITE, outline=INK)
    # smoke plume
    d.ellipse([x + 150, y + 40, x + 190, y + 66], fill=(120, 120, 125))
    d.ellipse([x + 168, y + 26, x + 196, y + 48], fill=(150, 150, 155))

def scene_drc(x, y, w, h):
    vgrad((x, y, x + w, y + h), (150, 200, 160), (90, 140, 100))
    d.polygon([(x, y + h), (x + 60, y + 30), (x + 130, y + h)], fill=(40, 100, 60))
    d.polygon([(x + 90, y + h), (x + 170, y + 18), (x + w, y + h)], fill=(30, 85, 50))
    # red advance arrow
    d.polygon([(x + 30, y + 26), (x + 150, y + 26), (x + 150, y + 16), (x + 190, y + 32),
               (x + 150, y + 48), (x + 150, y + 38), (x + 30, y + 38)], fill=RED)
    # tents
    for tx in (x + 40, x + 110, x + 180):
        d.polygon([(tx, y + h), (tx + 22, y + h - 22), (tx + 44, y + h)], fill=(240, 230, 210))

def scene_venezuela(x, y, w, h):
    vgrad((x, y, x + w, y + h), (190, 210, 235), (140, 165, 200))
    d.rectangle([x, y + 46, x + w, y + h], fill=(70, 70, 78))
    d.line([(x, y + 60), (x + w, y + 60)], fill=(240, 200, 60), width=3)
    # convoy cars
    for cx in (x + 20, x + 100, x + 170):
        d.rectangle([cx, y + 30, cx + 56, y + 48], fill=(200, 40, 35))
        d.rectangle([cx + 10, y + 20, cx + 44, y + 32], fill=(150, 200, 230))
        d.ellipse([cx + 8, y + 46, cx + 20, y + 58], fill=INK)
        d.ellipse([cx + 36, y + 46, cx + 48, y + 58], fill=INK)
    crowd(x + 150, y + 2, 70, 3, col=(40, 40, 50))

def scene_ecuador(x, y, w, h):
    vgrad((x, y, x + w, y + h), (120, 160, 190), (70, 110, 150))
    d.polygon([(x, y + 30), (x + 70, y + 2), (x + 140, y + 30)], fill=(60, 90, 70))
    # rain
    for rx in range(x + 10, x + w - 10, 22):
        d.line([(rx, y + 4), (rx - 5, y + 18)], fill=(220, 235, 245), width=2)
    # flood waves over houses
    d.polygon([(x, y + h), (x, y + 52), (x + 50, y + 44), (x + 90, y + 56), (x + 140, y + 46),
               (x + 190, y + 58), (x + w, y + 50), (x + w, y + h)], fill=(30, 90, 160))
    d.rectangle([x + 30, y + 34, x + 62, y + 54], fill=(220, 200, 160))
    d.polygon([(x + 26, y + 34), (x + 46, y + 22), (x + 66, y + 34)], fill=RED)
    d.rectangle([x + 170, y + 36, x + 202, y + 56], fill=(220, 200, 160))
    d.polygon([(x + 166, y + 36), (x + 186, y + 24), (x + 206, y + 36)], fill=RED)

def scene_gaza(x, y, w, h):
    vgrad((x, y, x + w, y + h), (240, 200, 140), (200, 130, 80))
    d.rectangle([x + 16, y + 34, x + 60, y + h - 6], fill=(120, 100, 80))
    d.rectangle([x + 70, y + 44, x + 120, y + h - 6], fill=(100, 85, 70))
    d.rectangle([x + 130, y + 24, x + 138, y + h - 6], fill=(110, 95, 75))  # minaret
    d.ellipse([x + 128, y + 16, x + 140, y + 28], fill=(110, 95, 75))
    d.ellipse([x + 150, y + 40, x + 196, y + h - 6], fill=(140, 115, 90))
    # smoke plume
    d.ellipse([x + 176, y + 8, x + 206, y + 30], fill=(90, 90, 95))
    d.ellipse([x + 190, y + 2, x + 214, y + 22], fill=(120, 120, 125))
    # tents + rain at the bottom
    for tx in (x + 20, x + 70):
        d.polygon([(tx, y + h), (tx + 18, y + h - 16), (tx + 36, y + h)], fill=(250, 245, 230))
    for rx in range(x + 150, x + w - 6, 18):
        d.line([(rx, y + 52), (rx - 4, y + 64)], fill=(220, 235, 245), width=2)

TILES = [
    ("FORT HOOD", "First in 65 years", scene_forthood),
    ("SPACE WEAPON", "China's orbit test", scene_space),
    ("PAKISTAN MINE", "Militants kill 8", scene_mine),
    ("TUNNEL FIRE", "26 killed in Fujian", scene_tunnel),
    ("GAMBIA VOTES", "Barrow leads early", scene_gambia),
    ("NVIDIA SINKS", "BTC under $42,000", scene_nvidia),
    ("WALTZ NAMED", "Trump's press pick", scene_waltz),
    ("BEIRUT CLASH", "Blast hits troops", scene_beirut),
    ("DRC REBELS", "Near Uvira now", scene_drc),
    ("VENEZUELA", "Machado convoy hit", scene_venezuela),
    ("ECUADOR FLOODS", "Rains flood towns", scene_ecuador),
    ("GAZA STRIKE", "Commander killed", scene_gaza),
]

for i, (l1, l2, fn) in enumerate(TILES):
    r, c = divmod(i, 4)
    x = TX0 + c * (TW + GAP); y = TY0 + r * (TH + GAP)
    assert fit(l1, F24B, TW - 12), f"line1 too wide: {l1}"
    assert fit(l2, F24, TW - 12), f"line2 too wide: {l2}"
    d.rectangle([x, y, x + TW, y + TH], fill=WHITE, outline=(200, 195, 180), width=1)
    fn(x + 1, y + 1, TW - 2, 72)
    text(x + 8, y + 76, l1, F24B, INK)
    text(x + 8, y + 100, l2, F24, (70, 75, 85))

# ---------------------------------------------------------------- timeline strip (GMT, 6 Dec)
TL_Y0, TL_Y1 = 664, 736
d.rectangle([0, TL_Y0, W, TL_Y1], fill=NAVY2)
TL = [("00:21", "AZORES FLOODS"), ("02:51", "FORT HOOD"), ("03:00", "BARROW LEADS"),
      ("05:45", "ECUADOR FLOODS"), ("05:48", "MACHADO HIT"), ("06:17", "GAZA STRIKE")]
for i, (t, lab) in enumerate(TL):
    r, c = divmod(i, 3)
    x = 16 + c * 340; y = TL_Y0 + 6 + r * 32
    s = t + "  " + lab
    assert fit(s, F24B, 330), f"timeline too wide: {s}"
    text(x, y, t, F24B, AMBER)
    text(x + d.textlength(t + "  ", font=F24B), y, lab, F24B, WHITE)

# ---------------------------------------------------------------- story list
LY = 744
text(16, LY, "MORE OF THE DAY", F26, NAVY)
text(1008, LY + 2, "BBC · REUTERS · AP · AL JAZEERA", F24, (90, 95, 105), anchor="ra")
LIST = [
    "US JOBS: Payrolls fell 6,000 in November; jobless rate down to 4.0%",
    "US STOCKS: Trading goes 23 hours a day, five days a week, from tonight",
    "INDIA: RBI lifts repo rate to 6% to fight rising inflation",
    "UK SPY CHIEF: Over 600,000 Russian troops killed in Ukraine",
    "IRAN: FM defends protest crackdown; CIA chief says oil income to end",
    "HORMUZ: Five oil tankers catch fire, Iran reports",
    "FRANCE: Russian tourist visas to be cut by half in 2027",
    "AUSTRALIA: Surfer dies in shark attack off eastern coast",
    "BETHLEHEM: Christmas tree lights up in a time of war",
    "DERBY TONIGHT: Spurs host Arsenal in the north London derby",
]
ly = LY + 32
for i, s in enumerate(LIST):
    assert fit(s, F24, W - 64), f"list line too wide: {s}"
    col = [RED, TEAL, NAVY2, (120, 70, 140), (180, 110, 20)][i % 5]
    d.rectangle([16, ly + 6, 28, ly + 18], fill=col)
    text(38, ly, s, F24, INK)
    ly += 24
assert ly <= 1024, f"list overflows: ends {ly}"

img.save("/home/hatch/workspace/makefun/scratch/news-image-20261206-r2/entry.png", optimize=True)
import os
print("saved", os.path.getsize("/home/hatch/workspace/makefun/scratch/news-image-20261206-r2/entry.png"), "bytes")
print("stories:", 1 + len(TILES) + len(LIST))
