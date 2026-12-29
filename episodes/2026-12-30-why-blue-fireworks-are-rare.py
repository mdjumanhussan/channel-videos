"""Episode: why blue fireworks are so hard to make (how fireworks make colour: heat glow vs electron emission; why blue is fragile).
Sources: USGS 'What minerals produce the colors in fireworks?' (Sr red; Ba green; Na yellow; Cu blue; Sr + Cu purple; Ti, Zr,
Mg greys and white; gold sparks from iron filings and charcoal). PBS NOVA 'The science of fireworks' (stars of metal salts
packed with black powder; a fuse burns a set time, then the bursting charge throws the stars out; electrons excited, light
released as they return; blue comes from a copper gas at a very high temperature, and if overheated it can 'wash out,
turning from blue to white'). Imperial College 'Light and colour' (incandescence: hot things glow red, orange, yellow, white
as they get hotter; luminescence: excited electrons drop back and release light whose energy sets its colour; copper
chloride breaks down at high temperatures, so a blue firework must not get too hot). Wikipedia 'Pyrotechnic colorant'
(CuCl is the blue emitter; temperature control required for blue; at higher temperatures copper oxide/hydroxide species
emit green-yellow and orange-red; sodium's 589 nm line is very strong and overpowers other colours). LMU Munich news, 2014
(blue traditionally from copper plus a chlorine source forming copper(I) chloride; 'Blue flames are especially difficult
to produce'; new chlorine-free mix forms copper(I) iodide, a strong blue emitter). The Conversation 'Red, white but rarely
blue' (Sr red, Cu blue, Ba green, Na yellow; blue the most difficult colour to produce).
The glow ramp and the 'window' chart are drawings for teaching, labelled Illustrative; no temperatures are claimed."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why Are Blue Fireworks So Rare?"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Why are blue fireworks so rare?"         # 31 chars
HITS = [(0, 3, 0.0), (6, 2, 0.0), (8, 2, 0.0)]          # title line; 'breaks apart'; the answer
THUMB = ['WHY IS BLUE', 'THE HARDEST', 'FIREWORK?']
THUMB_COLS = [INK, INK, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.4, (5, 1): 1.6, (6, 2): 0.3, (8, 0): 0.3}
SHORT_PAUSES = {(0, 1): 0.3, (2, 1): 0.3}
CAPTION_FIXES = {}

# Colour code: blue / copper = BL; red = RD; green = GR; yellow / sodium = YE; heat = OR; key word = CY.
RD = (255, 80, 80); OR = (255, 150, 60); BL = (70, 120, 255); WH = (250, 250, 255); GOLD = (255, 190, 80)
SHELL = (190, 150, 100)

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

def small(c, x, y, txt, a, col=DIM, bg=BG, size=24):
    c.text(x, y, txt, size, col, a, w='Medium', bg=bg)

# ---------- shapes ----------
def burst(c, x, y, r, col, a=1.0, p=1.0, n=22, seed=0, bg=BG, fade=0.0):
    """Firework burst: n streaks flying out from (x, y); p 0..1 is how far they have flown."""
    if a <= .01 or p <= .01: return
    aa = a * (1 - fade)
    for k in range(n):
        ang = k * 2 * math.pi / n + seed * .37
        rr = r * ease(p) * (0.85 + 0.15 * math.sin(k * 2.3 + seed))
        x1, y1 = x + rr * math.cos(ang), y + rr * math.sin(ang) + 30 * p * p
        x0, y0 = x + rr * .55 * math.cos(ang), y + rr * .55 * math.sin(ang) + 18 * p * p
        c.line([(x0, y0), (x1, y1)], mix(col, .55, bg), 5, aa, bg)
        c.circ(x1, y1, 7, col, aa, bg=bg)

def shell(c, x, y, s=1.0, a=1.0, cut=0.0, open_=0.0, bg=BG):
    """Firework shell: a paper ball; cut 0..1 reveals the stars and powder inside; open_ splits it."""
    if a <= .01: return
    r = 150 * s
    if cut < .5:
        c.circ(x, y, r, SHELL, a, bg=bg)
        c.line([(x - r * .9, y - r * .3), (x + r * .9, y - r * .3)], mix(BG, .3, SHELL), 4, a, SHELL)
        c.line([(x - r * .9, y + r * .3), (x + r * .9, y + r * .3)], mix(BG, .3, SHELL), 4, a, SHELL)
    else:
        c.circ(x, y, r, SHELL, a, bg=bg)
        c.circ(x, y, r - 14 * s, (40, 34, 34), a, bg=SHELL)
        c.circ(x, y, 46 * s, (70, 70, 74), a, bg=(40, 34, 34))
        cols = (RD, GR, BL, YE, RD, GR, BL, YE, PU, RD, GR, BL)
        for k in range(12):
            ang = k * math.pi / 6
            c.circ(x + 95 * s * math.cos(ang), y + 95 * s * math.sin(ang), 17 * s, cols[k], a, bg=(40, 34, 34))
    c.line([(x, y - r), (x + 10 * s, y - r - 50 * s)], (200, 200, 200), 5, a, bg)

def flamebox(c, x, y, s, col, a=1.0, bg=BG, t=0.0):
    """Little flame of a given colour standing on (x, y)."""
    if a <= .01: return
    w = 46 * s * (1 + .05 * math.sin(t * 9))
    h = 120 * s * (1 + .06 * math.sin(t * 7 + 1))
    c.d.ellipse([((x - w) * c.k), ((y - h) * c.k), ((x + w) * c.k), (y * c.k)], fill=mix(col, a * .8, bg))
    c.d.ellipse([((x - w * .5) * c.k), ((y - h * .6) * c.k), ((x + w * .5) * c.k), ((y - 6) * c.k)], fill=mix(WH, a * .7, mix(col, a * .8, bg)))

def bar_glow(c, x0, x1, y, heat, a=1.0, bg=BG):
    """A metal rod glowing with heat 0..1: dull grey -> red -> orange -> yellow -> white."""
    if a <= .01: return
    stops = [(0, (90, 90, 100)), (.3, (200, 40, 30)), (.55, OR), (.8, (255, 230, 120)), (1, WH)]
    for (h0, c0), (h1, c1) in zip(stops, stops[1:]):
        if heat <= h1:
            f = (heat - h0) / (h1 - h0) if h1 > h0 else 0
            col = tuple(int(c0[i] + (c1[i] - c0[i]) * clamp(f)) for i in range(3)); break
    else: col = WH
    if heat > .3: c.rr(x0 - 30, y - 60, x1 + 30, y + 60, 50, mix(col, .18 * heat, bg), a, bg=bg)
    c.rr(x0, y - 28, x1, y + 28, 26, col, a, bg=bg)

def atom(c, x, y, a, jump=0.0, fall=0.0, col=BL, bg=BG, t=0.0, wa=1.0):
    """Nucleus with two energy levels; jump lifts the electron, fall drops it back and lets out a light wave."""
    if a <= .01: return
    c.circ(x, y, 42, (200, 90, 90), a, bg=bg)
    c.circ(x, y, 140, None, a, outline=DIM, ow=3, bg=bg)
    c.circ(x, y, 250, None, a, outline=mix(DIM, .6, bg), ow=3, bg=bg)
    r = 140 + 110 * ease(jump) - 110 * ease(fall)
    ang = -math.pi / 2 + t * .9
    c.circ(x + r * math.cos(ang), y + r * math.sin(ang), 20, CY, a, bg=bg)
    if fall > .05:
        p = clamp(fall * 1.2)
        xs = [x + 270 + k * 8 for k in range(int(60 * p))]
        if len(xs) > 1:
            pts = [(xx, y - 260 + 26 * math.sin((xx - x) * .09 - t * 8)) for xx in xs]
            if a * wa > .01: c.line(pts, col, 7, a * wa, bg)

def tile(c, x, y, sym, name, col, a, lit=1.0, bg=BG, t=0.0):
    """Element tile with a flame of its colour above it."""
    if a <= .01: return
    c.rr(x - 120, y - 90, x + 120, y + 90, 22, CARD, a, outline=col, ow=4, bg=bg)
    c.text(x, y - 18, sym, 72, col, a, w='Bold', bg=CARD)
    c.text(x, y + 52, name, 28, INK, a, w='Medium', bg=CARD)
    if lit > .01: flamebox(c, x, y - 110, 1.0, col, a * lit, bg, t)

def molecule(c, x, y, a, split=0.0, bg=BG):
    """Copper chloride: a copper ball joined to a chlorine ball; split 0..1 pulls them apart."""
    if a <= .01: return
    d = 140 * ease(split)
    if split < .5: c.line([(x - 80, y), (x + 80, y)], INK, 10, a * (1 - split * 2), bg)
    c.circ(x - 80 - d, y, 70, (205, 120, 70), a, bg=bg)
    c.text(x - 80 - d, y, 'Cu', 48, BG, a, w='Bold', bg=(205, 120, 70))
    c.circ(x + 80 + d, y, 58, GR, a, bg=bg)
    c.text(x + 80 + d, y, 'Cl', 42, BG, a, w='Bold', bg=GR)

def thermo(c, x, y0, y1, level, a, bg=BG, window=None):
    """Vertical thermometer from y1 (bottom) to y0 (top); level 0..1; window=(lo, hi) shades a band."""
    if a <= .01: return
    c.rr(x - 34, y0, x + 34, y1, 34, CARD, a, outline=DIM, ow=3, bg=bg)
    h = (y1 - y0 - 20) * clamp(level)
    f = clamp((level - .4) / .5)
    col = tuple(int(BL[i] + (PK[i] - BL[i]) * f) for i in range(3))
    if h > 4: c.rr(x - 20, y1 - 10 - h, x + 20, y1 - 10, 20, col, a, bg=CARD)
    c.circ(x, y1 + 30, 50, OR, a, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Count the colours at a ', INK), ('fireworks', YE), (' show', INK)],
                 [('Red', RD), (', ', INK), ('green', GR), (', ', INK), ('gold', GOLD), (', ', INK), ('white', WH)],
                 [('A deep, clean ', INK), ('blue', BL), ('? Almost never', INK)],
                 [('Why are blue fireworks ', INK), ('so hard to make', CY), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    for k, (x, y, col, d) in enumerate(((520, 470, RD, 0), (960, 380, GR, .4), (1400, 480, GOLD, .8), (740, 640, WH, 1.2), (1200, 660, RD, 1.6))):
        p = fd(t, d, 1.4) if m2 < .01 else 1.0
        burst(c, x, y, 190, col, 1.0 * (1 - .65 * m2), p, 22, k)
    if m2 > .01:
        burst(c, 960, 520, 230, BL, m2 * (1 - .4 * m3), fd(T(2), .2, 1.2), 26, 9, fade=.55)
        c.text(960, 520, '?', 160, BL, m2 * fd(T(2), .8, .4), w='Bold')
    if m3 > .01:
        pill(c, 960, 820, 'blue', BL, m3, 40)
    # skyline so the sky reads as night
    for k in range(9):
        hh = 60 + 50 * ((k * 37) % 5)
        c.rr(80 + k * 200, 870 - hh, 240 + k * 200, 880, 6, (24, 28, 56))

def s_shell(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A firework shell: a ball packed with ', INK), ('stars', YE)],
                 [("It's fired up out of a ", INK), ('tube', CY)],
                 [('A fuse burns, then a ', INK), ('burst charge', OR), (' throws the stars out', INK)],
                 [('Each star: fuel plus a ', INK), ('metal salt', CY)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    cut = fd(T(0), 1.2, .5)
    if m1 < .01:
        shell(c, 960, 560, 1.4, a0, cut)
        if cut > .5:
            c.arrow(1250, 420, 1125, 480, YE, 4, a0, 16); small(c, 1330, 410, 'stars', a0, YE, size=32)
            c.arrow(1250, 700, 1040, 590, OR, 4, a0, 16); small(c, 1350, 710, 'burst charge', a0, OR, size=32)
    elif m2 < .01:
        c.rr(860, 560, 1060, 870, 10, (80, 60, 50), m1)
        h = 400 * fd(T(1), .3, 1.0)
        shell(c, 960, 640 - h, .7, m1, 1.0)
        for k in range(6):
            c.circ(960 + (k - 2.5) * 22, 860 - 10 * math.sin(t * 6 + k), 16, mix(OR, .6), m1 * (1 - fd(T(1), .6, .6)))
    else:
        op = fd(T(2), .4, 1.0)
        if op < .5: shell(c, 820, 540, .7, m2 * (1 - op * 2), 1.0)
        cols = (RD, GR, BL, YE, RD, GR, BL, YE, PU, RD, GR, BL)
        for k in range(12):
            ang = k * math.pi / 6; rr = 60 + 280 * op
            c.circ(820 + rr * math.cos(ang), 540 + rr * math.sin(ang) * .8, 16, cols[k], m2 * (1 - m3 * .6))
    if m3 > .01:
        x = 1500
        c.rr(x - 220, 470, x + 220, 820, 30, CARD, m3, outline=CY, ow=4)
        c.circ(x, 600, 70, (70, 70, 74), m3, bg=CARD)
        for k, col in enumerate((RD, GR, BL)):
            c.circ(x - 40 + k * 40, 600, 16, col, m3, bg=(70, 70, 74))
        c.text(x, 720, 'fuel + metal salt', 34, INK, m3, w='Bold', bg=CARD)
        c.text(x, 770, '= one star', 30, CY, m3, w='Medium', bg=CARD)

def s_heat(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Fireworks make light ', INK), ('two ways', CY)],
                 [('Way one: ', INK), ('heat', OR)],
                 [('Hotter metal glows: ', INK), ('red', RD), (', ', INK), ('orange', OR), (', ', INK), ('yellow', YE), (', ', INK), ('white', WH)],
                 [('Gold', GOLD), (' sparks: hot charcoal and iron. ', INK), ('White', WH), (': magnesium', INK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        pill(c, 640, 520, '1  heat glow', OR, a0 * fd(T(0), .5, .4), 46)
        pill(c, 1280, 520, '2  ?', CY, a0 * fd(T(0), 1.0, .4), 46)
    else:
        heat = .12 + .88 * fd(T(2), .3, 6.0) if m2 > .01 else .1
        bar_glow(c, 460, 1460, 500, heat, m1 * (1 - m3))
        small(c, 960, 600, 'like a stove element: it glows hotter and brighter', m1 * (1 - m3), DIM, size=30)
        for k, (lab, col, h) in enumerate((('red', RD, .3), ('orange', OR, .55), ('yellow', YE, .8), ('white', WH, 1.0))):
            on = 1.0 if heat >= h - .02 else .25
            pill(c, 520 + k * 290, 700, lab, col, m2 * on * (1 - m3), 32)
        small(c, 960, 790, 'Illustrative', m2 * (1 - m3), DIM)
    if m3 > .01:
        for k in range(26):
            ang = -math.pi / 2 + (k - 13) * .1
            rr = 120 + 240 * ((t * .7 + k * .13) % 1)
            c.circ(620 + rr * math.cos(ang) * 1.4, 760 + rr * math.sin(ang), 6, GOLD, m3 * (1 - ((t * .7 + k * .13) % 1)))
        small(c, 620, 820, 'gold sparks', m3, GOLD, size=32)
        c.circ(1320, 560, 150, mix(WH, .15), m3 * .5)
        c.circ(1320, 560, 90 + 6 * math.sin(t * 10), WH, m3 * .9)
        small(c, 1320, 820, 'white flash', m3, WH, size=32)

def s_electron(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Way two: give the ', INK), ('electrons', CY), (' a kick', INK)],
                 [('They ', INK), ('jump up', CY), (' an energy level...', INK)],
                 [('...then ', INK), ('fall back', CY), (' and let out light', INK)],
                 [('Each substance gives its ', INK), ('own colours', YE)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ax = 700 if m3 < .01 else 560
    atom(c, ax, 540, a0, jump=fd(T(1), .2, .6) if m1 > .01 else 0, fall=fd(T(2), .2, 1.2) if m2 > .01 else 0, t=t, wa=1 - m3)
    if m1 > .01 and m2 < .01:
        c.arrow(ax + 300, 620, ax + 300, 380, CY, 5, m1, 18); small(c, ax + 410, 500, 'energy in', m1, CY, size=30)
    if m2 > .01:
        small(c, ax + 520, 330, 'light out', m2 * (1 - m3), BL, size=32)
    if m3 > .01:
        for k, (lab, col) in enumerate((('strontium', RD), ('barium', GR), ('copper', BL))):
            y = 340 + k * 170
            c.rr(1150, y - 60, 1700, y + 60, 20, CARD, m3 * fd(T(3), k * .3, .3), outline=col, ow=3)
            c.text(1180, y, lab, 36, INK, m3 * fd(T(3), k * .3, .3), 'lm', w='Bold', bg=CARD)
            for j in range(3):
                c.rr(1500 + j * 50 - (k * 13 % 20), y - 40, 1514 + j * 50 - (k * 13 % 20), y + 40, 4, col, m3 * fd(T(3), k * .3, .3), bg=CARD)
        small(c, 1425, 830, 'each has its own bright lines of colour', m3, DIM, size=28)

def s_palette(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Strontium', RD), (' gives red. ', INK), ('Barium', GR), (' gives green', INK)],
                 [('Sodium', YE), (', as in table salt, gives ', INK), ('yellow', YE)],
                 [('Copper', BL), (' gives ', INK), ('blue', BL)],
                 [('Strontium + copper = ', INK), ('purple', PU)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    tile(c, 360, 640, 'Sr', 'strontium', RD, a0, fd(T(0), .5, .4), t=t)
    tile(c, 720, 640, 'Ba', 'barium', GR, a0 * fd(T(0), 1.6, .4), fd(T(0), 2.0, .4), t=t)
    tile(c, 1080, 640, 'Na', 'sodium', YE, m1, fd(T(1), .4, .4), t=t)
    if m1 > .01: small(c, 1080, 770, 'salt on a gas flame: yellow-orange', m1 * (1 - m2), YE, size=26)
    tile(c, 1440, 640, 'Cu', 'copper', BL, m2, fd(T(2), .3, .4), t=t)
    if m3 > .01:
        c.rr(1150, 300, 1730, 400, 30, CARD, m3, outline=PU, ow=4)
        c.text(1440, 350, 'Sr  +  Cu  =  purple', 40, PU, m3, w='Bold', bg=CARD)

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So copper gives blue. Why not just ', INK), ('add more copper', BL), ('?', INK)],
                 [('Pause', YE), (' and guess', INK)]], size=60)
    m1 = hl(1)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    tile(c, 960, 560, 'Cu', 'copper', BL, a0, 1.0, t=t)
    for k in range(3):
        c.text(1220 + k * 70, 500, '+', 70, BL, a0 * fd(T(0), 1.0 + k * .3, .3), w='Bold')
    if m1 > .01:
        r = 120 + 8 * math.sin(t * 5)
        c.circ(960, 800, 46, YE, m1)
        c.text(960, 800, '?', 60, BG, m1, w='Bold', bg=YE)
        k = int(clamp(T(1) / 1.6) * 3)
        for j in range(3):
            c.circ(1100 + j * 50, 800, 12, YE if j <= k else DIM, m1)

def s_toohot(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The blue comes from ', INK), ('copper chloride', BL)],
                 [('Copper joined to ', INK), ('chlorine', GR), (', glowing in the flame', INK)],
                 [('But it is fragile. Too hot, and it ', INK), ('breaks apart', PK)],
                 [('The blue fades to ', INK), ('green', GR), (', or washes out to ', INK), ('white', WH)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    split = fd(T(2), .6, .8) if m2 > .01 else 0.0
    molecule(c, 760, 560, a0, split)
    glow = 1 - split
    if glow > .01:
        c.circ(760, 560, 260, mix(BL, .2 * glow), a0 * glow * (.6 + .4 * m1))
        molecule(c, 760, 560, a0, split)
        small(c, 760, 700, 'copper chloride: the blue light', a0 * glow, BL, size=30)
    if m2 > .01:
        thermo(c, 1400, 300, 780, .35 + .6 * fd(T(2), 0, 1.0), m2)
        c.text(1520, 330, 'too hot', 34, PK, m2 * fd(T(2), .7, .3), 'lm', w='Bold')
    if m3 > .01:
        for k, col in enumerate((GR, WH)):
            burst(c, 560 + k * 400, 800, 70, col, m3, fd(T(3), .3 + k * 1.0, .8), 16, k)

def s_window(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('But a firework needs a ', INK), ('hot flame', OR), (' to be bright', INK)],
                 [('So blue lives in a ', INK), ('narrow window', CY)],
                 [('Hot enough to glow. ', INK), ('Cool enough', BL), (' to keep the blue', INK)],
                 [('And one pinch of ', INK), ('sodium', YE), (' shouts yellow over it', INK)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    x0, x1, y = 320, 1600, 640
    c.rr(x0, y - 30, x1, y + 30, 30, CARD, a0)
    for k in range(40):
        f = k / 39
        col = (int(90 + 165 * f), int(90 + 60 * f), int(110 - 50 * f))
        c.rr(x0 + 10 + f * (x1 - x0 - 40), y - 18, x0 + 40 + f * (x1 - x0 - 40), y + 18, 8, col, a0 * .8, bg=CARD)
    c.text(x0, y + 80, 'cooler', 32, DIM, a0, 'lm', w='Bold')
    c.text(x1, y + 80, 'hotter', 32, OR, a0, 'rm', w='Bold')
    small(c, 960, y + 150, 'Illustrative', a0, DIM)
    c.text(x0 + 120, y - 110, 'dim', 40, DIM, a0 * fd(T(0), .8, .4), w='Bold')
    flamebox(c, x0 + 120, y - 150, .6, (120, 90, 90), a0 * fd(T(0), .8, .4), t=t)
    if m1 > .01:
        wx0, wx1 = 1020, 1220
        c.rr(wx0, y - 60, wx1, y + 60, 16, None, m1, outline=CY, ow=5)
        flamebox(c, (wx0 + wx1) / 2, y - 90, .9, BL, m1, t=t)
        c.text((wx0 + wx1) / 2, y - 280, 'blue', 40, BL, m1 * (1 - m3), w='Bold')
    if m2 > .01:
        flamebox(c, 1480, y - 90, .9, WH, m2, t=t)
        c.text(1480, y - 280, 'washed out', 36, WH, m2, w='Bold')
        c.arrow(1240, y - 90, 1380, y - 90, DIM, 4, m2, 14)
    if m3 > .01:
        aa = m3 * fd(T(3), .5, .5)
        c.circ(1120, y - 150, 110, mix(YE, .25), aa)
        flamebox(c, 1120, y - 90, 1.0, YE, aa, t=t)
        c.text(1120, y - 280, 'sodium: yellow wins', 36, YE, aa, w='Bold')

def s_answer(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So why is ', INK), ('blue', BL), (' so rare?', INK)],
                 [("Copper's blue needs ", INK), ('copper chloride', BL)],
                 [('And copper chloride ', INK), ('falls apart', PK), (' if the flame gets too hot', INK)],
                 [('2014: a chlorine-free blue, using ', INK), ('copper iodide', CY)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    burst(c, 960, 500, 240, BL, a0 * (1 - m1 * .7), fd(T(0), 0, 1.4), 28, 3)
    if m1 > .01:
        molecule(c, 960, 520, m1 * (1 - m3), fd(T(2), .4, .8) if m2 > .01 else 0)
        if m2 > .01: c.text(960, 700, 'too hot', 40, PK, m2 * (1 - m3) * fd(T(2), .9, .3), w='Bold')
    if m3 > .01:
        c.rr(560, 380, 1360, 760, 30, CARD, m3, outline=CY, ow=4)
        c.text(960, 450, 'LMU Munich, 2014', 34, DIM, m3, w='Medium', bg=CARD)
        c.circ(860, 580, 64, (205, 120, 70), m3, bg=CARD); c.text(860, 580, 'Cu', 44, BG, m3, w='Bold', bg=(205, 120, 70))
        c.circ(1050, 580, 76, PU, m3, bg=CARD); c.text(1050, 580, 'I', 50, BG, m3, w='Bold', bg=PU)
        c.text(960, 710, 'copper iodide: a strong blue emitter', 32, CY, m3, w='Bold', bg=CARD)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Each colour comes from a metal', 'strontium red, barium green, copper blue', CY),
            (2, 'Electrons jump and fall back', 'and the fall lets out its own colour of light', YE),
            (3, 'Blue breaks in the heat', 'copper chloride falls apart if it gets too hot', BL))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: c.circ(470 + dx, y + 72, 34, RD, a, bg=CARD)
        elif ln == 2: c.arrow(470 + dx, y + 100, 470 + dx, y + 40, YE, 5, a, 14)
        else: c.circ(470 + dx, y + 72, 34, BL, a, bg=CARD)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    burst(c, 1500, 420, 300, BL, 1, 1, 30, 2)
    burst(c, 1330, 720, 140, RD, .9, 1, 18, 5)
    burst(c, 1700, 760, 120, GR, .9, 1, 18, 7)

SCENES = [
 ('THE QUESTION', ["Next time you watch fireworks, count the colours.",
                   "Red. Green. Gold. White.",
                   "But a deep, clean blue? You'll almost never see one.",
                   "So why are blue fireworks so hard to make?"], s_hook),
 ('INSIDE A SHELL', ["A firework shell is a ball packed with little pellets called stars.",
                     "It's fired up into the sky out of a tube.",
                     "A fuse burns for a set time, then a burst charge throws the stars out.",
                     "Each star is fuel, mixed with a metal salt."], s_shell),
 ('TWO KINDS OF LIGHT', ["Fireworks make light in two ways.",
                         "The first is plain heat.",
                         "Heat a metal and it glows, like a stove element. Red, then orange, yellow, and white as it gets hotter.",
                         "Gold sparks are hot bits of charcoal and iron. White flashes come from metals like magnesium."], s_heat),
 ('ELECTRONS', ["The second way is cleverer. The heat gives the electrons in the metal a kick.",
                "They jump up to a higher energy level.",
                "Then they fall back, and let that energy out as light.",
                "And each substance gives off its own particular colours."], s_electron),
 ('THE PALETTE', ["Strontium gives red. Barium gives green.",
                  "Sodium, the same as in table salt, gives yellow.",
                  "And copper gives blue.",
                  "Mix strontium and copper, and you get purple."], s_palette),
 ('QUICK QUESTION', ["So if copper gives blue, why not just add more copper?",
                     "Pause and guess."], s_quiz),
 ('TOO HOT', ["Here's the catch. The blue mostly comes from copper chloride.",
              "That's copper joined to chlorine, glowing in the flame.",
              "But copper chloride is fragile. If the flame gets too hot, it breaks apart.",
              "And the blue fades towards green, or washes out to white."], s_toohot),
 ('THE WINDOW', ["But a firework needs a hot flame to be bright.",
                 "So blue lives in a narrow window.",
                 "Hot enough to glow, but cool enough to keep the blue alive.",
                 "And even a little sodium shouts yellow over everything else."], s_window),
 ('THE ANSWER', ["So why is blue so rare?",
                 "Copper's blue needs copper chloride.",
                 "And copper chloride falls apart if the flame gets too hot.",
                 "Chemists are still working on it. In 2014, a team in Munich made a blue mix with no chlorine at all, using copper iodide."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: each firework colour comes from a metal. Strontium red, barium green, copper blue.",
            "Two: heat makes electrons jump up, and when they fall back, they give off their own colour of light.",
            "Three: blue breaks in the heat, because copper chloride falls apart if it gets too hot.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: look for blue (s_hook 2); line 1: why so rare (s_hook 3)."""
    s_hook(c, lambda i: (T(0) + 3 if i in (0, 1) else (T(0) if i == 2 else (T(1) if i == 3 else -99))), t)

