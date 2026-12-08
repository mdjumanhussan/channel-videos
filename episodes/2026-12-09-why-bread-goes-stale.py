"""Episode: Why Bread Goes Stale Faster in the Fridge: staling is starch crystallising (retrogradation), not drying out;
Boussingault's sealed bread (1852); crystals form fastest just above freezing (fridge), almost stop in the freezer;
heating past about 60 °C melts them, so warm bread softens again."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why Bread Goes Stale'                         # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Why does bread go stale?'                      # headline on the vertical Short
HITS = [(0, 1, 0.0), (5, 0, 0.0), (7, 1, 0.0)]               # "It went stale anyway", "The fridge.", the crystals melt
THUMB = ['THE FRIDGE', 'MAKES BREAD', 'STALE FASTER']
THUMB_COLS = [CY, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.4, (0, 1): 0.5, (4, 0): 3.4, (5, 0): 0.6, (7, 0): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 6.8                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'sixty degrees Celsius': '60 °C', 'sixty degrees': '60 °C', 'minus eighteen degrees': '−18 °C',
                 'four degrees': '4 °C', 'twenty-five degrees': '25 °C'}

# Colour code kept in every scene:
# starch yellow, water blue, cold cyan, heat orange, the crystal (the thing that makes bread stale) purple.
STARCH = YE; WATER = (110, 170, 255); COLD = CY; HEAT = (255, 150, 80); XTAL = PU
CRUST = (196, 128, 66); CRUST_D = (150, 92, 44); CRUMB = (242, 222, 178); HOLE = (214, 186, 136)
QUIZ = (24, 52, 58); DARK = (20, 22, 38); GLASS = (36, 52, 84); METAL = (205, 212, 230); METAL_D = (140, 150, 175)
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
def lerpc(c0, c1, u):
    return tuple(int(c0[k] + (c1[k] - c0[k]) * clamp(u)) for k in range(3))

def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def panel(c, x0, y0, x1, y1, a, col, bg=BG):
    c.rr(x0, y0, x1, y1, 28, CARD, a, outline=col, ow=4, bg=bg)

def drop(c, x, y, r, col=WATER, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([((x - r * .82) * c.k, (y - r * .25) * c.k), (x * c.k, (y - r * 2.1) * c.k), ((x + r * .82) * c.k, (y - r * .25) * c.k)],
                fill=mix(col, a, bg))
    c.circ(x, y, r, col, a, bg=bg)

def flake(c, x, y, r, a=1.0, bg=BG, col=INK):
    if a <= .01: return
    for k in range(3):
        th = k * math.pi / 3
        c.line([(x - r * math.cos(th), y - r * math.sin(th)), (x + r * math.cos(th), y + r * math.sin(th))], col, 3, a * .85, bg)

def loaf(c, x, y, s=1.0, a=1.0, bg=BG, stale=0.0):
    """Side view of a loaf: a domed crust with three score marks. stale>0 greys it a little and adds cracks."""
    if a <= .01: return
    col = lerpc(CRUST, (150, 120, 96), stale * .6)
    c.rr(x - 210 * s, y - 60 * s, x + 210 * s, y + 90 * s, 40 * s, col, a, bg=bg)
    for k in range(5):
        c.circ(x - 150 * s + k * 75 * s, y - 50 * s, 70 * s, col, a, bg=bg)
    for k in range(3):
        sx = x - 110 * s + k * 110 * s
        c.line([(sx - 30 * s, y - 70 * s), (sx + 30 * s, y - 100 * s)], CRUST_D, max(3, int(8 * s)), a, col)
    if stale > .01:
        c.line([(x - 60 * s, y + 10 * s), (x - 30 * s, y + 40 * s), (x - 50 * s, y + 70 * s)], (90, 70, 56), max(2, int(5 * s)), a * stale, col)
        c.line([(x + 90 * s, y - 20 * s), (x + 120 * s, y + 20 * s)], (90, 70, 56), max(2, int(5 * s)), a * stale, col)

def bread_slice(c, x, y, s=1.0, a=1.0, bg=BG, toast=0.0):
    """Front view of a slice: crust outline, crumb with air holes. toast>0 browns the crumb."""
    if a <= .01: return
    crumb = lerpc(CRUMB, (214, 160, 96), toast)
    c.rr(x - 150 * s, y - 90 * s, x + 150 * s, y + 160 * s, 30 * s, CRUST, a, bg=bg)
    c.circ(x - 75 * s, y - 90 * s, 90 * s, CRUST, a, bg=bg); c.circ(x + 75 * s, y - 90 * s, 90 * s, CRUST, a, bg=bg)
    c.rr(x - 132 * s, y - 80 * s, x + 132 * s, y + 142 * s, 24 * s, crumb, a, bg=CRUST)
    c.circ(x - 75 * s, y - 88 * s, 74 * s, crumb, a, bg=CRUST); c.circ(x + 75 * s, y - 88 * s, 74 * s, crumb, a, bg=CRUST)
    for k in range(11):
        hx = x + ((k * 97) % 220 - 110) * s; hy = y + ((k * 61) % 200 - 110) * s
        c.circ(hx, hy, (5 + k % 3 * 3) * s, lerpc(HOLE, (180, 124, 70), toast), a, bg=crumb)

def jar(c, x, y, a=1.0, bg=BG, label=None):
    """A sealed glass jar (tall, with a clamped lid)."""
    if a <= .01: return
    c.rr(x - 280, y - 220, x + 280, y + 230, 40, GLASS, a * .9, outline=(120, 170, 210), ow=5, bg=bg)
    c.rr(x - 300, y - 270, x + 300, y - 215, 14, METAL_D, a, bg=bg)
    c.line([(x - 220, y - 180), (x - 220, y + 160)], (90, 120, 170), 8, a * .6, GLASS)
    if label: tag(c, x, y + 300, label, CY, a, size=34)

def fridge(c, x, y, s=1.0, a=1.0, bg=BG, temp='4 °C', freezer=False, glow=0.0):
    """A fridge (or a freezer if freezer=True: shorter, more frost)."""
    if a <= .01: return
    h = 300 if not freezer else 220
    if glow > .01: c.rr(x - 140 * s, y - h * s - 20 * s, x + 140 * s, y + h * s + 20 * s, 40 * s, COLD, a * .25 * glow, bg=bg)
    c.rr(x - 120 * s, y - h * s, x + 120 * s, y + h * s, 26 * s, METAL, a, bg=bg)
    if not freezer: c.line([(x - 120 * s, y - h * s * .35), (x + 120 * s, y - h * s * .35)], METAL_D, max(3, int(6 * s)), a, METAL)
    c.line([(x + 85 * s, y - h * s * .7), (x + 85 * s, y - h * s * .45)], METAL_D, max(4, int(10 * s)), a, METAL)
    c.line([(x + 85 * s, y - h * s * .2), (x + 85 * s, y + h * s * .2)], METAL_D, max(4, int(10 * s)), a, METAL)
    for k in range(3 if freezer else 1):
        flake(c, x - 40 * s + k * 34 * s, y + h * s * .55, 18 * s, a, METAL, COLD)
    c.text(x - 10 * s, y + h * s * .05, temp, int(40 * s), (40, 60, 90), a, w='Bold', bg=METAL)

def counter(c, x, y, s=1.0, a=1.0, bg=BG):
    """A loaf on a wooden board: room temperature."""
    if a <= .01: return
    c.rr(x - 150 * s, y + 70 * s, x + 150 * s, y + 100 * s, 10 * s, (150, 105, 70), a, bg=bg)
    loaf(c, x, y + 20 * s, .6 * s, a, bg)

# Starch strands: each one wiggles freely (u=0, fresh) or lies straight in a packed bundle (u=1, stale crystal).
NSTR = 18
def _strand_pts(k, cx, cy, R, u, t, n=14):
    ang = (k * 2.39996) % math.pi; ox = ((k * 53) % 100 / 100 - .5) * R * 1.1; oy = ((k * 37) % 100 / 100 - .5) * R * 1.1
    L = R * .9; ph = k * 1.7 + t * (1.4 - 1.2 * u)
    row = k % 9; blk = k // 9                               # two neat bundles of nine strands
    bx = cx + (blk - .5) * R * .95; by = cy + (row - 4) * R * .085
    pts = []
    for j in range(n):
        f = j / (n - 1) - .5
        lx = cx + ox + f * L * math.cos(ang) - math.sin(ang) * R * .09 * math.sin(f * 9 + ph)
        ly = cy + oy + f * L * math.sin(ang) + math.cos(ang) * R * .09 * math.sin(f * 9 + ph)
        sx = bx + f * R * .8; sy = by + 2 * math.sin(f * 4 + t * .5) * (1 - u)
        e = ease(u)
        pts.append((lx + (sx - lx) * e, ly + (sy - ly) * e))
    return pts

def strands(c, cx, cy, R, u, t, a=1.0, bg=BG, heat=0.0, water=1.0, water_in=0.0):
    """A zoomed view of the crumb: starch strands (yellow) and water (blue dots).
    u: 0 loose tangle .. 1 packed crystals (purple frame). water_in: water pulled into the bundles."""
    if a <= .01: return
    col = lerpc(lerpc(STARCH, XTAL, clamp((u - .6) / .4)), HEAT, heat)
    for k in range(NSTR):
        c.line(_strand_pts(k, cx, cy, R, u, t), col, max(4, int(R / 45)), a, bg)
    if u > .7:
        for blk in (0, 1):
            bx = cx + (blk - .5) * R * .95
            c.rr(bx - R * .46, cy - R * .42, bx + R * .46, cy + R * .42, 16, None, a * clamp((u - .7) / .3), outline=XTAL, ow=4, bg=bg)
    if water > .01:
        for k in range(14):
            wx = cx + ((k * 71) % 100 / 100 - .5) * R * 1.3 + 6 * math.sin(t * 1.3 + k)
            wy = cy + ((k * 43) % 100 / 100 - .5) * R * 1.3 + 6 * math.cos(t * 1.1 + k)
            blk = k % 2; tx = cx + (blk - .5) * R * .95 + ((k * 29) % 100 / 100 - .5) * R * .6; ty = cy + ((k // 2) - 3) * R * .1 + R * .04
            e = ease(water_in)
            c.circ(wx + (tx - wx) * e, wy + (ty - wy) * e, R * .028, WATER, a * water, bg=bg)

def lens(c, cx, cy, R, a=1.0, bg=BG, rim=DIM):
    """A round zoom window onto the crumb."""
    if a <= .01: return
    c.circ(cx, cy, R, (232, 214, 172), a * .14, bg=bg)
    c.circ(cx, cy, R, None, a, outline=rim, ow=5, bg=bg)

def thermo(c, x, y, v, a=1.0, bg=BG, mark='60 °C', mark_v=.6):
    """Thermometer, v in [0, 1] fill; a tick at mark_v."""
    if a <= .01: return
    c.rr(x - 22, y - 220, x + 22, y + 150, 22, CARD, a, outline=DIM, ow=3, bg=bg)
    c.circ(x, y + 170, 40, HEAT, a, bg=bg)
    top = y + 150 - 360 * clamp(v)
    c.rr(x - 12, top, x + 12, y + 160, 12, HEAT, a, bg=CARD)
    my = y + 150 - 360 * mark_v
    c.line([(x + 26, my), (x + 56, my)], INK, 4, a, bg)
    c.text(x + 70, my, mark, 34, INK, a, 'lm', 'Bold', bg=bg)

def sponge(c, x, y, a=1.0, bg=BG, dry=0.0):
    if a <= .01: return
    col = lerpc((255, 214, 90), (205, 170, 96), dry)
    c.rr(x - 150, y - 90, x + 150, y + 90, 26, col, a, bg=bg)
    for k in range(9):
        c.circ(x - 110 + (k % 5) * 55, y - 45 + (k // 5) * 70 + (k % 2) * 12, 10, lerpc((215, 170, 60), (170, 140, 80), dry), a, bg=col)

def sun(c, x, y, r, a=1.0, t=0.0, bg=BG):
    if a <= .01: return
    for k in range(10):
        th = k * math.pi / 5 + t * .2
        c.line([(x + r * 1.25 * math.cos(th), y + r * 1.25 * math.sin(th)), (x + r * 1.6 * math.cos(th), y + r * 1.6 * math.sin(th))], YE, 6, a, bg)
    c.circ(x, y, r, YE, a, bg=bg)

def pencils(c, x, y, u, a=1.0, bg=BG, t=0.0, s=1.0):
    """Eight pencils: a messy pile (u=0) sorting into a neat box (u=1)."""
    if a <= .01: return
    c.rr(x - 150 * s, y - 20 * s, x + 150 * s, y + 140 * s, 16, None, a * ease(u), outline=XTAL, ow=4, bg=bg)
    for k in range(8):
        ang0 = (k * 1.3) % math.pi; ox = ((k * 47) % 100 - 50) * 2.2; oy = ((k * 31) % 100 - 50) * 1.4
        e = ease(clamp(u * 1.4 - k * .05))
        ang = ang0 * (1 - e); px = x + ox * s * (1 - e); py = y + 60 * s + oy * s * (1 - e) + (k - 3.5) * 16 * s * e
        dx, dy = 120 * s * math.cos(ang), 120 * s * math.sin(ang)
        c.line([(px - dx, py - dy), (px + dx * .8, py + dy * .8)], lerpc((255, 196, 70), XTAL, e * .5), 11 * s, a, bg)
        c.line([(px + dx * .8, py + dy * .8), (px + dx, py + dy)], (240, 210, 170), 9 * s, a, bg)

def clock(c, x, y, r, t, a=1.0, bg=BG, col=INK):
    if a <= .01: return
    c.circ(x, y, r, CARD, a, outline=col, ow=4, bg=bg)
    for th, L in ((t * 1.5, .75), (t * .12, .5)):
        c.line([(x, y), (x + r * L * math.sin(th), y - r * L * math.cos(th))], col, 5, a, CARD)

# ---------- scenes ----------
def s_hook(c, T, t):
    """Frame one: a loaf sealed in a jar, '1852'. Then it goes stale anyway. Then the fridge, marked 'faster'."""
    hl = lambda i: hl_(T, i)
    headline(c, [('1852: bread sealed ', INK), ('airtight', CY)], sw_out(T, 1))
    headline(c, [('It went ', INK), ('stale anyway', XTAL)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('And the ', INK), ('fridge', COLD), (' makes it worse', INK)], sw_in(T, 2))
    m2 = hl(2)
    jx = 960 - 420 * ease(m2)
    jar(c, jx, 540, 1)
    loaf(c, jx, 600, .95, 1, GLASS, stale=hl(1))
    for k in range(5):
        drop(c, jx - 180 + k * 90, 430 + 8 * math.sin(t * 2 + k), 12, WATER, .9, GLASS)
    c.text(jx, 790, 'no water can get out', 32, WATER, 1, w='Bold', bg=GLASS)
    m1 = hl(1)
    if m1 > .01:
        tag(c, jx + 210, 330, 'STALE', XTAL, m1, size=44, bg=GLASS)
    if m2 > .01:
        fridge(c, 1340, 540, 1.0, m2, glow=1)
        c.arrow(1560, 650, 1560, 380, PK, 8, m2 * fd(T(2), .8), head=26)
        c.text(1620, 515, 'faster', 46, PK, m2 * fd(T(2), .8), 'lm', 'Bold')

def s_guess(c, T, t):
    """A sponge drying in the sun (the usual guess), then the sealed jar: the water stayed, the bread still went hard."""
    hl = lambda i: hl_(T, i)
    headline(c, [('It ', INK), ('feels', INK), (' like drying out', HEAT)], sw_out(T, 2))
    headline(c, [('Same water. ', WATER), ('Still hard.', XTAL)], sw_in(T, 2))
    sun(c, 360, 330, 60, 1, t)
    sponge(c, 520, 560, 1, dry=hl(1))
    for k in range(4):
        ph = ((t * .5 + k / 4) % 1)
        drop(c, 440 + k * 55, 470 - ph * 160, 9, WATER, (1 - ph) * .8)
    c.text(520, 720, 'a sponge in the sun', 36, INK, 1, w='Medium')
    m1 = hl(1)
    if m1 > .01:
        for k, w_ in enumerate(('hard', 'crumbly', 'dry?')):
            tag(c, 520 + (k - 1) * 190, 820, w_, HEAT, m1 * fd(T(1), .35 * k), size=32)
    m2 = hl(2)
    if m2 > .01:
        jar(c, 1380, 520, m2)
        loaf(c, 1380, 580, .8, m2, GLASS, stale=1)
        for k in range(5):
            drop(c, 1220 + k * 80, 410, 11, WATER, m2, GLASS)
        tag(c, 1380, 830, "Boussingault's sealed bread", CY, m2, size=32)
        c.cross(520, 560, 120, PK, m2 * fd(T(2), 1.0))

def s_inside(c, T, t):
    """Zoom into a slice: packed starch grains swell with water in the oven and loosen into a soft tangle."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Zoom into ', INK), ('a slice', CRUMB)], sw_out(T, 1))
    headline(c, [('Mostly ', INK), ('starch', STARCH)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Oven: grains ', HEAT), ('swell', WATER), (' and loosen', INK)], sw_in(T, 2) * sw_out(T, 3), size=80)
    headline(c, [('Loose tangle = ', STARCH), ('soft bread', INK)], sw_in(T, 3))
    bread_slice(c, 400, 520, 1.1, 1)
    cx, cy, R = 1260, 500, 290
    c.line([(470, 450), (cx - R * .9, cy - R * .5)], DIM, 3, 1); c.line([(470, 540), (cx - R * .9, cy + R * .5)], DIM, 3, 1)
    c.circ(450, 495, 50, None, 1, outline=DIM, ow=4, bg=CRUMB)
    lens(c, cx, cy, R, 1)
    p = hl(2) * fd(T(2), .6, 2.4) if T(2) > -.1 else 0.0
    if hl(3) > .01: p = 1.0
    g = 1 - p
    if g > .01:
        for k in range(16):
            gx = cx + ((k % 4) - 1.5) * 110; gy = cy + ((k // 4) - 1.5) * 110
            r = 34 + 22 * min(1, p * 2)
            c.circ(gx, gy, r, STARCH, max(.15, hl(1)) * g)
            if p > .02: c.circ(gx - 10, gy - 8, r * .4, WATER, g * min(1, p * 3), bg=STARCH)
    if p > .01:
        strands(c, cx, cy, R * .85, 0.0, t, p, water=p)
    m2 = hl(2)
    if m2 > .01:
        thermo(c, 1690, 500, .3 + .5 * fd(T(2), 0, 2.0), m2, mark='oven', mark_v=.8)
    m3 = hl(3)
    if m3 > .01:
        tag(c, cx, 840, 'loose tangle: soft', STARCH, m3, size=34)

def s_lineup(c, T, t, heads=True):
    """The same zoom: strands line up into two packed bundles (crystals) and pull the water into them. Pencils sort into a box."""
    hl = lambda i: hl_(T, i)
    if heads: lineup_heads(c, T)
    cx, cy, R = 700, 530, 300
    _lineup_body(c, T, t, hl, cx, cy, R)

def lineup_heads(c, T):
    headline(c, [('Cooling: starch ', INK), ('lines up', XTAL)], sw_out(T, 1))
    headline(c, [('Like ', INK), ('pencils', STARCH), (' sorting into a box', INK)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Tiny crystals ', XTAL), ('pull in water', WATER)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Water ', WATER), ('locked away', XTAL), (' = firm', INK)], sw_in(T, 3))

def _lineup_body(c, T, t, hl, cx, cy, R):
    lens(c, cx, cy, R, 1, rim=lerpc(DIM, XTAL, hl(2)))
    u = clamp(T(0) / 12.0) if T(0) > -.1 else 0.0
    if hl(2) > .01: u = max(u, .75 + .25 * fd(T(2), 0, 1.0))
    wi = fd(T(2), 1.5, 2.0) if T(2) > -.1 else 0.0
    if hl(3) > .01: u, wi = 1.0, 1.0
    strands(c, cx, cy, R * .85, u, t, 1, water_in=wi)
    m1 = hl(1)
    if m1 > .01:
        pencils(c, 1480, 460, clamp((T(1) - .8) / 4.5), m1 * (1 - hl(3)), t=t, s=1.5)
    m3 = hl(3)
    if m3 > .01:
        panel(c, 1200, 330, 1780, 760, m3, XTAL)
        c.text(1490, 410, 'the water is', 38, INK, m3, w='Medium', bg=CARD)
        c.text(1490, 460, 'still in the bread', 38, WATER, m3, w='Bold', bg=CARD)
        c.text(1490, 560, 'scientists call it', 32, DIM, m3 * fd(T(3), 2.5), w='Medium', bg=CARD)
        c.text(1490, 620, 'retrogradation', 50, XTAL, m3 * fd(T(3), 2.5), w='Bold', bg=CARD)

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a teal-dark pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Where does bread go stale ', INK), ('fastest', YE), ('?', INK)], 1, bg=QUIZ, size=70)
    opts = (('A', 'On the counter', counter), ('B', 'In the fridge', fridge), ('C', 'In the freezer', None))
    for k, (L, txt, _) in enumerate(opts):
        u = fd(t, .8 + .4 * k); x = 400 + k * 560
        c.rr(x - 240, 290, x + 240, 800, 26, (40, 80, 88), u, outline=(100, 170, 175), ow=3, bg=QUIZ)
        c.text(x, 350, L, 60, YE, u, w='Bold', bg=(40, 80, 88))
        if k == 0: counter(c, x, 520, 1.0, u, (40, 80, 88))
        elif k == 1: fridge(c, x, 530, .55, u, (40, 80, 88))
        else: fridge(c, x, 540, .6, u, (40, 80, 88), temp='−18 °C', freezer=True)
        c.text(x, 740, txt, 42, INK, u, w='Bold', bg=(40, 80, 88))
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_fridge(c, T, t):
    """Answer: the fridge. Three places side by side with how fast starch crystals form (illustrative bars)."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's B: ", INK), ('the fridge', COLD)], sw_out(T, 1))
    headline(c, [('Crystals form fastest ', XTAL), ('just above freezing', COLD)], sw_in(T, 1) * sw_out(T, 3), size=76)
    headline(c, [('Fridge: ', INK), ('less mould', GR), (', staler bread', XTAL)], sw_in(T, 3), size=80)
    places = ((380, 'counter', '~25 °C', .45, counter), (960, 'fridge', '~4 °C', 1.0, fridge), (1540, 'freezer', '−18 °C', .06, None))
    for x, name, temp, v, _ in places:
        on = name == 'fridge'
        a = 1.0 if on else .55 + .45 * hl(1)
        if name == 'counter': counter(c, x, 420, 1.1, a)
        elif name == 'fridge': fridge(c, x, 410, .5, a, glow=hl(0))
        else: fridge(c, x, 420, .55, a, temp='', freezer=True)
        c.text(x, 600, f'{name}  {temp}', 40, COLD if on else INK, a, w='Bold')
        m1 = hl(1)
        if m1 > .01:
            bw = 400 * v * fd(T(1), .3, 1.4)
            c.rr(x - 200, 645, x + 200, 700, 14, CARD, m1)
            if bw > 4: c.rr(x - 200, 645, x - 200 + bw, 700, 14, XTAL, m1, bg=CARD)
    if hl(1) > .01:
        c.text(960, 745, 'how fast starch crystals form  (Illustrative)', 30, DIM, hl(1), w='Medium')
    m2 = hl(2)
    if m2 > .01:
        c.text(960, 815, '2011 lab study: fastest at 4 °C, compared with 25 °C and −18 °C', 32, INK, m2, w='Medium')
    m3 = hl(3)
    if m3 > .01:
        c.check(1100, 330, 30, GR, m3, 1)
        c.text(1140, 330, 'slows mould', 30, GR, m3, 'lm', 'Bold')

def s_freezer(c, T, t):
    """The freezer: strands shiver in place among frost; a frozen loaf thaws fine."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Freezer: crystals ', INK), ('almost stop', COLD)], sw_out(T, 1))
    headline(c, [('Freeze it fresh, ', COLD), ('thaw it later', INK)], sw_in(T, 1))
    fridge(c, 470, 470, 1.1, 1, temp='−18 °C', freezer=True, glow=1)
    cx, cy, R = 1300, 500, 280
    lens(c, cx, cy, R, 1, rim=COLD)
    strands(c, cx, cy, R * .85, .12, t * .05, 1)
    for k in range(10):
        flake(c, cx + ((k * 83) % 100 - 50) * 4.6, cy + ((k * 59) % 100 - 50) * 4.6, 14, .8, col=COLD)
    tag(c, cx, 830, 'barely moving', COLD, hl(0) * fd(T(0), 1.2), size=34)
    m1 = hl(1)
    if m1 > .01:
        loaf(c, 470, 810, .4, m1)
        c.arrow(570, 810, 700, 810, INK, 5, m1, head=18)
        c.check(760, 810, 30, GR, m1, 1)

def s_rescue(c, T, t):
    """Heat past 60 °C: the purple crystals melt back into a loose orange-yellow tangle and the water slips back in; toast; a clock."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Staling can be ', INK), ('undone', GR)], sw_out(T, 1))
    headline(c, [('Past ', INK), ('60 °C', HEAT), (': crystals melt', XTAL)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Toast is ', INK), ('soft inside', HEAT)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Cool down, and the ', INK), ('clock restarts', XTAL)], sw_in(T, 3))
    v = .25 + .5 * fd(T(1), 0, 2.2) if T(1) > -.1 else .25
    melt = fd(T(1), 1.6, 1.6) if T(1) > -.1 else 0.0
    if hl(3) > .01: melt = 1 - .35 * fd(T(3), .6, 3.0)
    cx, cy, R = 760, 550, 250
    c.rr(cx - R - 50, cy - R - 35, cx + R + 50, cy + R + 35, 30, (60, 40, 40), .5 + .5 * hl(1) * (1 - hl(3)), outline=HEAT, ow=4)
    lens(c, cx, cy, R, 1, rim=lerpc(XTAL, HEAT, melt))
    strands(c, cx, cy, R * .85, 1 - melt, t, 1, heat=.4 * melt * (1 - hl(3)), water_in=1 - melt)
    thermo(c, 1260, 540, v, max(.4, hl(1)))
    m2 = hl(2)
    if m2 > .01:
        bread_slice(c, 1600, 500, .8, m2 * (1 - hl(3)), toast=.6)
        c.text(1600, 720, 'toast', 40, HEAT, m2 * (1 - hl(3)), w='Bold')
    m3 = hl(3)
    if m3 > .01:
        clock(c, 1600, 500, 110, t, m3, col=XTAL)
        c.text(1600, 680, 'eat it while warm', 36, INK, m3, w='Bold')

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', YE)], 1)
    cols = ((1, 'Not dried out', 'starch packs', 'into crystals', XTAL),
            (2, 'Fridge: faster', 'freezer: almost', 'stops it', COLD),
            (3, 'Heat past 60 °C', 'melts the crystals', 'so it softens', HEAT))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            strands(c, x, 430 + dy, 120, 1.0, t, a, CARD, water=0)
        elif ln == 2:
            fridge(c, x - 80, 440 + dy, .4, a, CARD); fridge(c, x + 90, 450 + dy, .4, a, CARD, temp='', freezer=True)
        else:
            bread_slice(c, x - 40, 430 + dy, .45, a, CARD, toast=.6)
            c.text(x + 130, 430 + dy, '60 °C', 40, HEAT, a, w='Bold', bg=CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A fridge with a stale loaf beside it; kept clear of the bottom-right corner."""
    fridge(c, 1400, 330, .85, 1, glow=1)
    loaf(c, 1660, 420, .55, 1, stale=1)
    tag(c, 1660, 260, 'STALE', XTAL, 1, size=40)

SCENES = [
 ('THE SEALED LOAF', ["In 1852, a scientist sealed bread so no water could escape.",
                      "It went stale anyway.",
                      "So stale bread isn't dried-out bread. And putting it in the fridge makes it go stale faster."], s_hook),
 ('THE USUAL GUESS', ["It feels like bread goes stale because it dries out, like a sponge left in the sun.",
                      "It gets hard, crumbly, and dry in your mouth.",
                      "But that sealed bread kept its water. The scientist, Jean-Baptiste Boussingault, showed it went hard anyway."], s_guess),
 ('INSIDE A SLICE', ["To see what's really going on, zoom into a slice.",
                     "Bread is mostly starch. In flour, starch sits in tiny, tightly packed grains.",
                     "In the hot oven, those grains soak up water, swell, and loosen into long starch molecules.",
                     "That soft, jumbled tangle is what makes fresh bread soft."], s_inside),
 ('THE SLOW LINE-UP', ["But as the bread cools and sits, those starch molecules slowly start lining up again.",
                       "Like a messy pile of pencils sorting itself, bit by bit, into a neat box.",
                       "They pack into tiny crystals. And to build them, the starch pulls water out of the rest of the crumb.",
                       "So the water is still in the bread. It's just locked away, and the crumb goes firm. Food scientists call this retrogradation."], s_lineup),
 ('QUICK QUESTION', ["Quick question. Where does bread go stale fastest: on the counter, in the fridge, or in the freezer?"], s_quiz),
 ('THE FRIDGE', ["The fridge.",
                 "Starch crystals form fastest at cool temperatures just above freezing. That's exactly where a fridge sits, around four degrees.",
                 "In a 2011 lab study, starch crystallised fastest at four degrees, compared with twenty-five degrees and minus eighteen degrees.",
                 "The fridge does slow down mould. But for soft bread, it's the worst place."], s_fridge),
 ('THE FREEZER', ["The freezer is different. At around minus eighteen degrees, the starch molecules can barely move, so crystals almost stop forming.",
                  "That's why bread frozen while it's fresh can be thawed and still taste good."], s_freezer),
 ('THE RESCUE', ["And here's the best part. Staling can be undone.",
                 "Heat the bread past about sixty degrees Celsius, and the crystals melt apart. Water slips back in between the starch molecules.",
                 "That's why toast is soft inside, and why a slightly stale loaf comes back to life after a few minutes in a hot oven.",
                 "But once it cools down, the starch starts lining up again. So eat it while it's warm."], s_rescue),
 ('RECAP', ["Three things to keep.",
            "One: stale bread isn't dried out. Its starch is slowly packing into crystals.",
            "Two: the fridge speeds that up. The freezer almost stops it.",
            "Three: heat above sixty degrees melts the crystals, so warming bread softens it again.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Why does bread go ', INK), ('stale', XTAL), ('?', INK)], sw_out(T, 1), size=80)
    headline(c, [('Not ', INK), ('dried out', HEAT)], sw_in(T, 1), size=84)
    jar(c, 960, 540, 1)
    loaf(c, 960, 600, .95, 1, GLASS, stale=fd(T(1), 4.0, 1.5) if T(1) > -.1 else 0)
    for k in range(5):
        drop(c, 780 + k * 90, 430 + 8 * math.sin(t * 2 + k), 12, WATER, .9, GLASS)
    m1 = hl(1)
    if m1 > .01:
        tag(c, 960, 840, 'sealed in 1852: still went stale', CY, m1, size=34)

def short_starch(c, T, t):
    """Line 0: loose tangle. Line 1: lines up into crystals and locks the water away."""
    s_lineup(c, lambda i: (T(1) * 1.8 if i == 0 else (T(1) - 2.2 if i == 2 else (T(1) - 5.2 if i == 3 else -99))), t, heads=False)
    headline(c, [('Baking: a soft ', INK), ('tangle', STARCH)], sw_out(T, 1))
    headline(c, [('Cooling: starch ', INK), ('lines up', XTAL)], sw_in(T, 1) * (1 - fd(T(1), 5.2, .3) if T(1) > -.1 else 1))
    headline(c, [('Water ', WATER), ('locked away', XTAL), (' = firm', INK)], fd(T(1), 5.4, .35) if T(1) > -.1 else 0)

def short_fridge(c, T, t):
    s_fridge(c, lambda i: (T(0) if i == 0 else (T(0) - .01 if i == 1 else -99)), t)
    m = hl_(T, 1)
    if m > .01:
        tag(c, 1540, 820, 'almost stops it', COLD, m, size=34)

def short_fix(c, T, t):
    s_rescue(c, lambda i: (T(0) + 2.0 if i == 0 else (T(0) - .01 if i == 1 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Why does bread go stale?",
                   "Not because it dries out. In 1852, a scientist sealed bread so no water could escape, and it still went stale."], short_hook),
 ('THE STARCH', ["Baking loosens the starch in bread into a soft, jumbled tangle.",
                 "But as it sits, the starch slowly lines up into tiny crystals and locks the water away. So the crumb goes firm."], short_starch),
 ('THE FRIDGE', ["Those crystals form fastest just above freezing. So the fridge makes bread go stale faster.",
                 "The freezer almost stops it, so freeze the bread you won't eat soon."], short_fridge),
 ('THE FIX', ["And heat past sixty degrees melts the crystals, so warm bread, or toast, goes soft again."], short_fix),
 ('SO', ["So stale bread isn't dried out.",
         "Its starch has turned to crystals."], card("Not dried out.", "Starch crystals.", size=84)),
]
SHORT_HITS = [(4, 1, 0.0)]
