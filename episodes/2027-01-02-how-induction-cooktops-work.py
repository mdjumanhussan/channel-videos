"""Episode: induction cooktops are weird: the pan heats itself (coil, flipping field, eddy currents, resistance; why steel works
and aluminium doesn't; the magnet test; the cooler glass).
Sources: German Federal Office for Radiation Protection (BfS), 'Induction hobs' (alternating currents of about 20 to 100 kHz in
coils make the fields; rapidly changing fields induce eddy currents in conducting cookware, which heats the pan and, indirectly,
its contents; when the cookware is removed, power to the coil stops). PBS NOVA, 'How do induction stoves work?' (the coil itself
does not generate heat; alternating current makes a magnetic field that induces currents in ferromagnetic pans such as cast iron
or stainless steel alloys; the pan resists them and releases heat; won't directly heat aluminium pans or skin). HowStuffWorks,
'How Induction Cooktops Work' (eddy currents; heat mainly from resistance plus hysteresis; ferromagnetic cookware needed; copper,
aluminium and glass won't work unless an iron plate is added; cast iron and much stainless steel work; magnet test: 'If it sticks,
you're in business'). Wikipedia 'Induction cooking' (via wikiwand): skin depth at 24 kHz about 0.10 mm for carbon steel
(permeability 200), 0.43 mm copper, 0.56 mm aluminium; surface resistance relative to copper 1.28 aluminium vs 56.25 carbon steel;
hysteresis under ten percent of the heat; the cooktop shuts the element down if no pot or too small a pot; the glass-ceramic
surface is heated only by the pot.
Efficiency figures were left out on purpose: sources disagree (Energy Star 85% vs DOE measurements around 72%).
Layer thicknesses are drawn to show 'thin vs about five times thicker' and are labelled Illustrative."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Induction Cooktops Are Weird"
VOICE, SPEED = 'am_michael', 0.94
SHORT_HOOK = "Why won't this pan heat up?"          # 27 chars
HITS = [(1, 2, 0.0), (5, 2, 0.0), (8, 1, 0.0)]      # 'makes the pan heat itself'; squeezed = heat; the answer
THUMB = ['THE PAN', 'HEATS ITSELF']
THUMB_COLS = [INK, (255, 150, 60)]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.3, (0, 2): 0.3, (1, 2): 0.4, (5, 2): 0.3, (8, 1): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
CAPTION_FIXES = {'a tenth of a millimetre': '0.1 mm', 'five times': '5 times'}

# Colour code: magnetic field = CY; swirling current = YE; heat = OR; steel (works) = GR; aluminium (doesn't) = PK.
OR = (255, 150, 60); COPPER = (215, 130, 70); GLASS = (24, 26, 36); STEEL = (160, 168, 182); ALU = (200, 205, 216)
WATER = (60, 130, 220); IRON = (70, 72, 80)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=60, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        if it is None: continue
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        j = i + 1
        while j < n and items[j] is None: j += 1
        a_out = 1.0 if j >= n else (1 - fd(T(j), 0, .25) if T(j) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=60, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    while tot > 1760: size -= 2; tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def pill(c, x, y, txt, col, a, size=30, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 46
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def small(c, x, y, txt, a, col=DIM, bg=BG, size=24):
    c.text(x, y, txt, size, col, a, w='Medium', bg=bg)

# ---------- shapes ----------
def cooktop(c, x, y, w, a, warm=0.0, bg=BG):
    """Side view of the glass top (top edge at y) with the coil's wire turns underneath."""
    if a <= .01: return
    c.rr(x - w / 2, y, x + w / 2, y + 34, 10, GLASS, a, outline=(70, 76, 100), ow=2, bg=bg)
    if warm > .01: c.rr(x - w * .22, y + 2, x + w * .22, y + 14, 6, mix(OR, .5 * warm, GLASS), a, bg=GLASS)
    c.line([(x - w / 2 + 20, y + 6), (x + w / 2 - 20, y + 6)], (90, 96, 130), 2, a * .6, GLASS)
    for k in range(-5, 6):
        if k == 0: continue
        c.circ(x + k * w * .04, y + 62, w * .014 + 4, COPPER, a, bg=bg)

