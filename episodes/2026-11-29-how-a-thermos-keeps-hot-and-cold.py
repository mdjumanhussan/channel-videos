"""Episode: Your Thermos Can't Tell Hot From Cold (heat flows hot to cold, three routes, the vacuum gap, shiny walls, the leaky lid, Dewar 1892)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How a Thermos Works'                          # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 155 wpm at 0.88 (lesson of 2026-11-25)
SHORT_HOOK = 'How does a flask keep hot AND cold?'           # headline on the vertical Short
HITS = [(0, 2, 0.0), (6, 0, 0.0)]                            # "blocking heat in both directions", "It's radiation"
THUMB = ['HOT OR COLD?', "IT CAN'T TELL"]
THUMB_COLS = [PK, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.1
PAUSES = {(0, 1): 0.5, (3, 1): 0.6, (5, 0): 3.4, (7, 0): 0.6}
SHORT_PAUSES = {}
QZ = 9.1                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'eighteen ninety-two': '1892', 'nineteen oh four': '1904'}

# Colour code kept in every scene:
# heat pink, cold / ice cyan, the empty vacuum gap purple, mirror shine yellow, the room green.
HEAT = PK; COLD = CY; VAC = PU; SHINE = YE; ROOM = GR
QUIZ = (20, 52, 60); QUIZ2 = (34, 82, 92)
STEEL = (112, 124, 166); INNER = (170, 180, 210); GAP = (36, 26, 70); LID = (60, 66, 104)
COFFEE = (138, 84, 52); WATER = (52, 112, 170); GLASS = (44, 54, 92)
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
def flask(c, x, y, s, a, liquid=COFFEE, cut=True, gap=1.0, shiny=0.0, lid=1.0, bg=BG):
    """A vacuum flask. cut=True shows the cross-section: outer wall, empty gap, inner wall, drink."""
    if a <= .01: return
    gapcol = mix(GAP, gap, STEEL)
    c.rr(x - 72 * s, y - 300 * s, x + 72 * s, y - 190 * s, 20 * s, STEEL, a, bg=bg)          # neck
    c.rr(x - 140 * s, y - 240 * s, x + 140 * s, y + 240 * s, 60 * s, STEEL, a, bg=bg)        # outer bottle
    if cut:
        c.rr(x - 122 * s, y - 222 * s, x + 122 * s, y + 222 * s, 48 * s, gapcol, a, bg=STEEL)   # the gap
        if shiny > .01:
            c.rr(x - 122 * s, y - 222 * s, x + 122 * s, y + 222 * s, 48 * s, None, a * shiny, outline=SHINE, ow=max(3, 6 * s), bg=gapcol)
        c.rr(x - 100 * s, y - 200 * s, x + 100 * s, y + 200 * s, 36 * s, INNER, a, bg=gapcol)   # inner bottle
        if shiny > .01:
            c.rr(x - 100 * s, y - 200 * s, x + 100 * s, y + 200 * s, 36 * s, None, a * shiny, outline=SHINE, ow=max(3, 6 * s), bg=gapcol)
        c.rr(x - 86 * s, y - 130 * s, x + 86 * s, y + 186 * s, 28 * s, liquid, a, bg=INNER)    # the drink
        c.rr(x - 44 * s, y - 292 * s, x + 44 * s, y - 186 * s, 10 * s, INNER, a, bg=STEEL)     # neck channel
    else:
        c.rr(x - 112 * s, y - 150 * s, x - 82 * s, y + 160 * s, 14 * s, mix(INK, .35, STEEL), a, bg=STEEL)  # highlight
    if lid > .01:
        c.rr(x - 64 * s, y - 336 * s, x + 64 * s, y - 276 * s, 16 * s, LID, a * lid, outline=(90, 98, 140), ow=3, bg=bg)

def steam(c, x, y, a, t, col=HEAT, n=3, h=110):
    if a <= .01: return
    for k in range(n):
        xx = x + (k - (n - 1) / 2) * 34
        pts = [(xx + 12 * math.sin(u * .12 + t * 3 + k), y - u) for u in range(0, h, 8)]
        c.line(pts, col, 6, a * .85)

def cup(c, x, y, a, t, hot=True, bg=BG):
    """A mug of coffee with steam, or a glass of iced water with cubes."""
    if a <= .01: return
    if hot:
        c.rr(x - 70, y - 80, x + 70, y + 70, 18, (226, 226, 240), a, bg=bg)
        c.circ(x + 82, y - 5, 38, None, a, outline=(226, 226, 240), ow=12, bg=bg)
        c.rr(x - 58, y - 70, x + 58, y - 46, 10, COFFEE, a, bg=(226, 226, 240))
        steam(c, x, y - 100, a, t)
    else:
        c.rr(x - 62, y - 90, x + 62, y + 70, 14, GLASS, a, outline=(120, 140, 190), ow=4, bg=bg)
        c.rr(x - 52, y - 50, x + 52, y + 60, 10, WATER, a, bg=GLASS)
        for dx, dy in ((-24, -30), (18, -20), (-4, 10)):
            c.rr(x + dx - 18, y + dy - 18, x + dx + 18, y + dy + 18, 6, (200, 240, 255), a, bg=WATER)

def wiggle(c, x0, y0, x1, y1, a, t, col=HEAT, w=6, amp=12, cyc=4, head=True):
    """A wavy arrow: heat travelling as infrared, or heat leaking."""
    if a <= .01: return
    L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = []
    for k in range(41):
        u = k / 40; o = amp * math.sin(u * cyc * 6.283 - t * 8) * (1 - u * .6)
        pts.append((x0 + (x1 - x0) * u + nx * o, y0 + (y1 - y0) * u + ny * o))
    c.line(pts, col, w, a)
    if head: c.arrow(pts[-3][0], pts[-3][1], x1, y1, col, w, a, 18)

def thermo(c, x, y0, y1, lvl, col, a, target=None):
    """A thermometer from y0 (top) to y1 (bulb); lvl 0..1; optional dashed room line."""
    if a <= .01: return
    c.rr(x - 22, y0, x + 22, y1, 22, CARD, a, outline=DIM, ow=3)
    c.circ(x, y1 + 18, 38, col, a)
    c.rr(x - 11, y1 - (y1 - y0 - 16) * clamp(lvl), x + 11, y1 + 6, 11, col, a, bg=CARD)
    if target is not None:
        yy = y1 - (y1 - y0 - 16) * target
        for k in range(5): c.line([(x - 60 + k * 26, yy), (x - 46 + k * 26, yy)], ROOM, 4, a)

def pan(c, x, y, a, bg=BG):
    c.rr(x - 110, y - 30, x + 60, y + 30, 20, (90, 96, 130), a, bg=bg)
    c.rr(x + 50, y - 12, x + 210, y + 12, 10, HEAT, a, bg=bg)

def fire(c, x, y, a, t, bg=BG):
    c.rr(x - 90, y + 10, x + 90, y + 34, 10, (120, 80, 50), a, bg=bg)
    for k, (dx, h, col) in enumerate(((-34, 90, HEAT), (0, 130, (255, 150, 70)), (34, 80, SHINE))):
        hh = h * (1 + .08 * math.sin(t * 9 + k * 2))
        c.line([(x + dx - 26, y + 10), (x + dx, y + 10 - hh), (x + dx + 26, y + 10)], col, 10, a, bg=bg)

def bowl(c, x, y, a, bg=BG):
    c.rr(x - 100, y - 20, x + 100, y + 10, 10, COFFEE, a, bg=bg)
    c.line([(x - 110, y - 10), (x - 80, y + 50), (x + 80, y + 50), (x + 110, y - 10)], (226, 226, 240), 12, a, bg=bg)

def mri(c, x, y, s, a, bg=BG):
    """A simple scanner: a big ring with a bed through it."""
    if a <= .01: return
    c.circ(x, y, 120 * s, (200, 206, 230), a, bg=bg)
    c.circ(x, y, 90 * s, COLD, a, bg=(200, 206, 230))
    c.circ(x, y, 62 * s, DARK, a, bg=COLD)
    c.rr(x - 170 * s, y + 20 * s, x + 170 * s, y + 42 * s, 8 * s, (226, 226, 240), a, bg=bg)
DARK = (20, 22, 38)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: the bold claim as text, one flask between a hot mug and an iced glass."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Your flask ', INK), ("can't tell", SHINE), (' hot from cold', INK)], sw_out(T, 1), size=80)
    headline(c, [('Hot', HEAT), (' stays hot. ', INK), ('Cold', COLD), (' stays cold.', INK)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('One job: ', INK), ('block heat', SHINE), (' both ways', INK)], sw_in(T, 2), size=80)
    flask(c, 960, 560, .9, 1, cut=False)
    cup(c, 520, 700, 1, t, hot=True)
    cup(c, 1400, 700, 1, t, hot=False)
    m1 = hl(1)
    c.text(520, 820, 'hot coffee', 40, HEAT, max(.35, m1), w='Bold')
    c.text(1400, 820, 'iced water', 40, COLD, max(.35, m1), w='Bold')
    m2 = hl(2)
    if m2 > .01:   # heat trying to cross the wall from each side, stopped at the flask
        wiggle(c, 1260, 420, 1110, 470, m2, t, HEAT, head=False); c.cross(1100, 475, 26, HEAT, m2)
        wiggle(c, 900, 520, 760, 480, m2, t, HEAT, head=False); c.cross(770, 480, 26, HEAT, m2)
        c.text(1500, 400, 'room heat in?', 34, HEAT, m2, w='Bold')
        c.text(430, 450, 'drink heat out?', 34, HEAT, m2, w='Bold')

def s_flow(c, T, t):
    """Heat flows hot to cold: the mug leaks heat out, the glass soaks heat in, both end at room temperature."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Heat flows ', INK), ('hot', HEAT), (' → ', INK), ('cold', COLD)], sw_out(T, 1))
    headline(c, [('Coffee: heat ', INK), ('leaks out', HEAT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Iced water: heat ', INK), ('leaks in', HEAT)], sw_in(T, 2))
    m0 = hl(0)
    c.arrow(760, 330, 1160, 330, INK, 8, m0, 26)
    c.text(700, 330, 'hot', 44, HEAT, m0, 'rm', 'Bold'); c.text(1220, 330, 'cold', 44, COLD, m0, 'lm', 'Bold')
    # left: the mug cooling
    cup(c, 520, 640, 1, t, hot=True)
    m1 = hl(1)
    if m1 > .01:
        for k, (dx, dy) in enumerate(((-160, -60), (150, -40), (-130, 90), (170, 100))):
            wiggle(c, 520 + dx * .35, 640 + dy * .35, 520 + dx, 640 + dy, m1, t + k, HEAT, 5, 8, 3)
    lv = .9 - .45 * fd(T(1), .3, 3.0) if T(1) > -.1 else .9
    thermo(c, 780, 470, 760, lv, HEAT, 1, target=.45)
    # right: the glass warming
    cup(c, 1340, 640, 1, t, hot=False)
    m2 = hl(2)
    if m2 > .01:
        for k, (dx, dy) in enumerate(((-170, -70), (160, -50), (-150, 90), (170, 100))):
            wiggle(c, 1340 + dx, 640 + dy, 1340 + dx * .4, 640 + dy * .4, m2, t + k, HEAT, 5, 8, 3)
    lv2 = .1 + .35 * fd(T(2), .3, 3.0) if T(2) > -.1 else .1
    thermo(c, 1600, 470, 760, lv2, COLD, 1, target=.45)
    c.text(1190, 455, 'room', 30, ROOM, max(hl(1), hl(2)), w='Bold')
    c.text(960, 850, 'both end up at room temperature', 40, ROOM, hl(2) * fd(T(2), 2.5), w='Bold')

def s_routes(c, T, t):
    """Three cards: conduction (hot pan handle), convection (a breeze over soup), radiation (campfire)."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Heat has ', INK), ('3 ways', HEAT), (' to travel', INK)], 1)
    cards = ((1, 'Conduction', 'by touch', 360), (2, 'Convection', 'by moving air or water', 960), (3, 'Radiation', 'as infrared light', 1560))
    for ln, name, sub, x in cards:
        m = hl(ln); a = .25 + .75 * m
        c.rr(x - 270, 290, x + 270, 820, 34, CARD, a, outline=HEAT if m > .5 else (60, 66, 110), ow=4)
        c.text(x, 360, name, 54, HEAT, a, w='Bold', bg=CARD)
        c.text(x, 420, sub, 36, INK, a, w='Medium', bg=CARD)
        if ln == 1:
            pan(c, x - 40, 600, a, bg=CARD)
            c.circ(x + 160, 580, 30, (240, 200, 170), a * m, bg=CARD)
            c.text(x, 740, 'a hot pan handle', 34, DIM, a, w='Medium', bg=CARD)
        if ln == 2:
            bowl(c, x, 620, a, bg=CARD)
            steam(c, x, 590, a, t, HEAT, 3, 80)
            for k in range(2):
                y = 500 + k * 40
                wiggle(c, x - 220, y, x + 200, y, a * m, t + k, COLD, 5, 10, 2)
            c.text(x, 740, 'a breeze over soup', 34, DIM, a, w='Medium', bg=CARD)
        if ln == 3:
            fire(c, x - 90, 640, a, t, bg=CARD)
            for k in range(3):
                wiggle(c, x - 10, 560 + k * 45, x + 200, 560 + k * 45, a * m, t + k, HEAT, 5, 10, 3)
            c.text(x, 740, 'warmth from a campfire', 34, DIM, a, w='Medium', bg=CARD)

def s_inside(c, T, t):
    """Cut the flask open: two bottles, one inside the other, and a gap whose air is pumped out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Cut a flask ', INK), ('in half', SHINE)], sw_out(T, 1))
    headline(c, [('Two bottles', INK), (', one inside the other', DIM)], sw_in(T, 1) * sw_out(T, 2), size=78)
    headline(c, [('The gap: a ', INK), ('near-vacuum', VAC)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    x, y = 760, 580
    if m1 < .99: flask(c, x, y, .95, 1 - m1, cut=False)
    if m1 > .01:
        # air dots in the gap that get pumped away on line 2
        flask(c, x, y, .95, m1, gap=1.0)
        if m2 < .99:
            for k in range(22):
                side = -1 if k % 2 else 1
                yy = y - 190 + (k // 2) * 36
                c.circ(x + side * 105, yy + 6 * math.sin(t * 5 + k), 6, INK, m1 * (1 - m2), bg=GAP)
    if m1 > .01:
        c.arrow(1150, 430, 905, 430, INK, 5, m1, 18); c.text(1170, 430, 'outer bottle', 40, INK, m1, 'lm', 'Bold')
        c.arrow(1150, 620, 870, 620, INK, 5, m1, 18); c.text(1170, 620, 'inner bottle', 40, INK, m1, 'lm', 'Bold')
    if m2 > .01:
        c.arrow(1150, 520, 885, 520, VAC, 5, m2, 18); c.text(1170, 520, 'empty gap: air pumped out', 40, VAC, m2, 'lm', 'Bold')
        # a little pump pulling air out
        c.rr(1170, 700, 1530, 790, 24, CARD, m2, outline=VAC, ow=4)
        c.text(1350, 745, 'almost no air', 38, VAC, m2, w='Bold', bg=CARD)

def particles_box(c, x0, y0, x1, y1, a, t, full=True, col=INK):
    c.rr(x0, y0, x1, y1, 30, CARD if full else GAP, a, outline=(70, 76, 120) if full else VAC, ow=4)
    if not full: return
    for k in range(18):
        px = x0 + 50 + (k % 6) * (x1 - x0 - 100) / 5 + 10 * math.sin(t * 6 + k * 1.7)
        py = y0 + 70 + (k // 6) * 80 + 10 * math.cos(t * 5 + k)
        c.circ(px, py, 13, col, a, bg=CARD)

def s_gap(c, T, t):
    """Air on the left passes heat by bumping and flowing; the empty gap on the right passes neither."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Conduction needs ', INK), ('bumping', HEAT)], sw_out(T, 1))
    headline(c, [('Convection needs ', INK), ('flowing air', COLD)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Empty space: ', VAC), ('neither', INK)], sw_in(T, 2))
    m0, m1, m2 = hl(0), hl(1), hl(2)
    # left: a box of air
    particles_box(c, 160, 330, 860, 620, 1, t, True, mix(HEAT, .5 + .5 * m0, CARD))
    c.text(510, 670, 'air', 44, INK, 1, w='Bold')
    if m0 > .01:
        for k in range(5):   # heat passed hand to hand: a pink glow travels along a row
            u = ((t * .8) + k / 5) % 1
            c.circ(210 + 600 * u, 480, 22, HEAT, m0 * (1 - m1 * .7), bg=CARD)
    if m1 > .01:
        pts = [(260 + 480 * u, 470 + 110 * math.sin(u * 6.283 + t * 2)) for u in [k / 30 for k in range(31)]]
        c.line(pts, COLD, 7, m1, bg=CARD); c.arrow(pts[-3][0], pts[-3][1], pts[-1][0], pts[-1][1], COLD, 7, m1, 20)
    # right: the empty gap
    particles_box(c, 1060, 330, 1760, 620, 1, t, False)
    c.text(1410, 670, 'vacuum', 44, VAC, 1, w='Bold')
    c.text(1410, 475, '(nothing here)', 38, DIM, 1 - m2 * .3, w='Medium', bg=GAP)
    if m2 > .01:
        c.cross(1300, 790, 40, HEAT, m2); c.text(1300, 860, 'no touch', 32, HEAT, m2, w='Bold')
        c.cross(1520, 790, 40, COLD, m2); c.text(1520, 860, 'no flow', 32, COLD, m2, w='Bold')

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a teal pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Which one can cross ', INK), ('empty space', VAC), ('?', INK)], 1, bg=QUIZ, size=72)
    for k, txt in enumerate(('A   Conduction', 'B   Radiation')):
        u = fd(t, .8 + .3 * k)
        c.rr(260, 360 + k * 200, 1100, 500 + k * 200, 26, QUIZ2, u, outline=(90, 170, 180), ow=3, bg=QUIZ)
        c.text(310, 430 + k * 200, txt, 58, INK, u, 'lm', 'Bold', bg=QUIZ2)
    flask(c, 1500, 520, .55, fd(t, .5), bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1500, 790, 70, SHINE, u, bg=QUIZ); c.text(1500, 790, str(k) if k else '?', 70, DARK, u, w='Bold', bg=SHINE)

def s_shiny(c, T, t):
    """Radiation crosses the gap, so the walls shine like mirrors and bounce it back, both ways."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's B: ", INK), ('radiation', HEAT)], sw_out(T, 1))
    headline(c, [('Walls that shine like a ', INK), ('mirror', SHINE)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Heat ', HEAT), ('bounced back', SHINE), (', both ways', INK)], sw_in(T, 2), size=80)
    m0, m1, m2 = hl(0), hl(1), hl(2)
    x, y = 700, 580
    flask(c, x, y, 1.05, 1, shiny=m1)
    if m0 > .01 and m1 < .99:   # without the mirror: infrared crosses the empty gap
        for k in range(3):
            yy = y - 100 + k * 110
            wiggle(c, x + 40, yy, x + 300, yy, m0 * (1 - m1), t + k, HEAT, 6, 10, 3)
        c.text(1180, 470, 'light crosses empty space', 40, INK, m0 * (1 - m1), 'lm', 'Bold')
        c.text(1180, 530, "that's how the Sun warms us", 36, DIM, m0 * (1 - m1), 'lm', 'Medium')
    if m1 > .01:   # with the mirror: arrows go to the wall and come back
        for k in range(3):
            yy = y - 100 + k * 110; wx = x + 105 * 1.05
            wiggle(c, x + 10, yy, wx - 6, yy - 30, m1, t + k, HEAT, 6, 8, 2, head=False)
            wiggle(c, wx - 6, yy - 30, x + 20, yy - 60, m1, t + k, HEAT, 6, 8, 2)
        c.text(1180, 470, 'shiny surfaces', 44, SHINE, m1 * (1 - m2), 'lm', 'Bold')
        c.text(1180, 530, 'face the gap', 44, SHINE, m1 * (1 - m2), 'lm', 'Bold')
    if m2 > .01:   # and from outside: room or sun heat bounced away
        for k in range(2):
            yy = y - 60 + k * 140; ox = x + 140 * 1.05
            wiggle(c, ox + 300, yy - 40, ox + 8, yy, m2, t + k, SHINE, 6, 10, 3, head=False)
            wiggle(c, ox + 8, yy, ox + 300, yy + 40, m2, t + k, SHINE, 6, 10, 3)
        c.text(1200, 330, 'drink heat: bounced back in', 40, HEAT, m2, 'lm', 'Bold')
        c.text(1200, 760, 'outside heat: bounced away', 40, SHINE, m2, 'lm', 'Bold')

def s_leak(c, T, t):
    """The weak spot: heat sneaks out at the top, through the stopper and the neck where the walls join."""
    hl = lambda i: hl_(T, i)
    headline(c, [('So why does it ', INK), ('still', HEAT), (' cool down?', INK)], sw_out(T, 1))
    headline(c, [('The weak spot: ', INK), ('the top', HEAT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Keep the ', INK), ('lid', SHINE), (' on tight', INK)], sw_in(T, 2))
    x, y = 800, 610
    m1, m2 = hl(1), hl(2)
    flask(c, x, y, .9, 1, shiny=1)
    lv = .85 - .25 * fd(t, .3, 6) if m2 < .5 else .6
    thermo(c, 1260, 420, 760, lv, HEAT, 1)
    c.text(1260, 360, 'not perfect', 38, DIM, 1, w='Bold')
    if m1 > .01:
        top = y - 300 * .9
        for k, dx in enumerate((-80, 0, 80)):
            wiggle(c, x + dx * .4, top - 10, x + dx * 1.8, top - 95, m1 * (1 - m2 * .6), t + k, HEAT, 6, 8, 3)
        c.rr(90, 300, 570, 420, 26, CARD, m1, outline=HEAT, ow=4)
        c.text(330, 340, 'most heat escapes', 36, INK, m1, w='Bold', bg=CARD)
        c.text(330, 385, 'at the stopper and neck', 36, HEAT, m1, w='Bold', bg=CARD)
        c.arrow(570, 360, x - 80, y - 300 * .9 + 20, HEAT, 5, m1, 18)
        c.text(330, 460, 'where the two walls join', 32, DIM, m1 * (1 - m2), w='Medium')
    if m2 > .01:
        c.check(x + 160, y - 330, 40, ROOM, m2, fd(T(2), .3, .6))
        c.text(x, y + 255, 'a loose lid lets heat out', 38, SHINE, m2, w='Bold')

def s_history(c, T, t):
    """Timeline: Dewar's lab flask (1892), the Thermos product (1904), MRI scanners today."""
    hl = lambda i: hl_(T, i)
    headline(c, [('It started in a ', INK), ('lab', COLD)], sw_out(T, 1))
    headline(c, [('Then it became ', INK), ('Thermos', SHINE)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Today: inside ', INK), ('MRI scanners', COLD)], sw_in(T, 2))
    xs = (380, 960, 1540); yl = 760
    c.line([(200, yl), (1720, yl)], DIM, 6, 1)
    for k, (x, yr, lab, col) in enumerate(zip(xs, ('1892', '1904', 'today'), ('James Dewar, Scotland', 'two German glassblowers', 'liquid helium kept cold'), (COLD, SHINE, COLD))):
        m = hl(k); a = .2 + .8 * m
        c.circ(x, yl, 18, col, a)
        c.text(x, yl + 60, yr, 50, col, a, w='Bold')
        c.text(x, 300, lab, 36, INK, m, w='Bold')
        if k == 0:
            flask(c, x, 570, .5, a, liquid=(170, 220, 255))
            for j in range(4):
                c.circ(x - 110 + j * 73, 405 + 8 * math.sin(t * 3 + j), 8, (200, 240, 255), m)
            c.text(x, 345, 'for very cold substances', 30, DIM, m, w='Medium')
        if k == 1:
            flask(c, x, 570, .5, a, cut=False)
            c.rr(x - 70, 550, x + 70, 595, 10, SHINE, a, bg=STEEL); c.text(x, 572, 'THERMOS', 24, DARK, a, w='Bold', bg=SHINE)
        if k == 2:
            mri(c, x, 570, 1.0, a)

def s_recap(c, T, t):
    """Recap as three callouts pointing at the parts of one big flask."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', SHINE)], 1)
    x, y = 470, 590
    flask(c, x, y, .95, 1, shiny=hl(3))
    items = ((1, "it doesn't know hot from cold", 'it slows heat both ways', HEAT, (x + 140, y - 180)),
             (2, 'the empty gap', 'blocks conduction and convection', VAC, (x + 112, y + 10)),
             (3, 'shiny walls bounce radiation', 'the lid is the weak spot', SHINE, (x + 122, y + 200)))
    for ln, l1, l2, col, (px, py) in items:
        m = hl(ln); yy = 330 + (ln - 1) * 170; dx = 60 * (1 - m)
        c.line([(px, py), (820 + dx, yy)], col, 4, m)
        c.circ(px, py, 10, col, m)
        c.text(840 + dx, yy, str(ln) + '.  ' + l1, 50, col, .25 + .75 * m, 'lm', 'Bold')
        c.text(915 + dx, yy + 56, l2, 36, DIM, m, 'lm', 'Medium')
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A cut-open flask with heat bouncing inside, in the upper right, clear of the duration badge."""
    flask(c, 1500, 470, 1.05, 1, shiny=1)
    for k in range(3):
        yy = 370 + k * 110
        wiggle(c, 1510, yy, 1600, yy - 30, 1, k, HEAT, 8, 8, 2, head=False)
        wiggle(c, 1600, yy - 30, 1515, yy - 60, 1, k, HEAT, 8, 8, 2)

SCENES = [
 ('THE CLAIM', ["Your flask has no idea whether your drink is hot or cold.",
                "Hot coffee stays hot. Iced water stays cold. Same flask.",
                "It isn't choosing. It does one job: blocking heat, in both directions."], s_hook),
 ('THE RULE', ["Heat always flows from hot to cold.",
               "Leave a coffee on your desk, and its heat leaks out into the room.",
               "Leave iced water out, and the room's heat leaks in. Until both are just room temperature."], s_flow),
 ('THREE ROUTES', ["Heat has three ways to travel.",
                   "Conduction, by touch. Like a hot pan handle burning your hand.",
                   "Convection, carried by moving air or water. Like a breeze cooling your soup.",
                   "And radiation, as invisible infrared light. Like the warmth on your face from a campfire."], s_routes),
 ('INSIDE', ["Now, cut a flask in half.",
             "It's really two bottles, one inside the other.",
             "And the gap between them has had almost all its air pumped out. It's a near-vacuum."], s_inside),
 ('THE GAP', ["Conduction needs particles bumping into each other, passing heat along.",
              "Convection needs air or water that can flow.",
              "Empty space has neither. So heat can't cross the gap by touch, or by moving air."], s_gap),
 ('QUICK QUESTION', ["Quick question. The vacuum stops two of the three routes. Which one can still cross empty space? Conduction, or radiation?"], s_quiz),
 ('THE MIRROR', ["It's radiation. Light crosses empty space. That's how the Sun's heat reaches us.",
                 "So the surfaces facing the gap are made shiny, like a mirror.",
                 "A mirror bounces infrared back, like light. Your coffee's heat bounces back in. Outside heat bounces away."], s_shiny),
 ('THE WEAK SPOT', ["So why does your coffee still go cold, eventually?",
                    "Because a flask isn't perfect. Most of the heat escapes at the top, through the stopper, and the neck where the two walls join.",
                    "That's why the lid matters so much."], s_leak),
 ('WHERE IT CAME FROM', ["The idea started in a lab. In eighteen ninety-two, the Scottish scientist James Dewar built one for his experiments with extremely cold substances.",
                         "In nineteen oh four, two German glassblowers turned it into a product, and called it Thermos.",
                         "Today, double vacuum flasks keep liquid helium cold inside hospital MRI scanners."], s_history),
 ('RECAP', ["Three things to keep.",
            "One: a flask doesn't know hot from cold. It just slows heat, in both directions.",
            "Two: the empty gap blocks conduction and convection.",
            "Three: shiny walls bounce back radiation. And the lid is the weak spot.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, how, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Hot', HEAT), (' and ', INK), ('cold', COLD), ('. Same flask.', INK)], sw_out(T, 1), size=84)
    headline(c, [('It just ', INK), ('blocks heat', SHINE), (' both ways', INK)], sw_in(T, 1), size=84)
    flask(c, 960, 560, .9, 1, cut=False)
    cup(c, 520, 700, 1, t, hot=True)
    cup(c, 1400, 700, 1, t, hot=False)
    c.text(520, 820, 'hot coffee', 40, HEAT, 1, w='Bold')
    c.text(1400, 820, 'iced water', 40, COLD, 1, w='Bold')
    m = hl(1)
    if m > .01:
        wiggle(c, 1260, 420, 1110, 470, m, t, HEAT, head=False); c.cross(1100, 475, 26, HEAT, m)
        wiggle(c, 900, 520, 760, 480, m, t, HEAT, head=False); c.cross(770, 480, 26, HEAT, m)

def short_inside(c, T, t):
    s_inside(c, lambda i: T(0) + 3 if i <= 1 else (T(0) - 1.8 if i == 2 else -99), t)

def short_gap(c, T, t):
    s_gap(c, lambda i: T(0) + 4 if i <= 1 else (T(0) if i == 2 else -99), t)

def short_shiny(c, T, t):
    s_shiny(c, lambda i: T(0) + 4 if i <= 1 else (T(0) - 2.0 if i == 2 else -99), t)

SHORT_SCENES = [
 ('THE CLAIM', ["How does one flask keep coffee hot, and iced water cold?",
                "It doesn't choose. It just blocks heat from moving, in either direction."], short_hook),
 ('INSIDE', ["Inside are two bottles, one inside the other, with almost all the air pumped out of the gap between them."], short_inside),
 ('THE GAP', ["With no air in the gap, heat can't cross it by touch, or by moving air. That blocks two of the three ways heat travels."], short_gap),
 ('THE MIRROR', ["And shiny walls bounce heat that travels as infrared light back where it came from."], short_shiny),
 ('SO', ["So hot stays hot, and cold stays cold, for hours.",
         "Until heat sneaks out through the lid."], card('No air. Shiny walls.', 'Heat blocked both ways.')),
]
SHORT_HITS = [(4, 0, 0.0)]
