"""Episode: why veins look blue when blood is always red.
Sources: The Conversation, 'I've always wondered: why do our veins look blue when our blood is red?' (red light ~700 nm,
blue ~475 nm; red light travels well through skin, reaching up to 5-10 mm, and is absorbed by haemoglobin, giving dark
lines where veins are; blue light only gets a fraction of a millimetre in and is mostly deflected back; over a vein there
is relatively less red and relatively more blue than the surrounding skin; depends on vein depth and thickness; narrow
surface vessels such as the capillary bed do not look blue; more prominent on very pale skin).
Mental Floss, 'If Blood Is Red, Why Do Veins Look Blue?' (blood is always red: oxygen-rich bright red, oxygen-poor dark
red or maroon; blood drawn into a vacuum tube is still red; shallow vessels look red, deeper ones blue; octopuses, squid,
crabs and lobsters have blue blood).
Kienle et al. 1996, 'Why do veins appear blue? A new look at an old question', Applied Optics 35(7) 1151-1160 (colour of
vessels set by skin scattering and absorption, blood oxygenation, vessel diameter and depth, and visual perception);
ScienceBlogs summary of that paper (a vein at about 0.5 mm still reflects more red than blue but looks blue next to skin:
relative colour perception). Akiyoshi Kitaoka, Ritsumeikan University, vein colour illusion page ('Veins appear to be
bluish, though the pixels are not').
The bar heights in the answer scene are illustrative and labelled so on screen."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why Veins Look Blue'
VOICE, SPEED = 'am_michael', 0.88
SHORT_HOOK = 'If blood is red, why are veins blue?'         # 35 chars
HITS = [(0, 1, 0.0), (4, 1, 0.0), (6, 0, 0.0)]              # "It's red", "soaks up the red", "No."
THUMB = ['YOUR BLOOD', 'IS NEVER', 'BLUE']
THUMB_COLS = [INK, INK, (90, 150, 255)]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.6, (5, 0): 3.4, (6, 0): 0.4}
SHORT_PAUSES = {(0, 0): 0.2, (2, 0): 0.2}
QZ = 5.4                                                     # length of the quiz line (set from tl.json after audio)

# Colour code: RED blood and red light; BLU blue light; skin tones warm; the comparison (brain) yellow.
RED = (235, 60, 70); DRED = (125, 22, 36); DREDL = (190, 50, 70); BLU = (90, 150, 255)
SKIN = (224, 168, 136); SKIN2 = (205, 140, 118); SKIN3 = (178, 112, 100); FAT = (232, 206, 150)
VEINC = (150, 146, 158)                                      # the muted grey a vein really shows
QUIZ = (24, 52, 58); DARK = (8, 10, 22)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=74):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=74, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def path(c, pts, col, w, a, p, head=18):
    """Draw the first fraction p of a polyline, with an arrowhead at its tip."""
    if a <= .01 or p <= .01: return
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(segs) * clamp(p)
    out = [pts[0]]
    for i, s in enumerate(segs):
        if L <= s:
            q = L / s if s else 0; out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * q, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * q)); break
        out.append(pts[i + 1]); L -= s
    c.line(out, col, w, a)
    if len(out) >= 2 and math.dist(out[-2], out[-1]) > 2:
        c.arrow(out[-2][0], out[-2][1], out[-1][0], out[-1][1], col, w, a, head)

# ---------- shapes ----------
def drop(c, x, y, s, col, a=1.0, bg=BG):
    """A drop of blood, centre of its round part at (x, y), radius s."""
    if a <= .01: return
    c.circ(x, y, s, col, a, bg=bg)
    poly(c, [(x - s * .93, y - s * .35), (x, y - s * 2.1), (x + s * .93, y - s * .35)], col, a, bg)
    c.circ(x - s * .35, y - s * .3, s * .18, (255, 255, 255), a * .5, bg=col)

def arm(c, x0, y, w, a=1.0, vein_col=VEINC, vein_a=1.0, bg=BG):
    """A forearm lying sideways from x0 to x0 + w (inner side up), hand on the right, with the veins drawn."""
    if a <= .01: return
    h = 220
    c.rr(x0, y - h / 2, x0 + w, y + h / 2, h / 2, SKIN, a, bg=bg)
    hx = x0 + w - 30
    c.rr(hx - 40, y - h * .62, hx + 230, y + h * .62, 110, SKIN, a, bg=bg)          # palm
    for k in range(4):                                                              # fingers
        fy = y - h * .5 + k * h * .33
        c.rr(hx + 180, fy - 26, hx + 380 - abs(k - 1.5) * 40, fy + 26, 26, SKIN, a, bg=bg)
    c.rr(hx + 40, y - h * .95, hx + 200, y - h * .62, 30, SKIN, a, bg=bg)            # thumb
    for k in range(2):                                                              # wrist creases
        c.line([(hx - 60 + k * 22, y - h * .32), (hx - 50 + k * 22, y + h * .32)], SKIN2, 4, a, SKIN)
    va = a * vein_a
    for k, (yy, amp, ph) in enumerate(((-.18, .05, 0), (.06, .06, 1.7), (.26, .04, 3.1))):
        pts = [(x0 + 60 + i * (w - 140) / 30, y + h * (yy + amp * math.sin(i * .5 + ph))) for i in range(31)]
        c.line(pts, vein_col, 11 - k * 2, va, SKIN)
    c.line([(x0 + w * .45, y + h * .06), (x0 + w * .62, y - h * .16), (x0 + w * .85, y - h * .2)], vein_col, 7, va, SKIN)

def skin_section(c, x0, y0, x1, y1, a=1.0, bg=BG, labels=True):
    """A slice through skin: surface at y0; top layer, deeper layer, fat."""
    if a <= .01: return
    h = y1 - y0
    c.rr(x0, y0, x1, y1, 14, SKIN3, a, bg=bg)
    c.rr(x0, y0, x1, y0 + h * .55, 14, SKIN2, a, bg=SKIN3)
    c.rr(x0, y0, x1, y0 + h * .12, 10, SKIN, a, bg=SKIN2)
    c.rr(x0, y1 - h * .18, x1, y1, 14, FAT, a * .8, bg=SKIN3)
    c.line([(x0, y0), (x1, y0)], (250, 220, 200), 5, a)
    if labels: c.text(x0 + 16, y0 - 26, 'skin surface', 26, DIM, a, 'lm', 'Medium')

def scatter_path(x, y0, depth, seed, back=True, n=5):
    """A light ray: comes in from above, zig-zags down to 'depth' px, and (if back) comes back out."""
    rng = random.Random(seed)
    pts = [(x - 70, y0 - 110), (x, y0)]
    for i in range(1, n + 1):
        pts.append((x + rng.uniform(-38, 38), y0 + depth * i / n))
    if back:
        bx = pts[-1][0]
        for i in range(n - 1, -1, -1):
            pts.append((bx + 40 + rng.uniform(-30, 30) + (n - i) * 12, y0 + depth * i / n))
        pts.append((pts[-1][0] + 70, y0 - 110))
    return pts

def eye(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, 56, INK, a, bg=bg); c.circ(x - 10, y, 28, CY, a, bg=INK); c.circ(x - 10, y, 13, DARK, a, bg=CY)
    c.line([(x - 70, y - 30), (x - 30, y - 66), (x + 30, y - 66), (x + 70, y - 30)], INK, 5, a, bg)

def octopus(c, x, y, a=1.0, t=0.0):
    if a <= .01: return
    for k in range(6):
        bx = x - 60 + k * 24
        c.line([(bx + 14 * math.sin(t * 2 + k + i * .7), y + 20 + i * 14) for i in range(8)], BLU, 10, a)
    c.circ(x, y - 30, 72, BLU, a)
    c.circ(x - 24, y - 30, 11, DARK, a, bg=BLU); c.circ(x + 24, y - 30, 11, DARK, a, bg=BLU)

def crab(c, x, y, a=1.0, t=0.0):
    if a <= .01: return
    for s in (-1, 1):
        for k in range(3):
            c.line([(x + s * 40, y + 10 + k * 14), (x + s * (100 + k * 6), y + 30 + k * 22)], BLU, 8, a)
        cx = x + s * 120; cy = y - 70 + 6 * math.sin(t * 3)
        c.line([(x + s * 50, y - 10), (cx, cy + 30)], BLU, 10, a)
        c.circ(cx, cy, 30, BLU, a)
    c.rr(x - 80, y - 36, x + 80, y + 40, 40, BLU, a)
    c.circ(x - 22, y - 48, 9, INK, a); c.circ(x + 22, y - 48, 9, INK, a)

def tube(c, x, y, h, level, a=1.0, col=DRED):
    """A blood-test tube with a cap; level 0..1."""
    if a <= .01: return
    c.rr(x - 50, y - h / 2, x + 50, y + h / 2, 48, CARD, a, outline=INK, ow=5)
    if level > .01:
        top = y + h / 2 - 8 - (h - 70) * clamp(level)
        c.rr(x - 42, top, x + 42, y + h / 2 - 8, 40, col, a, bg=CARD)
    c.rr(x - 62, y - h / 2 - 50, x + 62, y - h / 2 + 10, 14, (120, 70, 200), a)

def meter(c, x, y, w, frac, col, label, a, bg=BG):
    """Horizontal bar 'how much comes back'."""
    if a <= .01: return
    c.rr(x, y - 22, x + w, y + 22, 22, CARD, a, outline=DIM, ow=2, bg=bg)
    if frac > .02: c.rr(x, y - 22, x + w * clamp(frac), y + 22, 22, col, a, bg=CARD)
    c.text(x + w / 2, y + 52, label, 26, INK, a, w='Medium', bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """An arm with greyish-blue veins; a magnifier shows the blood inside flowing red; then 'why blue?'"""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Look at the inside of your ', INK), ('wrist', SKIN)],
                 [('The blood inside: ', INK), ('red', RED)],
                 [('So why do veins look ', INK), ('blue', BLU), ('?', INK)]])
    m1, m2 = hl(1), hl(2)
    ax = 230 - 120 * m1
    vein_col = VEINC if m2 < .01 else tuple(int(VEINC[i] + (BLU[i] - VEINC[i]) * m2 * .7) for i in range(3))
    arm(c, ax, 560, 980, fd(T(0), 0, .5), vein_col=vein_col)
    if m1 > .01:
        cx, cy, r = 1460, 520, 190
        c.line([(cx - r * .72, cy + r * .72), (cx - r * 1.15, cy + r * 1.15)], (180, 186, 210), 24, m1)
        c.circ(cx, cy, r, CARD, m1, outline=INK, ow=8)
        c.rr(cx - r + 26, cy - 62, cx + r - 26, cy + 62, 60, DRED, m1, bg=CARD)
        for k in range(9):                                      # blood cells flowing
            ph = (t * .25 + k / 9) % 1
            x = cx - r + 40 + ph * (2 * r - 80); y = cy + 30 * math.sin(k * 2.3)
            c.circ(x, y, 20, RED, m1 * math.sin(math.pi * ph), bg=DRED)
        c.text(cx, cy + r + 46, 'inside a vein: red blood', 30, RED, m1 * fd(T(1), .6), w='Bold')
    if m2 > .01:
        c.text(960, 820, '?', 120, BLU, m2 * (.7 + .3 * math.sin(t * 4)), w='Bold')

def s_red(c, T, t):
    """Bright and dark red drops; a test tube filling dark red; octopus and crab really are blue-blooded."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Oxygen-rich: ', INK), ('bright red', RED)],
                 [('After delivering oxygen: ', INK), ('dark red', DREDL)],
                 [('In a blood test tube: ', INK), ('dark red', DREDL)],
                 [('Truly blue blood? ', INK), ('Octopuses, crabs', BLU)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = 1 - m2
    if a0 > .01:
        drop(c, 720, 600, 110, RED, a0 * fd(T(0), 0, .5))
        c.text(720, 800, 'from the lungs', 30, INK, a0 * fd(T(0), .5), w='Medium')
        drop(c, 1200, 600, 110, DRED, a0 * m1)
        c.text(1200, 800, 'back to the heart', 30, INK, a0 * m1, w='Medium')
        if m1 > .01: c.arrow(860, 560, 1050, 560, DIM, 6, a0 * m1, 22)
    if m2 > .01:
        tx = 960 - 520 * m3
        tube(c, tx, 560, 440, fd(T(2), .3, 2.2) if T(2) > -.1 else 0, m2)
        tag(c, tx, 840, 'never blue', RED, m2 * fd(T(2), 2.0))
    if m3 > .01:
        octopus(c, 1060, 540, m3, t); crab(c, 1480, 580, m3 * fd(T(3), .5), t)
        tag(c, 1270, 800, 'blue blood: yes. Us: no.', BLU, m3 * fd(T(3), 1.4))

def s_mix(c, T, t):
    """Sun -> arm -> eye. Then the white beam splits into colours, which dive into the skin to different depths."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('You see light that ', INK), ('bounces', YE), (' off things', INK)],
                 [('White light = ', INK), ('every colour', YE)],
                 [('Each colour: a ', INK), ('different depth', YE)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    c.circ(300, 370, 70, YE, a0)
    for k in range(10):
        q = k * math.pi / 5 + t * .2
        c.line([(300 + 88 * math.cos(q), 370 + 88 * math.sin(q)), (300 + 112 * math.cos(q), 370 + 112 * math.sin(q))], YE, 6, a0)
    if m1 < .01:
        arm(c, 620, 700, 560, a0)
        path(c, [(380, 430), (900, 650)], INK, 6, a0, fd(T(0), .4, 1.0))
        path(c, [(900, 650), (1560, 400)], INK, 6, a0, fd(T(0), 1.3, 1.0))
        eye(c, 1640, 380, a0 * fd(T(0), 1.0))
        return
    cols = [RED, (255, 140, 60), YE, GR, BLU, PU]
    names = ['red', '', '', '', 'blue', '']
    c.line([(380, 430), (760, 520)], INK, 14, m1)
    sx0, sy0, sx1, sy1 = 900, 600, 1700, 870
    if m2 > .01: skin_section(c, sx0, sy0, sx1, sy1, m2, labels=False)
    depths = [250, 190, 130, 80, 22, 14]
    for k, col in enumerate(cols):
        ex = 960 + k * 120
        if m2 < .01:
            c.line([(760, 520), (1500, 380 + k * 40)], col, 12, m1 * fd(T(1), .3 + k * .1))
            if names[k]: c.text(1560, 380 + k * 40, names[k], 30, col, m1, 'lm', 'Bold')
        else:
            c.line([(760, 520), (ex, sy0)], col, 10, m2)
            c.line([(ex, sy0), (ex, sy0 + depths[k] * fd(T(2), .4 + k * .1, .8))], col, 14, m2, SKIN2)
    if m2 > .01:
        c.text(sx0 - 24, sy0 + 130, 'skin', 30, DIM, m2, 'rm', 'Medium')

def s_depth(c, T, t):
    """Skin slice: red rays wander deep (5-10 mm) and some return; blue rays turn back near the surface."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Red light goes ', INK), ('deep', RED), (': 5 to 10 mm', INK)],
                 [('Blue light: ', INK), ('bounces back', BLU), (' near the top', INK)]])
    m1 = hl(1)
    x0, y0, x1, y1 = 300, 360, 1500, 860
    a0 = fd(T(0), 0, .5)
    skin_section(c, x0, y0, x1, y1, a0)
    for k in range(3):
        pts = scatter_path(470 + k * 170, y0, 380 - k * 50, 11 + k, back=(k != 1), n=6)
        path(c, pts, RED, 8, a0, fd(T(0), .5 + k * .5, 2.6), head=20)
    if m1 > .01:
        for k in range(3):
            pts = [(1020 + k * 140, y0 - 110), (1090 + k * 140, y0), (1100 + k * 140, y0 + 22), (1130 + k * 140, y0 + 8), (1200 + k * 140, y0 - 110)]
            path(c, pts, BLU, 8, m1, fd(T(1), .3 + k * .4, 1.4), head=20)
    # ruler
    c.line([(1560, y0), (1560, y0 + 380)], DIM, 4, a0)
    for yy, ty, lab in ((y0, y0 - 22, 'surface'), (y0 + 30, y0 + 40, 'a fraction of a mm'), (y0 + 380, y0 + 380, '5 to 10 mm')):
        c.line([(1548, yy), (1572, yy)], DIM, 4, a0)
        c.text(1590, ty, lab, 26, BLU if 'fraction' in lab else (RED if 'mm' in lab else DIM), a0 * (m1 if 'fraction' in lab else 1), 'lm', 'Medium')
    pa = a0 * fd(T(0), 4.0)
    c.rr(1590, y0 + 430, 1830, y0 + 462, 6, YE, pa); poly(c, [(1830, y0 + 430), (1870, y0 + 446), (1830, y0 + 462)], SKIN, pa)
    c.text(1710, y0 + 500, 'about a pencil width', 24, INK, pa, w='Medium')
    c.text(900, 900 - 12, 'Not to scale', 24, DIM, a0, w='Regular')

