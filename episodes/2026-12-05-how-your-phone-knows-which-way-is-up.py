"""Episode: How Your Phone Knows Which Way Is Up (the accelerometer: a tiny silicon weight on springs, comb fingers and charge, free fall reads zero, three axes, screen rotation, steps, gyroscope)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Your Phone Knows Up'                      # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'How does your phone know up from down?'        # headline on the vertical Short
HITS = [(0, 0, 0.0), (5, 0, 0.0), (5, 2, 0.0)]               # "a tiny weight", "Nothing at all", "it reads zero"
THUMB = ['A TINY WEIGHT', 'HIDES IN', 'YOUR PHONE']
THUMB_COLS = [YE, INK, CY]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.4, (4, 0): 3.4, (5, 0): 0.6, (1, 2): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 5.1                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'half a millimetre': '0.5 mm'}

# Colour code kept in every scene:
# the weight yellow, springs cyan, gravity pink, the fixed fingers and the electric signal green, the phone purple.
MASS = YE; SPRING = CY; GRAV = PK; SIG = GR; PHONE = PU
QUIZ = (24, 52, 58); DARK = (20, 22, 38); BODY = (30, 34, 62); SCREEN = (18, 24, 52); TABLE = (70, 58, 92)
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
def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def rot(px, py, cx, cy, ang):
    ca, sa = math.cos(ang), math.sin(ang)
    return (cx + px * ca - py * sa, cy + px * sa + py * ca)

def rrect_pts(cx, cy, w, h, r, ang):
    pts = []
    for (ox, oy, a0) in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180)):
        for k in range(7):
            th = math.radians(a0 + k * 15)
            pts.append(rot(ox + r * math.cos(th), oy + r * math.sin(th), cx, cy, ang))
    return pts

def phone(c, cx, cy, w, h, ang, a=1.0, bg=BG, screen=True):
    """A phone body rotated by ang (radians); returns nothing. Purple frame, dark screen."""
    if a <= .01: return
    poly(c, rrect_pts(cx, cy, w, h, w * .14, ang), BODY, a, bg)
    pts = rrect_pts(cx, cy, w, h, w * .14, ang); c.line(pts + [pts[0]], PHONE, 6, a, bg)
    if screen: poly(c, rrect_pts(cx, cy, w * .86, h * .86, w * .08, ang), SCREEN, a, BODY)

def zig(c, p0, p1, col=SPRING, w=5, a=1.0, n=7, amp=14, bg=BG):
    """A zig-zag spring between two points."""
    if a <= .01: return
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = max(1, math.hypot(dx, dy)); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    pts = [p0]
    for k in range(1, 2 * n):
        f = k / (2 * n); s = amp if k % 2 else -amp
        pts.append((p0[0] + dx * f + nx * s, p0[1] + dy * f + ny * s))
    pts.append(p1); c.line(pts, col, w, a, bg)

def ballbox(c, cx, cy, s, ang=0.0, off=(0, 0), a=1.0, bg=BG, r=None, box_col=DIM, fill=None):
    """A square box (side s, rotated by ang) with a ball held by four springs; the ball sits at the centre + off (screen coords)."""
    if a <= .01: return
    r = r or s * .13
    corners = [rot(px, py, cx, cy, ang) for px, py in ((-s / 2, -s / 2), (s / 2, -s / 2), (s / 2, s / 2), (-s / 2, s / 2))]
    if fill: poly(c, corners, fill, a, bg)
    c.line(corners + [corners[0]], box_col, 5, a, bg)
    bx, by = cx + off[0], cy + off[1]
    for px, py in ((0, -s / 2), (s / 2, 0), (0, s / 2), (-s / 2, 0)):
        wx, wy = rot(px, py, cx, cy, ang)
        L = math.hypot(bx - wx, by - wy)
        ex, ey = bx + (wx - bx) / max(1, L) * r, by + (wy - by) / max(1, L) * r
        zig(c, (wx, wy), (ex, ey), SPRING, max(3, s * .012), a, n=5, amp=s * .03, bg=fill or bg)
    c.circ(bx, by, r, MASS, a, bg=fill or bg)
    c.circ(bx - r * .3, by - r * .3, r * .35, mix((255, 235, 170), .8, MASS), a, bg=MASS)

def comb(c, cx, cy, wid, dx=0.0, a=1.0, bg=BG, n=6, L=110, gap_hi=0.0):
    """Silicon sensor: a yellow moving beam with fingers between fixed green fingers; springs at both ends. dx shifts the beam."""
    if a <= .01: return
    pitch = (wid - 140) / n
    x0 = cx - wid / 2 + 70
    # fixed anchors (left and right) and rails (top and bottom)
    c.rr(cx - wid / 2 - 40, cy - 40, cx - wid / 2 + 10, cy + 40, 6, SIG, a, bg=bg)
    c.rr(cx + wid / 2 - 10, cy - 40, cx + wid / 2 + 40, cy + 40, 6, SIG, a, bg=bg)
    c.rr(cx - wid / 2 + 40, cy - L - 80, cx + wid / 2 - 40, cy - L - 56, 6, SIG, a, bg=bg)
    c.rr(cx - wid / 2 + 40, cy + L + 56, cx + wid / 2 - 40, cy + L + 80, 6, SIG, a, bg=bg)
    # moving beam
    bx0, bx1 = cx - wid / 2 + 100 + dx, cx + wid / 2 - 100 + dx
    zig(c, (cx - wid / 2 + 10, cy), (bx0, cy), SPRING, 5, a, n=4, amp=14, bg=bg)
    zig(c, (bx1, cy), (cx + wid / 2 - 10, cy), SPRING, 5, a, n=4, amp=14, bg=bg)
    c.rr(bx0, cy - 16, bx1, cy + 16, 6, MASS, a, bg=bg)
    for k in range(n):
        mx = x0 + pitch * (k + .5) + dx; fx = x0 + pitch * k + pitch * .0
        for sgn in (-1, 1):
            c.rr(mx - 7, cy + sgn * 16, mx + 7, cy + sgn * (16 + L), 3, MASS, a, bg=bg)
            c.rr(fx - 7 + pitch * .0, cy + sgn * (L + 56), fx + 7, cy + sgn * 40, 3, SIG, a, bg=bg)
        if gap_hi > .01:   # mark the narrow gap (to the left of each moving finger when dx < 0)
            gx = (mx + fx) / 2
            c.line([(gx, cy - 50), (gx, cy - L + 10)], INK, 3, gap_hi * .8, bg)
    fx = x0 + pitch * n
    for sgn in (-1, 1):
        c.rr(fx - 7, cy + sgn * (L + 56), fx + 7, cy + sgn * 40, 3, SIG, a, bg=bg)

def gravity_arrow(c, x, y, L, a=1.0, label=True, bg=BG):
    if a <= .01: return
    c.arrow(x, y, x, y + L, GRAV, 8, a, head=24)
    if label: c.text(x + 24, y + L / 2, 'gravity', 34, GRAV, a, 'lm', 'Bold', bg=bg)

def panel(c, x0, y0, x1, y1, a, col, bg=BG):
    c.rr(x0, y0, x1, y1, 28, CARD, a, outline=col, ow=4, bg=bg)

def meter(c, x, y, val, lab, col, a, bg=BG):
    """A reading box: label above, value inside."""
    if a <= .01: return
    c.rr(x - 170, y - 50, x + 170, y + 50, 24, CARD, a, outline=col, ow=4, bg=bg)
    c.text(x, y, val, 50, col, a, w='Bold', bg=CARD)
    c.text(x, y - 82, lab, 30, DIM, a, w='Medium', bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: a phone with an x-ray window showing a weight on springs, headline on screen. Then it turns sideways."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A tiny ', INK), ('weight', MASS), (' inside your phone', INK)], sw_out(T, 1), size=80)
    headline(c, [("It's how it knows ", INK), ('which way is up', GRAV)], sw_in(T, 1), size=80)
    turn = fd(T(1), 1.4, 1.2) if T(1) > -.1 else 0.0
    ang = -1.5708 * turn
    cx, cy = 640, 540
    phone(c, cx, cy, 300, 560, ang, 1)
    # x-ray window: the box and ball turn with the phone; the ball always sags toward the ground
    ballbox(c, cx, cy, 200, ang, (0, 22), 1, bg=SCREEN, fill=(24, 30, 66))
    gravity_arrow(c, cx + 360, 380, 260, 1)
    # legend
    m = fd(t, .5)
    for k, (lab, col) in enumerate((('the weight', MASS), ('springs', SPRING), ('gravity', GRAV))):
        u = fd(t, .4 + .3 * k)
        c.circ(1280, 400 + k * 110, 22, col, u)
        c.text(1330, 400 + k * 110, lab, 52, col, u, 'lm', 'Bold')
    c.text(1280, 760, 'drawing, not to scale', 28, DIM, m, 'lm', 'Regular')

def s_model(c, T, t):
    """A big ball in a box: at rest centred; the box jumps up and the ball lags; then at rest it sags under gravity."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A ball in a box, ', INK), ('on springs', SPRING)], sw_out(T, 1))
    headline(c, [('Move the box: the ball ', INK), ('lags', MASS)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Standing still, it ', INK), ('sags down', GRAV)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Which way it sags = ', INK), ('down', GRAV)], sw_in(T, 3))
    cx, cy = 760, 540
    lift = 0.0; lag = 0.0
    if T(1) > -.1 and T(2) < -.1:
        ph = (T(1) % 2.2) / 2.2
        lift = -70 * math.sin(math.pi * min(1, ph * 1.6)) if ph < .62 else 0
        lag = 45 * math.sin(math.pi * min(1, ph * 1.6)) * (1 if ph < .62 else 0)
    sag = 34 * hl(2)
    ballbox(c, cx, cy + lift, 360, 0, (0, lag + sag), 1, r=46)
    if T(1) > -.1 and T(2) < -.1:
        c.arrow(cx - 280, cy + 120, cx - 280, cy - 120, INK, 6, .8 if lift < -5 else .3, head=20)
        c.text(cx - 280, cy - 165, 'box moves up', 32, INK, .8, 'rm', 'Medium')
    m2 = hl(2)
    if m2 > .01:
        gravity_arrow(c, cx + 280, cy - 120, 240, m2)
        c.text(cx, cy + 260, 'at rest', 36, DIM, m2 * (1 - hl(3)), w='Medium')
    m3 = hl(3)
    if m3 > .01:
        panel(c, 1240, 400, 1800, 680, m3, GRAV)
        c.text(1520, 470, 'measure the sag', 44, INK, m3, w='Bold', bg=CARD)
        c.text(1520, 550, 'and you know', 40, INK, m3, w='Medium', bg=CARD)
        c.text(1520, 620, 'which way is down', 44, GRAV, m3, w='Bold', bg=CARD)

