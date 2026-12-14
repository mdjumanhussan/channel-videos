"""Episode: how a phone takes a bright, clear photo in the dark (night mode = burst, align, average).
Sources: Marc Levoy and Yael Pritch, Google Research blog 'Night Sight: Seeing in the Dark on Pixel Phones' (14 Nov 2018):
long exposures blur from hand shake and moving subjects; optical stabilisation helps only up to about 1/8 s and not with
moving objects; Night Sight captures up to 15 frames handheld, each up to 333 ms (about 5 s in total), or 6 frames of up to
1 s on a tripod; frames are aligned and merged, pieces that can't be aligned are rejected; merging reduces shot noise
(natural variation in the number of photons) and read noise; Night Sight cannot work in complete darkness.
MacRumors 'Night Mode on iPhone' guide: turns on automatically in low light; a series of images over 1 to 30 seconds;
the A13 aligns the frames, discards blurry ones and fuses the sharpest; a 30-second shot needs a tripod.
MIT computational photography book (people.csail.mit.edu/fredo/comp-photo-book), 10.1 'Denoising by averaging': averaging
N frames keeps the true value while the noise falls as 1/sqrt(N); halving the noise costs four times the frames;
100 frames give a 10x cleaner image, not 100x; alignment must come first.
The bathroom-scale readings are illustrative and labelled so on screen."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Phones See in the Dark'
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = 'How does your phone see in the dark?'          # 36 chars
HITS = [(0, 2, 0.0), (5, 2, 0.0), (7, 0, 0.0)]              # "takes many", "noise cancels", "one hundred"
THUMB = ['YOUR NIGHT PHOTO', 'IS MANY PHOTOS', 'STACKED']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.3, (6, 0): 3.4, (7, 0): 0.4}
SHORT_PAUSES = {(0, 0): 0.2, (2, 0): 0.3}
QZ = 7.2                                                     # length of the quiz line (set from tl.json after audio)

# Colour code: LIGHT yellow; NOISE pink (the enemy); the real SCENE cyan; night purple; good green.
LIGHT = YE; NOISE = PK; SCENE = CY; NIGHT = PU
QUIZ = (24, 52, 58); DARK = (8, 10, 22)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def lerp(c1, c2, q):
    q = clamp(q); return tuple(int(a + (b - a) * q) for a, b in zip(c1, c2))

def heads(c, T, items, size=78):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=78, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=34, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

# ---------- the little night street, drawn inside any box ----------
BLD = [(.04, .22, .38), (.25, .43, .52), (.60, .77, .30), (.80, .97, .46)]

def motion_blur(c, x0, y0, x1, y1, dx, n=7):
    """Smear the pixels already drawn in this box sideways (hand shake), by averaging shifted copies."""
    k = c.k; b = [int(v * k) for v in (x0, y0, x1, y1)]
    acc = c.img.crop(b)
    for i in range(1, n):
        s = int((i / (n - 1) - .5) * dx * k)
        acc = Image.blend(acc, c.img.crop((b[0] - s, b[1], b[2] - s, b[3])), 1 / (i + 1))
    c.img.paste(acc, (b[0], b[1]))

def street(c, cx, cy, w, h, br=1.0, noise=0.0, seed=0, a=1.0, blur=0.0, walker=None, outline=DIM, bg=BG):
    """A night street (sky, moon, buildings with lit windows, a lamp, a road) in a w x h card centred on (cx, cy).
    br 0..1 brightness, noise 0..1 grain, blur in px of sideways smear, walker = x fraction of a walking person."""
    if a <= .01: return
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    sky = lerp(DARK, (64, 92, 150), br)
    c.rr(x0, y0, x1, y1, 10, sky, a, bg=bg)
    c.circ(x0 + .84 * w, y0 + .17 * h, .065 * h, lerp((50, 50, 60), (250, 245, 220), .25 + .75 * br), a, bg=sky)
    gy = y0 + .80 * h
    for j, (f0, f1, ft) in enumerate(BLD):
        bc = lerp((12, 14, 28), (96 + j * 8, 88, 130 - j * 6), br)
        c.rr(x0 + f0 * w, y0 + ft * h, x0 + f1 * w, gy, 4, bc, a, bg=sky)
        cols = 3; rows = int((gy - (y0 + ft * h)) / (.1 * h))
        for r in range(rows):
            for q in range(cols):
                lit = (j * 5 + r * 3 + q * 7) % 4 != 0
                wc = lerp((70, 58, 20), LIGHT, .35 + .65 * br) if lit else lerp((6, 8, 16), (60, 60, 90), br)
                wx = x0 + (f0 + (f1 - f0) * (q + .5) / cols) * w; wy = y0 + ft * h + (r + .6) * .1 * h
                c.rr(wx - .018 * w, wy - .025 * h, wx + .018 * w, wy + .025 * h, 2, wc, a, bg=bc)
    lx = x0 + .52 * w
    c.line([(lx, gy), (lx, y0 + .42 * h)], lerp((30, 30, 40), (150, 150, 170), br), max(3, .008 * w), a, sky)
    c.circ(lx, y0 + .42 * h, .03 * h + 2, LIGHT, a, bg=sky)
    c.rr(x0, gy, x1, y1, 8, lerp((10, 10, 18), (70, 72, 88), br), a, bg=bg)
    for k in range(5):
        dx = x0 + (.08 + k * .2) * w
        c.rr(dx, gy + .09 * h, dx + .08 * w, gy + .11 * h, 2, lerp((40, 40, 50), (220, 220, 200), br), a, bg=bg)
    if walker is not None:
        px, py, s = x0 + walker * w, gy - .02 * h, h / 300
        col = lerp((40, 36, 60), (230, 120, 90), br)
        c.circ(px, py - 70 * s, 11 * s, col, a, bg=sky); c.rr(px - 12 * s, py - 58 * s, px + 12 * s, py - 18 * s, 8 * s, col, a, bg=sky)
        c.line([(px - 4 * s, py - 20 * s), (px - 14 * s, py)], col, 6 * s, a, sky); c.line([(px + 4 * s, py - 20 * s), (px + 14 * s, py)], col, 6 * s, a, sky)
    if blur > .5: motion_blur(c, x0, y0, x1, y1, blur)
    if noise > .01:
        rng = random.Random(seed)
        for k in range(int(noise * w * h / 260)):
            x = x0 + 4 + rng.random() * (w - 10); y = y0 + 4 + rng.random() * (h - 10); s = 2 + 4 * rng.random()
            col = rng.choice((NOISE, NOISE, INK, (120, 140, 255), GR))
            c.rr(x, y, x + s, y + s, 1, col, a * (.45 + .55 * rng.random()), bg=sky)
    if outline: c.rr(x0, y0, x1, y1, 10, None, a, outline=outline, ow=4, bg=bg)

def phone(c, cx, cy, w, h, a=1.0, bg=BG):
    """A phone held sideways; returns the screen box (cx, cy, w, h)."""
    if a <= .01: return (cx, cy, w - 60, h - 40)
    c.rr(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 44, (36, 40, 58), a, outline=(120, 128, 160), ow=5, bg=bg)
    c.circ(cx + w / 2 - 16, cy, 6, (70, 76, 100), a, bg=(36, 40, 58))
    return (cx - 8, cy, w - 76, h - 40)

def shake(t, amp=1.0):
    return (amp * (9 * math.sin(t * 6.3) + 5 * math.sin(t * 13.1)), amp * (6 * math.cos(t * 8.7) + 3 * math.sin(t * 15.2)))

def stopwatch(c, x, y, r, frac, col, a=1.0, bg=BG, label=None):
    """A dial with a coloured slice for 'frac' of a full turn (one second)."""
    if a <= .01: return
    c.circ(x, y, r, CARD, a, outline=INK, ow=5, bg=bg)
    c.rr(x - 14, y - r - 30, x + 14, y - r - 4, 6, INK, a, bg=bg)
    n = max(2, int(48 * frac)); pts = [(x, y)] + [(x + (r - 14) * math.sin(2 * math.pi * frac * i / n), y - (r - 14) * math.cos(2 * math.pi * frac * i / n)) for i in range(n + 1)] + [(x, y)]
    for i in range(n):                                         # filled slice as thick radial strokes
        q = 2 * math.pi * frac * i / n
        c.line([(x, y), (x + (r - 16) * math.sin(q), y - (r - 16) * math.cos(q))], col, 9, a, CARD)
    c.line(pts, col, 4, a, CARD)
    if label: c.text(x, y + r + 44, label, 34, col, a, w='Bold', bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    """A phone points at a dark street; after a few seconds the screen shows a bright, clear photo;
    then a fan of dark frames appears behind it: it took many."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A dark street at ', INK), ('night', NIGHT)],
                 [('Seconds later: ', INK), ('bright and clear', LIGHT)],
                 [('Not one photo. ', INK), ('Many.', LIGHT)]])
    m1, m2 = hl(1), hl(2)
    fan = m2
    for k in range(5, 0, -1):                                  # the burst fans out behind the phone
        dx = -80 * k * fan; dy = -26 * k * fan
        street(c, 960 + dx - 120 * fan, 560 + dy, 560, 300, br=.22, noise=.5, seed=k, a=fan * (1 - .1 * k), outline=LIGHT)
    px = 960 + 240 * fan
    sx, sy, sw, sh = phone(c, px, 560, 720 * (1 - .25 * fan), 400 * (1 - .25 * fan), fd(T(0), 0, .4))
    br = .14 + .86 * (fd(T(1), 0, 1.6) if T(1) > -.1 else 0)
    street(c, sx, sy, sw, sh, br=br, noise=.55 * (1 - br), seed=int(t * 8), a=fd(T(0), 0, .4), outline=None)
    if T(1) < 0:                                               # shutter button pulsing, then a short progress ring
        c.circ(px + 410 * (1 - .25 * fan), 560, 34 + 4 * math.sin(t * 5), INK, fd(T(0), 1.0) * .9, outline=DIM, ow=4)
    elif m2 < .5:
        p = fd(T(1), 0, 1.6)
        c.circ(px + 410, 560, 36, None, 1 - m2 * 2, outline=DIM, ow=6)
        c.line([(px + 410 + 36 * math.sin(2 * math.pi * p * i / 30), 560 - 36 * math.cos(2 * math.pi * p * i / 30)) for i in range(31)], LIGHT, 8, 1 - m2 * 2)

