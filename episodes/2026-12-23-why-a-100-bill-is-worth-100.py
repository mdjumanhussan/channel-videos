"""Episode: a $100 bill costs about 11 cents to print. Why is it worth $100? (fiat money, trust, inflation).
Sources: Federal Reserve Board FAQ 'How much does it cost to produce currency and coin?' (2025 variable printing cost:
$100 note 11.3 cents per note). Reserve Bank of Australia explainer 'What is Money?' (fish-and-tailor barter example:
'barter usually doesn't work very well'; gold coins and copper ingots had value in their own right; under the gold
standard countries converted paper money into a fixed amount of gold; fiat: not backed by a physical commodity such as
gold but by a directive from a government; 'Money has value because people trust that it has value today and will
continue having value in the future'; legal tender is a form of payment recognised by the legal system for a debt;
avoiding high inflation is a core function of central banks). Federal Reserve History, 'Nixon Ends Convertibility of
U.S. Dollars to Gold' (15 Aug 1971: foreign governments could no longer exchange their dollars for gold; the system
became in effect a fiat one). PBS Commanding Heights, 'Hyperinflation in Germany, 1914-1923' (before 1914 four or five
marks to the dollar; at the peak one trillion marks to one dollar; a cup of coffee 5,000 marks on the menu, a bill for
two cups 14,000). RBA explainer 'Australia's Inflation Target' (keep annual consumer price inflation between 2 and 3
per cent; much lower can limit monetary policy; low, stable inflation reduces uncertainty).
Our arithmetic, labelled on screen: at 2.5% a year prices double in ln 2 / ln 1.025 = 28.1 years; the x10 notes and
prices in the quiz scene are labelled Illustrative. The note drawn is a generic stylised note, not a real design."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why a $100 Bill Is Worth $100"
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = "Why is a $100 bill worth $100?"          # 30 chars
HITS = [(0, 2, 0.0), (4, 0, 0.0), (6, 1, 0.0)]          # 'buys $100 of groceries'; 'Trust.'; 'a trillion marks'
THUMB = ['11 CENTS', 'TO PRINT.', 'WORTH $100?']
THUMB_COLS = [PK, INK, GR]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.5, (3, 2): 0.9, (5, 1): 1.4}
SHORT_PAUSES = {(0, 1): 0.3}
CAPTION_FIXES = {'one hundred dollar': '$100', 'hundred dollar bill': '$100 bill'}

# Colour code: money / the note = GR; gold = GOLD; trust links = CY; prices and inflation = PK; central bank = PU.
NOTE = (62, 128, 88); NOTE2 = (96, 170, 120); NOTE_D = (36, 82, 56); GOLD = (240, 190, 60); COPPER = (200, 115, 70)
QUIZ_BG = (52, 26, 58); BANK = PU

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=64, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=64, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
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

# ---------- shapes ----------
def note(c, x, y, s=1.0, a=1.0, val='100', bg=BG):
    """A generic stylised banknote (not a real design): green, value in the corners, a plain oval in the middle."""
    if a <= .01: return
    w, h = 180 * s, 80 * s
    c.rr(x - w, y - h, x + w, y + h, 12 * s, NOTE, a, outline=NOTE2, ow=max(2, 4 * s), bg=bg)
    c.rr(x - w + 14 * s, y - h + 14 * s, x + w - 14 * s, y + h - 14 * s, 8 * s, None, a, outline=NOTE_D, ow=max(1, 2 * s), bg=bg)
    c.circ(x, y, 46 * s, mix(NOTE2, .7, NOTE), a, bg=bg)
    c.circ(x, y, 46 * s, None, a, outline=NOTE_D, ow=max(1, 3 * s), bg=bg)
    for sx, sy in ((-1, -1), (1, 1)):
        c.text(x + sx * (w - 48 * s), y + sy * (h - 34 * s), val, int(30 * s) or 1, (225, 245, 230), a, w='Bold', bg=NOTE)

def coin(c, x, y, r, col, a=1.0, lab='', bg=BG):
    if a <= .01: return
    c.circ(x, y, r, col, a, bg=bg); c.circ(x, y, r * .78, None, a, outline=mix((255, 255, 255), .35, col), ow=4, bg=col)
    if lab: c.text(x, y, lab, int(r * (.5 if len(lab) < 5 else .32)), (60, 40, 10), a, w='Bold', bg=col)

def gold_bar(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    poly(c, [(x - 90 * s, y + 40 * s), (x + 90 * s, y + 40 * s), (x + 60 * s, y - 30 * s), (x - 60 * s, y - 30 * s)], GOLD, a, bg)
    poly(c, [(x - 60 * s, y - 30 * s), (x + 60 * s, y - 30 * s), (x + 46 * s, y - 44 * s), (x - 46 * s, y - 44 * s)], mix((255, 240, 170), .9, GOLD), a, bg)
    c.text(x, y + 6 * s, 'GOLD', int(26 * s), (110, 70, 10), a, w='Bold', bg=GOLD)

def person(c, x, y, col, a=1.0, lab='', s=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y - 70 * s, 34 * s, col, a, bg=bg)
    c.rr(x - 50 * s, y - 28 * s, x + 50 * s, y + 70 * s, 40 * s, col, a, bg=bg)
    if lab: c.text(x, y + 110 * s, lab, int(28 * s), INK, a, w='Bold', bg=bg)

def fish(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    col = (120, 180, 210)
    poly(c, [(x + 50 * s, y), (x + 80 * s, y - 26 * s), (x + 80 * s, y + 26 * s)], col, a, bg)
    c.d.ellipse(((x - 60 * s) * c.k, (y - 24 * s) * c.k, (x + 56 * s) * c.k, (y + 24 * s) * c.k), fill=mix(col, a, bg))
    c.circ(x - 34 * s, y - 6 * s, 5 * s, (20, 30, 40), a, bg=col)

def shirt(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    col = (230, 120, 90)
    poly(c, [(x - 30 * s, y - 50 * s), (x - 70 * s, y - 30 * s), (x - 90 * s, y + 5 * s), (x - 60 * s, y + 18 * s), (x - 50 * s, y),
             (x - 50 * s, y + 60 * s), (x + 50 * s, y + 60 * s), (x + 50 * s, y), (x + 60 * s, y + 18 * s), (x + 90 * s, y + 5 * s),
             (x + 70 * s, y - 30 * s), (x + 30 * s, y - 50 * s), (x, y - 30 * s)], col, a, bg)

def bag(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    col = (190, 150, 100)
    c.rr(x - 80 * s, y - 60 * s, x + 80 * s, y + 90 * s, 14 * s, col, a, bg=bg)
    for k, (dx, cc, r) in enumerate(((-40, GR, 30), (10, PK, 26), (45, YE, 22))):
        c.circ(x + dx * s, y - 70 * s, r * s, cc, a, bg=bg)
    c.rr(x - 80 * s, y - 60 * s, x + 80 * s, y - 40 * s, 6 * s, mix(col, .8, (90, 60, 30)), a, bg=bg)

def shop(c, x, y, lab, col, a=1.0, kind=0, bg=BG):
    """A node in the chain of trust: a little building or a person, with a label."""
    if a <= .01: return
    c.circ(x, y, 92, CARD, a, outline=col, ow=4, bg=bg)
    if kind == 0: person(c, x, y + 20, col, a, '', .7, CARD)
    elif kind == 1:
        c.rr(x - 50, y - 10, x + 50, y + 50, 6, col, a, bg=CARD)
        poly(c, [(x - 62, y - 10), (x + 62, y - 10), (x + 50, y - 44), (x - 50, y - 44)], mix(col, .7, PK), a, CARD)
    elif kind == 2:
        for k in range(3): c.rr(x - 54 + k * 38, y - 30 + k * 0, x - 22 + k * 38, y + 46, 4, mix(col, .8 - .15 * k), a, bg=CARD)
    else:
        poly(c, [(x - 56, y), (x, y - 50), (x + 56, y)], col, a, CARD); c.rr(x - 42, y, x + 42, y + 50, 4, col, a, bg=CARD)
        c.rr(x - 12, y + 18, x + 12, y + 50, 3, CARD, a, bg=col)
    c.text(x, y + 132, lab, 30, col, a, w='Bold')

def bank(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    poly(c, [(x - 160 * s, y - 70 * s), (x + 160 * s, y - 70 * s), (x, y - 150 * s)], BANK, a, bg)
    for k in range(5):
        c.rr(x - 130 * s + k * 62 * s, y - 60 * s, x - 106 * s + k * 62 * s, y + 80 * s, 4 * s, mix(BANK, .85), a, bg=bg)
    c.rr(x - 170 * s, y + 80 * s, x + 170 * s, y + 104 * s, 6 * s, BANK, a, bg=bg)

def cup(c, x, y, s, a=1.0, bg=BG):
    if a <= .01: return
    col = (235, 230, 220)
    c.rr(x - 50 * s, y - 40 * s, x + 50 * s, y + 50 * s, 18 * s, col, a, bg=bg)
    c.circ(x + 60 * s, y, 22 * s, None, a, outline=col, ow=max(2, 8 * s), bg=bg)
    c.rr(x - 44 * s, y - 40 * s, x + 44 * s, y - 26 * s, 6 * s, (120, 78, 50), a, bg=col)
    c.rr(x - 80 * s, y + 50 * s, x + 80 * s, y + 62 * s, 6 * s, col, a, bg=bg)

def tag(c, x, y, txt, col, a=1.0, size=34, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 50
    poly(c, [(x - w / 2 - 24, y), (x - w / 2, y - 30), (x + w / 2, y - 30), (x + w / 2, y + 30), (x - w / 2, y + 30)], col, a, bg)
    c.circ(x - w / 2 - 4, y, 6, bg, a, bg=col)
    c.text(x + 6, y, txt, size, (25, 20, 30), a, w='Bold', bg=col)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('This note cost about ', INK), ('11 cents', PK), (' to print', INK)],
                 [('Paper. Ink. A few ', INK), ('security features', CY)],
                 [('Yet it buys ', INK), ('$100', GR), (' of groceries', INK)],
                 [('So where does the other ', INK), ('$99.89', YE), (' come from?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    bob = 8 * math.sin(t * 1.6)
    note(c, 640, 470 + bob, 1.7)
    pill(c, 640, 690, 'printing cost: 11.3 cents', PK, 1 - m3, 30)
    c.text(640, 750, 'US Federal Reserve, 2025 figure', 24, DIM, 1 - m3, w='Medium')
    if m1 > .01 and m3 < .99:
        for k, (lab, x) in enumerate((('paper', 420), ('ink', 640), ('security strip', 860))):
            pill(c, x, 315, lab, CY, m1 * fd(T(1), k * .35, .3) * (1 - m2), 26)
    if m2 > .01:
        bag(c, 1430, 520, 1.5, m2 * (1 - m3))
        c.arrow(900, 480, 1200, 480, GR, 6, m2 * (1 - m3), 22)
        c.text(1430, 720, '$100 of groceries', 34, GR, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        x0, x1, y = 300, 1620, 820
        g = fd(T(3), .2, .8)
        c.rr(x0, y - 34, x0 + 8, y + 34, 3, PK, m3)
        c.rr(x0 + 10, y - 34, x0 + 10 + (x1 - x0 - 10) * g, y + 34, 10, GR, m3)
        c.text(x0, y - 70, '11c', 30, PK, m3, 'lm', w='Bold')
        c.text(x1, y - 70, '$99.89', 30, YE, m3 * g, 'rm', w='Bold')
        c.text(1430, 520, '?', 200, YE, m3 * (.6 + .4 * math.sin(t * 4)), w='Bold')

def s_barter(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Imagine a world ', INK), ('without money', YE)],
                 [('You catch ', INK), ('fish', (120, 180, 210)), ('. You need ', INK), ('new clothes', (230, 120, 90))],
                 [('The tailor ', INK), ("doesn't want fish", PK), (' today', INK)],
                 [('Money', GR), (': sell to one person, buy from another', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    you, tailor, buyer = (620, 560), (1300, 560), (960, 420)
    person(c, *you, YE, a0, 'YOU')
    person(c, *tailor, (230, 120, 90), a0 * max(m1, .25), 'TAILOR')
    q = fd(T(3), .3, 1.2) if T(3) > 0 else 0
    q2 = fd(T(3), 1.6, 1.2) if T(3) > 0 else 0
    fx = you[0] - 140 + (buyer[0] - 140 - (you[0] - 140)) * q; fy = you[1] + (buyer[1] - 40 - you[1]) * q
    fish(c, fx, fy, 1.0, a0 * max(m1, .4))
    sx = tailor[0] + 150 + (you[0] + 150 - tailor[0] - 150) * q2
    shirt(c, sx, tailor[1], .9, a0 * m1)
    if m2 > .01:
        c.rr(1170, 330, 1470, 420, 30, CARD, m2 * (1 - m3), outline=PK, ow=3)
        c.text(1320, 375, 'no fish, thanks', 28, INK, m2 * (1 - m3), w='Medium', bg=CARD)
        c.cross(960, 560, 70, PK, m2 * (1 - m3))
        c.text(960, 680, 'no deal', 34, PK, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        person(c, buyer[0], buyer[1] - 40, CY, m3, '', .8)
        c.text(buyer[0], buyer[1] + 60, 'fish buyer', 26, CY, m3, w='Bold')
        nx = buyer[0] + (you[0] - buyer[0]) * q + (tailor[0] - you[0]) * q2
        ny = buyer[1] - 40 + (you[1] - 160 - buyer[1] + 40) * q + 0 * q2
        note(c, nx, ny, .45, m3)
        c.text(960, 820, 'money is something everyone accepts', 30, GR, m3 * q2, w='Bold')

def s_gold(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[("Money's value used to be ", INK), ('easy to explain', YE)],
                 [('Coins of ', INK), ('gold', GOLD), (' or ', INK), ('copper', COPPER), (': worth something themselves', INK)],
                 [('Paper notes could be ', INK), ('swapped for gold', GOLD)],
                 [('1971', YE), (': other countries could no longer swap dollars for gold', INK)]], size=54)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    ak = a0 * (1 - m2)
    coin(c, 760, 500 - 10 * math.sin(t * 2), 110, GOLD, ak, 'gold')
    coin(c, 1160, 500 + 10 * math.sin(t * 2), 110, COPPER, ak * max(.3, m1), 'copper')
    if m1 > .01: c.text(960, 700, 'the metal itself was valuable', 32, INK, m1 * (1 - m2), w='Medium')
    if m2 > .01:
        note(c, 620, 500, 1.0, m2)
        gold_bar(c, 1300, 500, 1.6, m2)
        sw = m2 * (1 - .7 * m3)
        c.arrow(840, 470, 1110, 470, GOLD, 6, sw, 20); c.arrow(1110, 530, 840, 530, GOLD, 6, sw, 20)
        c.text(975, 420, 'swap', 30, GOLD, sw, w='Bold')
        if m3 > .01:
            c.cross(975, 500, 110, PK, m3)
            x0, x1, y = 420, 1500, 760
            c.line([(x0, y), (x1, y)], DIM, 4, m3)
            px = x0 + (x1 - x0) * .7
            c.circ(px, y, 14, YE, m3)
            c.text(px, y + 46, '15 Aug 1971', 30, YE, m3, w='Bold')
            c.text(x0, y + 46, 'gold window open', 26, GOLD, m3, 'lm', w='Medium')
            c.text(x1, y + 46, 'closed', 26, PK, m3, 'rm', w='Medium')

def s_fiat(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Today: backed by ', INK), ('nothing you can hold', PK)],
                 [('This is called ', INK), ('fiat money', GR)],
                 [('So what keeps it worth ', INK), ('$100', GR), ('?', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    note(c, 700, 500, 1.5, a0)
    # where the gold used to be: a dashed empty outline
    for k in range(12):
        th = k * math.pi / 6
        c.line([(1330 + 130 * math.cos(th), 500 + 90 * math.sin(th)), (1330 + 130 * math.cos(th + .3), 500 + 90 * math.sin(th + .3))], DIM, 4, a0 * (1 - m1 * .5))
    c.text(1330, 500, 'no gold', 32, DIM, a0 * (1 - m2), w='Bold')
    c.text(1330, 640, 'behind it', 28, DIM, a0, w='Medium')
    if m1 > .01:
        pill(c, 700, 740, 'fiat: not backed by gold or any commodity', GR, m1, 28)
    if m2 > .01:
        c.text(1330, 500, '?', 220, YE, m2 * (.6 + .4 * math.sin(t * 4)), w='Bold')

def s_trust(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Trust', CY), ('. People trust it has value today, and tomorrow', INK)],
                 [('The shop takes it because its ', INK), ('supplier', CY), (' will', INK)],
                 [('The supplier takes it because the ', INK), ('landlord', CY), (' will', INK)],
                 [("It's a ", INK), ('chain', CY), ('. Each link holds because the next does', INK)],
                 [('The law adds a link: ', INK), ('legal tender', GR)]], size=54)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    a0 = fd(T(0), 0, .4)
    nodes = [(330, 'YOU', YE, 0), (760, 'SHOP', CY, 1), (1190, 'SUPPLIER', CY, 2), (1620, 'LANDLORD', CY, 3)]
    vis = [a0, max(a0 * .35, m1), max(a0 * .25, m1 * .35, m2), max(a0 * .2, m2)]
    for k, (x, lab, col, kind) in enumerate(nodes):
        shop(c, x, 480, lab, col if vis[k] > .5 else DIM, vis[k], kind)
    if a0 > .01 and m1 < .01:
        c.text(960, 760, '"Money has value because people trust that it has value today', 26, INK, a0, w='Medium')
        c.text(960, 800, 'and will continue having value in the future."  Reserve Bank of Australia', 26, DIM, a0, w='Medium')
    # the note passes along the chain
    steps = [(0, m1, T(1)), (1, m2, T(2)), (2, m2, T(2) - 1.4)]
    for k, (i, m, tt) in enumerate(steps):
        p = fd(tt, .3, 1.2) if tt > 0 else 0
        x0, x1 = nodes[i][0] + 100, nodes[i + 1][0] - 100
        if m > .01:
            c.arrow(x0, 480, x1, 480, CY if m3 > .01 else DIM, 5, m * (.4 + .6 * p), 18)
            if 0 < p < 1: note(c, x0 + (x1 - x0) * p, 400, .32, m)
    if m3 > .01:
        for k in range(3):
            x = (nodes[k][0] + nodes[k + 1][0]) / 2
            c.circ(x - 22, 480, 30, None, m3, outline=CY, ow=8); c.circ(x + 22, 480, 30, None, m3, outline=CY, ow=8)
    if m4 > .01:
        pill(c, 960, 800, 'legal tender: recognised as payment for a debt', GR, m4, 30)

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4)
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('Print ', INK), ('10x', YE), (' more notes. Everyone ', INK), ('10x richer', GR), ('?', INK)],
                 [('Pause and ', INK), ('guess', YE)],
                 [('No. Same stuff to buy, so ', INK), ('prices rise', PK)],
                 [('That rise in prices is ', INK), ('inflation', PK)]], size=58, bg=QUIZ_BG)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    # left: notes, x1 then x10
    many = fd(T(0), 1.5, 1.5) if T(0) > 0 else 0
    n = 1 + int(9 * many)
    for k in range(n):
        note(c, 470 + (k % 5) * 26, 640 - (k // 5) * 120 - (k % 5) * 14, .55, a0, bg=QUIZ_BG)
    c.text(520, 820, 'notes: x1' if n == 1 else 'notes: x10', 36, GR, a0, w='Bold', bg=QUIZ_BG)
    # right: the same three goods, their tags
    goods = ((1180, 'bread'), (1400, 'milk'), (1620, 'apples'))
    for k, (x, lab) in enumerate(goods):
        c.rr(x - 70, 470, x + 70, 610, 20, (80, 50, 80), a0, bg=QUIZ_BG)
        c.text(x, 540, lab, 30, INK, a0, w='Bold', bg=(80, 50, 80))
        up = fd(T(2), .4 + k * .25, .6) if T(2) > 0 else 0
        price = ('$3', '$2', '$4')[k]; big = ('$30', '$20', '$40')[k]
        tag(c, x, 680, big if up > .5 else price, PK if up > .5 else YE, a0, 30, QUIZ_BG)
    c.text(1400, 820, 'same goods', 36, INK, a0, w='Bold', bg=QUIZ_BG)
    if m1 > .01 and m2 < .01:
        r = 3.2 - T(1); c.circ(960, 560, 70, None, m1, outline=YE, ow=8, bg=QUIZ_BG)
        if r > 0: c.text(960, 560, str(int(r) + 1) if r < 3 else '3', 70, YE, m1, w='Bold', bg=QUIZ_BG)
    if m3 > .01: c.text(960, 380, 'Illustrative', 26, DIM, m3, w='Medium', bg=QUIZ_BG)
    else: c.text(960, 860, 'Illustrative numbers', 24, DIM, a0, w='Medium', bg=QUIZ_BG)

def s_broken(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Push it far enough, and the ', INK), ('chain snaps', PK)],
                 [('Germany, 1923', YE), (': prices rose and rose', INK)],
                 [('About ten years earlier: ', INK), ('4 or 5 marks', GR), (' per dollar', INK)],
                 [('Two coffees at 5,000 each. The bill: ', INK), ('14,000', PK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    ak = a0 * (1 - m1)
    if ak > .01:
        for k in range(4):
            x = 560 + k * 270; gap = 60 * fd(T(0), 1.0, .6) if k == 1 else 0
            c.circ(x - 40 - gap, 520, 60, None, ak, outline=CY if k != 1 else PK, ow=12)
            c.circ(x + 40 + gap * 0, 520, 60, None, ak, outline=CY if k != 1 else PK, ow=12)
    if m1 > .01:
        a1 = m1 * (1 - m3)
        c.text(960, 380, '1 US dollar =', 50, INK, a1, w='Bold')
        digits = '1,000,000,000,000'
        c.text(960, 500, typed(digits, fd(T(1), .3, 2.0)), 110, PK, a1, w='Bold')
        c.text(960, 600, 'marks, at the peak (about a trillion)', 32, INK, a1, w='Medium')
        if m2 > .01:
            c.text(960, 720, 'before: 1 dollar = 4 or 5 marks', 44, GR, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        for k in range(2):
            cup(c, 620 + k * 260, 500, 1.4, m3)
            tag(c, 620 + k * 260, 650, '5,000', YE, m3, 30)
        c.arrow(1020, 500, 1180, 500, DIM, 6, m3, 20)
        c.rr(1220, 370, 1560, 640, 24, (240, 236, 226), m3)
        c.text(1390, 430, 'BILL', 36, (40, 40, 50), m3, w='Bold', bg=(240, 236, 226))
        c.text(1390, 540, '14,000', 70, (190, 30, 60), m3 * fd(T(3), 1.2, .4), w='Bold', bg=(240, 236, 226))
        c.text(960, 800, 'one account from 1923 (PBS)', 26, DIM, m3, w='Medium')

def s_keeper(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Central banks', PU), (' keep money steady', INK)],
                 [("Australia's target: ", INK), ('2 to 3%', YE), (' inflation a year', INK)],
                 [('Not zero. ', INK), ('Low and steady', GR)],
                 [('At 2.5%, prices double in about ', INK), ('28 years', YE)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4)
    ak = a0 * (1 - m3)
    bank(c, 520, 560, 1.4, ak)
    c.text(520, 760, 'central bank', 30, PU, ak, w='Bold')
    if m1 > .01:
        # a gauge from 0 to 6 %, band 2-3 % highlighted
        cx, cy, r = 1300, 620, 230
        a1 = m1 * (1 - m3)
        for k in range(61):
            v = k / 10; th = math.pi + math.pi * v / 6
            col = YE if 2 <= v <= 3 else DIM
            c.line([(cx + (r - 20) * math.cos(th), cy + (r - 20) * math.sin(th)), (cx + r * math.cos(th), cy + r * math.sin(th))], col, 6 if col == YE else 3, a1)
        for v in (0, 2, 3, 6):
            th = math.pi + math.pi * v / 6
            c.text(cx + (r + 40) * math.cos(th), cy + (r + 40) * math.sin(th), f'{v}%', 28, YE if v in (2, 3) else DIM, a1, w='Bold')
        val = 2.5 + .3 * math.sin(t * 1.3) if m2 > .01 else 2.5 * fd(T(1), .2, 1.2)
        th = math.pi + math.pi * val / 6
        c.line([(cx, cy), (cx + (r - 40) * math.cos(th), cy + (r - 40) * math.sin(th))], INK, 8, a1)
        c.circ(cx, cy, 16, INK, a1)
        if m2 > .01: c.text(cx, cy + 80, 'low and steady, not zero', 32, GR, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        x0, x1, yb, yt = 420, 1500, 800, 340
        c.line([(x0, yb), (x1, yb)], DIM, 3, m3); c.line([(x0, yb), (x0, yt)], DIM, 3, m3)
        g = fd(T(3), .2, 2.0)
        pts = []
        for i in range(int(56 * g) + 1):
            yr = i / 2; v = 100 * 1.025 ** yr
            pts.append((x0 + (x1 - x0) * yr / 30, yb - (yb - yt) * (v - 100) / 110))
        c.line(pts, PK, 6, m3)
        c.text(x0 - 20, yb, '$100', 28, GR, m3, 'rm', w='Bold')
        y200 = yb - (yb - yt) * 100 / 110
        c.line([(x0, y200), (x1, y200)], DIM, 2, m3 * .6)
        c.text(x0 - 20, y200, '$200', 28, PK, m3, 'rm', w='Bold')
        xd = x0 + (x1 - x0) * 28.1 / 30
        c.circ(xd, y200, 12, YE, m3 * fd(T(3), 2.0, .4))
        c.text(xd, yb + 40, '28 years', 28, YE, m3 * fd(T(3), 2.0, .4), w='Bold')
        c.text(x0, yb + 40, 'today', 26, DIM, m3, w='Medium')
        c.text(1660, 600, 'price of a', 26, DIM, m3, w='Medium'); c.text(1660, 636, '$100 basket', 26, DIM, m3, w='Medium')
        c.text(960, 290, 'Our arithmetic: 2.5% a year, compounded', 26, DIM, m3, w='Medium')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'The value', "isn't in the paper:", 'about 11 cents', PK),
            (2, "It's worth $100", 'because everyone', 'trusts the next person', CY),
            (3, 'Print too much,', 'and that trust', 'wears away', YE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); y = 300 + (ln - 1) * 170; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 140, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 70, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: note(c, 520 + dx, y + 70, .32, a, bg=CARD)
        elif ln == 2:
            for k in range(3): c.circ(470 + dx + k * 40, y + 70, 20, None, a, outline=CY, ow=6, bg=CARD)
        else:
            tag(c, 530 + dx, y + 70, '$$$', PK, a, 26, CARD)
        c.text(680 + dx, y + 50, l1, 38, col, a, 'lm', w='Bold', bg=CARD)
        c.text(680 + dx, y + 98, l2 + ' ' + l3, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    for k in range(3):
        note(c, 1500 - k * 30, 330 + k * 26, 1.3, 1 - .25 * k)
    note(c, 1450, 400, 1.55, 1)
    c.rr(1230, 560, 1700, 650, 30, CARD, 1, outline=PK, ow=4)
    c.text(1465, 605, 'print cost: 11c', 44, PK, 1, w='Bold', bg=CARD)

SCENES = [
 ('THE NOTE', ["This hundred dollar bill cost about eleven cents to print.",
               "Paper, ink, a few security features. That's it.",
               "Yet a shop will hand you a hundred dollars of groceries for it.",
               "So where does the other ninety nine dollars and eighty nine cents come from?"], s_hook),
 ('BEFORE MONEY', ["Imagine a world without money.",
                   "You catch fish. You need new clothes.",
                   "But the tailor doesn't want fish today. So, no deal.",
                   "Money fixes that. Everyone accepts it, so you can sell your fish to one person, and buy clothes from another."], s_barter),
 ('THE OLD ANSWER', ["For a long time, money's value was easy to explain.",
                     "Coins were made of gold or copper, metals worth something on their own.",
                     "Later, paper notes could be swapped for a fixed amount of gold.",
                     "Then in nineteen seventy one, the US stopped letting other countries swap their dollars for gold."], s_gold),
 ('TODAY', ["Today, that note isn't backed by gold, or by anything you can hold.",
            "Money like this is called fiat money.",
            "So what keeps it worth a hundred dollars?"], s_fiat),
 ('THE CHAIN', ["Trust. As Australia's Reserve Bank puts it, money has value because people trust it has value today, and will in the future.",
                "The shop takes your note because it knows its supplier will take it.",
                "The supplier takes it because the landlord will.",
                "It's a chain. Each link holds because the next one does.",
                "And the law adds a link. Notes are legal tender, recognised as payment for a debt."], s_trust),
 ('QUICK QUESTION', ["So, if a country printed ten times more notes, would everyone be ten times richer?",
                     "Pause and guess.",
                     "No. There'd be more money, but the same bread and milk to buy. So prices would rise instead.",
                     "That rise in prices is called inflation."], s_quiz),
 ('WHEN TRUST BREAKS', ["Push it far enough, and the chain snaps.",
                        "In Germany in nineteen twenty three, prices rose so fast that, at the peak, one US dollar cost about a trillion marks.",
                        "About ten years earlier, it had cost four or five.",
                        "In one account, two coffees priced at five thousand marks each came to a bill of fourteen thousand."], s_broken),
 ('THE KEEPER', ["That's a big part of why central banks exist: to keep money's value steady.",
                 "Australia's Reserve Bank aims to keep inflation between two and three percent a year.",
                 "Not zero. Low and steady, so your money loses value slowly enough to plan around.",
                 "At two and a half percent a year, prices take about twenty eight years to double."], s_keeper),
 ('RECAP', ["Three things to remember.",
            "One: a note's value isn't in the paper. It cost about eleven cents.",
            "Two: it's worth a hundred dollars because everyone trusts the next person will take it.",
            "Three: print too much, and that trust, and the money's value, wear away.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_note(c, T, t):
    """Line 0: the 11-cent note (s_hook 0); line 1: buys $100 of groceries, then the gap (s_hook 2-3)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else (T(1) - .01 if i == 2 else (T(1) - 2.0 if i == 3 else -99)))), t)