def short_palette(c, T, t):
    """Line 0: Sr red, Ba green (s_palette 0); line 1: copper blue (s_palette 2); sodium tile appears without its headline."""
    s_palette(c, lambda i: (T(0) if i == 0 else (T(1) if i == 2 else (T(1) - .001 if i == 1 and T(1) > -.1 else -99))), t)

def short_toohot(c, T, t):
    """Line 0: copper chloride (s_toohot 0-1); line 1: breaks apart (s_toohot 2); line 2: fades (s_toohot 3)."""
    s_toohot(c, lambda i: (T(0) if i == 0 else (T(0) - 1.6 if i == 1 else (T(1) if i == 2 else (T(2) if i == 3 else -99)))), t)

def short_window(c, T, t):
    """Line 0: hot flame (s_window 0); line 1: narrow window, cool enough (s_window 1-2)."""
    s_window(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else (T(1) - 1.4 if i == 2 and T(1) > 1.4 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Next time you watch fireworks, look for a deep, clean blue. You'll almost never find one.",
                   "So why are blue fireworks so rare?"], short_hook),
 ('THE COLOURS', ["Each colour comes from a metal salt. Strontium glows red, and barium glows green.",
                  "And copper glows blue."], short_palette),
 ('THE CATCH', ["But the blue really comes from copper chloride.",
                "And copper chloride is fragile. If the flame gets too hot, it breaks apart.",
                "The blue fades to green, or washes out to white."], short_toohot),
 ('THE WINDOW', ["Fireworks need hot flames to be bright.",
                 "So blue only lives in a narrow window: hot enough to glow, cool enough to survive."], short_window),
 ('SO', ["That's why blue is the hardest firework colour to make.",
         "Too hot, and the blue breaks."], card('Blue breaks in the heat.', 'Too hot, and it fades.', size=84)),
]
SHORT_HITS = [(4, 1, 0.0)]
