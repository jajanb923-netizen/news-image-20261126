"""News image: THURSDAY 26 NOVEMBER 2026, one-page newspaper front.

Draws a rich front page in code (own 5x7 font, own PNG encoder,
Python 3.13 stdlib only, no network, fully deterministic: the same
bytes every run) to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

Stories (all first reported / happened Thu 26 Nov 2026, verified
against live news 27 Nov 2026 morning WIB):
  hero  EU summit, Brussels - 27 leaders wrestle over the EUR 1.58tn
        2028-34 budget and a EUR 45bn Ukraine loan; no deal day one.
  p1    Kim Jong Un tours two nuclear plants, orders wider tactical
        nuclear deployment, vows more weapons (KCNA, reported Thu).
  p2    US proposes tariffs on 14 economies - China 20%, India 25%,
        Vietnam 35% (USTR, 26 Nov).
  p3    Thanksgiving storm blacks out 800,000+; Macy's parade
        postponed, first time in 100 years; 2,000 flights delayed.
  p4    Illegal gold mine floods in Bogor, Indonesia, 100 metres
        underground after heavy rain (26 Nov).
  tick  Kuwait drone strike kills two Italians; ECB picks Hernandez
        de Cos; Gaza overnight strikes kill nine; Ebola passes 12,000.
"""

import os
import struct
import zlib

W, H = 1024, 1024

PAPER = (246, 241, 227)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY_D = (13, 25, 50)
GOLD = (201, 162, 39)
GOLD_L = (224, 186, 74)
RED = (178, 34, 34)
STEEL = (31, 78, 121)
TEAL = (43, 102, 102)
OCHRE = (138, 90, 30)
WHITE = (255, 255, 255)
BLACK = (12, 12, 12)
SKY_TOP = (18, 30, 56)
SKY_BOT = (52, 82, 116)