def s_chip(c, T, t):
    """The ball and springs become a silicon comb; then a 1 mm ruler shows it is about half a millimetre across."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Carved out of ', INK), ('silicon', SIG)], sw_out(T, 1))
    headline(c, [('The weight: a tiny ', INK), ('comb', MASS)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('About ', INK), ('0.5 mm', MASS), (' across', INK)], sw_in(T, 2))
    m0 = 1 - hl(1)
    if m0 > .01:   # the phone with a chip glowing inside
        phone(c, 560, 540, 260, 480, 0, m0)
        c.rr(520, 600, 600, 680, 8, (60, 70, 110), m0, outline=SIG, ow=4, bg=SCREEN)
        c.arrow(680, 620, 1000, 520, DIM, 5, m0 * fd(T(0), .8), head=20)
        ballbox(c, 1300, 520, 280, 0, (0, 20), m0 * fd(T(0), .8), r=36)
        c.cross(1300, 520, 300, PK, m0 * fd(T(0), 1.8) * .85)
        c.text(1300, 740, 'no room for this', 40, PK, m0 * fd(T(0), 1.8), w='Bold')
    m1 = hl(1)
    if m1 > .01:
        comb(c, 900 - 120 * hl(2), 520, 820, 8 * math.sin(t * 1.6), m1)
        u = m1 * fd(T(1), .6) * (1 - hl(2))
        c.text(900 - 430, 790, 'springs: thin silicon strips', 32, SPRING, u, 'lm', 'Bold')
        c.text(900 + 430, 790, 'weight', 32, MASS, u, 'rm', 'Bold')
    m2 = hl(2)
    if m2 > .01:
        c.rr(1420, 600, 1780, 616, 6, INK, m2)
        for k in range(11):
            h = 30 if k % 5 == 0 else 16
            c.line([(1420 + k * 36, 600), (1420 + k * 36, 600 - h)], INK, 3, m2)
        c.rr(1420, 630, 1600, 648, 6, MASS, m2)
        c.text(1780, 550, '1 mm', 32, INK, m2, w='Bold')
        c.text(1420, 550, '0', 32, INK, m2, w='Bold')
        c.text(1510, 690, 'the sensor', 32, MASS, m2, w='Bold')

def s_combs(c, T, t):
    """Close-up of the combs: the beam shifts, gaps narrow on one side; then charge (green dots) piles up where the gaps are small."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Two combs, ', INK), ('pushed together', SIG)], sw_out(T, 1))
    headline(c, [('Shift: some gaps ', INK), ('shrink', MASS)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Smaller gap = ', INK), ('more charge', SIG)], sw_in(T, 2))
    dx = -22 * hl(1)
    cx, cy = 820, 530
    comb(c, cx, cy, 1000, dx, 1, gap_hi=hl(1) * (1 - .5 * hl(2)))
    m1 = hl(1)
    if m1 > .01:
        c.arrow(cx + 120, 790, cx - 120, 790, MASS, 6, m1, head=20)
        c.text(cx + 150, 790, 'weight shifts', 32, MASS, m1, 'lm', 'Bold')
    m2 = hl(2)
    if m2 > .01:
        pitch = (1000 - 140) / 6; x0 = cx - 500 + 70
        for k in range(6):
            mx = x0 + pitch * (k + .5) + dx; fx = x0 + pitch * k
            for j in range(4):
                yy = cy - 70 - j * 24
                c.circ(fx + 12, yy, 6, SIG, m2 * fd(T(2), .2 + .1 * j))
        panel(c, 1440, 300, 1830, 560, m2, SIG)
        c.text(1635, 360, 'the chip measures', 34, INK, m2, w='Medium', bg=CARD)
        c.text(1635, 420, 'the change in charge', 34, SIG, m2, w='Bold', bg=CARD)
        m3 = hl(3)
        c.arrow(1560, 470, 1710, 470, PK, 6, m3, head=18)
        c.text(1635, 515, 'a direction', 34, PK, m3, w='Bold', bg=CARD)

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a teal-dark pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('You drop your phone. ', INK), ('What does it feel?', GRAV)], 1, bg=QUIZ, size=70)
    for k, txt in enumerate(('A   Gravity, but stronger', 'B   Gravity, as usual', 'C   Nothing at all')):
        u = fd(t, .8 + .3 * k)
        c.rr(150, 300 + k * 170, 1010, 420 + k * 170, 26, (40, 80, 88), u, outline=(100, 170, 175), ow=3, bg=QUIZ)
        c.text(200, 360 + k * 170, txt, 52, INK, u, 'lm', 'Bold', bg=(40, 80, 88))
    # a phone tumbling slowly
    ang = .5 * math.sin(t * 1.1)
    yy = 520 + 30 * math.sin(t * 1.7)
    phone(c, 1400, yy, 170, 320, ang, fd(t, .5), bg=QUIZ)
    for k in range(3):
        c.line([(1300 + k * 100, yy - 260), (1300 + k * 100, yy - 200)], DIM, 3, fd(t, .5) * .6, bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1700, 770, 80, MASS, u, bg=QUIZ); c.text(1700, 770, str(k) if k else '?', 76, DARK, u, w='Bold', bg=MASS)