def pan(c, x, yb, w, a, metal=STEEL, heat=0.0, water=True, boil=0.0, t=0.0, out=None, egg=0.0, bg=BG):
    """Side view of a pan sitting with its base on y = yb."""
    if a <= .01: return
    h = w * .36
    body = mix(OR, .55 * heat, metal) if heat > .01 else metal
    c.rr(x + w / 2 - 10, yb - h + 18, x + w / 2 + w * .5, yb - h + 42, 12, IRON, a, bg=bg)
    c.rr(x - w / 2, yb - h, x + w / 2, yb, 18, body, a, outline=out, ow=4, bg=bg)
    if heat > .01: c.rr(x - w / 2 + 6, yb - 20, x + w / 2 - 6, yb - 4, 8, mix(OR, .6 + .4 * heat, body), a, bg=body)
    if water:
        c.rr(x - w / 2 + 14, yb - h + 26, x + w / 2 - 14, yb - 22, 10, WATER, a, bg=body)
        if boil > .01:
            for k in range(9):
                ph = (t * .9 + k * .37) % 1
                bx = x - w / 2 + 40 + (k * 97) % int(w - 80); by = yb - 30 - ph * (h - 70)
                c.circ(bx, by, 6 + 5 * ph, (190, 225, 255), a * boil * (1 - ph * .5), bg=WATER)
            for k in range(3):
                sx = x - w * .25 + k * w * .25; ph = (t * .5 + k * .3) % 1
                pts = [(sx + 14 * math.sin(j * .9 + t * 2 + k), yb - h - 20 - j * 14 - ph * 30) for j in range(7)]
                c.line(pts, (200, 210, 235), 4, a * boil * .55 * (1 - ph), bg)
    if egg > .01:
        c.circ(x, yb - h * .5, w * .12, (245, 245, 240), a * egg, bg=body); c.circ(x + 6, yb - h * .5 - 4, w * .045, (255, 190, 40), a * egg, bg=(245, 245, 240))

def therm(c, x, y, level, col, a, bg=BG):
    if a <= .01: return
    c.rr(x - 16, y - 140, x + 16, y + 40, 16, (50, 56, 90), a, bg=bg)
    c.circ(x, y + 52, 30, col, a, bg=bg)
    c.rr(x - 8, y + 30 - 170 * clamp(level), x + 8, y + 40, 8, col, a, bg=(50, 56, 90))

def coil_top(c, x, y, r, a, prog=1.0, glow=0.0, bg=BG):
    """Top view: flat spiral of copper wire."""
    if a <= .01: return
    c.circ(x, y, r + 30, GLASS, a, outline=(70, 76, 100), ow=3, bg=bg)
    turns = 7; n = int(400 * clamp(prog))
    pts = [(x + (14 + (r - 14) * j / 400) * math.cos(j / 400 * turns * 6.283), y + (14 + (r - 14) * j / 400) * math.sin(j / 400 * turns * 6.283)) for j in range(n)]
    c.line(pts, mix(CY, glow, COPPER) if glow > .01 else COPPER, 7, a, GLASS)

def field(c, x, y, a, t, spread=300, n=4, bg=BG):
    """Magnetic field loops rising from a coil at (x, y); brightness pulses as the field flips."""
    if a <= .01: return
    pulse = .55 + .45 * abs(math.sin(t * 5))
    for k in range(1, n + 1):
        rx = spread * k / n; ry = 60 + 70 * k
        pts = [(x + rx * math.cos(u / 40 * math.pi), y - ry * math.sin(u / 40 * math.pi)) for u in range(41)]
        c.line(pts, CY, 4, a * pulse * (1 - k * .12), bg)

