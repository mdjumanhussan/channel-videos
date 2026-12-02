"""Story 26: Sulayman, the hoopoe and the Queen of Sheba. Sources: Quran 27:20-44 (Saheeh International).
No people are drawn: no Sulayman, no queen, no messengers, no jinn, no "one who had knowledge", no soldiers, no figure or
light-shaped person, and nothing stands for Allah. Shown instead: birds (the hoopoe is an animal), the sky, the desert,
the sun over a city, a letter, an empty hall, a throne (an object), and a palace floor of glass.
Facts used, all from the verses:
- He took attendance of the birds: "Why do I not see the hoopoe" (27:20).
- The hoopoe stayed not long: "I have come to you from Sheba with certain news" (27:22).
- A woman ruling them, given of all things, with a great throne (27:23); she and her people prostrating to the sun
  instead of Allah (27:24).
- The letter: "Indeed, it is from Solomon, and indeed, it reads: 'In the name of Allah, the Entirely Merciful,
  the Especially Merciful" (27:30).
- She sent a gift (27:35). He said: "But what Allah has given me is better than what He has given you" (27:36).
- "Said one who had knowledge from the Scripture, 'I will bring it to you before your glance returns to you.'" When he saw it
  placed before him: "This is from the favor of my Lord to test me whether I will be grateful or ungrateful" (27:40).
- She was told to enter the palace; she thought it was a body of water; it was made smooth with glass. She said:
  "I submit with Solomon to Allah, Lord of the worlds" (27:44).
Not used: the queen's name (Bilqis is not in the Quran), the name of the one with knowledge, the jinn's offer (27:39),
the threat to the hoopoe (27:21), the uncovering of her shins, how far the throne travelled, any Israiliyyat.
Improvement tried today: no headline on frame 1. The hook is spoken from second 0 over a moving picture (the hoopoe in flight),
with only the karaoke caption on screen. Reason: Emplifi's Reels data (extra text lowers 10-second retention on speech-led Reels;
speech in the first 3 s raises it), and Reel 24 (Dawud: big title card) held only 2 s on day 1."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  26'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.2
TITLE = 'A Small Bird, a Letter, and a Queen'
HITS = [(5, 2, 0.0), (7, 1, 0.0)]      # the throne "before your glance returns", and "I submit ... to Allah, Lord of the worlds"

GOLDC = (240, 196, 96); AMBER = (255, 176, 90)

# ---------------------------------------------------------------- the hoopoe (a bird: allowed)
def draw_hoopoe(d, cx, cy, s, flap=0.0, flip=False, perched=False):
    """A hoopoe seen side-on facing right (flip faces left). ImageDraw in screen pixels. flap -1..1 moves the wings."""
    k = -1 if flip else 1
    def P_(dx, dy): return (cx + k * dx * s, cy + dy * s)
    body = (222, 150, 104); dark = (26, 22, 24); white = (246, 240, 228); beak = (60, 52, 50)
    # tail: black with a white band
    d.polygon([P_(-55, -6), P_(-160, -26), P_(-168, 4), P_(-55, 14)], fill=dark)
    d.polygon([P_(-110, -16), P_(-122, -18), P_(-126, 9), P_(-114, 9)], fill=white)
    if not perched:   # far wing (behind the body)
        a = -flap
        d.polygon([P_(-20, -8), P_(30, -10), P_(10 - 20 * a, -10 - 130 * a), P_(-50 - 10 * a, -14 - 120 * a)], fill=lc(dark, (0, 0, 0), .3))
    d.ellipse([min(P_(-70, -40)[0], P_(70, 40)[0]), cy - 40 * s, max(P_(-70, -40)[0], P_(70, 40)[0]), cy + 40 * s], fill=body)
    hx, hy = P_(72, -34); r = 27 * s
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=body)
    for i, ang in enumerate(np.linspace(200, 330, 7)):      # the crest: a fan of orange feathers with black tips
        a = math.radians(ang); a = math.pi - a if flip else a
        L = (56 + 8 * math.sin(i)) * s; bx, by = hx - k * 6 * s, hy - 10 * s
        tip = (bx + L * math.cos(a), by + L * math.sin(a)); mid = (bx + L * .78 * math.cos(a), by + L * .78 * math.sin(a))
        sideA = (bx + 9 * s * math.cos(a + 1.57), by + 9 * s * math.sin(a + 1.57)); sideB = (bx + 9 * s * math.cos(a - 1.57), by + 9 * s * math.sin(a - 1.57))
        d.polygon([sideA, mid, sideB], fill=(236, 150, 80)); d.polygon([mid, tip, (mid[0] + (tip[0] - mid[0]) * .2 + 5 * s, mid[1])], fill=dark)
        d.line([mid, tip], fill=dark, width=max(2, int(7 * s)))
    d.polygon([P_(92, -38), P_(178, -6), P_(176, 0), P_(94, -26)], fill=beak)       # long, slightly curved beak
    ex, ey = P_(80, -40); d.ellipse((ex - 4 * s, ey - 4 * s, ex + 4 * s, ey + 4 * s), fill=dark)
    if perched:       # folded wing with black and white bars, legs
        d.polygon([P_(-50, -20), P_(30, -28), P_(20, 22), P_(-60, 18)], fill=dark)
        for j in range(4):
            x0 = -40 + j * 18; d.line([P_(x0, -22), P_(x0 - 6, 18)], fill=white, width=max(2, int(7 * s)))
        for lx in (-8, 18):
            d.line([P_(lx, 36), P_(lx + 4, 70)], fill=beak, width=max(2, int(5 * s)))
    else:             # near wing, barred
        a = flap
        wing = [P_(-30, -6), P_(36, -8), P_(20 - 30 * a, -12 - 150 * a), P_(-60 - 20 * a, -16 - 130 * a)]
        d.polygon(wing, fill=dark)
        for j in range(1, 5):
            f = j / 5
            p0 = (wing[0][0] + (wing[3][0] - wing[0][0]) * f, wing[0][1] + (wing[3][1] - wing[0][1]) * f)
            p1 = (wing[1][0] + (wing[2][0] - wing[1][0]) * f, wing[1][1] + (wing[2][1] - wing[1][1]) * f)
            d.line([p0, p1], fill=white, width=max(2, int(8 * s)))

def hoopoe_fx(img, tt, info, x0=-200, x1=1300, y=820, s=1.0, start=0.0, dur=None, flip=False, bob=30, rate=9.0):
    """The hoopoe flying across the frame, wings beating. Drawn every frame."""
    t = tt - info['start'] - start; dur = dur or max(1.0, info['end'] - info['start'] - start)
    f = clamp(t / dur); x = lerp(x0, x1, f); yy = y + bob * math.sin(tt * 1.3) - 40 * math.sin(f * math.pi)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    draw_hoopoe(d, x, yy, s, flap=math.sin(tt * rate), flip=flip)
    img.alpha_composite(lay)

def perched_fx(img, tt, info, x=760, y=1130, s=1.3, flip=True):
    """The hoopoe perched, crest and head bobbing a little."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    draw_hoopoe(d, x, y + 4 * math.sin(tt * 2.0), s, perched=True, flip=flip)
    img.alpha_composite(lay)