# 5x7 font: 7 rows of 5 bits, bit 4 = leftmost column.
FONT = {
    "A": (0b01110, 0b10001, 0b10001, 0b11111, 0b10001, 0b10001, 0b10001),
    "B": (0b11110, 0b10001, 0b10001, 0b11110, 0b10001, 0b10001, 0b11110),
    "C": (0b01110, 0b10001, 0b10000, 0b10000, 0b10000, 0b10001, 0b01110),
    "D": (0b11110, 0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b11110),
    "E": (0b11111, 0b10000, 0b10000, 0b11110, 0b10000, 0b10000, 0b11111),
    "F": (0b11111, 0b10000, 0b10000, 0b11110, 0b10000, 0b10000, 0b10000),
    "G": (0b01110, 0b10001, 0b10000, 0b10111, 0b10001, 0b10001, 0b01111),
    "H": (0b10001, 0b10001, 0b10001, 0b11111, 0b10001, 0b10001, 0b10001),
    "I": (0b01110, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0b01110),
    "J": (0b00111, 0b00010, 0b00010, 0b00010, 0b00010, 0b10010, 0b01100),
    "K": (0b10001, 0b10010, 0b10100, 0b11000, 0b10100, 0b10010, 0b10001),
    "L": (0b10000, 0b10000, 0b10000, 0b10000, 0b10000, 0b10000, 0b11111),
    "M": (0b10001, 0b11011, 0b10101, 0b10101, 0b10001, 0b10001, 0b10001),
    "N": (0b10001, 0b11001, 0b10101, 0b10011, 0b10001, 0b10001, 0b10001),
    "O": (0b01110, 0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01110),
    "P": (0b11110, 0b10001, 0b10001, 0b11110, 0b10000, 0b10000, 0b10000),
    "Q": (0b01110, 0b10001, 0b10001, 0b10001, 0b10101, 0b10010, 0b01101),
    "R": (0b11110, 0b10001, 0b10001, 0b11110, 0b10100, 0b10010, 0b10001),
    "S": (0b01111, 0b10000, 0b10000, 0b01110, 0b00001, 0b00001, 0b11110),
    "T": (0b11111, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0b00100),
    "U": (0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01110),
    "V": (0b10001, 0b10001, 0b10001, 0b10001, 0b10001, 0b01010, 0b00100),
    "W": (0b10001, 0b10001, 0b10001, 0b10101, 0b10101, 0b11011, 0b10001),
    "X": (0b10001, 0b10001, 0b01010, 0b00100, 0b01010, 0b10001, 0b10001),
    "Y": (0b10001, 0b10001, 0b01010, 0b00100, 0b00100, 0b00100, 0b00100),
    "Z": (0b11111, 0b00001, 0b00010, 0b00100, 0b01000, 0b10000, 0b11111),
    "0": (0b01110, 0b10001, 0b10011, 0b10101, 0b11001, 0b10001, 0b01110),
    "1": (0b00100, 0b01100, 0b00100, 0b00100, 0b00100, 0b00100, 0b01110),
    "2": (0b01110, 0b10001, 0b00001, 0b00010, 0b00100, 0b01000, 0b11111),
    "3": (0b11110, 0b00001, 0b00001, 0b01110, 0b00001, 0b00001, 0b11110),
    "4": (0b00010, 0b00110, 0b01010, 0b10010, 0b11111, 0b00010, 0b00010),
    "5": (0b11111, 0b10000, 0b11110, 0b00001, 0b00001, 0b10001, 0b01110),
    "6": (0b01110, 0b10000, 0b10000, 0b11110, 0b10001, 0b10001, 0b01110),
    "7": (0b11111, 0b00001, 0b00010, 0b00100, 0b01000, 0b01000, 0b01000),
    "8": (0b01110, 0b10001, 0b10001, 0b01110, 0b10001, 0b10001, 0b01110),
    "9": (0b01110, 0b10001, 0b10001, 0b01111, 0b00001, 0b00001, 0b01110),
    " ": (0, 0, 0, 0, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 0b01100, 0b01100),
    ",": (0, 0, 0, 0, 0b01100, 0b00100, 0b01000),
    ":": (0, 0b01100, 0b01100, 0, 0b01100, 0b01100, 0),
    ";": (0, 0b01100, 0b01100, 0, 0b01100, 0b00100, 0b01000),
    "'": (0b00100, 0b00100, 0b01000, 0, 0, 0, 0),
    '"': (0b01010, 0b01010, 0, 0, 0, 0, 0),
    "!": (0b00100, 0b00100, 0b00100, 0b00100, 0b00100, 0, 0b00100),
    "?": (0b01110, 0b10001, 0b00001, 0b00010, 0b00100, 0, 0b00100),
    "-": (0, 0, 0, 0b01110, 0, 0, 0),
    "(": (0b00010, 0b00100, 0b01000, 0b01000, 0b01000, 0b00100, 0b00010),
    ")": (0b01000, 0b00100, 0b00010, 0b00010, 0b00010, 0b00100, 0b01000),
    "/": (0b00001, 0b00010, 0b00010, 0b00100, 0b01000, 0b01000, 0b10000),
    "%": (0b11001, 0b11010, 0b00010, 0b00100, 0b01000, 0b01011, 0b10011),
    "+": (0, 0b00100, 0b00100, 0b11111, 0b00100, 0b00100, 0),
    "=": (0, 0, 0b11111, 0, 0b11111, 0, 0),
    "&": (0b01100, 0b10010, 0b10100, 0b01000, 0b10101, 0b10010, 0b01101),
    "$": (0b00100, 0b01111, 0b10100, 0b01110, 0b00101, 0b11110, 0b00100),
    "#": (0b01010, 0b01010, 0b11111, 0b01010, 0b11111, 0b01010, 0b01010),
    "€": (0b00110, 0b01000, 0b11110, 0b01000, 0b11110, 0b01000, 0b00110),
    "•": (0, 0, 0b01100, 0b01100, 0b01100, 0, 0),
}


def new_canvas():
    buf = bytearray(W * H * 3)
    for i in range(0, len(buf), 3):
        buf[i] = PAPER[0]
        buf[i + 1] = PAPER[1]
        buf[i + 2] = PAPER[2]
    return buf


