"""Episode: how salt melts ice (freezing point depression) and why salty ice gets colder.
Sources: The Conversation via Scientific American, 'Salt Doesn't Melt Ice. Here's How It Makes Winter Streets Safer'
(pure water freezes at 32 F / 0 C; salt lowers the freezing point, how much depends on how salty; salt solutions bring it
down to about 15 F (about -9 C), below that salt won't clear ice well; salt only works when dissolved in liquid water;
solid salt needs sun or tyre friction to make slush first, or a warmer road surface; sand adds grip, does not melt).
Science Buddies 'Make Ice Cream in a Bag' (salt keeps interfering, so the refreezing rate at the ice surface drops and the
ice melts; as it melts the ice absorbs heat and lowers the temperature; salted ice 'several degrees below freezing';
4 cups ice, 1/2 cup salt, shake 5 minutes). Greater Sudbury 'How does salt work?' (salt lowers the freezing point of water;
below -12 C pavement temperature regular salt is 'much less effective'). Ackland, University of Edinburgh thermodynamics
notes 'Ice cream' (lowest freezing point of salt solution -21.1 C). PBS NewsHour, Jenny Marder, 18 Jan 2011 (Joel Thornton:
impurities disrupt water molecules' ability to organise into ice). 'About minus ten' sits between the -9 C and -12 C figures."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Salt Melts Ice'
VOICE, SPEED = 'am_michael', 0.9
SHORT_HOOK = 'How does salt melt ice?'                       # 23 chars
HITS = [(0, 2, 0.0), (4, 2, 0.0), (6, 1, 0.0)]              # title, "more leave than join", "the mix cools"
THUMB = ['SALT MELTS ICE', 'AND MAKES IT', 'COLDER']
THUMB_COLS = [INK, INK, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.3, (4, 2): 0.4, (5, 0): 3.4, (6, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.2}
QZ = 5.8                                                     # length of the quiz line (set from tl.json after audio)

# Colour code: ICE cyan; free WATER molecules soft blue; SALT pink (the thing that matters); HEAT yellow; ground brown.
ICE = CY; ICEF = (40, 92, 150); WMOL = (120, 165, 235); SALT = PK; HEAT = YE
WATER = (22, 44, 86); QUIZ = (24, 52, 58); DARK = (20, 22, 38); ROAD = (52, 56, 72); SOIL = (96, 70, 50); SAND = (210, 170, 110)
CREAM = (245, 232, 200)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=78):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=78, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=34, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def ice_cube(c, x, y, s, a=1.0, melt=0.0, bg=BG):
    """An ice cube standing on y (its base); melt shrinks it and grows a puddle."""
    if a <= .01: return
    if melt > .01:
        pw = s * (1.1 + 1.2 * melt)
        c.rr(x - pw, y - 10, x + pw, y + 22, 16, WATER, a * min(1, melt * 3), outline=(60, 110, 180), ow=3, bg=bg)
    h = 2 * s * (1 - .55 * melt); w = s * (1 - .25 * melt)
    c.rr(x - w, y - h, x + w, y, 18, ICEF, a, outline=ICE, ow=5, bg=bg)
    c.line([(x - w * .6, y - h + 22), (x - w * .1, y - h + 22)], (190, 235, 255), 6, a * .8, ICEF)
    c.line([(x - w * .6, y - h + 22), (x - w * .6, y - h * .45)], (190, 235, 255), 6, a * .8, ICEF)

def grains(c, x, y, n, spread, a, p, col=INK, bg=BG, dissolve=0.0):
    """Salt grains falling from above onto (x, y); p = 0..1 progress; dissolve fades them pink into the water."""
    if a <= .01: return
    for k in range(n):
        gx = x + (((k * 37) % 100) / 100 - .5) * spread
        y0 = y - 260 - (k % 5) * 30; y1 = y - ((k * 13) % 22)
        q = clamp(p * 1.5 - (k % 7) * .07)
        gy = y0 + (y1 - y0) * q
        aa = a * (1 - dissolve) * (1 if q > 0 else 0)
        s = 7
        aa *= clamp((gy - 250) / 40)                       # grains appear below the headline band
        if aa > .01: c.rr(gx - s, gy - s, gx + s, gy + s, 3, col, aa, bg=bg)
        if dissolve > .01 and q >= 1: c.circ(gx, y1 + 6, 6, SALT, a * dissolve, bg=bg)

def shaker(c, x, y, a=1.0, tilt=0.0, bg=BG):
    """A salt shaker; tilt shifts the top to the right."""
    if a <= .01: return
    c.rr(x - 60, y - 70, x + 60, y + 110, 26, (225, 230, 245), a, outline=(160, 170, 200), ow=4, bg=bg)
    c.rr(x - 64 + tilt, y - 120, x + 64 + tilt, y - 66, 18, (170, 180, 205), a, bg=bg)
    for k in range(3): c.circ(x - 26 + k * 26 + tilt, y - 94, 6, DARK, a, bg=(170, 180, 205))
    c.text(x, y + 30, 'SALT', 30, (90, 96, 130), a, w='Bold', bg=(225, 230, 245))

def flame(c, x, y, r, col=HEAT, a=1.0, bg=BG, t=0.0):
    if a <= .01: return
    wob = 4 * math.sin(t * 7)
    pts = [(x, y + r)] + [(x + r * .8 * math.sin(q) + wob * (1 - q / math.pi), y + r - r * 1.9 * (q / math.pi) ** .8)
                          for q in [i * math.pi / 12 for i in range(13)]] + [(x, y + r)]
    pts2 = [(x - r * .8 * math.sin(q) + wob * (1 - q / math.pi), y + r - r * 1.9 * (q / math.pi) ** .8) for q in [i * math.pi / 12 for i in range(13)]]
    c.line(pts, col, 7, a, bg); c.line([(x, y + r)] + pts2, col, 7, a, bg)

def radiator(c, x, y, a=1.0, bg=BG, t=0.0):
    """A wall heater: five warm fins on feet, with heat rising."""
    if a <= .01: return
    for k in range(5):
        xx = x - 120 + k * 60
        c.rr(xx - 24, y - 110, xx + 24, y + 110, 20, (120, 70, 40), a, outline=HEAT, ow=4, bg=bg)
    c.rr(x - 150, y + 90, x + 150, y + 110, 6, (120, 70, 40), a, bg=bg)
    for k in range(3):
        ph = (t * .5 + k / 3) % 1; xx = x - 80 + k * 80; yy = y - 140 - 90 * ph
        pts = [(xx + 10 * math.sin((yy + j * 12) / 18 + t * 3), yy - j * 12) for j in range(6)]
        c.line(pts, HEAT, 5, a * math.sin(math.pi * ph), bg)

def thermo(c, x, y, lvl, a=1.0, col=PK, bg=BG, label=True):
    """Thermometer centred at (x, y). lvl 0..1 is the column height; 0 C sits at lvl .55."""
    if a <= .01: return
    top, bot = y - 230, y + 150
    c.rr(x - 26, top, x + 26, bot + 10, 26, CARD, a, outline=INK, ow=4, bg=bg)
    c.circ(x, bot + 40, 48, col, a, outline=INK, ow=4, bg=bg)
    hgt = (bot - top - 30) * clamp(lvl)
    c.rr(x - 12, bot + 10 - hgt, x + 12, bot + 20, 10, col, a, bg=CARD)
    yz = bot + 10 - (bot - top - 30) * .55
    for k in range(7):
        yy = top + 30 + k * 50
        c.line([(x + 26, yy), (x + 44, yy)], DIM, 3, a, bg)
    c.line([(x - 50, yz), (x + 60, yz)], INK, 4, a, bg)
    if label: c.text(x + 78, yz, '0 °C', 34, INK, a, 'lm', 'Bold', bg=bg)

def mol(c, x, y, col, a=1.0, r=19, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, col, a, bg=bg)

SP = 58                                                     # lattice spacing
def lattice_slots(cx=960, top=640, cols=13):
    x0 = cx - (cols - 1) * SP / 2
    return [x0 + i * SP for i in range(cols)]

def ice_layer(c, a, cx=960, top=640, cols=13, rows=4, gone=0, bg=BG):
    """Ice as a neat grid of molecules (bottom) under water (top). 'gone' top-row slots are missing (melted)."""
    if a <= .01: return
    xs = lattice_slots(cx, top, cols)
    c.rr(cx - (cols / 2) * SP - 20, top - 330, cx + (cols / 2) * SP + 20, top - 34, 24, WATER, a * .9, bg=bg)
    c.rr(cx - (cols / 2) * SP - 20, top - 30, cx + (cols / 2) * SP + 20, top + rows * SP - 20, 20, ICEF, a * .55, bg=bg)
    order = [6, 3, 9, 1, 11, 5, 7, 0, 12, 2, 10, 4, 8]
    gone_set = set(order[:int(gone)])
    for r_ in range(rows):
        for i, x in enumerate(xs):
            if r_ == 0 and i in gone_set: continue
            if r_ == 1 and gone > 13 and i in set(order[:int(gone - 13)]): continue
            mol(c, x, top + r_ * SP, ICE, a, bg=mix(ICEF, .55, bg))
    return xs

def free_water(c, a, cx=960, top=640, t=0.0, n=14, bg=BG):
    """Molecules drifting in the liquid above the ice."""
    for k in range(n):
        x = cx - 340 + ((k * 61) % 680) + 18 * math.sin(t * 1.3 + k)
        y = top - 270 + ((k * 43) % 170) + 14 * math.cos(t * 1.1 + k * 2)
        mol(c, x, y, WMOL, a * .9, 17, bg=WATER)

def movers(c, xs, a, t, top=640, blocked=0.0, leave_a=1.0, join_a=1.0):
    """Molecules breaking off the top row (up) and joining it (down). 'blocked' makes joiners bounce off salt."""
    for k in range(3):
        ph = (t * .42 + k / 3) % 1; sx = xs[2 + k * 4]
        x = sx + 70 * ease(ph); y = top - 230 * ease(ph)
        mol(c, x, y, ICE if ph < .25 else WMOL, a * leave_a * (1 - fd(ph, .8, .2)), 19, bg=WATER if ph > .1 else ICEF)
        if ph < .5: c.arrow(sx + 8, top - 40, sx + 50, top - 130, GR, 5, a * leave_a * (1 - ph * 2) * .9, 16)
    for k in range(3):
        ph = (t * .42 + k / 3 + .5) % 1; sx = xs[4 + k * 4]
        if blocked > .01:
            q = ph * 2 if ph < .5 else 2 - ph * 2
            y = top - 230 + 120 * ease(q) * (1 - blocked) + 120 * ease(ph) * (1 - blocked) * 0
            yb = top - 230 + (230 * ease(ph)) * (1 - blocked) + (120 * ease(q)) * blocked
            x = sx - 70 + 70 * ease(min(ph, .5) * 2)
            mol(c, x, yb, WMOL, a * join_a * fd(ph, 0, .15), 19, bg=WATER)
            if ph > .35 and ph < .7: c.cross(x, yb - 52, 44, SALT, a * join_a * blocked)
        else:
            x = sx - 70 + 70 * ease(ph); y = top - 230 + 230 * ease(ph)
            mol(c, x, y, WMOL if ph < .75 else ICE, a * join_a * fd(ph, 0, .15), 19, bg=WATER if ph < .9 else ICEF)
            if ph > .5: c.arrow(sx - 40, top - 140, sx - 6, top - 50, YE, 5, a * join_a * (ph - .5) * 2 * .9, 16)

def salt_bits(c, xs, a, t, top=640):
    for k in range(9):
        x = xs[1 + (k * 5) % 11] + 24 * math.sin(t * .9 + k) + 18
        y = top - 95 - ((k * 29) % 70) + 8 * math.cos(t + k)
        c.circ(x, y, 13, SALT, a, bg=WATER)

def person(c, x, y, col, a=1.0, s=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y - 30 * s, 14 * s, col, a, bg=bg)
    c.rr(x - 16 * s, y - 12 * s, x + 16 * s, y + 30 * s, 12 * s, col, a, bg=bg)

def sun(c, x, y, r, a=1.0, bg=BG, t=0.0):
    if a <= .01: return
    c.circ(x, y, r, YE, a, bg=bg)
    for k in range(8):
        q = k * math.pi / 4 + t * .3
        c.line([(x + (r + 14) * math.cos(q), y + (r + 14) * math.sin(q)), (x + (r + 38) * math.cos(q), y + (r + 38) * math.sin(q))], YE, 6, a, bg)

def tyre(c, x, y, r, a=1.0, bg=BG, t=0.0):
    if a <= .01: return
    c.circ(x, y, r, (30, 32, 44), a, outline=(90, 96, 120), ow=8, bg=bg)
    c.circ(x, y, r * .45, (120, 126, 150), a, bg=(30, 32, 44))
    for k in range(5):
        q = k * 2 * math.pi / 5 + t * 2
        c.line([(x + r * .5 * math.cos(q), y + r * .5 * math.sin(q)), (x + r * .85 * math.cos(q), y + r * .85 * math.sin(q))], (70, 74, 96), 5, a, (30, 32, 44))

def road(c, a, y=700, film=0.0, salty=0.0, bg=BG):
    """Road cross-section: ground, asphalt, an ice layer and a thin wet film on top."""
    if a <= .01: return
    c.rr(200, y + 60, 1720, 860, 0, SOIL, a, bg=bg)
    c.rr(200, y, 1720, y + 60, 0, ROAD, a, bg=bg)
    c.rr(260, y - 50, 1660, y, 10, ICEF, a, outline=ICE, ow=4, bg=bg)
    if film > .01:
        th = 6 + 16 * film
        c.rr(260, y - 50 - th, 1660, y - 50, 6, mix(SALT, salty * .6, (60, 110, 190)), a * min(1, film * 2), bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Salt falls on an ice cube, it melts into a puddle; a thermometer beside it sinks below 0 C."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Salt ', SALT), ('melts ice', ICE)],
                 [('And the ice gets ', INK), ('colder', ICE)],
                 [('Salt melts ice, and makes it ', INK), ('colder', ICE)]])
    p = fd(T(0), .3, 2.4) if T(0) > -.1 else 0
    melt = fd(T(0), 1.4, 5.0) if T(0) > -.1 else 0
    shaker(c, 560, 430 - 30 * math.sin(t * 6) * (1 - hl(1)), fd(T(0), 0, .4) * (1 - hl(1) * .6), tilt=20)
    ice_cube(c, 860, 820, 150, fd(T(0), 0, .4), melt)
    grains(c, 860, 820 - 300 * (1 - .55 * melt), 22, 200, fd(T(0), .2), p)
    lvl = .55 - .22 * fd(T(1), .3, 3.0) if T(1) > -.1 else .55
    thermo(c, 1380, 520, lvl, fd(T(0), .5), col=ICE)
    tag(c, 1380, 830, 'below zero', ICE, hl(1) * fd(T(1), 1.6))

def s_noheat(c, T, t):
    """A shaker next to a crossed-out flame; then the shaker, the ice cube and a big question mark."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Salt is ', INK), ('not a heater', HEAT)],
                 [('So how can it ', INK), ('melt ice', ICE), ('?', INK)]])
    m1 = hl(1)
    shaker(c, 640, 520, fd(T(0), 0, .4))
    a0 = 1 - m1
    radiator(c, 1240, 500, a0 * fd(T(0), .3), t=t)
    c.cross(1240, 470, 320, PK, a0 * fd(T(0), 1.0))
    tag(c, 1240, 760, 'no heat', HEAT, a0 * fd(T(0), 1.3))
    if m1 > .01:
        ice_cube(c, 1260, 760, 130, m1)
        c.text(960, 460, '?', 220, YE, m1 * (.8 + .2 * math.sin(t * 3)), w='Bold')

