"""Episode: A Higher Tax Bracket Won't Shrink Your Pay (marginal tax brackets: each rate applies only to the slice of income inside
its bracket. Illustrative buckets 0% to $20k, 20% to $50k, 40% above (labelled). $50k + $1k raise: tax $6,000 -> $6,400, keep $600;
the myth would give $20,400. Top rate vs average rate (6,400 / 51,000 = about 12.5%). ATO 2026-27 resident rates ('for each $1 over')
and Moneysmart's $60,000 example ($8,520, about 14%, before the Medicare levy). Tax Policy Associates / WeThink poll 2024: 49% of
3,312 chose 'a substantial amount of extra tax' for a GBP 1 raise over the 40% line. Catch: some surcharges and benefits switch on or
off at a set income; the ATO's Medicare levy surcharge example applies 1% to the whole $117,000.)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Tax Brackets Really Work'                 # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Can a raise leave you with less?'              # headline on the vertical Short
HITS = [(0, 1, 0.0), (4, 0, 0.0)]                            # "can't shrink your pay", "Six hundred dollars."
THUMB = ['HIGHER BRACKET', '= LESS PAY?', 'NOPE.']
THUMB_COLS = [INK, PK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.12
PAUSES = {(0, 0): 0.4, (3, 0): 3.4, (4, 0): 0.6, (2, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.2}
QZ = 8.4                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {
    'Earn fifty thousand': 'Earn $50,000',
    'Only the extra thousand': 'Only the extra $1,000',
    'fifty-one thousand dollars': '$51,000', 'fifty-one thousand': '51,000',
    'six thousand four hundred': '6,400', 'twenty thousand four hundred': '20,400',
    'twenty thousand dollars': '$20,000', 'twenty thousand': '20,000',
    'fifty thousand dollars': '$50,000', 'fifty thousand': '50,000',
    'sixty thousand dollars': '$60,000', 'six thousand': '6,000',
    'a thousand-dollar': 'a $1,000', 'thousand-dollar': '$1,000', 'extra thousand': 'extra $1,000', 'full thousand': 'full $1,000',
    'that thousand': 'that $1,000',
    'Six hundred dollars': '$600', 'six hundred dollars': '$600', 'Four hundred': '$400', 'Six hundred': '$600', 'six hundred': '$600',
    'twenty percent': '20%', 'forty percent': '40%', 'thirty percent': '30%', 'fourteen percent': '14%',
    'twelve and a half percent': '12.5%', 'one pound': '£1', 'more than three thousand': '3,000+',
    'twenty twenty-six to twenty-seven': '2026–27', 'twenty twenty-four': '2024',
}

# Colour code kept in every scene: the 0% bucket green, the 20% bucket cyan, the 40% bucket pink,
# your money (water) yellow, the raise bright yellow with a white edge.
B0 = GR; B1 = CY; B2 = PK; MONEY = YE
QUIZ = (24, 52, 58); DARK = (20, 22, 38); WATER = (190, 150, 50)
hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0
sw_out = lambda T, i: 1 - fd(T(i), 0, .25) if T(i) > -.1 else 1.0
sw_in = lambda T, i: fd(T(i), .25, .35) if T(i) > -.1 else 0.0

def headline(c, parts, a, size=80, y=172, bg=BG):
    """3 to 6 word headline with one key word in colour (most mobile viewers watch muted)."""
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

# ---------- drawing helpers ----------
def bucket(c, x, yb, w, h, fill, col, rate, rng, a=1.0, bg=BG, extra=0.0, extra_col=MONEY):
    """An open bucket (outline in the bracket colour), filled with yellow 'money' up to fill (0..1).
    extra: height in px of a bright slice drawn on top (the raise). Rate above, range below."""
    if a <= .01: return
    # body
    c.rr(x - w / 2, yb - h, x + w / 2, yb, 18, (26, 30, 60), a, bg=bg)
    fh = h * clamp(fill)
    if fh > 2:
        c.rr(x - w / 2 + 8, yb - fh, x + w / 2 - 8, yb - 8, 12, WATER, a, bg=(26, 30, 60))
        c.rr(x - w / 2 + 8, yb - fh, x + w / 2 - 8, yb - fh + 10, 5, MONEY, a, bg=WATER)
    if extra > 1:
        c.rr(x - w / 2 + 8, yb - fh - extra, x + w / 2 - 8, yb - fh, 6, extra_col, a, bg=(26, 30, 60))
    c.rr(x - w / 2, yb - h, x + w / 2, yb, 18, None, a, outline=col, ow=6, bg=bg)
    c.text(x, yb - h - 46, rate, 54, col, a, w='Bold', bg=bg)
    c.text(x, yb + 40, rng, 32, INK, a, w='Medium', bg=bg)

def three_buckets(c, fills, a=1.0, extra=0.0, xs=(480, 960, 1440), yb=760, w=300, h=330, ranges=True, bg=BG, extra_col=MONEY):
    rates = ('0%', '20%', '40%'); cols = (B0, B1, B2)
    rngs = ('first $20,000', '$20,000 to $50,000', 'above $50,000') if ranges else ('', '', '')
    for k in range(3):
        bucket(c, xs[k], yb, w, h, fills[k], cols[k], rates[k], rngs[k], a, bg, extra if k == 2 else 0.0, extra_col)

def illus(c, a, x=1840, y=880, bg=BG):
    c.text(x, y, 'Illustrative rates, not any country\'s', 28, DIM, a, 'rm', 'Regular', bg=bg)

def stairs(c, x0, y0, a=1.0, step=150, rise=110, bg=BG, lit=-1):
    """A three-step staircase: each step one bracket (green, cyan, pink)."""
    cols = (B0, B1, B2); labs = ('0%', '20%', '40%')
    for k in range(3):
        x = x0 + k * step; y = y0 - k * rise
        col = cols[k]
        c.rr(x, y, x + step, y0 + 40, 10, mix(col, .35, bg) if k != lit else col, a, bg=bg)
        c.text(x + step / 2, y - 36, labs[k], 44, col, a, w='Bold', bg=bg)

def coin(c, x, y, r, a=1.0, bg=BG, txt='$'):
    c.circ(x, y, r, MONEY, a, bg=bg); c.circ(x, y, r * .74, None, a, outline=(150, 110, 30), ow=3, bg=MONEY)
    c.text(x, y + 2, txt, int(r * 1.1), (120, 85, 20), a, w='Bold', bg=MONEY)

def panel(c, x0, y0, x1, y1, a, col, bg=BG):
    c.rr(x0, y0, x1, y1, 28, CARD, a, outline=col, ow=4, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: a staircase of brackets, a coin about to step up, and the fear as a question. Then the myth is crossed out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Higher bracket = ', INK), ('less pay', B2), ('?', INK)], sw_out(T, 1), size=86)
    headline(c, [('A higher bracket ', INK), ("can't", MONEY), (' shrink your pay', INK)], sw_in(T, 1), size=80)
    stairs(c, 260, 700, 1, step=190, rise=120, lit=2 if hl(1) < .5 else -1)
    # coin hops up the stairs
    p = clamp(t / 2.2)
    k = min(2, int(p * 3)); f = p * 3 - k if p < 1 else 1.0
    cx = 260 + 95 + 190 * (k + (f if k < 2 else 0)) * 1.0
    cy = 700 - 120 * k - 110 - 60 * math.sin(math.pi * (f if k < 2 else 0))
    if p >= 1: cx, cy = 260 + 95 + 380, 700 - 240 - 110
    coin(c, cx, cy, 46)
    # right: payslip card
    m = 1.0
    panel(c, 1120, 330, 1760, 760, m, DIM)
    c.text(1440, 390, 'payslip', 40, DIM, m, w='Bold', bg=CARD)
    c.text(1180, 480, 'pay rise', 44, INK, m, 'lm', 'Bold', bg=CARD); c.text(1700, 480, '+', 56, GR, m, 'rm', 'Bold', bg=CARD)
    c.text(1180, 570, 'higher bracket', 44, INK, m, 'lm', 'Bold', bg=CARD); c.text(1700, 570, '!', 56, B2, m, 'rm', 'Bold', bg=CARD)
    c.line([(1180, 625), (1700, 625)], DIM, 3, m, bg=CARD)
    c.text(1180, 690, 'take-home pay', 44, INK, m, 'lm', 'Bold', bg=CARD)
    q = 1 - hl(1)
    c.text(1700, 690, '?', 60, B2, q, 'rm', 'Bold', bg=CARD)
    c.text(1700, 690, 'up', 50, GR, hl(1), 'rm', 'Bold', bg=CARD)
    if hl(1) > .01:
        c.cross(1440, 570, 120, PK, hl(1) * .0)
        c.check(1595, 690, 60, GR, hl(1), fd(T(1), .3, .6))

def s_buckets(c, T, t):
    """Income as water filling three buckets in turn: 0% (green), 20% (cyan), 40% (pink)."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Your pay fills ', INK), ('buckets', MONEY), (', in order', INK)], 1)
    f0 = fd(T(1), .3, 1.6) if T(1) > -.1 else 0.0
    f1 = fd(T(2), .3, 1.6) if T(2) > -.1 else 0.0
    f2 = .18 * fd(T(3), .5, 1.2) if T(3) > -.1 else 0.0
    a = [.35 + .65 * hl(1), .35 + .65 * hl(2), .35 + .65 * hl(3)]
    rates = ('0%', '20%', '40%'); cols = (B0, B1, B2)
    rngs = ('first $20,000', '$20,000 to $50,000', 'above $50,000')
    xs = (480, 960, 1440)
    for k, fl in enumerate((f0, f1, f2)):
        bucket(c, xs[k], 760, 300, 330, fl, cols[k], rates[k], rngs[k], a[k])
    # pouring stream into whichever bucket is filling
    for k, (Ti, fl) in enumerate(((T(1), f0), (T(2), f1), (T(3), f2))):
        if Ti > .1 and (fl < (.999 if k < 2 else .179)):
            c.rr(xs[k] - 10, 300, xs[k] + 10, 760 - 330 * fl, 8, MONEY, .9)
    illus(c, hl(4))