def px(buf, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = c[0]
        buf[i + 1] = c[1]
        buf[i + 2] = c[2]


def fill(buf, x, y, w, h, c):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            buf[i] = c[0]
            buf[i + 1] = c[1]
            buf[i + 2] = c[2]


def hline(buf, x0, x1, y, c, t=1):
    for t2 in range(t):
        for x in range(min(x0, x1), max(x0, x1) + 1):
            px(buf, x, y + t2, c)


def vline(buf, x, y0, y1, c, t=1):
    for t2 in range(t):
        for y in range(min(y0, y1), max(y0, y1) + 1):
            px(buf, x + t2, y, c)


def line(buf, x0, y0, x1, y1, c, t=1):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    x, y = x0, y0
    while True:
        for a in range(t):
            for b in range(t):
                px(buf, x + a, y + b, c)
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x += sx
        if e2 <= dx:
            err += dx
            y += sy


def circle(buf, cx, cy, r, c, fill_in=False):
    x = 0
    y = r
    d = 1 - r
    pts = []
    while x <= y:
        pts += [(cx + x, cy + y), (cx - x, cy + y), (cx + x, cy - y),
                (cx - x, cy - y), (cx + y, cy + x), (cx - y, cy + x),
                (cx + y, cy - x), (cx - y, cy - x)]
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
    if fill_in:
        for yy in range(cy - r, cy + r + 1):
            row = [p[0] for p in pts if p[1] == yy]
            if row:
                for xx in range(min(row), max(row) + 1):
                    px(buf, xx, yy, c)
    else:
        for (xx, yy) in pts:
            px(buf, xx, yy, c)


def ellipse_pts(cx, cy, rx, ry, rot_deg, n=48):
    import math
    rot = math.radians(rot_deg)
    cr = math.cos(rot)
    sr = math.sin(rot)
    out = []
    for k in range(n + 1):
        t = 2 * math.pi * k / n
        ex = rx * math.cos(t)
        ey = ry * math.sin(t)
        out.append((int(round(cx + ex * cr - ey * sr)),
                    int(round(cy + ex * sr + ey * cr))))
    return out


def polyline(buf, pts, c, t=1):
    for a, b in zip(pts, pts[1:]):
        line(buf, a[0], a[1], b[0], b[1], c, t)


def star5(buf, cx, cy, r, c):
    import math
    outer = []
    inner = []
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        outer.append((cx + int(round(r * math.cos(a))),
                      cy + int(round(r * math.sin(a)))))
        a2 = a + math.pi / 5
        inner.append((cx + int(round(r * 0.45 * math.cos(a2))),
                      cy + int(round(r * 0.45 * math.sin(a2)))))
    pts = []
    for k in range(5):
        pts.append(outer[k])
        pts.append(inner[k])
    pts.append(outer[0])
    polyline(buf, pts, c, 1)
    fill(buf, cx - 1, cy - 1, 3, 3, c)


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(buf, x, y, s, scale, c, align="l"):
    w = text_w(s, scale)
    if align == "c":
        x -= w // 2
    elif align == "r":
        x -= w
    for ch in s:
        g = FONT.get(ch, FONT[" "])
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    fill(buf, x + col * scale, y + row * scale,
                         scale, scale, c)
        x += 6 * scale
    return w


def wrap(s, max_chars):
    words = s.split(" ")
    lines = []
    cur = ""
    for wd in words:
        if cur == "":
            cur = wd
        elif len(cur) + 1 + len(wd) <= max_chars:
            cur += " " + wd
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(buf):
    fill(buf, 0, 0, W, 104, NAVY)
    fill(buf, 0, 104, W, 4, GOLD)
    draw_text(buf, W // 2, 14, "THE WORLD TODAY", 5, GOLD_L, "c")
    draw_text(buf, 24, 68, "THURSDAY 26 NOVEMBER 2026", 2, WHITE, "l")
    draw_text(buf, W - 24, 68, "ONE DAY - ONE PAGE", 2, GOLD_L, "r")


def draw_hero(buf):
    x0, y0, w, h = 24, 116, 976, 174
    # dusk sky: horizontal bands
    bands = 12
    for b in range(bands):
        t = b / (bands - 1)
        c = (int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t),
             int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t),
             int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t))
        fill(buf, x0, y0 + b * h // bands, w, h // bands + 1, c)
    # EU star ring, gold, above the skyline
    import math
    cx, cy, rr = x0 + w // 2, y0 + 62, 56
    for k in range(12):
        a = -math.pi / 2 + k * 2 * math.pi / 12
        sx = cx + int(round(rr * math.cos(a)))
        sy = cy + int(round(rr * math.sin(a)))
        star5(buf, sx, sy, 7, GOLD_L)
    # Brussels skyline silhouettes
    base = y0 + h
    heights = [58, 92, 66, 118, 78, 52, 96, 62, 84, 70]
    bw = w // len(heights)
    for i, hh in enumerate(heights):
        bx = x0 + i * bw
        fill(buf, bx + 3, base - hh, bw - 6, hh, NAVY_D)
        # lit windows, deterministic pattern
        for wy in range(base - hh + 8, base - 8, 12):
            for wx in range(bx + 8, bx + bw - 8, 12):
                if (wx * 7 + wy * 13) % 5 == 0:
                    fill(buf, wx, wy, 3, 4, GOLD_L)
    # town-hall spire on the tallest block
    sx = x0 + 3 * bw + bw // 2
    fill(buf, sx - 4, base - 118 - 34, 8, 34, NAVY_D)
    line(buf, sx - 4, base - 118 - 34, sx, base - 118 - 52, NAVY_D, 2)
    line(buf, sx + 4, base - 118 - 34, sx, base - 118 - 52, NAVY_D, 2)
    # NO DEAL YET stamp, bottom right of the scene
    sx0, sy0, sw, sh = x0 + w - 268, y0 + h - 52, 244, 40
    fill(buf, sx0, sy0, sw, sh, PAPER)
    for t in range(3):
        hline(buf, sx0 + t, sx0 + sw - 1 - t, sy0 + t, RED)
        hline(buf, sx0 + t, sx0 + sw - 1 - t, sy0 + sh - 1 - t, RED)
        vline(buf, sx0 + t, sy0 + t, sy0 + sh - 1 - t, RED)
        vline(buf, sx0 + sw - 1 - t, sy0 + t, sy0 + sh - 1 - t, RED)
    draw_text(buf, sx0 + sw // 2, sy0 + 13, "NO DEAL YET", 2, RED, "c")
    # headline + sub below the scene
    draw_text(buf, W // 2, 300, "EU LEADERS WRESTLE OVER", 3, NAVY, "c")
    draw_text(buf, W // 2, 328, "€1.6 TRILLION BUDGET", 3, NAVY, "c")
    draw_text(buf, W // 2, 362,
              "NO DEAL ON DAY ONE IN BRUSSELS - UKRAINE'S €45BN LOAN ALSO STUCK",
              2, INK, "c")
    draw_text(buf, W // 2, 384, "LEADERS RETURN 17-18 DEC TO TRY AGAIN", 2,
              INK, "c")


def draw_atom(buf, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    for rot in (0, 60, 120):
        polyline(buf, ellipse_pts(cx, cy, s // 2 - 4, s // 5, rot), c, 2)
    circle(buf, cx, cy, 5, c, fill_in=True)


def draw_bars(buf, x, y, s, c):
    bw = s // 5
    hs = [s // 3, s // 2, s * 2 // 3]
    for i, hh in enumerate(hs):
        fill(buf, x + 6 + i * (bw + 6), y + s - 8 - hh, bw, hh, c)
    line(buf, x + 2, y + s - 8, x + s - 2, y + s - 8, c, 2)


def draw_storm(buf, x, y, s, c):
    circle(buf, x + s // 3, y + s // 3, s // 5, c, fill_in=True)
    circle(buf, x + s * 2 // 3, y + s // 3, s // 4, c, fill_in=True)
    circle(buf, x + s // 2, y + s // 4, s // 4, c, fill_in=True)
    fill(buf, x + s // 4, y + s // 3 - 2, s // 2, s // 6, c)
    line(buf, x + s // 3, y + s * 2 // 3, x + s // 3 - 4, y + s - 10, c, 2)
    line(buf, x + s // 2, y + s * 2 // 3, x + s // 2 - 4, y + s - 10, c, 2)
    line(buf, x + s * 2 // 3, y + s * 2 // 3, x + s * 2 // 3 - 4, y + s - 10,
         c, 2)
    polyline(buf, [(x + s * 3 // 4, y + s // 2),
                   (x + s * 3 // 4 - 8, y + s * 3 // 4),
                   (x + s * 3 // 4 - 2, y + s * 3 // 4),
                   (x + s * 3 // 4 - 10, y + s - 6)], GOLD, 3)


def draw_mine(buf, x, y, s, c):
    # mountain + tunnel mouth + water
    polyline(buf, [(x + 4, y + s - 8), (x + s // 2, y + 6),
                   (x + s - 4, y + s - 8)], c, 4)
    line(buf, x + 4, y + s - 8, x + s - 4, y + s - 8, c, 4)
    circle(buf, x + s // 2, y + s - 30, 14, GOLD, fill_in=False)
    circle(buf, x + s // 2, y + s - 30, 11, BLACK, fill_in=True)
    for k, yy in enumerate((y + s - 16, y + s - 9)):
        for xx in range(x + 4, x + s - 4, 8):
            px(buf, xx + (k * 4), yy, STEEL)
            px(buf, xx + 1 + (k * 4), yy, STEEL)
            px(buf, xx + 2 + (k * 4), yy + 1, STEEL)


def draw_panel(buf, x, y, w, h, color, headline, pic, body, fact):
    fill(buf, x, y, w, 34, color)
    draw_text(buf, x + 14, y + 10, headline, 2, WHITE, "l")
    # thin gold rule under header
    fill(buf, x, y + 34, w, 3, GOLD)
    # pictogram box, larger in v2 so panels read fuller
    px0, py0, ps = x + 14, y + 50, 110
    fill(buf, px0 - 2, py0 - 2, ps + 4, ps + 4, NAVY)
    fill(buf, px0, py0, ps, ps, PAPER)
    pic(buf, px0, py0, ps, color)
    # body text right of pictogram
    tx = x + 138
    ly = y + 50
    for ln in body:
        draw_text(buf, tx, ly, ln, 2, INK, "l")
        ly += 19
    # fact strip sits just below the pictogram zone, not pinned to
    # the panel bottom (v1 left a hollow band there)
    fy = y + 168
    fill(buf, x + 14, fy, w - 28, 24, GOLD)
    draw_text(buf, x + w // 2, fy + 5, fact, 2, NAVY_D, "c")


def draw_ticker(buf, y):
    fill(buf, 0, y, W, 52, BLACK)
    draw_text(buf, 24, y + 7,
              "KUWAIT: DRONE STRIKE KILLS TWO ITALIANS - IRAN DENIES ROLE",
              2, WHITE, "l")
    draw_text(buf, 24, y + 29,
              "ECB PICKS HERNANDEZ DE COS • GAZA STRIKES KILL NINE • EBOLA TOPS 12,000 IN DR CONGO",
              2, WHITE, "l")


def build():
    buf = new_canvas()
    # outer border
    for t in range(3):
        hline(buf, t, W - 1 - t, t, NAVY)
        hline(buf, t, W - 1 - t, H - 1 - t, NAVY)
        vline(buf, t, t, H - 1 - t, NAVY)
        vline(buf, W - 1 - t, t, H - 1 - t, NAVY)
    draw_masthead(buf)
    draw_hero(buf)
    # divider
    fill(buf, 24, 404, 976, 3, NAVY)
    pw, ph = 484, 228
    draw_panel(buf, 24, 416, pw, ph, RED, "KIM'S NUCLEAR PUSH", draw_atom,
               ["KIM TOURS TWO NUCLEAR",
                "PLANTS, ORDERS WIDER",
                "TACTICAL DEPLOYMENT",
                "AND VOWS MORE WEAPONS"],
               "'NUCLEAR CAPABILITY IS NOW A REALITY'")
    draw_panel(buf, 516, 416, pw, ph, STEEL, "TARIFFS ON 14 ECONOMIES",
               draw_bars,
               ["WASHINGTON PROPOSES",
                "TARIFFS ON 14 ECONOMIES",
                "CHINA 20%, INDIA 25%,",
                "VIETNAM 35%."],
               "PUBLIC HEARING SET FOR 25 JAN")
    draw_panel(buf, 24, 652, pw, ph, TEAL, "THANKSGIVING STORM",
               draw_storm,
               ["STORM BLACKS OUT 800,000",
                "ON THANKSGIVING; MACY'S",
                "PARADE POSTPONED",
                "2,000 FLIGHTS DELAYED"],
               "FIRST POSTPONEMENT IN 100 YEARS")
    draw_panel(buf, 516, 652, pw, ph, OCHRE, "BOGOR MINE FLOOD",
               draw_mine,
               ["ILLEGAL GOLD MINE FLOODS",
                "IN BOGOR, INDONESIA,",
                "AFTER HEAVY RAIN",
                "100 METRES UNDERGROUND"],
               "13 DEAD - 13 MISSING")
    draw_ticker(buf, 892)
    draw_text(buf, W // 2, 970, "THE WORLD TODAY - THURSDAY 26 NOVEMBER 2026",
              2, NAVY, "c")
    return buf


def encode_png(buf):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += buf[y * W * 3:(y + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack(">I", len(data)) + typ + data
        return c + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
            chunk(b"IDAT", comp) + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "./out"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(encode_png(build()))


if __name__ == "__main__":
    main()