def s_drop(c, T, t):
    """On a table the ball sags and the meter reads gravity; falling, the ball floats in the middle and the meter reads zero."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's C: ", INK), ('nothing at all', GRAV)], sw_out(T, 1))
    headline(c, [('Weight and chip ', INK), ('fall together', MASS)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Falling, it reads ', INK), ('zero', GRAV)], sw_in(T, 2))
    # left: on a table
    lx, rx = 480, 1380
    c.rr(lx - 300, 760, lx + 300, 790, 10, TABLE, 1)
    c.text(lx, 820, 'on a table', 36, INK, 1, w='Bold')
    ballbox(c, lx, 600, 260, 0, (0, 34), 1, r=34)
    gravity_arrow(c, lx - 230, 470, 200, 1, label=False)
    # right: falling (appears with line 1)
    m1 = max(hl(1), hl(0) * .0)
    fall = (t * 120) % 160 if m1 > .01 else 0
    ballbox(c, rx, 470 + fall * m1, 260, 0, (0, 0), .35 + .65 * m1, r=34)
    for k in range(3):
        c.line([(rx - 100 + k * 100, 290 + fall * m1), (rx - 100 + k * 100, 330 + fall * m1)], DIM, 3, m1 * .6)
    c.text(rx, 820, 'falling', 36, INK, .35 + .65 * m1, w='Bold')
    m1b = hl(1) * fd(T(1), 1.2)
    if m1b > .01:
        c.text(rx + 200, 470 + fall * m1, 'springs relaxed', 32, SPRING, m1b, 'lm', 'Bold')
    m2 = hl(2)
    if m2 > .01:
        meter(c, lx + 0, 380 - 0, '9.8 m/s²', 'sensor reads', GRAV, m2)
        meter(c, 1660, 770, '0', 'sensor reads', GRAV, m2 * fd(T(2), 1.4))

def s_axes(c, T, t):
    """Three sensors at right angles on a phone; bars show which one feels the pull; the phone turns and the screen flips past a threshold."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three of them, ', INK), ('at right angles', SPRING)], sw_out(T, 1))
    headline(c, [('Turn it: a ', INK), ('different one', GRAV), (' feels the pull', INK)], sw_in(T, 1) * sw_out(T, 2), size=76)
    headline(c, [('Past a ', INK), ('threshold', MASS), (', the screen turns', INK)], sw_in(T, 2), size=76)
    cx, cy = 600, 540
    turn = 0.0
    if T(1) > -.1:
        turn = .5 - .5 * math.cos(min(1.0, max(0.0, (T(1) - 2.5) / 2.0)) * math.pi)
    if T(2) > -.1:
        turn = .5 + .5 * math.sin(T(2) * 1.2) * .9   # wobble, then settle near sideways
        turn = min(1.0, turn) if T(2) < 4 else 1.0
    ang = -1.5708 * turn
    phone(c, cx, cy, 240, 440, ang, 1)
    # axes drawn in the phone's frame: x (side to side), y (top to bottom), z (out of the screen, drawn as a dot)
    m0 = hl(0)
    if m0 > .01:
        for (px, py, lab) in ((170, 0, 'side to side'), (0, -200, 'top to bottom')):
            ex, ey = rot(px, py, cx, cy, ang)
            c.arrow(cx, cy, ex, ey, INK, 6, m0, head=22)
            lx, ly = rot(px * 1.15, py * 1.15, cx, cy, ang)
            dxl = 0 if abs(lx - cx) < 40 else (110 if lx > cx else -110)
            dyl = -26 if ly < cy - 40 else 0
            c.text(lx + dxl, ly + dyl, lab, 30, INK, m0, w='Bold')
        c.circ(cx, cy, 20, INK, m0, bg=SCREEN); c.circ(cx, cy, 8, SCREEN, m0, bg=INK)
        c.text(cx, cy + 60, 'front to back', 28, DIM, m0, w='Bold', bg=SCREEN)
    # bars: how much pull each axis feels
    gy = math.cos(ang); gx = -math.sin(ang)
    vals = (('side to side', abs(gx)), ('top to bottom', abs(gy)), ('front to back', 0.0))
    mb = hl(1)
    for k, (lab, v) in enumerate(vals):
        y = 380 + k * 150
        c.text(1100, y - 46, lab, 32, INK, .4 + .6 * mb, 'lm', 'Medium')
        c.rr(1100, y - 18, 1700, y + 18, 18, (34, 40, 76), 1)
        c.rr(1100, y - 18, 1100 + max(36, 600 * v), y + 18, 18, GRAV, (.4 + .6 * mb) * (1 if v > .02 else .3))
    m2 = hl(2)
    if m2 > .01:
        c.line([(1100 + 600 * .7, 300), (1100 + 600 * .7, 700)], MASS, 4, m2)
        c.text(1100 + 600 * .7, 740, 'threshold (illustrative)', 30, MASS, m2, w='Bold')
        c.text(1400, 820, 'a small wobble is not enough', 34, INK, m2 * fd(T(2), 1.5), w='Bold')