def s_fear(c, T, t):
    """The myth: all $51,000 coloured pink at 40% -> $20,400 tax, versus $6,000 before. Big question mark."""
    hl = lambda i: hl_(T, i)
    headline(c, [('$50,000 ', INK), ('+ $1,000 raise', MONEY)], sw_out(T, 1))
    headline(c, [('The fear: ', INK), ('all of it', B2), (' at 40%', INK)], sw_in(T, 1))
    # left: pay bar
    x0, x1, y = 180, 1180, 430
    c.text(x0, y - 90, 'your pay (raise not to scale)', 36, DIM, 1, 'lm', 'Bold')
    w50 = (x1 - x0) * .92
    m1 = hl(1)
    # true colours (green/cyan) fade to all pink under the fear
    seg = ((0, 20, B0), (20, 50, B1))
    for s0, s1, col in seg:
        xa = x0 + w50 * s0 / 50; xb = x0 + w50 * s1 / 50
        c.rr(xa + 2, y - 50, xb - 2, y + 50, 10, mix(col, 1 - m1, mix(B2, 1, BG)) if m1 > 0 else col, 1)
    c.rr(x0 + w50 + 2, y - 50, x1, y + 50, 6, MONEY if m1 < .5 else B2, 1)
    c.text(x0 + w50 * .7, y, '$50,000', 50, DARK, 1, w='Bold', bg=B1)
    c.text(x1 + 20, y, '+$1,000', 40, MONEY, 1, 'lm', 'Bold')
    if m1 > .01:
        c.text((x0 + x1) / 2, y + 100, 'all $51,000 taxed at 40%?', 44, B2, m1, w='Bold')
    m2 = hl(2)
    if m2 > .01:
        panel(c, 260, 620, 900, 820, m2, DIM)
        c.text(580, 670, 'tax before the raise', 34, DIM, m2, w='Medium', bg=CARD)
        c.text(580, 750, '$6,000', 64, B1, m2, w='Bold', bg=CARD)
        panel(c, 1000, 620, 1640, 820, m2, B2)
        c.text(1320, 670, 'tax if the fear were true', 34, DIM, m2, w='Medium', bg=CARD)
        c.text(1320, 750, '$20,400', 64, B2, m2, w='Bold', bg=CARD)
        c.text(1740, 720, '?', 110, B2, m2 * fd(T(2), .8), w='Bold')

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a teal-dark pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('A $1,000 raise. ', INK), ('How much more do you keep?', MONEY)], 1, bg=QUIZ, size=64)
    for k, txt in enumerate(('A   $0', 'B   $600', 'C   the full $1,000')):
        u = fd(t, .8 + .3 * k)
        c.rr(150, 300 + k * 170, 1010, 420 + k * 170, 26, (40, 80, 88), u, outline=(100, 170, 175), ow=3, bg=QUIZ)
        c.text(200, 360 + k * 170, txt, 56, INK, u, 'lm', 'Bold', bg=(40, 80, 88))
    # a coin hovering over the edge of a pink bucket
    bucket(c, 1420, 760, 280, 300, .15, B2, '40%', '', fd(t, .4), bg=QUIZ)
    coin(c, 1420, 300 + 18 * math.sin(t * 2.2), 50, fd(t, .5), bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1720, 790, 70, MONEY, u, bg=QUIZ); c.text(1720, 790, str(k) if k else '?', 66, DARK, u, w='Bold', bg=MONEY)

