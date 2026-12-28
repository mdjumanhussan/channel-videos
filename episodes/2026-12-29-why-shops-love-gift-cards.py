"""Episode: why shops love selling you gift cards (cash upfront, breakage, gift-card money feels different).
Sources: Bankrate 'Gift cards survey', 23 Sep 2024, and its press release (YouGov for Bankrate, 19-21 Aug 2024, 2,373 US
adults, 1,010 with unused cards; 43% of US adults have at least one unused gift card, voucher or store credit, about
$27 billion outstanding; average unused value $244 among holders, median $100; 34% of all US adults have lost money on a
gift card; 20% let one expire, 17% lost one). Schneider Downs 'Gift cards: cash today, revenue later' (ASC 606: cash plus a
contract liability at sale; revenue when the card is redeemed; breakage recognised in proportion to redemptions).
Wikipedia 'Breakage (accounting)' (unredeemed gift cards; breakage revenue is almost entirely profitable; US unclaimed-
property laws can require turning the value over to the state). ScienceDaily 22 Dec 2014 (Helion and Gilovich: gift-card
recipients see using a card on everyday items like paper towels as a misuse and buy more hedonic items than with cash or
credit cards; Steffel, Williams and LeBoeuf: cards restricted to one retailer take longer to redeem than cards usable
anywhere). Reinholtz, Bartels and Parker 2015, JCR (BFI working paper abstract: six studies; shoppers with a retailer gift
card prefer products typical of that retailer more than people paying with more fungible money). ACCC 'Gift cards and
discount vouchers' (cards bought on or after 1 Nov 2019 must be redeemable for at least 3 years, with exceptions; expiry
date must be shown).
Survey bars use the real Bankrate percentages. The basket and drawer pictures are drawings, not data."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why Do Shops Love Gift Cards?"
VOICE, SPEED = 'am_michael', 0.93
SHORT_HOOK = "Why do shops love gift cards?"           # 29 chars
HITS = [(0, 3, 0.0), (3, 2, 0.0), (8, 1, 0.0)]          # title line; 'breakage'; 'money upfront'
THUMB = ['WHY SHOPS LOVE', 'SELLING YOU', 'GIFT CARDS']
THUMB_COLS = [INK, INK, PU]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.4, (3, 2): 0.3, (5, 1): 1.6, (8, 0): 0.3}
SHORT_PAUSES = {(0, 1): 0.3, (2, 1): 0.3}
CAPTION_FIXES = {}

# Colour code: gift card = PU; cash / money = YE; lost / breakage = PK; shop / goods = CY; your action / "used" = GR.
SKIN = (240, 196, 160); QUIZ_BG = (30, 44, 74); SHOPC = (44, 70, 120); CASH = (120, 200, 120)
CARDC = PU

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

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def small(c, x, y, txt, a, col=DIM, bg=BG, size=24):
    c.text(x, y, txt, size, col, a, w='Medium', bg=bg)

# ---------- shapes ----------
def gcard(c, x, y, s=1.0, a=1.0, col=CARDC, val='$50', bg=BG, grey=0.0):
    """Gift card centred at (x, y) with a bow; grey 0..1 fades it to a dull, unused look."""
    if a <= .01: return
    col = mix((90, 96, 130), grey, col) if grey > 0 else col
    w, h = 150 * s, 95 * s
    c.rr(x - w, y - h, x + w, y + h, 18 * s, col, a, bg=bg)
    c.rr(x - w, y - 18 * s, x + w, y + 18 * s, 2, mix(YE, .85, col), a, bg=col)
    c.rr(x + w * .25, y - h, x + w * .25 + 30 * s, y + h, 2, mix(YE, .85, col), a, bg=col)
    poly(c, [(x + w * .32, y - h + 4), (x + w * .02, y - h - 40 * s), (x + w * .02, y - h + 30 * s)], YE, a, bg)
    poly(c, [(x + w * .32, y - h + 4), (x + w * .62, y - h - 40 * s), (x + w * .62, y - h + 30 * s)], YE, a, bg)
    c.circ(x + w * .32, y - h + 4, 12 * s, YE, a, bg=bg)
    if val: c.text(x - w * .45, y - h * .55, val, int(46 * s), INK, a, w='Bold', bg=col)
    c.text(x - w * .45, y + h * .6, 'GIFT CARD', int(24 * s), INK, a, w='Bold', bg=col)

def person(c, x, y, s=1.0, a=1.0, col=(90, 110, 170), bg=BG):
    """Simple person icon standing on (x, y)."""
    if a <= .01: return
    c.rr(x - 34 * s, y - 100 * s, x + 34 * s, y, 26 * s, col, a, bg=bg)
    c.circ(x, y - 130 * s, 26 * s, SKIN, a, bg=bg)

def shop(c, x, y, s=1.0, a=1.0, sign='SHOP', bg=BG, happy=0.0):
    """Shop front standing on (x, y)."""
    if a <= .01: return
    w = 220 * s
    c.rr(x - w, y - 330 * s, x + w, y, 10, SHOPC, a, bg=bg)
    for k in range(6):
        col = CY if k % 2 == 0 else INK
        c.rr(x - w + k * w / 3, y - 360 * s, x - w + (k + 1) * w / 3, y - 300 * s, 4, col, a, bg=bg)
    c.rr(x - 150 * s, y - 280 * s, x + 150 * s, y - 220 * s, 10, CARD, a, bg=SHOPC)
    c.text(x, y - 250 * s, sign, int(36 * s), CY, a, w='Bold', bg=CARD)
    c.rr(x - 60 * s, y - 180 * s, x + 60 * s, y, 8, (24, 30, 62), a, bg=SHOPC)
    c.rr(x - 190 * s, y - 180 * s, x - 90 * s, y - 90 * s, 8, mix(CY, .35, SHOPC), a, bg=SHOPC)
    c.rr(x + 90 * s, y - 180 * s, x + 190 * s, y - 90 * s, 8, mix(CY, .35, SHOPC), a, bg=SHOPC)
    if happy > .01:
        c.circ(x + w + 40 * s, y - 360 * s, 44 * s, GR, a * happy, bg=bg)
        c.text(x + w + 40 * s, y - 360 * s, '$', int(56 * s), BG, a * happy, w='Bold', bg=GR)

def bill(c, x, y, s=1.0, a=1.0, txt='$50', bg=BG):
    if a <= .01: return
    c.rr(x - 90 * s, y - 45 * s, x + 90 * s, y + 45 * s, 10, CASH, a, bg=bg)
    c.circ(x, y, 30 * s, mix(INK, .4, CASH), a, bg=CASH)
    c.text(x, y, txt, int(34 * s), BG, a, w='Bold', bg=mix(INK, .4, CASH))

def drawer(c, x, y, a=1.0, n=5, bg=BG):
    """Open kitchen drawer with forgotten cards sticking out, front at y."""
    if a <= .01: return
    for k in range(n):
        gcard(c, x - 200 + k * 100, y - 70 - 12 * (k % 2), .55, a, val=None, grey=.55, bg=bg)
    c.rr(x - 330, y - 20, x + 330, y + 120, 14, (110, 80, 60), a, bg=bg)
    c.rr(x - 60, y + 40, x + 60, y + 60, 10, (60, 44, 34), a, bg=(110, 80, 60))

def coin(c, x, y, r, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, YE, a, bg=bg)
    c.circ(x, y, r * .72, None, a, outline=mix(BG, .3, YE), ow=3, bg=YE)

def basket(c, x, y, a=1.0, kind='treat', bg=BG, glow=0.0):
    """Shopping basket on (x, y) holding treats or everyday goods."""
    if a <= .01: return
    if glow > .01: c.rr(x - 230, y - 330, x + 230, y + 30, 40, mix(GR, .25 * glow, bg), a, bg=bg)
    if kind == 'treat':
        c.rr(x - 120, y - 250, x - 20, y - 120, 10, (120, 70, 50), a, bg=bg)               # chocolate box
        c.text(x - 70, y - 185, 'choc', 24, INK, a, w='Bold', bg=(120, 70, 50))
        poly(c, [(x + 10, y - 260), (x + 130, y - 210), (x + 10, y - 130)], (250, 220, 200), a, bg)   # cake slice
        c.circ(x + 40, y - 250, 14, PK, a, bg=bg)
        c.rr(x - 10, y - 140, x + 110, y - 110, 8, PK, a, bg=bg)
    else:
        for k in range(2):
            c.rr(x - 130 + k * 100, y - 260, x - 50 + k * 100, y - 110, 30, (235, 238, 245), a, bg=bg)   # paper towels
            c.circ(x - 90 + k * 100, y - 245, 12, (180, 184, 200), a, bg=(235, 238, 245))
        c.rr(x + 80, y - 220, x + 140, y - 110, 10, (230, 200, 120), a, bg=bg)                         # bread
    poly(c, [(x - 180, y - 120), (x + 180, y - 120), (x + 140, y), (x - 140, y)], (60, 90, 160), a, bg)
    for k in range(5):
        c.line([(x - 130 + k * 65, y - 110), (x - 110 + k * 55, y - 10)], (40, 60, 120), 4, a, (60, 90, 160))

def book(c, x, y, col, a=1.0, bg=BG):
    if a <= .01: return
    c.rr(x - 22, y - 120, x + 22, y, 6, col, a, bg=bg)
    c.line([(x - 12, y - 100), (x + 12, y - 100)], INK, 3, a, col)

def jar(c, x, y, label, col, fill, a=1.0, bg=BG):
    """Money jar standing on (x, y) filled to 'fill' (0..1)."""
    if a <= .01: return
    c.rr(x - 110, y - 260, x + 110, y, 30, CARD, a, outline=col, ow=4, bg=bg)
    if fill > .02: c.rr(x - 96, y - 14 - 230 * fill, x + 96, y - 14, 22, mix(col, .55, CARD), a, bg=CARD)
    c.rr(x - 80, y - 290, x + 80, y - 255, 10, col, a, bg=bg)
    c.text(x, y + 40, label, 32, col, a, w='Bold', bg=bg)

def calendar(c, x, y, a, big='3', sub='YEARS', col=GR, bg=BG):
    if a <= .01: return
    c.rr(x - 130, y - 140, x + 130, y + 140, 20, CARD, a, outline=col, ow=4, bg=bg)
    c.rr(x - 130, y - 140, x + 130, y - 80, 20, col, a, bg=bg)
    for k in (-60, 60): c.rr(x + k - 8, y - 165, x + k + 8, y - 115, 6, INK, a, bg=bg)
    c.text(x, y + 10, big, 110, col, a, w='Bold', bg=CARD)
    c.text(x, y + 95, sub, 32, INK, a, w='Bold', bg=CARD)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('About ', INK), ('4 in 10', YE), (' US adults have an ', INK), ('unused gift card', PU)],
                 [('Together: about ', INK), ('$27 billion', YE), (' sitting unspent', INK)],
                 [('And the shops that sold them? ', INK), ('Happy', GR)],
                 [('Why shops love selling you ', INK), ('gift cards', PU)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ap = a0 * (1 - m1)
    if ap > .01:
        holders = (1, 3, 6, 8)
        for k in range(10):
            x = 330 + k * 140
            on = k in holders
            person(c, x, 760, 1.0, ap * fd(T(0), k * .06, .3), col=(PU if on else (70, 80, 120)))
            if on: gcard(c, x, 560, .32, ap * fd(T(0), 1.0 + k * .08, .3), val=None)
        small(c, 960, 830, '43% of US adults (Bankrate / YouGov survey, Aug 2024)', ap)
    am = m1 * (1 - m3)
    if am > .01:
        drawer(c, 640, 640, am)
        v = 27 * fd(T(1), .3, 1.4)
        c.text(640, 840, f'${v:.0f} billion', 52, YE, am, w='Bold')
        shop(c, 1380, 800, .9, am * (m2 if m2 > .01 else .0), happy=m2)
    if m3 > .01:
        gcard(c, 960, 560, 1.9, m3 * fd(T(3), 0, .5), val='?')
        for k in range(8):
            ang = t * .6 + k * math.pi / 4
            coin(c, 960 + 470 * math.cos(ang), 560 + 250 * math.sin(ang), 26, m3 * .8)

def s_upfront(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Your aunt buys you a ', INK), ('$50 gift card', PU), (' in December', INK)],
                 [('The shop gets her ', INK), ('$50 that same day', YE)],
                 [('But it hands over ', INK), ('nothing yet', CY)],
                 [('Cash ', YE), ('now', YE), ('. Goods ', CY), ('later', CY)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    person(c, 330, 720, 1.4, a0, col=PK)
    c.text(330, 770, 'aunt', 30, PK, a0, w='Bold')
    shop(c, 1000, 720, 1.0, a0, sign='SHOP')
    person(c, 1620, 720, 1.4, a0 * (.5 + .5 * m2), col=GR)
    c.text(1620, 770, 'you', 30, GR, a0 * (.5 + .5 * m2), w='Bold')
    gcard(c, 1620 if m1 > .01 else 470, 430 if m1 > .01 else 560, .55, a0 * fd(T(0), .8, .4))
    if m1 > .01:
        p = fd(T(1), .2, 1.0)
        bill(c, 450 + (900 - 450) * p, 560 - 60 * math.sin(p * math.pi), 1.0, m1)
        c.text(1000, 300, '+$50 today', 40, YE, m1 * fd(T(1), 1.1, .4), w='Bold')
    if m2 > .01:
        for k, (lab, col) in enumerate((('shirt', CY), ('book', CY), ('shoes', CY))):
            pill(c, 1000 - 140 + k * 140, 790, lab, col, m2 * (1 - m3 * .5), 26)
        c.arrow(1240, 620, 1480, 620, DIM, 5, m2 * (1 - m3 * .5), 18)
        c.cross(1360, 620, 34, PK, m2 * (1 - m3 * .5))
    if m3 > .01:
        c.line([(300, 850), (1650, 850)], DIM, 4, m3)
        pill(c, 520, 850, 'cash: NOW', YE, m3, 28)
        pill(c, 1420, 850, 'goods: LATER', CY, m3 * fd(T(3), .5, .4), 28)

def s_iou(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('To an accountant, the card is an ', INK), ('IOU', CY)],
                 [('The $50 is money the shop ', INK), ('still owes', PK)],
                 [('It only becomes a ', INK), ('sale', GR), (' when you spend it', INK)]], size=60)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    ax = 560
    c.rr(ax - 300, 300, ax + 300, 820, 20, (238, 232, 210), a0)
    c.text(ax, 380, 'I  O  U', 80, (40, 40, 60), a0, w='Bold', bg=(238, 232, 210))
    c.line([(ax - 230, 450), (ax + 230, 450)], (150, 140, 120), 3, a0, (238, 232, 210))
    c.text(ax, 540, 'one $50 thing', 44, (40, 40, 60), a0, w='Bold', bg=(238, 232, 210))
    c.text(ax, 620, 'from our shelves', 40, (40, 40, 60), a0, w='Medium', bg=(238, 232, 210))
    gcard(c, ax, 740, .45, a0, bg=(238, 232, 210))
    bx = 1330
    if m1 > .01:
        c.rr(bx - 360, 300, bx + 360, 600, 24, CARD, m1, outline=DIM, ow=3)
        c.text(bx, 345, "the shop's books", 32, DIM, m1, w='Bold', bg=CARD)
        c.text(bx - 320, 430, 'cash in', 38, INK, m1, 'lm', w='Bold', bg=CARD)
        c.text(bx + 320, 430, '+$50', 44, YE, m1, 'rm', w='Bold', bg=CARD)
        c.text(bx - 320, 520, 'still owed to you', 38, INK, m1 * fd(T(1), .6, .4), 'lm', w='Bold', bg=CARD)
        c.text(bx + 320, 520, '$50', 44, PK, m1 * fd(T(1), .6, .4), 'rm', w='Bold', bg=CARD)
    if m2 > .01:
        c.rr(bx - 360, 650, bx + 360, 820, 24, CARD, m2, outline=GR, ow=4)
        gcard(c, bx - 200, 735, .38, m2, bg=CARD)
        c.arrow(bx - 110, 735, bx + 20, 735, GR, 5, m2, 16, )
        c.text(bx + 180, 735, 'SALE', 54, GR, m2 * fd(T(2), .6, .4), w='Bold', bg=CARD)
        c.check(bx + 310, 735, 34, GR, m2, fd(T(2), .8, .4))

def s_breakage(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Some cards are ', INK), ('never spent', PK)],
                 [('Lost. Forgotten. ', PK), ('Expired.', PK)],
                 [('The industry word for it: ', INK), ('breakage', PK)],
                 [('For the shop, that\'s ', INK), ('almost pure profit', GR)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    used = (0, 1, 3, 4, 6)
    for k in range(8):
        x = 330 + (k % 4) * 240; y = 420 + (k // 4) * 260
        dead = k not in used
        g = (fd(T(0), .6, .6) if dead else 0) * a0
        gcard(c, x, y, .62, a0 * (1 - m2 * (0 if dead else .7)), val=None, grey=g)
        if not dead and T(0) > .9: c.check(x + 70, y - 40, 22, GR, a0 * (1 - m2), fd(T(0), .9, .3))
    if m1 > .01:
        for k, (lab, kk) in enumerate((('lost', 2), ('forgotten', 5), ('expired', 7))):
            x = 330 + (kk % 4) * 240; y = 420 + (kk // 4) * 260
            pill(c, x, y + 95, lab, PK, m1 * fd(T(1), k * .45, .3), 26)
    if m2 > .01:
        bx, by = 1490, 520
        c.text(bx, by, 'BREAKAGE', 80, PK, m2, w='Bold')
        c.line([(bx - 60, by - 50), (bx - 20, by), (bx - 50, by + 10), (bx - 10, by + 50)], BG, 7, m2 * fd(T(2), .5, .3), PK)
        small(c, bx, by + 70, 'value of cards never redeemed', m2, INK, size=28)
    if m3 > .01:
        bx = 1490
        for k in range(5):
            coin(c, bx - 120 + k * 60, 780 - 30 * fd(T(3), k * .12, .4), 30, m3)
        c.text(bx, 860, 'no goods handed over', 30, GR, m3, w='Bold')

def s_survey(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('2024 survey: ', DIM), ('about 2,400', INK), (' American adults', INK)],
                 [('About ', INK), ('1 in 3', PK), (' had lost money on a gift card', INK)],
                 [('20%', PK), (' let one expire. ', INK), ('17%', PK), (' lost one', INK)],
                 [('Card holders\' average unspent value: ', INK), ('$244', YE)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        for k in range(60):
            x = 420 + (k % 15) * 77; y = 420 + (k // 15) * 120
            person(c, x, y + 60, .45, a0 * fd(T(0), k * .015, .3))
    if m1 > .01:
        rows = (('lost money on a gift card', .34, '34%', m1),
                ('let one expire', .20, '20%', m2),
                ('lost a card', .17, '17%', m2 * fd(T(2), .6, .4) if m2 > .01 else 0))
        x0, w = 760, 760
        for k, (lab, v, txt, m) in enumerate(rows):
            if m <= .01: continue
            y = 330 + k * 120
            aa = m * (1 - m3 * .55)
            c.text(x0 - 30, y, lab, 32, INK, aa, 'rm', w='Bold')
            c.rr(x0, y - 30, x0 + w, y + 30, 30, (44, 52, 100), aa)
            c.rr(x0, y - 30, x0 + w * v * fd(T(1 if k == 0 else 2), .2, .8), y + 30, 30, PK, aa)
            c.text(x0 + w * v + 60, y, txt, 38, PK, aa, w='Bold')
        small(c, 960, 860, 'Bankrate / YouGov, Aug 2024: 2,373 US adults', m1)
    if m3 > .01:
        c.rr(560, 640, 1360, 820, 30, CARD, m3, outline=YE, ow=4)
        gcard(c, 720, 730, .4, m3, val=None, bg=CARD)
        c.text(1080, 710, '$244', 76, YE, m3, w='Bold', bg=CARD)
        c.text(1080, 778, 'average unspent (median $100)', 26, INK, m3, w='Medium', bg=CARD)

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('Quick question: a ', INK), ('$50 supermarket card', PU), ('. What do you buy?', INK)],
                 [('Everyday stuff, or a ', INK), ('treat', PK), ('? Pause and guess', YE)],
                 [('People spending gift cards lean toward ', INK), ('treats', PK)],
                 [('Paper towels feel like ', INK), ('wasting a present', YE)]], size=54, bg=QUIZ_BG)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    if m1 < .01:
        gcard(c, 960, 560, 1.4, a0, val='$50', bg=QUIZ_BG)
        small(c, 960, 800, 'SUPERMARKET', a0, CY, QUIZ_BG, 34)
    if m1 > .01:
        lx, rx = 560, 1360
        basket(c, lx, 760, m1, 'everyday', QUIZ_BG, glow=0)
        basket(c, rx, 760, m1, 'treat', QUIZ_BG, glow=m2)
        c.text(lx, 820, 'everyday', 34, CY, m1, w='Bold', bg=QUIZ_BG)
        c.text(rx, 820, 'treat', 34, PK, m1, w='Bold', bg=QUIZ_BG)
        if m2 < .01:
            r = 3.6 - T(1) + 1.6
            c.circ(960, 560, 56, None, m1, outline=YE, ow=8, bg=QUIZ_BG)
            c.text(960, 560, str(max(1, min(3, int(r)))) if r > 0 else '?', 60, YE, m1, w='Bold', bg=QUIZ_BG)
    if m2 > .01:
        c.check(1560, 420, 44, GR, m2, fd(T(2), .3, .4))
        small(c, 960, 870, 'Helion and Gilovich (reported 2014)', m2, DIM, QUIZ_BG)
    if m3 > .01:
        c.rr(330, 330, 790, 430, 24, CARD, m3, outline=YE, ow=3, bg=QUIZ_BG)
        c.text(560, 380, '"a waste of a gift"', 34, YE, m3, w='Bold', bg=CARD)

def s_typical(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A card for one shop pulls you to ', INK), ("that shop's", CY), (' usual things', INK)],
                 [('Six studies: card payers chose ', INK), ('typical', CY), (' items more than cash payers', INK)],
                 [('Gift money feels like a ', INK), ('different kind of money', PU)]], size=56)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if True:
        ab = a0 * (1 - m2)
        if ab > .01:
            shop(c, 520, 800, 1.0, ab, sign='BOOKS')
            gcard(c, 520, 330, .5, ab, val='$50')
            # shelf: typical (books) vs atypical (mug, lamp)
            sx = 1100
            c.rr(sx - 40, 640, sx + 680, 660, 6, (110, 80, 60), ab)
            for k in range(7):
                book(c, sx + k * 50, 640, (CY, GR, PK, YE, PU, CY, GR)[k], ab)
            c.rr(sx + 420, 560, sx + 500, 640, 14, INK, ab)                      # mug
            c.circ(sx + 515, 600, 22, None, ab, outline=INK, ow=8)
            c.line([(sx + 610, 640), (sx + 610, 540)], DIM, 6, ab)               # lamp
            poly(c, [(sx + 560, 540), (sx + 660, 540), (sx + 630, 490), (sx + 590, 490)], YE, ab)
            c.text(sx + 160, 700, 'typical', 30, CY, ab, w='Bold')
            c.text(sx + 520, 700, 'not typical', 30, DIM, ab, w='Bold')
            if m1 > .01:
                c.rr(sx - 60, 760, sx + 700, 860, 24, CARD, m1 * ab, outline=CY, ow=3)
                c.text(sx + 320, 810, 'gift card in hand: the books win more often', 28, CY, m1 * ab, w='Bold', bg=CARD)
    if m2 > .01:
        jar(c, 720, 720, 'my money', YE, .55 + .05 * math.sin(t), m2)
        jar(c, 1200, 720, 'gift money', PU, .55 + .05 * math.sin(t + 1), m2)
        c.text(960, 520, '≠', 120, INK, m2, w='Bold')
        small(c, 960, 845, 'same dollars, two mental accounts', m2, INK, size=28)

def s_tips(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So what can ', INK), ('you', GR), (' do?', INK)],
                 [('Spend cards ', INK), ('soon', GR), (', before they get lost', INK)],
                 [('Australia: since Nov 2019, most cards last ', INK), ('at least 3 years', GR)],
                 [('Giving one? ', INK), ('Any-shop cards', GR), (' get used sooner', INK)]], size=56)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    xs = (420, 960, 1500)
    for k, m in enumerate((m1, m2, m3)):
        x = xs[k]
        aa = a0 * (.25 + .75 * m)
        c.rr(x - 240, 280, x + 240, 860, 30, CARD, aa, outline=GR if m > .01 else (44, 52, 100), ow=4)
        c.text(x, 330, str(k + 1), 50, GR, aa, w='Bold', bg=CARD)
        if k == 0:
            gcard(c, x, 560, .7, aa, val='$50', bg=CARD)
            c.arrow(x - 60, 690, x + 60, 690, GR, 6, aa, 18)
            c.text(x, 780, 'use it this month', 32, GR, aa, w='Bold', bg=CARD)
        elif k == 1:
            calendar(c, x, 560, aa, '3', 'YEARS', GR, CARD)
            c.text(x, 760, 'check the date', 32, GR, aa, w='Bold', bg=CARD)
            c.text(x, 810, 'some cards are exempt', 24, DIM, aa, w='Medium', bg=CARD)
        else:
            gcard(c, x, 480, .55, aa, val='ANY', bg=CARD)
            gcard(c, x, 680, .55, aa, val='ONE', grey=.5, bg=CARD)
            c.text(x, 805, 'any-shop: used sooner', 28, GR, aa, w='Bold', bg=CARD)

def s_answer(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So why do shops love ', INK), ('gift cards', PU), ('?', INK)],
                 [('They get your money ', INK), ('upfront', YE)],
                 [('Some of it is ', INK), ('never spent', PK)],
                 [('The rest often buys ', INK), ('treats', PK), (' from ', INK), ('their shelves', CY)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01: gcard(c, 960, 540, 1.3, a0, val='$50')
    tiles = ((m1, 'MONEY FIRST', YE, 'cash on day one'), (m2, 'BREAKAGE', PK, 'never redeemed'),
             (m3, 'TREATS', PU, 'from their own shelves'))
    for k, (m, big, col, sub) in enumerate(tiles):
        if m <= .01: continue
        x = 400 + k * 560
        c.rr(x - 240, 320 + 30 * (1 - m), x + 240, 820 + 30 * (1 - m), 34, CARD, m, outline=col, ow=4)
        if k == 0: bill(c, x, 500, 1.3, m, bg=CARD)
        elif k == 1: gcard(c, x, 500, .6, m, val=None, grey=.6, bg=CARD)
        else: basket(c, x, 620, m, 'treat', CARD)
        c.text(x, 700, big, 48, col, m, w='Bold', bg=CARD)
        c.text(x, 760, sub, 28, INK, m, w='Medium', bg=CARD)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Cash now, goods later', 'a gift card is an IOU from the shop', YE),
            (2, 'Unspent cards are breakage', 'almost pure profit for the shop', PK),
            (3, 'Spend yours soon', 'and on what you actually want', GR))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: bill(c, 470 + dx, y + 72, .55, a, bg=CARD)
        elif ln == 2: gcard(c, 470 + dx, y + 76, .28, a, val=None, grey=.6, bg=CARD)
        else: c.check(470 + dx, y + 72, 30, GR, a, 1)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    gcard(c, 1500, 470, 1.25, 1, val='$50')
    drawer(c, 1500, 820, 1)

SCENES = [
 ('THE QUESTION', ["Right now, about four in ten American adults have a gift card they haven't used.",
                   "Together, that's around twenty-seven billion dollars, sitting in drawers and wallets.",
                   "And the shops that sold those cards? They're happy about it.",
                   "Here's why shops love selling you gift cards."], s_hook),
 ('CASH FIRST', ["Say your aunt buys you a fifty-dollar gift card in December.",
                 "The shop gets her fifty dollars that same day.",
                 "But it doesn't have to hand over anything yet. Not a shirt, not a book.",
                 "It holds real cash now, and owes you goods later."], s_upfront),
 ('AN IOU', ["To an accountant, that card is like an IOU.",
             "The fifty dollars sits on the shop's books as money it still owes you.",
             "It only counts as a sale when you walk in and spend it."], s_iou),
 ('BREAKAGE', ["But some cards are never spent at all.",
               "They get lost, forgotten, or they expire.",
               "The industry has a name for that money: breakage.",
               "The shop never hands over any goods for it, so it's almost pure profit."], s_breakage),
 ('HOW OFTEN', ["How common is this? A 2024 survey asked about twenty-four hundred American adults.",
                "About one in three said they'd lost money on a gift card.",
                "Twenty percent had let one expire. Seventeen percent had simply lost one.",
                "And people still holding cards had, on average, two hundred and forty-four dollars unspent."], s_survey),
 ('QUICK QUESTION', ["Now, a question. You get a fifty-dollar supermarket gift card. What do you buy?",
                     "Everyday groceries, or a treat? Pause and guess.",
                     "Psychologists found that people spending gift cards lean toward treats.",
                     "Using a present on paper towels feels like wasting it."], s_quiz),
 ('THEIR SHELVES', ["And a card for one shop pulls you toward that shop's usual things.",
                    "In six studies, people paying with a store's gift card chose the store's typical products more often than people paying with ordinary money.",
                    "Gift card money just feels like a different kind of money."], s_typical),
 ('WHAT TO DO', ["So what can you do?",
                 "Spend gift cards soon, before they get lost in a drawer.",
                 "In Australia, since November 2019, most gift cards must last at least three years. Check the date on yours.",
                 "And if you're giving one, cards that work in lots of shops tend to get used sooner than cards for just one."], s_tips),
 ('THE ANSWER', ["So why do shops love gift cards?",
                 "They get your money upfront.",
                 "Some of it is never spent at all.",
                 "And the rest often goes on treats from their own shelves."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: a gift card gives the shop cash now, and you goods later.",
            "Two: cards that are never spent are called breakage, and they're almost pure profit.",
            "Three: spend yours soon, and on what you actually want.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: 4 in 10 have an unused card (s_hook 0); line 1: why shops love them (s_hook 3)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 3 else (T(1) - .01 if i in (1, 2) and T(1) > -.1 else -99))), t)

def short_cash(c, T, t):
    """Line 0: shop gets the cash that day (s_upfront 1); line 1: hands over nothing yet (s_upfront 2)."""
    s_upfront(c, lambda i: (T(0) + 4 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else -99))), t)

def short_breakage(c, T, t):
    """Lines 0-1: lost / breakage (s_breakage 1-3); line 2: 1 in 3 lost money (s_survey 1)."""
    if T(2) < -.1:
        s_breakage(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else (T(1) - 1.6 if i == 3 else -99)))), t)
    else:
        s_survey(c, lambda i: (T(2) + 4 if i == 0 else (T(2) if i == 1 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["About four in ten American adults have a gift card they haven't used.",
                   "So why do shops love selling them so much? It comes down to timing."], short_hook),
 ('CASH FIRST', ["The shop gets the cash the day the card is sold.",
                 "But it hands over nothing, not a shirt, not a book, until you spend it."], short_cash),
 ('NEVER SPENT', ["And some cards are never spent. They get lost, forgotten, or expire.",
                  "Shops call that breakage, and it's almost pure profit.",
                  "In a 2024 survey, about one in three Americans had lost money on a gift card."], short_breakage),
 ('SO', ["So shops get your money first, and sometimes they keep all of it.",
         "Spend yours soon."], card('Cash now. Goods later.', 'Spend yours soon.', size=84)),
]
SHORT_HITS = [(3, 1, 0.0)]