def s_border(c, T, t):
    """Ice as a grid of molecules under water. Some break off (green), others join (yellow). Then a shop door analogy."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Ice in water at ', INK), ('0 °C', ICE)],
                 [('Molecules ', INK), ('break off', GR), (' and ', INK), ('join', YE)],
                 [('Same rate: ', INK), ('no change', ICE)]])
    m1, m2 = hl(1), hl(2)
    a = fd(T(0), 0, .5) * (1 - m2)
    if a > .01:
        xs = ice_layer(c, a)
        free_water(c, a, t=t)
        movers(c, xs, a * m1, t)
        tag(c, 1560, 470, 'water', WMOL, a * fd(T(0), .8), size=30)
        tag(c, 1560, 700, 'ice', ICE, a * fd(T(0), 1.0), size=30)
    if m2 > .01:
        c.rr(860, 330, 1060, 780, 12, CARD, m2, outline=DIM, ow=6)
        c.rr(880, 350, 1040, 780, 8, (40, 48, 90), m2, bg=CARD)
        c.text(960, 300, 'SHOP', 40, CY, m2, w='Bold')
        for k in range(4):
            ph = (t * .35 + k / 4) % 1
            person(c, 520 + 420 * ph, 720, YE, m2 * (1 - fd(ph, .85, .15)) * fd(ph, 0, .1))
            person(c, 1000 + 420 * ph, 720, GR, m2 * (1 - fd(ph, .85, .15)) * fd(ph, 0, .1))
        tag(c, 640, 800, 'in', YE, m2, size=30); tag(c, 1280, 800, 'out', GR, m2, size=30)
        tag(c, 1340, 420, 'same crowd', CY, m2 * fd(T(2), 1.6), size=30)

def s_wet(c, T, t):
    """Road cross-section. Salt lands, but only dissolves in the thin wet film made by sun, tyres and the warmer road."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Salt only works ', INK), ('in water', WMOL)],
                 [('A thin ', INK), ('wet film', WMOL), (' is enough', INK)]])
    m1 = hl(1)
    film = fd(T(1), .6, 2.0) if T(1) > -.1 else 0
    road(c, fd(T(0), 0, .4), film=film, salty=fd(T(1), 2.4, 1.5) if T(1) > -.1 else 0)
    grains(c, 960, 640, 26, 900, fd(T(0), .2), fd(T(0), .3, 2.0) if T(0) > -.1 else 0,
           dissolve=fd(T(1), 2.4, 1.5) if T(1) > -.1 else 0)
    sun(c, 1560, 330, 54, m1, t=t)
    tyre(c, 420, 570, 80, m1 * fd(T(1), .3), t=t)
    tag(c, 960, 800, 'warmer road', DIM, m1 * fd(T(1), 1.2), size=28, bg=SOIL)
    tag(c, 1180, 520, 'dissolves', SALT, fd(T(1), 2.6) if T(1) > -.1 else 0, size=30)

