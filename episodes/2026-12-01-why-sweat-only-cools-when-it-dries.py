"""Episode: Sweat Only Cools You When It Dries (evaporative cooling: the 37 degree core, sweat glands, molecules escaping with heat, about 580 kcal per litre, humidity, air hotter than skin, moving air, a 2026 study)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Sweat Really Cools You'                   # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Dripping with sweat, still hot. Why?'          # headline on the vertical Short
HITS = [(0, 2, 0.0), (5, 0, 0.0)]                            # "It only works when it dries", "The dry one"
THUMB = ['DRIPPING', 'BUT STILL', 'HOT?']
THUMB_COLS = [CY, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.1
PAUSES = {(0, 1): 0.5, (3, 1): 0.4, (4, 0): 3.4, (6, 1): 0.4}
SHORT_PAUSES = {}
CAPTION_FIXES = {'thirty-one': '31', 'eighty-five': '85', 'forty-three': '43',
                 'thirty-two': '32', 'thirty-seven': '37'}

# Colour code kept in every scene:
# sweat / liquid water cyan, heat pink-red, escaping vapour white, humid air yellow, moving air green.
SW = CY; HEAT = PK; VAP = INK; HUM = YE; AIR = GR
QUIZ = (54, 30, 22); QUIZ2 = (90, 52, 36)
SKIN = (196, 140, 112); SKIN2 = (150, 100, 82); DARK = (20, 22, 38)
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
def drop(c, x, y, r, a, col=SW, bg=BG):
    """A teardrop: round bottom, point on top."""
    if a <= .01 or r <= 1: return
    c.circ(x, y, r, col, a, bg=bg)
    pts = [(x - r * .92, y - r * .35), (x, y - r * 2.1), (x + r * .92, y - r * .35)]
    c.d.polygon([(px * c.k, py * c.k) for px, py in pts], fill=mix(col, a, bg))
    c.circ(x - r * .35, y - r * .2, r * .25, (210, 245, 255), a * .8, bg=col)

def person(c, x, y, s, a, flush=0.0, bg=BG):
    """Head and shoulders; flush turns the face warmer."""
    if a <= .01: return
    face = mix(HEAT, flush * .45, SKIN) if flush > 0 else SKIN
    c.rr(x - 170 * s, y + 90 * s, x + 170 * s, y + 330 * s, 90 * s, (60, 80, 140), a, bg=bg)
    c.circ(x, y, 120 * s, face, a, bg=bg)
    c.circ(x - 40 * s, y - 10 * s, 11 * s, DARK, a, bg=face); c.circ(x + 40 * s, y - 10 * s, 11 * s, DARK, a, bg=face)
    c.line([(x - 35 * s, y + 55 * s), (x, y + 45 * s), (x + 35 * s, y + 55 * s)], DARK, 6 * s, a, bg=face)

def thermo(c, x, y, h, a, level, col=HEAT, label=None, bg=BG):
    """Thermometer standing at (x, y bottom bulb), height h, filled to level 0..1."""
    if a <= .01: return
    c.rr(x - 22, y - h, x + 22, y, 22, (60, 66, 100), a, bg=bg)
    c.rr(x - 11, y - 20 - (h - 40) * clamp(level), x + 11, y, 11, col, a, bg=(60, 66, 100))
    c.circ(x, y + 10, 40, col, a, bg=bg)
    if label: c.text(x, y + 90, label, 44, col, a, w='Bold')

def skin_strip(c, y, a, x0=160, x1=1760, pores=True, bg=BG):
    """A close-up of skin: a band from y to y + 120 with sweat-gland openings."""
    if a <= .01: return
    c.rr(x0, y, x1, y + 120, 18, SKIN, a, bg=bg)
    c.rr(x0, y + 60, x1, y + 120, 18, SKIN2, a, bg=SKIN)
    if pores:
        for k in range(9):
            px = x0 + 90 + k * (x1 - x0 - 180) / 8
            c.circ(px, y + 6, 9, SKIN2, a, bg=SKIN)

def molecule(c, x, y, a, col=SW, r=14, bg=BG):
    c.circ(x, y, r, col, a, bg=bg)

def heat_dot(c, x, y, a, r=9, bg=BG):
    c.circ(x, y, r, HEAT, a, bg=bg)

def wavy(c, x0, y0, x1, y1, a, t, col=AIR, w=6, amp=10, cyc=3, head=True, bg=BG):
    """A wavy arrow: moving air."""
    if a <= .01: return
    L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = []
    for k in range(31):
        u = k / 30; o = amp * math.sin(u * cyc * 6.283 - t * 6)
        pts.append((x0 + (x1 - x0) * u + nx * o, y0 + (y1 - y0) * u + ny * o))
    c.line(pts, col, w, a, bg=bg)
    if head: c.arrow(pts[-3][0], pts[-3][1], x1, y1, col, w, a, 18)

def vapour_box(c, x0, y0, x1, y1, a, n, t, seed=1, bg=BG):
    """A box of air with n drifting water-vapour dots (more dots = more humid)."""
    if a <= .01: return
    c.rr(x0, y0, x1, y1, 24, (24, 30, 60), a, outline=(60, 70, 120), ow=3, bg=bg)
    for k in range(n):
        u = (math.sin(k * 12.9898 + seed) * 43758.5453) % 1; v = (math.sin(k * 78.233 + seed * 3) * 12543.12) % 1
        px = x0 + 20 + (x1 - x0 - 40) * ((u + .03 * math.sin(t * 1.3 + k)) % 1)
        py = y0 + 20 + (y1 - y0 - 40) * ((v + .03 * math.cos(t * 1.1 + k)) % 1)
        c.circ(px, py, 7, HUM, a * .85, bg=(24, 30, 60))

def fan(c, x, y, s, a, t, bg=BG):
    if a <= .01: return
    c.circ(x, y, 120 * s, None, a, outline=(120, 130, 170), ow=6, bg=bg)
    for k in range(3):
        ang = t * 9 + k * 2.094
        bx, by = x + 70 * s * math.cos(ang), y + 70 * s * math.sin(ang)
        c.circ(bx, by, 42 * s, (110, 160, 200), a, bg=bg)
    c.circ(x, y, 22 * s, (150, 160, 200), a, bg=bg)
    c.rr(x - 12 * s, y + 120 * s, x + 12 * s, y + 230 * s, 6 * s, (120, 130, 170), a, bg=bg)
    c.rr(x - 80 * s, y + 222 * s, x + 80 * s, y + 246 * s, 10 * s, (120, 130, 170), a, bg=bg)

def falling(c, x, y0, y1, t, a, period=1.4, r=14, phase=0.0, bg=BG):
    """A drop sliding from y0 to y1 and repeating."""
    u = ((t + phase) / period) % 1
    drop(c, x, y0 + (y1 - y0) * u * u, r, a * (1 - .6 * u), bg=bg)

# ---------- scenes ----------
def s_puzzle(c, T, t):
    """Frame one: a sweating, flushed face on a humid day, thermometer high."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Dripping with ', INK), ('sweat', SW), ('. Still ', INK), ('hot', HEAT), ('.', INK)], sw_out(T, 1))
    headline(c, [('Wet sweat ', SW), ("doesn't cool you", INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('It only works when it ', INK), ('dries', VAP)], sw_in(T, 2))
    person(c, 820, 470, 1.15, 1, flush=.7 + .3 * math.sin(t * 2))
    for k, (dx, ph) in enumerate(((-150, 0), (130, .5), (-60, .9), (90, 1.2), (-110, .3), (160, 1.0))):
        falling(c, 820 + dx, 440 + (k % 2) * 40, 860, t, 1, 1.6, 22, ph)
    for dx, dy in ((-70, -60), (60, -75), (-95, 30), (100, 20)):
        drop(c, 820 + dx, 470 + dy, 15, 1, bg=mix(HEAT, .4, SKIN))
    for k in range(14):   # sticky humid haze
        hx = 300 + (k * 97) % 1300; hy = 300 + (k * 53) % 500
        c.circ(hx + 8 * math.sin(t + k), hy, 6, HUM, .35)
    thermo(c, 1380, 760, 430, 1, .85, label='hot & humid')
    if hl(2) > .01:   # the answer: vapour rising off the face
        for k in range(5):
            u = ((t * .5 + k * .2) % 1)
            c.circ(700 + k * 60, 360 - u * 160, 10 + 6 * u, VAP, hl(2) * (1 - u))

def s_thermostat(c, T, t):
    """The 37 degree core, then sweat glands opening along the skin."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Core: about ', INK), ('37 °C', HEAT)], sw_out(T, 1))
    headline(c, [('2 to 4 million ', SW), ('sweat glands', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('The trick is what ', INK), ('happens next', VAP)], sw_in(T, 2))
    a0 = 1 - .7 * hl(1)
    person(c, 520, 420, .9, a0, flush=.4)
    c.circ(520, 640, 60, HEAT, a0 * (.6 + .4 * math.sin(t * 3)))
    c.text(520, 640, '37°', 44, INK, a0, w='Bold', bg=HEAT)
    for k in range(4):   # heat pushing in from a hot day (from the right)
        ang = -.75 + k * .5
        c.arrow(520 + 360 * math.cos(ang), 470 + 300 * math.sin(ang), 520 + 230 * math.cos(ang), 470 + 190 * math.sin(ang), HEAT, 6, a0 * hl(0) if T(0) > 1.2 else 0, 18)
    m = hl(1)
    if m > .01:
        skin_strip(c, 640, m, 900, 1760)
        c.text(1330, 810, 'skin, close up', 38, DIM, m, w='Medium')
        for k in range(9):
            px = 900 + 90 + k * (1760 - 900 - 180) / 8
            g = fd(T(1), .3 + k * .12, .5)
            drop(c, px, 640 - 22 * g, 16 * g, m)

def s_escape(c, T, t):
    """Molecules in a sweat drop; the fastest fly off carrying heat dots."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Escaping takes ', INK), ('energy', HEAT)], sw_out(T, 1))
    headline(c, [('Vapour leaves. ', VAP), ('Your heat goes too', HEAT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Like stepping out of a ', INK), ('pool', SW)], sw_in(T, 2))
    c.circ(960, 720, 230, SW, .25)                                 # the sweat film (a wide drop)
    skin_strip(c, 720, 1, pores=False)
    c.text(960, 810, 'your skin', 36, (90, 60, 50), 1, w='Bold', bg=SKIN2)
    for k in range(16):                                            # molecules jiggling inside
        mx = 805 + (k % 6) * 62 + 8 * math.sin(t * 7 + k); my = 680 - (k // 6) * 50 + 8 * math.cos(t * 6 + k * 2)
        molecule(c, mx, my, 1)
    for k in range(4):                                             # heat dots flowing up from the skin into the drop
        u = ((t * .6 + k * .25) % 1)
        heat_dot(c, 860 + k * 70, 770 - u * 110, 1 - u, bg=SKIN if u < .5 else BG)
    m = hl(0) if T(0) > 1.0 else 0
    for k in range(5):                                             # fast molecules escaping
        u = ((t * .45 + k * .2) % 1); a = m * (1 - u)
        ex = 820 + k * 85 + 40 * math.sin(k + u * 3); ey = 560 - u * 280
        molecule(c, ex, ey, a, VAP, 14)
        if hl(1) > .01: heat_dot(c, ex + 18, ey + 10, a * hl(1))
    if hl(1) > .01:
        c.text(1430, 420, 'heat leaves', 46, HEAT, hl(1), w='Bold')
        c.text(1430, 475, 'with the vapour', 46, HEAT, hl(1), w='Bold')
        c.arrow(1300, 440, 1220, 380, HEAT, 5, hl(1), 16)
    if hl(2) > .01:
        wavy(c, 220, 460, 620, 460, hl(2), t); wavy(c, 220, 540, 620, 540, hl(2), t + 1)
        c.text(420, 390, 'breeze on wet skin', 38, AIR, hl(2), w='Bold')

def s_amount(c, T, t):
    """One litre bottle -> 580 kcal -> seven pots; then drops falling to the floor, crossed out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('1 litre evaporated: about ', INK), ('580 kcal', HEAT)], sw_out(T, 2), size=76)
    headline(c, [('Drips ', SW), ("don't count", INK)], sw_in(T, 2))
    a = 1 - .8 * hl(2)
    c.rr(250, 380, 420, 760, 40, SW, a * .9); c.rr(290, 330, 380, 390, 14, (120, 140, 190), a)
    c.text(335, 580, '1 L', 64, DARK, a, w='Bold', bg=SW)
    c.arrow(470, 570, 640, 570, DIM, 6, a * hl(0), 20)
    c.text(830, 570, '580', 150, HEAT, a * hl(0), w='Bold')
    c.text(830, 670, 'kcal of heat', 44, HEAT, a * hl(0), w='Bold')
    m = hl(1) * (1 - hl(2))
    if m > .01:
        c.arrow(1010, 570, 1110, 570, DIM, 6, m, 20)
        for k in range(7):
            px = 1190 + (k % 4) * 140 + (70 if k >= 4 else 0); py = 470 + (k // 4) * 190
            c.rr(px - 50, py - 40, px + 50, py + 60, 14, (120, 130, 170), m * fd(T(1), .2 + k * .12, .3))
            for j in range(3):
                bx = px - 25 + j * 25; u = ((t * 1.2 + j * .3 + k * .1) % 1)
                c.circ(bx, py - 40 - u * 40, 6, VAP, m * fd(T(1), .2 + k * .12, .3) * (1 - u))
        c.text(1400, 800, '7 litres heated to boiling', 40, DIM, m, w='Medium')
    if hl(2) > .01:
        m2 = hl(2)
        c.rr(560, 800, 1360, 830, 12, (70, 76, 110), m2)
        c.text(960, 860, 'the floor', 34, DIM, m2, w='Medium')
        for k in range(4):
            falling(c, 700 + k * 170, 330, 790, t, m2, 1.3, 20, k * .3)
        c.cross(1500, 560, 150, PK, m2)
        c.text(1500, 700, 'no heat taken', 44, PK, m2, w='Bold')

def s_quiz(c, T, t):
    """Desert vs steamy tropics, both 32 degrees."""
    c.rr(140, 280, 930, 860, 40, QUIZ, 1, outline=YE, ow=4)
    c.rr(990, 280, 1780, 860, 40, (24, 44, 52), 1, outline=GR, ow=4)
    headline(c, [('Same ', INK), ('32 °C', HEAT), ('. Where does sweat ', INK), ('cool you more?', SW)], 1, size=62)
    # A: dry desert
    c.circ(380, 420, 60, YE, 1, bg=QUIZ)
    pts = [(160, 760), (380, 620), (600, 700), (910, 600), (910, 840), (160, 840)]
    c.d.polygon([(px * c.k, py * c.k) for px, py in pts], fill=mix(QUIZ2, 1, QUIZ))
    c.text(535, 340, 'A', 70, YE, 1, w='Bold', bg=QUIZ)
    c.text(700, 420, 'dry desert', 46, INK, 1, w='Bold', bg=QUIZ)
    # B: steamy tropics, thick with vapour dots
    for k in range(40):
        u = (math.sin(k * 12.98) * 4375.5) % 1; v = (math.sin(k * 78.2) * 1254.1) % 1
        c.circ(1020 + 730 * u, 380 + 440 * v + 6 * math.sin(t + k), 7, HUM, .7, bg=(24, 44, 52))
    for k in range(3):
        px = 1180 + k * 230
        c.rr(px - 10, 640, px + 10, 840, 8, (110, 80, 50), 1, bg=(24, 44, 52))
        for j in range(5):
            ang = -2.8 + j * .6
            c.line([(px, 640), (px + 110 * math.cos(ang), 640 + 60 * math.sin(ang) + 30)], GR, 12, 1, bg=(24, 44, 52))
    c.text(1385, 340, 'B', 70, GR, 1, w='Bold', bg=(24, 44, 52))
    c.text(1540, 420, 'humid tropics', 46, INK, 1, w='Bold', bg=(24, 44, 52))
    rem = max(0, 3.4 - max(0, T(0) - 9.0))
    if T(0) > 9.0 and rem > 0:
        c.circ(960, 570, 62, CARD, 1, outline=INK, ow=4); c.text(960, 570, str(int(math.ceil(rem))), 80, INK, 1, w='Bold', bg=CARD)

def s_humid(c, T, t):
    """Two air boxes over skin: dry lets vapour in; humid is nearly full, a drop grows and drips. Then the feels-like card."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Dry air has ', INK), ('room', AIR), (' for vapour', INK)], sw_out(T, 1))
    headline(c, [('Humid air is nearly ', INK), ('full', HUM)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('31 °C at 85% feels like about ', INK), ('43 °C', HEAT)], sw_in(T, 2), size=72)
    a = 1 - hl(2)
    for i, (x0, n, lab, col) in enumerate(((170, 8, 'dry air', AIR), (1010, 70, 'humid air', HUM))):
        vapour_box(c, x0, 280, x0 + 740, 640, a, n, t, seed=i + 1)
        c.text(x0 + 370, 320, lab, 44, col, a, w='Bold', bg=(24, 30, 60))
        c.rr(x0, 660, x0 + 740, 760, 16, SKIN, a)
    # dry: molecules leave quickly
    for k in range(5):
        u = ((t * .7 + k * .2) % 1)
        molecule(c, 260 + k * 130, 650 - u * 280, a * (1 - u), VAP, 12, bg=(24, 30, 60) if u > .05 else BG)
    drop(c, 540, 650, 16 + 4 * math.sin(t * 3), a, bg=SKIN)
    # humid: a drop grows, then slides off
    m = hl(1)
    g = (t * .35) % 1
    drop(c, 1380, 650, 16 + 22 * g * m, a, bg=SKIN)
    if m > .01:
        falling(c, 1600, 700, 860, t, a * m, 1.5, 18)
        c.text(1380, 820, 'piles up, drips off', 40, SW, a * m, w='Bold')
    if hl(2) > .01:
        b = hl(2)
        thermo(c, 640, 720, 360, b, .55, HEAT); c.text(640, 830, '31 °C, 85% humid', 40, INK, b, w='Bold')
        c.arrow(800, 540, 1060, 540, DIM, 6, b, 20)
        thermo(c, 1260, 720, 360, b, .95, HEAT); c.text(1260, 830, 'feels like ~43 °C', 40, HEAT, b, w='Bold')

def s_hotter(c, T, t):
    """Skin at about 35 degrees: cooler air takes heat; hotter air gives heat; only vapour (skin and breath) leaves."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Hotter outside? ', INK), ('Evaporation matters more', VAP)], sw_out(T, 1), size=74)
    headline(c, [('Cooler air takes ', INK), ('some heat', HEAT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Hotter air? ', HEAT), ('Only evaporation is left', VAP)], sw_in(T, 2), size=74)
    for i, (x0, lab, air) in enumerate(((170, 'air cooler than skin', (40, 70, 120)), (1010, 'air hotter than skin', (110, 50, 50)))):
        on = (hl(1) if i == 0 else hl(2)) if T(1) > -.1 else .35
        c.rr(x0, 280, x0 + 740, 780, 30, air, max(.35, on))
        c.text(x0 + 370, 330, lab, 42, INK, max(.35, on), w='Bold', bg=air)
        person(c, x0 + 370, 520, .7, max(.35, on), flush=.2 + .5 * i, bg=air)
        if on > .5:
            for k in range(3):
                ang = -.5 + k * .5; r0, r1 = (150, 270) if i == 0 else (290, 170)
                c.arrow(x0 + 370 + r0 * math.cos(ang), 520 + r0 * math.sin(ang), x0 + 370 + r1 * math.cos(ang), 520 + r1 * math.sin(ang), HEAT, 7, on, 20)
    m = hl(2)
    if m > .01:
        for k in range(4):   # vapour leaving from skin and breath
            u = ((t * .5 + k * .25) % 1)
            c.circ(1290 + k * 40 - u * 50, 420 - u * 80, 9 + 5 * u, VAP, m * (1 - u), bg=(110, 50, 50))
        c.text(1170, 700, 'sweat + breath', 36, VAP, m, w='Bold', bg=(110, 50, 50))

def s_breeze(c, T, t):
    """A fan sweeping damp air off the skin; then the 2026 still-air finding."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Moving air ', AIR), ('speeds evaporation', VAP)], sw_out(T, 1))
    headline(c, [('2026: still air ', INK), ('can stall', HUM)], sw_in(T, 1))
    a = 1 - .85 * hl(1)
    fan(c, 380, 470, 1.0, a, t)
    skin_strip(c, 700, a, 640, 1760)
    for k in range(3):
        wavy(c, 540, 400 + k * 90, 1600, 400 + k * 90, a, t + k)
    for k in range(6):   # vapour swept to the right
        u = ((t * .6 + k * .17) % 1)
        c.circ(760 + u * 900, 660 - 220 * u - (k % 3) * 20, 10, VAP, a * (1 - u))
    m = hl(1)
    if m > .01:
        c.rr(420, 260, 1500, 860, 36, CARD, m, outline=HUM, ow=4)
        c.text(960, 320, 'hot, dry, still air', 46, INK, m, w='Bold', bg=CARD)
        c.rr(560, 660, 1360, 720, 16, SKIN, m, bg=CARD)
        for k in range(4):   # damp air rising
            px = 700 + k * 170; u = ((t * .5 + k * .25) % 1)
            c.arrow(px, 645, px, 400, HUM, 6, m * (.5 + .5 * (1 - u)), 18)
        wavy(c, 1460, 520, 1080, 520, m * .8, t, AIR, 6, 6, 3, True, CARD)
        if hl(2) > .01:
            c.text(960, 790, 'can change evaporation by more than half', 44, HUM, hl(2), w='Bold', bg=CARD)

def s_recap(c, T, t):
    """Recap: three cards with a small icon each."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', SW)], 1)
    items = ((1, 'sweat cools only as it evaporates', 'the vapour carries your heat away', VAP),
             (2, 'humid air slows evaporation', 'so humid heat feels worse', HUM),
             (3, 'moving air helps sweat evaporate', 'a breeze sweeps the damp air off', AIR))
    for ln, l1, l2, col in items:
        m = hl(ln); y = 330 + (ln - 1) * 170; dx = 60 * (1 - m); a = .25 + .75 * m
        c.rr(250 + dx, y - 70, 1670 + dx, y + 70, 30, CARD, a, outline=col if m > .5 else (60, 66, 110), ow=4)
        if ln == 1:
            drop(c, 380 + dx, y + 20, 22, a, bg=CARD); c.circ(410 + dx, y - 40, 9, VAP, a, bg=CARD)
        elif ln == 2:
            for k in range(6): c.circ(350 + dx + (k % 3) * 30, y - 20 + (k // 3) * 40, 8, HUM, a, bg=CARD)
        else:
            wavy(c, 335 + dx, y, 430 + dx, y, a, t, AIR, 5, 6, 2, True, CARD)
        c.text(500 + dx, y - 22, str(ln) + '.  ' + l1, 48, col, a, 'lm', 'Bold', bg=CARD)
        c.text(575 + dx, y + 30, l2, 34, DIM, m, 'lm', 'Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big sweat drop with vapour rising off it and a red-hot thermometer, upper right, clear of the duration badge."""
    drop(c, 1500, 520, 150, 1)
    for k in range(4):
        c.circ(1420 + k * 55, 250 - k * 25, 22 - k * 3, VAP, .8 - k * .15)
    thermo(c, 1760, 660, 460, 1, .9, HEAT)

SCENES = [
 ('THE PUZZLE', ["On a sticky, humid day, you can be dripping with sweat, and still feel like you're cooking.",
                 "That's because sweat, sitting on your skin, doesn't cool you at all.",
                 "It only works when it dries."], s_puzzle),
 ('YOUR THERMOSTAT', ["Your body likes its core at about thirty-seven degrees. A hot day, or a hard run, pushes that up.",
                      "So your skin opens the taps. You have two to four million sweat glands.",
                      "But the water itself isn't the trick. What happens to it next is."], s_thermostat),
 ('THE ESCAPE', ["To turn from liquid into vapour, a water molecule needs a kick of energy to break free.",
                 "On your skin, that energy comes from you. The fastest molecules fly off as vapour, and they take your heat with them.",
                 "It's the same chill you feel stepping out of a pool into a breeze."], s_escape),
 ('HOW MUCH HEAT', ["And it takes a lot. One litre of sweat, evaporating, carries away about 580 kilocalories of heat.",
                    "That's enough heat to bring about seven litres of water from room temperature to the boil.",
                    "But sweat that just rolls off and drips onto the floor never evaporated. So it never took that heat."], s_amount),
 ('QUICK QUESTION', ["Quick question. Same thirty-two degrees. A dry desert, or a steamy tropical afternoon. Where does your sweat cool you better?"], s_quiz),
 ('HUMIDITY', ["The dry desert. Dry air has room for more water vapour, so sweat evaporates fast.",
               "Humid air is already nearly full. Sweat evaporates slowly, piles up, and drips off.",
               "That's why thirty-one degrees at eighty-five percent humidity can feel like about forty-three."], s_humid),
 ('HOTTER THAN SKIN', ["And evaporation matters more, the hotter it gets.",
                       "When the air is cooler than your skin, your skin also hands some heat to the air.",
                       "But once the air is hotter than your skin, heat flows the other way. Then evaporation, from your skin and your breath, is the only way left to shed heat."], s_hotter),
 ('MOVING AIR', ["That's why a breeze or a fan feels so good. Moving air sweeps damp air off your skin, so more sweat can evaporate.",
                 "And scientists are still learning. A 2026 study found that in hot, dry, still air, damp air rising off your skin can stall the air around it.",
                 "That can change how much sweat evaporates by more than half."], s_breeze),
 ('RECAP', ["Three things to keep.",
            "One: sweat cools you only when it evaporates.",
            "Two: humid air slows evaporation, so humid heat feels worse.",
            "Three: moving air helps sweat evaporate.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story; the last line loops back to the first frame ----------
def short_hook(c, T, t):
    s_puzzle(c, lambda i: T(0) - 99 if i else T(0), t)

def short_escape(c, T, t):
    s_escape(c, lambda i: T(0) + 2 if i == 0 else (T(0) - 2.5 if i == 1 else -99), t)

def short_amount(c, T, t):
    s_amount(c, lambda i: T(0) + 2 if i == 0 else -99, t)

def short_humid(c, T, t):
    s_humid(c, lambda i: T(0) + 2 if i == 0 else (T(0) - 2.0 if i == 1 else -99), t)

_END = card('Wet sweat sits there.', 'Drying sweat cools you.')
def short_end(c, T, t):
    if T(1) > -.1:   # loop back to the opening picture: the dripping face
        s_puzzle(c, lambda i: T(1) if i == 0 else -99, t)
    else:
        _END(c, lambda i: T(0) if i == 0 else T(0) - 2.0, t)

SHORT_SCENES = [
 ('THE PUZZLE', ["Ever been dripping with sweat on a humid day, and still felt like you're cooking? Here's why."], short_hook),
 ('THE ESCAPE', ["Sweat cools you only when it evaporates. Turning into vapour takes energy, and it takes that energy from your skin as heat."], short_escape),
 ('HOW MUCH', ["One litre of sweat, evaporating, carries away about 580 kilocalories of heat."], short_amount),
 ('HUMIDITY', ["But humid air is already nearly full of water vapour. So sweat evaporates slowly, piles up, and drips off without doing its job."], short_humid),
 ('SO', ["Wet sweat just sits there. Drying sweat is what cools you.",
         "That's why on a humid day, you can be dripping, and still cooking."], short_end),
]
SHORT_HITS = [(4, 0, 0.0)]
