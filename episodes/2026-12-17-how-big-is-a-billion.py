"""Episode: how big is a billion? Feel it in seconds.
Sources: Nautilus, 'How to Understand Extreme Numbers' (Landy, Silbert and Goldin 2013, Cognitive Science 37(5):775-799:
about 35 percent of people treat 'million', 'billion' and 'trillion' as equally spaced; writing out zeros or using powers
of ten does not help much; Steven Strogatz: '1 million seconds is nearly 12 days, whereas 1 billion seconds is almost
32 years'). NPR, 3 Jan 2024, 'Why the brain struggles with big numbers' (on a line from one thousand to one billion,
roughly 50 percent of people in a number line study put one million somewhere in the middle; the answer is much closer
to one thousand since there are one thousand millions in one billion). Metropolitan Museum of Art essay 'The Origins of
Writing' (earliest writing from Uruk, southern Mesopotamia, later fourth millennium BC, about 3200-3000 BC).
Our arithmetic: 1,000,000 s / 86,400 = 11.57 days; 1e9 s / (86,400 x 365.2425) = 31.69 years (31 years 8 months);
1e12 s = 31,689 years; 31,700 / 5,200 = about 6.1; one million on a 1,000-to-1e9 line sits 0.1 percent of the way along."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Big Is a Billion?'
VOICE, SPEED = 'am_michael', 0.9
SHORT_HOOK = 'How long is a billion seconds?'            # 30 chars
HITS = [(0, 2, 0.0), (6, 0, 0.0), (4, 1, 0.0)]           # "Almost thirty two years", "Right at the start", trillion
THUMB = ['A BILLION', 'SECONDS =', '32 YEARS']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 1.2, (5, 0): 3.4}
SHORT_PAUSES = {(0, 0): 0.4}
QZ = 8.5                                                 # length of the quiz line (set from tl.json after audio)

# Colour code: MILLION cyan, BILLION yellow, TRILLION pink; time and calendars green; the quiz dark plum.
MIL, BIL, TRI, TIME = CY, YE, PK, GR
QUIZ = (48, 26, 60); DARK = (8, 10, 22)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=74):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=74, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def fmt(n): return f'{int(n):,}'

# ---------- shapes ----------
def clock(c, x, y, r, t, a=1.0, col=INK, speed=1.0, bg=BG):
    """A round clock whose second hand ticks once a second."""
    if a <= .01: return
    c.circ(x, y, r, CARD, a, outline=col, ow=6, bg=bg)
    for k in range(12):
        q = k * math.pi / 6
        c.line([(x + r * .8 * math.cos(q), y + r * .8 * math.sin(q)), (x + r * .92 * math.cos(q), y + r * .92 * math.sin(q))], DIM, 4, a, CARD)
    q = -math.pi / 2 + 2 * math.pi * (int(t * speed) % 60) / 60
    c.line([(x, y), (x + r * .78 * math.cos(q), y + r * .78 * math.sin(q))], PK, 5, a, CARD)
    c.line([(x, y), (x + r * .5 * math.cos(-math.pi / 3), y + r * .5 * math.sin(-math.pi / 3))], INK, 8, a, CARD)
    c.circ(x, y, 9, INK, a, bg=CARD)

def counter(c, x, y, val, col, a, size=96, unit=' seconds', w=1100, bg=BG):
    if a <= .01: return
    c.rr(x - w / 2, y - size * .85, x + w / 2, y + size * .85, 28, CARD, a, outline=col, ow=4, bg=bg)
    c.text(x, y, fmt(val) + unit, size, col, a, w='Bold', bg=CARD)

def baby(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y - s * .6, s * .42, (240, 200, 170), a, bg=bg)
    c.rr(x - s * .5, y - s * .2, x + s * .5, y + s * .6, s * .3, (150, 200, 255), a, bg=bg)

def person(c, x, y, s, a=1.0, col=INK, bg=BG):
    if a <= .01: return
    c.circ(x, y - s * 1.1, s * .32, (240, 200, 170), a, bg=bg)
    c.rr(x - s * .38, y - s * .72, x + s * .38, y + s * .2, s * .2, col, a, bg=bg)
    c.line([(x - s * .18, y + s * .2), (x - s * .2, y + s * .8)], col, s * .18, a, bg)
    c.line([(x + s * .18, y + s * .2), (x + s * .2, y + s * .8)], col, s * .18, a, bg)

def tablet(c, x, y, a=1.0, bg=BG):
    """A small clay tablet with wedge marks: early writing."""
    if a <= .01: return
    c.rr(x - 55, y - 70, x + 55, y + 70, 18, (190, 150, 105), a, bg=bg)
    for r in range(4):
        for k in range(3):
            px, py = x - 30 + k * 30, y - 45 + r * 30
            c.line([(px - 8, py), (px + 8, py - 6)], (110, 80, 50), 5, a, (190, 150, 105))

def numline(c, x0, x1, y, a, labels=True, bg=BG):
    if a <= .01: return
    c.line([(x0, y), (x1, y)], INK, 6, a, bg)
    for xx in (x0, x1): c.line([(xx, y - 22), (xx, y + 22)], INK, 6, a, bg)
    if labels:
        c.text(x0, y + 60, '1 thousand', 30, INK, a, w='Bold', bg=bg)
        c.text(x1, y + 60, '1 billion', 30, BIL, a, w='Bold', bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Counter: a million seconds = 11.6 days; a billion seconds = ? ... almost 32 years."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A ', INK), ('million', MIL), (' seconds', INK)],
                 [('A ', INK), ('billion', BIL), (' seconds = ', INK), ('?', BIL)],
                 [('A ', INK), ('billion', BIL), (' seconds = ', INK), ('almost 32 years', BIL)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    clock(c, 330, 520, 150, t, a0)
    v = 1e6 * fd(T(0), .2, 1.6) if m1 < .01 else 1e9 * min(1.0, fd(T(1), 0, 1.6))
    counter(c, 1130, 420, v, MIL if m1 < .01 else BIL, a0, size=80, w=1060)
    tag(c, 1130, 640, 'about 11 and a half days', TIME, a0 * fd(T(0), 1.8) * (1 - m1), size=44)
    if m1 > .01 and m2 < .01:
        c.text(1130, 660, '?', 140, BIL, m1 * (.6 + .4 * math.sin(t * 4)), w='Bold')
    if m2 > .01:
        tag(c, 1130, 650, 'almost 32 YEARS', BIL, m2, size=64)
        c.text(1130, 790, 'not 32 days', 34, DIM, m2 * fd(T(2), 1.0), w='Medium')

def s_sound(c, T, t):
    """MILLION vs BILLION (one letter apart); then a grid of 1,000 squares: a billion, with one cyan square = a million."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Million', MIL), (' and ', INK), ('billion', BIL), (': one letter apart', INK)],
                 [('A ', INK), ('billion', BIL), (' = a thousand ', INK), ('millions', MIL)],
                 [('Your brain ', INK), ('squashes', PK), (' big numbers together', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        for k, (w, col) in enumerate((('MILLION', MIL), ('BILLION', BIL))):
            y = 420 + k * 220; a = a0 * fd(T(0), .2 + k * .4)
            x = 960 - c.tw(w, 150, 'Bold') / 2
            c.text(x, y, w[0], 150, col, a, 'lm', 'Bold'); c.text(x + c.tw(w[0], 150, 'Bold'), y, w[1:], 150, INK, a, 'lm', 'Bold')
            c.rr(x - 14, y - 100, x + c.tw(w[0], 150, 'Bold') + 14, y + 100, 18, None, a * fd(T(0), 1.6), outline=col, ow=5)
    if m1 > .01:
        cols, rows, s = 50, 20, 26
        gx0 = 960 - cols * s / 2; gy0 = 300
        n_on = int(1000 * fd(T(1), .3, 2.0))
        for i in range(1000):
            r, k = divmod(i, cols)
            if i >= n_on and i: continue
            col = MIL if i == 0 else BIL
            c.rr(gx0 + k * s + 2, gy0 + r * s + 2, gx0 + (k + 1) * s - 2, gy0 + (r + 1) * s - 2, 3, col, m1 * (1 if i == 0 else .75))
        gx1, gy1 = gx0 + cols * s, gy0 + rows * s
        c.text(gx0, gy1 + 44, 'one square = a million', 32, MIL, m1, 'lm', 'Bold')
        c.text(gx1, gy1 + 44, '1,000 squares = a billion', 32, BIL, m1 * fd(T(1), 2.0), 'rm', 'Bold')
        if m2 > .01:
            c.circ(gx0 + s / 2, gy0 + s / 2, 40 + 8 * math.sin(t * 4), None, m2, outline=PK, ow=6)

def s_million(c, T, t):
    """A ticking clock and a two-week calendar strip that fills to 11.6 days: a holiday."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('One tick ', INK), ('every second', TIME)],
                 [('A ', INK), ('million', MIL), (' ticks = a holiday', INK)],
                 [('Easy', MIL), (' to picture', INK)]])
    m1 = hl(1)
    a0 = fd(T(0), 0, .5)
    clock(c, 960 - 560 * m1, 520, 170 - 40 * m1, t, a0)
    if m1 > .01:
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] * 2
        x0, y0, cw = 640, 380, 150
        fill = 11.57 * fd(T(1), .3, 3.0)
        for i, dname in enumerate(days):
            r, k = divmod(i, 7); x = x0 + k * cw; y = y0 + r * 190
            c.rr(x, y, x + cw - 14, y + 160, 16, CARD, m1, outline=DIM, ow=2)
            f = clamp(fill - i)
            if f > .01: c.rr(x, y, x + (cw - 14) * f, y + 160, 16, MIL, m1 * .85, bg=CARD)
            c.text(x + (cw - 14) / 2, y + 40, dname, 30, DARK if f > .4 else INK, m1, w='Bold', bg=MIL if f > .4 else CARD)
        c.text(x0 + 4, y0 - 40, 'leave Monday', 30, TIME, m1, 'lm', 'Bold')
        c.text(x0 + 4 * cw + (cw - 14) / 2, y0 + 190 + 200, 'back Friday of next week', 30, TIME, m1 * fd(T(1), 3.0), w='Bold')
        c.text(1640, 820, '11.6 days', 44, MIL, m1 * fd(T(1), 3.0), w='Bold')

def s_billion(c, T, t):
    """The same clock started on a baby's birthday; a life bar fills to 31 years 8 months; x1,000."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Now a ', INK), ('billion', BIL), (' ticks', INK)],
                 [('Born today: a billion seconds old at ', INK), ('31', BIL)],
                 [('Same clock. ', INK), ('A thousand times', BIL), (' longer', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    clock(c, 250, 470, 110, t * 30, a0)
    x0, x1, y = 460, 1700, 560
    if m1 > .01:
        p = fd(T(1), .4, 4.0)
        c.rr(x0, y - 36, x1, y + 36, 36, CARD, m1, outline=DIM, ow=2)
        if p > .01: c.rr(x0, y - 36, x0 + (x1 - x0) * p, y + 36, 36, BIL, m1 * .9, bg=CARD)
        for yr in (0, 10, 20, 30):
            xx = x0 + (x1 - x0) * yr / 31.69
            c.line([(xx, y + 44), (xx, y + 64)], DIM, 3, m1); c.text(xx, y + 92, f'{yr} yrs', 26, DIM, m1, w='Medium')
        baby(c, x0, y - 110, 80, m1)
        if p > .97:
            person(c, x1, y - 90, 70, m1 * fd(T(1), 4.3))
            tag(c, x1 - 120, y + 190, '31 years, 8 months', BIL, m1 * fd(T(1), 4.4), size=40)
    if m2 > .01:
        mx = x0 + (x1 - x0) * 11.57 / (31.69 * 365.25)
        c.line([(mx, y - 60), (mx, y + 60)], MIL, 6, m2)
        c.arrow(mx + 200, y - 150, mx + 14, y - 70, MIL, 5, m2, 20)
        c.text(mx + 210, y - 170, 'a million seconds: this sliver', 30, MIL, m2, 'lm', 'Bold')

def s_trillion(c, T, t):
    """A long time arrow back 31,700 years; writing (~5,000 years ago) sits near today."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A ', INK), ('trillion', TRI), (' = a thousand billions', INK)],
                 [('A ', INK), ('trillion', TRI), (' seconds = ', INK), ('31,700 years', TRI)],
                 [('Writing: about ', INK), ('5,000', TIME), (' years old', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    x0, x1, y = 200, 1720, 560
    p = fd(T(1), .2, 2.5) if m1 > .01 else 0
    c.line([(x1, y), (x1 - (x1 - x0) * p, y)], TRI, 10, m1)
    c.text(x1, y + 64, 'today', 32, INK, m1, w='Bold')
    c.line([(x1, y - 30), (x1, y + 30)], INK, 6, m1)
    if a0 > .01 and m1 < .01:
        for k in range(3):
            c.text(560 + k * 400, 420, 'x1,000', 60, BIL, a0 * fd(T(0), .3 + k * .3), w='Bold')
        c.text(560, 560, 'million', 44, MIL, a0, w='Bold'); c.text(960, 560, 'billion', 44, BIL, a0, w='Bold'); c.text(1360, 560, 'trillion', 44, TRI, a0 * fd(T(0), .9), w='Bold')
    if m1 > .01:
        if p > .97:
            c.line([(x0, y - 30), (x0, y + 30)], TRI, 6, m1)
            c.text(x0, y + 64, '31,700 years ago', 32, TRI, m1, w='Bold')
        for k in range(0, 31, 5):
            xx = x1 - (x1 - x0) * k * 1000 / 31690
            if k and xx > x0 + 60: c.text(xx, y - 40, f'{k},000', 22, DIM, m1 * fd(T(1), 2.0), w='Medium')
    if m2 > .01:
        wx = x1 - (x1 - x0) * 5200 / 31690
        c.line([(wx, y - 30), (wx, y + 30)], TIME, 6, m2)
        tablet(c, wx, y - 160, m2)
        c.text(wx, y + 110, 'first writing', 30, TIME, m2, w='Bold')
        c.rr(x0, y + 160, wx, y + 200, 20, TRI, m2 * fd(T(2), 1.2) * .5)
        c.text((x0 + wx) / 2, y + 250, 'more than 6 times further back', 34, TRI, m2 * fd(T(2), 1.4), w='Bold')

def s_quiz(c, T, t):
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Where does ', INK), ('1 million', MIL), (' go?', INK)], 1, size=70, bg=QUIZ)
    numline(c, 260, 1660, 470, fd(t, .2), bg=QUIZ)
    for k, (lab, xx) in enumerate((('A: near the middle', 700), ('B: near the start', 1220))):
        c.rr(xx - 230, 610, xx + 230, 720, 30, CARD, fd(t, .6 + k * .4), outline=MIL, ow=4, bg=QUIZ)
        c.text(xx, 665, lab, 40, INK, fd(t, .6 + k * .4), w='Bold', bg=CARD)
    c.text(960, 380, '?', 90, MIL, fd(t, .4) * (.6 + .4 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_answer(c, T, t):
    """The million marker drops at 0.1 percent of the line; a zoom shows it; a ghost marker in the middle is crossed out."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('B: ', MIL), ('right at the start', INK)],
                 [('A thousandth', MIL), (' of the way along', INK)],
                 [('About ', INK), ('half of people', PK), (' guess the middle', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    x0, x1, y = 260, 1660, 470
    numline(c, x0, x1, y, a0)
    mx = x0 + (x1 - x0) * (1e6 - 1e3) / (1e9 - 1e3)
    drop = fd(T(0), .2, .6)
    py = y - 260 + 200 * drop
    c.d.polygon([((mx - 26) * c.k, (py - 40) * c.k), ((mx + 26) * c.k, (py - 40) * c.k), (mx * c.k, (py + 4) * c.k)], fill=mix(MIL, a0 * fd(T(0), .1, .3)))
    c.line([(mx, py), (mx, y)], MIL, 6, a0 * drop)
    c.text(mx + 36, py - 40, '1 million', 40, MIL, a0 * drop, 'lm', 'Bold')
    if m1 > .01:
        zx, zy, r = 560, 720, 120
        c.line([(mx, y + 20), (zx - r * .7, zy - r * .7)], DIM, 3, m1)
        c.circ(zx, zy, r, CARD, m1, outline=MIL, ow=5)
        c.line([(zx - r + 20, zy), (zx + r - 20, zy)], INK, 5, m1, CARD)
        c.line([(zx - r + 20, zy - 20), (zx - r + 20, zy + 20)], INK, 5, m1, CARD)
        c.line([(zx - r + 56, zy - 30), (zx - r + 56, zy + 30)], MIL, 6, m1, CARD)
        c.text(zx + r + 30, zy, '0.1% along: thinner than this line', 34, MIL, m1, 'lm', 'Bold')
    if m2 > .01:
        gx = (x0 + x1) / 2
        c.line([(gx, y - 120), (gx, y - 30)], PK, 6, m2 * .7)
        c.text(gx, y - 150, 'common guess', 30, PK, m2 * .8, w='Bold')
        c.cross(gx, y - 75, 60, PK, m2 * fd(T(2), 1.2))

def s_money(c, T, t):
    """One dollar a second: coins drop; a million dollars in under 12 days, a billion in almost 32 years."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('This matters for ', INK), ('money', TIME)],
                 [('$1', TIME), (' every second, day and night', INK)],
                 [('$1 million', MIL), (': 12 days.  ', INK), ('$1 billion', BIL), (': 32 years', INK)],
                 [('Not a small step. ', INK), ('x1,000', BIL)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    if m2 < .01:
        for k in range(7):                                   # coins falling into a jar, one a second
            ph = (t + k / 7 * 7) % 1.0
            if m1 > .01: c.circ(960 + (k - 3) * 30, 320 + ph * 280, 34, TIME, m1 * (1 - ph), outline=(30, 120, 70), ow=4)
        c.rr(820, 560, 1100, 820, 40, CARD, a0, outline=TIME, ow=6)
        c.text(960, 690, '$', 120, TIME, a0, w='Bold', bg=CARD)
        clock(c, 520, 620, 110, t, a0 * m1)
    else:
        for k, (lab, when, col, frac) in enumerate((('$1 million', 'under 12 days', MIL, 11.57 / (31.69 * 365.25)), ('$1 billion', 'almost 32 years', BIL, 1.0))):
            y = 420 + k * 230; a = m2 * fd(T(2), .2 + k * 1.6)
            c.text(300, y, lab, 48, col, a, 'lm', 'Bold')
            c.rr(680, y - 34, 1700, y + 34, 34, CARD, a, outline=DIM, ow=2)
            w = max(14, 1020 * frac * fd(T(2), .4 + k * 1.6, 1.4))
            c.rr(680, y - 34, 680 + w, y + 34, 34, col, a, bg=CARD)
            c.text(1700, y + 70, when, 32, col, a, 'rm', 'Bold')
        if m3 > .01: tag(c, 960, 820, 'a thousand times longer', BIL, m3, size=40)

def s_trick(c, T, t):
    """Zeros crossed out; then number -> time cards for a million, a billion and a trillion."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The trick: ', INK), ('turn it into time', TIME)],
                 [('Counting zeros ', INK), ("doesn't help much", PK)],
                 [('A familiar scale ', INK), ('does', TIME)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    rows = (('1 million s', '12 days', MIL), ('1 billion s', '32 years', BIL), ('1 trillion s', '32,000 years', TRI))
    if m1 > .01 and m2 < .01:
        z = '1,000,000,000,000'
        c.text(960, 480, z, 96, INK, m1, w='Bold')
        c.cross(960, 480, 320, PK, m1 * fd(T(1), 1.0))
        return
    a = a0 if m1 < .01 else m2
    for k, (num, tm, col) in enumerate(rows):
        y = 380 + k * 160; ak = a * fd(T(0) if m1 < .01 else T(2), .3 + k * .4)
        c.rr(360, y - 56, 860, y + 56, 28, CARD, ak, outline=col, ow=4)
        c.text(610, y, num, 44, col, ak, w='Bold', bg=CARD)
        c.arrow(900, y, 1040, y, INK, 6, ak, 22)
        c.text(1090, y, 'almost ' + tm if k else 'about ' + tm, 48, TIME, ak, 'lm', 'Bold')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'A billion is', 'a thousand', 'millions', BIL),
            (2, 'A million seconds:', 'about 12 days', 'A billion: 32 years', MIL),
            (3, 'To feel a big', 'number, turn it', 'into time', TIME))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            for i in range(60):
                r, k = divmod(i, 12)
                c.rr(x - 150 + k * 25, 400 + r * 25 + dy, x - 128 + k * 25, 422 + r * 25 + dy, 3, MIL if i == 0 else BIL, a * (1 if i == 0 else .7), bg=CARD)
        elif ln == 2:
            clock(c, x, 490 + dy, 90, t, a, bg=CARD)
        else:
            c.text(x - 90, 490 + dy, '1B', 56, INK, a, w='Bold', bg=CARD)
            c.arrow(x - 20, 490 + dy, x + 50, 490 + dy, INK, 5, a, 16)
            clock(c, x + 120, 490 + dy, 56, t, a, bg=CARD)
        c.text(x, 640 + dy, l1, 38, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 36, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 36, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big clock with a yellow life bar under it."""
    clock(c, 1540, 400, 230, 17, col=YE)
    c.rr(1230, 700, 1850, 760, 30, CARD, outline=DIM, ow=3)
    c.rr(1230, 700, 1850, 760, 30, YE)

SCENES = [
 ('A BILLION SECONDS', ["A million seconds is about eleven and a half days.",
                        "So how long is a billion seconds? Make a guess.",
                        "Almost thirty two years."], s_hook),
 ('ONE LETTER APART', ["Million and billion sound almost the same. They're one letter apart.",
                       "But a billion is a thousand millions.",
                       "And our brains tend to squash huge numbers together, so the gap feels much smaller than it is."], s_sound),
 ('A MILLION', ["Let's feel it. Picture a clock, ticking once every second.",
                "A million ticks is a holiday. Leave on a Monday, and you're back on the Friday of the next week.",
                "Easy to picture."], s_million),
 ('A BILLION', ["Now a billion ticks.",
                "Start the clock the day a baby is born. It reaches a billion seconds when they're about thirty one years and eight months old.",
                "Same clock. Same ticking. Just a thousand times longer."], s_billion),
 ('A TRILLION', ["And a trillion is a thousand billions.",
                 "A trillion seconds is about thirty one thousand, seven hundred years.",
                 "People first wrote things down about five thousand years ago. A trillion seconds goes back more than six times further."], s_trillion),
 ('QUICK QUESTION', ["Quick question. On a line from one thousand to one billion, where does one million go? Near the middle, or near the start?"], s_quiz),
 ('THE ANSWER', ["Right at the start.",
                 "Just one thousandth of the way along. Thinner than the line itself.",
                 "In number line studies, about half of people put it near the middle."], s_answer),
 ('MONEY', ["This matters for money.",
            "Say you got one dollar every second, day and night.",
            "You'd have a million dollars in under twelve days. A billion would take almost thirty two years.",
            "So when million and billion come up together, that's not a small step. It's a thousand times."], s_money),
 ('THE TRICK', ["Here's the trick. Turn big numbers into time.",
                "Writing out all the zeros doesn't help much.",
                "But a familiar scale does. A million seconds, twelve days. A billion, thirty two years. A trillion, thirty two thousand years."], s_trick),
 ('RECAP', ["Three things to remember.",
            "One: a billion isn't a bit more than a million. It's a thousand millions.",
            "Two: a million seconds is about twelve days. A billion seconds is almost thirty two years.",
            "Three: to feel a big number, turn it into time.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: a million seconds = 11.6 days, then the billion question (s_hook lines 0-1)."""
    s_hook(c, lambda i: (T(0) + .5 if i == 0 else (T(0) - 3.0 if i == 1 else -99)), t)

def short_grid(c, T, t):
    """Line 0: one letter apart; line 1: the 1,000-square grid (s_sound)."""
    s_sound(c, lambda i: (T(0) + .5 if i == 0 else (T(1) if i == 1 else -99)), t)

def short_life(c, T, t):
    """Line 0: the life bar to 31 years 8 months (s_billion line 1); line 1: the trillion arrow (s_trillion line 1)."""
    if T(1) < 0:
        s_billion(c, lambda i: (T(0) + 1.5 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_trillion(c, lambda i: (T(1) + 2 if i == 0 else (T(1) if i == 1 else -99)), t)

def short_so(c, T, t):
    """Line 0: the answer (white + yellow); line 1: the tip (green)."""
    a0 = fd(T(0)); c.text(960, 360 + 24 * (1 - a0), 'A billion seconds:', 84, INK, a0, w='Bold')
    c.text(960, 500 + 24 * (1 - a0), 'almost 32 years', 110, YE, a0 * fd(T(0), .3), w='Bold')
    a1 = fd(T(1)); c.text(960, 690 + 24 * (1 - a1), 'Turn big numbers into time', 64, GR, a1, w='Bold')

SHORT_SCENES = [
 ('THE QUESTION', ["A million seconds is about eleven and a half days. So how long is a billion seconds? Take a guess."], short_q),
 ('HOW', ["Million and billion sound almost the same. One letter apart.",
          "But a billion is a thousand millions. Picture a thousand squares. A million is just one of them."], short_grid),
 ('IN TIME', ["Start a clock the day a baby is born. It hits a billion seconds when they're about thirty one years and eight months old.",
              "And a trillion seconds? About thirty one thousand, seven hundred years. Longer than all of written history."], short_life),
 ('SO', ["So a billion seconds is almost thirty two years, not thirty two days.",
         "To feel any big number, turn it into time. That's the trick."], short_so),
]
SHORT_HITS = [(3, 0, 0.0)]