def short_gold(c, T, t):
    """Line 0: notes once swapped for gold (s_gold 2); line 1: today backed by nothing (s_fiat 0)."""
    if T(1) < 0: s_gold(c, lambda i: (T(0) + 6 if i == 0 else (T(0) + 3 if i == 1 else (T(0) if i == 2 else -99))), t)
    else: s_fiat(c, lambda i: (T(1) if i == 0 else -99), t)

def short_trust(c, T, t):
    """Line 0: trust, shop and supplier (s_trust 0-1); line 1: landlord, the chain (s_trust 2-3)."""
    s_trust(c, lambda i: (T(0) if i == 0 else (T(0) - 1.6 if i == 1 else (T(1) if i == 2 else (T(1) - 2.4 if i == 3 else -99)))), t)

def short_print(c, T, t):
    """Line 0: print 10x more? (s_quiz 0); line 1: prices rise (s_quiz 2-3)."""
    s_quiz(c, lambda i: (T(0) if i == 0 else (T(1) - .01 if i == 1 else (T(1) if i == 2 else (T(1) - 2.2 if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('THE NOTE', ["A hundred dollar bill costs about eleven cents to print.",
               "Yet it buys a hundred dollars of groceries. So where's the rest from?"], short_note),
 ('NO GOLD', ["Paper money used to be swappable for gold.",
              "Today, it isn't backed by anything you can hold."], short_gold),
 ('THE CHAIN', ["It runs on trust. The shop takes your note because its supplier will.",
                "The supplier takes it because the landlord will. It's a chain of trust."], short_trust),
 ('PRINT MORE?', ["That's why printing more money doesn't make everyone richer.",
                  "There's the same stuff to buy, so prices just rise. That's inflation."], short_print),
 ('SO', ["It's not the paper that's worth a hundred dollars.",
         "It's everyone's trust that the next person will take it."], card('Not the paper.', 'Trust.', size=96)),
]
SHORT_HITS = [(4, 1, 0.0)]