def bucket(c, x, y, s, level, a=1.0, col=INK, wcol=LIGHT, bg=BG):
    """A bucket of light: width s, base on y; level 0..1 shows how much it caught."""
    if a <= .01: return
    h = s * 1.1
    if level > .01:
        top = y - (h - 8) * clamp(level)
        for k in range(int(y - top) // 4 + 1):                  # fill in thin bands so it follows the slanted walls
            yy = y - 4 - k * 4
            if yy < top: break
            q = (y - yy) / h; half = s * .38 + s * .14 * q
            c.line([(x - half + 4, yy), (x + half - 4, yy)], wcol, 5, a, bg)
    c.line([(x - s * .52, y - h), (x - s * .38, y), (x + s * .38, y), (x + s * .52, y - h)], col, 5, a, bg)

def s_buckets(c, T, t):
    """A grid of pixel buckets: daylight pours in evenly; at night a drizzle lands at random and the levels differ."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('How a camera ', INK), ('catches light', LIGHT)],
                 [('Each pixel: a ', INK), ('bucket', LIGHT), (' in the rain', INK)],
                 [('Daylight pours. ', LIGHT), ('Night drizzles.', NIGHT)],
                 [('Random drops = ', INK), ('noise', NOISE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    night = fd(T(2), 1.4, 1.0) if T(2) > -.1 else 0
    rng = random.Random(7)
    lv_day = [.82 + .06 * rng.random() for _ in range(24)]
    lv_night = [.06 + .12 * rng.random() + (.18 if rng.random() > .75 else 0) for _ in range(24)]
    a_grid = fd(T(0), 0, .5)
    if m1 < .01:                                              # line 0: the sensor as a grid of tiny squares
        for r in range(6):
            for q in range(12):
                c.rr(560 + q * 68, 330 + r * 68, 616 + q * 68, 386 + r * 68, 6, CARD, a_grid, outline=SCENE, ow=2)
        tag(c, 960, 800, 'sensor: millions of pixels', SCENE, fd(T(0), .8), size=30)
        return
    for i in range(24):
        r, q = divmod(i, 8)
        x = 470 + q * 140; y = 440 + r * 160
        lv = (lv_day[i] * (1 - night) + lv_night[i] * night) * fd(T(1), .3, 1.5)
        odd = m3 * (1 if abs(lv_night[i] - .15) > .07 else 0)
        bucket(c, x, y, 96, lv, m1, col=NOISE if odd > .5 else INK)
    rate = 26 * (1 - night) + 5 * night
    for k in range(int(rate) if m2 > .01 or T(1) > 1 else 0):   # falling drops of light
        ph = (t * (1.2 - .5 * night) + k * .618) % 1
        x = 430 + ((k * 211) % 1060); y = 280 + 160 * ph
        c.circ(x, y, 6, LIGHT, m1 * math.sin(math.pi * ph))
    if m2 > .01:
        sun_a = m2 * (1 - night)
        c.circ(1700, 330, 44, LIGHT, sun_a); c.circ(1700, 330, 38, LIGHT, sun_a * night)
        c.circ(1700, 330, 40, (230, 230, 210), m2 * night)
        c.circ(1718, 318, 36, BG, m2 * night)
    if m3 > .01: tag(c, 960, 830, 'some catch more, some less: grain', NOISE, m3 * fd(T(3), 1.4), size=30)

def tripod(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    c.line([(x, y), (x - 70, y + 150)], DIM, 7, a, bg); c.line([(x, y), (x + 70, y + 150)], DIM, 7, a, bg)
    c.line([(x, y), (x, y + 150)], DIM, 7, a, bg)

def hand(c, x, y, a=1.0, bg=BG):
    if a <= .01: return
    col = (200, 150, 120)
    c.rr(x - 50, y - 10, x + 50, y + 80, 30, col, a, bg=bg)
    c.rr(x - 30, y + 70, x + 30, y + 150, 16, col, a, bg=bg)

def s_long(c, T, t):
    """Left: tripod, long exposure, sharp. Right: in the hand, long exposure, smeared. Then a stopwatch with an eighth."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Obvious fix: a ', INK), ('long exposure', LIGHT)],
                 [('In your hand: ', INK), ('blur', NOISE)],
                 [('Stabiliser: only about ', INK), ('1/8 of a second', LIGHT)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m2
    if a0 > .01:
        lx = 960 - 420 * m1
        street(c, lx, 470, 560 * (1 - .15 * m1), 310 * (1 - .15 * m1), br=.85, a=a0 * fd(T(0), 0, .5))
        tripod(c, lx, 470 + 155 * (1 - .15 * m1) + 8, a0 * fd(T(0), .4))
        if m1 > .01:
            c.check(lx - 110, 790, 46, GR, a0 * m1)
            tag(c, lx + 60, 790, 'tripod: sharp', GR, a0 * m1, size=28)
            sx, sy = shake(t, 1.0)
            street(c, 1380 + sx, 470 + sy, 480, 264, br=.85, a=a0 * m1, blur=60)
            hand(c, 1380 + sx, 610 + sy, a0 * m1)
            c.cross(1270, 800, 46, NOISE, a0 * m1 * fd(T(1), .8))
            tag(c, 1430, 800, 'hand: blur', NOISE, a0 * m1 * fd(T(1), .8), size=28)
    if m2 > .01:
        stopwatch(c, 760, 520, 170, .125, LIGHT, m2, label='about 1/8 s')
        sx, sy = shake(t * 1.3, .6)
        street(c, 1300, 480, 460, 254, br=.85, a=m2, blur=40, walker=.15 + .25 * ((t * .2) % 1))
        tag(c, 1300, 690, 'moving people still blur', NOISE, m2 * fd(T(2), 2.4), size=28)
        c.text(960, 840, 'Optical stabilisation figure: Google Pixel (2018)', 26, DIM, m2 * fd(T(2), 1.0), w='Regular')

def s_many(c, T, t):
    """A strip of up to 15 short frames fills in, with a timer; then one frame, big: sharp, but dark and grainy."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Smarter: ', INK), ('many short photos', LIGHT)],
                 [('Up to ', INK), ('15 frames', LIGHT), (', about ', INK), ('5 seconds', LIGHT)],
                 [('Each one: sharp, but ', INK), ('dark and grainy', NOISE)]])
    m1, m2 = hl(1), hl(2)
    a0 = 1 - m2
    n = 15 * fd(T(1), .2, 5.0, ) if T(1) > -.1 else 3 * fd(T(0), .5, 2.0)
    if a0 > .01:
        for k in range(15):
            if k >= int(n) + 1: break
            r, q = divmod(k, 5)
            x = 380 + q * 262; y = 380 + r * 185
            aa = a0 * clamp(n - k)
            street(c, x, y, 236, 150, br=.22, noise=.6, seed=k * 3, a=aa, outline=LIGHT)
            c.text(x - 104, y - 60, str(k + 1), 24, INK, aa, 'lm', 'Bold', bg=DARK)
        if m1 > .01:
            sec = 5.0 * clamp(n / 15)
            c.text(1730, 470, f'{sec:.1f} s', 64, LIGHT, a0 * m1, w='Bold')
            c.text(1730, 550, 'each up to 1/3 s', 30, INK, a0 * m1, w='Medium')
            c.text(1730, 598, 'Google Pixel, handheld', 26, DIM, a0 * m1, w='Regular')
    if m2 > .01:
        street(c, 960, 530, 860, 470, br=.24, noise=.85, seed=99, a=m2)
        tag(c, 700, 820, 'sharp', GR, m2 * fd(T(2), .9), size=30)
        tag(c, 1220, 820, 'dark and grainy', NOISE, m2 * fd(T(2), 1.6), size=30)

def outline_sheet(c, x, y, w, h, col, a, walker=False):
    """A see-through sheet: just the outline of the street (rooftops, lamp, ground), no fill."""
    if a <= .01: return
    x0, y0 = x - w / 2, y - h / 2; gy = y0 + .8 * h
    c.rr(x0, y0, x0 + w, y0 + h, 8, None, a, outline=col, ow=3)
    pts = [(x0, gy)]
    for f0, f1, ft in BLD:
        pts += [(x0 + f0 * w, gy), (x0 + f0 * w, y0 + ft * h), (x0 + f1 * w, y0 + ft * h), (x0 + f1 * w, gy)]
    pts += [(x0 + w, gy)]
    c.line(pts, col, 4, a)
    c.line([(x0 + .52 * w, gy), (x0 + .52 * w, y0 + .42 * h)], col, 4, a)
    c.circ(x0 + .52 * w, y0 + .42 * h, 9, None, a, outline=col, ow=4)
    if walker:
        px = x0 + .3 * w; py = gy
        c.circ(px, py - 60, 10, None, a, outline=NOISE, ow=4); c.line([(px, py - 50), (px, py - 16), (px - 12, py), (px, py - 16), (px + 12, py)], NOISE, 4, a)

def s_align(c, T, t):
    """Five see-through sheets scattered by hand shake slide together until the outlines match.
    Then a walker in one sheet is crossed out, and a blurry frame is thrown away."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('First: ', INK), ('line them up', SCENE)],
                 [('Like ', INK), ('see-through sheets', SCENE)],
                 [('Moving bits? ', INK), ('Left out', NOISE)]])
    m1, m2 = hl(1), hl(2)
    al = fd(T(1), .5, 2.2) if T(1) > -.1 else 0
    offs = [(-70, -40), (55, 30), (-30, 60), (80, -50), (10, -20)]
    cols = [SCENE, (120, 200, 255), (90, 230, 230), (150, 190, 255), INK]
    cx = 860 if m2 > .01 else 960
    cx = 960 - 120 * m2
    for k, (ox, oy) in enumerate(offs):
        sx, sy = shake(t + k, .3 * (1 - al))
        outline_sheet(c, cx + ox * (1 - al) + sx, 520 + oy * (1 - al) + sy, 640, 360, cols[k], fd(T(0), .2 + k * .15) * (.55 + .45 * al),
                      walker=(k == 2 and m2 > .01))
    if m2 > .01:
        x0 = cx - 320
        c.cross(x0 + .3 * 640, 520 + .3 * 360 - 40, 70, NOISE, m2 * fd(T(2), 1.0))
        street(c, 1560, 470, 300, 170, br=.5, a=m2 * fd(T(2), 2.4), blur=40)
        c.cross(1560, 470, 120, NOISE, m2 * fd(T(2), 3.2))
        tag(c, 1560, 640, 'blurry frame: thrown away', NOISE, m2 * fd(T(2), 3.4), size=26)
        c.text(1560, 700, '(iPhone night mode)', 24, DIM, m2 * fd(T(2), 3.4), w='Regular')

