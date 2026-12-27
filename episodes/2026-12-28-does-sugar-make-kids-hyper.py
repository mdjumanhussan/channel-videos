"""Episode: does sugar make kids hyper? (the sugar-hyperactivity myth, blind tests and parents' expectations).
Sources: Wolraich, Wilson and White 1995, JAMA 274(20):1617-21, 'The effect of sugar on behavior or cognition in children:
a meta-analysis' (PubMed 7474248: 16 reports, 23 within-subject studies; sugar vs an artificial-sweetener placebo with
subjects, parents and staff blinded; sugar does not affect the behaviour or cognitive performance of children; a small
effect, or effects on subsets of children, cannot be ruled out; parents' belief may come from expectancy and common
association). Wolraich et al. 1994, NEJM 330(5):301-7 (PubMed 8277950: 25 preschool children aged 3-5 and 23 school-age
children aged 6-10 described by parents as sensitive to sugar; three diets, three weeks each, double-blind: high sucrose,
aspartame, saccharin placebo; weekly behaviour and cognitive measures; school-age: none of 39 measures differed; preschool:
4 of 31, no consistent pattern). Hoover and Milich 1994, Journal of Abnormal Child Psychology 22(4):501-15 (PubMed 7963081;
UKnowledge abstract: 35 mother-son pairs, boys 5-7 whose mothers reported them sugar-sensitive; all children got aspartame;
half the mothers were told their son had a large dose of sugar; those mothers rated their sons significantly more
hyperactive, exercised more control, stayed physically closer and showed trends toward criticising, looking at and talking
to them more). Live Science 'Does Sugar Make Kids Hyper?' (Wolraich: parties and Halloween are where sugar is common and
children are excited; 'the placebo effect can be very powerful').
The behaviour bars and the hyper-rating meter are labelled Illustrative: no study numbers are drawn as data."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Does Sugar Make Kids Hyper?"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Does sugar make kids hyper?"             # 27 chars
HITS = [(0, 0, 0.0), (5, 4, 0.0), (8, 2, 0.0)]          # 'sugar doesn't'; 'the ones who thought it was sugar'; 'the party does'
THUMB = ["SUGAR ISN'T WHAT", 'MAKES KIDS HYPER']
THUMB_COLS = [INK, PK]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.5, (5, 3): 1.6, (5, 4): 0.3, (8, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.2, (2, 1): 0.9}
CAPTION_FIXES = {}

# Colour code: sugar = PK; sugar-free / same drink = CY; excitement / party = YE; "no difference" / verdict = GR.
SKIN = (240, 196, 160); SHIRT = (90, 140, 230); MUM = (200, 120, 200); CUPC = (220, 228, 248)
QUIZ_BG = (30, 44, 74); ROOM = (24, 30, 62)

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

def illus(c, x, y, a, bg=BG):
    c.text(x, y, 'Illustrative', 24, DIM, a, w='Medium', bg=bg)

# ---------- shapes ----------
def kid(c, x, y, s=1.0, a=1.0, bounce=0.0, t=0.0, shirt=SHIRT, bg=BG, arms=0.0):
    """Simple child figure standing on (x, y). bounce 0..1 makes it jump; arms 0..1 raises the arms."""
    if a <= .01: return
    hop = abs(math.sin(t * 6 + x * .01)) * 40 * s * bounce
    yy = y - hop
    c.line([(x - 14 * s, yy), (x - 8 * s, yy - 60 * s)], shirt, 12 * s, a, bg)
    c.line([(x + 14 * s, yy), (x + 8 * s, yy - 60 * s)], shirt, 12 * s, a, bg)
    c.rr(x - 30 * s, yy - 130 * s, x + 30 * s, yy - 55 * s, 18 * s, shirt, a, bg=bg)
    up = arms * (.6 + .4 * math.sin(t * 8 + x))
    for sd in (-1, 1):
        c.line([(x + sd * 26 * s, yy - 118 * s), (x + sd * 54 * s, yy - 118 * s - (-30 + 90 * up) * s)], SKIN, 10 * s, a, bg)
    c.circ(x, yy - 160 * s, 30 * s, SKIN, a, bg=bg)
    c.circ(x - 10 * s, yy - 164 * s, 4 * s, BG, a, bg=SKIN); c.circ(x + 10 * s, yy - 164 * s, 4 * s, BG, a, bg=SKIN)

def adult(c, x, y, s=1.0, a=1.0, col=MUM, bg=BG):
    if a <= .01: return
    c.line([(x - 18 * s, y), (x - 10 * s, y - 90 * s)], col, 14 * s, a, bg)
    c.line([(x + 18 * s, y), (x + 10 * s, y - 90 * s)], col, 14 * s, a, bg)
    c.rr(x - 38 * s, y - 200 * s, x + 38 * s, y - 80 * s, 22 * s, col, a, bg=bg)
    c.circ(x, y - 240 * s, 38 * s, SKIN, a, bg=bg)
    c.circ(x - 12 * s, y - 244 * s, 5 * s, BG, a, bg=SKIN); c.circ(x + 12 * s, y - 244 * s, 5 * s, BG, a, bg=SKIN)

def cup(c, x, y, s=1.0, a=1.0, col=CUPC, label=None, lcol=INK, bg=BG, fill=None):
    """Plastic cup standing on (x, y)."""
    if a <= .01: return
    poly(c, [(x - 50 * s, y - 150 * s), (x + 50 * s, y - 150 * s), (x + 36 * s, y), (x - 36 * s, y)], col, a, bg)
    if fill:
        poly(c, [(x - 45 * s, y - 120 * s), (x + 45 * s, y - 120 * s), (x + 36 * s, y - 4 * s), (x - 36 * s, y - 4 * s)], fill, a, col)
    if label: c.text(x, y - 70 * s, label, int(44 * s), lcol, a, w='Bold', bg=fill or col)

def cube(c, x, y, s=1.0, a=1.0, col=INK, bg=BG):
    """Sugar cube (simple isometric box) centred at (x, y)."""
    if a <= .01: return
    h = 60 * s
    poly(c, [(x - h, y - h * .4), (x, y - h * .9), (x + h, y - h * .4), (x, y + h * .1)], col, a, bg)
    poly(c, [(x - h, y - h * .4), (x, y + h * .1), (x, y + h), (x - h, y + h * .5)], mix(col, .8, (120, 120, 150)), a, bg)
    poly(c, [(x + h, y - h * .4), (x, y + h * .1), (x, y + h), (x + h, y + h * .5)], mix(col, .62, (90, 90, 120)), a, bg)

def balloon(c, x, y, col, a=1.0, t=0.0, bg=BG):
    if a <= .01: return
    yy = y + 10 * math.sin(t * 1.5 + x)
    c.line([(x, yy + 50), (x + 8, yy + 170)], DIM, 2, a, bg)
    c.circ(x, yy, 46, col, a, bg=bg)

def cake(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    c.rr(x - 110, y - 90, x + 110, y, 14, (210, 150, 110), a, bg=bg)
    c.rr(x - 110, y - 100, x + 110, y - 70, 12, (250, 230, 240), a, bg=bg)
    for k in range(3):
        cx = x - 50 + k * 50
        c.rr(cx - 5, y - 150, cx + 5, y - 100, 3, CY, a, bg=bg)
        c.circ(cx, y - 160, 9, YE, a, bg=bg)

def note(c, x, y, a, col=YE, bg=BG):
    if a <= .01: return
    c.circ(x, y, 14, col, a, bg=bg); c.line([(x + 12, y), (x + 12, y - 56)], col, 5, a, bg)
    c.line([(x + 12, y - 56), (x + 36, y - 44)], col, 5, a, bg)

def eye(c, x, y, r, a=1.0, blind=0.0, col=INK, bg=BG):
    if a <= .01: return
    c.d.ellipse(((x - r) * c.k, (y - r * .55) * c.k, (x + r) * c.k, (y + r * .55) * c.k), outline=mix(col, a, bg), width=int(5 * c.k))
    c.circ(x, y, r * .3, col, a * (1 - blind), bg=bg)
    if blind > .01:
        c.rr(x - r * 1.2, y - r * .32, x + r * 1.2, y + r * .32, 10, (60, 66, 100), blind * a, bg=bg)

def meter(c, x, y, w, v, col, a, label, bg=BG):
    """Horizontal rating bar (0..1)."""
    if a <= .01: return
    c.rr(x, y - 22, x + w, y + 22, 22, (44, 52, 100), a, bg=bg)
    if v > .02: c.rr(x, y - 22, x + w * v, y + 22, 22, col, a, bg=bg)
    c.text(x - 20, y, label, 30, col, a, 'rm', w='Bold', bg=bg)

def paper(c, x, y, a, col=INK, mark=None, mcol=GR, bg=BG, s=1.0):
    if a <= .01: return
    c.rr(x - 34 * s, y - 44 * s, x + 34 * s, y + 44 * s, 6, CARD, a, outline=col, ow=2, bg=bg)
    for k in range(3):
        c.line([(x - 20 * s, y - 24 * s + k * 16 * s), (x + 20 * s, y - 24 * s + k * 16 * s)], DIM, 3, a, CARD)
    if mark: c.text(x, y + 22 * s, mark, int(30 * s), mcol, a, w='Bold', bg=CARD)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Sugar ', PK), ("doesn't", INK), (' make kids hyper', INK)],
                 [('Not at parties. Not after a ', INK), ('bag of sweets', PK)],
                 [('Scientists have tested it ', INK), ('again and again', GR)],
                 [('So why does every parent ', INK), ('swear it does', YE), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ak = a0 * (1 - m2)
    if ak > .01:
        cube(c, 620, 560, 2.0, ak, bg=BG)
        c.arrow(800, 560, 1000, 560, DIM, 6, ak, 20)
        kid(c, 1200, 760, 1.6, ak, 0.0, t)
        c.text(1200, 820, 'still calm', 34, GR, ak * fd(T(0), .8, .4), w='Bold')
        c.cross(900, 470, 60, PK, ak * fd(T(0), .5, .4))
        if m1 > .01:
            for k, (bx, col) in enumerate(((1450, PK), (1560, YE), (1660, CY))):
                balloon(c, bx, 420, col, ak * m1, t)
    if m2 > .01:
        a2 = m2 * (1 - m3 * .6)
        for k in range(12):
            x = 420 + (k % 6) * 130; y = 470 + (k // 6) * 230
            paper(c, x, y, a2 * fd(T(2), k * .08, .3), mark='=', mcol=GR)
        c.text(745, 820, 'blind tests', 34, GR, a2, w='Bold')
    if m3 > .01:
        adult(c, 1380, 800, 1.4, m3)
        c.rr(1460, 300, 1800, 440, 30, CARD, m3, outline=YE, ow=4)
        c.text(1630, 350, '"It\'s the', 36, YE, m3, w='Bold', bg=CARD)
        c.text(1630, 398, 'sugar!"', 36, YE, m3, w='Bold', bg=CARD)
        c.text(1180, 600, '?', 160, YE, m3 * (.7 + .3 * math.sin(t * 4)), w='Bold')

def s_party(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Picture a ', INK), ('birthday party', YE)],
                 [('Twenty minutes later: kids ', INK), ('running laps', YE)],
                 [('Looks obvious: ', INK), ('sugar in', PK), (', chaos out', INK)],
                 [('But a party has far more in it than ', INK), ('sugar', PK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    c.rr(180, 260, 1740, 860, 30, ROOM, a0)
    for k, (bx, col) in enumerate(((300, PK), (400, YE), (1520, CY), (1620, GR))):
        balloon(c, bx, 360, col, a0, t, ROOM)
    cake(c, 960, 520, a0, ROOM)
    c.rr(800, 520, 1120, 545, 8, (120, 90, 70), a0, bg=ROOM)
    for k in range(5):
        ang = t * 1.6 * m1 + k * 2 * math.pi / 5
        x = 960 + 520 * math.cos(ang); y = 790 + 40 * math.sin(ang)
        kid(c, x, y, .85, a0, m1, t, shirt=(SHIRT, PK, GR, YE, CY)[k], bg=ROOM, arms=m1)
    if m2 > .01:
        a2 = m2 * (1 - m3)
        c.rr(640, 600, 1280, 700, 24, CARD, a2, outline=PK, ow=3, bg=ROOM)
        cube(c, 720, 650, .55, a2, bg=CARD)
        c.arrow(790, 650, 990, 650, PK, 6, a2, 18, )
        c.text(1130, 650, 'CHAOS', 48, YE, a2, w='Bold', bg=CARD)
    if m3 > .01:
        for k, (lab, x, y) in enumerate((('friends', 520, 590), ('games', 760, 600), ('music', 1160, 600), ('a special day', 1400, 590))):
            pill(c, x, y, lab, YE, m3 * fd(T(3), .3 + k * .25, .3), 30, bg=ROOM)
        note(c, 1300, 420, m3, YE, ROOM); note(c, 1380, 380, m3, YE, ROOM)

def s_test(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A fair test needs a ', INK), ('secret', YE)],
                 [('Real sugar, or a ', INK), ('sugar-free sweetener', CY), (' that tastes the same', INK)],
                 [('Nobody knows which is which', INK)],
                 [('This is a ', INK), ('double-blind', GR), (' test', INK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    lx, rx, cy = 700, 1220, 700
    cover = clamp(m2 * 1.2)
    for j, (x, lab, col) in enumerate(((lx, 'SUGAR', PK), (rx, 'SWEETENER', CY))):
        reveal = m1 * (1 - cover)
        cup(c, x, cy, 1.5, a0, fill=mix(col, reveal, CUPC) if reveal > .01 else None)
        c.text(x, cy + 50, lab, 32, col, a0 * reveal, w='Bold')
        if cover > .01:
            c.rr(x - 90, cy - 260, x + 90, cy + 10, 20, CARD, cover * a0, outline=DIM, ow=3)
            c.text(x, cy - 125, ('A', 'B')[j], 90, INK, cover * a0, w='Bold', bg=CARD)
    if m1 < .01:
        c.text(960, cy - 120, '?', 140, YE, a0 * (.6 + .4 * math.sin(t * 4)), w='Bold')
    if m2 > .01:
        for k, (lab, x) in enumerate((('kids', 330), ('parents', 960), ('researchers', 1590))):
            ea = m2 * fd(T(2), .3 + k * .35, .3)
            eye(c, x, 330, 54, ea, blind=ea)
            c.text(x, 400, lab, 30, INK, ea, w='Bold')
    if m3 > .01:
        pill(c, 960, 830, 'neither side knows: no expectations leak in', GR, m3, 28)

def s_results(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('1994: ', DIM), ('48 children', INK), (' said to be ', INK), ('sensitive to sugar', PK)],
                 [('Three diets, ', INK), ('three weeks each', YE), ('. One high in sugar', PK)],
                 [('Behaviour and thinking measured ', INK), ('every week', CY)],
                 [('No consistent difference', GR), (' between the diets', INK)]], size=56)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        for k in range(48):
            x = 330 + (k % 16) * 84; y = 470 + (k // 16) * 160
            kid(c, x, y + 80, .5, a0 * fd(T(0), k * .02, .3), 0, t, shirt=(SHIRT, GR, YE)[k % 3])
    if m1 > .01:
        labs = (('high sugar', PK), ('sweetener A', CY), ('sweetener B', CY))
        for j, (lab, col) in enumerate(labs):
            x = 480 + j * 480
            c.rr(x - 190, 300, x + 190, 380, 20, CARD, m1, outline=col, ow=3)
            c.text(x, 340, lab, 34, col, m1, w='Bold', bg=CARD)
            for w in range(3):
                c.rr(x - 150 + w * 105, 400, x - 60 + w * 105, 450, 10, mix(col, .5, CARD), m1 * fd(T(1), .4 + j * .3 + w * .1, .3), bg=BG)
            c.text(x, 475, '3 weeks', 26, DIM, m1, w='Medium')
            if m2 > .01:
                hgt = 230 * fd(T(2), .3, 1.0) * (1 if m3 < .01 else 1)
                c.rr(x - 70, 830 - hgt, x + 70, 830, 12, (mix(col, .75, BG) if m3 < .01 else mix(GR, .8, BG)), m2)
        if m2 > .01:
            c.line([(260, 832), (1660, 832)], DIM, 3, m2)
            illus(c, 1740, 820, m2)
            c.text(220, 700, 'behaviour', 26, DIM, m2, 'rm', w='Medium')
        if m3 > .01:
            c.line([(330, 600), (1590, 600)], GR, 5, m3)
            c.text(1720, 600, 'about the same', 30, GR, m3, w='Bold')

def s_review(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('One study can be wrong. 1995: a review of ', INK), ('23 blind experiments', CY)],
                 [('Conclusion: sugar does ', INK), ('not', GR), (' affect behaviour or thinking', INK)],
                 [('Not ruled out: a ', INK), ('tiny', YE), (' effect, or a ', INK), ('few', YE), (' children', INK)]], size=56)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    for k in range(23):
        x = 360 + (k % 8) * 170; y = 340 + (k // 8) * 140
        pa = a0 * fd(T(0), .8 + k * .07, .25)
        paper(c, x, y, pa, mark='=' if m1 > .01 else None, mcol=GR, s=1.1)
    c.text(960, 768, '16 reports, 23 studies, sugar vs a sweetener, all blind', 30, DIM, a0, w='Medium')
    if m1 > .01:
        pill(c, 960, 714, 'no effect found', GR, m1 * (1 - m2 * .5), 32)
    if m2 > .01:
        c.rr(520, 808, 1400, 868, 24, CARD, m2, outline=YE, ow=3)
        c.text(960, 838, 'the authors said a small effect cannot be ruled out', 28, YE, m2, w='Bold', bg=CARD)

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('So where does the ', INK), ('hyper', YE), (' come from? Another 1994 study', INK)],
                 [('35 boys, aged 5 to 7. All got the ', INK), ('same sugar-free drink', CY)],
                 [('Half their mothers were told: ', INK), ('"lots of sugar"', PK)],
                 [('Which mothers saw a more hyper son? ', INK), ('Pause and guess', YE)],
                 [('The ones told ', INK), ('"sugar"', PK), ('. Same drink, different eyes', INK)]], size=52, bg=QUIZ_BG)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    lx, rx = 600, 1320
    for j, x in enumerate((lx, rx)):
        aa = a0 * (m1 if m1 > .01 else .0)
        if aa < .01: continue
        for k in range(3):
            kid(c, x - 120 + k * 110, 720, .6, aa, 0, t, shirt=(SHIRT, GR, YE)[k], bg=QUIZ_BG)
        cup(c, x + 230, 720, .7, aa, fill=CY, bg=QUIZ_BG)
    if m1 > .01:
        c.text(960, 790, 'every boy: sweetener only (aspartame)', 30, CY, m1 * (1 - m4 * .6), w='Bold', bg=QUIZ_BG)
    if m2 > .01:
        for j, (x, lab, col) in enumerate(((lx, '"He had lots of sugar"', PK), (rx, '"He had none"', GR))):
            adult(c, x - 300, 720, .8, m2, bg=QUIZ_BG)
            c.rr(x - 290, 300, x + 230, 380, 24, CARD, m2, outline=col, ow=3, bg=QUIZ_BG)
            c.text(x - 30, 340, lab, 32, col, m2, w='Bold', bg=CARD)
    if m3 > .01 and m4 < .01:
        r = 3.6 - T(3)
        c.circ(930, 340, 56, None, m3, outline=YE, ow=8, bg=QUIZ_BG)
        if r > 0: c.text(930, 340, str(min(3, int(r) + 1)), 60, YE, m3, w='Bold', bg=QUIZ_BG)
    if m4 > .01:
        g = fd(T(4), .2, 1.0)
        meter(c, lx - 200, 430, 420, .85 * g, PK, m4, 'hyper', bg=QUIZ_BG)
        meter(c, rx - 200, 430, 420, .35 * g, GR, m4, 'hyper', bg=QUIZ_BG)
        illus(c, 960, 860, m4, QUIZ_BG)
        c.text(lx + 10, 474, 'rated MORE hyperactive', 26, PK, m4, w='Bold', bg=QUIZ_BG)

def s_mums(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Those mothers also ', INK), ('acted', YE), (' differently', INK)],
                 [('Closer, more ', INK), ('control', PK), (', more ', INK), ('criticism', PK)],
                 [('Expecting chaos changed what they ', INK), ('saw', YE), (', and what they ', INK), ('did', YE)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    kx, ky = 1100, 780
    gap = 420 - 300 * fd(T(1), .2, 1.2) if m1 > .01 else 420
    kid(c, kx, ky, 1.3, a0, 0, t)
    adult(c, kx - gap, ky, 1.1, a0)
    c.text(kx, ky + 50, 'same sugar-free drink', 30, CY, a0, w='Bold')
    if m1 > .01:
        c.arrow(kx - 420, 460, kx - gap + 40, 460, YE, 5, m1 * (1 - m2), 16)
        c.text(kx - 430, 460, 'moves closer', 30, YE, m1 * (1 - m2), 'rm', w='Bold')
        for k, (lab, y) in enumerate((('"Stop that."', 370), ('"Sit down."', 450))):
            ba = m1 * fd(T(1), .8 + k * .5, .3)
            c.rr(kx + 160, y - 34, kx + 460, y + 34, 26, CARD, ba, outline=PK, ow=3)
            c.text(kx + 310, y, lab, 32, PK, ba, w='Bold', bg=CARD)
    if m2 > .01:
        ex, ey = 520, 420
        eye(c, ex, ey, 90, m2, col=YE)
        c.circ(ex, ey, 28, PK, m2)
        c.text(ex, ey + 110, 'expectation', 34, YE, m2, w='Bold')
        c.arrow(ex + 120, ey, kx - 160, ey + 60, YE, 5, m2, 18)

def s_real(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Back at the ', INK), ('party', YE)],
                 [('Friends, games, noise, a late night, a ', INK), ('big day', YE)],
                 [('The energy comes from the ', INK), ('excitement', YE), (', not the sugar', INK)],
                 [('Sugar is always there, so it ', INK), ('takes the blame', PK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    cx, cy = 900, 560
    c.circ(cx, cy, 170, mix(YE, .18 + .1 * m2, BG), a0)
    kid(c, cx, cy + 150, 1.4, a0, .5 + .5 * m2, t, arms=1.0, bg=mix(YE, .18, BG))
    items = (('friends', -1.9), ('games', -1.2), ('noise', -.45), ('late night', .3), ('big day', 1.05))
    for k, (lab, ang) in enumerate(items):
        ia = a0 * (m1 * fd(T(1), .2 + k * .3, .3) if m1 > .01 else 0)
        x = cx + 420 * math.sin(ang); y = cy - 300 * math.cos(ang) + 40
        pill(c, x, y, lab, YE, ia, 32)
        if m2 > .01: c.arrow(x + (cx - x) * .25, y + (cy - y) * .25, x + (cx - x) * .62, y + (cy - y) * .62, YE, 5, m2 * ia, 16)
    if m2 > .01:
        pill(c, cx, 830, 'excitement', YE, m2, 36)
    sx, sy = 1560, 600
    cube(c, sx, sy, 1.0, a0 * (.4 + .6 * m3))
    if m3 > .01:
        c.arrow(sx - 10, 380, sx - 10, sy - 90, PK, 6, m3, 20)
        c.text(sx, 340, 'blamed', 40, PK, m3, w='Bold')
        c.text(sx, sy + 120, 'just there every time', 28, DIM, m3, w='Medium')

def s_answer(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So, does sugar make kids ', INK), ('hyper', YE), ('?', INK)],
                 [('In blind tests: ', INK), ('no', GR)],
                 [('The ', INK), ('party', YE), (' does. Our ', INK), ('expectations', YE), (' do the rest', INK)],
                 [("That doesn't make sweets healthy. It's just not the ", INK), ('cause', PK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    for j, (x0, col) in enumerate(((140, GR), (990, YE))):
        m = (m1, m2)[j]
        aa = a0 * (.35 + .65 * m)
        c.rr(x0, 270, x0 + 790, 860, 36, CARD, aa, outline=col if m > .01 else (44, 52, 100), ow=4)
        if j == 0:
            cube(c, x0 + 270, 560, 1.4, aa, bg=CARD)
            kid(c, x0 + 560, 700, 1.2, aa, 0, t, bg=CARD)
            c.text(x0 + 395, 800, 'sugar: no effect found', 38, GR, aa, w='Bold', bg=CARD)
            if m > .01: c.check(x0 + 700, 340, 50, GR, m, fd(T(1), .3, .5))
        else:
            for k, (bx, bc) in enumerate(((x0 + 120, PK), (x0 + 220, CY))):
                balloon(c, bx, 400, bc, aa, t, CARD)
            kid(c, x0 + 420, 700, 1.2, aa, m, t, arms=m, bg=CARD)
            eye(c, x0 + 640, 470, 60, aa, col=YE, bg=CARD)
            c.text(x0 + 395, 800, 'excitement + expectations', 36, YE, aa, w='Bold', bg=CARD)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Blind tests: sugar changes nothing', "kids' behaviour and thinking stay the same", GR),
            (2, 'Expect sugar, see hyper', 'parents saw it even when there was none', PK),
            (3, 'The party is the real fuel', 'friends, games and a big day', YE))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: cube(c, 470 + dx, y + 72, .55, a, bg=CARD)
        elif ln == 2: eye(c, 470 + dx, y + 72, 46, a, col=PK, bg=CARD)
        else: note(c, 462 + dx, y + 96, a, YE, CARD)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    cube(c, 1480, 420, 2.6)
    c.cross(1480, 420, 230, PK, 1)
    kid(c, 1480, 900, 1.5, 1, 0, 0)

SCENES = [
 ('THE CLAIM', ["Sugar doesn't make kids hyper.",
                "Not at birthday parties. Not after a bag of sweets.",
                "Scientists have tested it again and again.",
                "So why does every parent swear it does?"], s_hook),
 ('THE PARTY', ["Picture a birthday party. Cake, sweets, fizzy drink.",
                "Twenty minutes later, the kids are running laps around the room.",
                "The cause looks obvious. Sugar in, chaos out.",
                "But a party has a lot more in it than sugar."], s_party),
 ('A FAIR TEST', ["To test sugar fairly, you need a secret.",
                  "Some children get real sugar. Others get a sugar-free sweetener that tastes the same.",
                  "Nobody knows which is which. Not the kids, not the parents, not the researchers.",
                  "That's called a double-blind test."], s_test),
 ('THE RESULT', ["In 1994, researchers did this with 48 children whose parents said they were sensitive to sugar.",
                 "Each family followed three diets, three weeks each. One was high in sugar.",
                 "Behaviour and thinking were measured every week.",
                 "There was no consistent difference between the diets."], s_results),
 ('ALL THE STUDIES', ["One study can be wrong. So in 1995, a review pooled 23 blind experiments.",
                      "Its conclusion: sugar does not affect children's behaviour or thinking.",
                      "The authors couldn't rule out a tiny effect, or an effect in a few children."], s_review),
 ('QUICK QUESTION', ["So where does the hyper come from? Another 1994 study gives a clue.",
                     "35 boys, aged five to seven, all got the same sugar-free drink.",
                     "But half their mothers were told it was full of sugar.",
                     "Which mothers saw a more hyper son? Pause and guess.",
                     "The ones told it was sugar. Same drink. Different eyes."], s_quiz),
 ('EXPECTATIONS', ["Those mothers also acted differently.",
                   "They stayed closer, kept more control, and criticised their sons more.",
                   "Expecting chaos changed what they saw, and what they did."], s_mums),
 ('THE REAL FUEL', ["Back at the party.",
                    "Friends, games, noise, a late night, a big day.",
                    "One of the lead researchers says the energy comes from the excitement, not the sugar.",
                    "Sugar is just there every time, so it takes the blame."], s_real),
 ('THE ANSWER', ["So, does sugar make kids hyper?",
                 "In blind tests, no.",
                 "The party does. And our expectations do the rest.",
                 "That doesn't make sweets healthy. Sugar just isn't the cause of the chaos."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: in fair, blind tests, sugar doesn't change how children behave or think.",
            "Two: parents who think their child had sugar see a more hyper child, even when there was none.",
            "Three: the excitement of the party is the real fuel.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: parent's belief (s_party 0-2 look); line 1: it was tested (s_test 1-3)."""
    if T(1) < -.1:
        s_party(c, lambda i: (T(0) + 4 if i == 0 else (T(0) if i == 1 else (T(0) - 2.5 if i == 2 else -99))), t)
    else:
        s_test(c, lambda i: (T(1) + 3 if i == 0 else (T(1) if i == 1 else (T(1) - 3.0 if i == 2 else -99))), t)

