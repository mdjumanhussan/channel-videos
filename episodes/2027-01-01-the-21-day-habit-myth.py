"""Episode: the 21-day habit rule is a myth (where the number came from, what the measurements show, what helps a habit form).
Sources: Lally, van Jaarsveld, Potts and Wardle, 'How are habits formed: Modelling habit formation in the real world',
European Journal of Social Psychology (online 2009; core.ac.uk/download/70653523.pdf): 96 people took part, 82 gave enough
data, a curve fitted 39 well; one daily eating, drinking or exercise behaviour tied to a daily cue (e.g. 'eating a piece of fruit
with lunch', 'drinking a bottle of water with lunch', 'running for 15 minutes before dinner'); 84 days of daily self-reported
automaticity; automaticity rose quickly then levelled off; median 66 days to reach 95% of the plateau, range 18 to 254 days
(254 is a model forecast past day 84); exercise medians looked longer (91 vs 65 and 59 days) but the difference was not
significant; 'a missed opportunity did not materially affect the habit formation process'.
UCL news, 4 Aug 2009 (66 days on average; missing one opportunity did not significantly affect it; very inconsistent people did
not form habits). UCL Health Behaviour Research Centre blog, 29 Jun 2012, 'Busting the 21 days habit formation myth' (Maxwell
Maltz, Psycho-Cybernetics, 1960: about 21 days for patients to adjust to a new appearance; habit = automatic action triggered
by a situation where it has been repeated; context-dependent repetition; the 21-day figure is unfounded). Scientific American,
'How Long Does It Really Take to Form a Habit?' (no formal experiment verified Maltz's 21 days). Caltech news, 17 Apr 2023, on
Buyalskaya, Ho, Milkman, Li, Duckworth and Camerer, PNAS ('no magic number': more than 30,000 gym-goers over four years, gym
habit about six months on average; more than 3,000 hospital workers, handwashing a few weeks; 69% more likely to go on the
same days of the week; time since the last visit mattered for 76%).
The curve's exact shape and the gym/handwashing bar lengths are drawings for teaching, labelled Illustrative."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "The 21-Day Habit Rule Is a Myth"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Does a habit really take 21 days?"     # 33 chars
HITS = [(0, 1, 0.0), (4, 1, 0.0), (8, 1, 0.0)]       # 66 days reveal; the median on the curve; the answer
THUMB = ['21 DAYS?', 'TRY 66.']                       # 3 words, number-led (new layout for the channel)
THUMB_COLS = [PK, GR]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.3, (0, 1): 0.4, (4, 1): 0.4, (8, 1): 0.3}
SHORT_PAUSES = {(0, 1): 0.3, (2, 0): 0.2}
CAPTION_FIXES = {
    'Twenty-one': '21', 'twenty-one': '21', 'sixty-six': '66', 'Sixty-six': '66', 'Ninety-six': '96', 'ninety-six': '96',
    'two hundred and fifty-four': '254', 'eighteen': '18', 'fifteen-minute': '15-minute', 'fifteen': '15', 'thirty thousand': '30,000',
    'three thousand': '3,000', 'nineteen sixty': '1960', 'twelve': '12', 'two thousand and nine': '2009',
    'twenty twenty-three': '2023',
}

# Colour code: the myth / 21 = PK; measured result / 66 = GR; time and days = CY; cue = YE; big data = PU.
OR = (255, 150, 60); SKIN = (230, 190, 160); GRASS = (40, 90, 60)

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

def lerp(p, q, f): return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)

# ---------- shapes ----------
def calendar(c, x, y, a, filled=0, total=21, cols=7, cell=62, col=PK, mark=None, bg=BG, title=''):
    """Grid of day squares centred on (x, y); the first `filled` get a tick; `mark` = day number circled."""
    if a <= .01: return
    rows = (total + cols - 1) // cols
    w = cols * cell; h = rows * cell
    x0, y0 = x - w / 2, y - h / 2
    c.rr(x0 - 24, y0 - 70, x0 + w + 24, y0 + h + 24, 26, CARD, a, outline=(60, 70, 120), ow=3, bg=bg)
    c.rr(x0 - 24, y0 - 70, x0 + w + 24, y0 - 20, 26, col, a, bg=bg)
    if title: c.text(x, y0 - 45, title, 28, BG, a, w='Bold', bg=col)
    for d in range(total):
        r, k = divmod(d, cols)
        cx, cy = x0 + k * cell + cell / 2, y0 + r * cell + cell / 2
        on = d < filled
        c.rr(cx - cell * .42, cy - cell * .42, cx + cell * .42, cy + cell * .42, 8, mix(col, .25, CARD) if on else (36, 42, 80), a, bg=CARD)
        if on: c.check(cx, cy, cell * .38, col, a)
        else: c.text(cx, cy, str(d + 1), int(cell * .34), DIM, a, w='Medium', bg=(36, 42, 80))
        if mark == d + 1: c.circ(cx, cy, cell * .55, None, a, outline=YE, ow=4, bg=CARD)

def face(c, x, y, s, a, bg=BG, smile=0.0):
    if a <= .01: return
    c.circ(x, y, 90 * s, SKIN, a, bg=bg)
    c.circ(x - 32 * s, y - 15 * s, 9 * s, BG, a, bg=SKIN); c.circ(x + 32 * s, y - 15 * s, 9 * s, BG, a, bg=SKIN)
    k = 18 * s * smile
    c.line([(x - 34 * s, y + 35 * s), (x, y + 35 * s + k), (x + 34 * s, y + 35 * s)], (150, 70, 70), 6 * s, a, SKIN)
    c.rr(x - 6 * s, y - 2 * s, x + 6 * s, y + 18 * s, 4, (205, 160, 130), a, bg=SKIN)

def mirror(c, x, y, s, a, bg=BG, smile=0.0):
    if a <= .01: return
    c.rr(x - 150 * s, y - 200 * s, x + 150 * s, y + 200 * s, 150 * s, (70, 80, 120), a, bg=bg)
    c.rr(x - 132 * s, y - 182 * s, x + 132 * s, y + 182 * s, 132 * s, (30, 44, 80), a, bg=(70, 80, 120))
    face(c, x, y - 10 * s, s, a, (30, 44, 80), smile)
    c.line([(x + 60 * s, y - 150 * s), (x + 100 * s, y - 100 * s)], (120, 150, 220), 5, a * .7, (30, 44, 80))

def book(c, x, y, a, bg=BG, label='1960'):
    if a <= .01: return
    c.rr(x - 120, y - 160, x + 120, y + 160, 14, (120, 60, 70), a, bg=bg)
    c.rr(x - 100, y - 150, x + 110, y + 150, 10, (150, 80, 90), a, bg=(120, 60, 70))
    c.text(x + 5, y - 60, 'SELF-HELP', 30, INK, a, w='Bold', bg=(150, 80, 90))
    c.line([(x - 60, y - 20), (x + 70, y - 20)], INK, 3, a, (150, 80, 90))
    c.text(x + 5, y + 50, label, 52, YE, a, w='Bold', bg=(150, 80, 90))

def apple(c, x, y, s, a, bg=BG):
    if a <= .01: return
    c.circ(x - 22 * s, y, 44 * s, (230, 70, 80), a, bg=bg); c.circ(x + 22 * s, y, 44 * s, (230, 70, 80), a, bg=bg)
    c.line([(x, y - 40 * s), (x + 8 * s, y - 70 * s)], (120, 80, 50), 6 * s, a, bg)
    c.rr(x + 10 * s, y - 72 * s, x + 44 * s, y - 56 * s, 8 * s, GR, a, bg=bg)

def bottle(c, x, y, s, a, bg=BG):
    if a <= .01: return
    c.rr(x - 20 * s, y - 90 * s, x + 20 * s, y - 64 * s, 6 * s, CY, a, bg=bg)
    c.rr(x - 36 * s, y - 66 * s, x + 36 * s, y + 70 * s, 18 * s, (120, 190, 240), a, bg=bg)
    c.rr(x - 30 * s, y - 10 * s, x + 30 * s, y + 64 * s, 14 * s, (60, 140, 220), a, bg=(120, 190, 240))

def shoe(c, x, y, s, a, bg=BG):
    if a <= .01: return
    c.rr(x - 70 * s, y - 10 * s, x + 70 * s, y + 30 * s, 16 * s, INK, a, bg=bg)
    c.rr(x - 70 * s, y - 50 * s, x + 10 * s, y + 10 * s, 24 * s, OR, a, bg=bg)
    c.rr(x - 10 * s, y - 20 * s, x + 62 * s, y + 12 * s, 16 * s, OR, a, bg=bg)
    for k in range(3): c.line([(x - 50 * s + k * 18 * s, y - 40 * s), (x - 40 * s + k * 18 * s, y - 24 * s)], INK, 3, a, OR)

def person(c, x, y, s, a, col=CY, bg=BG):
    if a <= .01: return
    c.circ(x, y - 22 * s, 13 * s, col, a, bg=bg)
    c.rr(x - 16 * s, y - 6 * s, x + 16 * s, y + 30 * s, 12 * s, col, a, bg=bg)

def curve_pts(x0, y0, w, h, dmax, k=1 / 22.0, upto=None):
    pts = []
    n = 120
    for j in range(n + 1):
        d = dmax * j / n
        if upto is not None and d > upto: break
        pts.append((x0 + w * d / dmax, y0 - h * (1 - math.exp(-k * d))))
    return pts

def chart(c, a, prog=1.0, mark66=0.0, dip=0.0, you21=0.0, x0=360, y0=780, w=1200, h=470, dmax=120):
    """Automaticity vs days: rises fast, then levels off. Illustrative shape; 66 marked where the curve nears its plateau."""
    if a <= .01: return
    c.line([(x0, y0), (x0 + w, y0)], DIM, 4, a); c.line([(x0, y0), (x0, y0 - h - 30)], DIM, 4, a)
    small(c, x0 + w / 2, y0 + 72, 'days of doing it', a, DIM, size=28)
    c.text(x0 - 30, y0 - h / 2, 'automatic', 28, DIM, a, 'rm', w='Medium')
    for dd in (0, 30, 60, 90, 120):
        xx = x0 + w * dd / dmax; c.line([(xx, y0), (xx, y0 + 12)], DIM, 3, a); small(c, xx, y0 + 30, str(dd), a, DIM, size=22)
    pts = curve_pts(x0, y0, w, h, dmax, upto=dmax * prog)
    if dip > .01 and len(pts) > 40:
        # one missed day: a tiny notch near day 30 that recovers right away
        jx = x0 + w * 30 / dmax
        pts = [(px, py + (14 * dip if abs(px - jx) < 6 else 0)) for px, py in pts]
    c.line(pts, GR, 7, a)
    c.line([(x0, y0 - h), (x0 + w, y0 - h)], mix(GR, .35), 2, a)
    small(c, x0 + w - 90, y0 - h - 22, 'plateau', a, GR, size=24)
    small(c, x0 + w - 110, y0 - 30, 'Illustrative curve shape', a, DIM, size=22)
    if mark66 > .01:
        xx = x0 + w * 66 / dmax; yy = y0 - h * (1 - math.exp(-66 / 22.0))
        c.line([(xx, y0), (xx, yy)], GR, 4, a * mark66)
        c.circ(xx, yy, 16, GR, a * mark66)
        pill(c, xx, yy - 64, '66 days', GR, a * mark66, 34)
    if you21 > .01:
        xx = x0 + w * 21 / dmax; yy = y0 - h * (1 - math.exp(-21 / 22.0))
        c.circ(xx, yy, 16, PK, a * you21)
        pill(c, xx + 40, yy - 70, 'day 21: still climbing', PK, a * you21, 30)

# ---------- scenes ----------
def s_hook(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('It takes ', INK), ('21 days', PK), (' to build a habit. Right?', INK)],
                     [('Measured: the typical answer was ', INK), ('66 days', GR)],
                     [('For some people, ', INK), ('much longer', CY)],
                     [('So where did ', INK), ('21', PK), (' come from? And ', INK), ('what works', YE), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        filled = int(21 * clamp(T(0) / 3.0)) if T(0) > -.1 else 0
        calendar(c, 960, 560, a0, filled, 21, 7, 78, PK, title='THE 21-DAY RULE')
        return
    if m2 < .01:
        calendar(c, 560, 560, m1 * (1 - .4 * m1), 21, 21, 7, 54, PK, title='21 DAYS')
        c.cross(560, 560, 260, PK, m1 * fd(T(1), .3, .3) * .8)
        n = int(66 * fd(T(1), .4, 1.6))
        c.text(1300, 520, str(n), 220, GR, m1, w='Bold')
        small(c, 1300, 680, 'days, typical result', m1, INK, size=38)
        return
    if m3 < .01:
        lo, hi = 330, 1590
        f = lambda d: lo + (hi - lo) * d / 260
        c.line([(lo, 560), (hi, 560)], DIM, 6, m2)
        for d, col, lab in ((18, CY, '18'), (66, GR, '66'), (254, CY, '254')):
            aa = m2 * fd(T(2), {18: .2, 66: 0, 254: .8}[d], .4)
            c.circ(f(d), 560, 22 if d == 66 else 16, col, aa)
            c.text(f(d), 500, lab, 54, col, aa, w='Bold')
        c.rr(f(18), 600, f(18) + (f(254) - f(18)) * fd(T(2), .4, 1.2), 620, 8, mix(CY, .5), m2)
        small(c, 960, 680, 'days, from fastest to slowest', m2, INK, size=32)
        return
    c.text(700, 540, '21', 240, PK, m3, w='Bold')
    c.text(960, 540, '?', 160, YE, m3 * fd(T(3), .3, .3), w='Bold')
    c.text(1250, 540, '66', 240, GR, m3, w='Bold')

def s_origin(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('1960: a self-help book by a ', INK), ('plastic surgeon', PK)],
                     [('His patients took about ', INK), ('21 days', PK), (' to get used to a new face', INK)],
                     [('Getting used to a change ', INK), ('isn\'t', YE), (' building a habit', INK)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        book(c, 760, 540, a0)
        small(c, 760, 760, 'Maxwell Maltz, Psycho-Cybernetics', a0, INK, size=30)
        c.circ(1220, 460, 70, SKIN, a0 * fd(T(0), .8, .4)); c.rr(1150, 530, 1290, 680, 40, (230, 240, 255), a0 * fd(T(0), .8, .4))
        small(c, 1220, 720, 'surgeon', a0 * fd(T(0), .8, .4), DIM, size=28)
        return
    if m2 < .01:
        sm = fd(T(1), 1.0, 2.0)
        mirror(c, 620, 540, 1.1, m1, smile=-.6 + 1.6 * sm)
        days = int(1 + 20 * clamp((T(1) - .3) / 2.6))
        calendar(c, 1260, 560, m1, days, 21, 7, 58, PK, title='getting used to it')
        return
    c.rr(330, 360, 870, 720, 30, CARD, m2, outline=PK, ow=4)
    c.text(600, 420, 'getting used to it', 38, PK, m2, w='Bold', bg=CARD)
    mirror(c, 600, 580, .55, m2, CARD, 1.0)
    c.text(960, 540, '≠', 120, YE, m2 * fd(T(2), .3, .3), w='Bold')
    c.rr(1050, 360, 1590, 720, 30, CARD, m2 * fd(T(2), .5, .4), outline=GR, ow=4)
    c.text(1320, 420, 'a new habit', 38, GR, m2 * fd(T(2), .5, .4), w='Bold', bg=CARD)
    shoe(c, 1320, 590, 1.4, m2 * fd(T(2), .5, .4), CARD)
    pill(c, 960, 820, 'and nobody had tested the 21 days', PK, m2 * fd(T(2), 1.6, .4), 30)

def s_habit(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('A habit = something you do ', INK), ('without thinking', GR)],
                     [('Set off by a ', INK), ('cue', YE), (': a place or moment you repeat it in', INK)],
                     [('Sit in the car. ', YE), ('Reach for the seatbelt.', GR)]], size=60)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        c.circ(960, 520, 190, CARD, a0, outline=GR, ow=5)
        for k in range(3):
            ph = (t * .5 + k / 3) % 1
            c.circ(960 + 110 * math.cos(ph * 6.283), 520 + 110 * math.sin(ph * 6.283), 18, GR, a0)
        c.text(960, 520, 'auto', 60, GR, a0, w='Bold', bg=CARD)
        small(c, 960, 770, 'no willpower, no remembering', a0, INK, size=34)
        return
    cue_txt = 'sit in the car' if m2 > .01 else 'a place or moment'
    act_txt = 'seatbelt on' if m2 > .01 else 'done on autopilot'
    c.rr(300, 400, 820, 660, 36, CARD, m1, outline=YE, ow=5)
    c.text(560, 470, 'CUE', 40, YE, m1, w='Bold', bg=CARD)
    c.text(560, 570, cue_txt, 44, INK, m1, w='Bold', bg=CARD)
    c.arrow(850, 530, 1070, 530, YE, 7, m1 * fd(T(1), .5, .4), 26)
    c.rr(1100, 400, 1620, 660, 36, CARD, m1 * fd(T(1), .8, .4), outline=GR, ow=5)
    c.text(1360, 470, 'HABIT', 40, GR, m1 * fd(T(1), .8, .4), w='Bold', bg=CARD)
    c.text(1360, 570, act_txt, 44, INK, m1 * fd(T(1), .8, .4), w='Bold', bg=CARD)
    if m2 > .01:
        c.check(1560, 430, 40, GR, m2, fd(T(2), 1.0, .6))
        small(c, 960, 760, 'the moment does the remembering', m2 * fd(T(2), 1.2, .4), YE, size=34)

def s_test(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('2009: ', INK), ('University College London', CY), (' tests it', INK)],
                     [('96 volunteers', CY), (', one new daily habit, tied to a ', INK), ('daily moment', YE)],
                     [('Fruit with lunch. Water with lunch. ', INK), ('A 15-minute run', OR), (' before dinner', INK)],
                     [('Every day for ', INK), ('12 weeks', CY), (': how automatic did it feel?', INK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m2 < .01:
        n = 96 if m1 > .01 else 0
        shown = int(96 * fd(T(1), .2, 1.8)) if m1 > .01 else 0
        if m1 < .01:
            c.text(960, 470, 'Does a habit take 21 days?', 64, INK, a0, w='Bold')
            pill(c, 960, 600, 'let\'s measure it', CY, a0 * fd(T(0), .8, .4), 36)
            return
        for k in range(shown):
            r, q = divmod(k, 16)
            person(c, 480 + q * 64, 330 + r * 76, 1.1, m1, CY)
        c.text(960, 840, f'{shown} people', 40, CY, m1, w='Bold')
        return
    if m3 < .01:
        items = ((apple, 520, 'fruit with lunch', GR), (bottle, 960, 'water with lunch', CY), (shoe, 1400, 'run before dinner', OR))
        for k, (fn, x, lab, col) in enumerate(items):
            aa = m2 * fd(T(2), k * 1.1, .4)
            c.rr(x - 190, 350, x + 190, 760, 34, CARD, aa, outline=col, ow=4)
            fn(c, x, 520, 1.5, aa, CARD)
            c.text(x, 700, lab, 34, col, aa, w='Bold', bg=CARD)
        return
    days = int(84 * clamp(T(3) / 3.2))
    calendar(c, 760, 560, m3, days, 84, 14, 40, CY, title='84 days')
    c.rr(1300, 380, 1660, 720, 30, CARD, m3, outline=GR, ow=3)
    c.text(1480, 430, 'feels automatic?', 30, GR, m3, w='Bold', bg=CARD)
    lvl = 1 - math.exp(-days / 22.0)
    for k in range(7):
        on = k < int(1 + 6 * lvl)
        c.rr(1350 + k * 44, 640 - k * 26, 1384 + k * 44, 660, 6, GR if on else (40, 48, 86), m3, bg=CARD)
    small(c, 1480, 690, 'rated every day', m3, DIM, CARD, 24)

def s_curve(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('It rose ', INK), ('fast', GR), (', then ', INK), ('levelled off', GR)],
                     [('The middle person: ', INK), ('66 days', GR), (' to get near the top', INK)],
                     [('Fastest: ', INK), ('18 days', CY), ('. Slowest, predicted: ', INK), ('254', CY)],
                     [('Runs looked slower than water, ', INK), ('but the study was small', DIM)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m2 < .01:
        chart(c, a0, fd(T(0), .2, 3.0), mark66=m1)
        return
    if m3 < .01:
        lo, hi = 330, 1590
        f = lambda d: lo + (hi - lo) * d / 260
        c.line([(lo, 520), (hi, 520)], DIM, 6, m2)
        for d in (0, 50, 100, 150, 200, 250):
            c.line([(f(d), 520), (f(d), 540)], DIM, 3, m2); small(c, f(d), 570, str(d), m2, DIM, size=24)
        for d, col, lab, dl in ((18, CY, 'fastest: 18', .2), (66, GR, 'middle: 66', 0), (254, CY, 'slowest: 254', .9)):
            aa = m2 * fd(T(2), dl, .4)
            c.circ(f(d), 520, 22 if d == 66 else 16, col, aa)
            c.text(f(d), 450, lab, 40, col, aa, w='Bold')
        small(c, 960, 660, 'days, across the people the model fitted well', m2, INK, size=30)
        small(c, f(254), 610, '(beyond the 12 weeks: a forecast)', m2 * fd(T(2), 1.2, .4), DIM, size=24)
        return
    for k, (fn, lab, val, col) in enumerate(((bottle, 'drinking', 59, CY), (apple, 'eating', 65, GR), (shoe, 'exercise', 91, OR))):
        y = 380 + k * 150
        fn(c, 420, y + 10, .75, m3)
        c.text(520, y, lab, 36, col, m3, 'lm', w='Bold')
        c.rr(760, y - 24, 760 + 8 * val * fd(T(3), .2 + k * .2, .8), y + 24, 12, col, m3)
        c.text(780 + 8 * val, y, f'{val} days', 34, INK, m3 * fd(T(3), 1.0 + k * .2, .3), 'lm', w='Bold')
    pill(c, 960, 820, 'difference not statistically clear', DIM, m3 * fd(T(3), 1.6, .4), 28)
    small(c, 960, 280, 'median days per group', m3, DIM, size=26)

def s_miss(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Good news: missing ', INK), ('one day', PK), (' barely set people back', INK)],
                     [('Like a path across grass: ', INK), ('skip one walk', PK), (', the path is still there', INK)],
                     [('But ', INK), ('very inconsistent', PK), (' people never formed the habit', INK)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        chart(c, a0, 1.0, dip=fd(T(0), .6, .4), x0=420, w=1080, h=420)
        jx = 420 + 1080 * 30 / 120
        pill(c, jx, 420, 'missed day', PK, a0 * fd(T(0), .8, .4), 28)
        return
    gy = 560
    c.rr(240, 360, 1680, 760, 40, GRASS, (m1 if m2 < .01 else m1 * (1 - m2)) * .9)
    if m2 < .01:
        steps = int(16 * clamp(T(1) / 2.6)) + 1
        c.line([(320, gy), (1610, gy)], (110, 95, 70), 30, m1 * .5, GRASS)
        for k in range(min(steps, 16)):
            x = 320 + k * 86
            if k == 9: continue
            c.rr(x - 26, gy - 20 + (12 if k % 2 else -12), x + 26, gy + 20 + (12 if k % 2 else -12), 14, (150, 130, 90), m1, bg=GRASS)
        if steps > 9: small(c, 320 + 9 * 86, gy - 90, 'skipped', m1, PK, GRASS, 28)
        return
    for k in range(16):
        if k % 3: continue
        x = 320 + k * 86
        c.rr(x - 26, gy - 20, x + 26, gy + 20, 14, (150, 130, 90), m2 * .6)
    c.text(960, 470, 'no path forms', 52, PK, m2, w='Bold')
    small(c, 960, 680, 'a step here and there is not enough', m2, INK, size=32)

def s_gym(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('2023: machine learning on ', INK), ('30,000+ gym-goers', PU), (', 4 years', INK)],
                     [('A gym habit: about ', INK), ('6 months', PU), (' on average', INK)],
                     [('Handwashing, 3,000+ hospital workers: ', INK), ('a few weeks', CY)],
                     [('There is ', INK), ('no magic number', YE)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        n = int(30000 * fd(T(0), .3, 2.2))
        c.text(960, 470, f'{n:,}' + ('+' if n >= 30000 else ''), 150, PU, a0, w='Bold')
        small(c, 960, 590, 'gym members, check-in records', a0, INK, size=36)
        for k in range(24):
            person(c, 400 + k * 48, 720, 1.0, a0 * fd(T(0), .5 + k * .04, .3), PU)
        return
    if m3 > .01:
        c.text(960, 540, 'no magic number', 110, YE, m3, w='Bold')
        for k, d in enumerate((18, 21, 66, 180)):
            c.text(420 + k * 360, 740, str(d), 60, DIM, m3 * fd(T(3), .4 + k * .15, .3), w='Bold')
        return
    x0, y0 = 460, 820
    c.line([(x0, y0), (1660, y0)], DIM, 4, m1)
    for mo in range(7):
        xx = x0 + mo * 190; c.line([(xx, y0), (xx, y0 + 12)], DIM, 3, m1); small(c, xx, y0 + 34, f'{mo} mo', m1, DIM, size=22)
    c.text(420, 450, 'gym', 44, PU, m1, 'rm', w='Bold')
    c.rr(x0, 420, x0 + 190 * 6 * fd(T(1), .2, 1.4), 480, 14, PU, m1)
    c.text(x0 + 190 * 6 + 20, 450, '~6 months', 36, INK, m1 * fd(T(1), 1.4, .3), 'lm', w='Bold')
    if m2 > .01:
        c.text(420, 620, 'handwashing', 44, CY, m2, 'rm', w='Bold')
        c.rr(x0, 590, x0 + 190 * .7 * fd(T(2), .2, .6), 650, 14, CY, m2)
        c.text(x0 + 190 * .7 + 20, 620, 'a few weeks', 36, INK, m2 * fd(T(2), .7, .3), 'lm', w='Bold')
    small(c, 1350, 300, 'Illustrative bar lengths', m1, DIM)

def s_help(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('What helps: repeat it in the ', INK), ('same situation', YE)],
                     [('Tie it to something you ', INK), ('already do', YE)],
                     [('Gym-goers: ', INK), ('same weekdays', PU), ('; ', INK), ('long gaps', PK), (' weakened it', INK)]], size=60)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        for k in range(5):
            x = 360 + k * 300; aa = a0 * fd(T(0), .2 + k * .3, .3)
            c.rr(x - 120, 400, x + 120, 700, 28, CARD, aa, outline=YE, ow=3)
            c.text(x, 450, ('Mon', 'Tue', 'Wed', 'Thu', 'Fri')[k], 34, YE, aa, w='Bold', bg=CARD)
            bottle(c, x, 590, .9, aa, CARD)
        small(c, 960, 790, 'same moment, same place, every day', a0, INK, size=34)
        return
    if m2 < .01:
        rows = (('after breakfast', 'read 2 pages'), ('with lunch', 'a glass of water'), ('get home', 'shoes on, 10-minute walk'))
        for k, (a_, b_) in enumerate(rows):
            y = 380 + k * 150; aa = m1 * fd(T(1), .2 + k * .7, .4)
            c.rr(300, y - 52, 820, y + 52, 26, CARD, aa, outline=YE, ow=3)
            c.text(560, y, a_, 38, YE, aa, w='Bold', bg=CARD)
            c.arrow(840, y, 1020, y, DIM, 5, aa, 18)
            c.rr(1040, y - 52, 1640, y + 52, 26, CARD, aa, outline=GR, ow=3)
            c.text(1340, y, b_, 36, GR, aa, w='Bold', bg=CARD)
        small(c, 960, 830, 'examples', m1, DIM, size=26)
        return
    c.rr(300, 330, 900, 760, 34, CARD, m2, outline=PU, ow=4)
    c.text(600, 400, 'same days of the week', 34, PU, m2, w='Bold', bg=CARD)
    c.text(600, 540, '69%', 120, PU, m2, w='Bold', bg=CARD)
    small(c, 600, 650, 'of gym-goers went more on', m2, INK, CARD, 28)
    small(c, 600, 690, 'the same weekdays', m2, INK, CARD, 28)
    aa = m2 * fd(T(2), 1.4, .4)
    c.rr(1020, 330, 1620, 760, 34, CARD, aa, outline=PK, ow=4)
    c.text(1320, 400, 'time since last visit', 34, PK, aa, w='Bold', bg=CARD)
    c.text(1320, 540, '76%', 120, PK, aa, w='Bold', bg=CARD)
    small(c, 1320, 650, 'of gym-goers: the longer', aa, INK, CARD, 28)
    small(c, 1320, 690, 'the gap, the weaker the habit', aa, INK, CARD, 28)

def s_answer(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('So how long does a habit take? ', INK), ('Not 21 days', PK)],
                     [('Often ', INK), ('around two months', GR), (', sometimes far more', INK)],
                     [('Still hard in week three? ', INK), ("You haven't failed", YE)]], size=60)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        calendar(c, 960, 560, a0, 21, 21, 7, 74, PK, title='21 DAYS')
        c.cross(960, 560, 300, PK, a0 * fd(T(0), 1.2, .3) * .8)
        return
    chart(c, m1, 1.0, mark66=m1, you21=m2)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    rows = ((1, 'The 21-day rule came from an observation', 'a surgeon\'s patients, not an experiment', PK),
            (2, 'Typical habit in the UCL study: 66 days', 'the fastest 18, the slowest about 254', GR),
            (3, 'Same cue, every day', 'and one missed day won\'t undo it', YE))
    for ln, l1, l2, col in rows:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: c.text(480 + dx, y + 72, '21', 46, PK, a, w='Bold', bg=CARD)
        elif ln == 2: c.text(480 + dx, y + 72, '66', 46, GR, a, w='Bold', bg=CARD)
        else: c.check(480 + dx, y + 72, 34, YE, a)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    calendar(c, 1500, 560, 1, 21, 21, 7, 74, PK, title='21 DAYS')
    c.cross(1500, 560, 300, PK, .9)

SCENES = [
 ('THE MYTH', ["Twenty-one days. That's how long it takes to build a habit. Or so the saying goes.",
               "When researchers actually measured it, the typical answer was sixty-six days.",
               "And for some people, much longer.",
               "So where did twenty-one come from? And what actually makes a habit stick?"], s_hook),
 ('THE ORIGIN', ["It goes back to a nineteen sixty self-help book by a plastic surgeon, Maxwell Maltz.",
                 "He noticed his patients took about twenty-one days to get used to their new faces.",
                 "But getting used to a change isn't building a habit. And nobody had tested it."], s_origin),
 ('WHAT A HABIT IS', ["To a psychologist, a habit is something you do automatically, without having to think.",
                      "It's set off by a cue: a place or moment where you've done it many times.",
                      "You sit in the car, and your hand reaches for the seatbelt."], s_habit),
 ('THE TEST', ["In two thousand and nine, a team at University College London put it to the test.",
               "Ninety-six volunteers each picked one new daily habit, tied to a moment in their day.",
               "Fruit with lunch. Water with lunch. A fifteen-minute run before dinner.",
               "Every day for twelve weeks, they rated how automatic it felt."], s_test),
 ('THE CURVE', ["It got automatic quickly at first, then levelled off.",
                "For the middle person, it took sixty-six days to get close to the top.",
                "The fastest took eighteen days. For the slowest, the model predicted two hundred and fifty-four.",
                "Runs looked slower than water, but the study was too small to be sure."], s_curve),
 ('MISSING A DAY', ["Good news: missing one day didn't really set people back.",
                    "Think of a path across a lawn. Skip one walk, and the path is still there.",
                    "But people who were very inconsistent never formed the habit at all."], s_miss),
 ('BIGGER DATA', ["A twenty twenty-three study used machine learning on over thirty thousand gym-goers, across four years.",
                  "A gym habit took about six months to form, on average.",
                  "Handwashing, among more than three thousand hospital workers, took just a few weeks.",
                  "There's no magic number."], s_gym),
 ('WHAT HELPS', ["What helps is repeating it in the same situation, every day.",
                 "So tie the new thing to something you already do, like breakfast, lunch, or getting home.",
                 "In the gym study, most people stuck to the same weekdays, and long gaps weakened the habit."], s_help),
 ('THE ANSWER', ["So how long does a habit take? Not twenty-one days.",
                 "Often around two months, sometimes far more.",
                 "Still hard in week three? You haven't failed. You're still climbing the curve."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: the twenty-one day rule came from a surgeon's observation, not an experiment.",
            "Two: in the U C L study, the typical habit took sixty-six days.",
            "Three: repeat it with the same cue every day, and don't panic over one missed day.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]
CAPTION_FIXES.update({'U C L': 'UCL'})

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: the 21-day calendar fills (s_hook 0); line 1: 66 replaces it (s_hook 1)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else -99)), t, hd=False)
    headline(c, [('They say a habit takes ', INK), ('21 days', PK)], fd(T(0), 0, .3) * (1 - hl_(T, 1)))
    headline(c, [('Measured: not ', INK), ('21', PK), ('. Try ', INK), ('66', GR)], hl_(T, 1))

def short_test(c, T, t):
    """Line 0: 96 people (s_test 1); line 1: the three habits (s_test 2)."""
    s_test(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else -99))), t, hd=False)
    headline(c, [('96 people', CY), (' each picked one ', INK), ('daily habit', YE)], fd(T(0), 0, .3) * (1 - hl_(T, 1)))
    headline(c, [('And rated how ', INK), ('automatic', GR), (' it felt, every day', INK)], hl_(T, 1))

def short_result(c, T, t):
    """Line 0: the 18 / 66 / 254 range (s_curve 2); line 1: a missed day barely dents the curve (s_miss 0)."""
    if T(1) < -.05:
        s_curve(c, lambda i: (T(0) + 4 if i in (0, 1) else (T(0) if i == 2 else -99)), t, hd=False)
        headline(c, [('Typical: ', INK), ('66 days', GR), ('. Range: ', INK), ('18 to 254', CY)], fd(T(0), 0, .3))
    else:
        s_miss(c, lambda i: (T(1) if i == 0 else -99), t, hd=False)
        headline(c, [('Missing ', INK), ('one day', PK), (' barely mattered', INK)], fd(T(1), 0, .3))

def short_help(c, T, t):
    """Line 0: same cue every day (s_help 1)."""
    s_help(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else -99)), t, hd=False)
    headline(c, [('What helps: the ', INK), ('same cue', YE), (' every day', INK)], fd(T(0), 0, .3))

SHORT_SCENES = [
 ('THE MYTH', ["They say it takes twenty-one days to build a habit.",
               "Researchers measured it. It's not twenty-one."], short_hook),
 ('THE TEST', ["Ninety-six people each picked one new daily habit, like a bottle of water with lunch.",
               "Every day, they rated how automatic it felt."], short_test),
 ('THE RESULT', ["The typical habit took sixty-six days. The fastest, eighteen. The slowest was predicted at two hundred and fifty-four.",
                 "And missing one day didn't really set anyone back."], short_result),
 ('WHAT HELPS', ["What helps is the same cue every day, like right after breakfast, so the moment itself does the remembering, not your willpower."], short_help),
 ('SO', ["So a habit usually takes about two months, not three weeks.",
         "If it's still hard on day twenty-one, don't quit. Keep going."], card('Not 21 days.', 'Typically about 66.', size=80)),
]
SHORT_HITS = [(4, 0, 0.0)]
