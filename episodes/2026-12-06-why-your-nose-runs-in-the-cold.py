"""Episode: Why Your Nose Runs in the Cold (It's Not a Cold): the nose warms and wets every breath; cold air holds little water;
a nerve reflex makes extra thin fluid; warm breath condenses on the cold nose tip; 'skier's nose' is common and normal."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why Your Nose Runs in the Cold'               # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Why does your nose run in the cold?'           # headline on the vertical Short
HITS = [(0, 2, 0.0), (5, 0, 0.0)]                            # "You're not getting sick", "The air you breathe out"
THUMB = ['COLD AIR.', 'RUNNY NOSE.', "IT'S WORKING."]
THUMB_COLS = [CY, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.3, (4, 0): 3.4, (5, 0): 0.6, (2, 0): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 7.4                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'zero degrees': '0 °C', 'forty-four': '44'}

# Colour code kept in every scene:
# cold outside air cyan, warm breath orange, water blue, nerve signals yellow, the nose skin tone.
COLD = CY; WARM = (255, 150, 80); WATER = (110, 170, 255); NERVE = YE; SKIN = (226, 168, 140); SKIN_D = (150, 100, 92)
QUIZ = (24, 52, 58); DARK = (20, 22, 38); CAV = (70, 40, 58); LINING = (200, 110, 120); GLASS = (36, 52, 84)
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

def lerpc(c0, c1, u):
    return tuple(int(c0[k] + (c1[k] - c0[k]) * clamp(u)) for k in range(3))

FACE = [(-220, -250), (-40, -275), (55, -245), (88, -175), (86, -120), (104, -80), (140, -20), (168, 30), (160, 48),
        (132, 56), (104, 58), (100, 74), (110, 104), (96, 124), (108, 152), (86, 178), (96, 222), (48, 262), (-56, 262),
        (-74, 330), (-210, 330), (-246, 120), (-258, -90)]
AIRWAY = [(136, 50), (70, 36), (-10, 24), (-84, 34), (-118, 84), (-128, 200), (-136, 330)]

def fpt(x, y, s, px, py): return (x + px * s, y + py * s)

def face(c, x, y, s=1.0, a=1.0, bg=BG, cavity=False, tip_cold=0.0):
    """Side profile facing right. cavity=True draws the nasal airway as a channel. tip_cold tints the nose tip cyan."""
    if a <= .01: return
    poly(c, [fpt(x, y, s, px, py) for px, py in FACE], SKIN, a, bg)
    # eye and brow
    c.circ(*fpt(x, y, s, 30, -150), 9 * s, DARK, a, bg=SKIN)
    c.line([fpt(x, y, s, 8, -182), fpt(x, y, s, 62, -186)], SKIN_D, max(3, 6 * s), a, SKIN)
    # nostril
    c.circ(*fpt(x, y, s, 128, 48), 8 * s, SKIN_D, a, bg=SKIN)
    if tip_cold > .01:
        c.circ(*fpt(x, y, s, 150, 24), 26 * s, COLD, a * .55 * tip_cold, bg=SKIN)
    if cavity:
        pts = [fpt(x, y, s, px, py) for px, py in AIRWAY]
        c.line(pts, CAV, int(34 * s), a, SKIN)
        c.line(pts, LINING, int(6 * s), a * .0 + 0, SKIN)

def airway_pt(x, y, s, u):
    """Point along the airway, u in [0, 1] from nostril to the bottom of the throat."""
    pts = [fpt(x, y, s, px, py) for px, py in AIRWAY]
    L = [math.hypot(pts[k + 1][0] - pts[k][0], pts[k + 1][1] - pts[k][1]) for k in range(len(pts) - 1)]
    d = clamp(u) * sum(L)
    for k, l in enumerate(L):
        if d <= l or k == len(L) - 1:
            f = d / max(1, l); return (pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f)
        d -= l

def drop(c, x, y, r, col=WATER, a=1.0, bg=BG):
    """A water drop (round bottom, pointed top)."""
    if a <= .01: return
    poly(c, [(x - r * .82, y - r * .25), (x, y - r * 2.1), (x + r * .82, y - r * .25)], col, a, bg)
    c.circ(x, y, r, col, a, bg=bg)
    c.circ(x - r * .35, y - r * .3, r * .28, mix(INK, .6, col), a, bg=col)

def flake(c, x, y, r, a=1.0, bg=BG):
    if a <= .01: return
    for k in range(3):
        th = k * math.pi / 3
        c.line([(x - r * math.cos(th), y - r * math.sin(th)), (x + r * math.cos(th), y + r * math.sin(th))], INK, 3, a * .8, bg)

def snow(c, t, a=1.0, x0=0, x1=1920, n=26, bg=BG):
    for k in range(n):
        fx = x0 + ((k * 373) % (x1 - x0)) + 18 * math.sin(t * .8 + k)
        fy = 140 + ((k * 211 + t * 60 * (1 + (k % 3) * .3)) % 720)
        flake(c, fx, fy, 7 + (k % 3) * 3, a * .7, bg)

def window(c, x0, y0, x1, y1, fog=0.0, a=1.0, fx=None, fy=None):
    """A window pane; fog (0..1) grows as a pale patch with little drops."""
    if a <= .01: return
    c.rr(x0 - 18, y0 - 18, x1 + 18, y1 + 18, 14, (90, 96, 130), a)
    c.rr(x0, y0, x1, y1, 6, GLASS, a, bg=(90, 96, 130))
    c.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], (90, 96, 130), 12, a, GLASS)
    c.line([(x0 + 40, y0 + 50), (x0 + 120, y0 + 130)], (70, 90, 130), 6, a, GLASS)
    if fog > .01:
        fx = fx or (x0 + x1) / 2; fy = fy or (y0 + y1) / 2
        r = 150 * fog
        c.circ(fx, fy, r, (150, 165, 195), a * .55, bg=GLASS)
        c.circ(fx, fy, r * .7, (175, 188, 215), a * .5, bg=(110, 125, 160))
        for k in range(14):
            ang = k * 2.4; rr = r * .25 + (k * 37 % 100) / 100 * r * .7
            c.circ(fx + rr * math.cos(ang), fy + rr * math.sin(ang), 4 + k % 3, WATER, a * fog, bg=(150, 165, 195))

def puff(c, x, y, r, col, a, bg=BG):
    if a <= .05: return
    a = clamp(a * 4.0)   # faint puffs looked brown on the dark background; keep them bright and fade late
    for dx, dy, k in ((0, 0, 1), (r * .6, -r * .3, .75), (r * 1.1, r * .1, .6)):
        c.circ(x + dx, y + dy, r * k, col, a, bg=bg)

def panel(c, x0, y0, x1, y1, a, col, bg=BG):
    c.rr(x0, y0, x1, y1, 28, CARD, a, outline=col, ow=4, bg=bg)

def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def lungs(c, x, y, s, a, col=PK, bg=BG):
    if a <= .01: return
    c.line([(x, y - 70 * s), (x, y - 10 * s)], col, int(10 * s), a, bg)
    for sg in (-1, 1):
        c.rr(x + sg * 14 * s - (70 * s if sg < 0 else 0), y - 20 * s, x + sg * 14 * s + (70 * s if sg > 0 else 0), y + 110 * s, 34 * s, col, a * .85, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: a face breathes on a cold window and it fogs. Then snow, and a drip forms at the nose."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Breathe on a ', INK), ('cold window', COLD)], sw_out(T, 1))
    headline(c, [('Cold morning: your nose ', INK), ('runs', WATER)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [("Not sick. Your nose is ", INK), ('working', YE)], sw_in(T, 2), size=80)
    fog = clamp(t / 2.0) * (1 - .5 * hl(1))
    window(c, 1060, 300, 1640, 820, fog, 1, fx=1240, fy=520)
    face(c, 620, 560, 1.0, 1)
    # breath puffs travel from the mouth/nose toward the glass
    for k in range(3):
        ph = ((t * .7 + k / 3) % 1)
        puff(c, 790 + ph * 360, 520 + 10 * math.sin(k + t), 18 + 20 * ph, WARM, (1 - ph) * .6 * (1 - hl(1)))
    m1 = hl(1)
    if m1 > .01:
        snow(c, t, m1, 160, 1000)
        d = fd(T(1), 1.2, 1.0) if T(1) > -.1 else 0
        yy = 640 + 120 * clamp((T(1) - 2.4) / .8) ** 2 if T(1) > 2.4 else 640
        drop(c, 748, 598 + 42 * d if T(1) < 2.4 else yy, 9 + 5 * d, WATER, m1 * d)
    m2 = hl(2)
    if m2 > .01:
        tag(c, 1350, 880 - 60, 'two jobs at once', YE, m2)

def s_aircon(c, T, t):
    """Cross-section: cold air enters, warms and gets wet along the airway, and reaches the lungs."""
    hl = lambda i: hl_(T, i)
    headline(c, [('In through ', INK), ('your nose', SKIN)], sw_out(T, 1))
    headline(c, [('Warmed up, ', WARM), ('wetted', WATER), (' on the way', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Your lungs want it ', INK), ('warm and moist', WARM)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('The water comes from ', INK), ('your nose', WATER)], sw_in(T, 3))
    x, y, s = 560, 520, 1.1
    face(c, x, y, s, 1, cavity=True)
    # incoming cold air outside the nostril
    for k in range(4):
        ph = ((t * .5 + k / 4) % 1)
        c.circ(x + 340 * s - ph * 160, y + 50 * s + (k - 1.5) * 12, 9, COLD, .9 * (1 - ph * .3))
    # particles moving along the airway, colour changing cold -> warm
    for k in range(9):
        u = ((t * .22 + k / 9) % 1)
        px, py = airway_pt(x, y, s, u)
        col = lerpc(COLD, WARM, u * 1.6 * (.25 + .75 * hl(1)))
        c.circ(px, py, 9, col, 1, bg=CAV)
        if hl(3) > .01 and .1 < u < .6 and k % 2 == 0:
            c.circ(px + 14, py - 12, 5, WATER, hl(3), bg=CAV)
    m1 = hl(1)
    if m1 > .01:
        tag(c, 1380, 330, 'in: cold, dry', COLD, m1)
        c.arrow(1380, 380, 1380, 470, DIM, 5, m1, head=18)
        tag(c, 1380, 520, 'back of the nose:', INK, m1 * fd(T(1), .8), size=32)
        tag(c, 1380, 600, 'warm, ~100% humidity', WARM, m1 * fd(T(1), 1.2))
    m2 = hl(2)
    if m2 > .01:
        lungs(c, 1380, 740, .8, m2)
        c.check(1520, 760, 34, GR, m2, 1)
    m3 = hl(3)
    if m3 > .01:
        for k in range(6):
            drop(c, x - 60 * s + k * 34, y + 2 * s - 40 + 6 * math.sin(t * 3 + k), 7, WATER, m3 * fd(T(3), .1 * k))
        tag(c, 960, 380, 'wet lining', WATER, m3)
        c.arrow(900, 420, x + 110, y - 30, WATER, 5, m3, head=16)

def jar(c, x, y, w, h, n, cap, a, col, label, sub, hi_from=None, hi_col=YE):
    """A box of air with n water dots in a grid (one dot ~ 1 g). Dots from index hi_from on are drawn in hi_col."""
    if a <= .01: return
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 22, CARD, a, outline=col, ow=4)
    cols = 6; pitch = (w - 60) / cols
    for k in range(n):
        r_, q = divmod(k, cols)
        px = x - w / 2 + 30 + pitch * (q + .5); py = y + h / 2 - 30 - pitch * (r_ + .5)
        cc = hi_col if (hi_from is not None and k >= hi_from) else WATER
        c.circ(px, py, pitch * .32, cc, a * fd(cap, k * .02, .3), bg=CARD)
    c.text(x, y - h / 2 - 50, label, 46, col, a, w='Bold')
    c.text(x, y + h / 2 + 40, sub, 34, INK, a, w='Medium')

def s_dry(c, T, t):
    """Two boxes of air, one cubic metre each: freezing air holds at most ~5 g of water, body-temperature air ~44 g."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Cold air holds ', INK), ('very little water', COLD)], sw_out(T, 3), size=80)
    headline(c, [('Your nose adds ', INK), ('almost all of it', YE)], sw_in(T, 3), size=80)
    m0 = hl(0)
    snow(c, t, .5 * m0, 120, 700, n=10)
    jar(c, 520, 560, 330, 420, 5, T(1) if T(1) > -.1 else -9, max(.35, hl(1)), COLD, '0 °C air', 'at most ~5 g of water')
    m2 = hl(2)
    jar(c, 1300, 560, 330, 420, 44, T(2) if T(2) > -.1 else -9, max(.35, m2), WARM, '37 °C air', 'up to ~44 g of water',
        hi_from=5 if hl(3) > .01 else None)
    if m2 > .01:
        c.text(910, 560, '≈ 9×', 70, YE, m2 * fd(T(2), 1.0), w='Bold')
    c.text(910, 860, 'per cubic metre of air, fully saturated', 30, DIM, max(.35, hl(1)), w='Medium')
    m3 = hl(3)
    if m3 > .01:
        c.arrow(1660, 470, 1500, 470, YE, 5, m3, head=16)
        c.text(1680, 450, 'from', 32, YE, m3, 'lm', 'Bold')
        c.text(1680, 492, 'your nose', 32, YE, m3, 'lm', 'Bold')