# ---------------------------------------------------------------- objects
def throne(p, cx, base, s, gold=(214, 166, 70), deep=(120, 30, 40)):
    """A great throne (an object): high carved back, arms, steps, jewels."""
    p.rect(cx - 260 * s, base - 40 * s, cx + 260 * s, base, lc(gold, (0, 0, 0), .35))
    p.rect(cx - 220 * s, base - 80 * s, cx + 220 * s, base - 40 * s, lc(gold, (0, 0, 0), .2))
    p.poly([(cx - 170 * s, base - 80 * s), (cx - 170 * s, base - 560 * s), (cx - 90 * s, base - 660 * s), (cx, base - 700 * s),
            (cx + 90 * s, base - 660 * s), (cx + 170 * s, base - 560 * s), (cx + 170 * s, base - 80 * s)], gold)
    p.poly([(cx - 120 * s, base - 260 * s), (cx - 120 * s, base - 540 * s), (cx, base - 620 * s), (cx + 120 * s, base - 540 * s), (cx + 120 * s, base - 260 * s)], deep)
    p.rect(cx - 210 * s, base - 300 * s, cx + 210 * s, base - 220 * s, lc(gold, (255, 255, 255), .15))          # seat
    p.rect(cx - 200 * s, base - 220 * s, cx + 200 * s, base - 80 * s, lc(gold, (0, 0, 0), .12))
    for sx in (-1, 1):                                                                                     # arms
        p.rect(cx + sx * 170 * s - 40 * s, base - 400 * s, cx + sx * 170 * s + 40 * s, base - 300 * s, gold)
        p.ell(cx + sx * 170 * s, base - 410 * s, 46 * s, 30 * s, lc(gold, (255, 255, 255), .25))
    for i, (jx, jy, jc) in enumerate(((0, -650, (90, 200, 160)), (0, -560, (230, 60, 70)), (-120, -330, (90, 140, 230)), (120, -330, (90, 140, 230)), (0, -260, (230, 60, 70)))):
        p.ell(cx + jx * s, base + jy * s, 16 * s, 16 * s, jc); p.glow(cx + jx * s, base + jy * s, 50 * s, jc, .5)
    p.line([(cx - 160 * s, base - 560 * s), (cx, base - 690 * s), (cx + 160 * s, base - 560 * s)], lc(gold, (255, 255, 255), .45), 5 * s)

