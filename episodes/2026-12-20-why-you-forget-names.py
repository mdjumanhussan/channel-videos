"""Episode: if you always forget names, here's why (recognition vs recall; names have no meaning to hook onto).
Sources: University of York news, 14 Nov 2018, on Jenkins et al., 'I recognise your name but I can't remember your
face: an advantage for names in recognition memory', Quarterly Journal of Experimental Psychology (fair recognition test
of unfamiliar faces and names: as little as 64% of faces vs up to 83% of names; same photo 73% vs same name format 85%;
new photo 64% vs new typeface 83%; faces rely on recognition, names on recall, and recognition is easier; we only notice
a forgotten name after recognising the face). Mental Floss, 'Why is it easier to remember faces than names?' (recognising
a face is a yes/no judgment; retrieving a name is slower and more error-prone).
Rendell, Castel and Craik (2005), QJEP 58A(1) 54-71, describing McWeeny, Young, Hay and Ellis (1987): ambiguous words
such as Baker or Cook were better recalled as occupations than as surnames ('it is harder to recall that a person's
name is Baker than to recall that his occupation is a baker'); Cohen and Faulkner (1986): proper names of ordinary
people lack semantic associations. Gizmodo on the Baker-baker effect (jobs carry a web of associations such as the smell
of a bakery; a surname is just syllables).
Bredart (2019), 'Strategies to improve name learning: a review', European Psychologist: Morris, Jones and Hampson
(1978) imagery mnemonic, recall .79 trained vs .42 controls; the method is 'very effortful' and Patton (1994) found it
did not help during real conversations; Morris et al. (2005) retrieval practice .42 vs .17 for re-presenting the names;
Landauer and Bjork (1978) expanding retrieval schedules.
Bar heights are the published percentages."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'If You Always Forget Names, Here\'s Why'
VOICE, SPEED = 'am_michael', 0.9
SHORT_HOOK = 'Why do names vanish but faces stay?'       # 35 chars
HITS = [(0, 3, 0.0), (2, 2, 0.0), (4, 0, 0.0)]           # "not bad with names", "Names won.", "The baker."
THUMB = ['ALWAYS FORGET', 'NAMES?', "HERE'S WHY"]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.4, (3, 0): 3.4, (4, 0): 0.4}
SHORT_PAUSES = {(0, 0): 0.2, (3, 0): 0.2}
QZ = 6.5                                                  # length of the quiz line (set from tl.json after audio)

# Colour code: YE = the name (the thing that slips); CY = faces / recognition; PK = recall, the hard part; GR = what helps.
SKIN1, SKIN2, SKIN3 = (200, 140, 100), (235, 190, 160), (210, 160, 120)
HAIR1, HAIR2, HAIR3 = (40, 30, 34), (150, 80, 40), (90, 60, 40)
SHIRT1, SHIRT2, SHIRT3 = (90, 110, 200), (60, 150, 130), (170, 100, 160)
DARK = (8, 10, 22); TAGW = (240, 240, 248); TAGR = (220, 60, 80); QUIZ = (24, 52, 58)
BREAD = (210, 150, 80); OVEN = (120, 125, 145); FLOUR = (235, 230, 215); ROSE = (225, 40, 70); LEAFC = (70, 170, 110)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=70):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=70, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def bars(c, items, base, maxh, a, p, bg=BG, w=170):
    """items: (x, percent, colour, label). Bars grow with p; the number sits on top, the label underneath."""
    if a <= .01: return
    for x, v, col, lab in items:
        h = maxh * v / 100 * p
        c.rr(x - w / 2, base - max(h, 2), x + w / 2, base, 14, col, a, bg=bg)
        c.text(x, base - h - 34, f'{round(v * p)}%', 44, col, a * fd(p, .2), w='Bold', bg=bg)
        c.text(x, base + 30, lab, 28, INK, a, w='Medium', bg=bg)
    c.line([(items[0][0] - w * .8, base), (items[-1][0] + w * .8, base)], DIM, 3, a, bg)

# ---------- shapes ----------
def bust(c, x, y, s=1.0, skin=SKIN1, hair=HAIR1, shirt=SHIRT1, a=1.0, long=False, chef=False, bg=BG):
    """A friendly head and shoulders facing us; (x, y) is the centre of the face."""
    if a <= .01: return
    if long: c.rr(x - 96 * s, y - 70 * s, x + 96 * s, y + 110 * s, 60 * s, hair, a, bg=bg)
    c.rr(x - 120 * s, y + 80 * s, x + 120 * s, y + 260 * s, 90 * s, shirt, a, bg=bg)
    c.circ(x, y - 14 * s, 84 * s, hair, a, bg=bg)
    c.circ(x, y + 8 * s, 78 * s, skin, a, bg=hair)
    c.circ(x - 28 * s, y, 8 * s, DARK, a, bg=skin); c.circ(x + 28 * s, y, 8 * s, DARK, a, bg=skin)
    k = c.k
    c.d.arc(((x - 30 * s) * k, (y + 14 * s) * k, (x + 30 * s) * k, (y + 48 * s) * k), 20, 160,
            fill=mix(DARK, a, skin), width=max(1, int(5 * s * k)))
    if chef:
        for dx in (-50, 0, 50):
            c.circ(x + dx * s, y - 120 * s, 44 * s, TAGW, a, bg=bg)
        c.rr(x - 80 * s, y - 104 * s, x + 80 * s, y - 64 * s, 10 * s, TAGW, a, bg=bg)

def nametag(c, x, y, w, txt, a=1.0, col=DARK, size=54, cursor=False, t=0.0, bg=BG):
    """A 'HELLO my name is' sticker centred on (x, y)."""
    if a <= .01: return
    h = w * .62
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 22, TAGR, a, bg=bg)
    c.rr(x - w / 2 + 10, y - h / 2 + h * .36, x + w / 2 - 10, y + h / 2 - 10, 14, TAGW, a, bg=TAGR)
    c.text(x, y - h / 2 + h * .12, 'HELLO', w * .1, TAGW, a, w='Bold', bg=TAGR)
    c.text(x, y - h / 2 + h * .26, 'my name is', w * .06, TAGW, a, w='Medium', bg=TAGR)
    yb = y + h * .18
    if txt: c.text(x, yb, txt, size, col, a, w='Bold', bg=TAGW)
    else:
        c.line([(x - w * .32, yb + 26), (x + w * .32, yb + 26)], (180, 180, 195), 4, a, TAGW)
        if cursor and (t * 2) % 2 < 1.2: c.rr(x - w * .3, yb - 30, x - w * .3 + 8, yb + 22, 3, PK, a, bg=TAGW)

def bread(c, x, y, a, bg=BG):
    c.rr(x - 70, y - 34, x + 70, y + 34, 34, BREAD, a, bg=bg)
    for dx in (-30, 0, 30): c.line([(x + dx - 10, y - 20), (x + dx + 10, y + 20)], (160, 100, 50), 5, a, BREAD)

def flour(c, x, y, a, bg=BG):
    c.rr(x - 50, y - 60, x + 50, y + 60, 18, FLOUR, a, bg=bg)
    c.text(x, y + 6, 'FLOUR', 22, (120, 100, 80), a, w='Bold', bg=FLOUR)

def oven(c, x, y, a, bg=BG):
    c.rr(x - 66, y - 56, x + 66, y + 56, 12, OVEN, a, bg=bg)
    c.rr(x - 46, y - 20, x + 46, y + 40, 8, (255, 150, 60), a, bg=OVEN)
    for dx in (-36, -12, 12, 36): c.circ(x + dx, y - 38, 6, DARK, a, bg=OVEN)

def sun(c, x, y, a, bg=BG):
    for k in range(8):
        an = k * math.pi / 4
        c.line([(x + 46 * math.cos(an), y + 46 * math.sin(an)), (x + 66 * math.cos(an), y + 66 * math.sin(an))], YE, 6, a, bg)
    c.circ(x, y, 34, YE, a, bg=bg)

def rose(c, x, y, s, a, bg=BG):
    c.line([(x, y), (x + 30 * s, y + 70 * s)], LEAFC, 7 * s, a, bg)
    for dx, dy in ((-14, -6), (14, -6), (0, -18), (0, 6)):
        c.circ(x + dx * s, y + dy * s, 20 * s, ROSE, a, bg=bg)
    c.circ(x, y - 4 * s, 10 * s, (170, 20, 50), a, bg=ROSE)

# ---------- scenes ----------
def s_hook(c, T, t):
    """A new face says their name; the name dissolves; a week later the face is instantly familiar."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('You hear a ', INK), ('name', YE)],
                 [('30 seconds later: ', INK), ('gone', PK)],
                 [('But the ', INK), ('face', CY), ('? You know it anywhere', INK)],
                 [("You're not bad with names. It's an ", INK), ('unfair test', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    bust(c, 700, 500, 1.15, a=a0, long=True)
    # speech bubble with the name
    bx, by = 1260, 420
    c.rr(bx - 300, by - 110, bx + 300, by + 110, 60, CARD, a0, outline=INK, ow=3)
    c.d.polygon([((bx - 250) * c.k, (by + 60) * c.k), ((bx - 380) * c.k, (by + 150) * c.k), ((bx - 190) * c.k, (by + 100) * c.k)],
                fill=mix(CARD, a0))
    c.text(bx - 150, by, "Hi, I'm", 54, INK, a0, 'mm', 'Medium', bg=CARD)
    c.text(bx + 110, by, 'Priya!', 64, YE, a0 * (1 - m1), 'mm', 'Bold', bg=CARD)
    if m1 > .01:
        for k in range(3):
            c.text(bx + 40 + k * 60, by - 12 * math.sin(t * 3 + k), '?', 64, PK, m1, w='Bold', bg=CARD)
        c.text(bx, by + 170, '30 seconds later', 32, DIM, m1 * (1 - m2), w='Medium')
    if m2 > .01:
        g = .6 + .4 * math.sin(t * 4)
        c.circ(700, 520, 190, None, m2 * g, outline=CY, ow=7)
        tag(c, 1260, 660, 'next week: "I know you!"', CY, m2, size=34)
        c.check(940, 330, 70, GR, m2, fd(T(2), .2, .6))
    if m3 > .01:
        tag(c, 1060, 790, 'face: easy test', CY, m3, size=30); tag(c, 1460, 790, 'name: hard test', PK, m3, size=30)

def s_tests(c, T, t):
    """Left: a face and 'Seen before? YES / NO' (recognition). Right: a blank name tag with a blinking cursor (recall)."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A face asks: ', INK), ('seen it before?', CY)],
                 [('Recognition', CY), (': the answer is in front of you', INK)],
                 [('A name must come from ', INK), ('nowhere', PK)],
                 [('Recall', PK), (': much harder', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    c.rr(260, 260, 920, 820, 36, CARD, a0, outline=CY, ow=4)
    bust(c, 590, 420, .8, SKIN3, HAIR3, SHIRT2, a0, bg=CARD)
    c.rr(262, 600, 918, 818, 34, CARD, a0, bg=CARD)
    c.text(590, 650, 'Seen before?', 46, INK, a0, w='Bold', bg=CARD)
    for k, (lab, col) in enumerate((('YES', GR), ('NO', DIM))):
        x = 470 + k * 240
        on = m1 if k == 0 else 0
        c.rr(x - 90, 700, x + 90, 770, 35, mix(col, .25 + .75 * on, CARD), a0, outline=col, ow=3, bg=CARD)
        c.text(x, 735, lab, 40, INK if on < .5 else DARK, a0, w='Bold', bg=mix(col, .25 + .75 * on, CARD))
    if m1 > .01: tag(c, 590, 862, 'like multiple choice', CY, m1, size=28)
    if m2 > .01:
        c.rr(1000, 260, 1660, 820, 36, CARD, m2, outline=PK, ow=4)
        nametag(c, 1330, 520, 480, '', m2, cursor=True, t=t, bg=CARD)
        c.text(1330, 760, 'Say their name...', 42, INK, m2, w='Bold', bg=CARD)
    if m3 > .01: tag(c, 1330, 862, 'like a blank line', PK, m3, size=28)

def s_york(c, T, t):
    """The fair test: study faces and names, then 'seen before?' for both. Names win: 83% vs 64% (new photo)."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('2018: a ', INK), ('fair test', YE)],
                 [('Both get the ', INK), ('same question', CY), (': seen it before?', INK)],
                 [('Names', YE), (' won', INK)],
                 [("Faces aren't easier. They get the ", INK), ('easier test', CY)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    tag(c, 960, 300, 'University of York', DIM, a0, size=30)
    ra = fd(T(0), .8, .6) * (1 - m2)
    if ra > .01:
        for k in range(3):
            bust(c, 420 + k * 150, 420, .42, (SKIN1, SKIN2, SKIN3)[k], (HAIR1, HAIR2, HAIR3)[k], (SHIRT1, SHIRT2, SHIRT3)[k], ra)
        for k, nm in enumerate(('Tom', 'Lena', 'Omar')):
            nametag(c, 1200 + k * 170, 430, 150, nm, ra, size=30)
        c.text(960, 430, '+', 60, INK, ra, w='Bold')
    if m2 > .01:
        p = fd(T(2), .1, 1.2)
        bars(c, [(760, 64, CY, 'faces'), (1160, 83, YE, 'names')], 790, 300, m2, p)
        c.text(960, 860, 'Recognised after a new photo / a new typeface', 26, DIM, m2, w='Regular')
    if m3 > .01:
        c.text(1500, 650, 'Same test:', 34, INK, m3, w='Medium'); c.text(1500, 696, 'names win', 34, YE, m3, w='Bold')

def s_quiz(c, T, t):
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Easier to remember?', INK)], 1, size=70, bg=QUIZ)
    for k, (lab, col) in enumerate((('a baker', GR), ('a man called Baker', YE))):
        x = 620 + k * 680; a = fd(t, .4 + k * .4)
        c.rr(x - 300, 300, x + 300, 760, 40, CARD, a, outline=col, ow=6, bg=QUIZ)
        bust(c, x, 450, .7, SKIN3, HAIR3, SHIRT3 if k else (230, 230, 240), a, chef=(k == 0), bg=CARD)
        if k: nametag(c, x + 150, 560, 150, 'Baker', a, size=30, bg=CARD)
        c.text(x, 700, lab, 50, col, a, w='Bold', bg=CARD)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_baker(c, T, t):
    """Lines 0-1: the 1987 study, the job is easier. Lines 2-3: 'baker' has hooks (bread, flour, oven, early mornings);
    'Baker' has none and floats away."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('The ', INK), ('baker', GR), ('. Same word, as a job or a ', INK), ('name', YE)],
                 [('As a ', INK), ('job', GR), (', it was easier to recall', INK)],
                 [('A job comes with ', INK), ('hooks', GR)],
                 [('A name hooks onto ', INK), ('nothing', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    ac = a0 * (1 - m2)
    if ac > .01:
        tag(c, 960, 290, 'a 1987 study', DIM, ac, size=30)
        for k, (lab, col) in enumerate((('job: a baker', GR), ('name: Mr Baker', YE))):
            x = 620 + k * 680
            bust(c, x, 470, .8, SKIN3, HAIR3, (230, 230, 240) if k == 0 else SHIRT3, ac, chef=(k == 0))
            if k: nametag(c, x + 170, 600, 160, 'Baker', ac, size=32)
            c.text(x, 760, lab, 44, col, ac, w='Bold')
        if m1 > .01:
            c.check(860, 640, 80, GR, ac * m1, fd(T(1), .2, .6))
            tag(c, 620, 840, 'easier to recall', GR, ac * m1, size=30)
    if m2 > .01:
        cx, cy = 640, 560
        icons = ((bread, -230, -150, 'bread'), (flour, 230, -150, 'flour'), (oven, -230, 170, 'oven'), (sun, 230, 170, 'early mornings'))
        for k, (fn, dx, dy, lab) in enumerate(icons):
            ak = m2 * fd(T(2), .2 + k * .25)
            c.line([(cx, cy), (cx + dx * .78, cy + dy * .78)], GR, 5, ak)
            fn(c, cx + dx, cy + dy, ak)
            c.text(cx + dx, cy + dy + 90, lab, 28, INK, ak, w='Medium')
        c.circ(cx, cy, 100, CARD, m2, outline=GR, ow=6)
        c.text(cx, cy, 'baker', 50, GR, m2, w='Bold', bg=CARD)
        # the name: alone, and drifting away
        drift = m3 * (40 + 30 * math.sin(t * 1.4))
        an = m2 * (1 - .55 * m3)
        c.circ(1330, 560 - drift, 100, CARD, an, outline=YE, ow=6)
        c.text(1330, 560 - drift, 'Baker', 50, YE, an, w='Bold', bg=CARD)
        if m3 > .01:
            c.text(1330, 760, 'just a sound', 36, YE, m3, w='Bold')
            for k in range(6):
                an2 = k * math.pi / 3
                c.circ(1330 + 160 * math.cos(an2), 560 - drift + 160 * math.sin(an2), 8, DIM, m3 * .5)

def s_hookfix(c, T, t):
    """Fix 1: picture the name. A rose behind Rose's ear; then 79% vs 42% (Morris, Jones and Hampson, 1978)."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Fix 1: give the name a ', INK), ('hook', GR)],
                 [('Rose', YE), ('? Picture a rose behind her ear', INK)],
                 [('Turned names into ', INK), ('pictures', GR), (': far more recalled', INK)],
                 [('It works, but it takes ', INK), ('effort', PK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    x0 = 640 - 120 * m2
    bust(c, x0, 480, 1.1, SKIN2, HAIR2, SHIRT2, a0, long=True)
    nametag(c, x0 + 60, 700, 190, 'Rose', a0, size=40)
    if m1 > .01:
        pop = fd(T(1), .3, .5)
        rose(c, x0 + 95, 400, 1.3 * (.6 + .4 * pop), m1 * pop, bg=HAIR2)
        if m2 < .5: tag(c, x0 + 330, 330, 'picture it', GR, m1 * (1 - m2 * 2), size=30)
    if m2 > .01:
        p = fd(T(2), .1, 1.2)
        bars(c, [(1180, 79, GR, 'picture trick'), (1500, 42, DIM, 'no trick')], 790, 340, m2, p)
        c.text(1340, 860, 'Names recalled. Morris, Jones and Hampson, 1978', 26, DIM, m2, w='Regular')
    if m3 > .01:
        tag(c, x0, 300, 'hard mid-conversation', PK, m3, size=30)

def s_pull(c, T, t):
    """Fix 2: pull it back out, at growing gaps: hear it, say it back, seconds later, a minute later, goodbye.
    Then 42% vs 17% (Morris and others, 2005)."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Fix 2: ', INK), ('pull it back out', GR)],
                 [('Say it. Then recall it again, ', INK), ('later and later', GR)],
                 [('Practised recalling: ', INK), ('far more remembered', GR)],
                 [('Every pull is ', INK), ('practice', GR)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    xs = (330, 560, 820, 1160, 1590); labs = ('hear it', 'say it back', 'seconds later', 'a minute later', 'goodbye')
    ty = 420
    c.line([(xs[0], ty), (xs[-1], ty)], DIM, 4, a0)
    for k, (x, lab) in enumerate(zip(xs, labs)):
        on = 1.0 if k == 0 else (m1 * fd(T(1), .3 + k * .6) if m1 > .01 else 0)
        c.circ(x, ty, 26, GR if on > .5 else CARD, a0, outline=GR, ow=4)
        c.text(x, ty + 60, lab, 30, INK, a0 * (.4 + .6 * on), w='Medium')
        if on > .01 and k > 0:
            c.arrow(x, ty - 40, x, ty - 90, GR, 5, on * a0, 16)
        if on > .01:
            c.text(x, ty - 120, 'Priya', 34, YE, on * a0, w='Bold')
    if m2 > .01:
        p = fd(T(2), .1, 1.2)
        bars(c, [(780, 42, GR, 'practised recalling'), (1140, 17, DIM, 'just shown again')], 780, 380, m2, p)
        c.text(960, 862, 'Names remembered. Morris and others, 2005', 26, DIM, m2, w='Regular')
    if m3 > .01:
        c.check(1500, 650, 80, GR, m3, fd(T(3), .2, .6))

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Faces: recognise', 'Names: recall.', 'Recall is harder', CY),
            (2, 'Names slip:', 'no meaning', 'to hook onto', YE),
            (3, 'Give it a hook,', 'then pull it', 'back out', GR))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            bust(c, x - 100, 450 + dy, .45, a=a, bg=CARD)
            nametag(c, x + 110, 470 + dy, 170, '', a, bg=CARD)
        elif ln == 2:
            c.circ(x, 470 + dy, 80, CARD, a, outline=YE, ow=6, bg=CARD)
            c.text(x, 470 + dy, 'Baker', 40, YE, a, w='Bold', bg=CARD)
        else:
            rose(c, x - 60, 470 + dy, 1.4, a, bg=CARD)
            c.arrow(x + 70, 520 + dy, x + 70, 400 + dy, GR, 7, a, 22)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 34, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 34, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A smiling face whose name tag only says '???'."""
    bust(c, 1500, 470, 1.35, long=True)
    nametag(c, 1560, 760, 300, '???', 1, col=PK, size=70)

SCENES = [
 ('NAMES', ["You meet someone new. They tell you their name.",
            "Thirty seconds later, it's gone.",
            "But next week, you'd know their face anywhere.",
            "If that's you, you're not bad with names. Your memory is just being tested unfairly."], s_hook),
 ('TWO TESTS', ["Seeing a face again asks your brain one easy question. Have I seen this before?",
                "That's recognition. Like a multiple choice quiz. The answer is right in front of you.",
                "But saying a name means pulling one word out of nowhere.",
                "That's recall. Like a blank line on a test. It's much harder."], s_tests),
 ('A FAIR TEST', ["So in 2018, researchers at the University of York made it fair.",
                  "People studied new faces and new names. Then, for both, they were asked: have you seen this one before?",
                  "Names won. When the photo changed, people recognised as few as 64 percent of faces, but 83 percent of names.",
                  "So faces aren't easier to remember. They just get the easier test."], s_york),
 ('QUICK QUESTION', ["Quick question. Which is easier to remember? A man who is a baker, or a man called Baker?"], s_quiz),
 ('THE BAKER PUZZLE', ["The baker. In a 1987 study, people learned faces paired with words that can be a job or a name, like baker.",
                       "The same word was easier to recall as a job than as a name.",
                       "Because a baker comes with hooks. Bread, flour, an oven, early mornings.",
                       "The name Baker hooks onto nothing. It's just a sound. So it slips away."], s_baker),
 ('FIX ONE', ["So, fix number one. Give the name a hook.",
              "Meet a Rose? Picture a red rose tucked behind her ear.",
              "In a 1978 study, people trained to turn names into pictures like this recalled 79 percent of the names. Others recalled 42.",
              "It takes effort, though. And it's hard to do in the middle of a chat."], s_hookfix),
 ('FIX TWO', ["Fix number two is easier. Pull the name back out.",
              "Say it back when you hear it. Recall it again a few seconds later, then a minute later, and use it when you say goodbye.",
              "In one study, people who practised recalling names remembered 42 percent. Those just shown them again remembered 17.",
              "Every pull is practice for the moment you need it."], s_pull),
 ('RECAP', ["Three things to remember.",
            "One: a face only has to be recognised. A name has to be recalled, and that's harder.",
            "Two: names slip because they have no meaning to hook onto.",
            "Three: give a name a hook, and pull it back out a few times.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: name gone, face known (s_hook lines 0-2); line 1: the unfair test (s_hook line 3)."""
    if T(1) < 0: s_hook(c, lambda i: (T(0) + 2.5 if i == 0 else (T(0) + .3 if i == 1 else (T(0) - 2.0 if i == 2 else -99))), t)
    else: s_hook(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 6 if i == 1 else (T(1) + 3 if i == 2 else (T(1) if i == 3 else -99)))), t)

def short_tests(c, T, t):
    """Line 0: recognition (s_tests lines 0-1); line 1: recall (s_tests lines 2-3)."""
    if T(1) < 0: s_tests(c, lambda i: (T(0) + .5 if i == 0 else (T(0) - 3.0 if i == 1 else -99)), t)
    else: s_tests(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 6 if i == 1 else (T(1) if i == 2 else (T(1) - 2.6 if i == 3 else -99)))), t)

def short_york(c, T, t):
    """One line: the fair test and the bars (s_york lines 1-2)."""
    s_york(c, lambda i: (T(0) + 6 if i == 0 else (T(0) + 1.2 if i == 1 else (T(0) - 1.6 if i == 2 else -99))), t)

def short_baker(c, T, t):
    """Line 0: job vs name (s_baker lines 0-1); line 1: hooks vs nothing (s_baker lines 2-3)."""
    if T(1) < 0: s_baker(c, lambda i: (T(0) + .5 if i == 0 else (T(0) - 3.2 if i == 1 else -99)), t)
    else: s_baker(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 6 if i == 1 else (T(1) if i == 2 else (T(1) - 2.6 if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('NAMES', ["Why do you forget a name in seconds, but know the face for weeks?",
            "Because your brain gives them two very different tests."], short_q),
 ('TWO TESTS', ["Seeing a face asks one easy question. Have I seen this before? That's recognition.",
                "A name has to be pulled out of nowhere. That's recall, and it's much harder."], short_tests),
 ('A FAIR TEST', ["When researchers gave both the same easy test, people recognised names better than faces."], short_york),
 ('NO HOOKS', ["And names have no hooks. People recall a man who is a baker better than a man called Baker.",
               "The job comes with bread and ovens. The name is just a sound."], short_baker),
 ('SO', ["Names have nothing to hook onto.",
         "So give each name a hook, and pull it back out a few times."], card('Names have no hooks.', 'Give one a hook. Then recall it', size=76)),
]
SHORT_HITS = [(4, 1, 0.0)]