def s_block(c, T, t):
    """Same ice grid; pink salt fills the water by the ice; joiners bounce off, breakers-off continue; ice top row thins."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Salt ', SALT), ('gets in the way', INK)],
                 [('Fewer molecules ', INK), ('join', YE)],
                 [('More leave than join: ', INK), ('ice shrinks', ICE)],
                 [('Salty water stays liquid ', INK), ('below 0 °C', ICE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    gone = 13 * fd(T(2), .2, 5.0) if T(2) > -.1 else 0
    if T(3) > -.1: gone = 13 + 4 * fd(T(3), 0, 3.0)
    xs = ice_layer(c, 1, gone=gone)
    free_water(c, 1, t=t, n=10)
    salt_bits(c, xs, fd(T(0), .3, .8), t)
    movers(c, xs, 1, t, top=640 + SP * int(gone // 13), blocked=m1, leave_a=1.0, join_a=1.0)
    tag(c, 1560, 470, 'salt', SALT, fd(T(0), .8), size=30)
    if m3 > .01:
        thermo(c, 1720, 520, .4, m3 * .95, col=ICE, label=False)
        tag(c, 1720, 790, 'still liquid', WMOL, m3 * fd(T(3), .8), size=26)

def quiz_count(c, T, a=1.0, bg=QUIZ):
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3) * a
        c.circ(1800, 830, 64, YE, u, bg=bg); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_quiz(c, T, t):
    """Mid-video question: melting needs heat, salt brings none. Where does the heat come from?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Melting needs heat. ', INK), ('From where?', HEAT)], 1, bg=QUIZ)
    ice_cube(c, 700, 800, 150, fd(t, .2), .3, bg=QUIZ)
    c.arrow(1000, 520, 860, 600, HEAT, 8, fd(t, .8), 30)
    heat_wisps(c, 1120, 560, fd(t, .8), t, n=4, spread=200)
    c.text(1120, 600, 'heat', 40, HEAT, fd(t, .8), w='Bold', bg=QUIZ)
    c.text(1300, 480, '?', 170, YE, fd(t, 1.2) * (.75 + .25 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    tag(c, 1180, 700, 'salt brings none', SALT, fd(t, 1.6), size=30, bg=QUIZ)
    quiz_count(c, T)

def heat_wisps(c, x, y, a, t, n=5, spread=240, up=True):
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        xx = x + (k - (n - 1) / 2) * spread / n
        yy = y - 160 * ph if up else y + 160 * ph
        pts = [(xx + 10 * math.sin((yy + j * 12) / 18 + t * 3), yy - j * 12) for j in range(6)]
        c.line(pts, HEAT, 5, a * math.sin(math.pi * ph))

def s_colder(c, T, t):
    """Heat (yellow wisps) leaves the ice and salty water with each escaping molecule; the thermometer drops below zero.
    Then a road: the ground and air feed heat back in."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('From the ', INK), ('ice and water', ICE), (' themselves', INK)],
                 [('So the mix gets ', INK), ('colder', ICE)],
                 [('On a road: ', INK), ('ground and air', HEAT), (' top it up', INK)]])
    m1, m2 = hl(1), hl(2)
    a = 1 - m2
    if a > .01:
        melt = .2 + .5 * (fd(T(0), 0, 6) if T(0) > -.1 else 0)
        ice_cube(c, 820, 820, 150, a, melt)
        c.rr(560, 808, 1080, 832, 10, mix(SALT, .5, WATER), a * .9)
        heat_wisps(c, 820, 560, a * fd(T(0), .5), t)
        tag(c, 820, 330, 'heat leaves with each molecule', HEAT, a * fd(T(0), 1.0), size=30)
        lvl = .55 - .25 * (fd(T(1), .2, 3.0) if T(1) > -.1 else 0)
        thermo(c, 1400, 500, lvl, a, col=ICE)
        tag(c, 1400, 830, 'below zero', ICE, a * m1 * fd(T(1), 1.4))
    if m2 > .01:
        road(c, m2, y=700, film=.6, salty=.8)
        heat_wisps(c, 700, 760, m2, t, n=6, spread=420)
        heat_wisps(c, 1300, 760, m2, t + .4, n=6, spread=420)
        for k in range(4):
            q = (t * .4 + k / 4) % 1
            c.arrow(400 + k * 380, 380 + 60 * q, 440 + k * 380, 470 + 60 * q, HEAT, 5, m2 * math.sin(math.pi * q), 16)
        tag(c, 960, 800, 'ground', HEAT, m2, size=28, bg=SOIL)
        tag(c, 1560, 330, 'air', HEAT, m2, size=28)

def bag(c, x, y, w, h, a, col=INK, fill=None, bg=BG):
    if a <= .01: return
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 34, fill, a, outline=col, ow=5, bg=bg)
    c.rr(x - w / 2 + 10, y - h / 2 - 22, x + w / 2 - 10, y - h / 2 + 4, 8, col, a, bg=bg)

def s_icecream(c, T, t):
    """A big bag of ice cubes and salt with a small bag of sweet milk inside; shaking; thermometer drops; ice cream."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Try it in your ', INK), ('kitchen', YE)],
                 [('Ice + ', ICE), ('salt', SALT), (' + a small bag of ', INK), ('sweet milk', CREAM)],
                 [('Shake 5 minutes: ', INK), ('ice cream', CREAM)]])
    m1, m2 = hl(1), hl(2)
    shake = 16 * math.sin(t * 22) * (fd(T(2), .2) if T(2) > -.1 else 0) * (1 - (fd(T(2), 4.5) if T(2) > -.1 else 0))
    bx, by = 820 + shake, 560
    bag(c, bx, by, 560, 520, fd(T(0), 0, .5), col=(200, 210, 235), fill=(30, 40, 76))
    for k in range(9):
        cx = bx - 200 + (k % 3) * 200 + ((k * 31) % 40) - 20; cy = by - 150 + (k // 3) * 150 + ((k * 17) % 30)
        if abs(cx - bx) < 130 and abs(cy - by) < 110: continue
        c.rr(cx - 46, cy - 46, cx + 46, cy + 46, 12, ICEF, fd(T(0), .3 + k * .05), outline=ICE, ow=4, bg=(30, 40, 76))
    for k in range(18):
        gx = bx - 240 + (k * 53) % 480; gy = by - 200 + (k * 97) % 400
        if abs(gx - bx) < 140 and abs(gy - by) < 120: continue
        c.rr(gx - 6, gy - 6, gx + 6, gy + 6, 3, SALT, m1 * fd(T(1), .3 + k * .03), bg=(30, 40, 76))
    done = fd(T(2), 3.0, 1.2) if T(2) > -.1 else 0
    bag(c, bx, by + 10, 240, 200, m1 * fd(T(1), 1.4), col=CREAM, fill=mix(CREAM, .15 + .5 * done, (30, 40, 76)), bg=(30, 40, 76))
    if done > .01:
        for k in range(5):
            c.circ(bx - 70 + k * 35, by + 20 + 12 * math.sin(k * 1.7), 30, CREAM, done, bg=mix(CREAM, .15 + .5 * done, (30, 40, 76)))
    lvl = .55 - .2 * (fd(T(2), .5, 3.5) if T(2) > -.1 else 0)
    thermo(c, 1400, 500, lvl, fd(T(0), .5), col=ICE)
    tag(c, 1400, 830, 'several degrees below 0', ICE, m2 * fd(T(2), 2.0), size=28)

def scale_x(v):                                            # temperature scale: 0 C at x 360, -25 C at x 1560
    return 360 + (-v) / 25 * 1200

def s_limits(c, T, t):
    """A temperature line from 0 to -25 C: road salt struggles below about -10, salty water freezes at about -21.
    Then sand on the road for grip."""
    hl = lambda i: hl_(T, i)
    sand_a = fd(T(2), 4.7, .35) if T(2) > -.1 else 0
    a = 1 - (fd(T(2), 4.2, .35) if T(2) > -.1 else 0)
    h1 = fd(T(1), .25, .35) if T(1) > -.1 else 0.0; h2 = fd(T(2), .25, .35) if T(2) > -.1 else 0.0
    headline(c, [('Salt has ', INK), ('a limit', PK)], 1 - h1)
    headline(c, [('Colder than about ', INK), ('-10 °C', YE), (': it struggles', INK)], h1 * (1 - h2))
    headline(c, [('About ', INK), ('-21 °C', PK), (': even salty water freezes', INK)], h2 * a)
    headline(c, [('Sand melts nothing. It ', INK), ('adds grip', SAND)], sand_a)
    m1, m2 = hl(1), hl(2)
    if a > .01:
        y = 520
        x1 = scale_x(-25 * fd(T(0), .2, 1.2) if T(0) > -.1 else 0)
        for k in range(26):
            xx = scale_x(-k)
            if xx > x1: break
            col = mix(ICE, .5 + .5 * k / 25)
            c.rr(xx - 22, y - 26, xx + 22, y + 26, 6, col, a * .9)
        for v in (0, -5, -10, -15, -20, -25):
            c.text(scale_x(v), y + 70, f'{v} °C' if v else '0 °C', 30, DIM, a * fd(T(0), .8))
        if m1 > .01:
            c.line([(scale_x(-10), y - 120), (scale_x(-10), y + 40)], YE, 6, a * m1)
            tag(c, scale_x(-10), y - 150, 'road salt struggles', YE, a * m1, size=30)
            c.text(scale_x(-10) + 10, y + 130, 'between -9 and -12 °C in our sources', 24, DIM, a * m1, 'mm', 'Regular')
        if m2 > .01:
            c.line([(scale_x(-21), y - 120), (scale_x(-21), y + 40)], PK, 6, a * m2)
            tag(c, scale_x(-21), y - 150, 'saltiest water freezes', PK, a * m2, size=30)
    if sand_a > .01:
        road(c, sand_a, y=700)
        for k in range(60):
            c.circ(280 + (k * 47) % 1380, 640 - (k * 7) % 14, 7, SAND, sand_a)
        tyre(c, 960, 560, 90, sand_a, t=t * .5)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'No heat:', 'salt works', 'only in water', HEAT),
            (2, 'Salt blocks', 'the way back:', 'more leave', SALT),
            (3, 'Melting takes', 'heat, so salty', 'ice gets colder', ICE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            shaker(c, x - 70, 470 + dy, a * .95, bg=CARD)
            c.rr(x + 30, 500 + dy, x + 180, 530 + dy, 8, (60, 110, 190), a, bg=CARD)
        elif ln == 2:
            for i in range(5): mol(c, x - 116 + i * 58, 520 + dy, ICE, a, 18, bg=CARD)
            c.circ(x + 20, 420 + dy, 14, SALT, a, bg=CARD); c.circ(x - 60, 440 + dy, 14, SALT, a, bg=CARD)
            c.arrow(x + 60, 490 + dy, x + 110, 410 + dy, GR, 5, a, 14)
        else:
            c.rr(x - 16, 380 + dy, x + 16, 545 + dy, 16, DARK, a, outline=INK, ow=3, bg=CARD)
            c.circ(x, 560 + dy, 30, ICE, a, outline=INK, ow=3, bg=CARD)
            c.rr(x - 7, 470 + dy, x + 7, 545 + dy, 6, ICE, a, bg=DARK)
            c.line([(x - 34, 440 + dy), (x + 34, 440 + dy)], INK, 3, a, CARD)
            c.text(x + 80, 440 + dy, '0 °C', 26, INK, a, 'lm', 'Bold', bg=CARD)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 36, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 36, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A melting ice cube with salt on it and a thermometer sinking below zero."""
    ice_cube(c, 1440, 900, 230, 1, .35)
    for k in range(16):
        gx = 1440 + (((k * 37) % 100) / 100 - .5) * 300; gy = 900 - 2 * 230 * (1 - .55 * .35) - 8 + (k * 7) % 16
        c.rr(gx - 9, gy - 9, gx + 9, gy + 9, 3, INK, 1)
    thermo(c, 1760, 470, .3, 1, col=ICE, label=False)

SCENES = [
 ('SALT ON ICE', ["Sprinkle salt on ice, and the ice melts.",
                  "But put a thermometer in, and something odd happens. It gets colder.",
                  "Salt melts ice, and makes it colder. Here's how."], s_hook),
 ('NO HEAT', ["First, salt isn't a heater. It doesn't burn, and it doesn't warm anything up.",
              "So how can a cold white powder melt ice?"], s_noheat),
 ('THE EDGE OF ICE', ["Picture ice sitting in water at zero degrees.",
                      "At its surface, water molecules break off the ice all the time. Others join it.",
                      "When both happen at the same rate, nothing seems to change. Like a busy shop door: people in, people out, same crowd."], s_border),
 ('NEEDS WATER', ["Salt only works once it dissolves in water.",
                  "On a road, sun, tyres or a slightly warmer road surface melt a little ice first. The salt dissolves into that thin wet film."], s_wet),
 ('THE TRICK', ["Now the salt gets in the way.",
                "Salt in the water next to the ice makes it harder for water molecules to get back on.",
                "But they keep breaking off just as fast. More leave than join, so the ice shrinks.",
                "That's why salty water can stay liquid below zero."], s_block),
 ('QUICK QUESTION', ["Quick question. Melting takes heat. If salt brings none, where does that heat come from?"], s_quiz),
 ('COLDER', ["From the ice and the water themselves.",
             "Each molecule that breaks free takes a little heat with it. So the salty mix cools down, below zero.",
             "On a road, the ground and the air keep topping that heat back up, so the melting keeps going."], s_colder),
 ('ICE CREAM', ["You can see this in your kitchen.",
                "Fill a big bag with ice and salt, and put a small sealed bag of sweet milk inside.",
                "Shake it for about five minutes. The salty ice drops several degrees below freezing, and the milk turns into ice cream."], s_icecream),
 ('THE LIMIT', ["But salt has a limit. The colder it gets, the more salt it takes.",
                "Colder than about minus ten degrees, road salt struggles.",
                "And even the saltiest water freezes at about minus twenty-one. That's why roads also get sand. It doesn't melt anything. It just adds grip."], s_limits),
 ('RECAP', ["Three things to remember.",
            "One: salt adds no heat. It only works once it dissolves in water.",
            "Two: salt makes it harder for water to rejoin the ice. More leaves than joins, so the ice melts.",
            "Three: melting takes heat from the ice itself, so salty ice gets colder. That's how ice cream in a bag works.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how it works, the twist, payoff) ----------
def short_q(c, T, t):
    """Line 0: salt on a melting cube (s_hook line 0); line 1: shaker and crossed-out flame (s_noheat line 0)."""
    if T(1) < 0:
        s_hook(c, lambda i: (T(0) if i == 0 else -99), t)
    else:
        s_noheat(c, lambda i: (T(1) if i == 0 else -99), t)

def short_edge(c, T, t):
    """Line 0: molecules break off and join (s_border line 1); line 1: salt blocks the joiners (s_block lines 0-2)."""
    if T(1) < 0:
        s_border(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_block(c, lambda i: (T(1) + 3 if i == 0 else (T(1) + 1.5 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_cold(c, T, t):
    """Line 0: heat leaves with each molecule, thermometer drops (s_colder lines 0-1); line 1: the ice-cream bag."""
    if T(1) < 0:
        s_colder(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_icecream(c, lambda i: (T(1) + 4 if i == 0 else (T(1) + 2 if i == 1 else (T(1) if i == 2 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["How does salt melt ice?",
                   "It isn't warm. It brings no heat at all."], short_q),
 ('HOW', ["At the surface of ice, water molecules keep breaking off, and others keep joining.",
          "Salt dissolved in the water gets in the way, so fewer join. More leave than join, and the ice melts."], short_edge),
 ('THE TWIST', ["Here's the strange part. Breaking free takes heat, and that heat comes from the ice and water themselves.",
                "So salty ice gets colder. Cold enough to make ice cream in a bag."], short_cold),
 ('SO', ["So salt melts ice by blocking the way back, not by heating it.",
         "The ice melts, and gets colder."], card('Salt blocks the way back.', 'The ice melts, and gets colder.', size=80)),
]
SHORT_HITS = [(3, 1, 0.0)]
