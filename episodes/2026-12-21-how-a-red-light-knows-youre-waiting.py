"""Episode: how does a red light know you're waiting? (inductive loop detectors in the road).
Sources: Transport for NSW, 'Bicycle detection at traffic lights' (most NSW traffic lights use loops of thin wire set
into the road near the stop line; the loops produce an electromagnetic field that detects metal; a vehicle that stays
on the loop creates a demand, moving out of the detection zone cancels it; loops are generally in the middle of the lane
just behind the stop line; bicycles have less metal and sometimes fail to trigger; diamond markings on bicycle paths
show the most sensitive spot; cuts in the road surface mark where the loop wires are; carbon bikes usually have some
metal in the pedals or wheels, detectors should still pick that up in the best position).
Department of State Growth, Tasmania, 'How do traffic signals work' (loops buried in the road near the stop line; when a
vehicle passes over the loop the magnetic field (inductance) changes and the controller is told a vehicle is waiting;
pressing the pedestrian push button tells the controller a pedestrian is waiting).
US FHWA Traffic Detector Handbook, 3rd ed. (2006), ch. 2 (the electronics unit sends energy into the loop at 10 kHz to
200 kHz; the vehicle induces eddy currents that decrease the loop's inductance; many states specify the unit must
respond to a 0.02 percent change in inductance), ch. 4 (standard loop 6 x 6 ft; small-vehicle detection needs high
sensitivity; video, microwave radar and magnetometers as other detectors).
Transport Victoria, 'SCATS' (developed by NSW traffic engineers in 1974; detectors count vehicles in each lane and
measure density; timing adapts in real time). SCATS website (installed at more than 60,000 intersections across 200
cities and 30 countries; established by the NSW Government in the mid 1970s). Wikipedia 'Sydney Coordinated Adaptive
Traffic System' (detectors are generally inductive loops in the pavement).
No invented numbers; all drawings are diagrams."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "How Does a Red Light Know You're Waiting?"
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = "How does a red light know you're there?"   # 39 chars
HITS = [(0, 0, 0.0), (3, 2, 0.0), (5, 2, 0.0)]           # the question; "someone is waiting"; "the middle of the lane"
THUMB = ['LOOK DOWN', 'AT THE NEXT', 'RED LIGHT']
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 2): 0.5, (3, 1): 0.5, (4, 0): 0.3}
SHORT_PAUSES = {(0, 0): 0.2, (2, 1): 0.3}

# Colour code: CY = the magnetic field; YE = your car (the thing that matters); GR = detected / go; PK = red / missed.
ROAD = (44, 48, 62); ROAD2 = (36, 40, 52); PAINT = (225, 228, 235); CUT = (16, 18, 24); SEAL = (70, 74, 90)
VERGE = (24, 46, 40); DARK = (8, 10, 22); METAL = (175, 185, 200); CARC = (236, 176, 60); CAR2 = (110, 140, 220)
BOX = (96, 104, 124); POLE = (70, 76, 96)
LX0, LX1, LY0, LY1 = 1130, 1340, 650, 790                # the loop in our lane (top view)
STOPX = 1380

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=66):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=66, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

# ---------- shapes ----------
def road(c, a=1.0):
    """Top view: a two-lane road running left to right, a cross street on the right, our lane at the bottom."""
    if a <= .01: return
    c.rr(120, 430, 1800, 830, 0, ROAD, a)
    c.rr(1440, 300, 1760, 860, 0, ROAD, a)
    for x in range(160, 1360, 120):
        c.rr(x, 626, x + 64, 634, 3, PAINT, a * .8, bg=ROAD)
    c.rr(STOPX - 6, 640, STOPX + 6, 822, 2, PAINT, a, bg=ROAD)

def loop_cuts(c, a=1.0, glow=0.0, x0=LX0, y0=LY0, x1=LX1, y1=LY1):
    """The saw cuts that hold the loop wire: a rectangle of thin dark sealed slots (plus an optional glow on them)."""
    if a <= .01: return
    if glow > .01:
        c.rr(x0 - 8, y0 - 8, x1 + 8, y1 + 8, 6, None, glow * a, outline=YE, ow=10, bg=ROAD)
    c.rr(x0, y0, x1, y1, 4, None, a, outline=CUT, ow=7, bg=ROAD)
    c.rr(x0 + 2, y0 + 2, x1 - 2, y1 - 2, 3, None, a * .7, outline=SEAL, ow=2, bg=CUT)
    c.line([(x0, y0 + 20), (x0 - 50, y0 - 40)], CUT, 7, a, ROAD)        # lead-in slot

def car(c, x, y, col=CARC, a=1.0, s=1.0, bg=ROAD):
    """Top view of a car pointing right, centred on (x, y)."""
    if a <= .01: return
    L, Wd = 250 * s, 124 * s
    for dx in (-.32, .32):
        for dy in (-1, 1):
            c.rr(x + dx * L - 24 * s, y + dy * Wd / 2 - 10 * s, x + dx * L + 24 * s, y + dy * Wd / 2 + 10 * s, 5 * s, DARK, a, bg=bg)
    c.rr(x - L / 2, y - Wd / 2, x + L / 2, y + Wd / 2, 34 * s, col, a, bg=bg)
    c.rr(x + L * .08, y - Wd * .38, x + L * .26, y + Wd * .38, 12 * s, (40, 52, 80), a, bg=col)
    c.rr(x - L * .36, y - Wd * .34, x - L * .22, y + Wd * .34, 10 * s, (40, 52, 80), a, bg=col)
    c.rr(x - L * .2, y - Wd * .36, x + L * .06, y + Wd * .36, 14 * s, mix(col, .8, (255, 255, 255)), a * .5, bg=col)

def bike(c, x, y, a=1.0, s=1.0, bg=ROAD):
    """Top view of a bicycle pointing right: two wheels, frame, bars, rider's helmet."""
    if a <= .01: return
    for dx in (-60, 60):
        c.rr(x + dx * s - 34 * s, y - 7 * s, x + dx * s + 34 * s, y + 7 * s, 7 * s, METAL, a, bg=bg)
    c.line([(x - 60 * s, y), (x + 60 * s, y)], (220, 80, 90), 8 * s, a, bg)
    c.line([(x + 50 * s, y - 36 * s), (x + 50 * s, y + 36 * s)], METAL, 7 * s, a, bg)
    c.circ(x - 6 * s, y, 26 * s, (90, 200, 160), a, bg=bg)