def s_average(c, T, t):
    """Three noisy frames + ... = a result card that gets cleaner as more frames are averaged (counter 1 to 15).
    Then a wobbly bathroom scale: one reading is off, the average of ten is close."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Then: ', INK), ('average', LIGHT), (' every pixel', INK)],
                 [('The street is in every frame: ', INK), ('it stays', SCENE)],
                 [('Random noise: ', INK), ('cancels out', NOISE)],
                 [('Like a ', INK), ('wobbly scale', LIGHT)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = 1 - m3
    if a0 > .01:
        for k in range(3):
            street(c, 470, 360 + k * 190, 300, 160, br=.24, noise=.85, seed=40 + k, a=a0 * fd(T(0), .2 + k * .3), outline=LIGHT)
        c.text(470, 860, '...', 60, INK, a0 * fd(T(0), 1.2), w='Bold')
        c.arrow(680, 545, 800, 545, INK, 8, a0 * fd(T(0), 1.4), 26)
        nk = 1 + 14 * (fd(T(2), .3, 3.5) if T(2) > -.1 else 0)
        br = .24 + .5 * (fd(T(1), .2, 1.5) if T(1) > -.1 else 0)
        street(c, 1240, 520, 760, 420, br=br, noise=.85 / math.sqrt(nk), seed=int(nk) * 7, a=a0 * fd(T(0), 1.6),
               outline=SCENE if m1 > .01 else DIM)
        c.text(1240, 770, f'frames averaged: {int(nk)}', 34, LIGHT, a0 * m2, w='Bold')
    if m3 > .01:
        c.rr(620, 380, 1000, 780, 60, (210, 214, 230), m3, outline=DIM, ow=5)
        c.rr(690, 430, 930, 530, 14, DARK, m3, bg=(210, 214, 230))
        wob = 1.4 * math.sin(t * 9) + .8 * math.sin(t * 4.1)
        c.text(810, 480, f'{70.3 + wob:.1f}', 64, NOISE, m3, w='Bold', bg=DARK)
        reads = [71.6, 69.2, 70.9, 68.8, 71.1, 70.4, 69.5, 71.8, 69.9, 70.1]
        for k, v in enumerate(reads):
            yy = 330 + k * 46
            c.text(1260, yy, f'{v:.1f} kg', 34, INK, m3 * fd(T(3), .5 + k * .15), 'lm', 'Medium')
        c.line([(1240, 800), (1500, 800)], INK, 3, m3 * fd(T(3), 2.2))
        c.text(1260, 846, 'average 70.3 kg', 40, GR, m3 * fd(T(3), 2.4), 'lm', 'Bold')
        c.text(810, 846, 'Illustrative readings', 26, DIM, m3, w='Regular')

def quiz_count(c, T, a=1.0, bg=QUIZ):
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3) * a
        c.circ(1800, 830, 64, YE, u, bg=bg); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def noise_bar(c, x, frames, level, a, col=NOISE, bg=BG, base=780, top=330):
    if a <= .01: return
    h = (base - top) * level
    c.rr(x - 70, base - h, x + 70, base, 10, col, a, bg=bg)
    c.text(x, base + 44, f'{frames} frame' + ('s' if frames > 1 else ''), 34, INK, a, w='Bold', bg=bg)

def s_quiz(c, T, t):
    """Four frames: noise bar halves. How many frames for a tenth?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('4 frames: noise ', INK), ('halved', NOISE), ('. For 10x less?', LIGHT)], 1, size=70, bg=QUIZ)
    noise_bar(c, 560, 1, 1.0, fd(t, .2), bg=QUIZ)
    noise_bar(c, 860, 4, .5 * fd(t, 1.2, .8) + (1 - fd(t, 1.2, .8)), fd(t, .8), bg=QUIZ)
    noise_bar(c, 1160, 1, .1, fd(t, 2.6), col=(120, 70, 100), bg=QUIZ)
    c.rr(1080, 860 - 60, 1240, 860, 0, QUIZ, fd(t, 2.6))
    c.text(1160, 824, '? frames', 34, LIGHT, fd(t, 2.6), w='Bold', bg=QUIZ)
    c.text(1450, 560, '?', 200, LIGHT, fd(t, 3.0) * (.75 + .25 * math.sin(t * 4)), w='Bold', bg=QUIZ)
    quiz_count(c, T)

