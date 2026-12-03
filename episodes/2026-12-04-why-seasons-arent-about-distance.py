"""Episode: Why Isn't Summer When Earth Is Closest to the Sun? (perihelion in January, opposite hemispheres, the 23.5 degree tilt, sun angle, day length, the small 7% effect)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why We Have Seasons'                          # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 155 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Closest to the Sun, yet winter?'               # headline on the vertical Short
HITS = [(0, 1, 0.0), (3, 0, 0.0), (5, 0, 0.0)]               # "half the planet is in winter", "a lean", "It spreads out"
THUMB = ['NOT THE', 'DISTANCE.', "IT'S THE TILT"]
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.4, (4, 0): 3.4, (2, 0): 0.5}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 8.0                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'a hundred and forty-seven million kilometres': '147 million km',
                 'a hundred and fifty-two million': '152 million', 'three percent': '3%',
                 'twenty-three and a half degrees': '23.5 degrees', 'fifteen hours': '15 hours',
                 'nine or ten': '9 or 10', 'seven percent': '7%'}

# Colour code kept in every scene:
# the Sun and sunlight yellow, the north cyan, the south pink, Earth's axis (the tilt) purple, distance green.
LIGHT = YE; NORTH = CY; SOUTH = PK; AXIS = PU; DIST = GR
QUIZ = (46, 28, 74); DARK = (20, 22, 38); GROUND = (24, 30, 52)
OCEAN = (36, 84, 160); LAND = (64, 150, 108); SUNC = (255, 190, 60)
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
def chord(c, x, y, r, a0, a1, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.chord(((x - r) * c.k, (y - r) * c.k, (x + r) * c.k, (y + r) * c.k), a0, a1, fill=mix(col, a, bg))

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def oval(c, x, y, rx, ry, col, a=1.0, ow=3):
    if a <= .01: return
    c.d.ellipse(((x - rx) * c.k, (y - ry) * c.k, (x + rx) * c.k, (y + ry) * c.k), outline=mix(col, a), width=int(ow * c.k))

def sun(c, x, y, r, a=1.0, t=0.0, bg=BG):
    if a <= .01: return
    for k in range(3):
        c.circ(x, y, r * (1.25 + .22 * k), mix(SUNC, .16 - .045 * k, bg), a, bg=bg)
    for k in range(12):
        ang = k * 6.283 / 12 + t * .15
        c.line([(x + r * 1.08 * math.cos(ang), y + r * 1.08 * math.sin(ang)), (x + r * 1.3 * math.cos(ang), y + r * 1.3 * math.sin(ang))], SUNC, max(3, r * .06), a, bg=bg)
    c.circ(x, y, r, SUNC, a, bg=bg)
    c.circ(x - r * .2, y - r * .2, r * .55, mix((255, 230, 130), .8, SUNC), a, bg=SUNC)

def earth(c, x, y, r, tilt=23.5, a=1.0, hi=None, hi_a=0.0, bg=BG, n_label=True, axis_a=1.0):
    """Globe with land, equator and a tilted axis (top end = north). hi='N' or 'S' tints that half."""
    if a <= .01: return
    th = math.radians(tilt); ux, uy = math.sin(th), -math.cos(th)
    c.circ(x, y, r, OCEAN, a, bg=bg)
    if hi and hi_a > .01:
        top = math.degrees(math.atan2(uy, ux)); ang = top if hi == 'N' else top + 180
        chord(c, x, y, r, ang - 90, ang + 90, mix(NORTH if hi == 'N' else SOUTH, .7, OCEAN), a * hi_a, bg=OCEAN)
    for dx, dy, rr in ((-.32, -.42, .24), (.22, -.30, .2), (.12, .36, .22), (-.38, .22, .13), (.45, .05, .1)):
        px = dx * math.cos(th) - dy * math.sin(th); py = dx * math.sin(th) + dy * math.cos(th)
        c.circ(x + px * r, y + py * r, rr * r, LAND, a * .9, bg=OCEAN)
    cx_, cy_ = math.cos(th), math.sin(th)
    c.line([(x - r * cx_, y - r * cy_), (x + r * cx_, y + r * cy_)], (170, 190, 230), max(2, r * .03), a * .6, bg=OCEAN)
    if axis_a > .01:
        c.line([(x - 1.35 * r * ux, y - 1.35 * r * uy), (x + 1.35 * r * ux, y + 1.35 * r * uy)], AXIS, max(3, r * .06), a * axis_a)
        if n_label: c.text(x + 1.55 * r * ux, y + 1.55 * r * uy, 'N', max(24, r * .3), AXIS, a * axis_a, w='Bold')

def flake(c, x, y, r, col=NORTH, a=1.0, bg=BG):
    if a <= .01: return
    for k in range(3):
        ang = k * 3.1416 / 3 + .26
        c.line([(x - r * math.cos(ang), y - r * math.sin(ang)), (x + r * math.cos(ang), y + r * math.sin(ang))], col, max(3, r * .14), a, bg=bg)

def panel(c, x0, y0, x1, y1, a, col, bg=BG):
    c.rr(x0, y0, x1, y1, 28, CARD, a, outline=col, ow=4, bg=bg)

def torch(c, x, y, ang, a, bg=BG, s=1.0):
    """A torch at (x, y) pointing along angle ang (radians, 0 = right, pi/2 = down)."""
    if a <= .01: return
    dx, dy = math.cos(ang), math.sin(ang); px, py = -dy, dx
    body = [(x - dx * 150 * s + px * 26 * s, y - dy * 150 * s + py * 26 * s), (x + px * 26 * s, y + py * 26 * s),
            (x - px * 26 * s, y - py * 26 * s), (x - dx * 150 * s - px * 26 * s, y - dy * 150 * s - py * 26 * s)]
    head = [(x + px * 26 * s, y + py * 26 * s), (x + dx * 50 * s + px * 46 * s, y + dy * 50 * s + py * 46 * s),
            (x + dx * 50 * s - px * 46 * s, y + dy * 50 * s - py * 46 * s), (x - px * 26 * s, y - py * 26 * s)]
    poly(c, body, (120, 130, 175), a, bg); poly(c, head, (160, 170, 210), a, bg)

def beam(c, gx, gy, width, elev, length, a, patch_col, bg=BG):
    """Parallel band of sunlight arriving at elevation elev (deg) from the upper left; lands from gx on ground y=gy."""
    if a <= .01: return 0
    e = math.radians(elev); w = width / math.sin(e)
    dx, dy = -math.cos(e), -math.sin(e)
    poly(c, [(gx, gy), (gx + w, gy), (gx + w + dx * length, gy + dy * length), (gx + dx * length, gy + dy * length)], mix(LIGHT, .28, bg), a, bg)
    c.rr(gx, gy - 6, gx + w, gy + 10, 6, patch_col, a, bg=bg)
    return w

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: Sun, Earth at its closest, the headline. Then north in winter, south in summer."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Closest to the Sun ', INK), ('in January', DIST)], sw_out(T, 1), size=80)
    headline(c, [('...and half the planet is in ', INK), ('winter', NORTH)], sw_in(T, 1) * sw_out(T, 2), size=76)
    headline(c, [('So what makes ', INK), ('summer', LIGHT), ('?', INK)], sw_in(T, 2))
    oval(c, 450, 520, 360, 250, (60, 70, 120), .9, 3)
    sun(c, 450, 520, 110, 1, t)
    ang = .12 * math.sin(t * .6); ex, ey = 450 + 360 * math.cos(ang), 520 + 250 * math.sin(ang)
    earth(c, ex, ey, 70, 23.5, 1, axis_a=.0)
    c.line([(585, 520), (ex - 82, ey)], DIST, 5, 1)
    c.text(655, 565, 'closest', 36, DIST, 1, w='Bold')
    c.text(ex, ey + 115, 'early January', 36, INK, 1, w='Bold')
    m1 = hl(1)
    if m1 > .01:
        panel(c, 1180, 280, 1790, 520, m1, NORTH)
        flake(c, 1290, 400, 56, NORTH, m1, bg=CARD)
        c.text(1380, 365, 'NORTH', 44, NORTH, m1, 'lm', 'Bold', bg=CARD)
        c.text(1380, 430, 'winter', 56, INK, m1, 'lm', 'Bold', bg=CARD)
        m1b = fd(T(1), .6)
        panel(c, 1180, 560, 1790, 800, m1b, SOUTH)
        sun(c, 1290, 680, 42, m1b, t, bg=CARD)
        c.text(1380, 645, 'SOUTH', 44, SOUTH, m1b, 'lm', 'Bold', bg=CARD)
        c.text(1380, 710, 'summer', 56, INK, m1b, 'lm', 'Bold', bg=CARD)

def s_orbit(c, T, t):
    """Orbit seen from above: Earth in January and July with the two distances; then a near-circle comparison."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Almost a ', INK), ('circle', DIST)], sw_out(T, 1))
    headline(c, [('147 vs 152 ', DIST), ('million km', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Only about ', INK), ('3%', DIST), (' different', INK)], sw_in(T, 2))
    m01 = 1 - hl(2) * .0
    cx, cy = 900, 530
    oval(c, cx, cy, 560, 300, (70, 80, 130), 1, 4)
    sun(c, cx - 30, cy, 85, 1, t)
    # Earth travelling round
    ang = t * .25
    earth(c, cx + 560 * math.cos(ang + 3.14), cy + 300 * math.sin(ang + 3.14), 34, 23.5, .35 * (1 - hl(1)), axis_a=0)
    m1 = hl(1)
    if m1 > .01:
        earth(c, cx - 560, cy, 48, 23.5, m1, axis_a=0)
        earth(c, cx + 560, cy, 48, 23.5, m1, axis_a=0)
        c.line([(cx - 30 - 100, cy), (cx - 560 + 58, cy)], DIST, 5, m1)
        c.line([(cx - 30 + 100, cy), (cx + 560 - 58, cy)], DIST, 5, m1)
        c.text(cx - 560, cy - 95, 'early January', 38, INK, m1, w='Bold')
        c.text(cx - 560, cy + 95, '~147 million km', 38, DIST, m1, w='Bold')
        c.text(cx + 560, cy - 95, 'early July', 38, INK, m1, w='Bold')
        c.text(cx + 560, cy + 95, '~152 million km', 38, DIST, m1, w='Bold')
    m2 = hl(2)
    if m2 > .01:
        c.rr(1260, 700, 1820, 860, 30, CARD, m2, outline=DIST, ow=4)
        c.text(1540, 750, 'about 3% apart', 46, DIST, m2, w='Bold', bg=CARD)
        c.text(1540, 810, 'like a very slightly oval plate', 32, INK, m2, w='Medium', bg=CARD)
    c.text(400, 860, 'not to scale', 28, DIM, 1, w='Regular')

def s_clue(c, T, t):
    """Same December day: London in winter, Sydney in summer. Then distance crossed out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Same day. ', INK), ('Opposite', LIGHT), (' seasons', INK)], sw_out(T, 1))
    headline(c, [('Distance', DIST), (" can't explain that", INK)], sw_in(T, 1))
    earth(c, 960, 520, 230, 0, 1, hi='N', hi_a=.0, axis_a=0)
    # London (north) and Sydney (south) pins
    for (x, y, name, col, season) in ((900, 370, 'London', NORTH, 'winter'), (1060, 680, 'Sydney', SOUTH, 'summer')):
        c.circ(x, y, 14, col, 1, bg=OCEAN)
    m = hl(0)
    panel(c, 170, 300, 690, 520, m, NORTH)
    c.text(430, 350, 'December in London', 38, NORTH, m, w='Bold', bg=CARD)
    flake(c, 330, 440, 44, NORTH, m, bg=CARD); c.text(470, 440, 'winter', 54, INK, m, w='Bold', bg=CARD)
    c.line([(690, 410), (886, 370)], NORTH, 4, m)
    m0b = fd(T(0), 1.2) if T(0) > -.1 else 0
    panel(c, 1230, 560, 1750, 780, m0b, SOUTH)
    c.text(1490, 610, 'December in Sydney', 38, SOUTH, m0b, w='Bold', bg=CARD)
    sun(c, 1320, 700, 34, m0b, t, bg=CARD); c.text(1520, 700, 'summer', 54, INK, m0b, w='Bold', bg=CARD)
    c.line([(1230, 670), (1074, 680)], SOUTH, 4, m0b)
    m1 = hl(1)
    if m1 > .01:
        c.rr(1160, 290, 1740, 470, 30, CARD, m1, outline=DIST, ow=4)
        c.text(1450, 345, 'If distance made seasons:', 32, DIM, m1, w='Medium', bg=CARD)
        c.text(1450, 410, 'summer everywhere at once', 34, INK, m1, w='Bold', bg=CARD)
        u = fd(T(1), 1.2)
        c.cross(1820, 380, 100, PK, u)

def s_tilt(c, T, t):
    """A big tilted Earth with the 23.5 degree angle; then four Earths round the Sun with parallel axes; then each half leans in."""
    hl = lambda i: hl_(T, i)
    headline(c, [('The real cause: a ', INK), ('lean', AXIS)], sw_out(T, 1))
    headline(c, [('Always points the ', INK), ('same way', AXIS)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('North', NORTH), (' and ', INK), ('south', SOUTH), (' take turns', INK)], sw_in(T, 2))
    m0 = 1 - hl(1)
    if m0 > .01:
        x, y = 960, 570
        tilt = 23.5 * fd(T(0), .3, 1.2) if T(0) > -.1 else 0
        earth(c, x, y, 190, tilt, m0)
        c.line([(x, y - 290), (x, y - 190)], DIM, 3, m0)
        c.line([(x, y + 190), (x, y + 270)], DIM, 3, m0)
        c.text(x + 250, y - 240, '23.5°', 58, AXIS, m0 * fd(T(0), 1.2), w='Bold')
        c.text(x - 140, y - 270, 'straight up', 30, DIM, m0 * fd(T(0), 1.2), 'rm', w='Regular')
    m1 = hl(1)
    if m1 > .01:
        cx, cy = 960, 560
        oval(c, cx, cy, 640, 230, (70, 80, 130), m1, 3)
        sun(c, cx, cy, 80, m1, t)
        for k, ang in enumerate((3.1416, 4.712, 0.0, 1.571)):
            u = fd(T(1), .3 + .35 * k)
            hi = None; ha = 0
            if k == 0: hi, ha = 'N', hl(2)
            if k == 2: hi, ha = 'S', hl(2)
            earth(c, cx + 640 * math.cos(ang), cy + 230 * math.sin(ang), 64, 23.5, m1 * u, hi=hi, hi_a=ha)
        m2 = hl(2)
        if m2 > .01:
            c.text(cx - 640, cy + 140, 'north leans in', 38, NORTH, m2, w='Bold')
            c.text(cx + 640, cy + 140, 'south leans in', 38, SOUTH, m2, w='Bold')
        c.text(400, 860, 'not to scale', 28, DIM, m1, w='Regular')

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a violet pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Tilt a torch: ', INK), ('brighter', LIGHT), (' or ', INK), ('spread out', DIST), ('?', INK)], 1, bg=QUIZ, size=70)
    for k, txt in enumerate(('A   Brighter spot', 'B   More spread out')):
        u = fd(t, .8 + .3 * k)
        c.rr(180, 360 + k * 200, 980, 500 + k * 200, 26, (78, 52, 118), u, outline=(150, 120, 200), ow=3, bg=QUIZ)
        c.text(230, 430 + k * 200, txt, 56, INK, u, 'lm', 'Bold', bg=(78, 52, 118))
    # a torch over a table, slowly tilting
    tilt = .5 + .5 * math.sin(t * .9)
    ang = 1.571 - .75 * tilt
    tx, ty = 1450 - 160 * math.cos(ang), 690 - 300 * math.sin(ang)
    c.rr(1150, 700, 1780, 730, 10, (110, 90, 150), fd(t, .5), bg=QUIZ)
    sw = 90 / max(.35, math.sin(ang))
    c.rr(1450 - sw / 2 + 40 * (1 - math.sin(ang)), 692, 1450 + sw / 2 + 40 * (1 - math.sin(ang)), 706, 7, mix(LIGHT, .5 + .5 * math.sin(ang), QUIZ), fd(t, .5), bg=QUIZ)
    torch(c, tx, ty, ang, fd(t, .5), bg=QUIZ, s=.9)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1640, 330, 80, LIGHT, u, bg=QUIZ); c.text(1640, 330, str(k) if k else '?', 76, DARK, u, w='Bold', bg=LIGHT)

def s_angle(c, T, t):
    """Summer: a high Sun lands its light on a small patch. Winter: the same band lands low and covers over twice the ground."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's ", INK), ('B: it spreads out', DIST)], sw_out(T, 1))
    headline(c, [('Summer: ', INK), ('high Sun', LIGHT), (', light straight on', INK)], sw_in(T, 1) * sw_out(T, 2), size=72)
    headline(c, [('Winter: same light, ', INK), ('more ground', DIST)], sw_in(T, 2), size=76)
    gy = 760
    m0 = 1 - hl(1)
    if m0 > .01:   # the torch answer
        c.rr(560, gy, 1360, gy + 30, 10, (110, 90, 150), m0)
        sw = 120 + 260 * fd(T(0), .2, 1.2) if T(0) > -.1 else 120
        c.rr(960 - 60, gy - 8, 960 - 60 + sw, gy + 8, 7, mix(LIGHT, 1 - .5 * (sw - 120) / 260), m0)
        ang = 1.571 - .9 * fd(T(0), .2, 1.2) if T(0) > -.1 else 1.571
        torch(c, 960 - 60 + 60 - 260 * math.cos(ang), gy - 360 * math.sin(ang) - 30, ang, m0, s=1.0)
    m1 = hl(1)
    if m1 > .01:
        c.rr(130, gy, 900, gy + 26, 8, GROUND, m1)
        sun(c, 470, 300, 60, m1, t)
        w = beam(c, 450, gy, 130, 82, 400, m1, LIGHT)
        c.text(515, gy + 70, 'small, strong patch', 34, LIGHT, m1, w='Bold')
        c.text(250, 330, 'SUMMER', 44, LIGHT, m1, w='Bold')
    m2 = hl(2)
    if m2 > .01:
        c.rr(1000, gy, 1800, gy + 26, 8, GROUND, m2)
        e = 25; gx = 1430
        w = beam(c, gx, gy, 130, e, 400, m2, mix(LIGHT, .45))
        er = math.radians(e); L = 470
        sun(c, gx + w / 2 - L * math.cos(er), gy - L * math.sin(er), 46, m2, t)
        c.text(1330 + w / 2, gy + 70, 'same light, over 2x the ground', 34, DIST, m2, w='Bold')
        c.text(1640, 330, 'WINTER', 44, NORTH, m2, w='Bold')
        c.text(1640, 380, 'low Sun', 32, INK, m2, w='Medium')

