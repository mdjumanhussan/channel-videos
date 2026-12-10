"""Episode: What actually falls asleep when your foot does. Pressure (crossed legs, sitting on a leg) squeezes a nerve,
often behind or beside the knee, and the tiny vessels that feed it; starved of blood, the nerve stops passing messages,
so the foot feels numb; when the pressure lifts, the recovering nerve fires messages on its own, and the brain feels them
as coming from the foot: pins and needles. Same trick as the funny bone (ulnar nerve at the elbow, felt in the ring and
little fingers). Fades within minutes; tingling that keeps coming back or has no clear cause is worth showing a doctor."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'When Your Foot Falls Asleep'                  # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = "What's asleep when your foot is?"              # headline on the vertical Short (32 chars)
HITS = [(0, 2, 0.0), (5, 1, 0.0)]                            # "It's a nerve", "fires off messages on its own"
THUMB = ['YOUR FOOT', "ISN'T ASLEEP.", 'A NERVE IS.']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.4, (3, 2): 0.3, (4, 0): 3.4, (5, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 6.7                                                     # length of the quiz line (set from tl.json after audio)

# Colour code kept in every scene: the nerve yellow, messages cyan, blood red, the squeeze orange,
# numb grey, "fine" green, the brain pink-violet.
NERVE = YE; MSG = CY; BLOOD = (235, 75, 85); SQZ = (255, 150, 80); NUMB = (110, 116, 150); OK = GR
BRAIN = (225, 140, 190); BRAIN_D = (160, 90, 140); LIMB = (66, 78, 132); LIMB2 = (52, 60, 104)
QUIZ = (24, 52, 58); DARK = (20, 22, 38)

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
def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def along(pts, u):
    """Point at fraction u (0..1) of the way along a polyline."""
    seg = [math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]; L = sum(seg) * clamp(u)
    for k, s in enumerate(seg):
        if L <= s or k == len(seg) - 1:
            q = 0 if s == 0 else clamp(L / s)
            return (pts[k][0] + (pts[k + 1][0] - pts[k][0]) * q, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * q)
        L -= s

def part(pts, u0, u1, n=24):
    return [along(pts, u0 + (u1 - u0) * k / n) for k in range(n + 1)]

def nerve(c, pts, a=1.0, p=1.0, col=NERVE, w=12, bg=BG):
    """A glowing nerve cable, drawn from its start up to fraction p."""
    if a <= .01 or p <= .01: return
    q = part(pts, 0, p, 40)
    c.line(q, col, w * 2.4, a * .22, bg); c.line(q, col, w, a, bg)

def sparkle(c, x, y, r, col=YE, a=1.0, bg=BG):
    if a <= .01 or r <= 1: return
    c.line([(x - r, y), (x + r, y)], col, max(2, r * .22), a, bg); c.line([(x, y - r), (x, y + r)], col, max(2, r * .22), a, bg)
    c.line([(x - r * .5, y - r * .5), (x + r * .5, y + r * .5)], col, max(2, r * .14), a * .8, bg)
    c.line([(x - r * .5, y + r * .5), (x + r * .5, y - r * .5)], col, max(2, r * .14), a * .8, bg)

def foot(c, x, y, s=1.0, a=1.0, col=LIMB, bg=BG, wig=0.0):
    """Side-view foot, toes to the right; (x, y) is the heel on the floor."""
    if a <= .01: return
    c.rr(x - 45 * s, y - 190 * s, x + 50 * s, y - 20 * s, 40 * s, col, a, bg=bg)
    c.rr(x - 55 * s, y - 75 * s, x + 200 * s, y, 36 * s, col, a, bg=bg)
    c.circ(x + 205 * s, y - 32 * s + wig, 30 * s, col, a, bg=bg)

def brain(c, x, y, s=1.0, a=1.0, glow=0.0, dim=0.0, bg=BG):
    if a <= .01: return
    if glow > .01: c.circ(x, y, 150 * s, MSG, a * glow * .25, bg=bg)
    col = mix(NUMB, dim, BRAIN) if dim > .01 else BRAIN
    for dx, dy, r in ((-60, -20, 70), (0, -50, 78), (60, -20, 72), (-30, 35, 66), (40, 35, 64)):
        c.circ(x + dx * s, y + dy * s, r * s, col, a, bg=bg)
    c.line([(x - 5 * s, y - 110 * s), (x + 5 * s, y + 80 * s)], BRAIN_D, 5 * s, a, col)
    for dx, dy in ((-70, -30), (55, -45), (-40, 40), (50, 30)):
        c.line([(x + dx * s - 25 * s, y + dy * s), (x + dx * s, y + dy * s - 15 * s), (x + dx * s + 25 * s, y + dy * s)], BRAIN_D, 4 * s, a, col)

def clamp_block(c, x, y, p, a=1.0, gap=70, bg=BG):
    """Two orange pads squeezing a cable at (x, y); p 0..1 how hard they press."""
    if a <= .01: return
    g = gap * (1 - .7 * p)
    c.rr(x - 55, y - g - 70, x + 55, y - g, 14, SQZ, a, bg=bg); c.rr(x - 55, y + g, x + 55, y + g + 70, 14, SQZ, a, bg=bg)
    if p > .3:
        for sgn in (-1, 1):
            c.arrow(x, y + sgn * (g + 150), x, y + sgn * (g + 85), SQZ, 6, a * (p - .3) / .7, head=18)

def seated_leg(c, dx=0, a=1.0, col=LIMB, ncol=NERVE, na=0.0, np_=1.0, bg=BG):
    """Seated leg in side view: thigh level, shin down, foot on the floor. Returns the nerve path."""
    hip, knee, ank = (300 + dx, 440), (860 + dx, 440), (910 + dx, 730)
    c.line([hip, knee], col, 130, a, bg); c.circ(knee[0], knee[1], 66, col, a, bg=bg)
    c.line([knee, ank], col, 100, a, bg)
    foot(c, ank[0] - 20, 815, 1.0, a, col, bg)
    path = [(hip[0], 450), (knee[0] - 30, 455), (knee[0] + 10, 500), (ank[0] - 5, 720), (ank[0] + 60, 790), (ank[0] + 200, 790)]
    nerve(c, path, a * na, np_, ncol, 10, col)
    return path

# the schematic used in the middle scenes: foot (left) -- cable -- brain (right)
CABLE = [(330, 610), (600, 585), (900, 545), (1200, 500), (1470, 450)]
VESSEL = [(330, 650), (600, 625), (900, 585), (1200, 540), (1470, 490)]
PINCH_U = .52

def schematic(c, t, a=1.0, foot_col=LIMB, brain_glow=0.0, brain_dim=0.0, vessel=0.0, bg=BG):
    foot(c, 250, 820, 1.0, a, foot_col, bg)
    brain(c, 1620, 420, 1.0, a, brain_glow, brain_dim, bg)
    if vessel > .01: c.line(VESSEL, BLOOD, 8, a * vessel * .55, bg)
    nerve(c, CABLE, a, 1.0, NERVE, 12, bg)

def pulses(c, t, a, col=MSG, n=5, speed=.35, up=True, stop=None, r=13, bg=BG, path=CABLE):
    """Dots travelling along a path; with stop set they fade out at that fraction."""
    if a <= .01: return
    for k in range(n):
        u = (t * speed + k / n) % 1
        if not up: u = 1 - u
        f = 1.0
        if stop is not None:
            if (up and u > stop) or (not up and u < stop): continue
            f = clamp((stop - u) / .08) if up else clamp((u - stop) / .08)
        x, y = along(path, u); c.circ(x, y, r, col, a * f, bg=bg)

def quiz_count(c, T, a=1.0, bg=QUIZ):
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3) * a
        c.circ(1800, 830, 64, YE, u, bg=bg); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Seated leg with 'Z z z' over the foot; the Zs are struck out; the nerve lights up and an orange squeeze pulses at the knee."""
    hl = lambda i: hl_(T, i)
    headline(c, [("What's actually ", INK), ('asleep', NERVE), ('?', INK)], sw_out(T, 1))
    headline(c, [('Not your ', INK), ('foot', OK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('A ', INK), ('squeezed', SQZ), (' nerve', NERVE)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    path = seated_leg(c, 120, 1, na=m2, np_=fd(T(2), 0, 1.2) if T(2) > -.1 else 0)
    za = 1 - m1
    for k in range(3):
        ph = (t * .5 + k / 3) % 1
        c.text(1180 + 55 * k + 30 * ph, 650 - 65 * k - 40 * ph, 'Z', 54 + 16 * k, DIM, max(za, .45 * (1 - m2)) * (.4 + .6 * math.sin(ph * math.pi)), w='Bold')
    if m1 > .01:
        c.cross(1260, 560, 120, PK, m1 * (1 - m2))
        c.check(1330, 760, 50, OK, m1, fd(T(1), .5, .5))
        tag(c, 1480, 760, 'foot is fine', OK, m1 * fd(T(1), .7), size=30)
    if m2 > .01:
        kx, ky = 980, 470
        c.circ(kx, ky, 60 + 14 * math.sin(t * 6), SQZ, m2 * .35); c.circ(kx, ky, 26, SQZ, m2)
        tag(c, 980, 320, 'squeezed here', SQZ, m2 * fd(T(2), 1.0), size=32)

def s_wires(c, T, t):
    """Foot -- cable -- brain. Cyan messages run up when the foot touches the floor; green ones run down to the muscles."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Nerves are ', INK), ('cables', NERVE)], sw_out(T, 1))
    headline(c, [('Touch', MSG), (': a message goes up', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Orders', OK), (' come back down', INK)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    foot(c, 250, 820, 1.0, 1, LIMB, wig=-10 * abs(math.sin(t * 5)) * m2)
    brain(c, 1620, 420, 1.0, 1, glow=m1 * (1 - m2) * (.6 + .4 * math.sin(t * 5)))
    nerve(c, CABLE, 1, fd(T(0), .2, 1.4) if T(0) > -.1 else 1)
    c.rr(120, 830, 560, 860, 10, (60, 66, 100), 1)
    if m1 > .01: pulses(c, t, m1 * (1 - m2), MSG, 5, .45, True)
    if m2 > .01:
        pulses(c, t, m2, OK, 5, .45, False)
        tag(c, 470, 470, 'move', OK, m2 * fd(T(2), .8), size=32)
    if m1 > .01:
        tag(c, 620, 760, 'floor!', MSG, m1 * (1 - m2), size=32)

def s_squeeze(c, T, t):
    """Crossed legs press on the knee; a close-up shows the nerve and a small red vessel pinched by orange pads."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Cross your legs for a ', INK), ('while', SQZ)], sw_out(T, 1), size=80)
    headline(c, [('Pressure ', SQZ), ('behind or beside the knee', INK)], sw_in(T, 1) * sw_out(T, 2), size=72)
    headline(c, [('It squeezes the ', INK), ('nerve', NERVE), (' and its ', INK), ('blood', BLOOD)], sw_in(T, 2), size=76)
    m1 = hl(1); m2 = hl(2)
    seated_leg(c, -80, 1, na=m1, np_=1)
    over = fd(T(0), .3, .8) if T(0) > -.1 else 1
    c.line([(420, 290 - 60 * (1 - over)), (1010, 380 - 60 * (1 - over))], LIMB2, 120, over)
    c.circ(1010, 380 - 60 * (1 - over), 60, LIMB2, over)
    if m1 > .01:
        for k in (-1, 0, 1):
            c.arrow(780 + 70 * k, 300, 780 + 70 * k, 360 + 6 * math.sin(t * 6), SQZ, 7, m1, head=18)
        c.circ(790, 455, 22, SQZ, m1)
    if m2 > .01:
        cx, cy, R = 1480, 520, 250
        c.line([(810, 455), (cx - R * .9, cy - R * .4)], DIM, 3, m2 * .7)
        c.circ(cx, cy, R, DARK, m2, outline=SQZ, ow=4)
        p = fd(T(2), .6, 1.0)
        for yy, col, w0 in ((cy - 30, NERVE, 26), (cy + 45, BLOOD, 16)):
            for xx in range(int(cx - R + 30), int(cx + R - 30), 6):
                pin = math.exp(-((xx - cx) / 95) ** 2) * p
                c.circ(xx, yy, w0 / 2 * (1 - .65 * pin), col, m2, bg=DARK)
        clamp_block(c, cx, cy + 8, p, m2, gap=80, bg=DARK)
        c.text(cx - 170, cy - 85, 'nerve', 30, NERVE, m2 * fd(T(2), .4), w='Bold', bg=DARK)
        c.text(cx + 160, cy + 105, 'blood', 30, BLOOD, m2 * fd(T(2), .4), w='Bold', bg=DARK)

def s_numb(c, T, t):
    """Blood dots stop at the pinch; messages from the foot die there; the foot turns grey and the brain dims."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Nerves need ', INK), ('oxygen', BLOOD)], sw_out(T, 1))
    headline(c, [('Starved, it goes ', INK), ('quiet', NUMB)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Your foot feels ', INK), ('numb', NUMB)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    fcol = mix(NUMB, m2, LIMB) if m2 > .01 else LIMB
    schematic(c, t, 1, fcol, 0, brain_dim=m1 * .7, vessel=1)
    pulses(c, t, 1, BLOOD, 7, .3, False, stop=None if T(0) < .8 else PINCH_U + .04, r=10, path=VESSEL)
    px, py = along(CABLE, PINCH_U)
    clamp_block(c, px, py + 20, 1, 1)
    if m1 > .01:
        pulses(c, t, m1, MSG, 4, .4, True, stop=PINCH_U)
        c.text(px, py - 160, '...', 60, NUMB, m1 * (.5 + .5 * math.sin(t * 3)), w='Bold')
    if m2 > .01:
        tag(c, 250, 480, 'numb', NUMB, m2, size=36)
        tag(c, 1620, 640, 'no news from the foot', NUMB, m2 * fd(T(2), .8), size=28)

def s_quiz(c, T, t):
    """Mid-video question with a countdown: why does it tingle?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Why does it ', INK), ('tingle', NERVE), ('?', INK)], 1, bg=QUIZ)
    foot(c, 760, 760, 1.3, fd(t, .3), NUMB, QUIZ)
    for k in range(6):
        ph = (t * .7 + k / 6) % 1
        sparkle(c, 760 + 260 * ((k * 37) % 100) / 100, 470 + 260 * ((k * 53) % 100) / 100, 20 * math.sin(ph * math.pi), YE, fd(t, .8), QUIZ)
    c.text(1250, 560, '?', 200, YE, fd(t, 1.0) * (.75 + .25 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    quiz_count(c, T)

def s_tingle(c, T, t):
    """Pads lift, blood flows through; random yellow bursts start at the old pinch and run to the brain; the foot sparkles."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Move: ', INK), ('blood', BLOOD), (' flows back', INK)], sw_out(T, 1))
    headline(c, [('The nerve fires ', INK), ('on its own', NERVE)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Brain: "it\'s the ', INK), ('foot', YE), ('!"', INK)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    fcol = mix(NUMB, 1 - fd(T(2), 1.0), LIMB) if T(2) > -.1 else NUMB
    schematic(c, t, 1, fcol, brain_glow=m1 * (.5 + .5 * abs(math.sin(t * 7))), vessel=1)
    rel = fd(T(0), .3, .8) if T(0) > -.1 else 0
    px, py = along(CABLE, PINCH_U)
    if rel < .99:
        c.rr(px - 55, py - 150 - 200 * rel, px + 55, py - 80 - 200 * rel, 14, SQZ, 1 - rel)
        c.rr(px - 55, py + 120 + 200 * rel, px + 55, py + 190 + 200 * rel, 14, SQZ, 1 - rel)
    pulses(c, t, 1, BLOOD, 8, .35, False, r=10, path=VESSEL)
    if m1 > .01:
        rng_k = int(t * 3)
        for k in range(6):
            ph = (t * 1.1 + k / 6 + (rng_k * 7 + k * 13) % 5 * .03) % 1
            u = PINCH_U + (1 - PINCH_U) * ph
            x, y = along(CABLE, u)
            sparkle(c, x, y, 24 + 8 * math.sin(t * 9 + k), YE, m1 * (1 - ph * .4))
        sparkle(c, px, py, 30 + 10 * math.sin(t * 11), YE, m1)
        tag(c, px, py + 190, 'nobody touched anything', NERVE, m1 * fd(T(1), 1.2) * (1 - m2), size=28)
    if m2 > .01:
        c.arrow(1450, 640, 520, 760, MSG, 5, m2 * .8, head=22)
        for k in range(9):
            sx = 210 + ((k * 47) % 100) * 2.3; sy = 640 + ((k * 71) % 100) * 1.6
            sparkle(c, sx, sy, 14 + 8 * abs(math.sin(t * 6 + k * 1.7)), YE, m2)
        tag(c, 330, 470, 'pins and needles', YE, m2 * fd(T(2), 1.4), size=32)

def arm(c, a=1.0, zing=0.0, hit=0.0, t=0.0, bg=BG):
    """Side-view bent arm: shoulder left, elbow low, hand up-right; the yellow nerve runs past the elbow to two fingers."""
    sh, el, wr = (380, 330), (840, 650), (1330, 450)
    c.line([sh, el], LIMB, 120, a, bg); c.circ(el[0], el[1], 64, LIMB, a, bg=bg)
    c.line([el, wr], LIMB, 95, a, bg); c.circ(wr[0] + 50, wr[1] - 25, 85, LIMB, a, bg=bg)
    fingers = [(1500, 300), (1560, 345), (1595, 405), (1600, 470)]
    for k, (fx, fy) in enumerate(fingers):
        c.line([(wr[0] + 50, wr[1] - 25), (fx, fy)], LIMB, 40, a, bg); c.circ(fx, fy, 20, LIMB, a, bg=bg)
    npath = [(400, 360), (790, 690), (870, 712), (1300, 490), (1460, 450)]
    nerve(c, npath, a, 1.0, NERVE, 9, LIMB)
    c.line([(1460, 450), (1595, 405)], NERVE, 6, a, LIMB); c.line([(1460, 450), (1600, 470)], NERVE, 6, a, LIMB)
    if hit > .01:
        sparkle(c, 830, 730, 60 * hit, INK, hit); c.circ(830, 730, 90 * hit, None, hit, outline=PK, ow=6)
    if zing > .01:
        for (fx, fy) in fingers[2:]:
            c.circ(fx, fy, 36 + 8 * math.sin(t * 10), None, zing, outline=YE, ow=5)
            sparkle(c, fx + 55, fy, 26 + 6 * math.sin(t * 12), YE, zing)
    return npath

def s_funny(c, T, t):
    """Funny bone: the nerve at the elbow under thin skin; a knock there is felt in the ring and little fingers."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Your ', INK), ('funny bone', NERVE)], sw_out(T, 1))
    headline(c, [("It's a ", INK), ('nerve', NERVE), (', under thin skin', INK)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Hit the elbow, feel the ', INK), ('fingers', YE)], sw_in(T, 2), size=80)
    m1 = hl(1); m2 = hl(2)
    hit = (1 - fd(T(2), .4, .6)) * fd(T(2), 0, .15) if T(2) > -.1 else 0
    path = arm(c, 1, zing=fd(T(2), .5, .4) if T(2) > -.1 else 0, hit=hit, t=t)
    if m1 > .01:
        c.circ(830, 712, 44 + 8 * math.sin(t * 5), None, m1, outline=NERVE, ow=5)
        tag(c, 700, 830, 'thin skin, little padding', NERVE, m1 * fd(T(1), .6) * (1 - m2), size=28)
    if m2 > .01:
        c.arrow(900, 740, 1440, 520, YE, 5, m2 * fd(T(2), .4) * .8, head=20)
        tag(c, 1640, 600, 'ring + little finger', YE, m2 * fd(T(2), 1.0), size=28)

def s_after(c, T, t):
    """A timer for 'a few minutes'; a foot that can't feel the floor; a calendar with repeat marks and a doctor's clipboard."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Gone in a ', INK), ('few minutes', OK)], sw_out(T, 1))
    headline(c, [('Take a moment', INK), (' before you walk', DIM)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Keeps coming back? ', INK), ('See a doctor', OK)], sw_in(T, 2), size=80)
    m1 = hl(1); m2 = hl(2)
    a0 = 1 - m1
    if a0 > .01:
        c.circ(960, 520, 200, CARD, a0, outline=(60, 70, 120), ow=6)
        sw = fd(T(0), .2, 3.0) if T(0) > -.1 else 0
        for k in range(48):
            if k / 48 > sw: break
            ang = -math.pi / 2 + 2 * math.pi * k / 48
            c.line([(960 + 165 * math.cos(ang), 520 + 165 * math.sin(ang)), (960 + 190 * math.cos(ang), 520 + 190 * math.sin(ang))], OK, 8, a0, CARD)
        c.text(960, 520, 'min', 60, INK, a0, w='Bold', bg=CARD)
        foot(c, 1350, 760, .8, a0, LIMB)
        for k in range(5):
            sparkle(c, 1360 + k * 40, 600 + (k % 2) * 40, 14 * (1 - sw), YE, a0)
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        foot(c, 860, 790, 1.2, a, NUMB, wig=6 * math.sin(t * 3))
        c.rr(560, 800, 1400, 830, 10, (60, 66, 100), a)
        for k in range(8):
            c.circ(700 + k * 70, 860, 5, DIM, a * (.4 + .6 * abs(math.sin(t * 2 + k))))
        tag(c, 1320, 560, "can't feel the floor", NUMB, a * fd(T(1), .6), size=30)
    if m2 > .01:
        c.rr(470, 330, 960, 800, 24, CARD, m2, outline=(60, 70, 120), ow=4)
        c.rr(470, 330, 960, 400, 24, PK, m2, bg=CARD)
        for r_ in range(4):
            for q in range(5):
                x, y = 530 + q * 92, 450 + r_ * 85
                c.rr(x - 30, y - 28, x + 30, y + 28, 8, (40, 48, 90), m2, bg=CARD)
                if (r_ * 5 + q) in (2, 6, 9, 13, 17):
                    sparkle(c, x, y, 18, YE, m2 * fd(T(2), .3 + (r_ * 5 + q) * .05), (40, 48, 90))
        c.rr(1150, 320, 1530, 800, 24, CARD, m2, outline=OK, ow=4)
        c.rr(1260, 295, 1420, 345, 14, (150, 160, 190), m2)
        c.rr(1310, 420, 1370, 600, 10, OK, m2, bg=CARD); c.rr(1250, 480, 1430, 540, 10, OK, m2, bg=CARD)
        for k in range(3): c.line([(1220, 660 + k * 40), (1460, 660 + k * 40)], DIM, 6, m2, CARD)

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'A squeezed', 'nerve, not a', 'sleeping foot', SQZ),
            (2, 'No blood,', 'no messages:', 'numb', NUMB),
            (3, 'Pressure off:', 'random signals', '= pins and needles', YE))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.line([(x - 200, 440 + dy), (x + 200, 440 + dy)], NERVE, 14, a, CARD)
            c.rr(x - 35, 360 + dy, x + 35, 415 + dy, 10, SQZ, a, bg=CARD); c.rr(x - 35, 465 + dy, x + 35, 520 + dy, 10, SQZ, a, bg=CARD)
        elif ln == 2:
            foot(c, x - 90, 530 + dy, .7, a, NUMB, CARD)
            c.text(x + 130, 430 + dy, '...', 54, NUMB, a, w='Bold', bg=CARD)
        else:
            foot(c, x - 90, 530 + dy, .7, a, LIMB, CARD)
            for k in range(6):
                sparkle(c, x - 110 + ((k * 47) % 100) * 2.2, 400 + ((k * 71) % 100) * 1.1, 12 + 6 * abs(math.sin(t * 6 + k)), YE, a, CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big numb-blue foot with a glowing nerve, an orange pinch on it and yellow sparkles; clear of the bottom-right corner."""
    foot(c, 1380, 860, 1.9, 1, LIMB)
    path = [(1400, 120), (1400, 560), (1460, 760), (1700, 790)]
    nerve(c, path, 1, 1.0, NERVE, 16, LIMB)
    c.rr(1330, 240, 1470, 300, 14, SQZ, 1); c.rr(1330, 400, 1470, 460, 14, SQZ, 1)
    for k, (x, y, r) in enumerate(((1250, 560, 34), (1560, 640, 40), (1720, 560, 30), (1290, 760, 30), (1640, 450, 26))):
        sparkle(c, x, y, r, YE, 1)

SCENES = [
 ('ASLEEP?', ["Your foot fell asleep. But what, exactly, is asleep?",
              "Not your foot. Your foot is fine.",
              "It's a nerve. And the trouble usually starts somewhere else, higher up your leg."], s_hook),
 ('THE CABLES', ["Your nerves work like cables, running from your foot all the way up to your brain.",
                 "Step on the floor, and a message races up the cable. That's how you feel it.",
                 "Messages also run the other way, telling the muscles in your foot what to do."], s_wires),
 ('THE SQUEEZE', ["Now cross your legs, or sit on one, for a long time.",
                  "One spot gets pressed hard, often behind or beside the knee, where a big nerve for your lower leg passes.",
                  "That pressure squeezes the nerve, and the tiny blood vessels that feed it."], s_squeeze),
 ('NUMB', ["A nerve needs a steady supply of blood and oxygen to keep sending messages.",
           "Starved at the squeeze, it goes quiet. Messages from your foot stop getting through.",
           "So your foot feels numb and heavy, as if it isn't yours. Your foot didn't stop working. The cable did."], s_numb),
 ('QUICK QUESTION', ["Quick question. When you finally move, why does it tingle, instead of just feeling normal again?"], s_quiz),
 ('PINS AND NEEDLES', ["When you move, the pressure lifts, and blood flows back to the nerve.",
                       "But as it recovers, the nerve fires off messages on its own, in random bursts. Nobody touched anything.",
                       "Your brain can't tell the difference. It reads every message as coming from your foot. So you feel pins and needles."], s_tingle),
 ('FUNNY BONE', ["You already know this trick. Bump your funny bone.",
                 "It isn't a bone at all. It's a nerve at your elbow, with only a thin layer of skin over it.",
                 "You hit your elbow, but the zing shoots into your ring and little fingers. Your brain blames the place the nerve comes from."], s_funny),
 ('AFTERWARDS', ["The tingling usually fades within a few minutes.",
                 "Until then, a numb foot can't feel the floor properly, so take a moment before you walk on it.",
                 "But tingling that keeps coming back, or starts for no clear reason, is worth showing a doctor."], s_after),
 ('RECAP', ["Three things to remember.",
            "One: when your foot falls asleep, it's a squeezed nerve, not a sleeping foot.",
            "Two: cut off from its blood supply, the nerve goes quiet, so your foot feels numb.",
            "Three: when the pressure lifts, the nerve fires random messages, and your brain feels them as pins and needles.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [("What's ", INK), ('asleep', NERVE), ('?', INK)], sw_out(T, 1), size=88)
    headline(c, [('Not your foot. A ', INK), ('nerve', NERVE)], sw_in(T, 1), size=84)
    m1 = hl(1)
    seated_leg(c, 120, 1, na=m1, np_=fd(T(1), 0, 1.0) if T(1) > -.1 else 0)
    for k in range(3):
        ph = (t * .5 + k / 3) % 1
        c.text(1260 + 60 * k + 30 * ph, 640 - 70 * k - 40 * ph, 'Z', 54 + 16 * k, DIM, (1 - m1) * (.4 + .6 * math.sin(ph * math.pi)), w='Bold')
    if m1 > .01:
        c.circ(980, 470, 60 + 14 * math.sin(t * 6), SQZ, m1 * .35); c.circ(980, 470, 26, SQZ, m1)

def short_squeeze(c, T, t):
    s_squeeze(c, lambda i: (T(0) + 6 if i == 0 else (T(0) + 1.5 if i == 1 else (T(0) - .01 if i == 2 else -99))), t)

def short_numb(c, T, t):
    s_numb(c, lambda i: (T(0) + 6 if i == 0 else (T(0) + .01 if i == 1 else (T(0) - 2.2 if i == 2 else -99))), t)

def short_tingle(c, T, t):
    s_tingle(c, lambda i: (T(0) + 5 if i == 0 else (T(0) - 1.8 if i == 1 else (T(2) if i == 2 else -99))), t)

SHORT_SCENES = [
 ('THE QUESTION', ["When your foot falls asleep, what's actually asleep?",
                   "Not your foot. A nerve, usually squeezed higher up your leg."], short_hook),
 ('THE SQUEEZE', ["Cross your legs or sit on one, and the pressure squeezes that nerve, and the tiny blood vessels that feed it."], short_squeeze),
 ('NUMB', ["Starved of blood, the nerve goes quiet. Messages from your foot stop getting through,", "so it feels numb, almost like it isn't yours."], short_numb),
 ('PINS AND NEEDLES', ["When you move, blood flows back, and the recovering nerve fires random messages on its own.", "Nobody touched anything.",
                       "Your brain reads them as coming from your foot. That's the pins and needles."], short_tingle),
 ('SO', ["So your foot was never asleep.",
         "A squeezed nerve was waking up."], card("Not your foot.", "A nerve waking up.", size=84)),
]
SHORT_HITS = [(4, 1, 0.0)]