def hall(p, floor=1300, col=(46, 30, 26), lite=(150, 100, 60)):
    """An empty hall: back wall, arches, columns, floor."""
    p.sky([(-.1, lc(col, (0, 0, 0), .3)), (.5, col), (1.1, lc(col, (0, 0, 0), .5))])
    for i, x in enumerate((60, 300, 780, 1020)):
        p.rect(x - 40, 300, x + 40, floor, lc(col, lite, .35)); p.rect(x - 56, 280, x + 56, 320, lc(col, lite, .5))
        p.rect(x - 56, floor - 30, x + 56, floor, lc(col, lite, .5))
    for a, b in ((60, 300), (300, 780), (780, 1020)):
        mx = (a + b) / 2; r = (b - a) / 2
        pts = [(mx + r * math.cos(q), 300 - r * .7 * math.sin(q)) for q in np.linspace(0, math.pi, 30)]
        p.line(pts, lc(col, lite, .5), 14)
    p.grad_poly([(-200, floor), (1300, floor), (1300, 2300), (-200, 2300)], lc(col, lite, .25), lc(col, (0, 0, 0), .5), floor, 1900)

# ---------------------------------------------------------------- layer painters
def dawn_sky(p):        # hook: wide open sky at dawn
    p.sky([(-.1, (40, 60, 120)), (.3, (120, 120, 180)), (.5, (250, 180, 150)), (.6, (255, 214, 160)), (1.1, (120, 90, 80))])
    p.glow(300, 1150, 600, (255, 230, 190), .8, 1.6); sun(p, 300, 1160, 60, (255, 244, 220))
    clouds(p, 3, 380, 900, col=(255, 210, 190), n=7, a=120)

def dawn_land(p):
    dunes(p, 1250, 60, (190, 130, 100), (90, 60, 60), 4)
    dunes(p, 1420, 80, (140, 90, 80), (50, 34, 40), 5)

def rows_sky(p):        # attendance of the birds: a calm morning, rows of perched birds
    p.sky([(-.1, (90, 150, 200)), (.4, (180, 210, 230)), (.6, (250, 230, 200)), (1.1, (170, 150, 120))])
    p.glow(820, 500, 500, (255, 250, 230), .6, 1.6)

def rows_birds(p):
    rnd = random.Random(12)
    for row, (y, n, sc) in enumerate(((780, 13, .55), (1000, 11, .7), (1240, 9, .9))):
        p.line([(-100, y + 12 * sc), (1200, y + 12 * sc)], (70, 54, 44), 10 * sc)               # a branch / beam for each row
        gap = {0: 9, 1: 6, 2: 4}[row]
        for i in range(n):
            if row == 1 and i == gap: continue          # the empty place
            x = 40 + i * (1000 / (n - 1)) + rnd.uniform(-8, 8); c = lc((44, 40, 52), (110, 100, 90), rnd.uniform(0, .4))
            p.ell(x, y - 20 * sc, 26 * sc, 20 * sc, c); p.ell(x + 16 * sc, y - 44 * sc, 13 * sc, 13 * sc, c)
            p.poly([(x - 22 * sc, y - 16 * sc), (x - 52 * sc, y - 2 * sc), (x - 24 * sc, y - 6 * sc)], c)
            p.poly([(x + 26 * sc, y - 46 * sc), (x + 40 * sc, y - 42 * sc), (x + 26 * sc, y - 38 * sc)], (200, 150, 70))