def s_jobs(c, T, t):
    """Left: steps counted from the bumps. Right: a gyroscope adds quick turns, like steering in a game."""
    hl = lambda i: hl_(T, i)
    headline(c, [('It also helps ', INK), ('count your steps', MASS)], sw_out(T, 1))
    headline(c, [('Its partner: the ', INK), ('gyroscope', SPRING)], sw_in(T, 1))
    m0 = .35 + .65 * hl(0)
    # footprints and a step count
    n = int(clamp((T(0) if T(0) > -.1 else 0) / .6, 0, 6)) if T(0) > -.1 else 0
    for k in range(6):
        x = 220 + k * 95; y = 640 - (24 if k % 2 else -24)
        c.rr(x - 22, y - 38, x + 22, y + 38, 22, MASS if k < n else (60, 66, 100), m0)
    c.rr(260, 380, 640, 500, 24, CARD, m0, outline=MASS, ow=4)
    c.text(450, 440, f'{max(n, 0)} steps', 54, MASS, m0, w='Bold', bg=CARD)
    pts = [(200 + j * 7, 790 - (40 * math.exp(-((j * 7) % 95 - 20) ** 2 / 90.0))) for j in range(80)]
    c.line(pts, MASS, 4, m0 * .8)
    c.text(420, 850, 'each step: a small bump', 30, DIM, m0, w='Medium')
    m1 = hl(1)
    if m1 > .01:
        ang = .35 * math.sin(t * 1.3)
        phone(c, 1350, 520, 520, 270, ang, m1, screen=True)
        # a road and a car on the screen
        rx, ry = rot(0, 0, 1350, 520, ang)
        c.circ(rx + 140 * math.sin(ang) * 2.2, ry, 26, SPRING, m1, bg=SCREEN)
        for k in (-1, 1):
            p0 = rot(-200, k * 60, 1350, 520, ang); p1 = rot(200, k * 60, 1350, 520, ang)
            c.line([p0, p1], DIM, 4, m1, bg=SCREEN)
        c.arrow(1150, 760, 1550, 760, SPRING, 5, m1 * .7, head=18)
        c.text(1350, 820, 'small, quick turns', 36, SPRING, m1, w='Bold')

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', MASS)], 1)
    cols = ((1, 'A weight on springs', 'tiny, carved', 'from silicon', MASS),
            (2, 'Gravity makes it sag', 'the chip reads it', 'as charge', GRAV),
            (3, 'In free fall', 'it feels', 'nothing at all', SPRING))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            ballbox(c, x, 430 + dy, 170, 0, (0, 0), a, bg=CARD, r=22)
        elif ln == 2:
            ballbox(c, x - 30, 430 + dy, 170, 0, (0, 18), a, bg=CARD, r=22)
            c.arrow(x + 100, 370 + dy, x + 100, 490 + dy, GRAV, 6, a, head=18)
        else:
            ballbox(c, x, 410 + dy + 10 * math.sin(t * 2), 170, 0, (0, 0), a, bg=CARD, r=22)
            c.text(x, 520 + dy, '0', 40, GRAV, a, w='Bold', bg=CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A tilted phone with an x-ray window: the yellow weight on cyan springs; kept clear of the bottom-right corner."""
    phone(c, 1560, 330, 330, 560, -.35)
    ballbox(c, 1560, 330, 230, -.35, (0, 26), 1, bg=SCREEN, fill=(24, 30, 66), r=38)
    c.arrow(1830, 170, 1830, 420, GRAV, 10, 1, head=28)

SCENES = [
 ('THE HIDDEN WEIGHT', ["There's a tiny weight inside your phone, hanging on springs.",
                        "It's how your phone knows which way is up, every time you turn it sideways.",
                        "So what is a weight doing in there, and how does it tell up from down?"], s_hook),
 ('A BALL IN A BOX', ["Picture a ball in a box, held in the middle by springs on every side.",
                      "Move the box up quickly, and the ball lags behind, so the springs stretch and squash.",
                      "Now let the box sit still. Gravity still pulls the ball down a little, so it always sags toward the ground.",
                      "Measure which way it sags, and you know which way is down."], s_model),
 ('SHRUNK TO A CHIP', ["A phone has no room for a ball and springs. So engineers carve them out of silicon.",
                       "The weight is a tiny comb-shaped piece, held by thin strips of silicon that bend like springs.",
                       "The whole sensor is about half a millimetre across."], s_chip),
 ('THE COMBS', ["The weight's fingers sit between fixed fingers, like two combs pushed together.",
                "When the weight shifts, some gaps get smaller, and others get bigger.",
                "Fingers that are closer together can hold more electric charge.",
                "The chip measures that change, and turns it into a direction."], s_combs),
 ('QUICK QUESTION', ["Quick question. You drop your phone. While it's falling, what does this sensor feel?"], s_quiz),
 ('FREE FALL', ["Nothing at all.",
                "The weight and the chip fall together, at the same speed. So the springs don't stretch.",
                "On a table, the sensor reads the pull of gravity. Falling, it reads zero.",
                "For that moment, your phone can't tell which way is down."], s_drop),
 ('THREE DIRECTIONS', ["Your phone has three of these, set at right angles: side to side, top to bottom, and front to back.",
                       "Hold it upright, and the top-to-bottom one feels the pull. Turn it sideways, and the side-to-side one does.",
                       "The screen only turns once that pull passes a set threshold. That's why a small wobble doesn't flip it."], s_axes),
 ('MORE JOBS', ["The same sensor also helps your phone count your steps.",
                "And it has a partner, a gyroscope, which picks up small, quick turns, like tilting your phone to steer in a game."], s_jobs),
 ('RECAP', ["Three things to keep.",
            "One: inside your phone is a tiny silicon weight on springs.",
            "Two: gravity makes it sag, and the chip reads that as a change in electric charge.",
            "Three: in free fall, it feels nothing at all.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('How does it know ', INK), ('which way is up', GRAV), ('?', INK)], sw_out(T, 1), size=76)
    headline(c, [('A tiny ', INK), ('weight', MASS), (' on springs', SPRING)], sw_in(T, 1), size=80)
    turn = .5 - .5 * math.cos(min(1.0, t / 2.5) * math.pi)
    ang = -1.5708 * turn
    phone(c, 760, 540, 300, 560, ang, 1)
    ballbox(c, 760, 540, 200, ang, (0, 22), 1, bg=SCREEN, fill=(24, 30, 66))
    gravity_arrow(c, 1180, 380, 260, 1)

def short_model(c, T, t):
    s_model(c, lambda i: T(0) + 3 if i <= 2 else (T(1) if i == 3 else -99), t)

def short_combs(c, T, t):
    s_combs(c, lambda i: T(0) if i == 0 else (T(0) - 3.0 if i == 1 else (T(1) if i in (2, 3) else -99)), t)

def short_axes(c, T, t):
    s_axes(c, lambda i: T(0) if i == 0 else (T(0) - 1.0 if i == 1 else (T(1) if i == 2 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["How does your phone know which way is up?",
                   "There's a tiny weight inside it, hanging on springs."], short_hook),
 ('THE SAG', ["Gravity pulls the weight down a little, so it always sags toward the ground.",
              "Measure which way it sags, and you know which way is down."], short_model),
 ('THE CHIP', ["In your phone, it's carved from silicon, with fingers like a comb. When it shifts, the gaps between the fingers change.",
               "The chip measures that change in electric charge."], short_combs),
 ('THE TURN', ["There are three of them, one for each direction. Turn your phone sideways, and a different one feels the pull.",
               "So the screen turns too."], short_axes),
 ('SO', ["So the answer is a tiny weight on springs.",
         "Drop your phone, and it feels nothing at all."], card('A weight on springs.', 'Drop it? It feels nothing.', size=76)),
]
SHORT_HITS = [(4, 0, 0.0)]