def s_answer(c, T, t):
    """Buckets as they really fill: 20k green, 30k cyan, a thin $1,000 slice in pink. The slice splits: $400 tax, $600 kept."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's B: you keep ", INK), ('$600', MONEY)], sw_out(T, 1) * (1.0 if T(0) > -.1 else 0.0))
    headline(c, [('Only the ', INK), ('extra $1,000', MONEY), (' hits 40%', B2)], sw_in(T, 1) * sw_out(T, 3))
    headline(c, [('Your first $50,000: ', INK), ('taxed the same', B1)], sw_in(T, 3))
    m1 = hl(1)
    three_buckets(c, (1.0, 1.0, 0.0), 1, extra=60 * fd(T(1), .3, .8) if T(1) > -.1 else 0.0,
                  xs=(330, 720, 1110), w=260, h=300, yb=740)
    c.text(720, 840, 'not to scale', 28, DIM, 1, w='Regular')
    m2 = hl(2)
    # split of the slice
    if m1 > .01:
        c.arrow(1260, 420, 1380, 420, MONEY, 5, m1, head=18)
    panel(c, 1400, 280, 1840, 760, max(m1, m2 * 0), MONEY)
    if m1 > .01:
        c.text(1620, 330, 'the extra $1,000', 36, MONEY, m1, w='Bold', bg=CARD)
        c.rr(1460, 380, 1780, 450, 14, B2, m2, bg=CARD)
        c.rr(1460, 470, 1780, 620, 14, MONEY, m2, bg=CARD)
        c.text(1620, 415, '$400 tax', 40, DARK, m2, w='Bold', bg=B2)
        c.text(1620, 545, '$600 yours', 48, DARK, m2, w='Bold', bg=MONEY)
        c.text(1620, 700, 'tax: $6,000 to $6,400', 34, INK, hl(3), w='Bold', bg=CARD)

def s_rates(c, T, t):
    """Two dials: top rate 40% vs average rate 12.5%. Then a real example card (Australia 2026-27, $60,000)."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Two rates ', INK), ('worth knowing', MONEY)], sw_out(T, 3))
    headline(c, [('Real rates work ', INK), ('the same way', B1)], sw_in(T, 3))
    m3 = hl(3)
    a = 1 - m3
    def dial(x, y, frac, col, lab, val, al):
        if al <= .01: return
        c.circ(x, y, 150, (26, 30, 60), al)
        pts = [(x + 150 * math.cos(math.radians(-90 + 360 * frac * k / 40)), y + 150 * math.sin(math.radians(-90 + 360 * frac * k / 40))) for k in range(41)]
        c.line(pts, col, 24, al)
        c.text(x, y, val, 64, col, al, w='Bold', bg=(26, 30, 60))
        c.text(x, y + 210, lab, 40, INK, al, w='Bold')
    m1 = hl(1); m2 = hl(2)
    dial(620, 500, .40 * fd(T(1), .2, .8) if T(1) > -.1 else 0, B2, 'top rate: your next dollar', '40%', a * (.3 + .7 * m1))
    dial(1300, 500, .125 * fd(T(2), .6, .8) if T(2) > -.1 else 0, MONEY, 'average: total tax ÷ total pay', '12.5%', a * (.3 + .7 * m2))
    if m2 > .01:
        c.text(1300, 790, '$6,400 ÷ $51,000', 34, DIM, a * m2, w='Medium')
    if m3 > .01:
        panel(c, 360, 300, 1560, 800, m3, B1)
        c.text(960, 360, "Australia, 2026–27 resident rates", 40, B1, m3, w='Bold', bg=CARD)
        c.text(960, 430, 'pay of $60,000 a year', 40, INK, m3, w='Medium', bg=CARD)
        rows = (('first $18,200', '0%', '$0', B0), ('$18,200 to $45,000', '15%', '$4,020', B1), ('$45,000 to $60,000', '30%', '$4,500', B2))
        for k, (r, p, v, col) in enumerate(rows):
            u = m3 * fd(T(3), .6 + .4 * k)
            y = 510 + k * 66
            c.text(470, y, r, 36, INK, u, 'lm', 'Medium', bg=CARD); c.text(1060, y, p, 36, col, u, 'mm', 'Bold', bg=CARD)
            c.text(1450, y, v, 36, INK, u, 'rm', 'Bold', bg=CARD)
        u = m3 * fd(T(3), 2.0)
        c.line([(470, 700), (1450, 700)], DIM, 3, u, bg=CARD)
        c.text(470, 745, 'total $8,520 ≈ 14% overall', 40, MONEY, u, 'lm', 'Bold', bg=CARD)
        c.text(1450, 745, 'before Medicare levy', 28, DIM, u, 'rm', 'Regular', bg=CARD)