def short_result(c, T, t):
    """Line 0: 23 blind experiments (s_review 0); line 1: no effect (s_review 1); line 2: sugar-sensitive kids (s_results 3)."""
    if T(2) < -.1:
        s_review(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else -99)), t)
    else:
        s_results(c, lambda i: (T(2) + 9 if i == 0 else (T(2) + 6 if i == 1 else (T(2) + 3 if i == 2 else (T(2) if i == 3 else -99)))), t)

def short_quiz(c, T, t):
    """Line 0: same drink, half told sugar (s_quiz 1-2); line 1: those mothers saw more hyper (s_quiz 4)."""
    s_quiz(c, lambda i: (T(0) + 4 if i == 0 else (T(0) if i == 1 else (T(0) - 2.8 if i == 2 else (T(1) if i in (3, 4) else -99)))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Every parent knows it. Kids eat sugar at a party, and they go wild.",
                   "But when scientists test it fairly, with nobody knowing who got real sugar, something strange happens."], short_hook),
 ('THE RESULT', ["A 1995 review pooled 23 of these blind experiments.",
                 "Sugar didn't change how children behaved or thought.",
                 "Another study tested kids whose parents called them sensitive to sugar. Same result."], short_result),
 ('THE TWIST', ["In one study, every boy got a sugar-free drink. But half the mothers were told it was full of sugar.",
                "Those mothers rated their sons as more hyper. Same drink. Different eyes."], short_quiz),
 ('SO', ["So it's not the sugar.",
         "It's the excitement of the party, and what we expect to see."], card("It's not the sugar.", "It's the party.", size=88)),
]
SHORT_HITS = [(3, 1, 0.0)]