def empty_place_fx(img, tt, info):
    """A soft pulsing light on the one empty place in the middle row."""
    k = .5 + .5 * math.sin(tt * 3.0); x = 40 + 6 * (1000 / 10); y = 980
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((x - 60, y - 70, x + 60, y + 30), fill=(255, 230, 150, int(50 + 60 * k)))
    d.ellipse((x - 26, y - 44, x + 26, y + 6), outline=(255, 220, 120, int(160 + 80 * k)), width=5)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))

def desert_sky(p):      # the hoopoe returns over the desert, midday haze
    p.sky([(-.1, (60, 120, 180)), (.35, (150, 190, 220)), (.52, (250, 230, 190)), (1.1, (200, 150, 100))])
    p.glow(540, 300, 500, (255, 250, 230), .6, 1.6)

def desert_land(p):
    dunes(p, 1100, 50, (230, 190, 140), (190, 140, 90), 21)
    dunes(p, 1300, 90, (220, 170, 110), (150, 100, 60), 22)
    dunes(p, 1560, 120, (200, 140, 80), (110, 70, 40), 23)

def sheba_sky(p):       # Sheba at sunrise: the sun they bowed to, huge over the city
    p.sky([(-.1, (60, 30, 60)), (.3, (180, 80, 70)), (.45, (255, 150, 80)), (.55, (255, 200, 120)), (1.1, (90, 50, 50))])
    p.glow(540, 860, 760, (255, 200, 120), 1.0, 1.4); sun(p, 540, 880, 150, (255, 226, 160))

def sheba_city(p):
    mountains(p, 1080, 240, (110, 60, 70), 31, rim=(255, 190, 130))
    city(p, 1180, (70, 36, 46), 32, lights=None, domes=False)
    p.rect(-200, 1180, 1300, 2300, (70, 36, 46))
    for x in range(-60, 1200, 70):      # rows of green fields below the city
        p.line([(x, 1300), (x - 140, 1900)], (70, 90, 50), 24, 160)

def letter_bg(p):       # night, warm lamp light
    p.sky([(-.1, (14, 10, 20)), (.4, (40, 26, 26)), (.7, (70, 44, 30)), (1.1, (20, 12, 10))])
    p.glow(540, 1150, 700, AMBER, .55, 1.6)
    stars(p, 70, 41, 500)

def letter_fx(img, tt, info, y=1180, start=0.0):
    """A letter unrolls in warm light, with a seal."""
    t = tt - info['start'] - start; q = ease(t / 1.4)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w = 120 + 520 * q; h = 300
    d.rectangle((W / 2 - w / 2, y - h / 2, W / 2 + w / 2, y + h / 2), fill=(236, 214, 170, 255))
    for i in range(6):           # faint lines of writing (not legible)
        yy = y - 100 + i * 40; ww = (w - 120) * (.9 if i < 5 else .5)
        if ww > 10: d.line([(W / 2 - (w - 120) / 2, yy), (W / 2 - (w - 120) / 2 + ww, yy)], fill=(120, 90, 60, 150), width=5)
    for sx in (-1, 1):           # the rolled ends
        x = W / 2 + sx * w / 2; d.rounded_rectangle((x - 26, y - h / 2 - 20, x + 26, y + h / 2 + 20), 24, fill=(200, 170, 120, 255))
    d.ellipse((W / 2 - 34, y + 90, W / 2 + 34, y + 158), fill=(170, 40, 40, int(255 * clamp(t - 1.0))))
    img.alpha_composite(lay)
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse((W / 2 - w / 2 - 60, y - h / 2 - 60, W / 2 + w / 2 + 60, y + h / 2 + 60), fill=(255, 220, 150, int(40 * q)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))

def hall_bg(p): hall(p)