def signal(c, x, y, state='red', a=1.0, s=1.0):
    """Front view of a three-lamp traffic signal head; (x, y) is the top centre."""
    if a <= .01: return
    c.rr(x - 6 * s, y + 200 * s, x + 6 * s, y + 250 * s, 3, POLE, a)
    c.rr(x - 50 * s, y, x + 50 * s, y + 200 * s, 18 * s, (30, 32, 40), a, outline=POLE, ow=3)
    on = {'red': 0, 'amber': 1, 'green': 2}.get(state, -1)
    for k, col in enumerate(((235, 60, 70), (250, 170, 40), (60, 220, 120))):
        lit = k == on
        if lit: c.circ(x, y + 36 * s + k * 64 * s, 40 * s, col, a * .25)
        c.circ(x, y + 36 * s + k * 64 * s, 25 * s, col if lit else mix(col, .18, (30, 32, 40)), a, bg=(30, 32, 40))

def cabinet(c, x, y, a=1.0, needle=0.0, bg=BG):
    """Roadside controller box with a little meter; needle 0..1 swings when the loop changes."""
    if a <= .01: return
    c.rr(x - 60, y - 70, x + 60, y + 70, 10, BOX, a, bg=bg)
    c.rr(x - 44, y - 50, x + 44, y + 4, 8, DARK, a, bg=BOX)
    ang = math.pi * (1.0 - .15 - .7 * needle)
    c.line([(x, y - 2), (x + 34 * math.cos(ang), y - 2 - 34 * math.sin(ang))], GR if needle > .5 else INK, 4, a, DARK)
    c.circ(x - 26, y + 36, 8, GR if needle > .5 else (60, 66, 80), a, bg=BOX)

