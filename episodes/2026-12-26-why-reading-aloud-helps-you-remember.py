"""Episode: muttering while you study is a memory trick (the production effect: reading aloud vs silently).
Sources: Forrin and MacLeod 2018, 'This time it's personal: the memory benefit of hearing oneself', Memory 26(4)
(University of Waterloo; 95 undergraduates recorded themselves reading 160 words, 75 returned two weeks later; 80 words
studied, 20 per condition: read aloud, hear self (own recording), hear other, read silently; read aloud vs read silently
hit-rate gap 12 percent, hear other vs silent 4 percent, aloud vs hear self only marginally higher, hear self beat hear other;
mouthing, writing and typing are also memory-enhancing productions). University of Waterloo news, 1 Dec 2017 ('Study finds
reading information aloud to yourself improves memory': 95 participants, four ways, reading aloud best; MacLeod: production
makes a word more distinct; active involvement; self-reference). MacLeod and Bodner 2017, 'The production effect in memory',
Current Directions in Psychological Science 26(4) (saying, writing or typing beats silent reading; speaking beats writing and
typing; mouthing works; the effect is largest when produced and silent items are mixed, much smaller between lists, absent in
between-list free recall; distinctiveness account; saying 'yes' to every item gives no benefit; mostly simple word lists).
BPS Research Digest summary (simple word lists, not course content). Bar heights other than the stated gaps are Illustrative."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Muttering While You Study Works"
VOICE, SPEED = 'am_michael', 0.94
SHORT_HOOK = "Do you mutter while you study?"           # 30 chars
HITS = [(0, 1, 0.0), (3, 2, 0.0)]                       # 'actually a memory trick'; 'reading out loud won'
THUMB = ['MUTTER WHILE', 'YOU STUDY?', 'GOOD.']
THUMB_COLS = [INK, INK, GR]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.4, (3, 1): 1.4, (3, 2): 0.4, (6, 2): 0.4}
SHORT_PAUSES = {(0, 0): 0.3}

# Colour code: your own voice / speaking = YE; reading silently = DIM; hearing = CY; the right move = GR; the catch = PK.
PAGE = (44, 52, 100); SCREEN = (10, 14, 30); SKIN = (120, 130, 180); QUIZ_BG = (40, 30, 70)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=64, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        if it is None: continue
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        j = i + 1
        while j < n and items[j] is None: j += 1
        a_out = 1.0 if j >= n else (1 - fd(T(j), 0, .25) if T(j) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=64, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def illus(c, x, y, a, anchor='rm', bg=BG):
    c.text(x, y, 'Illustrative', 22, DIM, a, anchor, w='Medium', bg=bg)

def bubble(c, x, y, txt, col, a, size=40, bg=BG, tail=1):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 60; h = size * 1.9
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, CARD, a, outline=col, ow=4, bg=bg)
    tx = x - w * .25 * tail
    poly(c, [(tx - 16, y + h / 2 - 3), (tx + 18, y + h / 2 - 3), (tx - 22 * tail, y + h / 2 + 30)], col, a, bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

# ---------- shapes ----------
def person(c, x, y, a, r=70, col=SKIN, bg=BG, talk=0.0, t=0.0, face=1):
    """Head and shoulders centred at (x, y) = head centre. talk > 0 opens the mouth in rhythm. face = 1 looks right."""
    if a <= .01: return
    c.rr(x - r * 1.35, y + r * 1.05, x + r * 1.35, y + r * 2.7, r * .75, col, a, bg=bg)
    c.circ(x, y, r, col, a, bg=bg)
    ex = x + face * r * .42
    c.circ(ex, y - r * .15, r * .1, SCREEN, a, bg=col)
    open_ = talk * (.35 + .65 * abs(math.sin(t * 9.0))) if talk > 0 else 0
    mx, my = x + face * r * .5, y + r * .38
    if open_ > .05:
        c.d.ellipse(((mx - r * .2) * c.k, (my - r * .2 * open_) * c.k, (mx + r * .2) * c.k, (my + r * .2 * open_) * c.k), fill=mix(SCREEN, a, col))
    else:
        c.line([(mx - r * .18, my), (mx + r * .18, my)], SCREEN, max(2, r * .06), a, col)

def waves(c, x, y, a, col=YE, n=3, face=1, t=0.0, s=1.0, bg=BG):
    """Sound arcs leaving a mouth at (x, y) towards the face direction."""
    if a <= .01: return
    for k in range(n):
        ph = (t * 1.4 + k / n) % 1.0
        rr_ = (20 + 70 * ph) * s
        al = a * (1 - ph) * .95
        a0, a1 = (-45, 45) if face > 0 else (135, 225)
        c.d.arc(((x - rr_) * c.k, (y - rr_) * c.k, (x + rr_) * c.k, (y + rr_) * c.k), a0, a1, fill=mix(col, al, bg), width=int(5 * s * c.k))

def book(c, x, y, w, h, a, bg=BG, lines=6, hi=None, hi_col=YE, hi_a=1.0):
    """Open book centred on (x, y). hi = index of a highlighted line on the right page (or 'all')."""
    if a <= .01: return
    c.rr(x - w / 2, y - h / 2, x - 4, y + h / 2, 14, PAGE, a, bg=bg)
    c.rr(x + 4, y - h / 2, x + w / 2, y + h / 2, 14, PAGE, a, bg=bg)
    for side in (-1, 1):
        x0 = x - w / 2 + 26 if side < 0 else x + 30
        x1 = x - 30 if side < 0 else x + w / 2 - 26
        for k in range(lines):
            yy = y - h / 2 + 34 + k * (h - 60) / max(1, lines - 1)
            ln = x1 - (x1 - x0) * (.15 if k % 3 == 2 else 0)
            col = DIM
            if side > 0 and (hi == 'all' or hi == k):
                c.rr(x0 - 8, yy - 11, ln + 8, yy + 11, 8, hi_col, a * hi_a, bg=PAGE)
                col = SCREEN
            c.line([(x0, yy), (ln, yy)], col, 6, a * (.8 if col == DIM else 1), PAGE if not (side > 0 and (hi == 'all' or hi == k)) else hi_col)

def eye(c, x, y, a, s=1.0, col=DIM, bg=BG):
    if a <= .01: return
    c.d.ellipse(((x - 46 * s) * c.k, (y - 24 * s) * c.k, (x + 46 * s) * c.k, (y + 24 * s) * c.k), outline=mix(col, a, bg), width=int(5 * s * c.k))
    c.circ(x, y, 13 * s, col, a, bg=bg)

def speaker(c, x, y, a, s=1.0, col=CY, bg=BG):
    if a <= .01: return
    c.rr(x - 34 * s, y - 16 * s, x - 12 * s, y + 16 * s, 3, col, a, bg=bg)
    poly(c, [(x - 14 * s, y - 16 * s), (x + 12 * s, y - 36 * s), (x + 12 * s, y + 36 * s), (x - 14 * s, y + 16 * s)], col, a, bg)

def recorder(c, x, y, a, s=1.0, bg=BG, t=0.0):
    """Phone with a recorded waveform."""
    if a <= .01: return
    w, h = 110 * s, 190 * s
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 18 * s, (34, 40, 78), a, outline=(90, 100, 150), ow=3, bg=bg)
    c.rr(x - w / 2 + 10 * s, y - h / 2 + 20 * s, x + w / 2 - 10 * s, y + h / 2 - 20 * s, 8, SCREEN, a, bg=(34, 40, 78))
    for k in range(9):
        hh = (10 + 30 * abs(math.sin(k * 1.7 + t * 2))) * s
        xx = x - 36 * s + k * 9 * s
        c.line([(xx, y - hh / 2), (xx, y + hh / 2)], CY, 4 * s, a, SCREEN)
    c.circ(x, y + h / 2 - 34 * s, 9 * s, PK, a, bg=SCREEN)

def mini_head(c, x, y, a, col=SKIN, r=13, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, col, a, bg=bg)
    c.rr(x - r * 1.3, y + r * 1.15, x + r * 1.3, y + r * 2.4, r * .6, col, a, bg=bg)

def pen(c, x, y, a, s=1.0, bg=BG):
    if a <= .01: return
    poly(c, [(x - 70 * s, y + 50 * s), (x + 50 * s, y - 70 * s), (x + 70 * s, y - 50 * s), (x - 50 * s, y + 70 * s)], YE, a, bg)
    poly(c, [(x - 70 * s, y + 50 * s), (x - 50 * s, y + 70 * s), (x - 88 * s, y + 88 * s)], INK, a, bg)

def keyboard(c, x, y, a, s=1.0, bg=BG):
    if a <= .01: return
    c.rr(x - 120 * s, y - 50 * s, x + 120 * s, y + 50 * s, 12, (34, 40, 78), a, bg=bg)
    for r_ in range(3):
        for k in range(8 - r_):
            kx = x - 104 * s + r_ * 12 * s + k * 27 * s; ky = y - 38 * s + r_ * 26 * s
            c.rr(kx, ky, kx + 22 * s, ky + 20 * s, 4, (110, 120, 175), a, bg=(34, 40, 78))

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Do you ', INK), ('mutter', YE), (' while you study?', INK)],
                 [('It\'s actually a ', INK), ('memory trick', GR)],
                 [('How to ', INK), ('use it properly', GR)]])
    a0 = fd(t, 0, .5)
    person(c, 700, 420, a0, 95, talk=1.0, t=t)
    waves(c, 760, 460, a0, YE, t=t, s=1.2)
    book(c, 1260, 560, 560, 330, a0, hi=2, hi_a=.35 + .65 * hl(1))
    words = ['mitochondria...', 'powerhouse...', 'of the cell...']
    k = int(t / 1.1) % 3; p = (t / 1.1) % 1.0
    al = a0 * (1 - hl(1)) * math.sin(math.pi * p)
    c.text(860 + 120 * p, 300 - 40 * p, words[k], 34, YE, al, 'lm', w='Medium')
    m1 = hl(1)
    if m1 > .01:
        c.text(1260, 790, 'the spoken line stands out', 32, YE, m1, w='Bold')
    c.check(1580, 340, 40, GR, m1, fd(T(1), .3, .6))

def s_test(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('University of Waterloo, ', INK), ('2017', CY)],
                 [('95', YE), (' students record a word list', INK)],
                 [('2 weeks later: ', INK), ('75', YE), (' come back', INK)]])
    m1, m2 = hl(1), hl(2)
    # 95 students in a grid: 19 x 5
    for i in range(95):
        r_, k = divmod(i, 19)
        x = 330 + k * 66; y = 330 + r_ * 92
        a = fd(T(1), .1 + i * .012, .3) if T(1) > -.1 else .0
        if T(0) >= 0 and T(1) < 0: a = 0.0
        gone = i >= 75
        if gone: a *= (1 - .85 * m2)
        col = SKIN if not gone else mix(SKIN, .4)
        mini_head(c, x, y, a, col if m2 < .5 or not gone else (60, 66, 110))
    c.text(960, 820, typed('Each student reads 160 words aloud into a microphone', fd(T(1), .8, 1.2)), 32, DIM, m1 * (1 - m2), w='Medium')
    if m2 > .01:
        c.rr(660, 790, 1260, 860, 35, CARD, m2, outline=YE, ow=3)
        c.text(960, 825, '75 people take the memory test', 32, YE, m2, w='Bold', bg=CARD)
    if T(0) >= 0 and T(1) < 0:
        a = fd(T(0), .2)
        c.rr(660, 380, 1260, 640, 30, CARD, a, outline=CY, ow=4)
        c.text(960, 470, 'A memory test', 60, CY, a, w='Bold', bg=CARD)
        c.text(960, 560, 'Canada, 2017', 38, INK, a, w='Medium', bg=CARD)

def ways_cards(c, T, t, ms, bg=BG, show_lab=True):
    labs = (('Read silently', DIM), ('Hear someone else', CY), ('Your own recording', CY), ('Read out loud', YE))
    for i in range(4):
        m = ms[i]
        if m <= .01: continue
        x = 300 + i * 440; dy = 30 * (1 - m)
        lab, col = labs[i]
        c.rr(x - 195, 300 + dy, x + 195, 760 + dy, 30, CARD, m, outline=col, ow=4 if i < 3 else 6, bg=bg)
        cy = 480 + dy
        if i == 0:
            book(c, x, cy + 40, 260, 140, m, bg=CARD, lines=4)
            eye(c, x, cy - 100, m, 1.0, DIM, bg=CARD)
        elif i == 1:
            person(c, x - 60, cy - 50, m, 50, col=(100, 120, 170), bg=CARD, talk=1, t=t)
            speaker(c, x + 90, cy - 10, m, 1.0, CY, bg=CARD)
            c.d.arc(((x + 30) * c.k, (cy + 40) * c.k, (x + 110) * c.k, (cy + 120) * c.k), 200, 340, fill=mix(CY, m, CARD), width=int(5 * c.k))
        elif i == 2:
            recorder(c, x, cy, m, 1.0, bg=CARD, t=t)
            c.text(x, cy + 135, 'your voice', 26, CY, m, w='Bold', bg=CARD)
        else:
            person(c, x - 40, cy - 40, m, 60, bg=CARD, talk=1, t=t)
            waves(c, x + 2, cy - 18, m, YE, t=t, s=.9, bg=CARD)
        c.text(x, 700 + dy, lab, 30, col, m, w='Bold', bg=CARD)
        if show_lab: c.text(x, 335 + dy, '20 words', 26, DIM, m, w='Medium', bg=CARD)

def s_ways(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Four ways to study ', INK), ('80 words', YE)], 1)
    ways_cards(c, T, t, [hl(0), hl(1), hl(2), hl(3)])

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Which way ', INK), ('won', YE), ('?', INK)],
                 None,
                 [('Reading ', INK), ('out loud', YE), (' won', INK)],
                 [('+12', YE), (' words remembered in every 100', INK)]])
    m2, m3 = hl(2), hl(3)
    if m2 < .01:
        a = fd(T(0), .2)
        c.rr(260, 270, 1660, 850, 40, QUIZ_BG, a, outline=PU, ow=4)
        labs = ('Read silently', 'Hear someone else', 'Hear your recording', 'Read out loud')
        for i, l in enumerate(labs):
            x = 440 + i * 347
            c.circ(x, 470, 70, CARD, a, outline=PU, ow=4, bg=QUIZ_BG)
            c.text(x, 470, '?', 70, PU, a, w='Bold', bg=CARD)
            c.text(x, 600, l, 28, INK, a, w='Bold', bg=QUIZ_BG)
        if T(1) > -.1:
            p = clamp(T(1) / 2.2)
            c.text(960, 740, 'Pause and guess', 46, YE, fd(T(1)), w='Bold', bg=QUIZ_BG)
            c.rr(660, 790, 1260, 806, 8, CARD, fd(T(1)), bg=QUIZ_BG)
            c.rr(660, 790, 660 + 600 * p, 806, 8, YE, fd(T(1)), bg=QUIZ_BG)
        return
    # bars: order from the study; only the gaps to 'read silently' are stated (aloud +12, other +4)
    base_y = 760; unit = 18
    vals = (('Read silently', 0, DIM), ('Hear someone else', 4, CY), ('Hear your recording', 9, CY), ('Read out loud', 12, YE))
    c.line([(300, base_y), (1620, base_y)], DIM, 3, m2)
    for i, (l, v, col) in enumerate(vals):
        x = 450 + i * 340
        g = fd(T(2), .1 + i * .2, .6)
        h = (110 + v * unit) * g
        c.rr(x - 90, base_y - h, x + 90, base_y, 14, col, m2 * (.6 if i < 3 else 1))
        c.text(x, base_y + 40, l, 28, col if i == 3 else INK, m2, w='Bold')
        if i == 3:
            c.text(x, base_y - h - 44, '+12 per 100', 38, YE, m3, w='Bold')
            c.text(x, base_y - h - 92, 'vs silent', 26, DIM, m3, w='Medium')
        if i == 1:
            c.text(x, base_y - h - 34, '+4', 32, CY, m3, w='Bold')
    illus(c, 1585, 735, m2 * .9, 'lm')
    c.text(960, 860, 'Forrin & MacLeod, Memory, 2018: share of studied words recognised', 24, DIM, m3, w='Medium')

def s_why(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The ', INK), ('production effect', YE)],
                 [('You ', INK), ('move', YE), (' and you ', INK), ('hear', CY)],
                 [('The word ', INK), ('stands out', YE)],
                 [('Easier to ', INK), ('find', GR), (' later', INK)]])
    m0, m1, m2, m3 = hl(0), hl(1), hl(2), hl(3)
    a = fd(t, 0, .5)
    # left: the speaker; right: a grey page of lines, one bright
    person(c, 430, 440, a, 90, talk=m1, t=t)
    if m1 > .01:
        waves(c, 485, 475, m1, YE, t=t, s=1.1)
        c.text(430, 750, 'your mouth moves', 32, YE, m1, 'mm', w='Bold')
        c.text(430, 800, 'your ears hear it', 32, CY, m1, 'mm', w='Bold')
    x0, y0, x1, y1 = 820, 280, 1560, 820
    c.rr(x0, y0, x1, y1, 24, PAGE, a)
    for k in range(10):
        yy = y0 + 50 + k * 50
        bright = (k == 4) and m2 > .01
        if bright:
            c.rr(x0 + 34, yy - 16, x1 - 34, yy + 16, 10, YE, m2, bg=PAGE)
            c.text(x0 + 60, yy, 'the word you said', 26, SCREEN, m2, 'lm', w='Bold', bg=YE)
        else:
            c.line([(x0 + 50, yy), (x1 - 50 - (80 if k % 3 == 1 else 0), yy)], DIM, 8, a * .7, PAGE)
    if m3 > .01:
        p = fd(T(3), .2, 1.4)
        mx = x1 - 120 - 420 * p * .2; my = y0 + 50 + 4 * 50 - 120 * (1 - p)
        c.circ(mx, my, 70, None, m3, outline=GR, ow=8, bg=PAGE)
        c.line([(mx + 50, my + 50), (mx + 110, my + 110)], GR, 12, m3, PAGE)
        c.check(1640, 480, 44, GR, m3, fd(T(3), .9, .5))

def s_self(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Notice the ', INK), ('order', YE)],
                 [('Hearing helps a ', INK), ('little', CY)],
                 [('Saying it yourself: ', INK), ('best', YE)]])
    m1, m2 = hl(1), hl(2)
    rows = (('Someone else reads', CY, .33, m1), ('Your own recording', CY, .7, m1), ('You say it, right now', YE, .9, m2))
    for i, (lab, col, v, m) in enumerate(rows):
        if m <= .01: continue
        y = 340 + i * 170; dx = 40 * (1 - m)
        c.rr(260 + dx, y - 60, 1660 + dx, y + 60, 30, CARD, m, outline=col, ow=4 if i < 2 else 6)
        if i == 0: speaker(c, 340 + dx, y, m, .8, CY, bg=CARD)
        elif i == 1: recorder(c, 340 + dx, y, m, .5, bg=CARD, t=t)
        else:
            person(c, 330 + dx, y - 20, m, 26, bg=CARD, talk=1, t=t)
            waves(c, 352 + dx, y - 10, m, YE, t=t, s=.45, bg=CARD)
        c.text(420 + dx, y, lab, 36, col, m, 'lm', w='Bold', bg=CARD)
        c.rr(1000 + dx, y - 14, 1600 + dx, y + 14, 14, (44, 52, 100), m, bg=CARD)
        c.rr(1000 + dx, y - 14, 1000 + dx + 600 * v * fd(T(1 if i < 2 else 2), .3 + .3 * i, .7), y + 14, 14, col, m, bg=CARD)
    if m2 > .01:
        bubble(c, 1300, 790, 'I said that!', YE, fd(T(2), 1.0, .5), 34)
    illus(c, 1660, 260, max(m1, m2) * .9)

def page(c, x, y, w, h, a, hi, hi_a=1.0, bg=BG):
    if a <= .01: return
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 20, PAGE, a, bg=bg)
    for k in range(8):
        yy = y - h / 2 + 45 + k * (h - 90) / 7
        on = hi == 'all' or hi == k
        if on:
            c.rr(x - w / 2 + 30, yy - 13, x + w / 2 - 30, yy + 13, 8, YE, a * hi_a, bg=PAGE)
        else:
            c.line([(x - w / 2 + 40, yy), (x + w / 2 - 40 - (60 if k % 3 == 1 else 0), yy)], DIM, 7, a * .7, PAGE)

def s_catch(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('But there\'s a ', INK), ('catch', PK)],
                 [('It works because it ', INK), ('stands out', YE)],
                 [('Say ', INK), ('everything', PK), ('? Nothing stands out', INK)],
                 [('Say only the ', INK), ('key parts', GR)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a = fd(t, 0, .5)
    page(c, 560, 520, 520, 520, a, 3, hi_a=m1)
    if m1 > .01:
        c.text(560, 820, 'one line said aloud', 30, YE, m1, w='Bold')
        c.check(860, 300, 40, GR, m1, fd(T(1), .4, .6))
    page(c, 1360, 520, 520, 520, m2 * (1 - m3), 'all')
    if m2 * (1 - m3) > .01:
        c.text(1360, 820, 'every line said aloud', 30, PK, m2, w='Bold')
        c.cross(1660, 300, 70, PK, fd(T(2), .5, .4) * (1 - m3))
    if m3 > .01:
        c.rr(260, 240, 1660, 880, 36, CARD, m3, outline=GR, ow=5)
        items = ('the definition', 'the date', 'the formula')
        for i, it in enumerate(items):
            g = fd(T(3), .4 + i * .45, .4)
            y = 400 + i * 150
            person(c, 520, y - 10, g * m3, 36, bg=CARD, talk=1, t=t)
            waves(c, 548, y + 4, g * m3, YE, t=t, s=.55, bg=CARD)
            c.text(640, y, it, 54, GR, g * m3, 'lm', w='Bold', bg=CARD)
            c.check(1500, y, 36, GR, g * m3, fd(T(3), .7 + i * .45, .4))

def s_quiet(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Can\'t talk? ', INK), ('Still options', GR)],
                 [('Mouth it, ', YE), ('write it, type it', INK)],
                 [('Repeating ', INK), ('"yes"', PK), (' doesn\'t count', INK)]])
    m1, m2 = hl(1), hl(2)
    a = fd(t, 0, .5)
    # library / bus: a 'shh' sign
    if m1 < .01:
        c.rr(660, 330, 1260, 760, 40, CARD, a, outline=CY, ow=4)
        c.text(960, 480, 'Shh', 120, CY, a, w='Bold', bg=CARD)
        c.text(960, 640, 'library, bus, shared room', 34, INK, a, w='Medium', bg=CARD)
    xs = (420, 960, 1500)
    for i in range(3):
        m = m1 * fd(T(1), .2 + i * .6, .4)
        if m <= .01: continue
        x = xs[i]
        c.rr(x - 230, 290, x + 230, 740, 30, CARD, m, outline=YE if i == 0 else INK, ow=4)
        if i == 0:
            person(c, x - 30, 450, m, 70, bg=CARD, talk=.6, t=t)
            c.text(x, 690, 'mouth the words', 32, YE, m, w='Bold', bg=CARD)
        elif i == 1:
            pen(c, x, 480, m, 1.0, bg=CARD)
            c.text(x, 690, 'write it', 32, INK, m, w='Bold', bg=CARD)
        else:
            keyboard(c, x, 480, m, 1.2, bg=CARD)
            c.text(x, 690, 'type it', 32, INK, m, w='Bold', bg=CARD)
        c.check(x + 170, 340, 30, GR, m, 1)
    if m1 > .01:
        c.text(960, 800, 'Speaking tends to help most', 30, DIM, m1 * (1 - m2), w='Medium')
    if m2 > .01:
        c.rr(360, 770, 1560, 870, 50, CARD, m2, outline=PK, ow=4)
        c.text(700, 820, '"yes, yes, yes"', 40, PK, m2, w='Bold', bg=CARD)
        c.cross(960, 820, 40, PK, m2)
        c.text(1290, 820, 'say the thing itself', 36, GR, m2, w='Bold', bg=CARD)

def s_honest(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('One ', INK), ('honest', CY), (' note', INK)],
                 [('A small, reliable ', INK), ('boost', GR), (', not magic', INK)]])
    m0, m1 = hl(0), hl(1)
    c.rr(300, 300, 860, 820, 30, CARD, m0, outline=CY, ow=4)
    words = ('apple', 'river', 'candle', 'ladder', 'garden', 'pencil')
    for i, w_ in enumerate(words):
        c.text(580, 380 + i * 66, w_, 40, INK, m0 * fd(T(0), .2 + i * .1, .3), w='Medium', bg=CARD)
    c.text(580, 790, 'most tests: word lists', 30, CY, m0, w='Bold', bg=CARD)
    for k in range(4):
        y = 720 - k * 80
        c.rr(1060 + k * 8, y - 34, 1460 + k * 8, y + 34, 10, (60 + k * 12, 70 + k * 10, 130), m0 * .9)
    c.text(1260, 330, 'whole textbooks?', 36, DIM, m0, w='Bold')
    c.text(1260, 380, 'less tested', 30, DIM, m0, w='Medium')
    if m1 > .01:
        c.rr(460, 840, 1460, 870, 15, (44, 52, 100), m1)
        c.rr(460, 840, 460 + 1000 * .3 * fd(T(1), .3, .8), 870, 15, GR, m1)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Say it, remember it', 'out loud beats reading silently', YE),
            (2, 'Only the key parts', 'it works because they stand out', GR),
            (3, 'No voice?', 'mouth it or write it down', CY))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 300 + (ln - 1) * 170; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 140, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 70, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1:
            person(c, 480 + dx, y + 52, a, 26, bg=CARD, talk=1, t=t); waves(c, 502 + dx, y + 62, a, YE, t=t, s=.45, bg=CARD)
        elif ln == 2: page(c, 500 + dx, y + 70, 110, 110, a, 3, bg=CARD)
        else: pen(c, 500 + dx, y + 70, a, .45, bg=CARD)
        c.text(620 + dx, y + 50, l1, 38, col, a, 'lm', w='Bold', bg=CARD)
        c.text(620 + dx, y + 98, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    person(c, 1450, 400, 1, 120, talk=1.0, t=.17)
    waves(c, 1530, 450, 1, YE, t=.3, s=1.5)
    waves(c, 1530, 450, 1, YE, t=.63, s=1.5)
    book(c, 1500, 790, 620, 230, 1, lines=4, hi=1)

SCENES = [
 ('THE MUTTERER', ["Do you mutter under your breath when you study?",
                   "It might look a bit odd. But it's actually one of the simplest memory tricks there is.",
                   "Here's what the research found, and how to use it properly."], s_hook),
 ('THE TEST', ["In 2017, psychologists at the University of Waterloo in Canada put it to the test.",
               "Ninety-five students first recorded themselves reading a long list of words out loud.",
               "Two weeks later, the seventy-five who came back took a memory test."], s_test),
 ('FOUR WAYS', ["They studied eighty of those words, twenty in each of four ways. Twenty they read silently.",
                "Twenty they heard someone else read.",
                "Twenty they heard in their own recorded voice.",
                "And twenty they read out loud, right then."], s_ways),
 ('GUESS', ["Then the test. Which way do you think worked best?",
            "Pause and guess.",
            "Reading out loud won. Reading silently came last.",
            "Out loud, they recognised about twelve more words in every hundred."], s_quiz),
 ('WHY IT WORKS', ["Researchers call this the production effect.",
                   "When you say a word, you don't just see it. Your mouth moves, and you hear your own voice.",
                   "That makes the word stand out from everything you only read, like one highlighted line on a grey page.",
                   "And when you try to remember, the words that stand out are easier to find."], s_why),
 ('YOUR OWN VOICE', ["Notice the order, too.",
                     "Hearing someone else read helped a little. Hearing your own recording helped more.",
                     "But saying it yourself, right then, came out on top. The researchers think it's partly personal: you remember that you said it."], s_self),
 ('THE CATCH', ["But there's a catch.",
                "The trick works because the spoken words stand out from the silent ones.",
                "If you read every single word out loud, nothing stands out, and the boost gets much smaller.",
                "So say out loud only the key parts: the definition, the date, the formula."], s_catch),
 ('NO VOICE?', ["In a library, or on a bus? You still have options.",
                "Even mouthing the words silently helps. So does writing or typing them, though speaking tends to help most.",
                "What doesn't help is saying the same word every time, like 'yes, yes, yes'. You have to say the thing itself."], s_quiet),
 ('HONEST NOTE', ["One honest note: most of these tests used simple word lists, not whole textbooks.",
                  "So think of it as a small, reliable boost, not magic."], s_honest),
 ('RECAP', ["Three things to remember.",
            "One: saying words out loud makes them easier to remember than reading silently.",
            "Two: it works because spoken words stand out, so say only the key parts.",
            "Three: no voice? Mouth it, or write it down.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: the mutterer (s_hook 0); line 1: 'memory trick' (s_hook 1)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else -99)), t)

def short_ways(c, T, t):
    """Line 0: the four ways appear one by one (s_ways 0-3)."""
    s_ways(c, lambda i: T(0) - [0.8, 3.6, 5.4, 7.6][i] if i < 4 else -99, t)

def short_result(c, T, t):
    """Line 0: bars, aloud wins (s_quiz 2); line 1: +12 (s_quiz 3)."""
    s_quiz(c, lambda i: (T(0) + 6 if i in (0, 1) else (T(0) if i == 2 else (T(1) if i == 3 else -99))), t)

def short_why(c, T, t):
    """Line 0: mouth and ears, the word stands out (s_why 1-2); line 1: easier to find (s_why 3)."""
    s_why(c, lambda i: (T(0) + 3 if i == 0 else (T(0) - .2 if i == 1 else (T(0) - 2.4 if i == 2 else (T(1) if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('THE MUTTERER', ["Do you mutter under your breath when you study?",
                   "Good. That's actually a memory trick."], short_hook),
 ('FOUR WAYS', ["Psychologists had students learn words four ways: reading silently, hearing someone else, hearing their own recording, and reading out loud. Then came a memory test."], short_ways),
 ('THE RESULT', ["Reading out loud won, and reading silently came last.",
                 "They recognised about twelve more words in every hundred than when they read silently."], short_result),
 ('WHY', ["Saying a word makes it stand out from everything you only read. Your mouth moves, and you hear yourself.",
          "So later, it's easier to find."], short_why),
 ('SO', ["So when you study, say the key parts out loud.",
         "Not every word. Just the parts you need, so they stand out."], card('Say the key parts out loud.', 'Not every word.', size=76)),
]
SHORT_HITS = [(4, 0, 0.0)]
