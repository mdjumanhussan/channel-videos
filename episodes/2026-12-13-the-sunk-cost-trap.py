"""Episode: the sunk cost trap. Arkes and Blumer 1985 (Organizational Behavior and Human Decision Processes 35, 124-140):
Experiment 1, $100 Michigan ski trip vs $50 Wisconsin trip, same weekend, no refunds, Wisconsin expected to be more fun:
only 46% of 61 chose Wisconsin (33 Michigan, 28 Wisconsin). Experiment 2, Ohio University Theater 1982-83: $15 season
ticket, surprise $2 or $7 discounts; mean tickets used in the first five plays 4.11 (full price), 3.32 ($2 off), 3.29
($7 off); in the last five, 2.28, 1.54, 2.18 (difference no longer significant). The authors' explanation: stopping would
mean admitting the earlier money was wasted. Definition: 'a greater tendency to continue an endeavor once an investment in
money, effort, or time has been made.' Buffet and cinema examples are everyday illustrations, no numbers."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'The Sunk Cost Trap'
VOICE, SPEED = 'am_michael', 0.88
SHORT_HOOK = 'Why finish a film you hate?'                   # 27 chars
HITS = [(0, 2, 0.0), (2, 2, 0.0), (6, 1, 0.0)]              # title, "only 46%", the reason
THUMB = ['THE MONEY', "IS GONE.", 'WHY STAY?']
THUMB_COLS = [INK, PK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.3, (1, 3): 0.6, (5, 0): 3.4, (2, 2): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 7.5                                                     # length of the quiz line (set from tl.json after audio)

# Colour code: SUNK (money already spent, gone) pink; AHEAD (what you'd enjoy, the future) green; choices yellow.
SUNK = PK; AHEAD = GR; CHOICE = YE; FADE = (110, 116, 150)
PAPER = (34, 40, 78); WATER = (22, 44, 86); QUIZ = (24, 52, 58); DARK = (20, 22, 38); STAGE = (90, 30, 50)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=80):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=80, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=34, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def ticket(c, x, y, price, place, col, a=1.0, w=440, h=240, bg=BG, glow=0.0, stamp=''):
    """A ticket with notched sides, a big price and a place name."""
    if a <= .01: return
    if glow > .01: c.rr(x - w / 2 - 20, y - h / 2 - 20, x + w / 2 + 20, y + h / 2 + 20, 36, col, a * glow * .25, bg=bg)
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 22, PAPER, a, outline=col, ow=5, bg=bg)
    c.circ(x - w / 2, y, 26, bg, 1, bg=bg); c.circ(x + w / 2, y, 26, bg, 1, bg=bg)
    for k in range(6):
        yy = y - h / 2 + 24 + k * (h - 48) / 5
        c.line([(x + w / 2 - 110, yy), (x + w / 2 - 110, yy + 14)], (70, 80, 130), 3, a, PAPER)
    ps = 84 if h > 160 else 64
    while c.tw(price, ps, 'Bold') > w - 170: ps -= 4
    c.text(x - 50, y - h * .08, price, ps, col, a, w='Bold', bg=PAPER)
    c.text(x - 50, y + min(62, h * .3), place, 32, INK, a, w='Medium', bg=PAPER)
    if stamp:
        c.rr(x - 150, y - 140, x + 70, y - 88, 12, DARK, a, outline=SUNK, ow=3, bg=bg)
        c.text(x - 40, y - 114, stamp, 30, SUNK, a, w='Bold', bg=DARK)

def coin(c, x, y, r, a=1.0, col=YE, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, col, a, bg=bg); c.circ(x, y, r * .72, None, a, outline=(200, 150, 40), ow=max(2, int(r * .12)), bg=col)
    c.text(x, y + 2, '$', int(r * 1.1), (150, 100, 20), a, w='Bold', bg=col)

def person(c, x, y, col, a=1.0, s=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y - 30 * s, 14 * s, col, a, bg=bg)
    c.rr(x - 16 * s, y - 12 * s, x + 16 * s, y + 30 * s, 12 * s, col, a, bg=bg)

def star(c, x, y, r, col=AHEAD, a=1.0, bg=BG):
    if a <= .01: return
    pts = []
    for k in range(11):
        ang = -math.pi / 2 + k * math.pi / 5; rr_ = r if k % 2 == 0 else r * .45
        pts.append((x + rr_ * math.cos(ang), y + rr_ * math.sin(ang)))
    c.line(pts, col, 5, a, bg)

def water(c, a=1.0, y0=560, x0=560, x1=1360):
    if a <= .01: return
    c.rr(x0, y0, x1, 860, 20, WATER, a)
    for k in range(3):
        yy = y0 + 8 + k * 14
        c.line([(x0 + 30 + k * 40, yy), (x1 - 30 - k * 40, yy)], (50, 90, 150), 3, a * (1 - k * .3), WATER)

def clock(c, x, y, r, ang, col=SUNK, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, CARD, a, outline=col, ow=6, bg=bg)
    for k in range(12):
        q = k * math.pi / 6
        c.line([(x + r * .8 * math.cos(q), y + r * .8 * math.sin(q)), (x + r * .9 * math.cos(q), y + r * .9 * math.sin(q))], DIM, 3, a, CARD)
    c.line([(x, y), (x + r * .65 * math.cos(ang), y + r * .65 * math.sin(ang))], col, 7, a, CARD)
    c.line([(x, y), (x + r * .45 * math.cos(ang / 12 - 1.2), y + r * .45 * math.sin(ang / 12 - 1.2))], INK, 8, a, CARD)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Two tickets. 24 people walk out: 13 to the pricier pink ticket, 11 to the green one they'd enjoy more. Then a coin sinks."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('More than half', SUNK), (' picked the worse trip', INK)],
                 [('Because it ', INK), ('cost more', SUNK)],
                 [('The ', INK), ('sunk cost', SUNK), (' trap', INK)]])
    m1, m2 = hl(1), hl(2)
    a = 1 - m2
    if a > .01:
        ticket(c, 470, 420, '$100', 'Michigan', SUNK, a * fd(T(0), 0, .4), glow=m1 * (.6 + .4 * math.sin(t * 4)))
        ticket(c, 1450, 420, '$50', 'Wisconsin', AHEAD, a * fd(T(0), .2, .4))
        star(c, 1600, 300, 34, AHEAD, a * fd(T(0), .6))
        tag(c, 1450, 590, 'more fun', AHEAD, a * fd(T(0), .7), size=30)
        p = fd(T(0), .8, 2.6) if T(0) > -.1 else 0
        for k in range(24):
            left = k < 13
            sx, sy = 960 + ((k % 6) - 2.5) * 46, 470 + (k // 6) * 70
            tx = (360 + (k % 5) * 56) if left else (1340 + ((k - 13) % 5) * 56)
            ty = 680 + ((k if left else k - 13) // 5) * 70
            q = clamp(p * 1.6 - (k % 7) * .08)
            col = SUNK if left else AHEAD
            person(c, sx + (tx - sx) * q, sy + (ty - sy) * q, mix(col, q, DIM) if q > .01 else DIM, a, .8)
    if m2 > .01:
        water(c, m2)
        y = 380 + 340 * fd(T(2), .2, 1.6)
        coin(c, 960, y, 70, m2, bg=WATER if y > 580 else BG)
        tag(c, 960, 470, 'spent. gone.', SUNK, m2 * fd(T(2), 1.4), size=32)

def s_test(c, T, t):
    """1985 puzzle: two tickets, then a weekend calendar where both land on the same days, 'no refunds'."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('1985', CY), (': a simple puzzle', INK)],
                 [('$100', SUNK), (' Michigan.  ', INK), ('$50', AHEAD), (' Wisconsin.', INK)],
                 [('Same weekend. ', INK), ('No refunds.', SUNK)],
                 [('Which do ', INK), ('you', CHOICE), (' go on?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = 1 - m1
    if a0 > .01:
        c.rr(760, 340, 1160, 700, 26, PAPER, a0 * fd(T(0), .2), outline=CY, ow=5)
        c.text(960, 500, '?', 200, CY, a0 * fd(T(0), .5) * (.8 + .2 * math.sin(t * 3)), w='Bold', bg=PAPER)
        tag(c, 960, 770, 'two psychologists', CY, a0 * fd(T(0), .9), size=32)
    if m1 > .01:
        lift = 60 * m2
        ticket(c, 560, 450 - lift, '$100', 'Michigan', SUNK, m1, w=400, h=220)
        ticket(c, 1360, 450 - lift, '$50', 'Wisconsin', AHEAD, m1, w=400, h=220)
        star(c, 1500, 340 - lift, 30, AHEAD, m1 * fd(T(2), .4))
        c.text(1360, 610 - lift, 'you expect more fun', 28, AHEAD, m1 * fd(T(2), .4), w='Bold')
    if m2 > .01:
        c.rr(620, 660, 1300, 860, 20, CARD, m2, outline=DIM, ow=3)
        for j, d in enumerate(('SAT', 'SUN')):
            x = 790 + j * 340
            c.text(x, 700, d, 34, DIM, m2, w='Bold', bg=CARD)
            c.rr(x - 120, 730, x - 10, 830, 10, SUNK, m2 * fd(T(2), .3), bg=CARD)
            c.rr(x + 10, 730, x + 120, 830, 10, AHEAD, m2 * fd(T(2), .5), bg=CARD)
        tag(c, 1560, 760, 'no refunds', SUNK, m2 * fd(T(2), 1.6), size=32)
    if m3 > .01:
        c.text(960, 450 - 60, '?', 130, CHOICE, m3 * (.7 + .3 * math.sin(t * 5)), w='Bold')

def s_result(c, T, t):
    """Both tickets stamped PAID, coins drop into a pit 'gone either way'; Wisconsin glows; then the real 54% / 46% bars."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Both paid. ', INK), ('Gone either way.', SUNK)],
                 [('Better weekend? ', INK), ('Wisconsin', AHEAD)],
                 [('Only ', INK), ('46%', AHEAD), (' chose it', INK)]])
    m1, m2 = hl(1), hl(2)
    a = 1 - m2
    if a > .01:
        ticket(c, 520, 420, '$100', 'Michigan', mix(FADE, m1 * .7, SUNK) if m1 > .01 else SUNK, a, w=400, h=220, stamp='PAID')
        ticket(c, 1400, 420, '$50', 'Wisconsin', AHEAD, a, w=400, h=220, stamp='PAID', glow=m1 * (.6 + .4 * math.sin(t * 4)))
        c.rr(760, 690, 1160, 860, 20, DARK, a, outline=SUNK, ow=3)
        c.text(960, 820, 'gone either way', 30, SUNK, a * fd(T(0), 1.6), w='Bold', bg=DARK)
        for k in range(6):
            p = fd(T(0), .5 + k * .25, .6) if T(0) > -.1 else 0
            sx = 560 + (k % 2) * 840 + (k // 2) * 20
            x = sx + (960 - 60 + (k % 3) * 60 - sx) * p; y = 540 + (740 - 540) * p
            coin(c, x, y, 26, a * (1 - .5 * fd(T(0), 1.2 + k * .25)), bg=DARK if p > .9 else BG)
        if m1 > .01:
            c.check(1660, 300, 50, AHEAD, m1, fd(T(1), .6, .6))
            tag(c, 1400, 600, 'the better weekend', AHEAD, m1 * fd(T(1), .8), size=30)
    if m2 > .01:
        base = 780; sc = 7.0
        g = fd(T(2), .2, .9)
        c.line([(560, base), (1360, base)], DIM, 4, m2)
        for x, v, col, lab in ((760, 54, SUNK, '$100 Michigan'), (1160, 46, AHEAD, '$50 Wisconsin')):
            h = v * sc * g
            c.rr(x - 120, base - h, x + 120, base, 14, col, m2)
            c.text(x, base - h - 40, f'{v}%', 54, col, m2 * fd(T(2), .9), w='Bold')
            c.text(x, base + 40, lab, 32, col, m2, w='Bold')
        c.text(960, 860, '61 people. Arkes and Blumer, 1985', 26, DIM, m2, w='Regular')

def s_sunk(c, T, t):
    """A coin sinks under water: a sunk cost. Then a cinema screen with a dull film; a clock adds two more hours."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Spent, can\'t get back: ', INK), ('sunk cost', SUNK)],
                 [('A ticket for a ', INK), ('dull', FADE), (' film', INK)],
                 [('Staying costs you ', INK), ('2 more hours', SUNK)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        water(c, a0, 520)
        y = 360 + 380 * fd(T(0), .3, 2.0)
        coin(c, 960, y, 80, a0, bg=WATER if y > 540 else BG)
        for k in range(4):
            by = 820 - ((t * 60 + k * 70) % 280)
            if by > 540: c.circ(900 + k * 40, by, 8 + k * 2, None, a0 * .7, outline=(90, 140, 200), ow=3, bg=WATER)
    if m1 > .01:
        c.rr(520, 300, 1400, 760, 16, DARK, m1, outline=(80, 90, 140), ow=6)
        c.rr(560, 340, 1360, 720, 8, (36, 40, 62), m1, bg=DARK)
        for k in range(3):
            z = (t * .5 + k * .33) % 1
            c.text(1180 + k * 50, 600 - z * 200, 'z', 50 + k * 14, FADE, m1 * (1 - z), w='Bold', bg=(36, 40, 62))
        c.text(900, 530, 'a dull film', 46, FADE, m1, w='Bold', bg=(36, 40, 62))
        for k in range(7):
            person(c, 620 + k * 110, 840, (60, 66, 104), m1, .9)
        ticket(c, 1620, 420, 'ADMIT 1', 'cinema', SUNK, m1 * fd(T(1), .5), w=340, h=180, stamp='PAID' if T(2) > 0 else '')
    if m2 > .01:
        ang = -math.pi / 2 + fd(T(2), .3, 2.4) * math.pi * 4
        clock(c, 1620, 700, 110, ang, SUNK, m2)
        tag(c, 1620, 860, '+2 hours', SUNK, m2 * fd(T(2), 1.2), size=32)

def s_theatre(c, T, t):
    """A stage; three season tickets $15 / $13 / $8; bars of plays attended out of the first five, then the later five."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Real money: a ', INK), ('university theatre', CY)],
                 [('$15', SUNK), (' season ticket. Some got ', INK), ('money off', AHEAD)],
                 [('Paid full price: ', INK), ('went to more plays', SUNK)],
                 [('Later in the season: ', INK), ('it faded', FADE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    # stage with curtains
    sa = 1 - m2
    if sa > .01:
        c.rr(560, 300, 1360, 720, 10, (40, 24, 40), sa * fd(T(0), .2))
        for k in range(6):
            c.rr(560 + k * 30, 300, 590 + k * 30, 720, 12, STAGE, sa * fd(T(0), .2))
            c.rr(1330 - k * 30, 300, 1360 - k * 30, 720, 12, STAGE, sa * fd(T(0), .2))
        c.rr(520, 270, 1400, 320, 10, (130, 40, 70), sa * fd(T(0), .2))
        c.text(960, 520, 'Ohio University Theater', 40, CY, sa * fd(T(0), .7), w='Bold', bg=(40, 24, 40))
        c.text(960, 580, '1982 to 1983 season', 30, DIM, sa * fd(T(0), .9), w='Medium', bg=(40, 24, 40))
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        for k, (pr, lab, col) in enumerate((('$15', 'full price', SUNK), ('$13', '$2 off', CHOICE), ('$8', '$7 off', AHEAD))):
            x = 560 + k * 400
            ticket(c, x, 800 - 40, pr, lab, col, a * fd(T(1), .3 + k * .5), w=290, h=170)
    if m2 > .01:
        later = m3
        base = 760; sc = 90
        c.line([(560, base), (1360, base)], DIM, 4, m2)
        c.line([(560, base - 5 * sc), (1360, base - 5 * sc)], (60, 66, 104), 2, m2)
        c.text(1400, base - 5 * sc, '5 plays', 26, DIM, m2, 'lm', 'Medium')
        first = (4.11, 3.32, 3.29); second = (2.28, 1.54, 2.18)
        for k, (lab, col) in enumerate((('full price', SUNK), ('$2 off', CHOICE), ('$7 off', AHEAD))):
            x = 760 + k * 200
            v = first[k] + (second[k] - first[k]) * fd(T(3), .2, 1.0) if later > .01 else first[k]
            h = v * sc * fd(T(2), .2, .8)
            colk = mix(FADE, later * .6, col) if later > .01 else col
            c.rr(x - 70, base - h, x + 70, base, 12, colk, m2)
            c.text(x, base - h - 32, f'{v:.1f}', 40, colk, m2 * fd(T(2), .9), w='Bold')
            c.text(x, base + 36, lab, 30, col, m2, w='Bold')
        lab = 'average plays seen, plays 6 to 10' if later > .5 else 'average plays seen, first 5 plays'
        c.text(960, 850, lab + ' (Arkes and Blumer 1985)', 26, DIM, m2, w='Regular')

def quiz_count(c, T, a=1.0, bg=QUIZ):
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3) * a
        c.circ(1800, 830, 64, YE, u, bg=bg); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def plate(c, x, y, r, a=1.0, bg=BG, food=True):
    if a <= .01: return
    c.circ(x, y, r, (220, 225, 240), a, bg=bg); c.circ(x, y, r * .75, None, a, outline=(180, 186, 210), ow=4, bg=(220, 225, 240))
    if food:
        c.circ(x - r * .25, y - r * .1, r * .28, (230, 150, 70), a, bg=(220, 225, 240))
        c.circ(x + r * .25, y + r * .12, r * .24, (110, 190, 100), a, bg=(220, 225, 240))

def s_quiz(c, T, t):
    """Mid-video question with a countdown: you're full at a buffet you've paid for. Eat more?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Full. Already paid. ', INK), ('Eat more?', CHOICE)], 1, bg=QUIZ)
    for k in range(3):
        plate(c, 560, 640 - k * 34, 150, fd(t, .2 + k * .2), bg=QUIZ, food=(k == 2))
    ticket(c, 1260, 430, '$30', 'buffet', SUNK, fd(t, .6), w=380, h=200, bg=QUIZ, stamp='PAID')
    c.text(1260, 700, '?', 150, YE, fd(t, 1.0) * (.75 + .25 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    c.text(1260, 820, 'Illustrative price', 26, DIM, fd(t, 1.0), w='Regular', bg=QUIZ)
    quiz_count(c, T)

def head_icon(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, 120, None, a, outline=(80, 92, 150), ow=8, bg=bg)
    c.circ(x - 40, y - 20, 10, (80, 92, 150), a, bg=bg); c.circ(x + 40, y - 20, 10, (80, 92, 150), a, bg=bg)
    c.line([(x - 40, y + 55), (x, y + 40), (x + 40, y + 55)], (80, 92, 150), 6, a, bg)

def s_why(c, T, t):
    """Extra plate crossed out (same price either way); a head thinking 'I wasted it?'; three things we pay with instead."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Same price ', INK), ('either way', AHEAD)],
                 [('Stopping feels like ', INK), ('admitting waste', SUNK)],
                 [('So we pay with ', INK), ('time, effort, comfort', SUNK)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        plate(c, 640, 460, 150, a0)
        ticket(c, 640, 780, 'PAID', 'buffet', SUNK, a0, w=300, h=150)
        plate(c, 1280, 460, 150, a0 * fd(T(0), .5))
        c.cross(1280, 460, 120, SUNK, a0 * fd(T(0), 1.4))
        tag(c, 1280, 700, 'adds: a sore stomach', SUNK, a0 * fd(T(0), 2.4), size=30)
        c.text(960, 460, '=', 90, DIM, a0 * fd(T(0), .8), w='Bold')
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        head_icon(c, 700, 560, a)
        bx, by = 1200, 400
        c.rr(bx - 260, by - 90, bx + 260, by + 90, 60, CARD, a * fd(T(1), .6), outline=SUNK, ow=4)
        c.text(bx, by, '"So I wasted it?"', 46, SUNK, a * fd(T(1), .6), w='Bold', bg=CARD)
        for k in range(3):
            c.circ(860 + k * 60, 470 - k * 25, 12 + k * 6, CARD, a * fd(T(1), .3 + k * .1), outline=SUNK, ow=3)
        tag(c, 1200, 640, "the researchers' idea", DIM, a * fd(T(1), 1.6), size=28)
    if m2 > .01:
        for k, lab in enumerate(('time', 'effort', 'comfort')):
            x = 560 + k * 400; u = m2 * fd(T(2), .2 + k * .5)
            c.rr(x - 160, 330, x + 160, 720, 26, CARD, u, outline=SUNK, ow=4)
            if k == 0: clock(c, x, 490, 90, t * 2, SUNK, u, bg=CARD)
            elif k == 1:
                c.line([(x - 110, 620), (x + 110, 420)], DIM, 8, u, CARD)
                c.circ(x - 30 + 20 * math.sin(t * 2), 540 - 10 * math.sin(t * 2), 30, SUNK, u, bg=CARD)
            else:
                c.circ(x, 490, 85, None, u, outline=SUNK, ow=6, bg=CARD)
                c.circ(x - 30, 465, 9, SUNK, u, bg=CARD); c.circ(x + 30, 465, 9, SUNK, u, bg=CARD)
                c.line([(x - 35, 540), (x, 520), (x + 35, 540)], SUNK, 6, u, CARD)
            c.text(x, 670, lab, 40, SUNK, u, w='Bold', bg=CARD)

def bubble(c, x, y, txt, col, a, size=44):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 80
    c.rr(x - w / 2, y - 70, x + w / 2, y + 70, 60, CARD, a, outline=col, ow=4)
    c.line([(x - w / 4, y + 66), (x - w / 4 - 30, y + 120), (x - w / 4 + 30, y + 68)], col, 5, a)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def flag(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    c.line([(x, y), (x, y - 160)], INK, 6, a, bg)
    c.rr(x, y - 160, x + 110, y - 90, 6, SUNK, a, bg=bg)

def s_spot(c, T, t):
    """Two warning phrases with red flags; then the question card; then a road forward with the sunk coin left behind."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Listen for ', INK), ('the warning words', SUNK)],
                 [('Ask: ', INK), ('would I choose this now?', AHEAD)],
                 [('Decide for ', INK), ("what's ahead", AHEAD)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        bubble(c, 640, 420, '"I\'ve already paid."', SUNK, a0 * fd(T(0), .6))
        bubble(c, 1280, 620, '"I\'ve come this far."', SUNK, a0 * fd(T(0), 2.4))
        flag(c, 260, 500, a0 * fd(T(0), 1.0)); flag(c, 1660, 700, a0 * fd(T(0), 2.8))
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        c.rr(460, 330, 1460, 760, 30, PAPER, a, outline=AHEAD, ow=6)
        c.text(960, 450, "If I hadn't spent anything yet,", 50, INK, a, w='Bold', bg=PAPER)
        c.text(960, 540, 'would I still choose this?', 58, AHEAD, a, w='Bold', bg=PAPER)
        c.check(820, 670, 40, AHEAD, a * fd(T(1), 1.2), fd(T(1), 1.2, .5))
        c.text(880, 670, 'yes: go', 36, AHEAD, a * fd(T(1), 1.2), 'lm', 'Bold', bg=PAPER)
        c.cross(1100, 670, 30, SUNK, a * fd(T(1), 1.6))
        c.text(1150, 670, 'no: stop', 36, SUNK, a * fd(T(1), 1.6), 'lm', 'Bold', bg=PAPER)
    if m2 > .01:
        c.line([(300, 700), (1700, 700)], DIM, 8, m2)
        water(c, m2, 720, 220, 620)
        coin(c, 420, 790, 50, m2 * .8, bg=WATER)
        tag(c, 420, 620, "what's gone", SUNK, m2 * fd(T(2), .3), size=30)
        px = 760 + 500 * fd(T(2), .6, 2.4)
        person(c, px, 660, CHOICE, m2, 1.5)
        c.arrow(1300, 600, 1650, 600, AHEAD, 8, m2 * fd(T(2), .8), 30)
        tag(c, 1480, 520, "what's ahead", AHEAD, m2 * fd(T(2), .8), size=30)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Sunk cost:', 'money you', "can't get back", SUNK),
            (2, '1985 test:', 'most chose the', 'less fun trip', CHOICE),
            (3, 'Decide for', "what's ahead,", "not what's gone", AHEAD))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.rr(x - 160, 470 + dy, x + 160, 540 + dy, 12, WATER, a, bg=CARD)
            coin(c, x, 470 + dy, 48, a, bg=CARD)
        elif ln == 2:
            c.rr(x - 120, 520 + dy - 120, x - 30, 520 + dy, 8, SUNK, a, bg=CARD)
            c.rr(x + 30, 520 + dy - 102, x + 120, 520 + dy, 8, AHEAD, a, bg=CARD)
        else:
            c.arrow(x - 140, 450 + dy, x + 140, 450 + dy, AHEAD, 10, a, 30)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """Two tickets: a pink $100 stamped PAID on top, a green $50 with a star behind it."""
    ticket(c, 1560, 560, '$50', 'more fun', AHEAD, 1, w=520, h=270)
    ticket(c, 1460, 330, '$100', 'paid', SUNK, 1, w=560, h=280, stamp='PAID')

SCENES = [
 ('THE TRIP', ["More than half the people in one test picked the trip they expected to enjoy less.",
               "The reason? It had cost them more.",
               "It's called the sunk cost trap. Here's how it works, and how to spot it."], s_hook),
 ('THE PUZZLE', ["In 1985, two psychologists gave people this puzzle.",
                 "You've paid a hundred dollars for a ski weekend in Michigan, and fifty dollars for one in Wisconsin.",
                 "You expect to enjoy Wisconsin more. Then you notice they're on the same weekend, and neither can be refunded.",
                 "Which one do you go on?"], s_test),
 ('THE RESULT', ["Think about it. Both tickets are already paid for. That money is gone, whichever you pick.",
                 "So the only real question is which weekend will be better. That's Wisconsin.",
                 "Yet only forty-six percent chose it. Most picked the hundred dollar trip."], s_result),
 ('SUNK COST', ["Money you've already spent and can't get back is called a sunk cost.",
                "Picture a cinema ticket for a film that turns out to be dull.",
                "Staying won't bring that money back. It just costs you two more hours."], s_sunk),
 ('REAL MONEY', ["Does this happen with real money? The same researchers tested it at a university theatre.",
                 "Some people buying a fifteen dollar season ticket got a surprise discount, two or seven dollars off.",
                 "Over the first five plays, the people who'd paid full price went to more shows.",
                 "Later in the season, that difference faded."], s_theatre),
 ('QUICK QUESTION', ["Quick question. You've paid for an all-you-can-eat buffet, and you're already full. Should the price make you eat more?"], s_quiz),
 ('WHY?', ["No. You've paid the same whether you eat another plate or not. It only adds a sore stomach.",
           "So why do we keep going? The researchers suggested that stopping feels like admitting we wasted the money.",
           "So we keep paying, with time, effort or comfort, just to avoid that feeling."], s_why),
 ('SPOT IT', ["Here's how to spot it. Listen for: I've already paid. Or: I've come this far.",
              "Then ask: if I hadn't spent anything yet, would I still choose this?",
              "Sometimes the answer is yes, and that's fine. Just decide for what's ahead, not for what's gone."], s_spot),
 ('RECAP', ["Three things to remember.",
            "One: money you can't get back is a sunk cost. It's gone either way.",
            "Two: in the 1985 ski test, most people still picked the trip they expected to enjoy less.",
            "Three: decide for what's ahead. Ask if you'd still choose it today.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, the test, why, payoff) ----------
def short_film(c, T, t):
    """Line 0: the dull film (s_sunk line 1 then 2); line 1: the coin sinks, 'sunk cost'."""
    if T(1) < 0:
        s_sunk(c, lambda i: (T(0) + 5 if i == 0 else (T(0) if i == 1 else (T(0) - 2.2 if i == 2 else -99))), t)
    else:
        s_sunk(c, lambda i: (T(1) if i == 0 else -99), t)

def short_test(c, T, t):
    if T(2) < 0:
        s_test(c, lambda i: (T(0) if i == 0 else (T(0) + .1 if i == 1 else (T(1) if i == 2 else -99))), t)
    else:
        s_result(c, lambda i: (T(2) + 8 if i == 0 else (T(2) + 4 if i == 1 else (T(2) if i == 2 else -99))), t)

def short_why(c, T, t):
    if T(1) < 0:
        s_result(c, lambda i: (T(0) if i == 0 else -99), t)
    else:
        s_why(c, lambda i: (T(1) + 4 if i == 0 else (T(1) if i == 1 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Why do we sit through a boring film, just because we already paid for the ticket?",
                   "It's called the sunk cost trap."], short_film),
 ('THE TEST', ["In 1985, researchers asked people to pick between two ski weekends they had already paid for.",
               "A hundred dollar trip, or a fifty dollar one they expected to enjoy more.",
               "Most picked the hundred dollar trip."], short_test),
 ('WHY', ["Both were paid for. That money was gone either way.",
          "But skipping it feels like admitting we wasted it. So we keep paying, with our time and our comfort."], short_why),
 ('SO', ["So next time, ask yourself: would I still choose this if I hadn't paid?",
         "Money that's gone is gone. Decide for what's ahead."], card('Gone is gone.', "Decide for what's ahead.", size=88)),
]
SHORT_HITS = [(3, 1, 0.0)]
