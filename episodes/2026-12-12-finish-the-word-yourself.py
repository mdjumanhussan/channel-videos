"""Episode: the generation effect. Words you produce yourself (rapid - f___ -> fast) are remembered better than words you
only read (rapid - fast). Slamecka and Graf 1978 (five experiments, Toronto; associate, category, opposite, synonym and
rhyme rules; better recognition and recall for generated words). Bertsch et al. 2007 meta-analysis: 86 studies, 17,711
people, d = .40, about 9 percentage points; numbers d = .87 (about twice the average); nonwords d = .05 (almost nothing).
Why is unsettled: the 1978 authors listed several ideas, one being that generating is retrieval from memory, a kind of
practice. Practical use: leave gaps, cover the answer, make it before you look."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Finish the Word Yourself'                     # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Read the answer, or make it?'                  # headline on the vertical Short (28 chars)
HITS = [(0, 3, 0.0), (3, 1, 0.0)]                            # "Short.", "about 9 percentage points"
THUMB = ['FINISH', 'THE WORD.', 'REMEMBER MORE.']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 2): 0.9, (1, 2): 0.2, (4, 0): 3.4, (3, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 6.7                                                     # length of the quiz line (set from tl.json after audio)

# Colour code kept in every scene: READ purple, MAKE yellow, "sticks" green, faded grey.
READ = PU; MAKE = YE; STICK = GR; FADE = (110, 116, 150)
PAPER = (34, 40, 78); NOTE = (40, 46, 88); QUIZ = (24, 52, 58); DARK = (20, 22, 38)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=84):
    """One headline per narration line; each swaps in when its line starts. items: list of (parts, size or None)."""
    n = len(items)
    for i, it in enumerate(items):
        parts, sz = it if isinstance(it, tuple) else (it, None)
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, parts, a_in * a_out, size=sz or size)

def headline(c, parts, a, size=84, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def wcard(c, x, y, left, right, col, a=1.0, w=560, h=230, size=64, glow=0.0, rcol=None, bg=BG, cursor=False, t=0.0):
    """An index card 'left - right' centred at (x, y). Right may contain '_' blanks."""
    if a <= .01: return
    if glow > .01: c.rr(x - w / 2 - 22, y - h / 2 - 22, x + w / 2 + 22, y + h / 2 + 22, 40, col, a * glow * .25, bg=bg)
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 26, PAPER, a, outline=col, ow=5, bg=bg)
    c.line([(x - w / 2 + 30, y - h / 2 + 46), (x + w / 2 - 30, y - h / 2 + 46)], (60, 70, 120), 3, a, PAPER)
    txt = f'{left}  -  {right}'
    tl_ = c.tw(f'{left}  -  ', size, 'Bold'); tw_ = c.tw(txt, size, 'Bold'); x0 = x - tw_ / 2
    c.text(x0, y + 14, f'{left}  -  ', size, INK, a, 'lm', 'Bold', bg=PAPER)
    c.text(x0 + tl_, y + 14, right, size, rcol or col, a, 'lm', 'Bold', bg=PAPER)
    if cursor and (t * 2) % 1 < .55:
        cx = x0 + tw_ + 8; c.line([(cx, y - 18), (cx, y + 46)], MAKE, 5, a, PAPER)

def sparkle(c, x, y, r, col=YE, a=1.0, bg=BG):
    if a <= .01 or r <= 1: return
    c.line([(x - r, y), (x + r, y)], col, max(2, r * .22), a, bg); c.line([(x, y - r), (x, y + r)], col, max(2, r * .22), a, bg)

def pencil(c, x, y, a=1.0, s=1.0, bg=BG):
    """A small pencil pointing down-left, tip at (x, y)."""
    if a <= .01: return
    tip = (x, y); b1 = (x + 34 * s, y - 20 * s); b2 = (x + 20 * s, y - 34 * s)
    c.line([(x + 27 * s, y - 27 * s), (x + 150 * s, y - 150 * s)], MAKE, 34 * s, a, bg)
    c.line([(x + 132 * s, y - 132 * s), (x + 150 * s, y - 150 * s)], (235, 120, 140), 34 * s, a, bg)
    c.line([tip, b1, b2, tip], (230, 200, 160), 6 * s, a, bg); c.circ(x + 4 * s, y - 4 * s, 6 * s, DARK, a, bg=bg)

def blank(word, p):
    """'f___' style: first letter, then letters typed in as p goes 0..1."""
    n = len(word); k = 1 + int((n - 1) * clamp(p))
    return word[:k] + '_' * (n - k)

def quiz_count(c, T, a=1.0, bg=QUIZ):
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3) * a
        c.circ(1800, 830, 64, YE, u, bg=bg); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Two cards: 'hot - cold' to read (purple) and 'long - s____' to finish (yellow). 'short' gets typed; that card glows green."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Two words. ', INK), ('One', MAKE), (' sticks.', INK)],
                 [('Read', READ), (' this one', INK)],
                 [('Finish', MAKE), (' this one', INK)],
                 [('The one you ', INK), ('made', MAKE), (' sticks', STICK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    la = max(.25, m1) if T(0) > -.1 else 0
    lc = mix(FADE, m3 * .8, READ) if m3 > .01 else READ
    wcard(c, 520, 520 + 30 * (1 - m1), 'hot', 'cold', lc, la * (1 - .45 * m3))
    tag(c, 520, 720, 'read it', READ, m1 * (1 - m3), size=32)
    p = fd(T(3), 0, .7) if T(3) > -.1 else 0
    rc = STICK if m3 > .5 else MAKE
    wcard(c, 1400, 520 + 30 * (1 - m2), 'long', blank('short', p), rc, max(.25, m2) if T(0) > -.1 else 0,
          glow=m3 * (.6 + .4 * math.sin(t * 4)), cursor=m2 > .5 and p < 1, t=t)
    tag(c, 1400, 720, 'make it', MAKE, m2 * (1 - m3), size=32)
    if m3 > .01:
        tag(c, 1400, 720, 'sticks', STICK, m3, size=32)
        for k in range(5):
            sparkle(c, 1170 + k * 115, 360 + 30 * math.sin(t * 3 + k), 16 + 6 * math.sin(t * 6 + k), STICK, m3)
    if m2 > .01 and p < 1: pencil(c, 1690, 560, m2 * (1 - m3))

def s_test(c, T, t):
    """1978 card test: a stack of cards, then the READ card (aloud) and the MAKE card (first letter only, 'fast' typed in)."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The ', INK), ('1978', CY), (' card test', INK)],
                 [('Read', READ), (': the whole pair', INK)],
                 [('Make', MAKE), (': from one letter', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        for k in range(6):
            dx = (k - 2.5) * 14; dy = -k * 12 * fd(T(0), .3 + k * .1, .4)
            c.rr(760 + dx, 380 + dy, 1160 + dx, 640 + dy, 22, PAPER, a0, outline=(80, 90, 150), ow=4)
        tag(c, 960, 760, 'Toronto, 1978', CY, a0 * fd(T(0), .8), size=34)
    if m1 > .01:
        wcard(c, 520, 500, 'rapid', 'fast', READ, m1)
        # speech marks: read aloud
        for k in range(3):
            r = 26 + 22 * k + 8 * math.sin(t * 5 - k)
            c.line([(260 + r * .5, 680 - r), (260 + r, 680), (260 + r * .5, 680 + r)], READ, 5, m1 * (1 - k * .25))
        c.text(460, 690, 'read aloud', 36, READ, m1 * fd(T(1), .6), 'lm', 'Bold')
    if m2 > .01:
        p = fd(T(2), 2.6, 1.0) if T(2) > -.1 else 0
        wcard(c, 1400, 500, 'rapid', blank('fast', p), MAKE, m2, cursor=p < 1, t=t, glow=fd(T(2), 3.6) * .6)
        c.text(1400, 690, 'come up with it yourself', 36, MAKE, m2 * fd(T(2), .6), w='Bold')
        if p < 1: pencil(c, 1700, 540, m2)

def jar(c, x, y, col, a=1.0, bg=BG, label=''):
    """A memory box: an open-top container with a label underneath."""
    if a <= .01: return
    c.line([(x - 190, y - 200), (x - 190, y + 120), (x + 190, y + 120), (x + 190, y - 200)], col, 10, a, bg)
    if label: c.text(x, y + 175, label, 38, col, a, w='Bold', bg=bg)

RULES = [('opposite', 'long - short'), ('rhyme', 'save - cave'), ('synonym', 'sea - ocean'), ('category', 'ruby - diamond'), ('associate', 'lamp - light')]

def s_result(c, T, t):
    """Two memory boxes: purple read words, some drift out and fade; yellow made words stay. Then five rule chips get ticks."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Then: ', INK), ('what do you remember?', CY)],
                 [('Made', MAKE), (' words came back ', INK), ('better', STICK)],
                 [('The ', INK), ('generation effect', MAKE)]])
    m1, m2 = hl(1), hl(2)
    a = 1 - m2
    if a > .01:
        jar(c, 560, 560, READ, a, label='read')
        jar(c, 1360, 560, MAKE, a, label='made')
        words_r = ['fast', 'cold', 'cave', 'ocean', 'light', 'short']
        words_m = ['tall', 'warm', 'gave', 'river', 'dark', 'small']
        drop = fd(T(1), .2, 2.0) if T(1) > -.1 else 0
        for k, w in enumerate(words_r):
            x = 470 + (k % 2) * 180; y = 620 - (k // 2) * 85
            out = drop if k in (0, 2, 3) else 0
            c.text(x - 260 * out, y - 230 * out, w, 40, mix(FADE, out, READ), a * (1 - .85 * out) * fd(T(0), .2 + k * .12), w='Bold')
        for k, w in enumerate(words_m):
            x = 1270 + (k % 2) * 180; y = 620 - (k // 2) * 85
            col = mix(STICK, drop, MAKE) if drop > .01 else MAKE
            c.text(x, y, w, 40, col, a * fd(T(0), .2 + k * .12), w='Bold')
        if m1 > .01:
            c.check(1360, 300, 60, STICK, m1, fd(T(1), .8, .6))
            tag(c, 860, 330, 'fewer', FADE, m1 * fd(T(1), 1.4), size=32)
    if m2 > .01:
        for k, (r, ex) in enumerate(RULES):
            x = 960 + (k - 2) * 340; u = fd(T(2), .2 + k * .35)
            c.rr(x - 155, 360, x + 155, 640, 24, CARD, m2 * u, outline=MAKE, ow=3)
            c.text(x, 420, r, 36, MAKE, m2 * u, w='Bold', bg=CARD)
            c.text(x, 500, ex, 28, INK, m2 * u, w='Medium', bg=CARD)
            c.check(x, 580, 44, STICK, m2 * u, fd(T(2), .5 + k * .35, .5))
        tag(c, 960, 770, 'make it, remember it better', MAKE, m2 * fd(T(2), 3.2), size=34)

def s_size(c, T, t):
    """86 dots gather into a block (86 studies); then two bars, the 'made' bar about 9 points taller, labelled Illustrative."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('2007: ', INK), ('86 studies', CY), (', 17,000+ people', INK)],
                 [('About ', INK), ('+9 points', STICK), (' on average', INK)],
                 [('Not magic. ', INK), ('Free.', MAKE)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m1
    if a0 > .01:
        for k in range(86):
            col_, row = k % 14, k // 14
            tx, ty = 600 + col_ * 52, 350 + row * 70
            u = fd(T(0), .3 + (k % 17) * .08, .6) if T(0) > -.1 else 0
            sx, sy = 960 + 700 * math.cos(k * 2.4), 560 + 400 * math.sin(k * 1.7)
            c.circ(sx + (tx - sx) * u, sy + (ty - sy) * u, 15, CY, a0 * u)
        tag(c, 960, 820, 'one dot = one study', CY, a0 * fd(T(0), 2.2), size=30)
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        base = 700; hr = 300; hm = hr + 9 * 6 * fd(T(1), .6, .9)
        c.line([(500, base), (1420, base)], DIM, 4, a)
        c.rr(640, base - hr * fd(T(1), 0, .6), 860, base, 14, READ, a)
        c.rr(1060, base - hm * fd(T(1), 0, .6), 1280, base, 14, MAKE, a)
        c.text(750, base + 40, 'read', 36, READ, a, w='Bold'); c.text(1170, base + 40, 'made', 36, MAKE, a, w='Bold')
        g = fd(T(1), 1.4)
        c.line([(1320, base - hr), (1360, base - hr), (1360, base - hm), (1320, base - hm)], STICK, 5, a * g)
        c.text(1390, base - (hr + hm) / 2, '+9 points', 44, STICK, a * g, 'lm', 'Bold')
        c.text(960, 800, 'Illustrative heights. Average gap: Bertsch et al. 2007', 26, DIM, a, w='Regular')
    if m2 > .01:
        c.rr(620, 380, 1000, 640, 30, CARD, m2, outline=STICK, ow=5)
        c.text(810, 510, '$0', 120, STICK, m2, w='Bold', bg=CARD)
        pencil(c, 1180, 640, m2, 1.6)
        tag(c, 1300, 760, 'use it today', MAKE, m2 * fd(T(2), .8), size=34)

def s_quiz(c, T, t):
    """Mid-video question with a countdown: words only, or numbers too?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Words only, or ', INK), ('numbers', MAKE), (' too?', INK)], 1, bg=QUIZ)
    wcard(c, 620, 500, 'long', 's____', MAKE, fd(t, .3), w=500, bg=QUIZ)
    c.rr(1060, 385, 1500, 615, 26, PAPER, fd(t, .6), outline=MAKE, ow=5, bg=QUIZ)
    c.text(1280, 514, '7 x 8 = ?', 70, INK, fd(t, .6), w='Bold', bg=PAPER)
    c.text(960, 740, '?', 150, YE, fd(t, 1.0) * (.75 + .25 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    quiz_count(c, T)

def s_numbers(c, T, t):
    """7 x 8 = 56 worked out; the numbers bar is about twice the average one. Then a nonsense word, whose bar shrinks to a sliver."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Numbers', MAKE), (': about ', INK), ('twice', STICK), (' the boost', INK)],
                 [('Work it out', MAKE), (' = make it', INK)],
                 [('Nonsense words', FADE), (': almost ', INK), ('nothing', PK)]])
    m1, m2 = hl(1), hl(2)
    base = 800
    # bars: average, numbers, nonsense (effect sizes .40, .87, .05 scaled)
    sc = 420
    av = fd(T(0), .3, .8) if T(0) > -.1 else 0
    c.line([(1080, base), (1820, base)], DIM, 4, 1)
    for x, v, col, lab, a in ((1180, .40, CY, 'average', 1), (1430, .87, MAKE, 'numbers', 1), (1680, .05, PK, 'nonsense', m2)):
        if a <= .01: continue
        h = sc * v * (av if lab != 'nonsense' else fd(T(2), .6, .8))
        c.rr(x - 80, base - max(h, 6), x + 80, base, 12, col, a)
        c.text(x, base + 38, lab, 30, col, a, w='Bold')
    c.text(1450, 300, 'size of the boost (2007 review)', 28, DIM, 1, w='Medium')
    # left side: the sum, or the nonsense card
    a1 = 1 - m2
    if a1 > .01:
        p = fd(T(1), .8, .6) if T(1) > -.1 else 0
        c.rr(220, 400, 900, 640, 26, PAPER, a1, outline=MAKE, ow=5)
        ans = '56' if p > .5 else ('5_' if p > .01 else '?')
        c.text(560, 528, f'7 x 8 = {ans}', 80, INK, a1, w='Bold', bg=PAPER)
        if p > .5: c.circ(703, 528, 62, None, a1 * fd(T(1), 1.4), outline=STICK, ow=6, bg=PAPER)
        if m1 > .01 and p < 1: pencil(c, 900, 560, a1 * m1)
    if m2 > .01:
        wcard(c, 560, 520, 'zorp', 'bl___', FADE, m2, w=620)
        c.text(560, 700, 'means nothing', 34, FADE, m2 * fd(T(2), .6), w='Bold')

def head(c, x, y, a=1.0, bg=BG):
    """Side-view head outline facing right."""
    if a <= .01: return
    pts = []
    for k in range(41):
        ang = math.pi * .55 + k / 40 * math.pi * 1.6
        pts.append((x + 230 * math.cos(ang), y - 30 + 240 * math.sin(ang)))
    pts += [(x + 210, y + 80), (x + 255, y + 120), (x + 215, y + 150), (x + 200, y + 230), (x + 60, y + 250), (x + 40, y + 330)]
    c.line(pts, (80, 92, 150), 10, a, bg)

def s_why(c, T, t):
    """A head with a shelf of faint words inside; a yellow line hooks 'fast' and pulls it up and out; the pulled path glows stronger each time."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Why? ', INK), ('Still debated', FADE)],
                 [('One idea: you ', INK), ('pull it out', MAKE), (' of memory', INK)],
                 [('Pulling it out = ', INK), ('practice', STICK)]])
    m1, m2 = hl(1), hl(2)
    hx, hy = 860, 560
    head(c, hx, hy, 1)
    words = [('fast', 760, 520), ('sea', 900, 470), ('ruby', 980, 600), ('cold', 760, 650), ('light', 900, 690), ('cave', 1020, 510)]
    for w, x, y in words:
        hot = w == 'fast'
        if hot and m1 > .01: continue
        c.text(x, y, w, 34, FADE, .55, w='Bold')
    if T(0) > -.1 and m1 < .01:
        c.text(1300, 450, '?', 120, FADE, fd(T(0), .5) * (.6 + .4 * math.sin(t * 3)), w='Bold')
    if m1 > .01:
        cyc = (t * .35) % 1 if m2 > .01 else fd(T(1), .8, 2.0)
        ex, ey = 1500, 330
        # rope from outside down to the word, then the word rides up the rope
        up = clamp((cyc - .5) / .5)
        wx, wy = 760 + (ex - 760) * up, 520 + (ey - 520) * up
        c.line([(ex, ey - 40), (wx + 30, wy - 30)], MAKE, 5, m1)
        c.line([(wx + 30, wy - 30), (wx + 30, wy - 8), (wx + 10, wy - 2)], MAKE, 5, m1)
        c.text(wx, wy + 20, 'fast', 40, MAKE, m1, w='Bold')
        tag(c, 1560, 640, 'retrieve', MAKE, m1 * fd(T(1), 1.2) * (1 - m2), size=32)
    if m2 > .01:
        n = 1 + int(t * .35) % 4 if T(2) > 0 else 1
        for k in range(4):
            on = k < n
            c.rr(1380 + k * 90, 780 - (k + 1) * 50, 1450 + k * 90, 780, 10, STICK if on else CARD, m2 * (1 if on else .6))
        c.text(1555, 820, 'stronger each time', 30, STICK, m2, w='Bold')

def s_use(c, T, t):
    """A notes page whose key words turn into first-letter blanks and get written back; then a flashcard you answer before flipping."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[("Don't just reread. ", INK), ('Leave gaps', MAKE)],
                 [('Cover it. ', INK), ('Write it back', MAKE)],
                 [('Say it ', MAKE), ('before you flip', INK)]])
    m1, m2 = hl(1), hl(2)
    a = 1 - m2
    if a > .01:
        c.rr(360, 290, 1100, 880, 20, NOTE, a)
        for k in range(8):
            c.line([(410, 360 + k * 64), (1050, 360 + k * 64)], (70, 80, 130), 3, a, NOTE)
        rows = [(1, 'oxygen'), (3, 'gravity'), (5, 'Canberra'), (7, 'protein')]
        for k, (r, w) in enumerate(rows):
            y = 360 + r * 64 - 30
            c.rr(420, y - 14, 420 + 30 * k + 160, y + 10, 6, (90, 100, 150), a, bg=NOTE)
            gap = fd(T(0), 1.0 + k * .3, .4) if T(0) > -.1 else 0
            wp = fd(T(1), .6 + k * .6, .5) if T(1) > -.1 else 0
            x = 640 + 30 * k
            if gap < .5:
                c.text(x, y, w, 40, INK, a, 'lm', 'Bold', bg=NOTE)
            else:
                c.text(x, y, blank(w, wp), 40, MAKE if wp < 1 else STICK, a, 'lm', 'Bold', bg=NOTE)
        if m1 > .01:
            pencil(c, 1180, 470 + 128 * int(clamp((T(1) - .6) / .6) * 3.99), a * m1)
        tag(c, 1450, 560, 'write it from the first letter', MAKE, a * m1 * fd(T(1), .4), size=30)
    if m2 > .01:
        fl = fd(T(2), 2.6, .5) if T(2) > -.1 else 0
        w = 460 * abs(1 - 2 * fl)
        front = fl < .5
        c.rr(960 - w, 360, 960 + w, 760, 30, PAPER if front else CARD, m2, outline=MAKE if front else STICK, ow=5)
        if w > 120:
            if front: c.text(960, 560, 'Capital of Australia?', 52, INK, m2, w='Bold', bg=PAPER)
            else: c.text(960, 560, 'Canberra', 80, STICK, m2, w='Bold', bg=CARD)
        if front and T(2) > .6:
            bx, by = 1500, 330
            c.rr(bx - 150, by - 60, bx + 150, by + 60, 40, MAKE, m2 * fd(T(2), .6))
            c.text(bx, by, '"Canberra!"', 38, DARK, m2 * fd(T(2), .6), w='Bold', bg=MAKE)
            c.line([(bx - 80, by + 55), (bx - 130, by + 110), (bx - 40, by + 58)], MAKE, 8, m2 * fd(T(2), .6))

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Finish it', 'yourself: it sticks', 'better than reading', MAKE),
            (2, '86 studies:', 'about +9 points', 'on average', STICK),
            (3, 'Study with', 'gaps. Make the', 'answer, then look', CY))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.text(x, 450 + dy, 'long - s____', 46, MAKE, a, w='Bold', bg=CARD)
        elif ln == 2:
            c.rr(x - 120, 500 + dy - 110, x - 30, 500 + dy, 8, READ, a, bg=CARD)
            c.rr(x + 30, 500 + dy - 150, x + 120, 500 + dy, 8, MAKE, a, bg=CARD)
        else:
            c.rr(x - 150, 380 + dy, x + 150, 510 + dy, 14, NOTE, a, bg=CARD)
            c.text(x, 447 + dy, 'o_____', 44, MAKE, a, w='Bold', bg=NOTE)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big tilted index card 'long - s____' with a pencil, in the right third."""
    c.rr(1170, 330, 1840, 720, 36, PAPER, 1, outline=MAKE, ow=8)
    c.line([(1210, 400), (1800, 400)], (60, 70, 120), 4, 1, PAPER)
    c.text(1505, 545, 'long', 92, INK, 1, w='Bold', bg=PAPER)
    c.text(1505, 650, 's _ _ _ _', 92, MAKE, 1, w='Bold', bg=PAPER)
    pencil(c, 1640, 760, 1, 2.0)

SCENES = [
 ('TWO WORDS', ["Two words. Tomorrow, you'll remember one of them better than the other.",
                "Read this one. Hot, cold.",
                "Now finish this one yourself. Long, and a word that starts with S.",
                "Short. The word you had to make is the one more likely to stick."], s_hook),
 ('THE TEST', ["In 1978, two psychologists in Toronto tested this with simple word cards.",
               "Some cards showed a whole pair to read aloud, like rapid, fast.",
               "Others showed only the first letter. Rapid, F. People had to come up with fast themselves."], s_test),
 ('THE RESULT', ["Afterwards, people were tested on which words they remembered.",
                 "The words they had made themselves came back better than the words they had only read.",
                 "It held for opposites, rhymes, synonyms, every rule they tried. It's called the generation effect."], s_result),
 ('HOW BIG?', ["Was it a fluke? In 2007, researchers pooled eighty-six studies, with more than seventeen thousand people.",
               "The boost held up. On average, made words were remembered about nine percentage points better.",
               "That's not magic. But it's free, and you can use it today."], s_size),
 ('QUICK QUESTION', ["Quick question. Does this only work with words, or with numbers too, like a sum you work out yourself?"], s_quiz),
 ('NUMBERS', ["It works with numbers too. In that review, the boost for numbers was about twice the average size.",
              "Working out seven times eight yourself counts as making the answer.",
              "But with nonsense words, ones that mean nothing, the boost almost disappeared."], s_numbers),
 ('WHY?', ["So why does making a word help? Even the scientists who found it weren't sure.",
           "One idea they raised: to make the word, you have to pull it out of your own memory.",
           "And pulling something out of memory is itself a kind of practice."], s_why),
 ('USE IT', ["So when you study, don't just reread your notes. Leave gaps.",
             "Cover a key word, and write it back from its first letter.",
             "Or with a flashcard, say the answer out loud before you flip it."], s_use),
 ('RECAP', ["Three things to remember.",
            "One: a word you finish yourself sticks better than a word you only read.",
            "Two: across eighty-six studies, the boost averaged about nine percentage points.",
            "Three: so study with gaps. Make the answer before you look.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, what was tested, result, how to use it, payoff) ----------
def short_hook(c, T, t):
    s_hook(c, lambda i: (T(0) + 6 if i == 0 else (T(0) + 3 if i == 1 else (T(0) if i == 2 else (T(1) if i == 3 else -99)))), t)

def short_result(c, T, t):
    if T(1) < 0:
        s_result(c, lambda i: (T(0) + 5 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_size(c, lambda i: (T(1) + 4 if i == 0 else (T(1) if i == 1 else -99)), t)

def short_use(c, T, t):
    s_use(c, lambda i: (T(0) + 3 if i == 0 else (T(0) - .2 if i == 1 else (T(1) - .4 if i == 2 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Want to remember more of what you study? There's a simple trick, tested for decades.",
                   "Don't just read the answer. Make it yourself."], short_hook),
 ('THE TEST', ["In 1978, psychologists gave people word cards.",
               "Some read a whole pair, like rapid, fast.",
               "Others got rapid, F, and had to come up with fast themselves."], s_test),
 ('THE RESULT', ["The words people made themselves were remembered better. It's called the generation effect.",
                 "A 2007 review of eighty-six studies found the same boost: about nine percentage points on average."], short_result),
 ('USE IT', ["So when you study, cover the answer and write it from the first letter.",
             "Or say a flashcard's answer out loud before you flip it."], short_use),
 ('SO', ["So don't just read the answer.",
         "Make it, and it's more likely to stick."], card("Don't just read it.", "Make it.", size=96)),
]
SHORT_HITS = [(4, 1, 0.0)]