def field(c, t, a, strength=1.0, col=CY, cx=None, cy=None, w=None, h=None):
    """Rings of magnetic field pulsing out from the loop; weaker strength = smaller, dimmer rings."""
    if a <= .01: return
    cx = cx or (LX0 + LX1) / 2; cy = cy or (LY0 + LY1) / 2; w = w or (LX1 - LX0); h = h or (LY1 - LY0)
    for k in range(4):
        ph = ((t * .6 + k / 4) % 1.0)
        g = 14 + 60 * ph * strength
        al = a * (1 - ph) * (.35 + .5 * strength)
        c.rr(cx - w / 2 - g, cy - h / 2 - g, cx + w / 2 + g, cy + h / 2 + g, 18 + g * .4, None, al, outline=col, ow=4, bg=ROAD)

def current(c, t, a, x0=LX0, y0=LY0, x1=LX1, y1=LY1):
    """Dots of current running round the loop, switching direction back and forth."""
    if a <= .01: return
    per = 2 * ((x1 - x0) + (y1 - y0))
    off = 40 * math.sin(t * 9)
    for k in range(10):
        d = (k * per / 10 + off) % per
        if d < x1 - x0: px, py = x0 + d, y0
        elif d < (x1 - x0) + (y1 - y0): px, py = x1, y0 + d - (x1 - x0)
        elif d < 2 * (x1 - x0) + (y1 - y0): px, py = x1 - (d - (x1 - x0) - (y1 - y0)), y1
        else: px, py = x0, y1 - (d - 2 * (x1 - x0) - (y1 - y0))
        c.circ(px, py, 7, YE, a, bg=CUT)

def camera_icon(c, x, y, a, bg=BG):
    c.rr(x - 60, y - 36, x + 50, y + 36, 10, METAL, a, bg=bg)
    c.d.polygon([((x + 50) * c.k, (y - 20) * c.k), ((x + 86) * c.k, (y - 36) * c.k), ((x + 86) * c.k, (y + 36) * c.k), ((x + 50) * c.k, (y + 20) * c.k)], fill=mix(METAL, a, bg))
    c.circ(x - 6, y, 20, DARK, a, bg=METAL)

def scale_icon(c, x, y, a, bg=BG):
    c.rr(x - 80, y + 10, x + 80, y + 40, 8, METAL, a, bg=bg)
    c.circ(x, y - 26, 34, METAL, a, bg=bg); c.circ(x, y - 26, 26, DARK, a, bg=METAL)
    c.line([(x, y - 26), (x + 14, y - 42)], PK, 4, a, DARK)

def wires(c, a, cabx=900, caby=360):
    """Lead-in from the loop to the roadside box, then on to the signal."""
    if a <= .01: return
    c.line([(LX0 - 50, LY0 - 40), (LX0 - 50, caby + 70), (cabx + 60, caby + 70)], (120, 128, 150), 4, a * .8, ROAD)
    c.line([(cabx + 60, caby - 20), (1580, caby - 20)], (120, 128, 150), 4, a * .8)

def scene_base(c, a, state='red', t=0.0, cab=True, needle=0.0):
    road(c, a)
    loop_cuts(c, a)
    if cab:
        wires(c, a); cabinet(c, 900, 360, a, needle)
    signal(c, 1630, 250 if cab else 250, state, a * .95, .8)

