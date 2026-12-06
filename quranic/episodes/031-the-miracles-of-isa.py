"""Story 31: The miracles of Isa. Sources: Quran 3:45-52 and 5:110-115 (Saheeh International), read in full.
No people are drawn: no Isa, no disciples, no crowd, no blind or sick person, no dead person, no angel, no figure or
light-shaped person, and nothing stands for Allah. Shown instead: a bird shaped from clay on a flat stone that becomes a
living bird and flies (hook, scene 2, end), a town at dawn, a dark room whose shutters open onto morning light (a symbol of
sight), a bare tree on a hill that blossoms (a symbol of life), a storeroom with jars behind a closed door, a town under
heavy cloud, a straight road running to the sunrise, birds over hills at sunrise.
Facts used, all from the verses:
- A messenger to the Children of Israel (3:49); "I have come to you with a sign from your Lord" (3:49, narration).
- He designed from clay that which is like the form of a bird, breathed into it, and it became a bird by permission of
  Allah (3:49; also 5:110 "with My permission").
- He cured the blind and the leper (3:49, 5:110).
- "I give life to the dead - by permission of Allah" (3:49, verse card).
- He informed them of what they eat and what they store in their houses (3:49).
- Those who disbelieved among them said, "This is not but obvious magic" (5:110, verse card).
- "Indeed, Allah is my Lord and your Lord, so worship Him. That is the straight path" (3:51, verse card).
Not used: the Pure Spirit (5:110) is not drawn or named; 5:111-115 (the disciples and the table) left out for length, not
paraphrased (5:115 is a promise; the Quran does not describe the table coming down, so nothing about it is shown). No details
from outside the Quran (no names of people healed, no places, no Gospel stories).
The living bird is a plain, generic bird (no species named). The lesson ("Every sign pointed to Allah") restates 3:49-51:
each sign was "by permission of Allah", and he called them to worship Allah, his Lord and theirs.
Improvement tried today: bold claim with the proof shown inside the first 5 seconds. The frame-1 headline is the spoken
hook word for word ("A bird of clay became a real bird."), and at ~3 s, on "By the permission of Allah", the clay bird on
screen turns into a living bird and flies off (deep hit). Reason: the hand-posted special (Reel 43, bold-claim headline +
live motion in every scene) held 10 s on Facebook, double Reels 26-29 (3-5 s); OpusClip's Facebook Reels hook guide: a bold
claim works when the proof follows within about 5-7 seconds (playbook 2026-12-06)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  31'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'A Bird of Clay Became a Real Bird'
TITLE_AR = ' '.join(quran()['verses']['3:49']['ar'].split()[19:23]).rstrip('ۖۗۘۙۚۛۜ')   # "and it becomes a bird by permission of Allah"
HITS = [(0, 1, 0.3), (4, 1, 0.0), (7, 1, 0.0)]      # the clay bird flies; "I give life to the dead"; "Allah is my Lord and your Lord"

CLAY = (184, 112, 70); CLAYD = (120, 66, 40); DOVE = (246, 244, 236); DOVED = (150, 160, 176)
SAGE = (120, 150, 110); OLIVE = (70, 96, 60); MORN = (255, 214, 160); BLOSSOM = (255, 226, 236)

# ---------------------------------------------------------------- a simple bird (clay figure or living bird)
def draw_bird(d, x, y, s, wing, col, dark, alpha=255, flip=False):
    """Side view: body, head, beak, tail and one wing. wing: -1 (down) .. 1 (up)."""
    k = -1 if flip else 1
    X = lambda dx: x + k * dx * s
    Y = lambda dy: y + dy * s
    a = alpha
    d.polygon([(X(-50), Y(-6)), (X(-112), Y(-34)), (X(-104), Y(2)), (X(-50), Y(14))], fill=dark + (a,))          # tail
    d.ellipse((min(X(-62), X(62)), Y(-30), max(X(-62), X(62)), Y(30)), fill=col + (a,))                          # body
    d.ellipse((min(X(34), X(82)), Y(-58), max(X(34), X(82)), Y(-10)), fill=col + (a,))                           # head
    d.polygon([(X(78), Y(-42)), (X(108), Y(-32)), (X(78), Y(-24))], fill=(230, 170, 70, a))                       # beak
    d.ellipse((min(X(62), X(72)), Y(-42), max(X(62), X(72)), Y(-32)), fill=(30, 24, 20, a))                       # eye
    tipx, tipy = X(-48), Y(-12 - 110 * wing)
    d.polygon([(X(-34), Y(-8)), (X(28), Y(-10)), (tipx, tipy)], fill=dark + (a,))                                 # wing
    d.polygon([(X(-20), Y(-8)), (X(20), Y(-10)), (lerp(X(-20), tipx, .7), lerp(Y(-8), tipy, .7))], fill=lc(col, dark, .35) + (a,))

def clay_bird_fx(img, tt, info, line=1, delay=.3, x=540, y=1268, s=1.25):
    """The clay bird sits on the stone; on the cue it turns into a living bird with a soft burst of light and flies off."""
    t0 = info['lines'][line][0] + delay
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    q = ease((tt - t0) / .5)                                     # clay -> living colours
    fly = max(0.0, tt - t0 - .45)
    col = lc(CLAY, DOVE, q); dark = lc(CLAYD, DOVED, q)
    bx = x + 260 * fly ** 1.3; by = y - 420 * fly ** 1.35 - 20 * q
    wing = .15 if q < 1 else .15 + .95 * math.sin(fly * 15)
    if q > 0:                                                    # burst of light at the change
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        pk = max(0.0, 1 - abs(tt - t0 - .3) / .7)
        r = 70 + 90 * q
        gd.ellipse((x / 4 - r / 2, y / 4 - r / 2.6, x / 4 + r / 2, y / 4 + r / 2.6), fill=(255, 240, 200, int(170 * pk)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))
    if by > -200:
        draw_bird(d, bx, by, s * (1 - .25 * clamp(fly / 2)), wing, col, dark)
    img.alpha_composite(lay)

def morning_sky(p):
    p.sky([(-.1, (110, 150, 200)), (.35, (190, 206, 220)), (.52, (255, 222, 186)), (.6, (255, 236, 206)), (1.1, (120, 110, 80))])
    p.glow(820, 960, 460, MORN, .7, 1.6); sun(p, 820, 990, 56, (255, 246, 226))
    clouds(p, 311, 360, 820, col=(255, 236, 220), n=6, a=120)

def morning_hills(p):
    mountains(p, 1080, 150, (150, 160, 170), 312, rim=(255, 230, 200))
    r = wave_ridge(-200, 1300, 1120, 50, 313, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], SAGE, (50, 64, 44), 1120, 1900)
    for x, h, sd in ((120, 300, 314), (960, 340, 315), (1060, 240, 316)): tree(p, x, 1240, h, (80, 60, 40), OLIVE, sd)

def stone(p):
    p.glow(540, 1300, 360, MORN, .35)
    p.ell(540, 1330, 250, 56, (110, 100, 90)); p.ell(540, 1316, 236, 44, (150, 140, 124))
    p.ell(470, 1308, 70, 12, (176, 166, 150), 160)

HOOK = dict(layers=[(morning_sky, 0, 2), (morning_hills, .4, 2), (stone, .9)], cam='hold', bloom=.75)

# ---------------------------------------------------------------- a town of the Children of Israel at dawn
def town_dawn(p):
    city(p, 1240, (150, 120, 110), 321, lights=MORN)
    p.grad_poly([(-200, 1240), (1300, 1240), (1300, 2300), (-200, 2300)], (170, 140, 110), (60, 46, 38), 1240, 1900)
    p.poly([(500, 1240), (580, 1240), (900, 2300), (180, 2300)], (196, 170, 136))

# ---------------------------------------------------------------- the blind and the leper: shutters open onto morning light
WX0, WX1, WY0, WY1 = 280, 800, 640, 1260
def window_light(p):
    p.sky([(-.1, (120, 170, 220)), (.35, (220, 220, 210)), (.5, (255, 226, 180)), (1.1, (200, 160, 110))])
    p.glow(540, 960, 520, (255, 240, 200), 1.0, 1.4); sun(p, 560, 980, 80, (255, 250, 236))
    mountains(p, 1150, 120, (200, 170, 140), 331)

def dark_wall(p):
    wall = (34, 26, 30)
    p.rect(-200, -200, 1300, WY0, wall); p.rect(-200, WY1, 1300, 2300, wall)
    p.rect(-200, WY0, WX0, WY1, wall); p.rect(WX1, WY0, 1300, WY1, wall)
    p.rect(WX0 - 30, WY1, WX1 + 30, WY1 + 40, (70, 50, 40))                     # sill
    p.rect(WX0 - 20, WY0 - 20, WX1 + 20, WY0, (60, 44, 36)); p.rect(WX0 - 20, WY0, WX0, WY1, (60, 44, 36)); p.rect(WX1, WY0, WX1 + 20, WY1, (60, 44, 36))

def shutters_fx(img, tt, info, line=0, delay=.6, dur=1.6):
    """Two wooden shutters swing open; light spills into the dark room."""
    q = ease((tt - info['lines'][line][0] - delay) / dur)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    half = (WX1 - WX0) / 2; wd = half * (1 - .85 * q)
    wood, dk = (96, 64, 44), (60, 40, 28)
    for side in (0, 1):
        x0 = WX0 if side == 0 else WX1 - wd
        d.rectangle((x0, WY0, x0 + wd, WY1), fill=wood + (255,))
        for k in range(1, 8):
            yy = WY0 + k * (WY1 - WY0) / 8; d.line([(x0 + 6, yy), (x0 + wd - 6, yy)], fill=dk + (255,), width=5)
    img.alpha_composite(lay)
    if q > 0:                                                   # light spilling onto the floor
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.polygon([(WX0 / 4, WY1 / 4), (WX1 / 4, WY1 / 4), (1000 / 4, 2000 / 4), (80 / 4, 2000 / 4)], fill=(255, 230, 180, int(90 * q)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- life to the dead: a bare tree that blossoms
def _branches(seed=341, x=560, y=1660, ang=-90, ln=270, depth=0, out=None, tips=None):
    if out is None: out, tips = [], []
    rnd = random.Random(seed * 31 + depth * 7 + int(x) + int(y))
    x2 = x + ln * math.cos(math.radians(ang)); y2 = y + ln * math.sin(math.radians(ang))
    out.append(((x, y), (x2, y2), max(4, 34 - depth * 7)))
    if depth >= 4: tips.append((x2, y2)); return out, tips
    for da in (-rnd.uniform(18, 34), rnd.uniform(18, 34)):
        _branches(seed, x2, y2, ang + da, ln * rnd.uniform(.66, .78), depth + 1, out, tips)
    return out, tips
BR, TIPS = _branches()

def dusk_sky(p):
    p.sky([(-.1, (30, 30, 70)), (.4, (90, 80, 130)), (.56, (230, 170, 160)), (.62, (255, 206, 170)), (1.1, (60, 50, 60))])
    p.glow(540, 1120, 520, (255, 210, 170), .7, 1.6)
    stars(p, 120, 342, 700)

def bare_tree(p):
    r = wave_ridge(-200, 1300, 1600, 40, 343, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (70, 60, 70), (24, 20, 26), 1600, 1900)
    for (a, b, w) in BR: p.line([a, b], (52, 40, 44), w)

def blossom_fx(img, tt, info, line=1, dur=2.4):
    """From the cue, blossoms and leaves open along every branch tip, and a soft light rises."""
    t0 = info['lines'][line][0] - .1
    if tt < t0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(344)
    for i, (x, y) in enumerate(TIPS):
        f = ease((tt - t0 - rnd.uniform(0, dur * .6)) / .5)
        if f <= 0: continue
        for j in range(4):
            ox, oy = rnd.uniform(-34, 34), rnd.uniform(-30, 26); r = rnd.uniform(14, 22) * f
            c = BLOSSOM if j % 2 == 0 else (150, 200, 120)
            d.ellipse((x + ox - r, y + oy - r, x + ox + r, y + oy + r), fill=c + (int(240 * f),))
    q = ease((tt - t0) / dur)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse((540 / 4 - 110, 1100 / 4 - 90, 540 / 4 + 110, 1100 / 4 + 90), fill=(255, 220, 230, int(60 * q)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(16)).resize((W, H), Image.BILINEAR))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))

# ---------------------------------------------------------------- what you store in your houses: jars behind a closed door
def store_room(p):
    p.sky([(-.1, (70, 46, 34)), (.5, (120, 80, 56)), (1.1, (40, 26, 20))])
    p.rect(150, 760, 640, 1560, (88, 58, 40)); p.rect(170, 780, 620, 1540, (110, 74, 50))          # closed door
    for k in range(4): p.line([(170 + k * 112, 780), (170 + k * 112, 1540)], (80, 52, 36), 6)
    p.ell(580, 1170, 16, 16, (200, 160, 90))
    for sy in (900, 1180, 1460):                                                                     # shelves with jars
        p.rect(700, sy, 1020, sy + 18, (70, 46, 32))
        for jx in (750, 840, 930, 990):
            h = 110 if jx != 990 else 80
            p.ell(jx, sy - h / 2, 34 if jx != 990 else 24, h / 2, (190, 120, 76)); p.rect(jx - 12, sy - h - 14, jx + 12, sy - h + 6, (150, 92, 58))
    p.grad_poly([(-200, 1560), (1300, 1560), (1300, 2300), (-200, 2300)], (90, 60, 42), (30, 20, 14), 1560, 1900)
    lantern(p, 880, 640, 1.0, MORN)

def lamp_fx(img, tt, info, x=880, y=660):
    k = .8 + .12 * math.sin(tt * 7) + .08 * math.sin(tt * 13)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = 160 * k / 4
    d.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=MORN + (int(80 * k),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- "obvious magic": the town under heavy cloud
def storm_sky(p):
    p.sky([(-.1, (30, 30, 40)), (.5, (70, 70, 84)), (.6, (110, 100, 100)), (1.1, (30, 28, 30))])
    cloud_bank(p, 760, (60, 60, 74), (40, 40, 50), 351, bump=90)

def storm_town(p):
    city(p, 1260, (60, 54, 58), 352, lights=(200, 160, 100))
    p.grad_poly([(-200, 1260), (1300, 1260), (1300, 2300), (-200, 2300)], (70, 60, 56), (20, 18, 18), 1260, 1900)

def cloud_drift_fx(img, tt, info):
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(353)
    for i in range(9):
        x = (rnd.uniform(0, W) + tt * rnd.uniform(14, 30)) % (W + 400) - 200; y = rnd.uniform(820, 1150); r = rnd.uniform(120, 220)
        d.ellipse((x / 4 - r / 4, y / 4 - r / 8, x / 4 + r / 4, y / 4 + r / 8), fill=(40, 40, 52, 120))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- "That is the straight path": a straight road to the sunrise
def path_sky(p):
    p.sky([(-.1, (60, 80, 140)), (.35, (180, 170, 200)), (.5, (255, 200, 150)), (.56, (255, 226, 180)), (1.1, (90, 80, 60))])
    p.glow(540, 1060, 560, (255, 226, 170), 1.0, 1.5); sun(p, 540, 1080, 70, (255, 248, 230))
    rays(p, 540, 1080, (255, 230, 180), n=13, spread=160, a=.12, angle=-90, seed=361)

def path_land(p):
    p.grad_poly([(-200, 1080), (1300, 1080), (1300, 2300), (-200, 2300)], (140, 150, 100), (40, 50, 30), 1080, 1900)
    p.poly([(530, 1080), (550, 1080), (820, 2300), (260, 2300)], (230, 200, 150))
    for k in range(8):                                           # field rows running to the horizon
        f = (k + 1) / 9; p.line([(540 - 20 * f, 1080), (-200 + 700 * (1 - f) - 300, 2300)], (110, 130, 80), 5, 140)
        p.line([(540 + 20 * f, 1080), (1300 - 700 * (1 - f) + 300, 2300)], (110, 130, 80), 5, 140)

def sunrise_fx(img, tt, info, line=1):
    q = ease((tt - info['lines'][line][0]) / 1.6)
    if q <= 0: return
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, a in ((4.5, 30), (2.6, 55), (1.4, 90)):
        r = 70 * k * (.6 + .4 * q) / 4
        d.ellipse((540 / 4 - r, 1080 / 4 - r * .8, 540 / 4 + r, 1080 / 4 + r * .8), fill=(255, 236, 190, int(a * q)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- lesson: birds over the hills at sunrise
def flock_fx(img, tt, info):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(371)
    for i in range(7):
        x = (rnd.uniform(-200, 600) + (tt - info['start']) * rnd.uniform(90, 140)) % (W + 300) - 150
        y = rnd.uniform(1000, 1250) - (tt - info['start']) * 12
        draw_bird(d, x, y, rnd.uniform(.28, .42), .9 * math.sin(tt * 12 + i), (60, 60, 70), (40, 40, 50))
    img.alpha_composite(lay)

# ---- colour grade + film grain (as Reels 25-30)
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(5); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    a = a + (lum - .5) * .08
    shadow = np.clip(.45 - lum, 0, .45) / .45; high = np.clip(lum - .55, 0, .45) / .45
    a = a + shadow * np.array([.0, -.005, .03]) + high * np.array([.03, .012, -.01])
    g = _GRAIN[int(tt * 24) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] / 255.0
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')

# ---------------------------------------------------------------- scenes
SCENES = [
    # 0 bold claim, proved on screen at ~3 s: the clay bird becomes a living bird and flies
    dict(**HOOK, fx=[(clay_bird_fx, {}), 'dust'],
         title=dict(text='A bird of clay became a real bird', arabic=TITLE_AR, hold=99, plain=True), no_caption=(0,),
         lines=['A bird of clay became a real bird.', 'By the permission of Allah.']),
    # 1
    dict(layers=[(morning_sky, 0, 2), (town_dawn, .7)], fx=['dust'], cam='in', bloom=.7,
         lines=['Allah sent Isa, peace be upon him, to the Children of Israel.',
                'He told them: I have come to you with a sign from your Lord.']),
    # 2 the sign, told in full
    dict(**HOOK, fx=[(clay_bird_fx, {'line': 1, 'delay': .8}), 'dust'],
         lines=['He shaped clay like the form of a bird.', 'He breathed into it, and it became a bird.']),
    # 3
    dict(layers=[(window_light, 0, 1), (dark_wall, 1)], fx=[(shutters_fx, {}), 'dust'], cam='hold', bloom=.8,
         lines=['He cured the blind and the leper.']),
    # 4 the peak
    dict(layers=[(dusk_sky, 0, 1), (bare_tree, .9)], fx=[(blossom_fx, {}), 'twinkle'], cam='hold', bloom=.75,
         verse=dict(key='3:49', ar=(26, 30), en='I give life to the dead - by permission of Allah', line=1, ar_size=78, y=470),
         lines=['And he said:', 'I give life to the dead, by permission of Allah.']),
    # 5
    dict(layers=[store_room], fx=[(lamp_fx, {}), 'dust'], cam='in', bloom=.6, pause=.5,
         lines=['He even told them what they ate, and what they stored in their houses.']),
    # 6
    dict(layers=[(storm_sky, 0, 1), (storm_town, .7)], fx=[(cloud_drift_fx, {})], cam='hold', bloom=.4,
         verse=dict(key='5:110', ar=(58, 63), en='This is not but obvious magic', line=1, ar_size=78, y=560),
         lines=['Yet those who disbelieved among them said:', 'This is not but obvious magic.']),
    # 7 the answer
    dict(layers=[(path_sky, 0, 1), (path_land, .8)], fx=[(sunrise_fx, {}), 'dust'], cam='hold', bloom=.85,
         verse=dict(key='3:51', line=1, ar_size=74, y=560),
         lines=['But he told them:', 'Indeed, Allah is my Lord and your Lord, so worship Him. That is the straight path.']),
    # 8 lesson
    dict(layers=[(morning_sky, 0, 2), (morning_hills, .6)], fx=[(flock_fx, {}), 'dust'], cam='in', bloom=.8,
         lesson=dict(text='Every sign pointed to Allah.', after=0, y=600, size=80), no_caption=(0,),
         lines=['Every sign pointed to Allah, his Lord and yours.']),
    # 9 end, back on the hook's stone
    dict(**HOOK, fx=[(clay_bird_fx, {'line': 0, 'delay': 99}), 'dust'],
         end=dict(after=0, line1='Share this with', line2='someone you love'), no_caption=(0,),
         lines=['Share this with someone you love. And follow for a new story from the Quran every day.']),
]

PRON = {'Isa': 'ˈiːsɑː', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """A bird of clay became a real bird. By the permission of Allah. 🕊️

Allah sent Isa (Jesus), peace be upon him, as a messenger to the Children of Israel: "I have come to you with a sign from your Lord in that I design for you from clay [that which is] like the form of a bird, then I breathe into it and it becomes a bird by permission of Allah. And I cure the blind and the leper, and I give life to the dead - by permission of Allah." (Quran 3:49)

He told them what they ate and what they stored in their houses (3:49). Yet those who disbelieved said: "This is not but obvious magic." (Quran 5:110)

His message was clear: "Indeed, Allah is my Lord and your Lord, so worship Him. That is the straight path." (Quran 3:51)

Every sign pointed to Allah.

📖 Sources: Quran 3:49–51, 5:110 (Saheeh International)
Share this with someone you love. Follow for a new story every day.

#QuranicStories #ProphetIsa #IslamicReminder"""

FIRST_COMMENT = """Which sign of Isa (peace be upon him) moves you most? 🤍

"Indeed, Allah is my Lord and your Lord, so worship Him. That is the straight path." (Quran 3:51)

References: Quran, Surah Ali 'Imran 3:49–51 and Surah Al-Ma'idah 5:110 (Saheeh International translation)."""
