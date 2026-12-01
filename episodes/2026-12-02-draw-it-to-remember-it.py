"""Episode: Draw It. You'll Remember More. (the drawing effect: Wammes, Meade and Fernandes 2016, seven experiments; 40 s per word,
a tone-sorting filler, 60 s free recall, often more than twice as many drawn words; skill does not matter, 4 s drawings still help;
beats writing, imagining and viewing pictures; meaning + seeing + movement; science terms; older adults; lab caveat)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why Drawing Helps You Remember'              # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Draw it or write it: which sticks?'            # headline on the vertical Short
HITS = [(0, 2, 0.0), (3, 2, 0.0)]                            # "more than twice as many", the side-by-side reveal
THUMB = ['DRAW IT.', "DON'T", 'COPY IT.']
THUMB_COLS = [YE, CY, PU]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.1
PAUSES = {(0, 1): 0.4, (3, 1): 0.9, (4, 0): 3.4, (6, 3): 0.4}
SHORT_PAUSES = {(2, 0): 0.3}
CAPTION_FIXES = {'forty': '40', 'sixty': '60'}

# Colour code kept in every scene:
# written / copied words purple, drawing yellow, meaning pink, seeing cyan, movement green.
WR = PU; DR = YE; MEAN = PK; SEE = CY; MOVE = GR
PAPER = (238, 232, 214); PAPER2 = (214, 206, 184); LEAD = (40, 36, 52)
WR_P = (100, 62, 200); DR_P = (176, 118, 0); PK_P = (200, 40, 95)   # darker versions for ink on paper
QUIZ = (54, 30, 22)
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
def stroke(c, pts, p, col, w, a, bg=BG):
    """Draw the first fraction p of a polyline (a pen line being drawn)."""
    if a <= .01 or p <= 0 or len(pts) < 2: return
    L = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    goal = sum(L) * clamp(p); out = [pts[0]]
    for i, l in enumerate(L):
        if goal >= l: out.append(pts[i + 1]); goal -= l
        else:
            u = goal / l if l else 0
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u)); break
    c.line(out, col, w, a, bg=bg)
    return out[-1]

def apple_pts(x, y, r, wob=0.06, seed=1):
    """A hand-drawn apple outline: a gently wobbly circle with a dip at the top."""
    pts = []
    for k in range(49):
        ang = -math.pi / 2 + k / 48 * 2 * math.pi
        d = min(k, 48 - k) / 48 * 2 * math.pi
        rr = r * (1 + wob * math.sin(ang * 3 + seed) + wob * .6 * math.sin(ang * 5 + seed * 2) - .2 * math.exp(-(d / .38) ** 2))
        pts.append((x + rr * math.cos(ang) * 1.06, y + rr * math.sin(ang)))
    return pts

def apple(c, x, y, r, p, a, col=LEAD, w=7, bg=PAPER, seed=1, wob=0.06):
    """Doodled apple: outline, then stem, then leaf, drawn in order as p goes 0 -> 1."""
    stroke(c, apple_pts(x, y, r, wob, seed), p / .7, col, w, a, bg)
    stroke(c, [(x, y - r * .8), (x + r * .08, y - r * 1.15)], (p - .7) / .12, col, w, a, bg)
    leaf = [(x + r * .08, y - r * 1.05), (x + r * .4, y - r * 1.25), (x + r * .55, y - r * 1.05), (x + r * .25, y - r * .95), (x + r * .08, y - r * 1.05)]
    stroke(c, leaf, (p - .82) / .18, col, w, a, bg)

def pencil(c, x, y, s, a, ang=-.9, bg=PAPER):
    """A pencil whose tip is at (x, y)."""
    if a <= .01: return
    dx, dy = math.cos(ang), math.sin(ang); nx, ny = -dy, dx
    def P(u, v): return ((x + dx * u * s + nx * v * s) * c.k, (y + dy * u * s + ny * v * s) * c.k)
    c.d.polygon([P(40, -14), P(200, -14), P(200, 14), P(40, 14)], fill=mix(YE, a, bg))
    c.d.polygon([P(200, -14), P(230, -14), P(230, 14), P(200, 14)], fill=mix(PK, a, bg))
    c.d.polygon([P(0, 0), P(40, -14), P(40, 14)], fill=mix((230, 196, 150), a, bg))
    c.d.polygon([P(0, 0), P(13, -5), P(13, 5)], fill=mix(LEAD, a, bg))

def paper(c, x0, y0, x1, y1, a, label=None, col=INK, bg=BG):
    if a <= .01: return
    c.rr(x0, y0, x1, y1, 22, PAPER, a, bg=bg)
    if label: c.text((x0 + x1) / 2, y0 - 40, label, 46, col, a, w='Bold', bg=bg)

def written(c, x, y, word, n, p, a, size=40, bg=PAPER):
    """The same word copied out n times, appearing line by line."""
    for k in range(n):
        q = clamp(p * n - k)
        c.text(x, y + k * (size + 14), typed(word, q), size, WR_P, a, 'lm', 'SemiBold', bg=bg)

def note(c, x, y, s, a, col=SEE, bg=BG):
    """A musical note."""
    if a <= .01: return
    c.circ(x, y, 18 * s, col, a, bg=bg)
    c.line([(x + 16 * s, y), (x + 16 * s, y - 70 * s), (x + 44 * s, y - 52 * s)], col, 6 * s, a, bg=bg)

def ring(c, x, y, r, frac, col, a, label=None, bg=BG):
    """A countdown ring: frac of the circle left."""
    if a <= .01: return
    c.circ(x, y, r, None, a * .35, outline=DIM, ow=8, bg=bg)
    n = max(2, int(60 * clamp(frac)))
    pts = [(x + r * math.cos(-math.pi / 2 + 2 * math.pi * frac * k / (n - 1)), y + r * math.sin(-math.pi / 2 + 2 * math.pi * frac * k / (n - 1))) for k in range(n)]
    if frac > .01: c.line(pts, col, 10, a, bg=bg)
    if label: c.text(x, y, label, int(r * .62), INK, a, w='Bold', bg=bg)

def card_word(c, x, y, word, a, col=INK, w=300, bg=BG):
    if a <= .01: return
    c.rr(x - w / 2, y - 60, x + w / 2, y + 60, 24, CARD, a, outline=(70, 80, 130), ow=3, bg=bg)
    c.text(x, y, word, 54, col, a, w='Bold', bg=CARD)

def truck(c, x, y, s, p, a, col=LEAD, bg=PAPER):
    pts = [(x - 90 * s, y + 30 * s), (x - 90 * s, y - 40 * s), (x + 20 * s, y - 40 * s), (x + 20 * s, y - 10 * s), (x + 60 * s, y - 10 * s),
           (x + 85 * s, y + 10 * s), (x + 85 * s, y + 30 * s), (x - 90 * s, y + 30 * s)]
    stroke(c, pts, p / .7, col, 5, a, bg)
    if p > .7:
        q = fd((p - .7) / .3, 0, 1)
        for wx in (-55, 50): c.circ(x + wx * s, y + 34 * s, 16 * s, None, a * q, outline=col, ow=5, bg=bg)

def pear(c, x, y, s, p, a, col=LEAD, bg=PAPER):
    pts = []
    for k in range(41):
        ang = -math.pi / 2 + k / 40 * 2 * math.pi
        top = (math.sin(ang) < 0)
        rx = (28 if top else 46) * s * (1 + .05 * math.sin(k * 2.3)); ry = (52 if top else 42) * s
        pts.append((x + rx * math.cos(ang), y + 10 * s + ry * math.sin(ang)))
    stroke(c, pts, p / .85, col, 5, a, bg)
    stroke(c, [(x, y - 42 * s), (x + 6 * s, y - 62 * s)], (p - .85) / .15, col, 5, a, bg)

def pile(c, x, y, n, col, a, t, lab, bg=BG):
    """A stack of recalled-word cards (n cards), grows upward."""
    for k in range(n):
        q = clamp(a * 1.0 - 0)
        c.rr(x - 120 + (k % 2) * 8, y - k * 34 - 26, x + 120 + (k % 2) * 8, y - k * 34 + 4, 10, col, q, bg=bg)
    c.text(x, y + 60, lab, 46, col, a, w='Bold', bg=bg)

def eye(c, x, y, s, a, col=SEE, bg=BG):
    if a <= .01: return
    up = [(x - 70 * s + 140 * s * k / 20, y - 40 * s * math.sin(math.pi * k / 20)) for k in range(21)]
    dn = [(x - 70 * s + 140 * s * k / 20, y + 40 * s * math.sin(math.pi * k / 20)) for k in range(21)]
    c.line(up, col, 7 * s, a, bg=bg); c.line(dn, col, 7 * s, a, bg=bg)
    c.circ(x, y, 22 * s, col, a, bg=bg); c.circ(x, y, 9 * s, BG, a, bg=col)

def book(c, x, y, s, a, col=MEAN, bg=BG):
    if a <= .01: return
    c.line([(x, y - 45 * s), (x, y + 45 * s)], col, 6 * s, a, bg=bg)
    for sg in (-1, 1):
        c.line([(x, y - 45 * s), (x + sg * 70 * s, y - 55 * s), (x + sg * 70 * s, y + 35 * s), (x, y + 45 * s)], col, 6 * s, a, bg=bg)
        for k in range(3):
            yy = y - 25 * s + k * 22 * s
            c.line([(x + sg * 15 * s, yy), (x + sg * 55 * s, yy - 6 * s)], col, 4 * s, a * .7, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: WRITE card (apple apple apple) next to DRAW card with a doodled apple being drawn."""
    hl = lambda i: hl_(T, i)
    headline(c, [("Don't ", INK), ('copy it out', WR)], sw_out(T, 1))
    headline(c, [('Draw it. ', DR), ('Even badly.', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Often ', INK), ('2x', DR), (' the words remembered', INK)], sw_in(T, 2) * sw_out(T, 3), size=76)
    headline(c, [('Why a ', INK), ('scribble', DR), (' wins', INK)], sw_in(T, 3))
    paper(c, 200, 330, 880, 820, 1, 'WRITE', WR)
    written(c, 270, 400, 'apple', 7, clamp(t / 2.4), 1)
    paper(c, 1040, 330, 1720, 820, 1, 'DRAW', DR)
    p = clamp(.15 + t / 3.0)
    tip = apple(c, 1380, 590, 150, p, 1)
    # pencil follows the pen point while drawing, then rests
    pts = apple_pts(1380, 590, 150)
    if p < .7:
        k = int(clamp(p / .7) * (len(pts) - 1)); px, py = pts[k]
    else:
        px, py = 1560, 760
    pencil(c, px, py, 1.0, 1)
    m = hl(2)
    if m > .01:
        c.rr(1250, 755, 1510, 810, 28, DR, m, bg=PAPER); c.text(1380, 782, 'remembered!', 32, BG, m, w='Bold', bg=DR)

def s_test(c, T, t):
    """Words one at a time; a 40-second ring; then the split: some drawn, some written."""
    hl = lambda i: hl_(T, i)
    headline(c, [('University of ', INK), ('Waterloo', SEE), (', Canada', INK)], sw_out(T, 1), size=74)
    headline(c, [('Simple words, ', INK), ('one at a time', DR)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('40 seconds', DR), (' per word', INK)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Draw some. ', DR), ('Write others.', WR)], sw_in(T, 3))
    a0 = 1 - hl(3)
    # campus card
    if T(1) < .3:
        c.rr(660, 330, 1260, 760, 40, CARD, 1 - fd(T(1), 0, .3) if T(1) > -.1 else 1, outline=SEE, ow=4)
        aa = 1 - fd(T(1), 0, .3) if T(1) > -.1 else 1
        for k in range(3):   # a simple building
            c.rr(760 + k * 140, 480 - (40 if k == 1 else 0), 880 + k * 140, 700, 10, (60, 70, 120), aa, bg=CARD)
            for j in range(3): c.rr(790 + k * 140, 510 + j * 55 - (40 if k == 1 else 0), 850 + k * 140, 540 + j * 55 - (40 if k == 1 else 0), 6, SEE, aa * .7, bg=(60, 70, 120))
        c.text(960, 410, 'memory lab', 44, SEE, aa, w='Bold', bg=CARD)
    m = hl(1) * a0
    if m > .01:
        words = ['APPLE', 'TRUCK', 'PEAR']
        i = int((max(0, T(1)) / 1.6)) % 3
        card_word(c, 960, 520, words[i], m, INK, 380)
        for k, wd in enumerate(words):
            c.text(700 + k * 260, 680, wd.lower(), 40, DIM if k != i else INK, m * .8, w='Medium')
    if hl(2) * a0 > .01:
        fr = 1 - clamp(T(2) / 5.0)
        ring(c, 1520, 520, 110, fr, DR, hl(2) * a0, '40s')
    b = hl(3)
    if b > .01:
        paper(c, 260, 360, 900, 820, b, 'drawn', DR)
        apple(c, 420, 520, 70, fd(T(3), .2, 1.4), b, seed=2)
        truck(c, 700, 540, 1.0, fd(T(3), .8, 1.4), b)
        pear(c, 560, 720, 1.0, fd(T(3), 1.4, 1.4), b)
        paper(c, 1020, 360, 1660, 820, b, 'written', WR)
        for k, wd in enumerate(('spoon', 'chair', 'lamp')):
            written(c, 1080 + k * 190, 420, wd, 6, fd(T(3), .3 + k * .5, 1.5), b, 34)

def s_gap(c, T, t):
    """Distraction: sort tones high / low. Then a blank sheet and a 60 s ring. Then the doorstep chat."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Distraction: ', INK), ('sort the tones', SEE)], sw_out(T, 1))
    headline(c, [('60 seconds', DR), (': write every word', INK)], sw_in(T, 1) * sw_out(T, 2), size=78)
    headline(c, [('Like a ', INK), ('shopping list', DR), (' at the door', INK)], sw_in(T, 2), size=76)
    a = 1 - hl(1)
    if a > .01:
        for k, (lab, x0) in enumerate((('HIGH', 360), ('LOW', 1160))):
            c.rr(x0, 600, x0 + 400, 800, 30, CARD, a, outline=SEE, ow=4)
            c.text(x0 + 200, 760, lab, 48, SEE, a, w='Bold', bg=CARD)
        for k in range(5):
            u = ((t * .35 + k * .2) % 1); left = (k % 2 == 0)
            x = 960 + (-400 if left else 400) * ease(u); y = 330 + 300 * u - (60 if not left else 0) * math.sin(u * 3.14)
            note(c, x, y, 1.0 - .2 * (k % 2), a * (1 - max(0, u - .85) / .15), SEE)
    m = hl(1) * (1 - hl(2))
    if m > .01:
        paper(c, 560, 300, 1180, 840, m)
        for k in range(4):
            c.line([(620, 400 + k * 90), (1120, 400 + k * 90)], PAPER2, 3, m, bg=PAPER)
        for k, wd in enumerate(('apple', 'truck', '...')):
            c.text(640, 380 + k * 90, typed(wd, fd(T(1), .6 + k * .9, .8)), 44, LEAD, m, 'lm', 'Medium', bg=PAPER)
        ring(c, 1430, 560, 120, 1 - clamp(T(1) / 6.0), DR, m, '60s')
    b = hl(2)
    if b > .01:
        c.rr(360, 300, 640, 840, 16, (110, 70, 50), b)                       # front door
        c.circ(600, 580, 14, YE, b, bg=(110, 70, 50))
        for k, dx in enumerate((800, 1040)):                                 # two people chatting
            c.circ(dx, 470, 70, (196, 140, 112), b)
            c.rr(dx - 90, 550, dx + 90, 840, 60, (60, 80, 140) if k == 0 else (110, 70, 140), b)
        for k in range(3):
            c.circ(920 + k * 40, 380 - 10 * math.sin(t * 4 + k), 10, INK, b * .8)
        paper(c, 1280, 380, 1620, 800, b, 'shopping list', DR)
        for k, wd in enumerate(('bread', 'eggs', '???', '???')):
            c.text(1320, 450 + k * 85, wd, 42, LEAD if k < 2 else PK_P, b, 'lm', 'SemiBold', bg=PAPER)

def s_result(c, T, t):
    """Applied lesson: the two piles side by side, revealed together; drawn pile more than twice as tall."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Side by side', INK)], sw_out(T, 2))
    headline(c, [('Often ', INK), ('more than twice', DR), (' as many', INK)], sw_in(T, 2) * sw_out(T, 3), size=78)
    headline(c, [('The ', INK), ('drawing effect', DR)], sw_in(T, 3))
    c.line([(960, 300), (960, 830)], (60, 66, 110), 4, 1)
    nW, nD = 4, 9
    gw = fd(T(2), 0, .5) if T(2) > -.1 else 0
    for side, (x, n, col, lab) in enumerate(((560, nW, WR, 'written words'), (1360, nD, DR, 'drawn words'))):
        a = fd(t, 0, .5)
        c.text(x, 330, lab, 50, col, a, w='Bold')
        k_show = int(round(2 + (n - 2) * gw))
        for k in range(k_show):
            c.rr(x - 140 + (k % 2) * 10, 800 - k * 46 - 34, x + 140 + (k % 2) * 10, 800 - k * 46, 10, col, a)
    if hl(2) > .01:
        c.arrow(700, 640, 1180, 470, DR, 6, hl(2), 22)
        c.text(960, 860, 'Illustrative: piles show the pattern, not exact counts', 30, DIM, hl(2), w='Medium')

def s_talent(c, T, t):
    """Three apples of rising quality, all ticked; then a 4-second timer."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Good at art? ', INK), ("Doesn't matter", GR)], sw_out(T, 2))
    headline(c, [('4 seconds', DR), (' still helped', INK)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Stick figures ', DR), ('count', GR)], sw_in(T, 3))
    a = 1 - .75 * hl(2)
    for k, (wob, seed) in enumerate(((.22, 5), (.12, 3), (.03, 1))):
        x = 420 + k * 540
        paper(c, x - 210, 330, x + 210, 760, a)
        apple(c, x, 570, 110, fd(t, .2 + k * .5, 1.2), a, seed=seed, wob=wob)
        if hl(1) > .01: c.check(x + 150, 380, 60, GR, a * hl(1), fd(T(1), k * .3, .5))
    m = hl(2)
    if m > .01:
        c.rr(560, 300, 1360, 840, 40, CARD, m, outline=DR, ow=4)
        fr = 1 - clamp(T(2) / 4.0)
        ring(c, 760, 570, 130, fr, DR, m, str(max(0, int(math.ceil(4 * fr)))) + 's' if fr > 0 else '0s', bg=CARD)
        apple(c, 1120, 590, 120, clamp(T(2) / 4.0) * 1.0, m, col=DR, bg=CARD, seed=7, wob=.2)
    if hl(3) > .01:   # stick figure
        b = hl(3); x, y = 1560, 520
        c.circ(x, y - 90, 34, None, b, outline=DR, ow=6)
        c.line([(x, y - 56), (x, y + 60)], DR, 6, b); c.line([(x - 60, y - 10), (x + 60, y - 10)], DR, 6, b)
        c.line([(x - 50, y + 150), (x, y + 60), (x + 50, y + 150)], DR, 6, b)

def s_quiz(c, T, t):
    """A: look at a photo of an apple. B: draw your own wobbly apple. 3-2-1 ring."""
    c.rr(140, 280, 930, 840, 40, QUIZ, 1, outline=YE, ow=4)
    c.rr(990, 280, 1780, 840, 40, (24, 44, 52), 1, outline=GR, ow=4)
    headline(c, [('Which helps ', INK), ('memory', DR), (' more?', INK)], 1)
    # A: a framed "photo" of an apple (smooth, shaded)
    c.rr(300, 400, 770, 800, 16, (240, 240, 240), 1, bg=QUIZ)
    c.rr(320, 420, 750, 780, 10, (70, 110, 70), 1, bg=(240, 240, 240))
    c.circ(535, 620, 125, (200, 40, 50), 1, bg=(70, 110, 70))
    c.circ(495, 580, 40, (240, 120, 120), .8, bg=(200, 40, 50))
    c.line([(535, 500), (545, 460)], (90, 60, 30), 10, 1, bg=(70, 110, 70))
    c.text(200, 340, 'A', 70, YE, 1, w='Bold', bg=QUIZ)
    c.text(560, 340, 'look at a photo', 44, INK, 1, w='Bold', bg=QUIZ)
    # B: draw it yourself
    c.rr(1150, 400, 1620, 800, 16, PAPER, 1, bg=(24, 44, 52))
    apple(c, 1385, 610, 120, clamp(.3 + t / 3), 1, seed=9, wob=.15)
    c.text(1050, 340, 'B', 70, GR, 1, w='Bold', bg=(24, 44, 52))
    c.text(1420, 340, 'draw your own', 44, INK, 1, w='Bold', bg=(24, 44, 52))
    t0 = 6.0
    rem = max(0, 3.4 - max(0, T(0) - t0))
    if T(0) > t0 and rem > 0:
        c.circ(960, 580, 62, CARD, 1, outline=INK, ow=4); c.text(960, 580, str(int(math.ceil(rem))), 80, INK, 1, w='Bold', bg=CARD)

def s_why(c, T, t):
    """Answer B, then three strands (meaning, seeing, movement) braid into one yellow memory knot."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's ", INK), ('B', GR), (': drawing beat looking', INK)], sw_out(T, 1), size=78)
    headline(c, [('1. ', INK), ('Meaning', MEAN)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('2. ', INK), ('Seeing', SEE)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('3. ', INK), ('Movement', MOVE)], sw_in(T, 3) * sw_out(T, 4))
    headline(c, [('Three in one: ', INK), ('a stronger memory', DR)], sw_in(T, 4), size=78)
    a0 = 1 - hl(1)
    if a0 > .01:
        c.rr(260, 320, 860, 800, 30, QUIZ, a0 * .6); c.text(560, 390, 'photo', 56, DIM, a0)
        c.circ(560, 600, 110, (200, 40, 50), a0 * .6); c.cross(560, 600, 220, PK, a0 * hl(0))
        c.rr(1060, 320, 1660, 800, 30, PAPER, a0)
        apple(c, 1360, 580, 130, 1, a0, seed=9, wob=.15)
        c.check(1600, 380, 80, GR, a0 * hl(0), fd(T(0), .2, .6))
    icons = ((MEAN, 400, book), (SEE, 960, eye), (MOVE, 1520, None))
    knot = hl(4)
    for k, (col, x, fn) in enumerate(icons):
        m = hl(1 + k)
        if m <= .01: continue
        y = 420
        if fn: fn(c, x, y, 1.0, m)
        else: pencil(c, x - 60, y + 50, .9, m, ang=-.8, bg=BG)
        # strand from icon down toward the knot
        tx, ty = 960, 760
        pts = [(x + (tx - x) * u + 40 * math.sin(u * 9 + t * 2 + k), y + 90 + (ty - y - 90) * u) for u in [j / 30 for j in range(31)]]
        stroke(c, pts, fd(T(1 + k), .2, 1.0) if T(1 + k) > -.1 else 0, col, 8, m, BG)
    if knot > .01:
        c.circ(960, 770, 92 + 6 * math.sin(t * 3), DR, knot)
        c.text(960, 770, 'memory', 32, BG, knot, w='Bold', bg=DR)

def s_beyond(c, T, t):
    """Science terms: drawing an isotope beat copying the definition. Older adults. Lab caveat."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Not just ', INK), ('single words', DR)], sw_out(T, 1))
    headline(c, [('Drawn terms: ', DR), ('meaning remembered', INK)], sw_in(T, 1) * sw_out(T, 2), size=76)
    headline(c, [('Older adults: ', INK), ('drawn words held up', DR)], sw_in(T, 2) * sw_out(T, 3), size=76)
    headline(c, [('Mostly ', INK), ('lab tests', SEE), (' so far', INK)], sw_in(T, 3))
    a = 1 - hl(2)
    if a > .01:
        card_word(c, 960, 330, 'ISOTOPE', a, INK, 420)
        paper(c, 260, 450, 900, 830, a * hl(1) if T(1) > -.1 else a * .35, None)
        aa = a * (hl(1) if T(1) > -.1 else .35)
        c.text(580, 490, 'copied definition', 36, WR_P, aa, w='Bold', bg=PAPER)
        for k, ln in enumerate(('atoms of one element', 'with different numbers', 'of neutrons...')):
            c.text(300, 560 + k * 60, ln, 34, WR_P, aa, 'lm', 'SemiBold', bg=PAPER)
        paper(c, 1020, 450, 1660, 830, aa)
        c.text(1340, 490, 'drawn', 36, DR_P, aa, w='Bold', bg=PAPER)
        for k in range(3):   # a doodled atom
            ang = t * .6 + k * 1.05
            pts = [(1340 + 140 * math.cos(u) * math.cos(ang) - 50 * math.sin(u) * math.sin(ang),
                    680 + 140 * math.cos(u) * math.sin(ang) + 50 * math.sin(u) * math.cos(ang)) for u in [j / 30 * 6.283 for j in range(31)]]
            c.line(pts, LEAD, 4, aa, bg=PAPER)
        c.circ(1340, 680, 26, PK, aa, bg=PAPER)
        if hl(1) > .01:
            c.cross(820, 760, 70, PK, hl(1) * a * .9); c.check(1600, 760, 80, GR, hl(1) * a, fd(T(1), .3, .6))
    m = hl(2) * (1 - hl(3))
    if m > .01:
        for k, (lab, hw, hd) in enumerate((('younger adults', 5, 9), ('older adults', 3, 9))):
            x0 = 330 + k * 700
            c.text(x0 + 260, 330, lab, 46, INK, m, w='Bold')
            for j, (h, col, l2) in enumerate(((hw, WR, 'written'), (hd, DR, 'drawn'))):
                bx = x0 + 110 + j * 250
                c.rr(bx, 800 - h * 46, bx + 160, 800, 12, col, m * fd(T(2), .2 + j * .3, .5))
                c.text(bx + 80, 830, l2, 34, col, m, w='Bold')
        c.text(960, 866, 'Illustrative heights', 26, DIM, m, w='Medium')
    b = hl(3)
    if b > .01:
        c.rr(460, 320, 1460, 820, 36, CARD, b, outline=SEE, ow=4)
        for k in range(3):   # test tubes on a lab bench
            x = 700 + k * 160
            c.rr(x - 30, 430, x + 30, 680, 30, None, b, outline=INK, ow=5, bg=CARD)
            c.rr(x - 24, 560 - k * 30, x + 24, 674, 24, (SEE, DR, MEAN)[k], b * .9, bg=CARD)
        c.text(1220, 520, 'classrooms:', 44, INK, b, w='Bold', bg=CARD)
        c.text(1220, 590, 'more study', 44, SEE, b, w='Bold', bg=CARD)
        c.text(1220, 650, 'needed', 44, SEE, b, w='Bold', bg=CARD)

def s_try(c, T, t):
    """A study notebook: each key idea becomes a quick sketch."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Next time you ', INK), ('study', DR)], sw_out(T, 1))
    headline(c, [('One idea, ', INK), ('one quick sketch', DR)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Ugly is ', INK), ('fine', GR)], sw_in(T, 2))
    c.rr(220, 300, 1700, 840, 24, PAPER, 1)
    c.line([(960, 300), (960, 840)], PAPER2, 6, 1, bg=PAPER)
    for k in range(6):
        c.line([(260, 370 + k * 80), (920, 370 + k * 80)], PAPER2, 3, 1, bg=PAPER)
    for k, wd in enumerate(('evaporation', 'compound interest', 'isotope')):
        c.text(280, 350 + k * 160, typed(wd, fd(t, .2 + k * .6, .8)), 46, WR_P, 1, 'lm', 'SemiBold', bg=PAPER)
    m = hl(1)
    if m > .01:
        # cloud with rising drops
        q = fd(T(1), 0, 1.0)
        for k, (cx, cy, cr) in enumerate(((1060, 400, 38), (1110, 375, 50), (1165, 400, 38))):
            c.circ(cx, cy, cr, PAPER, m * fd(T(1), k * .25, .4), outline=LEAD, ow=5, bg=PAPER)
        c.rr(1030, 395, 1195, 438, 14, PAPER, m * q, bg=PAPER); c.line([(1030, 438), (1195, 438)], LEAD, 5, m * q, bg=PAPER)
        for k in range(3):
            c.arrow(1080 + k * 40, 470, 1080 + k * 40, 440, SEE, 4, m * q, 10)
        # coin stack growing
        q2 = fd(T(1), .8, 1.0)
        for k in range(4):
            c.rr(1060 + k * 60, 620 - k * 24, 1110 + k * 60, 640, 8, DR, m * q2, bg=PAPER)
        # atom
        q3 = fd(T(1), 1.6, 1.0)
        for k in range(2):
            ang = k * 1.2 + .3
            pts = [(1130 + 90 * math.cos(u) * math.cos(ang) - 30 * math.sin(u) * math.sin(ang),
                    760 + 90 * math.cos(u) * math.sin(ang) + 30 * math.sin(u) * math.cos(ang)) for u in [j / 30 * 6.283 for j in range(31)]]
            stroke(c, pts, q3, LEAD, 4, m, PAPER)
        c.circ(1130, 760, 14, PK, m * q3, bg=PAPER)
        pencil(c, 1450 + 20 * math.sin(t * 3), 560 + 15 * math.cos(t * 4), 1.0, m, -1.0, bg=PAPER)
    if hl(2) > .01:
        c.check(1580, 790, 70, GR, hl(2), fd(T(2), 0, .6))

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', DR)], 1)
    items = ((1, 'drawing beat writing it out', 'often more than twice as many words recalled', DR),
             (2, 'skill does not matter', 'even a four-second scribble helped', GR),
             (3, 'meaning, seeing, movement', 'drawing ties all three into one memory', SEE))
    for ln, l1, l2, col in items:
        m = hl(ln); y = 330 + (ln - 1) * 170; dx = 60 * (1 - m); a = .25 + .75 * m
        c.rr(250 + dx, y - 70, 1670 + dx, y + 70, 30, CARD, a, outline=col if m > .5 else (60, 66, 110), ow=4)
        if ln == 1:
            c.rr(320 + dx, y - 40, 440 + dx, y + 40, 10, PAPER, a, bg=CARD); apple(c, 380 + dx, y + 6, 26, 1, a, w=3, seed=2)
        elif ln == 2:
            c.check(380 + dx, y, 60, GR, a, 1)
        else:
            for k, cc in enumerate((MEAN, SEE, MOVE)): c.circ(345 + dx + k * 35, y, 14, cc, a, bg=CARD)
        c.text(500 + dx, y - 22, str(ln) + '.  ' + l1, 48, col, a, 'lm', 'Bold', bg=CARD)
        c.text(575 + dx, y + 30, l2, 34, DIM, m, 'lm', 'Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A sheet of paper with a doodled apple and a pencil, upper right, clear of the duration badge."""
    c.rr(1250, 120, 1800, 700, 26, PAPER, 1)
    apple(c, 1520, 430, 190, 1, 1, w=12, seed=3, wob=.08)
    pencil(c, 1700, 660, 1.3, 1, -1.0, bg=PAPER)

SCENES = [
 ('DRAW IT', ["Want to remember a word? Don't copy it out ten times.",
              "Draw it. Even a terrible little doodle.",
              "In one set of experiments, people often remembered more than twice as many words they had drawn.",
              "So why does a scribble beat neat handwriting?"], s_hook),
 ('THE TEST', ["Here's how the test worked.",
               "At the University of Waterloo in Canada, students saw simple words, one at a time. Apple. Truck. Pear.",
               "For each word, they had forty seconds.",
               "Some words, they drew. Others, they wrote out again and again."], s_test),
 ('THE GAP', ["Then came a distraction: sorting musical tones.",
              "Then they had sixty seconds to write down every word they could remember.",
              "It's like trying to recall your shopping list after a chat at the front door."], s_gap),
 ('THE RESULT', ["Here are the two piles, side by side.",
                 "Written words on the left. Drawn words on the right.",
                 "The drawn pile was often more than twice as big.",
                 "The team called it the drawing effect, and it held up across seven experiments."], s_result),
 ('NO TALENT NEEDED', ["Do you need to be good at art? No.",
                       "How good the drawings looked didn't seem to matter.",
                       "Even with only four seconds to draw, people still got a big boost.",
                       "Stick figures count."], s_talent),
 ('QUICK QUESTION', ["Quick question. Which helps you remember a word better? A: looking at a photo of it. Or B: drawing your own wobbly version."], s_quiz),
 ('WHY IT WORKS', ["It's B. In these tests, drawing beat looking at pictures, and beat simply imagining the object.",
                   "Why? To draw an apple, you first think about what an apple is. That's meaning.",
                   "Then you picture its shape. That's seeing.",
                   "And your hand moves the pencil. That's movement.",
                   "The researchers think drawing ties all three together into one stronger memory."], s_why),
 ('BEYOND WORDS', ["And it's not only single words.",
                   "When people drew a science term like isotope, they remembered its meaning better than people who copied out the definition.",
                   "In one study, older adults remembered drawn words about as well as younger adults did.",
                   "These were mostly lab tests, so how well it works in real classrooms still needs more study."], s_beyond),
 ('TRY IT', ["So next time you study, try this.",
             "Turn each key idea into a quick sketch. A cloud for evaporation. A stack of coins for interest.",
             "It doesn't have to be pretty. It just has to be yours."], s_try),
 ('RECAP', ["Three things to keep.",
            "One: drawing a word helped people remember far more than writing it out.",
            "Two: skill doesn't matter. Even a quick scribble helps.",
            "Three: drawing joins meaning, seeing and movement into one memory.",
            "Subscribe to Short Story Long Thinking for more ideas that stick."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    s_hook(c, lambda i: T(0) if i == 0 else (T(0) - 3.0 if i == 1 else -99), t)

def short_test(c, T, t):
    s_test(c, lambda i: T(0) + 3 if i in (1, 2) else (T(1) if i == 3 else -99), t)

def short_result(c, T, t):
    s_result(c, lambda i: T(0) + 2 if i in (0, 1) else (T(0) - .2 if i == 2 else -99), t)

def short_why(c, T, t):
    s_why(c, lambda i: -99 if i == 0 else (T(0) - 1.6 * (i - 1) if i < 4 else T(0) - 5.5), t)

_END = card('Copying fades.', 'Doodles stick.')
def short_end(c, T, t):
    _END(c, lambda i: T(0) if i == 0 else T(0) - 2.2, t)

SHORT_SCENES = [
 ('DRAW IT', ["Want to remember something? Don't write it out ten times. Draw it. Here's why."], short_hook),
 ('THE TEST', ["In a set of experiments, students saw simple words like apple and truck.",
               "They drew some, and wrote others out again and again. Then they tried to recall them."], short_test),
 ('THE RESULT', ["They often remembered more than twice as many of the words they had drawn, compared with the ones they wrote.",
                 "Even four-second scribbles worked. Drawing skill didn't matter."], short_result),
 ('WHY', ["Drawing makes you think about the meaning, picture the shape, and move your hand, all at once. Together, that builds a stronger memory."], short_why),
 ('SO', ["So next time you study, don't just copy your notes out. Grab a pencil, and draw the idea."], short_end),
]
SHORT_HITS = [(2, 0, 0.0)]
