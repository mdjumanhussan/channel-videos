"""Episode: why a candle flame always points up, and why in space it turns into a blue ball (buoyancy and convection).
Sources: NASA image article 'Candle Flame - 1g vs Microgravity' (30 Apr 2020: 'gravity-driven buoyant convection causes a
candle flame to be teardrop-shaped' and 'carries soot to the flame's tip, which makes it yellow'; in microgravity, 'where
convective flows are absent, the flame is spherical, soot-free and blue'). NASA SVS 'NASA Studies Fire in Microgravity'
(6 May 2026: the typical shape 'is caused by less dense warm air rising to be replaced by cooler ambient air from below';
in microgravity that circulation does not happen, creating a spherical flame). Christopher S. Baird, West Texas A&M,
'What makes heat rise?' (10 Jul 2014: 'Heat does not rise, hot air does'; heated fluids become less dense and are pushed
up by colder, denser fluid 'being pulled more strongly down by gravity'; in a spinning candle experiment the flame points
toward the centre of rotation). TU Delft 'Show the Physics' demo 'Falling candle' (a tealight under a jar dropped about
half a metre goes out much faster than in a closed jar at rest; in free fall convection stops and so does the oxygen
supply). Scientific American, Kenneth D. Schlecht (SUNY Brockport) 'How does a flame behave in zero gravity?' (hot
combustion products expand, become less dense and rise; fresh air moves in; without convection the products pile up
around the flame and can block oxygen). UIUC Physics Van Q&A 'Candles in Microgravity' (2007: spherical flame, cooler,
virtually no smoke, without ventilation it 'will eventually burn itself out'). Hong Kong Observatory 'Why is candlelight
yellow?' (soot particles heated up 'glow with a bright yellow light'). Wikipedia 'Flame' (heat vaporises the fuel and the
vapour burns; blue often seen near the base of a candle where soot is less concentrated; microgravity flames bluer).
No numbers are invented; the falling-jar comparison is shown without times."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why Flames Point Up"
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = "Why does a flame point up?"            # 26 chars
HITS = [(0, 2, 0.0), (2, 2, 0.0), (7, 1, 0.0)]         # 'blue ball in space'; 'pushes the hot gas up'; 'a sphere'
THUMB = ['IN SPACE,', 'A FLAME IS', 'A BALL']
THUMB_COLS = [INK, INK, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 2): 0.5, (2, 3): 0.8, (5, 1): 1.4, (6, 3): 0.6}
SHORT_PAUSES = {(0, 1): 0.3}

# Colour code: flame / hot gas = YE and FLAME_O; cool air = CY; gravity = PU; soot = SOOT; blue flame = BLUE.
FLAME_O = (255, 140, 40); FLAME_Y = (255, 222, 110); FLAME_W = (255, 248, 220); BLUE = (80, 140, 255)
SOOT = (70, 60, 60); WAX = (236, 226, 204); WAX_D = (196, 182, 156); QUIZ_BG = (52, 26, 58); WATER = (40, 90, 160)
SPACE = (6, 8, 22)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=64, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=64, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def pill(c, x, y, txt, col, a, size=30, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 46
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def rot(pts, cx, cy, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]

# ---------- shapes ----------
def flame_pts(x, y, h, w, d=-math.pi / 2, n=28):
    """Teardrop outline: base at (x, y), tip h away in direction d (radians; -pi/2 = up)."""
    left, right = [], []
    for i in range(n + 1):
        s = i / n
        half = w * (math.sin(math.pi * min(1, s * 1.25)) ** .7) * (1 - s) ** .55 if s < 1 else 0
        if s < .2: half = w * (s / .2) ** .5 * (math.sin(math.pi * .25) ** .7) * .8 ** .55
        left.append((-half, -h * s)); right.append((half, -h * s))
    pts = right + left[::-1]
    ang = d + math.pi / 2
    ca, sa = math.cos(ang), math.sin(ang)
    return [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]

def flame(c, x, y, h, a=1.0, d=-math.pi / 2, t=0.0, w=None, bg=BG, blue=1.0, dim=1.0):
    """A candle flame (teardrop) with an orange edge, yellow body, white core and a blue skirt at the base."""
    if a <= .01 or h < 2: return
    h = h * (1 + .035 * math.sin(t * 9.3) + .02 * math.sin(t * 23))
    w = w or h * .3
    aa = a * dim
    poly(c, flame_pts(x, y + h * .04, h * 1.08, w * 1.25, d), mix(FLAME_O, .35, bg), aa, bg)
    poly(c, flame_pts(x, y, h, w, d), FLAME_O, aa, bg)
    poly(c, flame_pts(x, y, h * .82, w * .78, d), FLAME_Y, aa, bg)
    poly(c, flame_pts(x, y, h * .45, w * .42, d), FLAME_W, aa, bg)
    if blue > .01:
        ux, uy = math.cos(d), math.sin(d)
        c.circ(x + ux * h * .06, y + uy * h * .06, w * .5, BLUE, aa * blue * .9, bg=bg)
        c.circ(x + ux * h * .2, y + uy * h * .2, w * .22, FLAME_W, aa * .7, bg=FLAME_Y)

def ball(c, x, y, r, a=1.0, t=0.0, bg=SPACE, dim=1.0):
    """The microgravity flame: a soft blue sphere around the wick."""
    if a <= .01: return
    r = r * (1 + .02 * math.sin(t * 3))
    for k, (rr_, col, al) in enumerate(((1.35, BLUE, .18), (1.15, BLUE, .35), (1.0, (90, 150, 255), .75), (.72, (130, 180, 255), .8), (.4, (200, 220, 255), .7))):
        c.circ(x, y, r * rr_, col, a * al * dim, bg=bg)

def candle(c, x, y, h, wdt=70, a=1.0, ang=0.0, bg=BG, wick=True):
    """Candle standing on (x, y), height h, tilted by ang (radians, + = clockwise). Returns the wick tip."""
    if a <= .01: return rot([(x, y - h - 28)], x, y, ang)[0]
    body = rot([(x - wdt / 2, y), (x + wdt / 2, y), (x + wdt / 2, y - h), (x - wdt / 2, y - h)], x, y, ang)
    poly(c, body, WAX, a, bg)
    shade = rot([(x + wdt / 2 - 16, y), (x + wdt / 2, y), (x + wdt / 2, y - h), (x + wdt / 2 - 16, y - h)], x, y, ang)
    poly(c, shade, WAX_D, a, bg)
    top = rot([(x - wdt / 2, y - h), (x + wdt / 2, y - h)], x, y, ang)
    c.line(top, (250, 244, 230), 6, a, bg)
    if wick:
        wk = rot([(x, y - h), (x, y - h - 26)], x, y, ang)
        c.line(wk, (40, 34, 30), 6, a, bg)
    return rot([(x, y - h - 28)], x, y, ang)[0]

def tealight(c, x, y, a=1.0, bg=BG):
    if a <= .01: return (x, y - 40)
    c.rr(x - 60, y - 30, x + 60, y, 6, (190, 196, 210), a, bg=bg)
    c.rr(x - 52, y - 34, x + 52, y - 26, 4, WAX, a, bg=bg)
    c.line([(x, y - 34), (x, y - 52)], (40, 34, 30), 5, a, bg)
    return (x, y - 54)

def jar(c, x, y, a=1.0, bg=BG):
    """Upside-down glass jar standing on (x, y)."""
    if a <= .01: return
    c.rr(x - 120, y - 300, x + 120, y, 40, None, a, outline=(170, 200, 230), ow=6, bg=bg)
    c.line([(x - 80, y - 260), (x - 80, y - 60)], (200, 225, 245), 4, a * .5, bg)

def stars(c, x0, y0, x1, y1, a, seed=3, bg=SPACE):
    import random
    rnd = random.Random(seed)
    for _ in range(40):
        c.circ(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.choice((2, 2, 3)), INK, a * rnd.uniform(.3, .9), bg=bg)

def porthole(c, x, y, r, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, r + 26, (90, 100, 130), a, bg=bg)
    c.circ(x, y, r, SPACE, a, bg=(90, 100, 130))
    for k in range(8):
        th = k * math.pi / 4
        c.circ(x + (r + 13) * math.cos(th), y + (r + 13) * math.sin(th), 6, (60, 66, 90), a, bg=(90, 100, 130))

def dots(c, pts, col, r, a, bg=BG):
    for px, py in pts: c.circ(px, py, r, col, a, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Tip a candle. The flame ', INK), ("doesn't tip", YE)],
                 [('It swings back, and points ', INK), ('straight up', YE)],
                 [('In space: a small ', INK), ('blue ball', CY)],
                 [('So why does a flame ', INK), ('point up', YE), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    tilt = .75 * fd(T(0), .6, 1.4) if T(0) > -.1 else 0
    cx = 620 if m2 < .01 else 620 - 80 * m2
    tip = candle(c, cx, 800, 300, 80, 1, tilt)
    # the flame lags a little as the candle tips, then settles pointing straight up
    swing = math.sin(min(T(0), 3) * 3.2) * .5 * math.exp(-max(0, T(0) - .6) * 1.3) if T(0) > .6 else 0
    flame(c, tip[0], tip[1], 190, 1, -math.pi / 2 + swing, t)
    if m1 > .01:
        c.line([(tip[0], tip[1] - 30), (tip[0], tip[1] - 300)], YE, 4, m1 * .6 * (1 - m3))
        c.arrow(tip[0], tip[1] - 220, tip[0], tip[1] - 300, YE, 5, m1 * (1 - m3), 18)
        pill(c, tip[0], 860 - 0, 'still points up', YE, m1 * (1 - m2), 30)
    if m2 > .01:
        px, py = 1340, 540
        porthole(c, px, py, 230, m2)
        stars(c, px - 200, py - 200, px + 200, py + 200, m2 * .8)
        tp = candle(c, px, py + 160, 140, 46, m2, 0, SPACE)
        ball(c, tp[0], tp[1] - 30, 70 * fd(T(2), .3, 1.0), m2, t)
        c.text(px, py + 300, 'in space', 34, CY, m2, w='Bold')
    if m3 > .01:
        c.text(980, 520, '?', 160, YE, m3 * (.6 + .4 * math.sin(t * 4)), w='Bold')

def s_burn(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('What ', INK), ('is', YE), (' a flame, really?', INK)],
                 [('Heat melts the wax. It ', INK), ('climbs the wick', FLAME_O)],
                 [('Near the flame it turns to ', INK), ('gas', YE), ('. The gas burns', INK)],
                 [('A flame is a stream of ', INK), ('very hot gas', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    x, base = 860, 860
    tip = candle(c, x, base, 300, 150, 1)
    # melted pool on top
    c.rr(x - 66, base - 312, x + 66, base - 296, 8, (255, 236, 190), .4 + .6 * m1)
    flame(c, tip[0], tip[1], 230, 1, t=t, w=60)
    if m1 > .01:
        a1 = m1 * (1 - m3 * .6)
        for k in range(4):
            p = ((t * .8 + k / 4) % 1)
            c.circ(x + 8, base - 300 - 24 * p, 5, (255, 236, 190), a1 * (1 - p))
        c.arrow(1060, base - 230, x + 90, base - 296, FLAME_O, 5, a1, 18)
        c.text(1080, base - 230, 'melted wax climbs the wick', 32, FLAME_O, a1, 'lm', w='Bold')
    if m2 > .01:
        a2 = m2 * (1 - m3 * .6)
        for k in range(10):
            p = ((t * .6 + k / 10) % 1)
            c.circ(tip[0] - 20 + 40 * ((k * 37) % 10) / 10, tip[1] + 10 - 60 * p, 4, YE, a2 * (1 - p) * .9)
        c.arrow(1060, tip[1] - 20, tip[0] + 60, tip[1] - 20, YE, 5, a2, 18)
        c.text(1080, tip[1] - 20, 'wax gas: this is what burns', 32, YE, a2, 'lm', w='Bold')
        c.text(660, tip[1] - 60, 'not the wick', 28, DIM, a2 * (1 - m3), 'rm', w='Medium')
        c.text(660, tip[1] - 24, 'not solid wax', 28, DIM, a2 * (1 - m3), 'rm', w='Medium')
    if m3 > .01:
        c.arrow(1060, tip[1] - 150, tip[0] + 50, tip[1] - 150, YE, 5, m3, 18)
        c.text(1080, tip[1] - 150, 'hot, glowing gas', 40, YE, m3, 'lm', w='Bold')

def s_rise(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Hot gas ', YE), ('spreads out. A cupful ', INK), ('weighs less', YE)],
                 [('Gravity', PU), (' pulls the heavier ', INK), ('cool air', CY), (' down harder', INK)],
                 [('It slides under, and ', INK), ('pushes the hot gas up', YE)],
                 [("Heat doesn't rise. ", INK), ('Hot gas is pushed up', YE)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    ak = a0 * (1 - m2)
    if ak > .01:
        import random
        rnd = random.Random(5)
        for j, (cx, col, n, sp, lab) in enumerate(((620, CY, 46, .6, 'cool air'), (1300, YE, 12, 2.4, 'hot gas'))):
            c.rr(cx - 170, 330, cx + 170, 700, 30, CARD, ak, outline=col, ow=4)
            for k in range(n):
                bx, by = rnd.uniform(cx - 140, cx + 140), rnd.uniform(360, 670)
                ph = rnd.uniform(0, 6.28)
                dx = 14 * sp * math.sin(t * sp * 1.7 + ph); dy = 14 * sp * math.cos(t * sp * 1.3 + ph)
                c.circ(max(cx - 150, min(cx + 150, bx + dx)), max(345, min(685, by + dy)), 11, col, ak, bg=CARD)
            c.text(cx, 750, lab, 36, col, ak, w='Bold')
        c.text(960, 820, 'same cupful, fewer molecules', 30, DIM, ak, w='Medium')
        if m1 > .01:
            gy = fd(T(1), .2, .6)
            c.arrow(620, 360, 620, 360 + 300 * gy, PU, 10, m1 * ak, 28)
            c.arrow(1300, 360, 1300, 360 + 110 * gy, PU, 5, m1 * ak, 18)
            c.text(960, 300 + 0, 'gravity pulls harder on the heavier cupful', 30, PU, m1 * ak, w='Bold')
    if m2 > .01:
        a2 = m2 * (1 - m3 * .3)
        # water tank with a beach ball let go at the bottom
        c.rr(560, 300, 1360, 770, 20, WATER, a2)
        for k in range(6):
            yy = 330 + k * 80 + 10 * math.sin(t * 2 + k)
            c.line([(600, yy), (1320, yy)], mix(INK, .12, WATER), 2, a2, WATER)
        p = fd(T(2), .4, 1.6)
        by = 700 - 360 * p
        c.circ(960, by, 60, PK, a2, bg=WATER)
        poly(c, [(960, by - 60), (1003, by - 43), (960, by), (917, by - 43)], INK, a2, PK)
        c.arrow(780, 750, 900, 720, CY, 6, a2 * (1 - p), 18); c.arrow(1140, 750, 1020, 720, CY, 6, a2 * (1 - p), 18)
        c.arrow(1060, by + 40, 1060, by - 80, YE, 6, a2, 20)
        c.text(1440, 520, 'like a beach ball', 32, INK, a2, 'lm', w='Bold')
        c.text(1440, 562, 'let go under water', 32, INK, a2, 'lm', w='Bold')
    if m3 > .01:
        pill(c, 960, 830, 'cool, heavier air pushes the light, hot gas up', YE, m3, 30)

def s_flow(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('This sets up a steady ', INK), ('flow', YE)],
                 [('Hot gas', YE), (' rushes up out of the top', INK)],
                 [('Fresh ', INK), ('cool air', CY), (' is pulled in from below', INK)],
                 [('That stream ', INK), ('stretches', YE), (' the flame into a teardrop', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    x, base = 960, 860
    tip = candle(c, x, base, 170, 110, 1)
    h = 220 + 50 * m3
    flame(c, tip[0], tip[1], h, 1, t=t, w=58 - 8 * m3)
    if m1 > .01:
        for k in range(12):
            p = ((t * .5 + k / 12) % 1)
            sx = tip[0] + 24 * math.sin(k * 1.7 + t * 2) * p
            c.circ(sx, tip[1] - h - 10 - 120 * p, 9, YE, m1 * (1 - p) * .85)
        c.arrow(tip[0] + 120, tip[1] - h + 40, tip[0] + 120, tip[1] - h - 120, YE, 6, m1, 20)
        c.text(tip[0] + 150, tip[1] - h - 50, 'hot gas up', 34, YE, m1, 'lm', w='Bold')
    if m2 > .01:
        for side in (-1, 1):
            for k in range(6):
                p = ((t * .45 + k / 6) % 1)
                px = tip[0] + side * (420 - 380 * p)
                py = tip[1] + 140 - 140 * p ** 2
                c.circ(px, py, 9, CY, m2 * min(1, p * 4) * (1 - p * .5))
            c.arrow(tip[0] + side * 400, tip[1] + 130, tip[0] + side * 120, tip[1] + 40, CY, 6, m2, 20)
        c.text(tip[0] - 440, tip[1] + 60, 'fresh air in', 32, CY, m2, 'rm', w='Bold')
        c.text(tip[0] - 440, tip[1] + 100, 'with new oxygen', 28, CY, m2, 'rm', w='Medium')
    if m3 > .01:
        pts = flame_pts(tip[0], tip[1], h * 1.06, 70)
        c.line(pts + [pts[0]], INK, 3, m3 * .7)
        c.text(tip[0] - 160, tip[1] - h * .55, 'teardrop', 36, INK, m3, 'rm', w='Bold')

def s_colours(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The flow even sets the ', INK), ('colours', YE)],
                 [('Tiny specks of ', INK), ('soot', FLAME_O), (' are carried up', INK)],
                 [('So hot they ', INK), ('glow yellow', YE)],
                 [('At the base, less soot: often ', INK), ('blue', BLUE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    x, y = 860, 770
    h = 500
    flame(c, x, y, h, 1, t=t, w=150, blue=.4 + .6 * m3)
    c.line([(x, y + 40), (x, y - 10)], (40, 34, 30), 10, 1)
    if m1 > .01:
        import random
        rnd = random.Random(9)
        for k in range(26):
            ph = rnd.random(); ox = rnd.uniform(-50, 50)
            p = (t * .35 + ph) % 1
            py = y - 60 - p * (h - 120)
            glow = fd(p, .15, .35) * m2
            col = mix(FLAME_Y, glow, SOOT)
            c.circ(x + ox * (1 - p * .6), py, 7 + 3 * glow, col, m1 * (1 - fd(p, .85, .15)), bg=FLAME_O)
        c.arrow(1120, y - 100, 1120, y - 360, FLAME_O, 6, m1, 20)
        c.text(1160, y - 230, 'soot carried up', 34, FLAME_O, m1 * (1 - m2), 'lm', w='Bold')
    if m2 > .01:
        c.text(1160, y - 230, 'hot soot glows yellow', 34, YE, m2, 'lm', w='Bold')
    if m3 > .01:
        c.circ(x, y - 20, 90, None, m3, outline=BLUE, ow=6)
        c.arrow(560, y - 20, x - 100, y - 20, BLUE, 6, m3, 20)
        c.text(540, y - 20, 'blue: little soot', 34, BLUE, m3, 'rm', w='Bold')

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('Spin a candle in a circle. ', INK), ('Which way', YE), (' does it point?', INK)],
                 [('Pause and ', INK), ('guess', YE)],
                 [('It leans ', INK), ('in', YE), (', toward the middle', INK)],
                 [('The spin flings the heavier ', INK), ('cool air', CY), (' outward', INK)],
                 [('"Up" means: away from where ', INK), ('cool air', CY), (' is pulled', INK)]], size=54, bg=QUIZ_BG)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    cx, cy, R = 760, 590, 220
    c.circ(cx, cy, R, None, a0, outline=(110, 80, 120), ow=4, bg=QUIZ_BG)
    c.circ(cx, cy, 12, INK, a0, bg=QUIZ_BG)
    c.text(cx, cy + 40, 'centre', 24, DIM, a0, w='Medium', bg=QUIZ_BG)
    th = t * 1.1
    px, py = cx + R * math.cos(th), cy + R * math.sin(th)
    c.line([(cx, cy), (px, py)], (110, 80, 120), 4, a0, QUIZ_BG)
    c.circ(px, py, 26, WAX, a0, bg=QUIZ_BG)
    c.text(cx, cy - R - 40, 'seen from above', 26, DIM, a0, w='Medium', bg=QUIZ_BG)
    if m2 < .01:
        for k, dd in enumerate((0, math.pi / 2, math.pi)):
            ang = th + dd
            c.arrow(px, py, px + 90 * math.cos(ang), py + 90 * math.sin(ang), DIM, 4, a0 * .7, 14, )
        if m1 > .01:
            r = 3.2 - T(1); c.circ(1420, 580, 80, None, m1, outline=YE, ow=8, bg=QUIZ_BG)
            if r > 0: c.text(1420, 580, str(int(r) + 1) if r < 3 else '3', 80, YE, m1, w='Bold', bg=QUIZ_BG)
        else:
            c.text(1420, 520, 'out?', 44, DIM, a0, w='Bold', bg=QUIZ_BG)
            c.text(1420, 590, 'along?', 44, DIM, a0, w='Bold', bg=QUIZ_BG)
            c.text(1420, 660, 'in?', 44, DIM, a0, w='Bold', bg=QUIZ_BG)
    else:
        flame(c, px, py, 150 * m2, a0, th + math.pi, t, w=40, bg=QUIZ_BG)
        c.text(1420, 560, 'inward', 60, YE, m2, w='Bold', bg=QUIZ_BG)
        c.text(1420, 630, 'toward the centre', 32, INK, m2, w='Medium', bg=QUIZ_BG)
    if m3 > .01:
        for k in range(10):
            ang = th + (k - 5) * .18
            p = ((t * .8 + k * .13) % 1)
            rr_ = R + 30 + 70 * p
            c.circ(cx + rr_ * math.cos(ang), cy + rr_ * math.sin(ang), 8, CY, m3 * (1 - p), bg=QUIZ_BG)
        c.text(1420, 720, 'cool air flung out', 30, CY, m3, w='Bold', bg=QUIZ_BG)
    if m4 > .01:
        c.text(1420, 780, 'hot gas pushed in', 30, YE, m4, w='Bold', bg=QUIZ_BG)
    c.text(960, 870, 'Experiment described by Christopher Baird, West Texas A&M', 22, DIM, a0 * m2, w='Medium', bg=QUIZ_BG)

def s_drop(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Now take ', INK), ("gravity's pull", PU), (' away', INK)],
                 [('A candle under a jar is ', INK), ('dropped', YE)],
                 [('Falling: hot gas ', INK), ("doesn't rise", PK), ('. No fresh air', INK)],
                 [('The flame goes out ', INK), ('much faster', PK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    # left: jar at rest
    lx, ly = 600, 800
    tp = tealight(c, lx, ly, a0)
    flame(c, tp[0], tp[1], 110, a0, t=t, w=30)
    jar(c, lx, ly, a0)
    c.text(lx, ly + 50, 'jar at rest', 32, INK, a0, w='Bold')
    # right: jar falling (loops while line 1 plays, then the comparison)
    rx = 1320
    if m1 > .01:
        tt = max(0, T(1) - .3)
        cyc = tt % 2.4
        p = min(1, cyc / 1.1)
        yy = 480 + 320 * p * p
        dimf = 1 - fd(cyc, .2, .7)
        if m3 > .01: yy, dimf = 800, 0.0
        tp2 = tealight(c, rx, yy, m1)
        if m3 < .01: flame(c, tp2[0], tp2[1], 110 * (.4 + .6 * dimf), m1, t=t, w=30 * (.6 + .4 * dimf), dim=.25 + .75 * dimf, blue=1)
        else:
            for k in range(5):
                c.circ(tp2[0] + 10 * math.sin(t * 2 + k), tp2[1] - 20 - k * 26, 8 + k * 2, DIM, m3 * (.5 - k * .08))
            c.text(rx, yy - 140, 'out', 40, PK, m3, w='Bold')
        jar(c, rx, yy, m1)
        if m3 < .01:
            for k in range(3):
                c.line([(rx - 160 - k * 20, yy - 260 + k * 60), (rx - 160 - k * 20, yy - 330 + k * 60)], DIM, 4, m1 * .7 * (p > .05))
        c.text(rx, 850, 'jar falling (about half a metre)', 30, YE, m1, w='Bold')
    if m2 > .01:
        c.cross(rx + 200, 480, 70, PK, m2 * (1 - m3))
        c.text(rx + 200, 560, 'no flow', 30, PK, m2 * (1 - m3), w='Bold')
        for side in (-1, 1):
            c.arrow(lx + side * 220, 760, lx + side * 80, 740, CY, 5, m2, 16)
        c.arrow(lx, 380, lx, 300, YE, 5, m2, 16)
        c.text(lx, 270, 'flow keeps going', 28, GR, m2, w='Bold')
    if m3 > .01:
        pill(c, 960, 420, 'out much faster than the jar at rest', PK, m3, 30)
        c.text(960, 480, 'TU Delft classroom demo', 24, DIM, m3, w='Medium')

def s_space(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('In orbit, everything ', INK), ('falls together', PU), (', all the time', INK)],
                 [('No "up" for hot gas. NASA saw a ', INK), ('sphere', CY)],
                 [('No soot carried up, so it burns ', INK), ('blue', BLUE)],
                 [('Air only drifts in slowly: ', INK), ('a weaker flame', PK)]], size=56)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    ak = a0 * (1 - m1)
    if ak > .01:
        # Earth and a station on its orbit, always falling around it
        ex, ey, er, R = 960, 560, 170, 290
        c.circ(ex, ey, er, (40, 90, 170), ak)
        c.circ(ex, ey, er, None, ak, outline=(120, 190, 255), ow=6)
        c.circ(ex, ey, R, None, ak * .6, outline=DIM, ow=3)
        th = -math.pi / 2 + t * .35
        sx, sy = ex + R * math.cos(th), ey + R * math.sin(th)
        c.circ(sx, sy, 20, INK, ak); c.rr(sx - 50, sy - 6, sx + 50, sy + 6, 3, CY, ak)
        c.arrow(sx, sy, sx + (ex - sx) * .35, sy + (ey - sy) * .35, PU, 6, ak, 18)
        c.arrow(sx, sy, sx - 110 * math.sin(th), sy + 110 * math.cos(th), INK, 5, ak, 18)
        c.text(1330, 440, 'falling toward Earth', 32, PU, ak, 'lm', w='Bold')
        c.text(1330, 490, 'while moving sideways,', 30, INK, ak, 'lm', w='Medium')
        c.text(1330, 530, 'so it keeps missing it', 30, INK, ak, 'lm', w='Medium')
    if m1 > .01:
        px, py = 820, 545
        porthole(c, px, py, 270, m1)
        stars(c, px - 240, py - 240, px + 240, py + 240, m1 * .7, 7)
        dimv = 1 - .35 * m3 * (.5 + .5 * math.sin(t * 1.5))
        tp = candle(c, px, py + 200, 160, 56, m1, 0, SPACE)
        ball(c, tp[0], tp[1] - 40, 40 + 60 * fd(T(1), .2, 1.2), m1, t, dim=dimv)
        if m3 > .01:
            for k in range(8):
                ang = k * math.pi / 4 + t * .1
                p = ((t * .15 + k / 8) % 1)
                rr_ = 250 - 120 * p
                c.circ(px + rr_ * math.cos(ang), tp[1] - 40 + rr_ * math.sin(ang), 7, CY, m3 * .8 * (1 - p), bg=SPACE)
        lx = 1210
        c.text(lx, 430, 'spherical', 40, CY, m1, 'lm', w='Bold')
        c.text(lx, 480, 'NASA: flame in microgravity', 26, DIM, m1, 'lm', w='Medium')
        if m2 > .01:
            c.text(lx, 570, 'soot-free and blue', 40, BLUE, m2, 'lm', w='Bold')
        if m3 > .01:
            c.text(lx, 660, 'cooler, weaker', 40, PK, m3, 'lm', w='Bold')
            c.text(lx, 708, 'with no breeze, it can', 28, INK, m3, 'lm', w='Medium')
            c.text(lx, 744, 'burn itself out', 28, INK, m3, 'lm', w='Medium')
        # small Earth flame for comparison
        et = candle(c, 1700, 800, 70, 26, m1 * .8)
        flame(c, et[0], et[1], 60, m1 * .8, t=t, w=16)
        c.text(1700, 840, 'on Earth', 24, DIM, m1 * .8, w='Medium')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'A flame is hot gas', 'much lighter than', 'the air around it', YE),
            (2, 'Cool air pushes it up', 'gravity pulls cool air down,', 'which feeds the flame', CY),
            (3, 'No pull, no up', 'in space it becomes', 'a weak, blue ball', BLUE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); y = 300 + (ln - 1) * 170; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 140, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 70, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: flame(c, 520 + dx, y + 118, 90, a, t=t, w=26, bg=CARD)
        elif ln == 2:
            c.arrow(490 + dx, y + 110, 490 + dx, y + 30, YE, 6, a, 16)
            c.arrow(550 + dx, y + 30, 550 + dx, y + 110, CY, 6, a, 16)
        else:
            ball(c, 520 + dx, y + 70, 34, a, t, bg=CARD)
        c.text(680 + dx, y + 50, l1, 38, col, a, 'lm', w='Bold', bg=CARD)
        c.text(680 + dx, y + 98, l2 + ' ' + l3, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    tip = candle(c, 1300, 860, 260, 90, 1)
    flame(c, tip[0], tip[1], 260, 1, w=72)
    c.text(1300, 920, 'EARTH', 44, YE, 1, w='Bold')
    c.circ(1650, 520, 230, SPACE, 1)
    stars(c, 1460, 330, 1840, 710, .8, 4)
    tp = candle(c, 1650, 700, 120, 44, 1, 0, SPACE)
    ball(c, tp[0], tp[1] - 40, 90, 1)
    c.text(1650, 920, 'SPACE', 44, CY, 1, w='Bold')

SCENES = [
 ('THE CANDLE', ["Tip a candle sideways, and the flame doesn't tip with it.",
                 "It swings back, and points straight up.",
                 "But light a candle in space, and its flame turns into a small blue ball.",
                 "So why does a flame point up here, and not out there?"], s_hook),
 ('WHAT BURNS', ["First, what is a flame, really?",
                 "The heat melts the wax, and the liquid wax climbs up the wick.",
                 "Near the flame, it turns into a gas. That gas is what burns.",
                 "So a flame is a stream of very hot, glowing gas."], s_burn),
 ('WHY IT RISES', ["Hot gas spreads out, so a cupful of it weighs much less than a cupful of cool air.",
                   "Gravity pulls the heavier, cool air down harder.",
                   "So the cool air slides in underneath, and pushes the hot gas up, like a beach ball let go under water.",
                   "So it's not heat that rises. Hot gas is pushed up by the cooler air around it."], s_rise),
 ('THE FLOW', ["This sets up a steady flow.",
               "Hot gas rushes up out of the top.",
               "Fresh, cool air is pulled in from below, bringing new oxygen to the flame.",
               "And that upward stream stretches the flame into its teardrop shape."], s_flow),
 ('THE COLOURS', ["The flow even sets the colours.",
                  "Burning makes tiny specks of soot, and the flow carries them up.",
                  "Up there, they get so hot they glow yellow.",
                  "Down at the base, where there's less soot, you can often see blue."], s_colours),
 ('QUICK QUESTION', ["Quick question. Spin a lit candle around in a circle. Which way does the flame point?",
                     "Pause and guess.",
                     "It leans in, toward the middle of the circle.",
                     "The spin flings the heavier, cool air outward, so the hot gas gets pushed in.",
                     "So up really means: away from where the cool air is pulled."], s_quiz),
 ('THE DROP', ["Now, take gravity's pull away.",
               "In one classroom demo, a small candle under a jar is dropped about half a metre.",
               "While it falls, the hot gas no longer rises, so fresh air stops flowing in.",
               "The flame goes out much faster than in a jar that stays still."], s_drop),
 ('IN SPACE', ["On a space station, everything is falling together, all the time.",
               "So the hot gas has no up to go, and NASA's photos show the flame as a sphere.",
               "With no flow carrying soot up to glow, it's blue.",
               "Fresh air only drifts in slowly, so the flame burns weaker. Without a breeze, it can burn itself out."], s_space),
 ('RECAP', ["Three things to remember.",
            "One: a flame is hot gas, much lighter than the air around it.",
            "Two: gravity pulls the cool air down, which pushes the flame up, and feeds it fresh air.",
            "Three: take that pull away, and the flame becomes a weak, blue ball.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_candle(c, T, t):
    """Line 0: tip the candle, flame stays up (s_hook 0-1); line 1: the blue ball in space (s_hook 2)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(0) - 2.4 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_rise(c, T, t):
    """Line 0: hot gas is lighter (s_rise 0); line 1: gravity pulls cool air down, pushes hot gas up (s_rise 1-2)."""
    s_rise(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else (T(1) - 2.0 if i == 2 else -99))), t)

