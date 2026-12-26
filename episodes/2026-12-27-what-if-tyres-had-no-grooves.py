"""Episode: what if your car tyres had no grooves? (tyre tread, slicks, aquaplaning).
Sources: MotoGP.com 'Why Do MotoGP Bikes Use Slick Tyres? The Science Behind Racing Rubber' (8 Sep 2026: grooves remove
rubber from the contact patch; on a dry track grooves only reduce grip; a smooth slick puts the most rubber on the surface,
which gives more grip; grooves channel water out from under the contact patch; without them the tyre can float on the water
film: aquaplaning). Wikipedia 'Racing slick' (largest possible contact patch, maximum dry traction; wet roads severely
diminish traction because of aquaplaning; completely slick tyres are outlawed on most roads). Toyota UK magazine 'Tyre
safety' (each tyre's contact with the road is about the area of the palm of your hand). Continental 'Aquaplaning' (AU page:
a wedge of water builds up between tyre and road, the tyre loses contact, the car no longer responds to steering; the
tread's main job is to expel water; new tyres disperse up to 30 litres of water per second at 80 km/h; Contidrom wet braking
test: 1.6 mm tread added 6.9 m to the braking distance compared with 8 mm, 3 mm added 2.7 m; worn tread disperses less
water). Michelin Australia 'Tyre tread' (grooves channel water away from the contact patch; new passenger tyres have
8-9 mm of tread). Pirelli 'When it's time to change from slick to wet tyres in Formula 1' (at 300 km/h a single
intermediate tyre can disperse around 35 to 40 litres of water per second; a slick can't clear water and aquaplaning
begins). Our arithmetic: 30 litres = three 10-litre buckets; 6.9 m is about one and a half 4.5 m car lengths.
No grip numbers are invented; the braking lanes show only the extra distance, to the stated scale."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "What If Tyres Had No Grooves?"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Why do tyres have grooves?"              # 26 chars
HITS = [(0, 3, 0.0), (3, 4, 0.0), (8, 2, 0.0)]          # 'what if they didn't?'; 'aquaplaning'; 'they could float'
THUMB = ['NO GROOVES:', 'MORE GRIP...', 'UNTIL IT RAINS']
THUMB_COLS = [INK, GR, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.5, (3, 4): 0.6, (6, 2): 1.6, (8, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.2, (3, 1): 0.3}
CAPTION_FIXES = {}

# Colour code: rubber that touches the road = GR; grooves / gaps = YE; water = WATER; loss of grip = PK.
RUB = (40, 42, 52); RUB_E = (78, 82, 100); RIM = (160, 168, 186); ROAD = (58, 60, 76); ROAD_L = (92, 96, 120)
WATER = (70, 150, 235); WATER_D = (40, 90, 170); QUIZ_BG = (30, 44, 74); CAR = (64, 120, 220); CAR_D = (40, 80, 160)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=62, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        if it is None: continue
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        j = i + 1
        while j < n and items[j] is None: j += 1
        a_out = 1.0 if j >= n else (1 - fd(T(j), 0, .25) if T(j) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=62, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    while tot > 1760: size -= 2; tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    x = 960 - tot / 2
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

# ---------- shapes ----------
def footprint(c, cx, cy, w, h, a=1.0, grooves=1.0, bg=BG, rub=RUB, gcol=None, ga=None, flow=0.0, t=0.0):
    """Top-down view of the patch of tyre touching the road (travel is upward).
    grooves: 0 = smooth slick, 1 = road tyre with 4 long grooves and side cuts. gcol: groove colour.
    flow > 0 draws water running back along the grooves and out to the sides."""
    if a <= .01: return
    c.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 34, rub, a, outline=RUB_E, ow=4, bg=bg)
    if grooves > .01:
        gc = gcol or (112, 118, 146)
        gA = a * grooves if ga is None else ga
        gw = w * .07
        xs = [cx - w * .3, cx - w * .1, cx + w * .1, cx + w * .3]
        for gx in xs:
            c.rr(gx - gw / 2, cy - h / 2 + 10, gx + gw / 2, cy + h / 2 - 10, gw / 2, gc, gA, bg=rub)
        for k in range(7):
            yy = cy - h / 2 + 30 + k * (h - 60) / 6
            c.line([(cx - w / 2 + 6, yy), (xs[0], yy + 14)], gc, 8, gA, rub)
            c.line([(cx + w / 2 - 6, yy), (xs[-1], yy + 14)], gc, 8, gA, rub)
        if flow > .01:
            for gx in xs:
                for k in range(5):
                    p = (t * .9 + k / 5 + gx * .001) % 1
                    c.circ(gx, cy - h / 2 + 10 + (h - 20) * p, gw * .32, WATER, flow * a * (1 - p * .3), bg=gc)
            for k in range(7):
                p = (t * .8 + k / 7) % 1
                yy = cy - h / 2 + 30 + k * (h - 60) / 6
                c.circ(xs[0] - (xs[0] - cx + w / 2) * p, yy + 14 * (1 - p), 6, WATER, flow * a, bg=gc)
                c.circ(xs[-1] + (cx + w / 2 - xs[-1]) * p, yy + 14 * (1 - p), 6, WATER, flow * a, bg=gc)

def hand(c, cx, cy, s=1.0, col=YE, a=1.0, ow=5, bg=BG):
    """Simple open-hand outline (palm plus fingers), centred on the palm."""
    if a <= .01: return
    c.rr(cx - 80 * s, cy - 70 * s, cx + 80 * s, cy + 95 * s, 46 * s, None, a, outline=col, ow=ow, bg=bg)
    for k, (dx, ln) in enumerate(((-58, 92), (-20, 118), (18, 112), (54, 86))):
        c.rr(cx + (dx - 17) * s, cy - (70 + ln) * s, cx + (dx + 17) * s, cy - 60 * s, 17 * s, None, a, outline=col, ow=ow, bg=bg)
    pts = [(cx - 78 * s, cy + 20 * s), (cx - 150 * s, cy - 40 * s), (cx - 128 * s, cy - 64 * s), (cx - 74 * s, cy - 24 * s)]
    c.line(pts, col, ow, a, bg)

def wheel(c, x, y, r, a=1.0, ph=0.0, grooves=1.0, bg=BG):
    """Side view of a tyre centred at (x, y). ph = rotation (radians)."""
    if a <= .01: return
    c.circ(x, y, r, RUB, a, bg=bg)
    c.circ(x, y, r, None, a, outline=RUB_E, ow=3, bg=bg)
    if grooves > .01:
        for k in range(28):
            th = ph + k * 2 * math.pi / 28
            c.line([(x + r * math.cos(th), y + r * math.sin(th)), (x + (r - r * .1) * math.cos(th), y + (r - r * .1) * math.sin(th))],
                   ROAD, max(3, r * .05), a * grooves, RUB)
    c.circ(x, y, r * .6, RIM, a, bg=RUB)
    c.circ(x, y, r * .5, (110, 118, 140), a, bg=RIM)
    for k in range(5):
        th = ph + k * 2 * math.pi / 5
        c.line([(x, y), (x + r * .5 * math.cos(th), y + r * .5 * math.sin(th))], RIM, max(3, r * .1), a, (110, 118, 140))
    c.circ(x, y, r * .12, RIM, a, bg=(110, 118, 140))

def road(c, y, x0=120, x1=1800, a=1.0, wet=0.0, t=0.0, bg=BG):
    if a <= .01: return
    c.rr(x0, y, x1, y + 70, 8, ROAD, a, bg=bg)
    for k in range(int((x1 - x0) / 160)):
        xx = x0 + 40 + ((k * 160 - t * 60) % (x1 - x0 - 80))
        c.line([(xx, y + 36), (xx + 70, y + 36)], ROAD_L, 6, a, ROAD)
    if wet > .01:
        c.rr(x0, y - 8, x1, y + 6, 4, WATER, a * wet * .9, bg=bg)

def car(c, x, y, s=1.0, a=1.0, ph=0.0, bg=BG, col=CAR, grooves=1.0):
    """Side view of a small hatchback; (x, y) = bottom-centre where tyres meet the road."""
    if a <= .01: return
    r = 46 * s
    c.rr(x - 190 * s, y - r - 70 * s, x + 190 * s, y - r + 20 * s, 30 * s, col, a, bg=bg)
    poly(c, [(x - 120 * s, y - r - 70 * s), (x - 70 * s, y - r - 140 * s), (x + 90 * s, y - r - 140 * s), (x + 150 * s, y - r - 70 * s)], col, a, bg)
    poly(c, [(x - 100 * s, y - r - 76 * s), (x - 62 * s, y - r - 128 * s), (x + 8 * s, y - r - 128 * s), (x + 8 * s, y - r - 76 * s)], (150, 200, 240), a * .8, col)
    poly(c, [(x + 22 * s, y - r - 76 * s), (x + 22 * s, y - r - 128 * s), (x + 84 * s, y - r - 128 * s), (x + 132 * s, y - r - 76 * s)], (150, 200, 240), a * .8, col)
    for wx in (x - 120 * s, x + 120 * s):
        wheel(c, wx, y - r, r, a, ph, grooves, col)

def bucket(c, x, y, a=1.0, fill=0.0, bg=BG):
    """10-litre bucket standing on (x, y)."""
    if a <= .01: return
    top, bot, hgt = 76, 58, 150
    if fill > .01:
        fy = y - hgt * fill; fw = bot + (top - bot) * fill
        poly(c, [(x - bot, y), (x + bot, y), (x + fw, fy), (x - fw, fy)], WATER, a, bg)
    c.line([(x - top, y - hgt), (x - bot, y), (x + bot, y), (x + top, y - hgt)], RIM, 6, a, bg)
    c.d.arc(((x - top) * c.k, (y - hgt - 70) * c.k, (x + top) * c.k, (y - hgt + 70) * c.k), 180, 360, fill=mix(RIM, a * .8, bg), width=int(4 * c.k))

def steering(c, x, y, r, a=1.0, col=INK, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, None, a, outline=col, ow=10, bg=bg)
    c.circ(x, y, r * .2, col, a, bg=bg)
    for th in (math.pi / 2, math.pi * 7 / 6, -math.pi / 6):
        c.line([(x, y), (x + r * math.cos(th), y + r * math.sin(th))], col, 8, a, bg)

def rain(c, x0, x1, y0, y1, a, t, seed=2, bg=BG):
    if a <= .01: return
    import random
    rnd = random.Random(seed)
    for _ in range(44):
        rx, ph, sp = rnd.uniform(x0, x1), rnd.random(), rnd.uniform(.9, 1.4)
        p = (t * sp * .7 + ph) % 1
        yy = y0 + (y1 - y0) * p
        c.line([(rx, yy), (rx - 8, yy + 26)], WATER, 3, a * .8, bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('On a dry road, a ', INK), ('smooth', GR), (' tyre grips better than yours', INK)],
                 [('Racing teams use them when it is ', INK), ('dry', GR)],
                 [('So why do yours have ', INK), ('grooves', YE), ('?', INK)],
                 [('What if they ', INK), ("didn't", PK), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    lx, rx, cy = 620, 1300, 560
    footprint(c, lx, cy, 300, 420, a0, 0.0, rub=mix(GR, .25, RUB))
    footprint(c, rx, cy, 300, 420, a0, 1.0 - m3, gcol=YE if m2 > .01 else None, ga=a0 * (1 - m3) * (.55 + .45 * m2))
    c.text(lx, 820, 'smooth (slick)', 36, GR, a0, w='Bold')
    c.text(rx, 820, 'your road tyre', 36, INK, a0, w='Bold')
    c.text(lx, cy, 'all rubber', 34, INK, a0 * .9, w='Bold', bg=mix(GR, .25, RUB))
    if m1 > .01:
        pill(c, lx, 300, 'used on dry race tracks', GR, m1 * (1 - m3), 28)
    if m2 > .01 and m3 < .99:
        c.arrow(rx + 260, 430, rx + 120, 470, YE, 6, m2 * (1 - m3), 18)
        c.text(rx + 270, 410, 'grooves', 34, YE, m2 * (1 - m3), 'lm', w='Bold')
    if m3 > .01:
        c.text(rx, cy, '?', 180, PK, m3 * (.7 + .3 * math.sin(t * 4)), w='Bold', bg=RUB)
        rain(c, 900, 1700, 260, 760, m3 * .6, t)

def s_patch(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Each tyre touches the road with a patch the size of your ', INK), ('palm', YE)],
                 [('All your grip comes from ', INK), ('four small patches', GR)],
                 [('More rubber touching ', INK), ('=', DIM), (' more grip', GR)]], size=56)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ak = a0 * (1 - m1)
    if ak > .01:
        road(c, 720, 200, 1000, ak)
        wheel(c, 600, 560, 160, ak, t * .2)
        c.rr(520, 712, 680, 728, 6, GR, ak)
        c.arrow(700, 760, 640, 728, GR, 5, ak, 16)
        c.text(710, 790, 'contact patch', 32, GR, ak, 'lm', w='Bold')
        fx, fy = 1360, 520
        footprint(c, fx, fy, 260, 330, ak * fd(T(0), .6, .5), 1.0)
        hand(c, fx + 10, fy + 40, 1.05, YE, ak * fd(T(0), 1.4, .5))
        c.text(fx, 790, 'seen from below the road', 28, DIM, ak, w='Medium')
    if m1 > .01:
        a1 = m1 * (1 - m2 * .5)
        road(c, 700, 260, 1660, m1)
        car(c, 960, 700, 1.7, m1, t * .15)
        for wx in (960 - 204, 960 + 204):
            c.rr(wx - 70, 692, wx + 70, 708, 6, GR, m1 * (.7 + .3 * math.sin(t * 4)))
        c.text(960, 820, 'four patches, each about the size of your palm', 34, GR, a1, w='Bold')
    if m2 > .01:
        pill(c, 960, 290, 'like a shoe on a smooth floor: more sole down, more grip', INK, m2, 28)

def s_dry(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Grooves are ', INK), ('gaps', YE), (' in the rubber', INK)],
                 [("Gaps don't touch the road. On a dry day, they ", INK), ('cost grip', PK)],
                 [('So on a dry track, racers fit ', INK), ('slicks', GR)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    cx, cy = 760 - 180 * m2, 560
    footprint(c, cx, cy, 380, 480, a0, 1.0, gcol=PK if m1 > .3 else YE, ga=a0, rub=mix(GR, .3 * m1, RUB))
    if m1 < .5:
        c.arrow(cx + 330, 420, cx + 140, 440, YE, 6, a0 * (1 - m1 * 2), 18)
        c.text(cx + 340, 420, 'gaps', 36, YE, a0 * (1 - m1 * 2), 'lm', w='Bold')
    if m1 > .01:
        c.text(cx + 250, 500, 'rubber blocks:', 32, GR, m1 * (1 - m2), 'lm', w='Bold')
        c.text(cx + 250, 540, 'grip', 32, GR, m1 * (1 - m2), 'lm', w='Bold')
        c.text(cx + 250, 620, 'grooves:', 32, PK, m1 * (1 - m2), 'lm', w='Bold')
        c.text(cx + 250, 660, 'no grip', 32, PK, m1 * (1 - m2), 'lm', w='Bold')
    c.text(cx, 840, 'road tyre', 34, INK, a0, w='Bold')
    if m2 > .01:
        sx = 1260
        footprint(c, sx, cy, 380, 480, m2, 0.0, rub=mix(GR, .3, RUB))
        c.text(sx, cy, 'every bit touches', 32, INK, m2, w='Bold', bg=mix(GR, .3, RUB))
        c.text(sx, 840, 'slick: most grip when dry', 34, GR, m2, w='Bold')

def s_rain(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Now add ', INK), ('rain', WATER)],
                 [('Water must escape from under the tyre, ', INK), ('fast', YE)],
                 [('Smooth tyre: a ', INK), ('wedge of water', WATER), (' builds up in front', INK)],
                 [('The tyre ', INK), ('rides up', PK), (' onto the water', INK)],
                 [('Steering stops working: ', INK), ('aquaplaning', PK)]], size=58)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    rain(c, 160, 1760, 250, 700, a0 * (1 - m3 * .5), t)
    ry = 760
    road(c, ry, 120, 1800, a0, wet=a0, t=t * (1 + m1))
    lift = 26 * m3
    wx, wy, r = 900, ry - 190 - lift, 190
    wheel(c, wx, wy, r, a0, t * 2.2 * (1 + m1), 0.0)
    if m1 > .01:
        c.arrow(wx - 280, wy - 60, wx - 120, wy - 60, INK, 6, m1 * (1 - m2), 20)
        c.text(wx - 290, wy - 60, 'rolling', 32, INK, m1 * (1 - m2), 'rm', w='Bold')
        for k in range(6):
            p = (t * 1.2 + k / 6) % 1
            c.circ(wx + 60 + 160 * p, ry - 4 - 30 * math.sin(p * math.pi), 7, WATER, m1 * (1 - m2) * (1 - p))
        c.text(wx + 300, ry - 120, 'water under the tyre', 30, WATER, m1 * (1 - m2), 'lm', w='Bold')
    if m2 > .01:
        g = fd(T(2), .2, 1.2)
        tipx = wx + 250 + 60 * g
        poly(c, [(wx + 30, ry - 2), (tipx, ry - 2), (wx + 130, ry - 6 - 70 * g)], WATER, m2, ROAD)
        if m3 > .01:
            poly(c, [(wx - 140, ry - 2), (wx + 140, ry - 2), (wx + 80, ry - 2 - lift), (wx - 60, ry - 2 - lift)], WATER, m3, ROAD)
        c.arrow(wx + 470, wy + 60, wx + 280, ry - 40, WATER, 6, m2 * (1 - m4), 20)
        c.text(wx + 480, wy + 50, 'wedge of water', 34, WATER, m2 * (1 - m4), 'lm', w='Bold')
    if m3 > .01:
        c.arrow(wx - 260, ry - 10, wx - 260, ry - 70, PK, 6, m3, 18)
        c.text(wx - 280, ry - 60, 'lifted off the road', 32, PK, m3 * (1 - m4), 'rm', w='Bold')
        c.text(wx - 280, ry - 20, 'like a wet glass on a table', 28, INK, m3 * (1 - m4), 'rm', w='Medium')
    if m4 > .01:
        sx, sy = 1500, 420
        steering(c, sx, sy, 80, m4, INK)
        c.cross(sx, sy, 140, PK, m4 * (.6 + .4 * math.sin(t * 5)))
        c.text(sx, sy + 130, 'no response', 32, PK, m4, w='Bold')
        pill(c, 420, 400, 'aquaplaning', PK, m4, 38)

def s_grooves(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Grooves give the water ', INK), ('somewhere to go', WATER)],
                 [('Squeezed into the grooves, pushed out ', INK), ('back and sides', WATER)],
                 [('So the rubber can still ', INK), ('press on the road', GR)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    cx, cy = 960, 545
    c.rr(cx - 340, cy - 290, cx + 340, cy + 300, 30, mix(WATER, .35, BG), a0 * .8)
    footprint(c, cx, cy, 400, 520, a0, 1.0, gcol=WATER_D, ga=a0, flow=a0, t=t, rub=mix(GR, .35 * m2, RUB))
    c.arrow(cx + 470, cy + 170, cx + 470, cy - 170, INK, 6, a0, 20)
    c.text(cx + 500, cy, 'travel', 30, INK, a0, 'lm', w='Bold')
    if m1 > .01:
        for side in (-1, 1):
            c.arrow(cx + side * 230, cy + 60, cx + side * 330, cy + 40, WATER, 6, m1, 18)
        c.arrow(cx, cy + 280, cx, cy + 320, WATER, 6, m1, 16)
        c.text(cx - 420, cy - 120, 'out the sides', 32, WATER, m1, 'rm', w='Bold')
        c.text(cx - 420, cy + 260, 'and out the back', 32, WATER, m1, 'rm', w='Bold')
        c.text(cx - 420, cy + 300, '(viewed from below)', 26, DIM, m1, 'rm', w='Medium')
    if m2 > .01:
        c.text(cx + 500, cy + 200, 'rubber blocks', 32, GR, m2, 'lm', w='Bold')
        c.text(cx + 500, cy + 240, 'stay on the road', 32, GR, m2, 'lm', w='Bold')

def s_numbers(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('And it moves a ', INK), ('lot', WATER), (' of water', INK)],
                 [('A new tyre: up to ', INK), ('30 litres a second', WATER), (' at 80 km/h', INK)],
                 [("That's ", INK), ('three big buckets', WATER), (' every second, one tyre', INK)],
                 [('Formula 1 rain tyre at 300 km/h: ', INK), ('35 to 40 litres a second', YE)]], size=56)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ak = a0 * (1 - m3)
    if ak > .01:
        c.text(960, 380, '30', 200 if m2 < .01 else 120, WATER, ak * (m1 if m1 > .01 else .25), w='Bold')
        c.text(960, 500 - 60 * m2, 'litres per second', 44, INK, ak * m1, w='Bold')
        c.text(960, 840, 'Source: Continental, new tyre at 80 km/h', 26, DIM, ak * m1, w='Medium')
    if m2 > .01:
        for k in range(3):
            fill = clamp((t * .9 - k * .33) % 1.2)
            bucket(c, 700 + k * 260, 760, ak * m2, fill)
            c.text(700 + k * 260, 790, '10 L', 28, INK, ak * m2, w='Bold')
        c.text(1520, 700, 'every', 34, INK, ak * m2, w='Bold')
        c.text(1520, 742, 'second', 34, INK, ak * m2, w='Bold')
    if m3 > .01:
        for k in range(3):
            bucket(c, 520 + k * 200, 760, m3, 1.0)
        c.text(720, 820, 'road tyre: 30 L/s', 30, WATER, m3, w='Bold')
        for k in range(4):
            bucket(c, 1160 + k * 170, 760, m3, 1.0 if k < 3 else .75)
        c.text(1415, 820, 'F1 rain tyre: 35-40 L/s', 30, YE, m3, w='Bold')
        c.text(960, 860, 'Source: Pirelli, one intermediate tyre at 300 km/h', 24, DIM, m3, w='Medium')
        wheel(c, 960, 420, 120, m3, t * 3, 1.0)
        for k in range(10):
            p = (t * 1.5 + k / 10) % 1
            ang = math.pi * (.15 + .7 * (k % 5) / 4)
            c.circ(960 - 140 * math.cos(ang) * (1 + p), 470 - 40 * math.sin(ang) * p + 60 * p, 8, WATER, m3 * (1 - p))

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('Grooves wear down. A new tyre has about ', INK), ('8 mm', GR), (' of tread', INK)],
                 [('Worn to ', INK), ('1.6 mm', PK), (': how much further to stop, when wet?', INK)],
                 [('Pause and ', INK), ('guess', YE)],
                 [("Continental's test: about ", INK), ('6.9 metres', PK), (' further', INK)],
                 [('Shallow grooves ', INK), ('clear less water', WATER)]], size=54, bg=QUIZ_BG)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    ak = a0 * (1 - m3)
    if ak > .01:
        # tread depth cross-sections: rubber blocks with grooves 8 mm vs 1.6 mm deep (to scale, 1 mm = 22 px)
        for j, (x0, depth, lab, col) in enumerate(((300, 8.0, 'new: about 8 mm', GR), (1040, 1.6, 'worn: 1.6 mm', PK))):
            if j == 1 and m1 < .01: continue
            aa = ak * (1 if j == 0 else m1)
            base, d = 700, depth * 22
            c.rr(x0, base, x0 + 580, base + 60, 8, (96, 102, 128), aa, bg=QUIZ_BG)
            for k in range(4):
                bx = x0 + 20 + k * 145
                c.rr(bx, base - d, bx + 110, base + 4, 6, (96, 102, 128), aa, bg=QUIZ_BG)
            c.line([(x0 + 560, base - d), (x0 + 560, base)], col, 5, aa, QUIZ_BG)
            c.text(x0 + 290, base + 110, lab, 34, col, aa, w='Bold', bg=QUIZ_BG)
            c.text(x0 + 290, 420, 'tread blocks', 26, DIM, aa * (j == 0), w='Medium', bg=QUIZ_BG)
    if m2 > .01 and m3 < .01:
        r = 3.6 - T(2)
        c.circ(960, 440, 80, None, m2, outline=YE, ow=8, bg=QUIZ_BG)
        if r > 0: c.text(960, 440, str(min(3, int(r) + 1)), 80, YE, m2, w='Bold', bg=QUIZ_BG)
    if m3 > .01:
        # stopping lanes: only the extra distance is drawn, to scale (1 m = 70 px)
        stop = 760
        for j, (yy, lab, extra, col) in enumerate(((440, 'new tread (8 mm)', 0.0, GR), (680, 'worn tread (1.6 mm)', 6.9, PK))):
            c.rr(200, yy - 70, 1740, yy + 70, 16, mix(ROAD, .8, QUIZ_BG), m3, bg=QUIZ_BG)
            p = fd(T(3), .2 + j * .2, 1.6)
            ex = stop + extra * 70 * p
            car(c, ex - 120, yy + 60, .62, m3, 0, mix(ROAD, .8, QUIZ_BG), CAR if j == 0 else (200, 90, 120))
            c.text(220, yy - 46, lab, 28, col, m3, 'lm', w='Bold', bg=mix(ROAD, .8, QUIZ_BG))
        c.line([(stop, 340), (stop, 780)], INK, 4, m3 * .7, QUIZ_BG)
        c.text(stop, 320, 'new tyre stops here', 26, INK, m3, w='Medium', bg=QUIZ_BG)
        pe = fd(T(3), 1.8, .5)
        c.line([(stop, 800), (stop + 6.9 * 70, 800)], PK, 6, m3 * pe, QUIZ_BG)
        c.text(stop + 6.9 * 35, 840, '+6.9 m: about one and a half car lengths', 30, PK, m3 * pe, w='Bold', bg=QUIZ_BG)
        c.text(1500, 320, 'Continental wet braking test', 24, DIM, m3, w='Medium', bg=QUIZ_BG)
    if m4 > .01:
        pill(c, 1450, 840, 'less water cleared', WATER, m4, 26, bg=QUIZ_BG)

def s_compromise(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So a road tyre is a ', INK), ('compromise', YE)],
                 [('Enough rubber for ', INK), ('dry grip', GR), (', enough grooves for ', INK), ('rain', WATER)],
                 [('Race teams swap tyres when it rains. ', INK), ("You can't", PK)],
                 [('Fully smooth tyres are ', INK), ('banned', PK), (' on most roads', INK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    # a balance: dry grip on the left pan, water clearing on the right
    bx, by = 960, 420
    tilt = .08 * math.sin(t * 1.3) * (1 - m1 * .7)
    ak = a0 * (1 - m2)
    if ak > .01:
        c.line([(bx, by), (bx, 760)], RIM, 10, ak)
        c.rr(bx - 120, 750, bx + 120, 780, 10, RIM, ak)
        lx, ly = bx - 360 * math.cos(tilt), by - 360 * math.sin(tilt)
        rx, ry = bx + 360 * math.cos(tilt), by + 360 * math.sin(tilt)
        c.line([(lx, ly), (rx, ry)], RIM, 10, ak)
        c.circ(bx, by, 18, YE, ak)
        for px, py, lab, col, gr in ((lx, ly, 'dry grip', GR, 0.0), (rx, ry, 'water out', WATER, 1.0)):
            c.line([(px, py), (px - 90, py + 150)], DIM, 3, ak); c.line([(px, py), (px + 90, py + 150)], DIM, 3, ak)
            c.rr(px - 130, py + 150, px + 130, py + 170, 8, RIM, ak)
            footprint(c, px, py + 90, 120, 100, ak * m1 if m1 > .01 else ak * .3, gr)
            c.text(px, py + 220, lab, 34, col, ak, w='Bold')
    if m2 > .01:
        a2 = m2 * (1 - m3 * .4)
        road(c, 720, 200, 1720, a2, wet=a2, t=t)
        rain(c, 200, 1720, 260, 700, a2 * .6, t, 4)
        car(c, 1200, 720, 1.4, a2, t * .4)
        c.text(560, 470, 'pit stop: new tyres', 34, GR, a2, w='Bold')
        c.text(560, 520, 'on the road: no pit stop', 34, PK, a2, w='Bold')
    if m3 > .01:
        footprint(c, 560, 690, 150, 170, m3, 0.0)
        c.cross(560, 690, 140, PK, m3)
        c.text(560, 820, 'smooth road tyres', 30, PK, m3, w='Bold')

def s_answer(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So, what if your tyres had ', INK), ('no grooves', YE), ('?', INK)],
                 [('On a dry road: they would ', INK), ('grip better', GR)],
                 [('In heavy rain: they could ', INK), ('float', PK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    for j, (x0, col) in enumerate(((140, GR), (990, PK))):
        m = (m1, m2)[j]
        c.rr(x0, 270, x0 + 790, 860, 36, CARD, a0 * (.35 + .65 * m), outline=col if m > .01 else (44, 52, 100), ow=4)
        wet = 1.0 * j
        ry = 700
        road(c, ry, x0 + 40, x0 + 750, a0 * (.35 + .65 * m), wet=wet * m, t=t * m, bg=CARD)
        lift = 24 * m * j * (.6 + .4 * math.sin(t * 3))
        if j == 1: rain(c, x0 + 40, x0 + 750, 300, 680, m * .6, t, 9, bg=CARD)
        if j == 1 and m > .01:
            poly(c, [(x0 + 260, ry - 2), (x0 + 560, ry - 2), (x0 + 480, ry - 2 - lift), (x0 + 330, ry - 2 - lift)], WATER, m, ROAD)
        car(c, x0 + 400, ry - lift, 1.1, a0 * (.35 + .65 * m), t * m, CARD, grooves=0.0)
        c.text(x0 + 395, 800, ('dry: more grip', 'wet: rides on water')[j], 38, col, a0 * (.35 + .65 * m), w='Bold', bg=CARD)
        if m > .01:
            if j == 0: c.check(x0 + 690, 340, 50, GR, m, fd((T(1)), .3, .5))
            else: c.cross(x0 + 690, 340, 80, PK, m)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Grip is rubber on the road', 'so on dry roads, grooves cost grip', GR),
            (2, 'Grooves are for rain', 'they give water somewhere to go', WATER),
            (3, 'Worn grooves clear less', 'so a wet stop takes longer', PK))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        footprint(c, 480 + dx, y + 72, 80, 110, a, (0.0, 1.0, 1.0)[ln - 1], bg=CARD,
                  gcol=(None, WATER_D, None)[ln - 1], flow=1.0 if ln == 2 else 0.0, t=t)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    road(c, 860, 1150, 1850, 1, wet=1)
    rain(c, 1150, 1850, 120, 800, .9, 1.3, 5)
    wheel(c, 1500, 610, 240, 1, .3, 0.0)
    poly(c, [(1520, 858), (1800, 858), (1640, 790)], WATER, 1, ROAD)
    c.text(1500, 960, 'NO GROOVES', 46, PK, 1, w='Bold')

SCENES = [
 ('THE QUESTION', ["On a dry road, a perfectly smooth tyre grips better than the tyres on your car.",
                   "Racing teams use them when the track is dry.",
                   "So why do your tyres have grooves?",
                   "What if they didn't?"], s_hook),
 ('THE PATCH', ["Each tyre touches the road with a patch about the size of the palm of your hand.",
                "All the grip your car has comes from those four small patches.",
                "And like a shoe on a smooth floor, the more rubber that touches, the more it grips."], s_patch),
 ('DRY ROAD', ["Grooves are gaps in the rubber.",
               "Gaps don't touch the road. So on a dry day, grooves only take grip away.",
               "That's why racers fit smooth tyres, called slicks, on a dry track."], s_dry),
 ('ADD RAIN', ["Now add rain.",
               "As the tyre rolls, the water under it has to escape, in a split second.",
               "A smooth tyre gives it nowhere to go, so a wedge of water builds up in front.",
               "The tyre rides up onto the water, like a wet glass sliding across a table.",
               "The steering stops responding. This is called aquaplaning."], s_rain),
 ('THE GROOVES', ["Grooves give the water somewhere to go.",
                  "The tyre squeezes the water into the grooves, and pushes it out the back and the sides.",
                  "So the rubber between the grooves can still press on the road."], s_grooves),
 ('HOW MUCH WATER', ["And they move a lot of water.",
                     "Continental says a new tyre can clear up to 30 litres every second at 80 kilometres an hour.",
                     "That's three big ten-litre buckets, every second, from one tyre.",
                     "A Formula 1 rain tyre at 300 kilometres an hour? Pirelli says about 35 to 40 litres a second."], s_numbers),
 ('QUICK QUESTION', ["Quick question. Grooves wear down. A new tyre has about 8 millimetres of tread.",
                     "On a wet road, how much further does a tyre worn down to 1.6 millimetres take to stop?",
                     "Pause and guess.",
                     "In Continental's wet braking test, about 6.9 metres further. That's around one and a half car lengths.",
                     "Shallow grooves just can't clear as much water."], s_quiz),
 ('THE COMPROMISE', ["So a road tyre is a compromise.",
                     "Enough rubber to grip on a dry day, and enough grooves to clear the rain.",
                     "A race team can swap tyres when it rains. You can't.",
                     "That's why fully smooth tyres are banned on most roads."], s_compromise),
 ('THE ANSWER', ["So, what if your tyres had no grooves?",
                 "On a dry road, they would actually grip better.",
                 "But in heavy rain, they could float on the water."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: grip comes from rubber touching the road, so when it's dry, grooves cost grip.",
            "Two: in rain, grooves give the water somewhere to go, so the tyre stays on the road.",
            "Three: worn grooves clear less water, so stopping in the wet takes longer.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: smooth grips better when dry (s_hook 0-1); line 1: so why grooves? (s_hook 2)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(0) - 3.0 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_dry(c, T, t):
    """Line 0: grip = rubber touching (s_dry 0-1); line 1: slicks on dry tracks (s_dry 2)."""
    s_dry(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else -99))), t)

def short_rain(c, T, t):
    """Line 0: water must escape, wedge builds (s_rain 1-2); line 1: rides up, aquaplaning (s_rain 3-4)."""
    s_rain(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 2.6 if i == 2 else (T(1) if i == 3 else (T(1) - 2.4 if i == 4 else -99))))), t)

def short_grooves(c, T, t):
    """Line 0: grooves carry water out (s_grooves 0-1); line 1: 30 litres a second (s_numbers 1)."""
    if T(1) < -.1:
        s_grooves(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else (T(0) - 3.2 if i == 2 else -99))), t)
    else:
        s_numbers(c, lambda i: (T(1) + 2 if i == 0 else (T(1) if i == 1 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["On a dry road, a smooth racing tyre grips better than the tyres on your car.",
                   "So why do road tyres have grooves at all?"], short_hook),
 ('DRY ROAD', ["Grip comes from rubber touching the road. Grooves are gaps, so on a dry day they only cost grip.",
               "That's why racers use slicks on dry tracks."], short_dry),
 ('ADD RAIN', ["But in rain, the water under the tyre has to escape. A smooth tyre gives it nowhere to go.",
               "A wedge of water builds up, the tyre rides up onto it, and the steering stops responding."], short_rain),
 ('THE GROOVES', ["Grooves give that water a way out, to the back and sides.",
                  "A new road tyre can clear up to 30 litres a second."], short_grooves),
 ('SO', ["So grooves aren't there for grip on a dry road.",
         "They keep your tyres on the road when it rains."], card('Not for dry grip.', 'They clear the rain.', size=88)),
]
SHORT_HITS = [(4, 1, 0.0)]