def s_reflex(c, T, t):
    """Close-up of the nose lining: cold air hits nerves, a yellow signal runs to the glands, they pour out thin fluid; extra drips out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Cold air sets off ', INK), ('nerves', NERVE)], sw_out(T, 1))
    headline(c, [('Signal: ', INK), ('make more fluid', WATER)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Thin and ', INK), ('watery', WATER), (', not thick', INK)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Too much? It ', INK), ('drips out', WATER)], sw_in(T, 3))
    # the lining as a band across the frame, airway above it
    c.rr(140, 300, 1500, 470, 20, CAV, 1)
    c.rr(140, 470, 1500, 640, 0, LINING, 1)
    c.text(240, 330, 'inside the nose', 30, DIM, 1, 'lm', 'Medium', bg=CAV)
    # cold air moving left through the airway
    for k in range(7):
        ph = ((t * .45 + k / 7) % 1)
        c.circ(1460 - ph * 1260, 385 + (k % 3 - 1) * 26, 10, COLD, .9, bg=CAV)
    # glands: cups in the lining
    gx = [330, 600, 870, 1140]
    for k, x in enumerate(gx):
        c.rr(x - 44, 520, x + 44, 610, 30, (150, 70, 90), 1, bg=LINING)
    # nerve: yellow line under the lining, branching to each gland
    m0 = hl(0)
    c.line([(200, 700), (1400, 700)], NERVE, 6, .3 + .7 * m0)
    for x in gx: c.line([(x, 700), (x, 612)], NERVE, 4, .3 + .7 * m0, bg=BG)
    if m0 > .01:
        p = ((T(0) * .5) % 1)
        c.circ(200 + 1200 * p, 700, 14, NERVE, m0)
    m1 = hl(1)
    if m1 > .01:
        for k, x in enumerate(gx):
            for j in range(3):
                ph = ((t * .9 + j / 3 + k * .2) % 1)
                drop(c, x, 515 - ph * 90, 9, WATER, m1 * (1 - ph * .5), bg=CAV if ph > .4 else LINING)
        panel(c, 1560, 300, 1850, 640, m1, NERVE)
        c.text(1705, 360, 'same kind', 32, INK, m1, w='Medium', bg=CARD)
        c.text(1705, 400, 'of signal as', 32, INK, m1, w='Medium', bg=CARD)
        c.circ(1705, 490, 52, (60, 66, 100), m1, bg=CARD)
        c.circ(1705, 490, 34, WARM, m1, bg=(60, 66, 100))
        c.text(1705, 590, 'mouth watering', 30, NERVE, m1, w='Bold', bg=CARD)
    m2 = hl(2)
    if m2 > .01:
        tag(c, 820, 820, 'thin fluid: it adds moisture to the air', WATER, m2, size=34)
    m3 = hl(3)
    if m3 > .01:
        # the airway end on the left is the nostril; fluid gathers and a drop falls
        c.rr(140, 300, 200, 640, 10, SKIN, m3)
        yy = 470 + (((T(3) - .5) % 1.6) / 1.6) ** 2 * 300 if T(3) > .5 else 470
        drop(c, 172, yy, 14, WATER, m3)

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a teal-dark pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Which adds water to your ', INK), ('nose tip', COLD), ('?', INK)], 1, bg=QUIZ, size=70)
    for k, txt in enumerate(('A   The air you breathe in', 'B   The air you breathe out')):
        u = fd(t, .8 + .4 * k)
        c.rr(150, 320 + k * 200, 1050, 460 + k * 200, 26, (40, 80, 88), u, outline=(100, 170, 175), ow=3, bg=QUIZ)
        c.text(200, 390 + k * 200, txt, 54, INK, u, 'lm', 'Bold', bg=(40, 80, 88))
    face(c, 1380, 560, .8, fd(t, .5), bg=QUIZ, tip_cold=1)
    ph = (t * .6) % 1
    c.circ(1520 + ph * 160, 600, 8, COLD, fd(t, .5) * (1 - ph), bg=QUIZ)
    puff(c, 1500 + ph * 140, 640, 14 + 10 * ph, WARM, fd(t, .5) * (1 - ph) * .7, bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1700, 790, 80, YE, u, bg=QUIZ); c.text(1700, 790, str(k) if k else '?', 76, DARK, u, w='Bold', bg=YE)

def s_condense(c, T, t):
    """Warm, wet breath leaves through the nostril, passes the cold nose tip, and some vapour turns to drops; outside, a little cloud."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's B: the air you ", INK), ('breathe out', WARM)], sw_out(T, 1), size=80)
    headline(c, [('Your breath: ', INK), ('warm and wet', WARM)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Your nose tip: ', INK), ('cold', COLD)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Vapour turns back into ', INK), ('water', WATER)], sw_in(T, 3) * sw_out(T, 4), size=80)
    headline(c, [('The same as your ', INK), ('visible breath', INK)], sw_in(T, 4))
    x, y, s = 520, 540, 1.15
    face(c, x, y, s, 1, cavity=True, tip_cold=max(hl(2), .3))
    # breath particles going OUT along the airway (reverse direction), orange
    for k in range(8):
        u = 1 - ((t * .25 + k / 8) % 1)
        px, py = airway_pt(x, y, s, u)
        c.circ(px, py, 9, WARM, .5 + .5 * hl(1), bg=CAV)
    m2 = hl(2)
    if m2 > .01:
        tx, ty = fpt(x, y, s, 168, 0)
        c.text(tx + 140, ty - 70, 'cold', 40, COLD, m2, w='Bold')
        c.arrow(tx + 100, ty - 50, tx + 30, ty, COLD, 5, m2, head=16)
    m3 = hl(3)
    if m3 > .01:
        for k in range(5):
            dx, dy = fpt(x, y, s, 112 + k * 9, 40 + (k % 2) * 8)
            drop(c, dx, dy, 6, WATER, m3 * fd(T(3), .2 * k), bg=SKIN)
        window(c, 1460, 300, 1800, 620, .9, m3, fx=1630, fy=460)
        c.text(1630, 680, 'just like the window', 34, INK, m3, w='Bold')
    m4 = hl(4)
    for k in range(4):
        ph = ((t * .45 + k / 4) % 1)
        nx, ny = fpt(x, y, s, 140, 56)
        col = WARM if m4 < .01 else lerpc(WARM, (220, 228, 245), m4)
        puff(c, nx + 40 + ph * 420, ny + 10 + ph * 30, 14 + 28 * ph, col, (1 - ph) * (.35 + .5 * hl(1)))