def s_days(c, T, t):
    """Two 24-hour bars: about 15 hours of sun in June, 9 or 10 in December (much of the US). Then 'stronger x longer'."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Second: ', INK), ('longer days', LIGHT)], sw_out(T, 1))
    headline(c, [('June ', LIGHT), ('~15 h', INK), ('   December ', NORTH), ('9-10 h', INK)], sw_in(T, 1) * sw_out(T, 2), size=74)
    headline(c, [('Stronger sun, ', LIGHT), ('more hours', LIGHT)], sw_in(T, 2))
    x0, x1 = 420, 1620; hw = (x1 - x0) / 24
    m1 = hl(1) if T(1) > -.1 else .0
    for row, (lab, h, col) in enumerate((('June', 15.0, LIGHT), ('December', 9.5, NORTH))):
        y = 400 + row * 190
        a = .35 + .65 * m1
        c.text(x0 - 30, y, lab, 44, col, a, 'rm', 'Bold')
        c.rr(x0, y - 40, x1, y + 40, 20, (26, 30, 60), 1)
        p = fd(T(1), .2 + .5 * row, 1.2) if T(1) > -.1 else (.35 if row == 0 else .35)
        s0 = 12 - h / 2; s1 = 12 + h / 2
        ww = (s1 - s0) * hw * max(.08, p)
        c.rr(x0 + 12 * hw - ww / 2, y - 40, x0 + 12 * hw + ww / 2, y + 40, 20, col, a)
        if m1 > .01: c.text(x1 + 30, y, f'~{h:g} h' if row == 0 else '9-10 h', 44, col, m1, 'lm', 'Bold')
    for k, lab in enumerate(('midnight', 'noon', 'midnight')):
        c.text(x0 + k * 12 * hw, 700, lab, 30, DIM, 1, w='Regular')
    c.text(960, 760, 'sunshine hours in much of the United States', 30, DIM, m1, w='Regular')
    m2 = hl(2)
    if m2 > .01:
        c.rr(440, 790, 1480, 870, 30, CARD, m2, outline=LIGHT, ow=4)
        c.text(960, 830, "stronger sunlight x more hours = summer", 36, LIGHT, m2, w='Bold', bg=CARD)

def s_small(c, T, t):
    """Distance does a little: January sunlight about 7% stronger. It lands in the southern summer, softened by ocean."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Does distance do ', INK), ('anything', DIST), ('?', INK)], sw_out(T, 1))
    headline(c, [('January sunlight: ', INK), ('~7% stronger', LIGHT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Softened by the ', INK), ('ocean', NORTH)], sw_in(T, 2))
    m1 = hl(1)
    base = 330
    for k, (lab, v, col) in enumerate((('July', 100, mix(LIGHT, .55)), ('January', 107, LIGHT))):
        y = 400 + k * 150
        c.text(360, y, lab, 44, col if k else INK, .4 + .6 * m1, 'rm', 'Bold')
        g = fd(T(1), .2 + .4 * k, 1.0) if T(1) > -.1 else 0
        c.rr(400, y - 40, 400 + 6 * v * max(.02, g), y + 40, 20, col, .4 + .6 * m1)
    if m1 > .01:
        c.text(400 + 6 * 107 + 30, 550, '+ ~7%', 50, LIGHT, m1 * fd(T(1), 1.4), 'lm', 'Bold')
        c.text(720, 680, 'sunlight reaching Earth, averaged over the globe', 30, DIM, m1, w='Regular')
    m2 = hl(2)
    x, y = 1560, 480
    earth(c, x, y, 165, 23.5, .35 + .65 * m2, hi='S', hi_a=m2, n_label=False, axis_a=0)
    if m2 > .01:
        c.text(x, 700, 'southern summer', 36, SOUTH, m2, w='Bold')
        for k in range(3):
            yy = 750 + k * 28
            pts = [(1340 + j * 11, yy + 9 * math.sin(j * .5 + t * 2 + k)) for j in range(41)]
            c.line(pts, NORTH, 5, m2 * (1 - .25 * k))
        c.text(x, 860, 'the south is mostly ocean', 34, NORTH, m2, w='Bold')

def s_recap(c, T, t):
    """Recap as three columns, each with its own small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', LIGHT)], 1)
    cols = ((1, 'Closest in January', 'so distance', "isn't summer", DIST),
            (2, 'Earth is tilted', 'each half takes', 'turns leaning in', AXIS),
            (3, 'Lean in', 'higher Sun,', 'longer days', LIGHT))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m)
        c.rr(x - 260, 280 + dy, x + 260, 800 + dy, 30, CARD, .35 + .65 * m, outline=col, ow=4)
        if ln == 1:
            sun(c, x - 110, 420 + dy, 48, .35 + .65 * m, t, bg=CARD)
            earth(c, x + 100, 420 + dy, 40, 23.5, .35 + .65 * m, bg=CARD, axis_a=0)
            c.line([(x - 50, 420 + dy), (x + 52, 420 + dy)], DIST, 4, m, bg=CARD)
        elif ln == 2:
            earth(c, x, 430 + dy, 80, 23.5, .35 + .65 * m, bg=CARD)
        else:
            sun(c, x, 410 + dy, 56, .35 + .65 * m, t, bg=CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 42, col, .35 + .65 * m, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big tilted Earth with a sun in the upper right, kept out of the bottom-right corner."""
    sun(c, 1780, 190, 90, 1, 0)
    earth(c, 1450, 400, 220, 23.5, 1, hi='S', hi_a=.0, n_label=False)
    c.text(1640, 640, '23.5°', 70, AXIS, 1, w='Bold', stroke=4)

SCENES = [
 ('THE PUZZLE', ["In early January, Earth is the closest it gets to the Sun all year.",
                 "And yet, half the planet is in the middle of winter.",
                 "So if being closer doesn't bring summer, what does?"], s_hook),
 ('THE DISTANCE', ["Earth's path around the Sun is almost a circle, just slightly stretched.",
                   "In early January we're about a hundred and forty-seven million kilometres away. In early July, about a hundred and fifty-two million.",
                   "That's only about three percent different. Like a round plate that's very slightly oval."], s_orbit),
 ('THE CLUE', ["Here's a big clue. In December, it's winter in London, and summer in Sydney.",
               "If distance made the seasons, the whole planet would have summer at the same time. It doesn't."], s_clue),
 ('THE TILT', ["The real cause is a lean. Earth spins on an axis that's tilted about twenty-three and a half degrees.",
               "And that axis keeps pointing the same way in space, all year, as Earth goes around.",
               "So for part of the year, the north leans toward the Sun. Half a year later, the south does."], s_tilt),
 ('QUICK QUESTION', ["Quick question. Shine a torch straight down at a table, then tilt it. Does the spot get brighter, or more spread out?"], s_quiz),
 ('THE ANGLE', ["It spreads out.",
                "Sunlight works the same way. When your half of Earth leans toward the Sun, the Sun climbs high, and its light hits the ground almost straight on.",
                "In winter, the Sun stays low, and the same sunlight is spread over more ground. Away from the tropics, it can cover more than twice the area."], s_angle),
 ('LONG DAYS', ["The lean does a second thing. It changes how long the Sun is up.",
                "In much of the United States, a June day can have about fifteen hours of sunshine. A December day, only nine or ten.",
                "Stronger sunlight, for more hours. That's summer."], s_days),
 ('THE DISTANCE, AGAIN', ["So does the distance do anything at all?",
                          "A little. Sunlight reaching Earth in January is about seven percent stronger than in July.",
                          "That lands in the southern summer. But the south is mostly ocean, and water soaks up heat, which softens the effect."], s_small),
 ('RECAP', ["Three things to keep.",
            "One: Earth is closest to the Sun in early January, so distance isn't what makes summer.",
            "Two: Earth's axis is tilted, so each half takes turns leaning toward the Sun.",
            "Three: leaning in means a higher Sun and longer days. That's summer.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Closest to the Sun ', INK), ('in January', DIST)], sw_out(T, 1), size=80)
    headline(c, [("It's not distance. ", INK), ("It's the tilt", AXIS)], sw_in(T, 1), size=80)
    oval(c, 450, 520, 360, 250, (60, 70, 120), .9, 3)
    sun(c, 450, 520, 110, 1, t)
    earth(c, 810, 520, 70, 23.5 * hl(1), 1, axis_a=hl(1))
    c.line([(585, 520), (728, 520)], DIST, 5, 1 - hl(1) * .6)
    c.text(655, 565, 'closest', 36, DIST, 1 - hl(1) * .6, w='Bold')
    panel(c, 1180, 400, 1790, 640, 1, NORTH)
    flake(c, 1290, 520, 56, NORTH, 1, bg=CARD)
    c.text(1380, 485, 'NORTH', 44, NORTH, 1, 'lm', 'Bold', bg=CARD)
    c.text(1380, 550, 'winter', 56, INK, 1, 'lm', 'Bold', bg=CARD)

def short_tilt(c, T, t):
    s_tilt(c, lambda i: T(0) if i == 0 else (T(1) if i == 1 else (T(1) - 1.0 if i == 2 else -99)), t)

def short_angle(c, T, t):
    s_angle(c, lambda i: T(0) + 4 if i <= 1 else (T(1) if i == 2 else -99), t)

def short_days(c, T, t):
    s_days(c, lambda i: T(0) + 3 if i <= 1 else (T(1) if i == 2 else -99), t)

SHORT_SCENES = [
 ('THE PUZZLE', ["In January, Earth is closest to the Sun. So why is it winter in the north?",
                 "Because seasons aren't about distance. They're about Earth's tilt."], short_hook),
 ('THE TILT', ["Earth's axis leans about twenty-three and a half degrees, and keeps pointing the same way all year.",
               "So the north and the south take turns leaning toward the Sun."], short_tilt),
 ('THE ANGLE', ["Lean toward the Sun, and it climbs high, hitting the ground straight on.",
                "Lean away, and the same light spreads thin over more ground, like a tilted torch."], short_angle),
 ('LONG DAYS', ["Leaning in also brings longer days.",
                "Stronger sunlight, for more hours. That's summer."], short_days),
 ('SO', ["So in January, the north is leaning away. That's its winter, even at our closest.",
         "Not the distance. The tilt."], card('Closest to the Sun?', 'Not distance. The tilt.')),
]
SHORT_HITS = [(4, 1, 0.0)]