def short_flow(c, T, t):
    """Line 0: hot gas up, fresh air in, teardrop (s_flow 1-3)."""
    s_flow(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 1.6 if i == 2 else (T(0) - 3.2 if i == 3 else -99)))), t)

def short_space(c, T, t):
    """Line 0: everything falls together (s_space 0); line 1: sphere, blue, weaker (s_space 1-3)."""
    s_space(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else (T(1) - 1.6 if i == 2 else (T(1) - 3.0 if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('THE CANDLE', ["Tip a candle sideways, and the flame still points straight up.",
                 "But in space, a candle flame turns into a little blue ball. Why?"], short_candle),
 ('LIGHTER', ["A flame is very hot gas, much lighter than the air around it.",
              "Gravity pulls the heavier, cool air down and under it, and that pushes the hot gas up."], short_rise),
 ('THE FLOW', ["That flow pulls fresh air in from below, feeds the flame, and stretches it into a teardrop."], short_flow),
 ('IN SPACE', ["In space, everything falls together, so nothing pushes the hot gas up.",
               "The flame spreads into a round, blue ball, and burns weakly, because fresh air only drifts in slowly."], short_space),
 ('SO', ["So a flame doesn't point up on its own.",
         "The cool, heavy air around it pushes it there."], card('Not on its own.', 'Cool air pushes it up.', size=88)),
]
SHORT_HITS = [(4, 1, 0.0)]