def s_poll(c, T, t):
    """100 dots: 49 pink (said 'a substantial amount of extra tax'), 51 green ('a small amount')."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Nearly ', INK), ('half', B2), (' got it wrong', INK)], 1)
    m1 = hl(1)
    for k in range(100):
        r, q = divmod(k, 20)
        x = 230 + q * 46; y = 330 + r * 66
        col = (B2 if k < 49 else B0) if m1 > .01 else DIM
        u = fd(t, .2 + k * .012)
        c.circ(x, y, 17, col if m1 > .01 else (70, 78, 120), u * (1 if m1 < .01 else 1))
    if m1 > .01:
        c.text(1170, 380, '49%', 92, B2, m1, 'lm', 'Bold')
        c.text(1170, 450, '"a substantial amount', 36, INK, m1, 'lm', 'Medium')
        c.text(1170, 495, 'of extra tax"', 36, INK, m1, 'lm', 'Medium')
    m2 = hl(2)
    if m2 > .01:
        c.text(1170, 620, '51%', 92, B0, m2, 'lm', 'Bold')
        c.text(1170, 690, '"a small amount" (right)', 36, INK, m2, 'lm', 'Medium')
    c.text(230, 790, 'UK poll, 2024: 3,312 people asked about a £1 raise over the 40% line', 30, DIM, fd(t, .8), 'lm', 'Regular')

def s_catch(c, T, t):
    """Left: brackets as a smooth ramp of tax (no drop). Right: a surcharge that applies to all income once you cross a line (a step)."""
    hl = lambda i: hl_(T, i)
    headline(c, [('One ', INK), ('catch', MONEY)], sw_out(T, 1))
    headline(c, [('Some extras ', INK), ('switch on', B2), (' at a line', INK)], sw_in(T, 1) * sw_out(T, 3))
    headline(c, [('Brackets alone: ', INK), ('never a loss', B0)], sw_in(T, 3))
    def axes(x0, y0, w, h, al, lab):
        c.line([(x0, y0 - h), (x0, y0), (x0 + w, y0)], DIM, 4, al)
        c.text(x0 + w / 2, y0 + 44, 'income', 30, DIM, al, w='Medium'); c.arrow(x0 + w / 2 + 70, y0 + 44, x0 + w / 2 + 130, y0 + 44, DIM, 3, al, head=10)
        c.text(x0 + w / 2, y0 - h - 30, lab, 36, INK, al, w='Bold')
    # left panel: take-home pay under brackets alone keeps rising
    al = .4 + .6 * max(hl(0), hl(3))
    axes(220, 760, 620, 380, al, 'take-home pay: brackets only')
    pts = []
    for k in range(61):
        x = k / 60; inc = x * 100
        tax = max(0, min(inc, 50) - 20) * .2 + max(0, inc - 50) * .4
        th = inc - tax
        pts.append((220 + 620 * x, 760 - 380 * th / 75))
    c.line(pts, B0, 7, al)
    # right panel: with a surcharge on all income past a line, a small drop appears
    m1 = hl(1)
    if m1 > .01:
        axes(1080, 760, 620, 380, m1, 'with a surcharge on all income')
        pts2 = []
        for k in range(61):
            x = k / 60; inc = x * 100
            tax = max(0, min(inc, 50) - 20) * .2 + max(0, inc - 50) * .4 + (.10 * inc if inc > 60 else 0)
            pts2.append((1080 + 620 * x, 760 - 380 * (inc - tax) / 75))
        for k in range(60):
            c.line([pts2[k], pts2[k + 1]], B2 if k >= 36 else B0, 7, m1)
        dx = 1080 + 620 * .6
        c.line([(dx, 760), (dx, 380)], MONEY, 3, m1 * .8)
        c.text(dx - 150, 400, 'the line', 28, MONEY, m1, w='Bold')
        c.text(1700, 804, 'illustrative', 26, DIM, m1, 'rm', 'Regular')
    m2 = hl(2)
    if m2 > .01:
        panel(c, 1110, 232, 1840, 292, m2 * (1 - hl(3)), B2)
        c.text(1475, 262, "e.g. Australia's Medicare levy surcharge", 32, INK, m2 * (1 - hl(3)), w='Bold', bg=CARD)

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', MONEY)], 1)
    cols = ((1, 'Each rate taxes', 'only the slice', 'inside its bracket', B1),
            (2, 'A raise over the line', 'is taxed only on', 'the part over it', B2),
            (3, 'Your average rate', 'is lower than', 'your top rate', MONEY))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            for k, bc in enumerate((B0, B1, B2)):
                bucket(c, x - 140 + k * 140, 520 + dy, 100, 130, (1, 1, .3)[k], bc, '', '', a, bg=CARD)
        elif ln == 2:
            bucket(c, x, 520 + dy, 150, 150, .2, B2, '', '', a, bg=CARD, extra=26)
        else:
            c.rr(x - 150, 470 + dy, x - 30, 520 + dy, 10, B2, a, bg=CARD)
            c.rr(x - 150, 400 + dy, x - 30, 520 + dy, 10, None, a, outline=B2, ow=3, bg=CARD)
            c.rr(x + 30, 490 + dy, x + 150, 520 + dy, 10, MONEY, a, bg=CARD)
            c.text(x - 90, 375 + dy, 'top', 28, B2, a, w='Bold', bg=CARD); c.text(x + 90, 455 + dy, 'average', 28, MONEY, a, w='Bold', bg=CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 38, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """Three buckets, the last one with a thin bright slice on top; kept clear of the bottom-right corner."""
    for k, (bc, fl) in enumerate(((B0, 1.0), (B1, 1.0), (B2, .0))):
        bucket(c, 1270 + k * 200, 560, 160, 300, fl, bc, ('0%', '20%', '40%')[k], '', 1, extra=40 if k == 2 else 0)

SCENES = [
 ('THE FEAR', ["A common fear: a pay rise pushes you into a higher tax bracket, and you take home less.",
               "But tax brackets don't work that way. Moving up one can't shrink your pay.",
               "Here's why, with three buckets."], s_hook),
 ('THREE BUCKETS', ["Think of your pay as water, filling a row of buckets, one after another.",
                    "The first bucket holds your first twenty thousand dollars. It's taxed at zero.",
                    "The next one holds everything from there up to fifty thousand, taxed at twenty percent.",
                    "Anything above fifty thousand spills into the last bucket, taxed at forty percent.",
                    "These rates are made up, to keep the sums easy."], s_buckets),
 ('THE RAISE', ["Say you earn fifty thousand dollars, and your boss offers a thousand-dollar raise.",
                "The fear goes like this: now you're in the forty percent bracket, so all fifty-one thousand gets taxed at forty percent.",
                "That would turn a tax bill of six thousand into twenty thousand four hundred."], s_fear),
 ('QUICK QUESTION', ["Quick question. With that raise, how much more do you actually keep? Nothing, six hundred dollars, or the full thousand?"], s_quiz),
 ('THE ANSWER', ["Six hundred dollars.",
                 "Only the extra thousand spills into the forty percent bucket. So only that thousand is taxed at forty percent.",
                 "Four hundred goes in tax. Six hundred stays with you.",
                 "Your first fifty thousand is taxed exactly the same as before."], s_answer),
 ('TWO RATES', ["So there are two rates worth knowing.",
                "Your top rate is the rate on your next dollar. Here, forty percent.",
                "Your average rate is your total tax, divided by your total pay. Here, six thousand four hundred out of fifty-one thousand. About twelve and a half percent.",
                "Real tax systems work the same way. On Australia's twenty twenty-six to twenty-seven rates, someone paid sixty thousand dollars a year has a top rate of thirty percent, but pays about fourteen percent overall, before the Medicare levy."], s_rates),
 ('NOT JUST YOU', ["If this surprised you, you're not alone.",
                   "In a twenty twenty-four UK poll of more than three thousand people, nearly half said a one pound raise just over the line would cost a substantial amount of extra tax.",
                   "The right answer was: a small amount."], s_poll),
 ('ONE CATCH', ["There is one catch.",
                "Some extras switch on or off at a set income, like certain benefits, or a surcharge worked out on all your income once you cross a line.",
                "For some people, Australia's Medicare levy surcharge works like that. So check those separately.",
                "But the brackets themselves never take back more than your raise."], s_catch),
 ('RECAP', ["Three things to keep.",
            "One: each tax rate only applies to the slice of pay inside its bracket.",
            "Two: a raise over the line is taxed only on the part over the line.",
            "Three: your average rate is lower than your top rate.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Raise + higher bracket = ', INK), ('less', B2), ('?', INK)], sw_out(T, 1), size=76)
    headline(c, [('No. ', MONEY), ("Here's why.", INK)], sw_in(T, 1), size=86)
    stairs(c, 560, 720, 1, step=270, rise=140, lit=2)
    coin(c, 560 + 135 + 540, 720 - 280 - 130 - 20 * abs(math.sin(t * 2.4)), 56)

def short_buckets(c, T, t):
    s_buckets(c, lambda i: T(0) if i == 0 else (T(1) - (0, 0, 2.4, 4.8, 0)[i] if i <= 4 else -99), t)

def short_answer(c, T, t):
    s_answer(c, lambda i: (T(1) - 99 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Can a pay rise into a higher tax bracket leave you with less money?",
                   "No. Here's why."], short_hook),
 ('BUCKETS', ["Tax brackets work like buckets that fill up in order. Each rate only applies to the money inside its own bucket.",
              "In this made-up example: zero on the first twenty thousand, twenty percent up to fifty thousand, and forty percent above that."], short_buckets),
 ('THE RAISE', ["Earn fifty thousand, and get a thousand-dollar raise. Only that extra thousand is taxed at forty percent.",
                "Four hundred goes in tax. Six hundred more stays with you."], short_answer),
 ('SO', ["So a higher bracket only ever taxes the part of your pay above the line.",
         "The brackets never take more than your raise."], card('Only the part above the line', 'is taxed more.', size=76)),
]
SHORT_HITS = [(3, 0, 0.0)]