def swirls(c, x, y, r, a, t, col=YE, n=5, heat=0.0, bg=STEEL):
    """Top view of a pan base (disc) with eddy-current loops circling inside it."""
    if a <= .01: return
    base = mix(OR, .6 * heat, STEEL) if heat > .01 else STEEL
    c.circ(x, y, r, base, a, outline=(90, 96, 120), ow=5, bg=BG)
    for k in range(n):
        ang = k / n * 6.283 + .3; cx, cy = x + r * .5 * math.cos(ang), y + r * .5 * math.sin(ang)
        rr_ = r * .26
        pts = [(cx + rr_ * math.cos(u / 20 * 5.2 + t * 3), cy + rr_ * math.sin(u / 20 * 5.2 + t * 3)) for u in range(21)]
        c.line(pts, col, 6, a, base)
        e = 5.2 + t * 3; hx, hy = cx + rr_ * math.cos(e), cy + rr_ * math.sin(e)
        c.circ(hx, hy, 9, col, a, bg=base)
    c.circ(x, y, r * .2, mix(col, .6, base), a * .8, bg=base)

def magnet(c, x, y, a, s=1.0, bg=BG):
    if a <= .01: return
    c.rr(x - 60 * s, y - 34 * s, x, y + 34 * s, 10 * s, (230, 70, 80), a, bg=bg)
    c.rr(x, y - 34 * s, x + 60 * s, y + 34 * s, 10 * s, (70, 120, 230), a, bg=bg)
    c.text(x - 30 * s, y, 'N', int(32 * s), INK, a, w='Bold', bg=(230, 70, 80)); c.text(x + 30 * s, y, 'S', int(32 * s), INK, a, w='Bold', bg=(70, 120, 230))

def layer(c, x, y, w, h, thick, a, t, metal=STEEL, lab='', col=GR, glow=0.0, speed=1.0, bg=BG):
    """Cross-section of a pan base (zoomed): the current flows in a bottom layer of height `thick`."""
    if a <= .01: return
    c.rr(x - w / 2, y - h, x + w / 2, y, 14, metal, a, outline=col, ow=4, bg=bg)
    lc = mix(OR, glow, YE) if glow > .01 else YE
    c.rr(x - w / 2 + 4, y - thick, x + w / 2 - 4, y - 4, 8, mix(lc, .55, metal), a, bg=metal)
    for k in range(14):
        ph = (t * .35 * speed + k / 14) % 1
        c.circ(x - w / 2 + 16 + ph * (w - 32), y - 4 - (thick - 8) * ((k * 37) % 10) / 10 - 4, 6, lc, a, bg=metal)
    if lab: c.text(x, y - h - 40, lab, 40, col, a, w='Bold', bg=bg)

def crossmark(c, x, y, r, a): c.circ(x, y, r, CARD, a, outline=PK, ow=4); c.cross(x, y, r * 1.2, PK, a)

