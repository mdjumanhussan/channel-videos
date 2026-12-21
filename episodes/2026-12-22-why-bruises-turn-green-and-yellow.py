"""Episode: why does a bruise turn green, then yellow? (haem breakdown by macrophages; the body's daily blood recycling).
Sources: Cleveland Clinic, 'Bruises' (leaking capillaries under unbroken skin; first red or purplish, later brown, green
or yellow; on darker skin purple, dark brown or black; most fade within two weeks; see a provider for bruising that lasts
more than two weeks or appears for no reason). Discover Magazine, Ask Discover (2003) (trauma ruptures capillaries;
leaked haemoglobin loses oxygen, blue or purplish; decomposed into green biliverdin, then yellow bilirubin).
The Blood Project, 'Bruises' (sequential metabolism of haem by tissue macrophages; haem -> biliverdin (green) via haem
oxygenase; biliverdin -> bilirubin (yellow) via biliverdin reductase; iron stored as haemosiderin (brown)).
Langlois et al. 2015, Forensic Sci Med Pathol 11(4) (HO-1 in bruise macrophages, rat model).
Maguire et al. 2005, Arch Dis Child (PMC1720275) (clinicians aged bruises to within 24 h correctly less than 40% of the
time; ageing by colour has no scientific basis). forensicmed.co.uk (colour changes begin at the margins; not all bruises
turn yellow; Langlois and Gresham 1991).
Slusarczyk and Mleczko-Sanecka 2021, 'The Multiple Facets of Iron Recycling', Genes (PMC8469827) (2-3 million aged red
cells sequestered per second; about 25 mg iron a day for erythropoiesis; about 80-90% of it from recycling).
PMC8123811 (red cells circulate about 120 days; spleen red-pulp macrophages; 25 mg/day; diet only 1-2 mg/day).
Australian Red Cross Lifeblood, 'Iron physiology and metabolism' (absorb about 1-2 mg a day from 10-15 mg eaten).
University of Maryland, 3 Jan 2024, on Hall et al., Nature Microbiology (gut microbes' bilirubin reductase turns
bilirubin into urobilinogen, which degrades into urobilin, the yellow of urine).
No invented numbers; all drawings are diagrams."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why Bruises Turn Green and Yellow"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Why does a bruise turn green?"          # 29 chars
HITS = [(0, 3, 0.0), (3, 2, 0.0), (6, 2, 0.0)]          # 'taking apart old blood'; 'biliverdin, the green'; 'millions every second'
THUMB = ['GREEN BRUISE?', "IT'S OLD BLOOD", 'BEING RECYCLED']
THUMB_COLS = [INK, INK, GR]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 2): 0.3, (5, 1): 1.4, (8, 2): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
CAPTION_FIXES = {}

# Colour code: blood = RD; green pigment = GN; yellow pigment = YB; the clean-up cells = CY.
SKIN = (222, 170, 138); SKIN2 = (196, 138, 108); DERM = (178, 112, 104); FAT = (230, 205, 150); DSKIN = (110, 72, 52)
RD = (205, 40, 60); RD2 = (150, 26, 46); PURP = (112, 52, 128); GN = (120, 180, 70); YB = (236, 204, 80); BRN = (140, 92, 52)
FE = (230, 120, 50); CELL = (64, 170, 220); TABLE = (120, 84, 56)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=64):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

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

def blob(cx, cy, r, t=0.0, seed=0, n=28, wob=.12, sx=1.0, sy=1.0):
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n
        rr = r * (1 + wob * math.sin(3 * th + seed + t * 1.3) + wob * .6 * math.sin(5 * th - seed * 1.7 - t))
        pts.append((cx + rr * math.cos(th) * sx, cy + rr * math.sin(th) * sy))
    return pts

# ---------- shapes ----------
def bruise(c, cx, cy, r, p, a=1.0, bg=SKIN, t=0.0):
    """A bruise seen on the skin. p: 0 fresh red/purple, 1 green edge, 2 yellow edge, 3 nearly gone."""
    if a <= .01: return
    if p < 1:
        rings = [(1.0, mix(PURP, .55 + .45 * p, bg)), (.7, mix(PURP, .8, RD2)), (.4, mix(RD2, .9, PURP))]
    elif p < 2:
        q = p - 1
        rings = [(1.05, mix(GN, .75 * q + .2, mix(PURP, .5, bg))), (.75, mix(GN, .4 * q, PURP)), (.45, mix(PURP, .9, RD2))]
    else:
        q = min(1, p - 2)
        rings = [(1.1, mix(YB, .8, bg)), (.8, mix(GN, 1 - .6 * q, YB)), (.45, mix(BRN, q * .7, mix(GN, .6, PURP)))]
    for k, (f, col) in enumerate(rings):
        poly(c, blob(cx, cy, r * f, t * .2, seed=k * 1.9 + 1, wob=.09, sy=.72), col, a, bg)

def leg(c, a=1.0, x0=200, x1=1500, y=600, h=150):
    """A shin seen from the side, lying left to right, with a foot at the right end."""
    if a <= .01: return
    c.rr(x0, y - h / 2, x1, y + h / 2, h / 2, SKIN, a)
    c.rr(x1 - 120, y - h / 2 - 10, x1 + 60, y + h / 2 + 90, 60, SKIN, a)
    c.rr(x0 + 40, y - h / 2 + 18, x1 - 60, y - h / 2 + 32, 7, mix((255, 255, 255), .25, SKIN), a * .7, bg=SKIN)

def rbc(c, x, y, r, a=1.0, bg=BG, col=RD):
    """A red blood cell seen face on: a disc with a paler dimple."""
    if a <= .01 or r <= 1: return
    c.circ(x, y, r, col, a, bg=bg); c.circ(x, y, r * .45, mix(col, .7, (255, 150, 160)), a, bg=col)

def macro(c, x, y, r, t, a=1.0, seed=0, bg=BG, nucleus=True):
    """A macrophage: a wobbly translucent cell with a nucleus."""
    if a <= .01: return
    poly(c, blob(x, y, r * 1.12, t, seed, wob=.14), mix(CELL, .35), a, bg)
    poly(c, blob(x, y, r, t, seed, wob=.14), mix(CELL, .6), a, bg)
    if nucleus: c.circ(x - r * .25, y - r * .15, r * .3, mix(PU, .8, mix(CELL, .6)), a, bg=mix(CELL, .6))

def ring(c, x, y, r, col, a=1.0, open_=0.0, fe=1.0, bg=BG, fe_dx=0.0):
    """The ring that holds the iron in haem, drawn as a ring of 4 lobes; open_ 0..1 cuts it into a chain."""
    if a <= .01: return
    if open_ < .02:
        for k in range(4):
            th = math.pi / 4 + k * math.pi / 2
            c.circ(x + r * math.cos(th), y + r * math.sin(th), r * .42, None, a, outline=col, ow=8, bg=bg)
        c.circ(x, y, r * .98, None, a, outline=col, ow=8, bg=bg)
    else:
        # unrolled: four lobes in a gently curved chain
        for k in range(4):
            u = (k - 1.5) / 1.5
            px = x + u * r * (1.2 + 1.2 * open_); py = y + r * .9 * open_ * (u * u - .6)
            pr = r * .42
            c.circ(px, py, pr, None, a, outline=col, ow=8, bg=bg)
            if k < 3:
                u2 = (k - .5) / 1.5
                qx = x + u2 * r * (1.2 + 1.2 * open_); qy = y + r * .9 * open_ * (u2 * u2 - .6)
                c.line([(px + pr * .9, py), (qx - pr * .9, qy)], col, 8, a, bg)
    if fe > .01:
        c.circ(x + fe_dx, y, r * .3, FE, a * fe, bg=bg)
        c.text(x + fe_dx, y, 'Fe', int(r * .3), DARKT, a * fe, w='Bold', bg=FE)

DARKT = (30, 20, 10)

def scissors(c, x, y, s, a, ang=0.0):
    if a <= .01: return
    for d in (-1, 1):
        th = ang + d * .35
        c.line([(x, y), (x + 70 * s * math.cos(th), y + 70 * s * math.sin(th))], METAL_, 7 * s, a)
        c.circ(x - 30 * s * math.cos(th), y - 30 * s * math.sin(th), 16 * s, None, a, outline=METAL_, ow=5)
METAL_ = (190, 198, 212)

def skin_section(c, a, x0=180, x1=1740, top=420):
    """Cross-section of skin: thin top layer, dermis, fat."""
    if a <= .01: return
    c.rr(x0, top, x1, top + 40, 0, SKIN, a)
    c.rr(x0, top + 40, x1, top + 300, 0, DERM, a)
    c.rr(x0, top + 300, x1, top + 420, 0, FAT, a)
    for k in range(9):
        c.circ(x0 + 80 + k * 175, top + 360, 40, mix(FAT, .85, (255, 240, 200)), a * .6, bg=FAT)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('You bump your leg on the ', INK), ('coffee table', YE)],
                 [('A day later: a ', INK), ('purple patch', PURP)],
                 [('A week later: ', INK), ('green', GN), ('. Then ', INK), ('yellow', YB)],
                 [('Your body is taking apart ', INK), ('old blood', RD)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    leg(c, a0)
    # table edge swings in and taps the shin
    hit = fd(T(0), .3, .5) * (1 - fd(T(0), 1.0, .5))
    tx = 760; ty = 380 + 90 * hit
    c.rr(tx - 220, ty - 50, tx + 220, ty + 10, 10, TABLE, a0 * (1 - m1))
    if T(0) > .7 and T(0) < 1.6:
        k = (T(0) - .7) / .9
        for j in range(8):
            th = j * math.pi / 4
            c.line([(tx + 60 * k * math.cos(th), 560 + 40 * k * math.sin(th)), (tx + 100 * k * math.cos(th), 560 + 70 * k * math.sin(th))], YE, 5, a0 * (1 - k))
    p = 0.0
    if m1 > .01: p = .3 * m1
    if m2 > .01: p = .3 + 1.9 * fd(T(2), 0, 3.0)
    if m1 > .01: bruise(c, tx, 600, 95 * (.6 + .4 * m1), p, a0 * m1, SKIN, t)
    if m2 > .01:
        for k, (lab, col) in enumerate((('day 1', PURP), ('later', GN), ('later still', YB))):
            x = 560 + k * 200
            c.rr(x - 70, 760, x + 70, 820, 12, col, m2 * fd(T(2), k * .7, .4))
            c.text(x, 850, lab, 26, DIM, m2 * fd(T(2), k * .7, .4), w='Medium')
    if m3 > .01:
        c.rr(1300, 300, 1820, 520, 24, CARD, m3, outline=RD, ow=3)
        for k in range(5):
            rbc(c, 1360 + k * 90, 380 + 18 * math.sin(t * 2 + k), 30, m3 * (1 - .15 * k), bg=CARD, col=mix(RD, 1 - .18 * k, GN if k < 3 else YB))
        c.text(1560, 470, 'not your skin going bad', 28, INK, m3, w='Medium', bg=CARD)

def s_leak(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A knock breaks tiny vessels: ', INK), ('capillaries', RD)],
                 [('The skin holds. The blood is ', INK), ('trapped underneath', RD)],
                 [('Through skin it looks ', INK), ('red, blue or purple', PURP)],
                 [('On darker skin: ', INK), ('dark brown or black', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    if m2 < .99:
        ak = a0 * (1 - m2)
        skin_section(c, ak)
        # capillary: a wavy tube across the dermis, broken in the middle
        br = fd(T(0), 1.2, .5)
        pts = [(220 + i * 20, 560 + 26 * math.sin(i * .35)) for i in range(76)]
        gap = 90 * br
        left = [p for p in pts if p[0] < 960 - gap / 2]; right = [p for p in pts if p[0] > 960 + gap / 2]
        c.line(left, RD2, 22, ak, DERM); c.line(right, RD2, 22, ak, DERM)
        c.line(left, RD, 12, ak, RD2); c.line(right, RD, 12, ak, RD2)
        for k in range(6):
            ph = (t * .35 + k / 6) % 1
            x = 240 + ph * 680
            if x < 960 - gap / 2: rbc(c, x, 560 + 26 * math.sin((x - 220) / 20 * .35), 7, ak, bg=RD)
        if br > .01:
            c.arrow(960, 330, 960, 410, YE, 6, ak * br, 18); pill(c, 960, 290, 'knock', YE, ak * br, 28)
        # leak: blood spreading in the dermis
        sp = fd(T(1), 0, 2.5) if T(1) > 0 else 0
        if sp > .01:
            poly(c, blob(960, 580, 40 + 190 * sp, t, 2, wob=.1, sy=.45), mix(RD, .85, DERM), ak, DERM)
            for k in range(14):
                th = k * 2.4; rr = (30 + 150 * sp) * ((k % 5) / 5 + .2)
                rbc(c, 960 + rr * math.cos(th), 580 + rr * .45 * math.sin(th), 9, ak, bg=mix(RD, .85, DERM), col=RD2)
            c.text(1440, 520, 'skin not broken', 30, INK, ak * m1, w='Bold', bg=DERM)
            c.check(1440, 470, 40, GR, ak * m1, fd(T(1), .3, .5))
    if m2 > .01:
        for k, (sk, lab, p) in enumerate(((SKIN, 'lighter skin', .2), (DSKIN, 'darker skin', .2))):
            x = 620 + k * 680; ak = m2 if k == 0 else m3
            if ak < .01: continue
            c.rr(x - 260, 330, x + 260, 760, 40, sk, ak)
            if k == 0: bruise(c, x, 540, 130, p, ak, sk, t)
            else:
                for j, f in enumerate((1.0, .65, .35)):
                    poly(c, blob(x, 540, 130 * f, 0, j + 3, wob=.09, sy=.72), mix((30, 18, 22), .45 + .2 * j, DSKIN), ak, DSKIN)
            c.text(x, 820, lab, 32, INK, ak, w='Medium')

def s_eaters(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Your body ', INK), ('cleans it up', CY)],
                 [('Macrophages', CY), (': the name means ', INK), ('"big eaters"', YE)],
                 [('They ', INK), ('swallow', CY), (' the broken red cells', RD)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    c.rr(200, 300, 1720, 840, 40, DERM, a0)
    poly(c, blob(960, 580, 330, t * .3, 5, wob=.08, sy=.6), mix(RD, .6, DERM), a0 * (1 - .7 * fd(T(2), .5, 3)), DERM)
    rng = [(math.cos(k * 2.39) * (40 + (k * 37) % 280), math.sin(k * 2.39) * (20 + (k * 23) % 150)) for k in range(30)]
    cells = [(640, 470, 0), (1280, 480, 2), (960, 720, 4)]
    eaten = fd(T(2), .3, 3.2) if T(2) > 0 else 0
    for k, (dx, dy) in enumerate(rng):
        x, y = 960 + dx, 580 + dy
        mi = min(range(3), key=lambda j: (cells[j][0] - x) ** 2 + (cells[j][1] - y) ** 2)
        mx, my = cells[mi][0], cells[mi][1]
        q = clamp(eaten * 1.6 - (k % 10) / 10)
        x, y = x + (mx - x) * q, y + (my - y) * q
        rbc(c, x, y, 18 * (1 - .6 * q), a0 * (1 - q), bg=mix(RD, .6, DERM), col=RD if k % 3 else RD2)
    for j, (x, y, sd) in enumerate(cells):
        enter = fd(T(1), j * .4, 1.4) if T(1) > 0 else 0
        sx = x + (1 - enter) * (-700 if x < 960 else 700) * (0 if j == 2 else 1)
        sy = y + (1 - enter) * (500 if j == 2 else 0)
        macro(c, sx, sy, 95 + 20 * eaten, t, a0 * enter, sd, DERM)
        if eaten > .05:
            for k in range(int(5 * eaten)):
                rbc(c, sx + 30 * math.cos(k * 1.7), sy + 25 + 20 * math.sin(k * 1.7), 10, a0 * enter * .8, bg=mix(CELL, .6), col=RD2)
    if m1 > .01: pill(c, 960, 880 - 30, 'clean-up cells', CY, m1 * (1 - m2), 28)
    if m2 > .01: pill(c, 960, 880 - 30, 'like a vacuum on a spill', CY, m2, 28)

def s_green(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Inside: the red pigment, ', INK), ('hemoglobin', RD)],
                 [('An enzyme ', INK), ('cuts the ring', YE), (', the ', INK), ('iron', FE), (' comes out', INK)],
                 [('What\'s left: ', INK), ('biliverdin', GN), (', the green', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    macro(c, 960, 560, 330, t * .5, a0 * .5, 7, nucleus=False)
    cut = fd(T(1), .6, 1.2) if T(1) > 0 else 0
    col = mix(GN, m2, RD)
    fe_out = fd(T(1), 1.4, 1.0) if T(1) > 0 else 0
    ring(c, 960, 560, 120, col, a0, open_=cut * .9, fe=1.0, fe_dx=fe_out * 360, bg=mix(CELL, .6))
    if m1 > .01:
        scissors(c, 960 - 10, 560 - 190 + 30 * math.sin(min(T(1), 1.5) * 6), 1.1, m1 * (1 - fe_out), math.pi / 2)
        if fe_out > .3: pill(c, 1320, 690, 'iron (Fe)', FE, fe_out, 28)
    if a0 > .01 and m1 < .01:
        c.text(960, 760, 'one piece of hemoglobin (simplified)', 28, DIM, a0, w='Medium')
    if m2 > .01:
        c.rr(470, 720, 730, 800, 18, GN, m2)
        c.text(600, 836, 'biliverdin', 30, GN, m2, w='Bold')
        c.text(960, 836, 'Diagram', 24, DIM, m2, w='Medium')

def s_yellow(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A second enzyme: ', INK), ('biliverdin', GN), (' becomes ', INK), ('bilirubin', YB)],
                 [('Bilirubin', YB), (' is yellow. Same job, ', INK), ('next step', YE)],
                 [('Leftover iron can be stored as a ', INK), ('brown', BRN), (' pigment', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    steps = (('hemoglobin', RD), ('biliverdin', GN), ('bilirubin', YB))
    tf = fd(T(0), .8, 1.5) if T(0) > 0 else 0
    for k, (lab, col) in enumerate(steps):
        x = 420 + k * 540
        ak = a0 if k < 2 else a0 * tf
        c.rr(x - 190, 330, x + 190, 600, 30, CARD, ak, outline=col, ow=4)
        ring(c, x, 445, 60, col, ak, open_=0 if k == 0 else .9, fe=1.0 if k == 0 else 0.0, bg=CARD)
        c.text(x, 560, lab, 36, col, ak, w='Bold', bg=CARD)
        if k < 2: c.arrow(x + 200, 465, x + 330, 465, DIM, 5, a0 * (1 if k == 0 else tf), 16)
    if m1 > .01:
        c.text(960, 670, 'red  >  green  >  yellow', 46, INK, m1, w='Bold')
        for k, col in enumerate((RD, GN, YB)):
            c.rr(700 + k * 180, 720, 860 + k * 180, 760, 14, col, m1)
    if m2 > .01:
        for k in range(7):
            x = 1450 + 50 * math.cos(k * 1.3) + 90 * (k % 3); y = 760 + 30 * math.sin(k * 2.1)
            c.circ(x, y, 14, BRN, m2 * fd(T(2), k * .12, .3))
        c.text(1540, 840, 'stored iron', 28, BRN, m2, w='Bold')

def s_clock(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Can you read a bruise\'s age ', INK), ('like a clock', YE), ('?', INK)],
                 [('Pause and ', INK), ('guess', YE)],
                 [('Not reliably', PK), (': right within a day ', INK), ('under 40%', YE), (' of the time', INK)],
                 [('Colours start at the ', INK), ('edges', YE), (' and overlap', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    cx, cy, r = 960, 540, 230
    ak = a0 * (1 - m2)
    if ak > .01:
        cols = (PURP, PURP, GN, GN, YB, YB, BRN, RD, PURP, GN, YB, BRN)
        for k in range(12):
            a1 = -90 + k * 30
            c.d.pieslice(((cx - r) * c.k, (cy - r) * c.k, (cx + r) * c.k, (cy + r) * c.k), a1, a1 + 30, fill=mix(cols[k], ak * .85))
        c.circ(cx, cy, r, None, ak, outline=INK, ow=6)
        ang = -math.pi / 2 + t * 1.2
        c.line([(cx, cy), (cx + r * .8 * math.cos(ang), cy + r * .8 * math.sin(ang))], INK, 8, ak)
        c.circ(cx, cy, 14, INK, ak)
        if m1 > .01:
            c.text(cx, cy + r + 60, '?', 90, YE, m1 * (.6 + .4 * math.sin(t * 5)), w='Bold')
    if m2 > .01:
        c.text(700, 470, '< 40%', 170, YE, m2 * (1 - .4 * m3), w='Bold')
        c.text(700, 600, 'of the time, doctors judged', 32, INK, m2 * (1 - .4 * m3), w='Medium')
        c.text(700, 645, 'a bruise\'s age to within 24 hours', 32, INK, m2 * (1 - .4 * m3), w='Medium')
        c.text(700, 720, 'review of studies, 2005', 26, DIM, m2 * (1 - .4 * m3), w='Medium')
        c.rr(1160, 330, 1680, 760, 40, SKIN, m2)
        poly(c, blob(1420, 545, 190, 0, 1, wob=.1, sy=.7), mix(YB, .75, SKIN), m2, SKIN)
        poly(c, blob(1420, 545, 150, 0, 4, wob=.12, sy=.7), mix(GN, .8, YB), m2, SKIN)
        poly(c, blob(1440, 540, 95, 0, 6, wob=.14, sy=.7), PURP, m2, SKIN)
        poly(c, blob(1460, 535, 45, 0, 8, wob=.14, sy=.7), RD2, m2, PURP)
        c.text(1420, 800, 'one bruise, many colours', 28, DIM, m2, w='Medium')
        if m3 > .01:
            c.circ(1420, 545, 210 + 10 * math.sin(t * 4), None, m3, outline=YE, ow=4, bg=BG)

def s_body(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Your body does this ', INK), ('all day', YE)],
                 [('A red blood cell lasts about ', INK), ('120 days', YE)],
                 [('2 to 3 million', YE), (' cleared ', INK), ('every second', RD)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    # simple torso outline with liver and spleen
    bx, by = 560, 560
    c.circ(bx, 330, 60, None, a0, outline=DIM, ow=5)
    c.rr(bx - 170, 400, bx + 170, 820, 90, None, a0, outline=DIM, ow=5)
    poly(c, blob(bx - 40, 560, 85, 0, 2, wob=.08, sx=1.3, sy=.6), mix((150, 60, 50), .9), a0)
    c.text(bx - 60, 560, 'liver', 26, INK, a0, w='Bold', bg=mix((150, 60, 50), .9))
    poly(c, blob(bx + 105, 520, 42, 0, 5, wob=.1, sx=.7, sy=1.1), mix((120, 50, 90), .95), a0)
    c.text(bx + 105, 610, 'spleen', 24, INK, a0, w='Bold')
    for j in range(3):
        macro(c, bx + 100 + 22 * math.cos(t * 2 + j * 2), 520 + 22 * math.sin(t * 2 + j * 2), 14, t, a0, j)
    if m1 > .01:
        c.rr(1020, 300, 1460, 560, 24, CARD, m1, outline=YE, ow=3)
        c.text(1240, 380, '120', 110, YE, m1, w='Bold', bg=CARD)
        c.text(1240, 480, 'days, about', 32, INK, m1, w='Medium', bg=CARD)
        rbc(c, 1560, 430, 50, m1, col=mix(RD, 1 - .5 * ((t * .3) % 1), BRN))
    if m2 > .01:
        c.text(1290, 690, '2 to 3 million', 84, YE, m2, w='Bold')
        c.text(1290, 770, 'old red cells cleared each second', 30, INK, m2, w='Medium')
        for k in range(10):
            ph = (t * 1.5 + k / 10) % 1
            rbc(c, 900 + ph * 0 - 200 * ph + 0, 430 + 300 * ph - 150, 10, m2 * (1 - ph) * .9)

def s_iron(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('And it ', INK), ('keeps the iron', FE)],
                 [('New red cells need about ', INK), ('25 mg', YE), (' of iron a day', INK)],
                 [('Food usually adds only ', INK), ('1 to 2 mg', PK)],
                 [('Most of the rest is ', INK), ('recycled', GR), (' from old blood', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    base = 780; sc = 16
    # left: iron atoms dropping out of old cells into a bowl
    for k in range(6):
        ph = (t * .7 + k / 6) % 1
        c.circ(420 + 60 * math.sin(k * 2.3), 340 + 360 * ph, 14, FE, a0 * (1 - ph * .4))
    c.rr(300, base - 40, 540, base, 20, CARD, a0, outline=FE, ow=3)
    c.text(420, base + 40, 'saved iron', 28, FE, a0, w='Bold')
    if m1 > .01:
        h = 25 * sc * fd(T(1), 0, .8)
        c.rr(800, base - h, 960, base, 12, YE, m1)
        c.text(880, base - h - 40, '25 mg', 40, YE, m1, w='Bold')
        c.text(880, base + 40, 'needed each day', 26, INK, m1, w='Medium')
    if m2 > .01:
        h = 2 * sc * fd(T(2), 0, .6)
        c.rr(1080, base - h, 1240, base, 8, PK, m2)
        c.text(1160, base - h - 40, '1-2 mg', 40, PK, m2, w='Bold')
        c.text(1160, base + 40, 'absorbed from food', 26, INK, m2, w='Medium')
    if m3 > .01:
        h = 23 * sc * fd(T(3), 0, .8)
        c.rr(1360, base - h, 1520, base, 12, GR, m3)
        c.text(1440, base - h - 40, 'the rest', 40, GR, m3, w='Bold')
        c.text(1440, base + 40, 'recycled', 26, INK, m3, w='Medium')
        c.text(1160, 300, 'Typical adult figures; diets vary', 24, DIM, m3, w='Medium')

def s_pee(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The yellow ', INK), ('bilirubin', YB), (' takes a trip too', INK)],
                 [('Via the liver, it reaches your ', INK), ('gut', INK), ('. Bacteria change it', GR)],
                 [('One product is the ', INK), ('yellow of urine', YB)],
                 [('The bacterial enzyme was found in ', INK), ('2024', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    stops = ((330, 'bruise', YB), (760, 'liver', (190, 90, 80)), (1190, 'gut', (220, 150, 140)), (1600, 'urine', YB))
    for k, (x, lab, col) in enumerate(stops):
        ak = a0 if k == 0 else (m1 if k < 3 else m2)
        if ak < .01: continue
        c.circ(x, 500, 120, CARD, ak, outline=col, ow=4)
        if k == 0: bruise(c, x, 500, 70, 2.6, ak, CARD, t)
        elif k == 1: poly(c, blob(x, 500, 70, 0, 2, wob=.08, sx=1.3, sy=.6), col, ak, CARD)
        elif k == 2:
            pts = [(x - 70 + 140 * (i / 40), 500 + 40 * math.sin(i * .6)) for i in range(41)]
            c.line(pts, col, 16, ak, CARD)
            for j in range(5):
                bx = x - 60 + j * 30 + 8 * math.sin(t * 3 + j); by = 460 + 70 * ((j * 37) % 3) / 2
                c.rr(bx - 12, by - 6, bx + 12, by + 6, 6, GR, ak, bg=CARD)
        else:
            c.d.polygon([((x) * c.k, 430 * c.k), ((x + 45) * c.k, 520 * c.k), ((x - 45) * c.k, 520 * c.k)], fill=mix(YB, ak, CARD))
            c.circ(x, 525, 46, YB, ak, bg=CARD)
        c.text(x, 670, lab, 32, col if k else YB, ak, w='Bold')
        if k: c.arrow(stops[k - 1][0] + 130, 500, x - 130, 500, DIM, 5, ak, 16)
    if m3 > .01:
        pill(c, 1190, 780, 'bilirubin reductase, found 2024', YE, m3, 28)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'A bruise is', 'blood trapped', 'under the skin', RD),
            (2, 'Green, then yellow:', 'clean-up cells', 'taking it apart', GN),
            (3, 'Every second,', 'old blood is recycled.', 'The iron is kept', FE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 260 + dy, x + 270, 760 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.rr(x - 150, 340 + dy, x + 150, 500 + dy, 30, SKIN, a, bg=CARD)
            bruise(c, x, 420 + dy, 60, .2, a, SKIN, t)
        elif ln == 2:
            ring(c, x - 70, 420 + dy, 40, GN, a, open_=.9, fe=0, bg=CARD)
            ring(c, x + 90, 420 + dy, 40, YB, a, open_=.9, fe=0, bg=CARD)
        else:
            rbc(c, x - 80, 420 + dy, 44, a, bg=CARD)
            c.arrow(x - 20, 420 + dy, x + 40, 420 + dy, DIM, 5, a, 14)
            c.circ(x + 90, 420 + dy, 30, FE, a, bg=CARD); c.text(x + 90, 420 + dy, 'Fe', 26, DARKT, a, w='Bold', bg=FE)
        c.text(x, 600 + dy, l1, 38, col, a, w='Bold', bg=CARD)
        c.text(x, 652 + dy, l2, 34, INK, a, w='Medium', bg=CARD)
        c.text(x, 700 + dy, l3, 34, INK, a, w='Medium', bg=CARD)
    m4 = hl(4) * (1 - hl(5))
    c.text(960, 840, 'Lasts over 2 weeks, or no reason? Show a doctor.', 34, INK, m4, w='Medium')
    c.text(960, 840, 'Short Story Long Thinking', 52, CY, hl(5), w='Bold')

def thumb_art(c):
    c.rr(1170, 300, 1850, 780, 60, SKIN, 1)
    bruise(c, 1510, 540, 210, 1.7, 1, SKIN, 0)

SCENES = [
 ('THE BUMP', ["You bump your leg on the coffee table.",
               "A day later, there's a purple patch.",
               "A week later, it's green. Then yellow.",
               "Your skin isn't going bad. Your body is taking apart old blood, one colour at a time."], s_hook),
 ('UNDER THE SKIN', ["A bruise starts when a knock breaks tiny blood vessels, called capillaries.",
                     "Your skin doesn't tear, so the blood leaks out underneath, and stays trapped there.",
                     "Seen through the skin, that pool of blood looks red, blue or purple.",
                     "On darker skin, a bruise can look dark brown or black."], s_leak),
 ('THE CLEAN-UP', ["Your body doesn't leave that blood lying around.",
                   "It sends clean-up cells called macrophages. The name means big eaters.",
                   "They swallow the broken red blood cells, like a vacuum cleaner on a spill."], s_eaters),
 ('THE GREEN', ["Inside them, the red pigment in blood, hemoglobin, gets taken apart.",
                "An enzyme cuts open the ring that holds its iron, and the iron comes out.",
                "What's left is a green pigment called biliverdin. That's the green in your bruise."], s_green),
 ('THE YELLOW', ["Then a second enzyme turns the green biliverdin into bilirubin.",
                 "Bilirubin is yellow. So the yellow is just the next step of the same job.",
                 "And some leftover iron can be stored nearby, as a brown pigment."], s_yellow),
 ('QUICK QUESTION', ["So can you tell how old a bruise is from its colour, like reading a clock?",
                     "Pause and guess.",
                     "Not reliably. In studies, doctors judged a bruise's age to within a day less than forty percent of the time.",
                     "Colours start at the edges and overlap, and not every bruise turns yellow at all."], s_clock),
 ('EVERY SECOND', ["Here's the bigger surprise. Your body does this all day, not just in bruises.",
                   "A red blood cell lasts about a hundred and twenty days.",
                   "Every second, your body clears two to three million worn-out ones, mostly in the spleen and liver."], s_body),
 ('THE IRON', ["And it keeps the iron.",
               "To make new red blood cells, you need about twenty five milligrams of iron a day.",
               "Food usually adds only one or two.",
               "Most of the rest is recycled from old blood."], s_iron),
 ('THE TRIP', ["The yellow bilirubin goes on a trip too.",
               "Through your liver, it reaches your gut, where bacteria change it.",
               "One of the molecules they make is what gives urine its yellow colour.",
               "Scientists only found the bacterial enzyme behind that step in 2024."], s_pee),
 ('RECAP', ["Three things to remember.",
            "One: a bruise is blood trapped under your skin.",
            "Two: green, then yellow, is that blood being taken apart by clean-up cells.",
            "Three: your body recycles old blood every second, and keeps the iron. A bruise just lets you watch.",
            "Most bruises fade within about two weeks. One that lasts longer, or appears for no reason, is worth showing a doctor.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: purple, then green and yellow (s_hook lines 1-2); line 1: old blood (s_hook line 3)."""
    if T(1) < 0: s_hook(c, lambda i: (T(0) + 4 if i == 0 else (T(0) + 1.5 if i == 1 else (T(0) - .8 if i == 2 else -99))), t)
    else: s_hook(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 6 if i == 1 else (T(1) + 4 if i == 2 else (T(1) if i == 3 else -99)))), t)

