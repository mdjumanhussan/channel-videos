"""Episode: Up 50%, Then Down 50%. You're Still Down. (percentage changes are measured from different bases, so equal ups and
downs do not cancel: $100 -> $150 -> $75; $200 -> $220 -> $198 (Wikipedia 'Percentage'); order does not matter; Newall 2016,
University of Stirling, Judgment and Decision Making 11(5): 3,498 people, five experiments, about a third got both questions right
in experiment 1, the most common wrong answer was 'equal to the start'; recovery needs a bigger climb (10 -> 11, 25 -> 33,
50 -> 100, our arithmetic); stacked 50% + extra 50% off = 75% off when the extra comes off the sale price)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why Percentages Don\'t Cancel'               # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Up 50%, down 50%: back to start?'              # headline on the vertical Short
HITS = [(0, 1, 0.0), (6, 3, 0.0)]                            # "$75", "the price has to double"
THUMB = ['UP 50%.', 'DOWN 50%.', 'STILL DOWN.']
THUMB_COLS = [GR, PK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.1
PAUSES = {(0, 0): 0.3, (4, 0): 3.4, (6, 2): 0.6, (7, 1): 0.8}
SHORT_PAUSES = {(0, 0): 0.2}
CAPTION_FIXES = {
    'Fifty percent': '50%', 'Fifty': '50', 'one hundred and fifty dollars': '$150', 'one hundred and fifty': '150', 'one fifty': '150',
    'two hundred and twenty': '220', 'two hundred dollar': '$200', 'one ninety-eight': '198', 'two hundred': '200',
    'seventy-five dollars': '$75', 'one hundred dollars': '$100', 'twenty-five dollars': '$25', 'twenty-two dollars': '$22',
    'seventy-five percent': '75%', 'twenty-five percent': '25%', 'fifty percent': '50%', 'ten percent': '10%',
    'one percent': '1%', 'eleven percent': '11%', 'a hundred percent': '100%', 'thirty-three': '33', 'twenty-five': '25',
    'one hundred': '100', 'seventy-five': '75', 'fifty': '50', 'a hundred': '100', 'thirty-five hundred': '3,500',
}

# Colour code kept in every scene: going up green, going down pink, the base ("of what?") cyan, the result yellow.
UP = GR; DN = PK; BASE = CY; RES = YE
TAG = (236, 226, 200); TAG_INK = (34, 30, 48)
hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0
sw_out = lambda T, i: 1 - fd(T(i), 0, .25) if T(i) > -.1 else 1.0
sw_in = lambda T, i: fd(T(i), .25, .35) if T(i) > -.1 else 0.0

def headline(c, parts, a, size=84, y=172, bg=BG):
    """3 to 6 word headline with one key word in colour (most mobile viewers watch muted)."""
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

# ---------- drawing helpers ----------
def tag(c, x, y, s, txt, a, col=TAG_INK, bg=BG, tilt=0.0):
    """A shop price tag (hole and string on the left), centred at (x, y)."""
    if a <= .01: return
    w, h = 300 * s, 170 * s
    def P(u, v):
        ca, sa = math.cos(tilt), math.sin(tilt)
        return ((x + u * ca - v * sa) * c.k, (y + u * sa + v * ca) * c.k)
    poly = [P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2), P(-w / 2 - 70 * s, 0)]
    c.d.polygon(poly, fill=mix(TAG, a, bg))
    hx, hy = P(-w / 2 - 22 * s, 0)
    c.circ(hx / c.k, hy / c.k, 14 * s, BG, a, bg=TAG)
    c.line([(hx / c.k, hy / c.k), (hx / c.k - 60 * s, hy / c.k - 90 * s)], DIM, 4 * s, a, bg=bg)
    cx, cy = P(10 * s, 0)
    c.text(cx / c.k, cy / c.k, txt, int(96 * s), col, a, w='Bold', bg=TAG)

def jacket(c, x, y, s, a, col=(70, 110, 190), bg=BG):
    """A simple jacket on a hanger."""
    if a <= .01: return
    c.line([(x - 60 * s, y - 120 * s), (x, y - 160 * s), (x + 60 * s, y - 120 * s)], DIM, 6 * s, a, bg=bg)
    c.line([(x, y - 160 * s), (x, y - 185 * s)], DIM, 6 * s, a, bg=bg)
    body = [(x - 70 * s, y - 120 * s), (x - 150 * s, y - 80 * s), (x - 170 * s, y + 60 * s), (x - 120 * s, y + 60 * s),
            (x - 110 * s, y - 10 * s), (x - 110 * s, y + 150 * s), (x + 110 * s, y + 150 * s), (x + 110 * s, y - 10 * s),
            (x + 120 * s, y + 60 * s), (x + 170 * s, y + 60 * s), (x + 150 * s, y - 80 * s), (x + 70 * s, y - 120 * s)]
    c.d.polygon([(px * c.k, py * c.k) for px, py in body], fill=mix(col, a, bg))
    c.line([(x, y - 115 * s), (x, y + 150 * s)], mix(BG, .6, col), 5 * s, a, bg=col)
    for k in range(3): c.circ(x + 14 * s, y - 60 * s + k * 60 * s, 7 * s, TAG, a, bg=col)

def bar(c, x, base, h, col, a, w=150, label=None, lcol=INK, top=None, bg=BG):
    """A vertical bar of height h standing on y = base, label below, value on top."""
    if a <= .01 or h <= 0: return
    c.rr(x - w / 2, base - h, x + w / 2, base, 12, col, a, bg=bg)
    if label: c.text(x, base + 40, label, 36, lcol, a, w='Bold', bg=bg)
    if top: c.text(x, base - h - 40, top, 52, col, a, w='Bold', bg=bg)

def phone(c, x, y, s, a, bg=BG):
    if a <= .01: return
    c.rr(x - 90 * s, y - 170 * s, x + 90 * s, y + 170 * s, 26 * s, (40, 46, 80), a, outline=DIM, ow=5, bg=bg)
    c.rr(x - 72 * s, y - 140 * s, x + 72 * s, y + 130 * s, 12 * s, (24, 60, 110), a, bg=(40, 46, 80))
    c.circ(x, y + 150 * s, 8 * s, DIM, a, bg=(40, 46, 80))

def ring(c, x, y, r, frac, col, a, label=None, bg=BG):
    """A countdown ring: frac of the circle left."""
    if a <= .01: return
    c.circ(x, y, r, None, a * .35, outline=DIM, ow=8, bg=bg)
    n = max(2, int(60 * clamp(frac)))
    pts = [(x + r * math.cos(-math.pi / 2 + 2 * math.pi * frac * k / (n - 1)), y + r * math.sin(-math.pi / 2 + 2 * math.pi * frac * k / (n - 1))) for k in range(n)]
    if frac > .01: c.line(pts, col, 10, a, bg=bg)
    if label: c.text(x, y, label, int(r * .62), INK, a, w='Bold', bg=bg)

def person(c, x, y, s, col, a, bg=BG):
    if a <= .01: return
    c.circ(x, y - 22 * s, 12 * s, col, a, bg=bg)
    c.rr(x - 15 * s, y - 6 * s, x + 15 * s, y + 28 * s, 10 * s, col, a, bg=bg)

def lerp(a, b, u): return a + (b - a) * clamp(u)

# ---------- scenes ----------
def jacket_price(t0):
    """Price of the hook jacket at time t0 since the first line: 100, climbs to 150, falls to 75."""
    if t0 < 1.4: return 100
    if t0 < 2.4: return round(lerp(100, 150, ease((t0 - 1.4) / 1.0)))
    if t0 < 3.4: return 150
    if t0 < 4.4: return round(lerp(150, 75, ease((t0 - 3.4) / 1.0)))
    return 75

def s_hook(c, T, t):
    """Frame one: a $100 jacket tag and 'Up 50%. Down 50%.' The tag counts up to 150 then down to 75 while a zigzag draws."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Up 50%. ', UP), ('Down 50%.', DN)], sw_out(T, 1))
    headline(c, [('Cheaper', RES), (' than before', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Where did ', INK), ('$25', RES), (' go?', INK)], sw_in(T, 2))
    jacket(c, 470, 560, 1.25, 1)
    t0 = max(0.0, T(0)) if T(0) > -50 else 0.0
    v = jacket_price(t0)
    col = UP if 1.4 <= t0 < 3.4 else (DN if 3.4 <= t0 < 4.4 else (RES if v == 75 else TAG_INK))
    if col in (UP, DN, RES): col = {UP: (20, 120, 70), DN: (190, 40, 90), RES: (150, 95, 0)}[col]
    tag(c, 980, 420, 1.0, f'${v}', 1, col, tilt=-.08)
    # the zigzag path of the price: 100 -> 150 -> 75, on a small chart to the right
    x0, y100, k = 1320, 640, 2.6
    pts = [(x0, y100), (x0 + 160, y100 - 50 * k), (x0 + 320, y100 + 25 * k)]
    c.line([(x0 - 30, y100), (x0 + 360, y100)], (70, 78, 120), 3, 1)
    c.text(x0 - 50, y100, '$100', 34, DIM, 1, 'rm', 'Medium')
    p1, p2 = clamp((t0 - 1.4) / 1.0), clamp((t0 - 3.4) / 1.0)
    if p1 > 0: c.line([pts[0], (lerp(pts[0][0], pts[1][0], p1), lerp(pts[0][1], pts[1][1], p1))], UP, 9, 1)
    if p2 > 0: c.line([pts[1], (lerp(pts[1][0], pts[2][0], p2), lerp(pts[1][1], pts[2][1], p2))], DN, 9, 1)
    for i, (px, py) in enumerate(pts):
        on = (i == 0) or (i == 1 and p1 >= 1) or (i == 2 and p2 >= 1)
        if on: c.circ(px, py, 13, (INK, UP, RES)[i], 1)
    if p1 >= 1: c.text(pts[1][0], pts[1][1] - 44, '$150', 40, UP, 1, w='Bold')
    if p2 >= 1: c.text(pts[2][0], pts[2][1] + 48, '$75', 46, RES, 1, w='Bold')
    m = hl(1)
    if m > .01:
        c.rr(800, 590, 1160, 690, 26, CARD, m, outline=RES, ow=4)
        c.text(980, 640, 'was $100', 44, INK, m, w='Bold', bg=CARD)
    q = hl(2)
    if q > .01:
        c.rr(760, 730, 1200, 840, 30, RES, q)
        c.text(980, 785, '$25 missing?', 50, BG, q, w='Bold', bg=RES)

def s_steps(c, T, t):
    """Slowly: a $100 bar, a green +$50 block makes $150, a pink $75 slice (half of 150) falls away, $75 left."""
    hl = lambda i: hl_(T, i)
    headline(c, [("Let's go ", INK), ('slowly', BASE)], sw_out(T, 1))
    headline(c, [('Half of 100 = ', INK), ('+50', UP)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Half of 150 = ', INK), ('-75', DN)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Left: ', INK), ('$75', RES)], sw_in(T, 3))
    base, k = 800, 3.0
    a = fd(t, 0, .4)
    bar(c, 520, base, 100 * k, BASE, a, label='start', top='$100')
    # second bar: 100 plus a green 50 that grows
    g = hl(1)
    if g > .01:
        bar(c, 960, base, 100 * k, BASE, g, label='up 50%')
        gh = 50 * k * fd(T(1), .3, .8)
        c.rr(885, base - 100 * k - gh, 1035, base - 100 * k, 12, UP, g)
        if gh > 1: c.text(1100, base - 100 * k - gh / 2, '+50', 48, UP, g, 'lm', 'Bold')
        c.text(960, base - 150 * k - 40, '$150', 52, UP, g * fd(T(1), 1.0, .4), w='Bold')
    # third bar: 150 with its top half (75) turning pink and dropping away
    d = hl(2)
    if d > .01:
        drop = fd(T(3), 0, .9) if T(3) > -.1 else 0
        c.rr(1325, base - 75 * k, 1475, base, 12, RES if drop > .5 else BASE, d)
        yo = 260 * drop
        c.rr(1325, base - 150 * k + yo, 1475, base - 75 * k + yo, 12, DN, d * (1 - drop))
        c.text(1540, base - 112 * k, '-75', 48, DN, d * (1 - drop), 'lm', 'Bold')
        c.text(1400, base + 40, 'down 50%', 36, INK, d, w='Bold')
        c.line([(1310, base - 75 * k), (1490, base - 75 * k)], INK, 3, d * (1 - drop) * .8)
        c.text(1400, base - 75 * k - 40, '$75', 52, RES, drop, w='Bold')
        c.line([(400, base - 100 * k), (1500, base - 100 * k)], DIM, 2, drop * .7)

def half_block(c, x, base, total, k, col, lab, a, p, bg=BG):
    """A bar of value `total`, split in two halves; the top half lights up in col as p goes 0 -> 1."""
    if a <= .01: return
    c.rr(x - 75, base - total * k, x + 75, base, 12, (50, 60, 104), a, bg=bg)
    c.rr(x - 75, base - total / 2 * k, x + 75, base, 12, BASE, a, bg=bg)
    if p > .01: c.rr(x - 75, base - total * k, x + 75, base - total / 2 * k, 12, col, a * p, bg=bg)
    c.text(x, base + 40, lab, 36, BASE, a, w='Bold', bg=bg)

def s_base(c, T, t):
    """Same 50%, two different bases: half of 100 (green 50) vs half of 150 (pink 75). Then the two halves side by side."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Here is the ', INK), ('catch', RES)], sw_out(T, 1))
    headline(c, [('50% ', INK), ('of what?', BASE)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Two different ', INK), ('starting points', BASE)], sw_in(T, 2) * sw_out(T, 3), size=78)
    headline(c, [('Same %, ', INK), ('bigger cut', DN)], sw_in(T, 3))
    base, k = 800, 3.0
    a = fd(t, 0, .4)
    a1 = a * (1 - hl(2))
    c.text(700, 470, '50%', 130, UP, a1, w='Bold')
    c.text(960, 470, '=', 110, DIM, a1, w='Bold')
    c.text(1220, 470, '50%', 130, DN, a1, w='Bold')
    m = hl(1) * (1 - hl(2))
    if m > .01:
        for x in (700, 1220):
            c.rr(x - 150, 580, x + 150, 670, 30, CARD, m, outline=BASE, ow=4)
            c.text(x, 625, 'of what?', 48, BASE, m, w='Bold', bg=CARD)
    b = hl(2) * (1 - hl(3))
    if b > .01:
        half_block(c, 560, base, 100, k, UP, 'of 100', b, fd(T(2), .2, .6))
        c.text(700, base - 75 * k, '= 50', 50, UP, b * fd(T(2), .6, .5), 'lm', 'Bold')
        half_block(c, 1240, base, 150, k, DN, 'of 150', b, fd(T(2), 1.2, .6))
        c.text(1380, base - 112 * k, '= 75', 50, DN, b * fd(T(2), 1.6, .5), 'lm', 'Bold')
    e = hl(3)
    if e > .01:
        c.rr(620, base - 50 * k, 860, base, 14, UP, e); c.text(740, base + 40, 'the rise', 40, UP, e, w='Bold')
        c.text(740, base - 50 * k - 44, '+$50', 52, UP, e, w='Bold')
        c.rr(1060, base - 75 * k, 1300, base, 14, DN, e); c.text(1180, base + 40, 'the fall', 40, DN, e, w='Bold')
        c.text(1180, base - 75 * k - 44, '-$75', 52, DN, e, w='Bold')
        c.arrow(900, base - 120, 1030, base - 170, RES, 6, e * fd(T(3), .4, .4), 20)

def s_phone(c, T, t):
    """A $200 phone: +10% -> $220, -10% -> $198. Then the other order on a second receipt: 200 -> 180 -> 198."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Small changes ', INK), ('too', RES)], sw_out(T, 1))
    headline(c, [('$200 ', INK), ('+10%', UP), (' = $220', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('$220 ', INK), ('-10%', DN), (' = $198', RES)], sw_in(T, 2) * sw_out(T, 4))
    headline(c, [('Other order? ', INK), ('Still $198', RES)], sw_in(T, 4))
    a = fd(t, 0, .4)
    phone(c, 420, 560, 1.3, a)
    p = 200
    if T(1) > .6: p = 220
    if T(2) > 1.2: p = 198
    tag(c, 430, 560, .58, f'${p}', a, (150, 95, 0) if p == 198 else TAG_INK, tilt=.1)
    # receipt 1
    r1 = 1 if T(1) > -.1 else 0
    if r1:
        c.rr(720, 300, 1180, 760, 20, CARD, r1, outline=(90, 100, 150), ow=4)
        c.text(950, 350, 'up, then down', 36, DIM, r1, w='Bold', bg=CARD)
        rows = [('$200', INK, 0, T(1)), ('+10% of 200 = +$20', UP, 1, T(1) - .5),
                ('= $220', INK, 2, T(1) - 1.2), ('-10% of 220 = -$22', DN, 3, T(2)),
                ('= $198', RES, 4, T(2) - 1.0)]
        for txt, col, i, tt in rows:
            c.text(760, 410 + i * 68, typed(txt, fd(tt, 0, .6)), 38, col, 1, 'lm', 'Bold', bg=CARD)
    q = hl(3)
    if q > .01:
        c.rr(810, 780, 1090, 850, 30, RES, q); c.text(950, 815, 'not $200', 38, BG, q, w='Bold', bg=RES)
    e = hl(4)
    if e > .01:
        c.rr(1260, 300, 1720, 760, 20, CARD, e, outline=(90, 100, 150), ow=4)
        c.text(1490, 350, 'down, then up', 36, DIM, e, w='Bold', bg=CARD)
        rows = [('$200', INK, 0, .0), ('-10% = $180', DN, 1, .5), ('+10% of 180', UP, 2, 1.1),
                ('= +$18', UP, 3, 1.6), ('= $198', RES, 4, 2.1)]
        for txt, col, i, off in rows:
            c.text(1300, 410 + i * 68, typed(txt, fd(T(4), off, .5)), 38, col, e, 'lm', 'Bold', bg=CARD)

def s_quiz(c, T, t):
    """A payslip: -10%, later +10%. Back where you started? YES / NO with a 3-2-1 ring."""
    headline(c, [('Back where you ', INK), ('started?', RES)], 1)
    c.rr(260, 290, 1000, 830, 30, CARD, 1, outline=(90, 100, 150), ow=4)
    c.text(630, 350, 'PAYSLIP', 50, DIM, 1, w='Bold', bg=CARD)
    c.line([(320, 395), (940, 395)], (70, 80, 125), 3, 1, bg=CARD)
    rows = [('Pay', 'start', INK, 0.0), ('Cut', '-10%', DN, 2.2), ('Later rise', '+10%', UP, 4.2)]
    for i, (l, r, col, off) in enumerate(rows):
        a = fd(T(0), off, .5) if i else 1
        c.text(320, 470 + i * 110, l, 46, INK, a, 'lm', 'SemiBold', bg=CARD)
        c.text(940, 470 + i * 110, r, 50, col, a, 'rm', 'Bold', bg=CARD)
    c.line([(320, 760), (940, 760)], (70, 80, 125), 3, fd(T(0), 5.5, .4), bg=CARD)
    c.text(320, 800, 'Now', 46, INK, fd(T(0), 5.5, .4), 'lm', 'SemiBold', bg=CARD)
    c.text(940, 800, '?', 56, RES, fd(T(0), 5.5, .4), 'rm', 'Bold', bg=CARD)
    for k, (lab, col, y) in enumerate((('YES', UP, 420), ('NO', DN, 640))):
        c.rr(1160, y - 80, 1520, y + 80, 40, CARD, 1, outline=col, ow=5)
        c.text(1340, y, lab, 80, col, 1, w='Bold', bg=CARD)
    t0 = 9.4
    rem = max(0, 3.4 - max(0, T(0) - t0))
    if T(0) > t0 and rem > 0:
        ring(c, 1660, 530, 80, rem / 3.4, RES, 1, str(int(math.ceil(rem))))

def s_study(c, T, t):
    """Answer NO (99%), then the Stirling study: a crowd of dots, about a third light up yellow; the common wrong answer."""
    hl = lambda i: hl_(T, i)
    headline(c, [('No: ', DN), ('1% short', RES)], sw_out(T, 1))
    headline(c, [('Guessed yes? ', INK), ("You're not alone", BASE)], sw_in(T, 1) * sw_out(T, 2), size=78)
    headline(c, [('About ', INK), ('3,500', BASE), (' people tested', INK)], sw_in(T, 2) * sw_out(T, 3), size=78)
    headline(c, [('Only about ', INK), ('a third', RES), (' got both right', INK)], sw_in(T, 3), size=76)
    a0 = 1 - hl(1)
    if a0 > .01:
        base, k = 800, 4.0
        for i, (v, col, lab) in enumerate(((100, BASE, 'start'), (90, DN, '-10%'), (99, RES, '+10%'))):
            x = 640 + i * 320
            bar(c, x, base, v * k * fd(t, i * .3, .4), col, a0, 170, lab, col, f'{v}%' if i else '100%')
        c.line([(520, base - 100 * k), (1400, base - 100 * k)], INK, 3, a0 * .6)
        c.cross(1490, base - 99 * k - 20, 70, DN, a0 * hl(0))
    b = hl(1)
    if b > .01:
        import random
        n_c, n_r = 13, 6
        lit = set(random.Random(4).sample(range(n_c * n_r), 26))           # exactly one in three, scattered
        for i in range(n_c * n_r):
            x = 480 + (i % n_c) * 70; y = 330 + (i // n_c) * 88
            third = hl(3) > .01 and i in lit
            col = RES if third else (BASE if hl(2) > .01 else DIM)
            person(c, x, y, 1.15, col, b * (1 if third or hl(3) < .01 else .55))
        c.text(960, 862, 'University of Stirling, 2016  (dots: 1 in 3, illustrative)', 30, DIM, hl(2), w='Medium')
    e = hl(4)
    if e > .01:
        c.rr(1420, 330, 1860, 490, 30, CARD, e, outline=DN, ow=4)
        c.text(1640, 380, 'top wrong answer:', 32, DIM, e, w='Medium', bg=CARD)
        c.text(1640, 440, '"same as before"', 40, DN, e, w='Bold', bg=CARD)

def s_climb(c, T, t):
    """A fall needs a bigger climb: rows of pink fall bars and green climb bars, 10 -> 11, 25 -> 33, 50 -> 100."""
    hl = lambda i: hl_(T, i)
    headline(c, [('After a fall, ', DN), ('how far back up?', UP)], sw_out(T, 3), size=80)
    headline(c, [('Down half? ', DN), ('Up double.', UP)], sw_in(T, 3))
    rows = ((1, 10, 11, '11%'), (2, 25, 33, '33%'), (3, 50, 100, '100%'))
    x0, k = 600, 9.0
    a = fd(t, 0, .4)
    c.rr(x0, 290, x0 + 60, 330, 10, DN, a); c.text(x0 + 80, 310, 'the fall', 40, DN, a, 'lm', 'Bold')
    c.rr(x0 + 400, 290, x0 + 460, 330, 10, UP, a); c.text(x0 + 480, 310, 'the climb back', 40, UP, a, 'lm', 'Bold')
    for ln, down, up, lab in rows:
        m = hl(ln); y = 290 + ln * 160
        if m <= .01: continue
        c.text(x0 - 40, y - 32, f'-{down}%', 54, DN, m, 'rm', 'Bold')
        c.rr(x0, y - 58, x0 + down * k * fd(T(ln), 0, .5), y - 8, 12, DN, m)
        g = fd(T(ln), .9, .7)
        c.text(x0 - 40, y + 32, '+?' if g < .5 else '+' + lab, 54, UP, m, 'rm', 'Bold')
        if g > 0: c.rr(x0, y + 8, x0 + up * k * g, y + 58, 12, UP, m)
    if hl(3) > .01:
        q = fd(T(3), 1.6, .5)
        c.rr(x0 + 100 * k + 30, 750, x0 + 100 * k + 230, 840, 34, RES, q)
        c.text(x0 + 100 * k + 130, 795, 'x2', 56, BG, q, w='Bold', bg=RES)
    c.text(960, 870, 'Our own arithmetic, rounded', 28, DIM, hl(1), w='Medium')
    v = a * (1 - hl(1))
    if v > .01:
        c.line([(660, 430), (960, 760)], DN, 16, v); c.line([(960, 760), (1260, 430)], UP, 16, v * fd(t, 1.0, .8))
        c.circ(660, 430, 20, INK, v); c.circ(960, 760, 20, DN, v)
        c.text(1330, 430, '?', 110, UP, v * fd(t, 1.6, .5), w='Bold')

def s_sale(c, T, t):
    """Shop sign 50% OFF + EXTRA 50% OFF. A square of price: half goes pink, then half of what is left. A quarter stays."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A shop sign ', INK), ('trap', DN)], sw_out(T, 1))
    headline(c, [('Free? ', RES)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Half of a half = ', INK), ('a quarter', RES)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('You pay ', INK), ('25%', RES), (': 75% off', INK)], sw_in(T, 3))
    a = fd(t, 0, .4)
    # the sign
    c.rr(230, 330, 800, 760, 30, (200, 40, 60), a)
    c.text(515, 440, '50% OFF', 96, INK, a, w='Bold', bg=(200, 40, 60))
    c.text(515, 560, '+ EXTRA', 60, YE, a * hl(1), w='Bold', bg=(200, 40, 60))
    c.text(515, 660, '50% OFF', 96, INK, a * hl(1), w='Bold', bg=(200, 40, 60))
    # the price square
    X0, Y0, S_ = 1040, 320, 480
    c.rr(X0, Y0, X0 + S_, Y0 + S_, 8, BASE, a)
    c.text(X0 + S_ / 2, Y0 - 30, 'full price', 34, BASE, a * (1 - hl(2)), w='Bold')
    p1 = fd(T(1), .4, .6) if T(1) > -.1 else 0
    if p1 > 0: c.rr(X0 + S_ / 2, Y0, X0 + S_, Y0 + S_, 8, DN, a * p1)
    p2 = fd(T(2), .9, .6) if T(2) > -.1 else 0
    if p2 > 0: c.rr(X0, Y0, X0 + S_ / 2, Y0 + S_ / 2, 8, DN, a * p2 * .8)
    q = hl(3)
    if q > .01 or p2 > .99:
        c.rr(X0, Y0 + S_ / 2, X0 + S_ / 2, Y0 + S_, 8, RES, max(q, p2))
        c.text(X0 + S_ / 4, Y0 + S_ * .75, '25%', 56, BG, max(q, p2), w='Bold', bg=RES)
    c.text(X0 + S_ * .75, Y0 + S_ / 2, '50%' if p1 > .5 else '', 50, BG, p1, w='Bold', bg=DN)
    if p2 > .5: c.text(X0 + S_ / 4, Y0 + S_ / 4, '25%', 50, BG, p2, w='Bold', bg=DN)
    c.text(960, 866, 'When the extra 50% comes off the sale price', 30, DIM, hl(2), w='Medium')

def s_rule(c, T, t):
    """The rule: every % is a % of something. Three cards, each base glowing cyan."""
    hl = lambda i: hl_(T, i)
    headline(c, [('The rule ', INK), ('to keep', RES)], sw_out(T, 1))
    headline(c, [('Every % is a % ', INK), ('of something', BASE)], sw_in(T, 1) * sw_out(T, 2), size=78)
    headline(c, [('Always ask: ', INK), ('of what?', BASE)], sw_in(T, 2))
    a = fd(t, 0, .4)
    cards = (('50%', 'of $100', UP), ('50%', 'of $150', DN), ('10%', 'of $220', DN))
    for k, (pc, of, col) in enumerate(cards):
        x = 460 + k * 500; m = a * fd(t, k * .35, .4)
        c.rr(x - 200, 360, x + 200, 760, 36, CARD, m, outline=BASE if hl(1) > .5 else (60, 66, 110), ow=5)
        c.text(x, 480, pc, 110, col, m, w='Bold', bg=CARD)
        g = hl(1)
        c.rr(x - 150, 590, x + 150, 680, 28, (16, 96, 130), m * g, bg=CARD)
        c.text(x, 635, of, 52, INK if g > .5 else BASE, m, w='Bold', bg=(16, 96, 130) if g > .5 else CARD)
    if hl(2) > .01:
        c.rr(660, 790, 1260, 870, 40, BASE, hl(2)); c.text(960, 830, 'percent of what?', 46, BG, hl(2), w='Bold', bg=BASE)

def s_recap(c, T, t):
    """Three tiles in a row (not stacked), lit one by one."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', RES)], 1)
    tiles = ((1, '+50% -50%', '= 75% of the start', RES), (2, 'down half', 'needs up double', UP), (3, 'percent', 'of what?', BASE))
    for ln, l1, l2, col in tiles:
        m = hl(ln); x = 460 + (ln - 1) * 500; a = .25 + .75 * m; dy = 40 * (1 - m)
        c.rr(x - 220, 310 + dy, x + 220, 780 + dy, 36, CARD, a, outline=col if m > .5 else (60, 66, 110), ow=5)
        c.circ(x, 400 + dy, 50, col, a, bg=CARD); c.text(x, 400 + dy, str(ln), 60, BG, a, w='Bold', bg=col)
        c.text(x, 560 + dy, l1, 58, col, a, w='Bold', bg=CARD)
        c.text(x, 650 + dy, l2, 42, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A $75 price tag with a green-up, pink-down zigzag above it, upper right, clear of the duration badge."""
    x0, y0 = 1260, 420
    c.line([(x0, y0), (x0 + 200, y0 - 230)], GR, 26, 1)
    c.line([(x0 + 200, y0 - 230), (x0 + 480, y0 + 40)], PK, 26, 1)
    c.circ(x0, y0, 26, INK, 1); c.circ(x0 + 200, y0 - 230, 26, GR, 1); c.circ(x0 + 480, y0 + 40, 26, YE, 1)
    tag(c, 1560, 590, 1.05, '$75', 1, (150, 95, 0), tilt=-.1)

SCENES = [
 ('$75', ["This jacket went up fifty percent, then down fifty percent. And now it's cheaper than when it started.",
          "It cost one hundred dollars. Now it costs seventy-five.",
          "Nobody took twenty-five dollars. So where did it go?"], s_hook),
 ('STEP BY STEP', ["Let's go slowly.",
                   "Fifty percent of one hundred is fifty. So the price climbs to one hundred and fifty.",
                   "Now the drop. Fifty percent of one hundred and fifty is seventy-five.",
                   "Take seventy-five away, and you land on seventy-five dollars."], s_steps),
 ('THE CATCH', ["Here's the catch.",
                "Both changes were fifty percent. But fifty percent of what?",
                "The rise was measured from one hundred. The fall was measured from one fifty.",
                "Same percentage. Bigger starting point. Bigger cut."], s_base),
 ('SMALL CHANGES', ["It happens with small changes too.",
                    "A two hundred dollar phone goes up ten percent, to two hundred and twenty.",
                    "Then it drops ten percent. But ten percent of two hundred and twenty is twenty-two dollars.",
                    "So it ends at one ninety-eight. Not two hundred.",
                    "And the order doesn't matter. Down first, then up, lands on the same number."], s_phone),
 ('QUICK QUESTION', ["Quick question. Your pay is cut by ten percent. Later, it rises by ten percent. Are you back where you started? Yes, or no?"], s_quiz),
 ('THE ANSWER', ["No. You end up one percent short.",
                 "And if you said yes, you're not alone.",
                 "A 2016 study from the University of Stirling, in Scotland, asked almost thirty-five hundred people questions like this.",
                 "In the first experiment, only about a third got both questions right.",
                 "The most common wrong answer? That you end up exactly where you started."], s_study),
 ('CLIMBING BACK', ["Now flip it around. After a fall, how far do you need to climb to get back?",
                    "Down ten percent? You need about eleven percent.",
                    "Down twenty-five? You need about thirty-three.",
                    "Down fifty percent? You need a hundred percent. The price has to double."], s_climb),
 ('THE SALE SIGN', ["This explains a shop sign trap, too.",
                    "Fifty percent off, plus an extra fifty percent off. Is it free?",
                    "No. When the extra comes off the sale price, you take half, then half of what's left.",
                    "You pay twenty-five percent. That's seventy-five percent off, not a hundred."], s_sale),
 ('THE RULE', ["So here's the rule to keep.",
               "Every percentage is a percentage of something.",
               "Before you add percentages up, or expect them to cancel, ask: of what?"], s_rule),
 ('RECAP', ["Three things to keep.",
            "One: up fifty percent, then down fifty percent, leaves you at seventy-five percent of where you began.",
            "Two: a fall needs a bigger climb. Down half needs double.",
            "Three: always ask, percent of what?",
            "Subscribe to Short Story Long Thinking for more everyday maths that finally clicks."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    s_hook(c, lambda i: T(0) if i == 0 else (T(1) if i == 1 else -99), t)

def short_steps(c, T, t):
    s_steps(c, lambda i: -99 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else (T(1) - 2.6 if i == 3 else -99))), t)

def short_base(c, T, t):
    s_base(c, lambda i: T(0) + 1 if i in (0, 1) else (T(0) - .3 if i == 2 else (T(1) if i == 3 else -99)), t)

def short_climb(c, T, t):
    s_climb(c, lambda i: T(0) + 3 if i in (1, 2) else (T(0) if i == 3 else -99), t)

_END = card('Percent', 'of what?')
def short_end(c, T, t):
    _END(c, lambda i: T(0) if i == 0 else T(0) - 1.0, t)

SHORT_SCENES = [
 ('$75', ["A price goes up fifty percent, then down fifty percent. Is it back where it started? No. It's lower.",
          "Start at one hundred dollars, and you end at seventy-five."], short_hook),
 ('STEP BY STEP', ["Fifty percent of one hundred is fifty, so it climbs to one hundred and fifty.",
                   "But the drop is fifty percent of one hundred and fifty. That's seventy-five off."], short_steps),
 ('THE CATCH', ["The two fifty-percents aren't the same size, because they start from different amounts.",
                "The fall is measured from a bigger number, so it takes away more."], short_base),
 ('CLIMBING BACK', ["That's also why, after a fall of half, a price has to double to get back."], short_climb),
 ('SO', ["So whenever you see a percentage, ask one question: percent of what?"], short_end),
]
SHORT_HITS = [(0, 1, 0.0)]