def s_vein(c, T, t):
    """Two slices side by side: plain skin vs skin over a vein. Red returns from plain skin; over the vein it is
    soaked up. Blue bounces in both. Meters: red coming back."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Now add a ', INK), ('vein', DREDL)],
                 [('Blood ', INK), ('soaks up', RED), (' the red light', INK)],
                 [('Blue still ', INK), ('bounces back', BLU)],
                 [('Over a vein: ', INK), ('less red', RED), (' comes back', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    for side, x0 in ((0, 220), (1, 1000)):
        x1 = x0 + 700; y0, y1 = 360, 700
        skin_section(c, x0, y0, x1, y1, a0, labels=False)
        c.text((x0 + x1) / 2, y1 + 36, 'plain skin' if side == 0 else 'over a vein', 32, INK if side == 0 else DREDL, a0, w='Bold')
        if side == 1:
            vx, vy = x0 + 300, y0 + 190
            c.circ(vx, vy, 82, DRED, a0, outline=(90, 10, 20), ow=6, bg=SKIN3)
            c.text(vx + 150, vy + 70, 'vein', 28, INK, a0, w='Bold', bg=SKIN3)
        if m1 > .01:
            if side == 0:
                pts = [(x0 + 210, y0 - 110), (x0 + 270, y0), (x0 + 300, y0 + 230), (x0 + 340, y0 + 260), (x0 + 380, y0), (x0 + 440, y0 - 110)]
                path(c, pts, RED, 9, m1, fd(T(1), .2, 2.0), head=20)
            else:
                pts = [(x0 + 210, y0 - 110), (x0 + 270, y0), (x0 + 290, y0 + 120)]
                path(c, pts, RED, 9, m1, fd(T(1), .2, 1.0), head=20)
                g = fd(T(1), 1.2, .4) * (1 - fd(T(1), 2.2, .8))
                c.circ(vx, vy, 82 + 30 * g, None, m1 * g, outline=RED, ow=8, bg=SKIN3)
        if m2 > .01:
            bx = x0 + 500
            pts = [(bx - 60, y0 - 110), (bx, y0), (bx + 12, y0 + 20), (bx + 40, y0 + 4), (bx + 100, y0 - 110)]
            path(c, pts, BLU, 9, m2, fd(T(2), .2, 1.2), head=20)
        if m3 > .01:
            meter(c, x0 + 100, 812, 500, 1.0 if side == 0 else .55, RED, 'red light coming back', m3 * fd(T(3), .3 + side * .4))

def s_quiz(c, T, t):
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Is the light from a vein ', INK), ('really blue', BLU), ('?', INK)], 1, size=70, bg=QUIZ)
    for k, (lab, col) in enumerate((('YES', BLU), ('NO', RED))):
        x = 700 + k * 520
        c.rr(x - 200, 420, x + 200, 680, 40, CARD, fd(t, .4 + k * .4), outline=col, ow=6, bg=QUIZ)
        c.text(x, 550, lab, 110, col, fd(t, .4 + k * .4), w='Bold', bg=CARD)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def bars(c, x, y, r, b, a, title, bg=BG):
    """Red and blue bars for one patch (illustrative)."""
    if a <= .01: return
    for k, (v, col) in enumerate(((r, RED), (b, BLU))):
        h = 330 * v; bx = x - 70 + k * 140
        c.rr(bx - 50, y - h, bx + 50, y, 10, col, a, bg=bg)
    c.line([(x - 150, y), (x + 150, y)], DIM, 4, a)
    c.text(x, y + 40, title, 30, INK, a, w='Bold')

def s_answer(c, T, t):
    """No: still more red than blue (bars). Less red than skin. Then the illusion live: a grey stripe on skin looks
    bluish; pulled out onto grey, it is just grey."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('No. ', RED), ('Still more red than blue', INK)],
                 [('Just ', INK), ('less red', RED), (' than the skin', INK)],
                 [('Your brain ', INK), ('compares', YE)],
                 [('In photos: ', INK), ('the pixels aren\'t blue', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = 1 - m2
    if a0 > .01:
        bars(c, 960 + 300 * m1, 720, .62, .42, a0 * fd(T(0), .3), 'over a vein')
        bars(c, 660, 720, .95, .5, a0 * m1, 'plain skin')
        c.text(960, 860, 'Illustrative', 26, DIM, a0 * fd(T(0), .3), w='Regular')
    if m2 > .01:
        sy = 280 + 30 * (1 - m2)
        c.rr(360, sy, 1560, sy + 300, 30, SKIN, m2)
        c.rr(360, sy + 120, 1560, sy + 180, 0, VEINC, m2, bg=SKIN)
        c.text(960, sy + 340, 'looks bluish next to warm skin...', 30, BLU, m2 * fd(T(2), 1.0), w='Bold')
        if m3 > .01:
            c.rr(560, 700, 1360, 820, 20, (128, 128, 132), m3)
            c.rr(600, 730, 1320, 790, 0, VEINC, m3, bg=(128, 128, 132))
            c.text(960, 860, '...the same colour on its own: grey', 30, INK, m3, w='Bold')

def s_deep(c, T, t):
    """Depth matters: tiny vessels at the surface look pinkish red; a deep wide vein looks bluest; stands out on pale skin."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Depth ', INK), ('matters', YE)],
                 [('Tiny surface vessels: ', INK), ('pinkish red', PK)],
                 [('Deep, wide veins: ', INK), ('bluest', BLU)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    x0, y0, x1, y1 = 260, 340, 1100, 840
    skin_section(c, x0, y0, x1, y1, a0)
    for k in range(7):                                         # capillary loops near the surface
        cx = x0 + 80 + k * 115
        c.line([(cx - 22, y0 + 90), (cx - 22, y0 + 36), (cx, y0 + 22), (cx + 22, y0 + 36), (cx + 22, y0 + 90)], RED, 6, a0 * fd(T(1), k * .1) if T(1) > -.1 else a0 * .5, SKIN2)
    if m1 > .01:
        c.text(x1 + 40, y0 + 50, 'near the top:', 28, INK, m1, 'lm', 'Medium')
        c.text(x1 + 40, y0 + 92, 'pinkish red', 34, PK, m1, 'lm', 'Bold')
    c.circ(x0 + 420, y0 + 300, 92, DRED, a0, outline=(90, 10, 20), ow=6, bg=SKIN3)
    if m2 > .01:
        c.text(x1 + 40, y0 + 170, 'deeper, wider:', 28, INK, m2, 'lm', 'Medium')
        c.text(x1 + 40, y0 + 212, 'looks bluest', 34, BLU, m2, 'lm', 'Bold')
        for k, (col, lab) in enumerate(((SKIN, 'pale skin'), ((150, 98, 70), 'darker skin'))):
            px = 1260 + k * 300
            c.rr(px - 120, 640, px + 120, 800, 20, col, m2 * fd(T(2), 1.2 + k * .3))
            c.rr(px - 120, 705, px + 120, 735, 0, VEINC, m2 * fd(T(2), 1.2 + k * .3) * (1 if k == 0 else .35), bg=col)
            c.text(px, 840, lab, 26, INK, m2 * fd(T(2), 1.2 + k * .3), w='Medium')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Blood is', 'always red,', 'never blue', RED),
            (2, 'Red goes deep', 'and gets soaked', 'up; blue bounces', BLU),
            (3, 'Your brain', 'compares, and', 'reads it as blue', YE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            drop(c, x - 70, 500 + dy, 56, RED, a, bg=CARD); drop(c, x + 70, 500 + dy, 56, DRED, a, bg=CARD)
        elif ln == 2:
            c.rr(x - 200, 420 + dy, x + 200, 580 + dy, 10, SKIN2, a, bg=CARD)
            c.line([(x - 140, 380 + dy), (x - 120, 420 + dy), (x - 110, 560 + dy)], RED, 8, a, CARD)
            c.line([(x + 40, 380 + dy), (x + 70, 420 + dy), (x + 110, 380 + dy)], BLU, 8, a, CARD)
        else:
            c.rr(x - 200, 420 + dy, x + 200, 570 + dy, 16, SKIN, a, bg=CARD)
            c.rr(x - 200, 480 + dy, x + 200, 510 + dy, 0, VEINC, a, bg=SKIN)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 36, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 36, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A wrist with blue-looking veins and a big red drop beside it."""
    arm(c, 1120, 640, 520, vein_col=(110, 140, 220))
    drop(c, 1620, 360, 110, RED)

SCENES = [
 ('NEVER BLUE', ["Look at the inside of your wrist. See those blue lines? Those are veins.",
                 "But the blood inside them is not blue. It's red. Always.",
                 "So why do your veins look blue? The answer is in your skin, and in your brain."], s_hook),
 ('ALWAYS RED', ["Blood full of oxygen, fresh from your lungs, is bright red.",
                 "After it drops off that oxygen, it turns darker. Dark red, almost maroon. But still red.",
                 "When a nurse takes blood from your arm, the tube fills up dark red. Never blue.",
                 "Octopuses and crabs really do have blue blood. Humans don't."], s_red),
 ('LIGHT', ["To see anything, light has to bounce off it and into your eyes.",
            "White light, like sunlight, is a mix of every colour, from red to blue.",
            "And here's the key. Different colours travel different distances into your skin."], s_mix),
 ('HOW DEEP', ["Red light goes deep. It can reach five to ten millimetres under your skin. About the width of a pencil.",
               "Blue light barely gets in. Only a fraction of a millimetre. Most of it bounces straight back out."], s_depth),
 ('ADD A VEIN', ["Now put a vein in the way.",
                 "Your blood soaks up the red light that reaches it.",
                 "The blue light still bounces back near the surface, just like everywhere else.",
                 "So from above a vein, less red light comes back than from the skin around it."], s_vein),
 ('QUICK QUESTION', ["Quick question. Is the light coming off your vein actually blue? Yes or no?"], s_quiz),
 ('THE ANSWER', ["No. It still has more red than blue.",
                 "It just has less red than the skin right next to it.",
                 "Your brain judges colour by comparing neighbours. Next to warm skin, that less red stripe looks blue.",
                 "In fact, in photos, the pixels over a vein usually aren't blue at all."], s_answer),
 ('DEPTH', ["Depth matters too.",
            "Tiny blood vessels right at the surface don't look blue. They look pinkish red.",
            "Deeper, wider veins look the bluest. And they stand out more on pale skin."], s_deep),
 ('RECAP', ["Three things to remember.",
            "One: your blood is always red. Bright or dark, never blue.",
            "Two: red light goes deep and gets soaked up by the vein, while blue light bounces back near the surface.",
            "Three: your brain compares the vein with the skin around it, and reads the difference as blue.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: the wrist, then the red blood inside (s_hook lines 0-1)."""
    s_hook(c, lambda i: (T(0) + 1.5 if i == 0 else (T(0) - 1.6 if i == 1 else -99)), t)

def short_how(c, T, t):
    """Line 0: red deep, blue bounces (s_depth); line 1: the vein soaks up red (s_vein lines 1-3)."""
    if T(1) < 0:
        s_depth(c, lambda i: (T(0) + 1.5 if i == 0 else (T(0) - 1.8 if i == 1 else -99)), t)
    else:
        s_vein(c, lambda i: (T(1) + 4 if i == 0 else (T(1) if i == 1 else (T(1) - 1.0 if i == 2 else (T(1) - 2.4 if i == 3 else -99)))), t)

def short_payoff(c, T, t):
    """Line 0: bars (s_answer lines 0-1); line 1: the stripe illusion (s_answer line 2)."""
    if T(1) < 0:
        s_answer(c, lambda i: (T(0) + 1 if i == 0 else (T(0) - 1.5 if i == 1 else -99)), t)
    else:
        s_answer(c, lambda i: (T(1) + 6 if i == 0 else (T(1) + 4 if i == 1 else (T(1) if i == 2 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Look at your wrist. Your veins look blue. But your blood is never blue. It's always red. So why?"], short_q),
 ('HOW', ["Sunlight is a mix of colours. Red light goes deep into your skin. Blue light mostly bounces back near the surface.",
          "And your blood soaks up the red light that reaches a vein. So less red comes back from above it."], short_how),
 ('THE TRICK', ["The light from your vein isn't really blue. It just has less red than the skin around it.",
                "Your brain compares the two, and reads the difference as blue."], short_payoff),
 ('SO', ["So your blood is always red.",
         "Your veins just send back a little less red light than the skin around them."], card('Your blood is red.', 'Less red light = looks blue', size=80)),
]
SHORT_HITS = [(3, 1, 0.0)]