# ---------- scenes ----------
def s_hook(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('A ', INK), ('steel', GR), (' pan on an induction cooktop: it boils', INK)],
                     [('An ', INK), ('aluminium', PK), (' pan, same spot, same setting: cold', INK)],
                     [('Same cooktop. Same water. ', INK), ('Why?', YE)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        cooktop(c, 960, 700, 900, a0)
        pan(c, 960, 700, 480, a0, STEEL, heat=.3 * fd(T(0), .5, 2), boil=fd(T(0), 1.0, 1.5), t=t, out=GR)
        therm(c, 1480, 520, .2 + .7 * fd(T(0), .5, 2.5), OR, a0)
        return
    for x, metal, col, boil, lvl, lab in ((560, STEEL, GR, 1.0, .9, 'steel'), (1360, ALU, PK, 0.0, .15, 'aluminium')):
        cooktop(c, x, 700, 620, m1)
        pan(c, x, 700, 360, m1, metal, boil=boil, t=t, out=col)
        c.text(x - 40, 770 + 34, lab, 40, col, m1, w='Bold')
        therm(c, x + 250, 470, lvl, OR if boil else CY, m1)
    if m2 > .01: c.text(960, 470, '?', 180, YE, m2 * fd(T(2), .2, .3), w='Bold')

def s_under(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('No ', INK), ('flame', OR), ('. No glowing ', INK), ('red ring', PK), ('.', INK)],
                     [('Under the glass: a flat ', INK), ('coil of copper wire', OR)],
                     [('It makes the ', INK), ('pan', GR), (' heat ', INK), ('itself', OR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        for k, x in enumerate((640, 1280)):
            aa = a0 * fd(T(0), k * .9, .4)
            c.rr(x - 200, 360, x + 200, 760, 34, CARD, aa, outline=(60, 70, 120), ow=3)
            if k == 0:
                for j, (dx, hh) in enumerate(((-50, 110), (0, 160), (50, 110))):
                    c.circ(x + dx, 620 - hh * .3, 34, OR, aa * .9, bg=CARD); c.circ(x + dx, 600 - hh * .6, 18, YE, aa * .9, bg=CARD)
                small(c, x, 720, 'flame', aa, INK, CARD, 30)
            else:
                c.circ(x, 560, 110, None, aa, outline=PK, ow=14, bg=CARD); c.circ(x, 560, 60, None, aa, outline=PK, ow=10, bg=CARD)
                small(c, x, 720, 'glowing ring', aa, INK, CARD, 30)
            c.cross(x, 560, 230, INK, aa * fd(T(0), k * .9 + .6, .3) * .85)
        return
    if m2 < .01:
        coil_top(c, 960, 540, 250, m1, fd(T(1), .1, 2.0))
        small(c, 960, 840, 'seen from above, with the glass see-through', m1, DIM, size=28)
        pill(c, 1420, 380, 'copper coil', OR, m1 * fd(T(1), 1.0, .4), 32)
        return
    cooktop(c, 960, 700, 1000, m2)
    pan(c, 960, 700, 520, m2, STEEL, heat=fd(T(2), .4, 1.2), water=False, out=GR)
    pill(c, 960, 430, 'heat is made here, in the pan', OR, m2 * fd(T(2), .8, .4), 32)
    c.arrow(960, 470, 960, 640, OR, 6, m2 * fd(T(2), .8, .4), 22)
    small(c, 960, 830, 'the coil itself does not heat up', m2 * fd(T(2), 1.4, .4), DIM, size=30)

def s_field(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('The current in the coil ', INK), ('flips direction', YE), (' tens of thousands of times a second', INK)],
                     [('That makes a flipping ', INK), ('magnetic field', CY), (', up through the glass', INK)]], size=56)
    m1 = hl(1)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        y = 560; c.rr(360, y - 40, 1560, y + 40, 40, COPPER, a0)
        d = 1 if math.sin(t * 4) > 0 else -1
        for k in range(5):
            x = 520 + k * 220
            c.arrow(x - 60 * d, y, x + 60 * d, y, INK, 7, a0, 24)
        c.text(960, 690, 'this way' if d > 0 else 'that way', 44, YE, a0, w='Bold')
        small(c, 960, 800, 'about 20,000 to 100,000 back-and-forth cycles a second', a0 * fd(T(0), 1.2, .4), INK, size=32)
        return
    cooktop(c, 960, 760, 1100, m1)
    field(c, 960, 790, m1 * fd(T(1), .2, .6), t, 420)
    pan(c, 960, 760, 480, m1 * fd(T(1), 1.0, .5), STEEL, water=False, out=GR)
    pill(c, 1500, 420, 'magnetic field', CY, m1 * fd(T(1), .6, .4), 32)

def s_swirl(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('A changing field pushes on the ', INK), ('electrons', YE), (' in metal', INK)],
                     [('In the pan\'s base, currents ', INK), ('swirl in circles', YE)],
                     [('They\'re called ', INK), ('eddy currents', YE)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        c.rr(360, 380, 1560, 700, 30, STEEL, a0, outline=(90, 96, 120), ow=4)
        small(c, 960, 350, 'the metal of the pan\'s base, up close', a0, DIM, size=28)
        for k in range(36):
            r, q = divmod(k, 9)
            jx = 8 * math.sin(t * 9 + k) * fd(T(0), .8, .4)
            c.circ(470 + q * 122 + jx, 440 + r * 72, 12, YE, a0, bg=STEEL)
        pill(c, 960, 790, 'electrons get a push', YE, a0 * fd(T(0), 1.0, .4), 30)
        return
    swirls(c, 720, 540, 250, m1, t)
    small(c, 720, 830, 'the pan\'s base, seen from below', m1, DIM, size=28)
    c.circ(1370, 520, 150, (140, 80, 40), m1 * fd(T(1), 1.2, .4), outline=INK, ow=6)
    pts = [(1370 + (20 + 100 * j / 60) * math.cos(j / 60 * 15 + t * 4), 520 + (20 + 100 * j / 60) * math.sin(j / 60 * 15 + t * 4)) for j in range(60)]
    c.line(pts, (220, 170, 120), 5, m1 * fd(T(1), 1.2, .4), (140, 80, 40))
    small(c, 1370, 720, 'like stirred tea', m1 * fd(T(1), 1.2, .4), INK, size=30)
    pill(c, 1370, 800, 'eddy currents', YE, m2, 34)

def s_heat(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Metal ', INK), ('resists', PK), (' those currents: they turn into ', INK), ('heat', OR)],
                     [('Same reason a ', INK), ('toaster\'s wires', OR), (' glow', INK)],
                     [('The pan\'s base ', INK), ('is the heater', OR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        swirls(c, 960, 540, 260, a0, t, heat=fd(T(0), .8, 2.0))
        pill(c, 960, 840, 'resistance turns current into heat', OR, a0 * fd(T(0), 1.2, .4), 30)
        return
    if m2 < .01:
        c.rr(620, 380, 1300, 760, 60, (200, 200, 210), m1)
        for k in range(3):
            x0 = 700 + k * 200
            c.rr(x0, 420, x0 + 160, 640, 20, (40, 40, 50), m1, bg=(200, 200, 210))
            pts = [(x0 + 20 + (j % 2) * 120, 440 + j * 20) for j in range(10)]
            c.line(pts, mix(OR, fd(T(1), .3, 1.0), (120, 60, 40)), 5, m1, (40, 40, 50))
        c.rr(1300, 520, 1360, 560, 10, (120, 120, 130), m1)
        small(c, 960, 820, 'current through a wire that resists it: heat', m1, INK, size=30)
        return
    cooktop(c, 960, 720, 1000, m2)
    pan(c, 960, 720, 560, m2, STEEL, heat=1.0, water=False, egg=fd(T(2), .6, .4), out=GR)
    pill(c, 960, 850, 'the heater', OR, m2 * fd(T(2), .3, .4), 28)

def s_steel(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Iron and steel are ', INK), ('magnetic', GR)],
                     [('The current is squeezed into a layer about ', INK), ('0.1 mm', YE), (' thin', INK)],
                     [('A narrow path = ', INK), ('more resistance', PK), (' = ', INK), ('more heat', OR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        pan(c, 820, 700, 460, a0, STEEL, water=False, out=GR)
        s = fd(T(0), .5, .6)
        magnet(c, 1400 - 580 * s, 560 + 180 * s, a0, 1.2)
        if s > .99: c.check(1120, 760, 50, GR, a0, fd(T(0), 1.1, .5))
        c.text(820, 480, 'steel', 44, GR, a0, w='Bold')
        return
    if m2 < .01:
        layer(c, 960, 700, 900, 320, 26, m1, t, STEEL, 'steel pan base, zoomed in', GR, speed=.5)
        pill(c, 960, 790, 'current flows only in this thin layer', YE, m1 * fd(T(1), .8, .4), 30)
        small(c, 960, 850, 'Illustrative scale', m1, DIM)
        return
    for k, (w_, lab, col) in enumerate(((300, 'wide path', DIM), (70, 'narrow path', OR))):
        x = 620 + k * 680; aa = m2 * fd(T(2), k * .8, .4)
        c.rr(x - 260, 330, x + 260, 760, 30, CARD, aa, outline=col, ow=3)
        c.rr(x - 240, 480, x - w_ / 2, 620, 8, (60, 70, 110), aa, bg=CARD); c.rr(x + w_ / 2, 480, x + 240, 620, 8, (60, 70, 110), aa, bg=CARD)
        for j in range(12):
            ph = (t * (.5 if k else 1.0) + j / 12) % 1
            yy = 380 + ph * 280; xx = x + (((j * 53) % 100) - 50) / 100 * (min(w_, 200) if .33 < ph < .67 else 200)
            c.circ(xx, yy, 11, YE, aa, bg=CARD)
        c.text(x, 720, lab, 36, col, aa, w='Bold', bg=CARD)
    small(c, 960, 830, 'like a crowd pushed through a narrow doorway', m2, INK, size=30)

def s_alu(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Aluminium', PK), (' and copper: not magnetic, and they carry current ', INK), ('easily', PK)],
                     [('The swirls spread into a layer about ', INK), ('5 times thicker', PK)],
                     [('Little struggle, ', INK), ('little heat', CY), ('. Many cooktops won\'t switch on.', INK)]], size=56)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        pan(c, 820, 700, 460, a0, ALU, water=False, out=PK)
        s = fd(T(0), .5, .6); drop = fd(T(0), 1.3, .6)
        magnet(c, 1400 - 580 * s, 560 + 180 * s + 110 * drop, a0 * (1 - .6 * drop), 1.2)
        if drop > .2: crossmark(c, 1120, 760, 44, a0 * drop)
        c.text(820, 480, 'aluminium', 44, PK, a0, w='Bold')
        return
    if m2 < .01:
        layer(c, 560, 720, 620, 300, 24, m1, t, STEEL, 'steel', GR, speed=.5)
        layer(c, 1360, 720, 620, 300, 120, m1 * fd(T(1), .5, .4), t, ALU, 'aluminium', PK, speed=1.6)
        small(c, 960, 800, 'Illustrative scale: current layer thickness', m1, DIM, size=26)
        return
    therm(c, 700, 480, .15, CY, m2)
    pan(c, 1120, 690, 380, m2, ALU, water=True, out=PK)
    cooktop(c, 1120, 690, 640, m2)
    blink = .5 + .5 * math.sin(t * 6)
    c.rr(1520, 420, 1760, 540, 20, (10, 12, 20), m2 * fd(T(2), 1.0, .4), outline=PK, ow=3)
    c.text(1640, 480, 'no pan?', 40, PK, m2 * fd(T(2), 1.0, .4) * blink, w='Bold', bg=(10, 12, 20))

def s_magnet(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Will your pan work? Grab a ', INK), ('fridge magnet', YE)],
                     [('It sticks to the base? ', INK), ('It works.', GR), (' Cast iron, many stainless pans', INK)],
                     [('Aluminium, copper, glass: ', INK), ('no', PK), (', unless there\'s a steel plate in the base', INK)]], size=54)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        c.circ(820, 540, 230, STEEL, a0, outline=(90, 96, 120), ow=6)
        small(c, 820, 820, 'the base of your pan', a0, DIM, size=28)
        s = fd(T(0), .6, .8)
        magnet(c, 1450 - 630 * s, 540, a0, 1.3)
        return
    items = ((GR, 'cast iron', IRON, True), (GR, 'stainless steel*', STEEL, True), (PK, 'aluminium', ALU, False),
             (PK, 'copper', COPPER, False), (PK, 'glass', (120, 170, 190), False))
    for k, (col, lab, metal, ok) in enumerate(items):
        aa = (m1 if ok else m2) * fd((T(1) if ok else T(2)), .2 + (k % 3) * .4, .4)
        x = 330 + k * 315
        c.circ(x, 520, 110, metal, aa, outline=col, ow=5)
        if ok: magnet(c, x, 520, aa, .8, metal); c.check(x + 90, 390, 34, GR, aa)
        else: crossmark(c, x + 90, 390, 32, aa)
        c.text(x, 690, lab, 32, col, aa, w='Bold')
    small(c, 650, 760, '*many, not all: test yours', m1, DIM, size=26)
    small(c, 1270, 760, 'unless a steel plate is built into the base', m2, DIM, size=26)

def s_cool(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('The glass only warms up from ', INK), ('touching the hot pan', OR)],
                     [('Lift the pan: the coil stops. ', INK), ('No pan, no heat.', CY)],
                     [('Still, the glass can be ', INK), ('hot after cooking', OR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    lift = 220 * fd(T(1), .3, .8) if m1 > .01 else 0
    cooktop(c, 960, 720, 1100, a0, warm=1.0 if m2 > .01 else .8)
    if m1 < .01: field(c, 960, 750, a0 * .6, t, 380)
    if m2 < .01:
        pan(c, 960, 720 - lift, 520, a0, STEEL, heat=.8, boil=1.0, t=t, out=GR)
    if m1 > .01 and m2 < .01:
        pill(c, 1500, 470, 'field off', CY, m1 * fd(T(1), 1.0, .4), 32)
    if m2 > .01:
        c.rr(720, 400, 1200, 560, 30, CARD, m2, outline=OR, ow=4)
        c.text(960, 450, 'CAREFUL', 44, OR, m2, w='Bold', bg=CARD)
        small(c, 960, 510, 'the pan warmed the glass', m2, INK, CARD, 30)

def s_answer(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('So why does ', INK), ('steel', GR), (' boil and ', INK), ('aluminium', PK), (' stay cold?', INK)],
                     [('The cooktop makes ', INK), ('swirling currents', YE), (' inside the pan', INK)],
                     [('Magnetic metal ', GR), ('squeezes them', YE), (' into ', INK), ('real heat', OR)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m1 < .01:
        s_hook(c, lambda i: 9 if i < 2 else -99, t, hd=False); return
    if m2 < .01:
        cooktop(c, 960, 760, 1100, m1); field(c, 960, 790, m1, t, 420)
        swirls(c, 960, 500, 190, m1, t)
        return
    layer(c, 560, 720, 620, 300, 24, m2, t, STEEL, 'steel: squeezed', GR, glow=fd(T(2), .5, 1.0), speed=.5)
    layer(c, 1360, 720, 620, 300, 120, m2, t, ALU, 'aluminium: spread out', PK, speed=1.6)
    small(c, 960, 800, 'Illustrative scale', m2, DIM, size=26)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'The coil makes', 'a flipping magnetic field', 'not heat', CY),
            (2, 'It swirls currents', 'in the pan, and resistance', 'turns them into heat', OR),
            (3, 'Magnet sticks', 'to the base?', 'The pan will work', GR))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 400 + (ln - 1) * 560; dy = 50 * (1 - m); a = .35 + .65 * m
        c.rr(x - 240, 280 + dy, x + 240, 780 + dy, 34, CARD, a, outline=col, ow=4)
        c.text(x, 340 + dy, str(ln), 60, col, a, w='Bold', bg=CARD)
        if ln == 1: coil_top(c, x, 480 + dy, 70, a, bg=CARD)
        elif ln == 2: swirls(c, x, 480 + dy, 90, a, t, heat=.6 * m, n=3)
        else: magnet(c, x, 480 + dy, a, 1.0, CARD)
        c.text(x, 620 + dy, l1, 36, col, a, w='Bold', bg=CARD)
        c.text(x, 668 + dy, l2, 30, INK, a, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 30, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    cooktop(c, 1500, 760, 700, 1)
    field(c, 1500, 790, .8, .3, 330)
    pan(c, 1480, 600, 460, 1, STEEL, heat=1.0, boil=1.0, t=1.3, water=True, out=OR)

SCENES = [
 ('THE PUZZLE', ["Put a steel pan of water on an induction cooktop, and it boils in minutes.",
                 "Put an aluminium pan in the same spot, on the same setting, and it just sits there, cold.",
                 "Same cooktop. Same water. So why does one pan heat up, and the other doesn't?"], s_hook),
 ('UNDER THE GLASS', ["Look for the heat, and you won't find it. There's no flame, and no glowing red ring.",
                      "Under the glass sits a flat coil of copper wire.",
                      "The cooktop doesn't heat itself. It makes the pan heat itself."], s_under),
 ('THE FIELD', ["Electric current runs through that coil, and it flips direction tens of thousands of times a second.",
                "That makes a magnetic field that flips just as fast, and it reaches up through the glass, into the pan."], s_field),
 ('SWIRLS', ["A changing magnetic field pushes on the electrons inside metal.",
             "So in the base of the pan, electric currents start to swirl in circles, like tea when you stir it.",
             "They're called eddy currents."], s_swirl),
 ('HEAT', ["Metal resists those currents, and that resistance turns them into heat.",
           "It's the same reason the wires in a toaster glow when current runs through them.",
           "So the base of the pan becomes the heater, right under your food."], s_heat),
 ('WHY STEEL WORKS', ["Iron and steel are magnetic, and that changes everything.",
                      "The field squeezes the swirling current into a very thin layer at the bottom, about a tenth of a millimetre.",
                      "Push a current through a narrow path, like a crowd through a small doorway, and it meets far more resistance. So, far more heat."], s_steel),
 ('WHY ALUMINIUM DOESN\'T', ["Aluminium and copper aren't magnetic, and they carry current very easily.",
                             "So the swirls spread into a layer about five times thicker, and flow with little struggle.",
                             "Little struggle means little heat. Many cooktops sense this, and won't even switch on."], s_alu),
 ('THE MAGNET TEST', ["Want to know if your pan will work? Grab a fridge magnet.",
                      "If it sticks firmly to the base, the pan will work. Cast iron does, and so do many stainless steel pans.",
                      "Aluminium, copper and glass won't, unless a steel plate is built into the base."], s_magnet),
 ('THE ANSWER', ["So why does the steel pan boil, while the aluminium one stays cold?",
                 "Because an induction cooktop doesn't make heat. It makes swirling currents inside the pan.",
                 "And magnetic metal squeezes them tight enough to turn into real heat."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: the coil makes a fast-flipping magnetic field, not heat.",
            "Two: that field swirls currents in the pan, and the pan's resistance turns them into heat.",
            "Three: if a magnet sticks to the base, the pan will work.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: steel boils, line 1: aluminium stays cold (s_hook 0, 1)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else -99)), t, hd=False)
    headline(c, [('Steel', GR), (' pan: boils', INK)], fd(T(0), 0, .3) * (1 - hl_(T, 1)))
    headline(c, [('Aluminium', PK), (' pan: cold. ', INK), ('Why?', YE)], hl_(T, 1))

def short_field(c, T, t):
    """Line 0: the flipping field (s_field 1); line 1: swirls turning to heat (s_heat 0)."""
    if T(1) < -.05:
        s_field(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else -99)), t, hd=False)
        headline(c, [('A coil makes a ', INK), ('flipping magnetic field', CY)], fd(T(0), 0, .3))
    else:
        s_heat(c, lambda i: (T(1) if i == 0 else -99), t, hd=False)
        headline(c, [('Currents ', INK), ('swirl', YE), (' in the pan: ', INK), ('heat', OR)], fd(T(1), 0, .3))

def short_why(c, T, t):
    """Line 0: steel squeezes the current (s_steel 1); line 1: aluminium spreads it (s_alu 1)."""
    if T(1) < -.05:
        s_steel(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else -99)), t, hd=False)
        headline(c, [('Steel', GR), (': squeezed thin = ', INK), ('lots of heat', OR)], fd(T(0), 0, .3))
    else:
        s_alu(c, lambda i: (T(1) + 3 if i == 0 else (T(1) if i == 1 else -99)), t, hd=False)
        headline(c, [('Aluminium', PK), (': spread out = ', INK), ('little heat', CY)], fd(T(1), 0, .3))

SHORT_SCENES = [
 ('THE PUZZLE', ["On an induction cooktop, a steel pan of water boils in minutes.",
                 "An aluminium pan, same spot, same setting, stays cold. Why?"], short_hook),
 ('HOW IT WORKS', ["Under the glass, a coil makes a magnetic field that flips tens of thousands of times a second.",
                   "It makes currents swirl in the base of the pan, and the metal resists them. That turns them into heat."], short_field),
 ('STEEL VS ALUMINIUM', ["Steel is magnetic, so the current gets squeezed into a very thin layer. That means lots of heat.",
                         "Aluminium isn't, so the current spreads out and flows easily. Almost no heat."], short_why),
 ('SO', ["So the pan is the heater, not the cooktop.",
         "Check yours: if a fridge magnet sticks to the base, it will work."], card('The pan is the heater.', 'Magnet sticks? It works.', size=76)),
]
SHORT_HITS = [(3, 0, 0.0)]