def s_common(c, T, t):
    """144 dots for 144 skiers, about half lit; then a dial turned up high; then virus vs cold air."""
    hl = lambda i: hl_(T, i)
    headline(c, [('It has a name: ', INK), ("skier's nose", COLD)], sw_out(T, 1))
    headline(c, [('About ', INK), ('half', YE), (' of 144 skiers had it', INK)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Normal, just ', INK), ('turned up high', YE)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('A cold is a ', INK), ('virus', PK), ('. Cold air is not.', INK)], sw_in(T, 3), size=78)
    m3 = hl(3)
    a0 = 1 - m3
    if a0 > .01:
        c.text(520, 290, "'cold-induced rhinitis'", 40, COLD, a0 * hl(0), w='Bold')
        lit = 70 if hl(1) > .01 else 0
        for k in range(144):
            r_, q = divmod(k, 12)
            px = 300 + q * 40; py = 370 + r_ * 40
            on = k < lit * fd(T(1), 0, 1.4) if lit else False
            c.circ(px, py, 13, YE if on else (60, 66, 100), a0 * (.4 + .6 * max(hl(0), hl(1))))
        c.text(520, 870, '2001 study, 144 skiers: 48.6%', 30, DIM, a0 * hl(1), w='Medium')
        m2 = hl(2)
        if m2 > .01:
            cx, cy = 1400, 560
            c.circ(cx, cy, 170, CARD, a0 * m2, outline=DIM, ow=4)
            ang = math.radians(-220 + 200 * fd(T(2), .4, 1.2))
            for j in range(11):
                th = math.radians(-220 + j * 26)
                c.line([(cx + 140 * math.cos(th), cy + 140 * math.sin(th)), (cx + 158 * math.cos(th), cy + 158 * math.sin(th))],
                       YE if j > 7 else DIM, 4, a0 * m2, CARD)
            c.line([(cx, cy), (cx + 120 * math.cos(ang), cy + 120 * math.sin(ang))], YE, 10, a0 * m2, CARD)
            c.circ(cx, cy, 18, YE, a0 * m2, bg=CARD)
            c.text(cx, cy + 230, 'a normal job, turned up', 36, INK, a0 * m2, w='Bold')
    if m3 > .01:
        panel(c, 220, 320, 900, 800, m3, PK)
        c.circ(560, 470, 70, PK, m3, bg=CARD)
        for j in range(10):
            th = j * math.pi / 5
            c.circ(560 + 92 * math.cos(th), 470 + 92 * math.sin(th), 12, PK, m3, bg=CARD)
        c.text(560, 640, 'A cold', 52, PK, m3, w='Bold', bg=CARD)
        c.text(560, 710, 'caused by a virus', 36, INK, m3, w='Medium', bg=CARD)
        panel(c, 1020, 320, 1700, 800, m3, COLD)
        for j in range(6): flake(c, 1250 + (j % 3) * 110, 420 + (j // 3) * 90, 22, m3, CARD)
        c.text(1360, 640, 'Cold air', 52, COLD, m3, w='Bold', bg=CARD)
        c.text(1360, 710, 'your nose working harder', 36, INK, m3, w='Medium', bg=CARD)

def s_scarf(c, T, t):
    """A face with a scarf over the nose; fewer drops."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A ', INK), ('scarf', PU), (' over your nose helps', INK)], 1)
    x, y, s = 700, 540, 1.1
    snow(c, t, .8, 100, 1800, n=20)
    face(c, x, y, s, 1)
    m = fd(t, .4, .8)
    if m > .01:
        pts = [fpt(x, y, s, px, py) for px, py in ((60, 0), (190, -10), (200, 60), (160, 150), (110, 210), (40, 230), (-60, 240), (-40, 120))]
        poly(c, pts, PU, m)
        for j in range(5):
            c.line([fpt(x, y, s, 70 + j * 24, 10), fpt(x, y, s, 30 + j * 24, 220)], (120, 95, 220), 5, m, PU)
    m1 = fd(t, 1.6)
    if m1 > .01:
        panel(c, 1180, 340, 1760, 720, m1, PU)
        c.text(1470, 420, 'it helps your nose', 40, INK, m1, w='Medium', bg=CARD)
        c.text(1470, 480, 'do its job', 40, INK, m1, w='Medium', bg=CARD)
        c.text(1470, 600, 'so less runs out', 48, WATER, m1, w='Bold', bg=CARD)

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', YE)], 1)
    cols = ((1, 'Your nose', 'warms and wets', 'every breath', WARM),
            (2, 'Cold air is dry', 'nerves say: make more', 'and some drips out', WATER),
            (3, 'Warm breath', 'condenses on your', 'cold nose tip', COLD))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            face(c, x - 40, 410 + dy, .45, a, bg=CARD)
            for k in range(3): c.circ(x + 60 + k * 30, 432 + dy, 8, lerpc(COLD, WARM, k / 2), a, bg=CARD)
        elif ln == 2:
            for k in range(3): flake(c, x - 80 + k * 50, 390 + dy, 14, a, CARD)
            drop(c, x + 90, 470 + dy + 10 * math.sin(t * 2), 20, WATER, a, bg=CARD)
        else:
            face(c, x - 40, 410 + dy, .45, a, bg=CARD, tip_cold=1)
            for k in range(3): drop(c, x + 30 + k * 18, 432 + dy, 4, WATER, a, bg=SKIN)
            puff(c, x + 70, 440 + dy, 14, (220, 228, 245), a * .7, bg=CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big profile with a cold nose tip and one large drop, snowflakes; kept clear of the bottom-right corner."""
    face(c, 1440, 330, 1.05, 1, tip_cold=1)
    drop(c, 1590, 420, 30, WATER, 1)
    for k, (fx, fy) in enumerate(((1250, 120), (1760, 140), (1820, 300), (1180, 560))):
        flake(c, fx, fy, 22, 1)

SCENES = [
 ('THE FOG TEST', ["Breathe on a cold window. It fogs up.",
                   "Now step outside on a freezing morning. Within minutes, your nose starts to run.",
                   "You're not getting sick. Your nose is doing two jobs at once, and that window shows you one of them."], s_hook),
 ('AIR CONDITIONER', ["Most of the air you breathe goes through your nose first.",
                      "On the way in, the air gets warmed and wetted. By the back of your nose, it's close to one hundred percent humidity.",
                      "Your lungs work best with air that's warm and moist.",
                      "And that water comes from the wet lining inside your nose."], s_aircon),
 ('COLD AIR IS DRY', ["Here's the catch. Cold air can't hold much water.",
                      "A cubic metre of air at zero degrees holds, at most, about five grams of water vapour.",
                      "At body temperature, the same air can hold about forty-four grams. Nearly nine times more.",
                      "So on a cold day, your nose has to add almost all of that water itself."], s_dry),
 ('JOB ONE: MORE FLUID', ["Your nose doesn't wait. Cold air sets off nerves inside it.",
                          "They tell glands in the lining to make more fluid. It's the same kind of nerve signal that makes your mouth water before a meal.",
                          "That fluid is thin and watery, not thick, because its job is to add moisture to the air.",
                          "Sometimes your nose makes more than the air can take. The extra drips out the front."], s_reflex),
 ('QUICK QUESTION', ["Quick question. What adds water to the tip of your nose: the air you breathe in, or the air you breathe out?"], s_quiz),
 ('JOB TWO: YOUR BREATH', ["The air you breathe out.",
                           "Your breath leaves your lungs warm, and full of water vapour.",
                           "On the way out, it passes the tip of your nose, which in the cold is much colder than the rest of you.",
                           "So some of that vapour turns back into water, right there. Just like on the window.",
                           "It's the little cloud you see when you breathe out."], s_condense),
 ("SKIER'S NOSE", ["This is so common it has a name: cold-induced rhinitis, or skier's nose.",
                   "In a 2001 study of 144 skiers, about half had it.",
                   "Doctors call it a normal reaction, just turned up very high.",
                   "And it isn't the same as catching a cold. A cold is caused by a virus. Cold air just makes your nose work harder."], s_common),
 ('THE SCARF', ["That's also why a scarf over your nose helps. It helps your nose do its job, so less runs out."], s_scarf),
 ('RECAP', ["Three things to keep.",
            "One: your nose warms and wets every breath before it reaches your lungs.",
            "Two: cold air is dry, so nerves tell your nose to make extra, and some drips out.",
            "Three: your warm breath turns back into water on your cold nose tip, like a foggy window.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Why does it ', INK), ('run in the cold', WATER), ('?', INK)], sw_out(T, 1), size=80)
    headline(c, [('Not sick. ', INK), ('Two jobs.', YE)], sw_in(T, 1), size=84)
    snow(c, t, .8, 160, 1760, n=20)
    face(c, 760, 560, 1.05, 1, tip_cold=.6)
    d = fd(t, .6, 1.0)
    yy = 618 + 42 * d + (160 * clamp((t - 2.2) / .8) ** 2 if t > 2.2 else 0)
    drop(c, 760 + 132 * 1.05 - 5, yy, 10 + 5 * d, WATER, d)
    m1 = hl(1)
    tag(c, 1430, 460, '1. wet the air', WATER, m1)
    tag(c, 1430, 580, '2. catch your breath', WARM, m1 * fd(T(1), .5))

def short_dry(c, T, t):
    s_dry(c, lambda i: T(0) if i in (0, 1) else (T(0) - 1.5 if i == 2 else (T(1) - 2.0 if i == 3 else -99)), t)

def short_reflex(c, T, t):
    s_reflex(c, lambda i: T(0) if i == 0 else (T(0) - 1.6 if i == 1 else (T(1) - .01 if i == 2 else (T(1) if i == 3 else -99))), t)

def short_condense(c, T, t):
    s_condense(c, lambda i: T(0) if i == 1 else (T(0) - 3.0 if i == 2 else (T(0) - 5.0 if i == 3 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Why does your nose run when it's cold?",
                   "You're not sick. Your nose is doing two jobs."], short_hook),
 ('JOB ONE', ["Your nose warms and wets every breath before it reaches your lungs.",
              "But cold air holds very little water, so your nose has to add almost all of it."], short_dry),
 ('MORE FLUID', ["Cold air sets off nerves that tell your nose to make extra watery fluid.",
                 "Some of it drips out the front."], short_reflex),
 ('JOB TWO', ["And when you breathe out, your warm, wet breath hits your cold nose tip, and turns back into water, like a foggy window."], short_condense),
 ('SO', ["So a runny nose from cold air isn't a cold.",
         "It's your nose, working."], card("Not a cold.", "Your nose, working.", size=84)),
]
SHORT_HITS = [(4, 0, 0.0)]