def short_clean(c, T, t):
    """Line 0: blood trapped (s_leak 0-1); line 1: macrophages swallow it (s_eaters 1-2)."""
    if T(1) < 0: s_leak(c, lambda i: (T(0) + 1.0 if i == 0 else (T(0) - 1.6 if i == 1 else -99)), t)
    else: s_eaters(c, lambda i: (T(1) + 4 if i == 0 else (T(1) + 1.5 if i == 1 else (T(1) - 1.2 if i == 2 else -99))), t)

def short_pig(c, T, t):
    """Line 0: ring cut, iron out, green (s_green 1-2); line 1: yellow (s_yellow 0-1)."""
    if T(1) < 0: s_green(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 3.2 if i == 2 else -99))), t)
    else: s_yellow(c, lambda i: (T(1) if i == 0 else (T(1) - 2.2 if i == 1 else -99)), t)

def short_body(c, T, t):
    """Line 0: millions every second (s_body 2); line 1: keeps the iron (s_iron 3)."""
    if T(1) < 0: s_body(c, lambda i: (T(0) + 5 if i == 0 else (T(0) + 2 if i == 1 else (T(0) if i == 2 else -99))), t)
    else: s_iron(c, lambda i: (T(1) + 6 if i == 0 else (T(1) + 4 if i == 1 else (T(1) + 2 if i == 2 else (T(1) if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('THE BUMP', ["Why does a bruise go purple, then green, then yellow?",
               "Your skin isn't going bad. Your body is taking apart old blood."], short_hook),
 ('THE CLEAN-UP', ["A knock breaks tiny blood vessels, and blood gets trapped under your skin.",
                   "Then clean-up cells called macrophages arrive, and swallow the broken red blood cells."], short_clean),
 ('THE COLOURS', ["They cut open the red pigment and pull out its iron. What's left is green, biliverdin.",
                  "Then a second step turns it into bilirubin, which is yellow. Same job, next step."], short_pig),
 ('EVERY SECOND', ["Your body does this to millions of old blood cells every second.",
                   "And it keeps most of the iron, to help build new ones."], short_body),
 ('SO', ["Green and yellow are old blood, being recycled.",
         "A bruise just lets you watch."], card('Green, then yellow:', 'old blood, being recycled.', size=76)),
]
SHORT_HITS = [(4, 0, 0.0)]