def s_answer(c, T, t):
    """'Not 40. 100.' Then four bars: 1, 4, 16, 100 frames give noise 1, 1/2, 1/4, 1/10. Then a stopwatch: seconds."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Not 40. ', DIM), ('100.', LIGHT)],
                 [('Noise falls with the ', INK), ('square root', LIGHT)],
                 [('More frames, ', INK), ('cleaner picture', SCENE)]])
    m1, m2 = hl(1), hl(2)
    if m1 < .01:
        c.text(760, 540, '40', 200, DIM, fd(T(0), 0, .4), w='Bold')
        c.cross(760, 540, 260, NOISE, fd(T(0), .5, .4))
        c.text(1200, 540, '100', 240, LIGHT, fd(T(0), .9, .5), w='Bold')
        return
    a1 = 1 - m2 * .0
    for k, (fr, lv) in enumerate(((1, 1.0), (4, .5), (16, .25), (100, .1))):
        noise_bar(c, 520 + k * 300, fr, lv * fd(T(1), .2 + k * .6, .6), m1 * fd(T(1), k * .6))
        c.text(520 + k * 300, 300 - 10 + (780 - 330) * (1 - lv), ('1', '1/2', '1/4', '1/10')[k], 34, NOISE, m1 * fd(T(1), .4 + k * .6), w='Bold')
    if m2 > .01:
        tag(c, 1500, 380, 'that is why it takes seconds', LIGHT, m2, size=30)

def s_tips(c, T, t):
    """Help your phone: rest it and hold still. iPhone night mode: automatic, 1 to 30 s, tripod for the longest.
    In total darkness: 0 + 0 + 0 = 0."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Help your ', INK), ('phone', SCENE)],
                 [('Rest it. ', INK), ('Hold still.', GR)],
                 [('iPhone night mode: ', INK), ('1 to 30 s', LIGHT)],
                 [('Total darkness: ', INK), ('nothing to stack', NOISE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    if m3 < .01:
        a = 1 - m2
        sx, sy = shake(t, 1.0 - m1)
        c.rr(560, 640, 1360, 860, 16, (70, 58, 48), a * fd(T(0), .2), outline=(130, 110, 90), ow=4)   # a wall to rest on
        scr = phone(c, 960 + sx, 520 + sy, 600, 330, a * fd(T(0), 0, .4))
        street(c, scr[0], scr[1], scr[2], scr[3], br=.2 + .65 * m1, noise=.5 * (1 - m1), seed=int(t * 8) if m1 < .5 else 5, a=a * fd(T(0), 0, .4), outline=None)
        c.check(1500, 520, 60, GR, a * m1 * fd(T(1), .6))
        if m2 > .01:
            c.circ(700, 520, 120, CARD, m2, outline=LIGHT, ow=5)
            c.circ(700, 520, 70, LIGHT, m2, bg=CARD); c.circ(730, 500, 64, CARD, m2, bg=CARD)   # moon icon
            c.text(700, 700, 'turns on by itself', 30, INK, m2, w='Medium')
            stopwatch(c, 1100, 500, 120, .6, LIGHT, m2, label='1 to 30 s')
            tripod(c, 1480, 420, m2 * fd(T(2), 2.0)); c.rr(1400, 380, 1560, 430, 12, (36, 40, 58), m2 * fd(T(2), 2.0), outline=DIM, ow=3)
            c.text(1480, 640, 'longest: tripod', 30, INK, m2 * fd(T(2), 2.2), w='Medium')
            c.text(960, 860, 'Source: MacRumors iPhone night mode guide', 24, DIM, m2, w='Regular')
    else:
        for k in range(3):
            x = 520 + k * 330
            c.rr(x - 120, 400, x + 120, 620, 10, (2, 2, 6), m3 * fd(T(3), k * .3), outline=DIM, ow=3)
            c.text(x, 510, '0', 80, DIM, m3 * fd(T(3), k * .3), w='Bold', bg=(2, 2, 6))
            if k < 2: c.text(x + 165, 510, '+', 70, INK, m3 * fd(T(3), k * .3 + .2), w='Bold')
        c.text(1330, 510, '=', 70, INK, m3 * fd(T(3), 1.1), w='Bold')
        c.rr(1440, 400, 1680, 620, 10, (2, 2, 6), m3 * fd(T(3), 1.3), outline=NOISE, ow=4)
        c.text(1560, 510, '0', 80, NOISE, m3 * fd(T(3), 1.3), w='Bold', bg=(2, 2, 6))

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Dim light:', 'drops land at', 'random = noise', NOISE),
            (2, 'Many short', 'frames, lined', 'up, no blur', SCENE),
            (3, 'Average: scene', 'stays, noise', 'cancels', LIGHT))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            for k in range(3): bucket(c, x - 110 + k * 110, 560 + dy, 80, (.12, .3, .06)[k], a, col=INK, bg=CARD)
        elif ln == 2:
            for k in range(4): outline_sheet(c, x + (k - 1.5) * 14, 480 + dy + (k - 1.5) * 8, 220, 130, SCENE, a)
        else:
            street(c, x, 470 + dy, 260, 150, br=.8, a=a, outline=LIGHT, bg=CARD)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 36, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 36, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A fan of dark grainy frames behind a phone showing the bright street."""
    for k in range(4, 0, -1):
        street(c, 1590 - 34 * k, 470 - 50 * k, 440, 250, br=.2, noise=.7, seed=k, outline=LIGHT)
    scr = phone(c, 1580, 640, 600, 340)
    street(c, scr[0], scr[1], scr[2], scr[3], br=1.0, outline=None)

SCENES = [
 ('NIGHT MODE', ["Point your phone at a dark street at night. Tap the button, and hold still.",
                 "A few seconds later, you get a bright, clear photo.",
                 "How does a tiny camera do that? It doesn't take one photo. It takes many."], s_hook),
 ('CATCHING LIGHT', ["First, how a camera catches light.",
                     "Its sensor has millions of tiny light catchers, called pixels. Picture each one as a bucket in the rain.",
                     "In daylight, light pours in. At night, it's a drizzle.",
                     "The drops land at random, so some buckets catch more, some less. That's the grain in night photos: noise."], s_buckets),
 ('WHY NOT WAIT?', ["The obvious fix is to leave the bucket out longer. A long exposure.",
                    "On a tripod, that works. In your hand, it turns into a blur.",
                    "Stabilisation helps, but on Google's Pixel phones only up to about an eighth of a second. And people still move."], s_long),
 ('MANY SHOTS', ["So the phone does something smarter. It takes lots of short photos instead.",
                 "Google's Night Sight takes up to fifteen frames by hand, each up to a third of a second. About five seconds in all.",
                 "Each frame is short enough to stay fairly sharp. But each one is dark and grainy."], s_many),
 ('LINE THEM UP', ["Your hand moves between frames, so first the phone lines them up.",
                   "Like stacking see-through sheets until the edges match.",
                   "Bits that won't line up, like someone walking past, are left out. iPhones also throw away blurry frames."], s_align),
 ('AVERAGE', ["Then the trick: for every pixel, the phone averages that spot across all the frames.",
              "The street is there in every frame, so it stays.",
              "But the noise is random. Too bright here in one frame, too dark in the next. Averaged together, it cancels out.",
              "Like a wobbly bathroom scale: one reading can be off, but the average of ten is much closer."], s_average),
 ('QUICK QUESTION', ["Quick question. Four frames make the noise half as strong. How many frames make it ten times weaker?"], s_quiz),
 ('THE ANSWER', ["Not forty. One hundred.",
                 "Noise falls with the square root of the number of frames.",
                 "That's why a night photo takes seconds, not a split second."], s_answer),
 ('HELP IT', ["So, help your phone.",
              "Rest it on something, or brace your elbows, and hold still until it finishes.",
              "On iPhones, night mode turns on by itself in low light and can run up to thirty seconds. The longest need a tripod.",
              "In total darkness, it can't help. Averaging nothing gives nothing."], s_tips),
 ('RECAP', ["Three things to remember.",
            "One: in dim light, light lands at random, and that makes grainy noise.",
            "Two: one long exposure would blur, so the phone takes many short ones and lines them up.",
            "Three: averaging keeps the scene and cancels the noise. A hundred frames make it ten times weaker.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, problem, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: the phone turns a dark street bright (s_hook lines 0-1); line 1: random drops in buckets (s_buckets line 3)."""
    if T(1) < 0:
        s_hook(c, lambda i: (T(0) + 1.5 if i == 0 else (T(0) - 1.2 if i == 1 else -99)), t)
    else:
        s_buckets(c, lambda i: (T(1) + 6 if i == 0 else (T(1) + 4 if i == 1 else (T(1) + 1 if i == 2 else (T(1) - 1.5 if i == 3 else -99)))), t)

def short_how(c, T, t):
    """Line 0: the burst of frames (s_many line 1); line 1: averaging cleans the picture (s_average lines 0-2)."""
    if T(1) < 0:
        s_many(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_average(c, lambda i: (T(1) + 2 if i == 0 else (T(1) + 1 if i == 1 else (T(1) - .5 if i == 2 else -99))), t)

def short_payoff(c, T, t):
    """Line 0: noise bars 1, 4, 16, 100 frames (s_answer line 1)."""
    s_answer(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["How does your phone take a bright photo in the dark?",
                   "In dim light, the light lands at random, so one photo comes out dark and grainy. And a long exposure would blur in your shaking hand."], short_q),
 ('HOW', ["So it takes many short photos instead. Up to fifteen on Google's Pixel. Then it lines them up.",
          "And it averages every pixel. The scene is the same in every frame, so it stays. The random grain cancels out."], short_how),
 ('HOW MUCH', ["Four frames make the grain half as strong. A hundred make it ten times weaker. That's why it takes a few seconds."], short_payoff),
 ('SO', ["So your night photo isn't one photo at all.",
         "It's many photos, lined up and averaged."], card('Not one photo.', 'Many, lined up and averaged.', size=80)),
]
SHORT_HITS = [(3, 1, 0.0)]