# ---------- scenes ----------
def s_hook(c, T, t):
    """A car rolls up to a red light. Line 1: no camera, no scale. Line 2: look down, the lines light up."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('How does a ', INK), ('red light', PK), (' know you\'re waiting?', INK)],
                 [('Usually not a ', INK), ('camera', DIM), ('. Not a ', INK), ('scale', DIM)],
                 [('Look down. The answer is ', INK), ('cut into the road', YE)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    road(c, a0); loop_cuts(c, a0, glow=m2 * (.6 + .4 * math.sin(t * 4)))
    signal(c, 1630, 250, 'red', a0, .8)
    x = 300 + (LX0 + LX1) / 2 - 300 - (1 - fd(T(0), 0, 2.4)) * 700
    car(c, x, 720, CARC, a0 * (1 - .65 * m2))
    if m1 > .01:
        ab = m1 * (1 - m2)
        camera_icon(c, 560, 330, ab); c.cross(575, 330, 110, PK, ab)
        scale_icon(c, 860, 340, ab); c.cross(860, 330, 110, PK, ab)
    if m2 > .01:
        c.arrow(LX0 - 160, 560, LX0 - 30, 640, YE, 6, m2, 22)
        tag(c, LX0 - 200, 520, 'these lines', YE, m2, size=30)

def s_lines(c, T, t):
    """Close-up of the cuts; then a cutaway shows the wire inside the slot."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Thin lines, just behind the ', INK), ('stop line', INK)],
                 [('Often a rectangle about ', INK), ('as wide as a car', YE)],
                 [('Under them: a ', INK), ('loop of wire', YE)],
                 [('An ', INK), ('inductive loop', CY)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    # big top view of the lane end
    c.rr(140, 300, 1080, 840, 24, ROAD, a0)
    c.rr(940, 300, 958, 840, 2, PAINT, a0, bg=ROAD)
    bx0, by0, bx1, by1 = 480, 400, 860, 740
    loop_cuts(c, a0, glow=m2 * .8, x0=bx0, y0=by0, x1=bx1, y1=by1)
    c.text(949, 870, 'stop line', 26, DIM, a0, w='Medium')
    if m1 > .01:
        c.arrow(bx0, 780, bx1, 780, YE, 4, m1, 14); c.arrow(bx1, 780, bx0, 780, YE, 4, m1, 14)
        c.text((bx0 + bx1) / 2, 812, 'US standard: 1.5 to 1.8 m', 28, YE, m1, w='Bold', bg=ROAD)
        car(c, (bx0 + bx1) / 2, 570, CARC, m1 * .25 * (1 - m2), s=1.55)
    if m2 > .01:
        # cutaway: the slot in cross-section with wire turns inside
        px0, py0 = 1180, 360
        c.rr(px0, py0, px0 + 580, py0 + 400, 24, CARD, m2, outline=YE, ow=3)
        c.text(px0 + 290, py0 + 50, 'Inside one cut', 34, INK, m2, w='Bold', bg=CARD)
        c.rr(px0 + 40, py0 + 120, px0 + 540, py0 + 340, 6, ROAD, m2, bg=CARD)
        c.rr(px0 + 260, py0 + 120, px0 + 320, py0 + 300, 4, CUT, m2, bg=ROAD)
        c.rr(px0 + 260, py0 + 120, px0 + 320, py0 + 160, 4, SEAL, m2, bg=CUT)
        for k in range(3):
            c.circ(px0 + 290, py0 + 196 + k * 34, 13, YE, m2 * fd(T(2), .3 + k * .2), bg=CUT)
        c.text(px0 + 120, py0 + 100, 'road surface', 24, DIM, m2, w='Medium', bg=CARD)
        c.text(px0 + 440, py0 + 230, 'wire', 30, YE, m2, w='Bold', bg=ROAD)
        c.arrow(px0 + 408, py0 + 230, px0 + 318, py0 + 230, YE, 3, m2, 10)
        c.text(px0 + 290, py0 + 372, 'sealed in the slot', 26, DIM, m2, w='Medium', bg=CARD)
    if m3 > .01: tag(c, 1470, 820, 'inductive loop', CY, m3, size=34)

def s_field(c, T, t):
    """A box at the roadside pushes a back-and-forth current round the loop; the loop makes a field."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A ', INK), ('box', INK), (' by the road sends power round the loop', INK)],
                 [('Back and forth, ', INK), ('10,000+ times a second', YE)],
                 [('That makes an invisible ', INK), ('magnetic field', CY)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    scene_base(c, a0, 'red', t)
    if a0 > .01: tag(c, 900, 260, 'controller', DIM, a0, size=26)
    current(c, t if m1 > .01 else t * .2, a0)
    if m1 > .01:
        ph = math.sin(t * 9)
        c.arrow(560, 720 + 0, 560 + 120 * ph, 720, YE, 7, m1, 20) if abs(ph) > .15 else None
        c.text(560, 790, 'current flips', 28, YE, m1, w='Bold', bg=ROAD)
    field(c, t, m2, 1.0)
    if m2 > .01: tag(c, (LX0 + LX1) / 2, 880 - 20, 'just above the road', CY, m2, size=28)

def s_car(c, T, t):
    """The car rolls onto the loop: the field squeezes and turns yellow, the meter swings, the box signals."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Your car brings a lot of ', INK), ('metal', YE)],
                 [('The metal ', INK), ('pushes back', YE), (' on the field', INK)],
                 [('The box tells the lights: ', INK), ('someone is waiting', GR)],
                 [('Like a ', INK), ('metal detector', CY), (', buried in the lane', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    scene_base(c, a0, 'red', t, needle=m1 * (.6 + .4 * fd(T(1), .4, .8)))
    current(c, t, a0 * .7)
    field(c, t, a0, 1.0 - .55 * m1, mix(YE, m1, CY))
    p = fd(T(0), .2, 2.0)
    car(c, 420 + p * ((LX0 + LX1) / 2 - 420), 720, CARC, a0)
    if m1 > .01:
        tag(c, 600, 880 - 20, 'the loop\'s signal changes', YE, m1 * (1 - m3), size=28)
    if m2 > .01:
        for k in range(3):
            d = ((t * 1.4 + k / 3) % 1.0)
            x = 960 + 640 * d
            c.circ(x, 340, 9, GR, m2 * (1 - d))
        tag(c, 1280, 520 - 60, 'someone is waiting', GR, m2, size=30)
    if m3 > .01:
        # beach metal detector: a disc on a stick, with rings
        x, y = 540, 360
        c.line([(x - 120, y - 80), (x, y + 10)], METAL, 8, m3)
        c.rr(x - 50, y, x + 70, y + 36, 18, METAL, m3)
        for k in range(2): c.circ(x + 10, y + 18, 60 + k * 26, None, m3 * .5, outline=CY, ow=3)

def s_sensitive(c, T, t):
    """0.02 percent: a long bar with a sliver lit."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('It\'s ', INK), ('sensitive', YE)],
                 [('Two hundredths of ', INK), ('one percent', YE)]])
    m1 = hl(1)
    a0 = fd(T(0), 0, .5)
    c.text(960, 380, '0.02%', 170, YE, a0, w='Bold')
    c.text(960, 500, 'change the detector must notice (many US states)', 32, DIM, a0, w='Medium')
    if m1 > .01:
        x0, x1, y = 260, 1660, 680
        c.rr(x0, y - 40, x1, y + 40, 20, CARD, m1, outline=DIM, ow=3)
        c.rr(x1 - 22, y - 40, x1 - 20, y + 40, 1, YE, m1, bg=CARD)
        c.circ(x1 - 21, y, 70, None, m1 * (.6 + .4 * math.sin(t * 4)), outline=YE, ow=4, bg=CARD)
        c.text(x1 - 21, y + 120, 'the change', 30, YE, m1, w='Bold')
        c.text(810, y + 100, 'Even this sliver is too wide: the real change would be thinner than a hair', 28, INK, m1, w='Medium')
        c.text(960, y - 80, 'the loop\'s whole signal', 28, DIM, m1, w='Medium')

def s_stay(c, T, t):
    """Three positions: on the loop (check), too far back (cross), past the loop (cross); then the best spot."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('It only knows while you\'re ', INK), ('on the loop', YE)],
                 [('Too far back, or past it: request ', INK), ('lost', PK)],
                 [('Best spot: ', INK), ('middle of the lane, behind the line', GR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    road(c, a0); loop_cuts(c, a0, glow=m2 * .7)
    signal(c, 1630, 250, 'red', a0, .8)
    cx = (LX0 + LX1) / 2
    if m1 < .99:
        car(c, cx, 720, CARC, a0 * (1 - m1))
        field(c, t, a0 * (1 - m1), .45, YE)
        c.check(cx, 560, 80, GR, a0 * (1 - m1), fd(T(0), .5, .6))
    if m1 > .01:
        ph = (T(1) % 4) / 4 if T(1) > 0 else 0
        back = (ph < .5) or m2 > .01
        if m2 < .99:
            if back:
                car(c, 640, 720, CAR2, m1 * (1 - m2)); c.cross(640, 560, 80, PK, m1 * (1 - m2))
                c.text(640, 880 - 30, 'too far back', 30, PK, m1 * (1 - m2), w='Bold')
            else:
                car(c, 1490, 720, CAR2, m1 * (1 - m2)); c.cross(1490, 560, 80, PK, m1 * (1 - m2))
                c.text(1490, 880 - 30, 'rolled past', 30, PK, m1 * (1 - m2), w='Bold')
            field(c, t, m1 * (1 - m2), 1.0)
    if m2 > .01:
        car(c, cx, 720, CARC, m2)
        c.check(cx, 560, 80, GR, m2, fd(T(2), .2, .6))
        c.arrow(cx, 420, cx, 470, GR, 6, m2, 18)

def s_bike(c, T, t):
    """A bike has less metal: a weak change. Diamond marking shows the sweet spot; wheels and pedals carry metal."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Bikes', YE), (' have less metal: a ', INK), ('weaker change', PK)],
                 [('Some NSW bike paths mark the ', INK), ('sensitive spot', YE)],
                 [('A carbon bike usually has ', INK), ('metal', YE), (' in wheels or pedals', INK)],
                 [('Stop right on the lines', GR)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    c.rr(140, 380, 1360, 840, 24, ROAD, a0)
    c.rr(1240, 400, 1254, 820, 2, PAINT, a0, bg=ROAD)
    x0, y0, x1, y1 = 820, 500, 1140, 740
    loop_cuts(c, a0, glow=m3 * .7, x0=x0, y0=y0, x1=x1, y1=y1)
    if m1 > .01:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        c.d.polygon([(cx * c.k, (cy - 60) * c.k), ((cx + 40) * c.k, cy * c.k), (cx * c.k, (cy + 60) * c.k), ((cx - 40) * c.k, cy * c.k)],
                    outline=mix(PAINT, m1 * a0, ROAD), width=int(5 * c.k))
    bxp = 360 + fd(T(0), .2, 1.6) * ((x0 + x1) / 2 - 360) if m3 < .01 else (x0 + x1) / 2
    bike(c, bxp, (y0 + y1) / 2 + (0 if m1 < .01 else 0), a0, 1.3)
    field(c, t, a0, .15 + .3 * m3, mix(YE, m3, PK), (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)
    # meter on the right: small change for the bike
    mx = 1620
    c.rr(mx - 150, 330, mx + 150, 700, 24, CARD, a0, outline=DIM, ow=3)
    c.text(mx, 380, 'change', 30, INK, a0, w='Bold', bg=CARD)
    for k, (lab, v, col) in enumerate((('car', 1.0, YE), ('bike', .25 + .2 * m3, PK if m3 < .5 else GR))):
        bx = mx - 60 + k * 120; h = 220 * v
        c.rr(bx - 36, 640 - h, bx + 36, 640, 8, col, a0, bg=CARD)
        c.text(bx, 670, lab, 26, INK, a0, w='Medium', bg=CARD)
    c.text(mx, 760, 'Diagram', 24, DIM, a0, w='Medium')
    if m2 > .01:
        for dx in (-78, 78):
            c.circ(bxp + dx * 1.3 * .77, (y0 + y1) / 2, 44, None, m2 * (1 - m3 * .5), outline=YE, ow=4, bg=ROAD)

def s_walk(c, T, t):
    """The pedestrian push button tells the controller someone is waiting to cross."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('On foot? Your detector is the ', INK), ('button', YE)],
                 [('Press it: ', INK), ('someone is waiting to cross', GR)]])
    m1 = hl(1)
    a0 = fd(T(0), 0, .5)
    x, y = 760, 560
    c.rr(x - 12, 300, x + 12, 860, 4, POLE, a0)
    c.rr(x - 120, y - 170, x + 120, y + 170, 30, (226, 190, 60), a0)
    c.rr(x - 90, y - 140, x + 90, y - 20, 16, DARK, a0, bg=(226, 190, 60))
    c.text(x, y - 80, 'WAIT', 44, PK if m1 > .3 else (90, 60, 70), a0, w='Bold', bg=DARK)
    pr = m1 * (1 - abs(math.sin(min(T(1), 1.2) * 2.6))) if m1 > .01 else 0
    c.circ(x, y + 70, 62 - 6 * pr, (60, 60, 70), a0, bg=(226, 190, 60))
    c.circ(x, y + 70, 46 - 6 * pr, METAL, a0, bg=(60, 60, 70))
    cabinet(c, 1300, 560, a0, needle=m1)
    if m1 > .01:
        for k in range(3):
            d = ((t * 1.2 + k / 3) % 1.0)
            c.circ(x + 140 + (1300 - 60 - x - 140) * d, 560, 9, GR, m1 * (1 - d))
        tag(c, 1300, 700, 'someone is waiting', GR, m1, size=30)

def s_scats(c, T, t):
    """A city grid of intersections; loops count cars; green times stretch and shrink; the scale today."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('In many cities, the loops ', INK), ('do more', YE)],
                 [('SCATS', CY), (', from New South Wales, ', INK), ('counts cars', YE)],
                 [('Green times ', INK), ('adjust', GR), (' as traffic changes', INK)],
                 [('More than ', INK), ('60,000 intersections', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    xs = (360, 760, 1160, 1560); ys = (360, 620)
    for y in ys: c.rr(200, y - 30, 1720, y + 30, 0, ROAD2, a0 * (1 - m3))
    for x in xs: c.rr(x - 30, 260, x + 30, 760, 0, ROAD2, a0 * (1 - m3))
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            ak = a0 * (1 - m3)
            if ak < .01: continue
            c.rr(x - 30, y - 30, x + 30, y + 30, 6, None, ak, outline=YE if m1 > .5 else DIM, ow=3, bg=ROAD2)
            ph = (t * .5 + i * .3 + j * .45) % 1.0
            c.circ(x + 44, y - 44, 12, (60, 220, 120) if ph < .5 else (235, 60, 70), ak)
            if m1 > .01:
                n = int(12 + 8 * i + 5 * j + (T(1) * (3 + i)) % 9) if T(1) > 0 else 0
                c.text(x - 80, y + 58, str(n), 26, YE, ak * m1, w='Bold')
            if m2 > .01:
                g = .5 + .45 * math.sin(t * 1.2 + i + j * 2)
                c.rr(x + 60, y + 44, x + 60 + 110 * g, y + 60, 6, GR, ak * m2)
    if m1 > .01 and m3 < .5:
        c.text(960, 840, 'Illustrative: numbers and bars are made up for the diagram', 24, DIM, m1 * (1 - m3), w='Medium')
    if m3 > .01:
        c.text(960, 440, '60,000+', 150, YE, m3, w='Bold')
        c.text(960, 560, 'intersections, about 200 cities, 30 countries', 40, INK, m3, w='Medium')
        c.text(960, 640, 'SCATS, developed in NSW in the 1970s', 30, DIM, m3, w='Medium')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'The lines hide', 'a loop of wire', 'with a field', CY),
            (2, 'Your car\'s metal', 'changes the field.', 'The light learns', YE),
            (3, 'Stop over', 'the lines, mid-lane.', 'Even on a bike', GR))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.rr(x - 110, 400 + dy, x + 110, 540 + dy, 4, None, a, outline=CUT, ow=8, bg=CARD)
            c.rr(x - 110, 400 + dy, x + 110, 540 + dy, 4, None, a, outline=YE, ow=3, bg=CARD)
            c.rr(x - 140, 370 + dy, x + 140, 570 + dy, 30, None, a * .6, outline=CY, ow=3, bg=CARD)
        elif ln == 2:
            car(c, x, 470 + dy, CARC, a, .9, bg=CARD)
            signal(c, x + 190, 380 + dy, 'green' if m > .5 else 'red', a, .4)
        else:
            c.rr(x - 120, 410 + dy, x + 120, 530 + dy, 4, None, a, outline=CUT, ow=6, bg=CARD)
            bike(c, x, 470 + dy, a, 1.0, bg=CARD)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 34, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 34, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A car seen from above, sitting on a glowing loop, with a red light above."""
    c.rr(1170, 430, 1850, 900, 30, ROAD, 1)
    loop_cuts(c, 1, glow=.9, x0=1330, y0=560, x1=1700, y1=800)
    car(c, 1515, 680, CARC, 1, 1.35)
    signal(c, 1760, 160, 'red', 1, 1.0)

SCENES = [
 ('RED LIGHT', ["How does a red light know you're waiting?",
                "It's usually not a camera. And it's not weighing your car.",
                "Next time you stop, look down. The answer is cut into the road."], s_hook),
 ('THE LINES', ["See those thin dark lines in the road, just behind the stop line?",
                "Often they make a rectangle, about as wide as a car.",
                "Under them is a loop of wire, sealed into the road.",
                "Traffic engineers call it an inductive loop."], s_lines),
 ('THE FIELD', ["A box at the side of the road sends electricity around that loop.",
                "The current flips back and forth at least ten thousand times every second.",
                "That makes an invisible magnetic field, sitting just above the road."], s_field),
 ('YOUR CAR', ["Now you roll up. Under your car is a lot of metal.",
               "That metal pushes back on the field, and the loop's electrical signal changes.",
               "The box notices, and tells the traffic lights: someone is waiting.",
               "It's a bit like a metal detector at the beach, buried under your lane."], s_car),
 ('HOW SENSITIVE', ["And it's sensitive. Many US states ask for detectors that notice a change of just 0.02 percent.",
                    "That's two hundredths of one percent."], s_sensitive),
 ('STAY ON IT', ["Here's the catch. It only knows you're there while you're over the loop.",
                 "Stop too far back, or roll forward past it, and your request can be cancelled.",
                 "So the best spot is the middle of the lane, just behind the stop line."], s_stay),
 ('BIKES', ["Bikes have it harder. Less metal means a weaker change.",
            "So some bike paths in New South Wales have diamond markings that show the most sensitive spot.",
            "Even a carbon bike usually has some metal in its wheels or pedals.",
            "Stop right over the lines, and the loop should still find you."], s_bike),
 ('ON FOOT', ["Walking? Your detector is the push button.",
              "Pressing it tells the controller that someone is waiting to cross."], s_walk),
 ('THE BIG PICTURE', ["In many cities, the loops do more than wait for you.",
                      "A system called SCATS, first developed in New South Wales in the 1970s, uses road detectors to count the cars.",
                      "Then it adjusts how long each green light lasts, as traffic changes.",
                      "Today, it runs at more than sixty thousand intersections in about thirty countries."], s_scats),
 ('RECAP', ["Three things to remember.",
            "One: those lines in the road hide a loop of wire with a magnetic field.",
            "Two: your car's metal changes that field, and the lights learn you're there.",
            "Three: stop in the middle of the lane, right over the lines. Even on a bike.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: the question (s_hook line 0); line 1: look down (s_hook line 2)."""
    if T(1) < 0: s_hook(c, lambda i: (T(0) if i == 0 else -99), t)
    else: s_hook(c, lambda i: (T(1) + 6 if i == 0 else (T(1) + 3 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_loop(c, T, t):
    """Line 0: a loop of wire under the lines (s_lines line 2); line 1: current and field (s_field lines 1-2)."""
    if T(1) < 0: s_lines(c, lambda i: (T(0) + 8 if i == 0 else (T(0) + 5 if i == 1 else (T(0) if i == 2 else -99))), t)
    else: s_field(c, lambda i: (T(1) + 4 if i == 0 else (T(1) + 1 if i == 1 else (T(1) - 1.6 if i == 2 else -99))), t)

def short_car(c, T, t):
    """Line 0: metal changes the field (s_car lines 0-1); line 1: the box signals (s_car line 2)."""
    if T(1) < 0: s_car(c, lambda i: (T(0) + 2.6 if i == 0 else (T(0) - .8 if i == 1 else -99)), t)
    else: s_car(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 5 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_stay(c, T, t):
    """Line 0: off the loop = cancelled (s_stay line 1); line 1: best spot (s_stay line 2)."""
    if T(1) < 0: s_stay(c, lambda i: (T(0) + 4 if i == 0 else (T(0) if i == 1 else -99)), t)
    else: s_stay(c, lambda i: (T(1) + 8 if i == 0 else (T(1) + 4 if i == 1 else (T(1) if i == 2 else -99))), t)

SHORT_SCENES = [
 ('RED LIGHT', ["How does a red light know you're waiting?",
                "It's not weighing your car. Look down. The answer is cut into the road."], short_q),
 ('THE LOOP', ["Those thin lines behind the stop line hide a loop of wire.",
               "A box by the road sends a current flipping through it, making a magnetic field."], short_loop),
 ('YOUR CAR', ["When you roll on, the metal in your car changes that field.",
               "The box notices, and tells the lights someone is waiting."], short_car),
 ('STAY ON IT', ["But only while you're on it. Roll off, and your turn can be cancelled.",
                 "So stop in the middle of the lane, just behind the line."], short_stay),
 ('SO', ["A loop of wire under the road feels your car's metal.",
         "So stop right over the lines."], card('A wire loop feels your car.', 'Stop right over the lines.', size=76)),
]
SHORT_HITS = [(4, 0, 0.0)]