def throne_fx(img, tt, info, line=1, off=0.0, cx=540, base=1360):
    """The throne is there before a glance returns: a flash, then the throne, placed in the empty hall."""
    t = tt - info['lines'][line][0] - off
    if t < 0: return
    if not hasattr(throne_fx, 'im'):
        p = P(); throne(p, cx, base, 1.0); throne_fx.im = p.finish().crop((OX, OY, OX + W, OY + H))
    a = clamp(t / .12); im = throne_fx.im
    if a < 1: im = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 0)), im, a)
    img.alpha_composite(im)
    fl = clamp(1 - t / .9)
    if fl > 0:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse((cx - 500, base - 900, cx + 500, base + 100), fill=(255, 240, 200, int(220 * fl)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(60)))

def throne_layer(p):
    hall(p, col=(56, 36, 26), lite=(200, 140, 70))
    p.glow(540, 1000, 700, (255, 200, 120), .7, 1.6)
    throne(p, 540, 1360, 1.0)

def glass_bg(p):        # the palace: a floor of smooth glass that looks like water
    hall(p, floor=1180, col=(30, 44, 60), lite=(150, 200, 220))
    p.glow(540, 700, 600, (200, 230, 255), .5, 1.6)

def glass_fx(img, tt, info, floor=1180):
    """Reflections of the columns in the glass floor, with a slow shimmer like water."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x in (60, 300, 780, 1020):
        for j in range(26):
            y = floor + 10 + j * 26; w = 40 + 6 * math.sin(tt * 1.6 + j * .7)
            d.line([(x - w, y), (x + w, y)], fill=(170, 210, 230, int(120 * (1 - j / 26))), width=12)
    for i in range(34):
        y = floor + 20 + (i / 34) ** 1.4 * 700; x = (i * 137 + tt * 30) % (W + 300) - 150; w = 60 + i * 5
        d.line([(x, y), (x + w, y)], fill=(230, 250, 255, int(70 + 50 * math.sin(tt * 2 + i))), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))

def lesson_sky(p):      # dusk, warm and calm
    p.sky([(-.1, (30, 26, 60)), (.35, (110, 70, 100)), (.55, (240, 150, 110)), (.62, (255, 200, 140)), (1.1, (60, 40, 40))])
    p.glow(820, 1150, 500, (255, 220, 160), .8, 1.6); sun(p, 820, 1160, 54, (255, 236, 200))
    stars(p, 50, 61, 500)

def lesson_land(p):
    dunes(p, 1300, 60, (110, 70, 70), (40, 26, 30), 62)
    p.line([(-100, 1230), (600, 1150), (760, 1150)], (40, 28, 26), 18)        # a bare branch for the hoopoe

# ---- colour grade + film grain (as Reels 25 and 27)
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(5); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    a = a + (lum - .5) * .08
    shadow = np.clip(.45 - lum, 0, .45) / .45; high = np.clip(lum - .55, 0, .45) / .45
    a = a + shadow * np.array([-.01, .01, .03]) + high * np.array([.025, .012, -.015])
    g = _GRAIN[int(tt * 24) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] / 255.0
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')

HOOK = dict(layers=[(dawn_sky, 0, 2), (dawn_land, .7)], cam='hold', bloom=.75)

# ---------------------------------------------------------------- scenes
SCENES = [
    # no title headline: the hook is spoken from second 0 over the bird in flight
    dict(**HOOK, fx=[(hoopoe_fx, dict(x0=120, x1=1250, y=760, s=1.6, dur=7)), 'dust'],
         lines=['One small bird went missing.', 'What it found led a queen to Allah.']),
    dict(layers=[(rows_sky, 0, 2), (rows_birds, .7)], fx=[(empty_place_fx, {})], cam='in', bloom=.6,
         verse=dict(key='27:20', ar=(3, 7), en='Why do I not see the hoopoe', line=1, y=430, ar_size=70),
         lines=['Sulayman, Solomon, peace be upon him, took attendance of the birds.', 'Why do I not see the hoopoe?']),
    dict(layers=[(desert_sky, 0, 2), (desert_land, .7)], fx=[(hoopoe_fx, dict(x0=1250, x1=-250, y=1000, s=1.2, flip=True)), 'sand'], cam='hold', bloom=.6,
         verse=dict(key='27:22', ar=(9, 14), en='I have come to you from Sheba with certain news', line=1, y=520, ar_size=66),
         lines=['The hoopoe stayed not long.', 'I have come to you from Sheba with certain news.']),
    dict(layers=[(sheba_sky, 0, 2), (sheba_city, .7)], fx=['dust'], cam='up', bloom=.85,
         lines=['A woman ruled there, with a great throne.', 'She and her people prostrated to the sun, not to Allah.']),
    dict(layers=[(letter_bg, 0, 2)], fx=[(letter_fx, {}), 'dust'], cam='hold', bloom=.7,
         verse=dict(key='27:30', ar=(4, 8), en="In the name of Allah, the Entirely Merciful, the Especially Merciful", line=1, y=560, ar_size=84),
         lines=['Sulayman sent her a letter.', 'In the name of Allah, the Entirely Merciful, the Especially Merciful.']),
    dict(layers=[(hall_bg, 0, 1)], fx=[(throne_fx, dict(line=2, off=2.0)), 'dust'], cam='hold', bloom=.8, pause=.5,
         verse=dict(key='27:40', ar=(6, 14), en='I will bring it to you before your glance returns to you', line=2, y=520, ar_size=60),
         lines=['Sulayman asked who would bring her throne.', 'One who had knowledge from the Scripture said:', 'I will bring it to you before your glance returns to you.']),
    dict(layers=[(throne_layer, 0, 1)], fx=['dust', 'twinkle'], cam='in', bloom=.9,
         verse=dict(key='27:40', ar=(19, 27), en='This is from the favor of my Lord to test me whether I will be grateful or ungrateful', line=1, y=440, ar_size=58),
         lines=['Seeing it before him, he said:', 'This is from the favor of my Lord to test me whether I will be grateful or ungrateful.']),
    dict(layers=[(glass_bg, 0, 1)], fx=[(glass_fx, {}), 'twinkle', 'dust'], cam='up', bloom=.95,
         verse=dict(key='27:44', ar=(22, 28), en='I submit with Solomon to Allah, Lord of the worlds', line=1, y=560, ar_size=64),
         lines=['At a palace made smooth with glass, she said:', 'I submit with Solomon to Allah, Lord of the worlds.']),
    dict(layers=[(lesson_sky, 0, 1), (lesson_land, .7)], fx=[(perched_fx, dict(x=700, y=1080, s=1.1)), 'dust'], cam='hold', bloom=.7,
         lesson=dict(text='Every blessing is a test: will you be grateful?', after=0, y=560, size=76), no_caption=(0,),
         lines=['Every blessing is a test: will you be grateful?']),
    dict(**HOOK, fx=[(hoopoe_fx, dict(x0=-250, x1=120, y=760, s=1.6)), 'dust'],
         end=dict(after=0, line1='Share this with', line2='someone who counts blessings'), no_caption=(0,),
         lines=['Share this with someone who needs it. And follow for a new story every day.']),
]

PRON = {'Sulayman': 'sʊlɐjmˈɑːn', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː', 'hoopoe': 'hˈuːpuː', 'Sheba': 'ʃˈiːbɐ'}

CAPTION = """One small bird went missing. What it found led a queen to Allah. 🕊️

Sulayman (Solomon), peace be upon him, took attendance of the birds: "Why do I not see the hoopoe" (Quran 27:20). The hoopoe stayed not long: "I have come to you from Sheba with certain news" (27:22). A woman ruled them, and she and her people prostrated to the sun instead of Allah (27:23–24).

His letter read: "In the name of Allah, the Entirely Merciful, the Especially Merciful" (27:30). She sent a gift, and he said: "But what Allah has given me is better than what He has given you" (27:36). When her throne was placed before him, he said: "This is from the favor of my Lord to test me whether I will be grateful or ungrateful." (Quran 27:40)

In the end she said: "I submit with Solomon to Allah, Lord of the worlds." (Quran 27:44)

Every blessing is a test: will you be grateful?

📖 Sources: Quran 27:20–44 (Saheeh International)
Share this with someone who needs it. Follow for a new story every day.

#QuranicStories #ProphetSulayman #IslamicReminder"""

FIRST_COMMENT = """Name one blessing you are grateful for today. 🤍

"And whoever is grateful - his gratitude is only for [the benefit of] himself. And whoever is ungrateful - then indeed, my Lord is Free of need and Generous." (Quran 27:40)

Reference: Quran, Surah An-Naml 27:20–44 (Saheeh International translation)."""
