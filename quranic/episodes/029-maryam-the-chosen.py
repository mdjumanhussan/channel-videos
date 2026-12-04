"""Story 29: Maryam, the chosen one. Sources: Quran 3:35-37, 3:42 (Saheeh International); 3:33-47 read in full.
No people are drawn: no Maryam, no mother, no Zakariya, no angels, no figure or light-shaped person, and nothing stands for Allah.
Shown instead: a sanctuary on a hill at dawn, a house with a lit window at night, a white lily opening, a young tree growing
beside a garden wall, an empty prayer chamber with a covered basket, a shaft of light, a still lake at sunrise.
Facts used, all from the verses:
- The wife of 'Imran pledged what was in her womb, consecrated for Allah's service, and asked Him to accept it (3:35).
- "My Lord, I have delivered a female" ... "I have named her Mary" (3:36).
- Her Lord accepted her with good acceptance, caused her to grow in a good manner, and put her in the care of Zechariah (3:37).
- Every time Zechariah entered upon her in the prayer chamber he found provision with her; "O Mary, from where is this [coming]
  to you?" "It is from Allah. Indeed, Allah provides for whom He wills without account" (3:37).
- The angels said: "O Mary, indeed Allah has chosen you and purified you and chosen you above the women of the worlds" (3:42).
Not used: what the provision was (the Quran does not say; no fruit, no seasons), the mother's or father's details beyond the verses,
the casting of pens (3:44), the good tidings of Isa (3:45-47, Reel 30's story), any Israiliyyat. "Satan" in 3:36 is not shown or said.
Narration speaks the verses in Saheeh wording ("Mary") and otherwise says Maryam.
Improvement tried today: a before/after reveal hook in plain words. Frame 1 states the start and the end of the story in two short
spoken lines ("A mother gave her unborn child to Allah. Allah chose that child above the women of the worlds."), so the payoff is
promised in the first 4 s and paid by a verse card (3:42). Reason: UGC Copilot's 2026 Facebook Reels hook guide ranks before/after
reveals among the strongest openers and says Facebook's broader, older audience needs plainer hooks than TikTok; our hoopoe Reel
(question-style, no headline) held only ~1.3 s at 15 h."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  29'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'She Gave Her Unborn Child to Allah'
HITS = [(5, 0, 0.0), (6, 1, 0.0)]      # 3:37 "It is from Allah", and 3:42 "chosen you above the women of the worlds"

ROSE = (255, 186, 196); LAV = (196, 176, 240); PEARL = (250, 246, 255); TEAL = (40, 120, 130); WARM = (255, 206, 140)

# ---------------------------------------------------------------- sanctuary on the hill at dawn (hook, lesson, end)
def dawn_sky(p):
    p.sky([(-.1, (60, 50, 110)), (.3, (150, 120, 180)), (.48, (250, 170, 190)), (.58, (255, 214, 200)), (1.1, (90, 70, 100))])
    clouds(p, 11, 420, 900, col=(255, 200, 214), n=7, a=120)
    p.glow(700, 1080, 520, (255, 220, 210), .7, 1.6); sun(p, 700, 1110, 60, (255, 244, 236))

def sanctuary_hill(p):
    mountains(p, 1180, 180, (120, 96, 150), 12, rim=(255, 210, 220))
    hill = wave_ridge(-200, 1300, 1180, 70, 13, 3, 10)
    p.grad_poly(hill + [(1300, 2300), (-200, 2300)], (96, 80, 120), (30, 24, 40), 1150, 1900)
    # the sanctuary: a long stone hall with arches and one dome, on the crest
    x0, x1, base = 300, 780, 1170; stone = (70, 56, 86)
    p.rect(x0, base - 150, x1, base, stone)
    p.ell(540, base - 150, 90, 70, stone); p.rect(450, base - 160, 630, base - 150, stone)
    for i in range(7):
        ax = x0 + 40 + i * 68
        p.rect(ax - 18, base - 110, ax + 18, base - 20, (40, 30, 50))
        p.ell(ax, base - 110, 18, 18, (40, 30, 50))
    p.rect(522, base - 120, 558, base - 40, WARM); p.glow(540, base - 80, 160, WARM, .7)
    for x, h in ((120, 300), (960, 330), (1040, 240)): palm(p, x, 1240, h, (40, 30, 50), lean=.05 if x < 500 else -.06)

def window_fx(img, tt, info, x=540, y=1090):
    """The sanctuary's one lit window breathes softly."""
    k = .8 + .2 * math.sin(tt * 2.1)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = 46 * k; d.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=WARM + (int(60 * k),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(16)).resize((W, H), Image.BILINEAR))

HOOK = dict(layers=[(dawn_sky, 0, 1), (sanctuary_hill, .7)], cam='in', bloom=.8)

# ---------------------------------------------------------------- the pledge: a house at night, one lit window
def night_sky(p):
    p.sky([(-.1, (8, 8, 30)), (.4, (30, 26, 70)), (.6, (70, 50, 100)), (.68, (110, 70, 110)), (1.1, (12, 8, 18))])
    stars(p, 240, 21, 1200); moon(p, 300, 360, 54, crescent=True, col=PEARL)

def night_house(p):
    r = wave_ridge(-200, 1300, 1420, 40, 22, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (34, 26, 44), (8, 6, 12), 1400, 1900)
    p.poly([(400, 1460), (400, 1290), (680, 1290), (680, 1460)], (40, 32, 52))
    p.poly([(380, 1300), (700, 1300), (640, 1250), (440, 1250)], (30, 24, 40))
    p.rect(520, 1330, 580, 1400, WARM); p.glow(550, 1365, 240, WARM, .6)
    p.line([(550, 1330), (550, 1400)], (40, 32, 52), 4); p.line([(520, 1365), (580, 1365)], (40, 32, 52), 4)
    tree(p, 860, 1440, 260, (30, 24, 34), (40, 44, 60), 23)

def motes_fx(img, tt, info, x=550, y=1360):
    """Pale lavender motes lift from the window toward the sky, like a prayer rising."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(24)
    for i in range(30):
        ph = rnd.uniform(0, 1); sp = rnd.uniform(.07, .14); f = (tt * sp + ph) % 1.0
        yy = y - f * 1150; xx = x + rnd.uniform(-50, 50) + 70 * math.sin(tt * .6 + i) * f
        r = 4 + 4 * (1 - f); a = int(210 * math.sin(f * math.pi))
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(230, 220, 255, a))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2))); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))

# ---------------------------------------------------------------- "I have delivered a female": a white lily opens in a morning garden
def garden_sky(p):
    p.sky([(-.1, (40, 70, 130)), (.3, (90, 130, 190)), (.45, (190, 210, 230)), (.55, (250, 236, 226)), (1.1, (150, 170, 130))])
    p.glow(820, 560, 520, (255, 250, 236), .7, 1.6); sun(p, 820, 560, 54, (255, 252, 240))
    clouds(p, 31, 380, 760, col=(255, 255, 255), n=6, a=140)

def garden_ground(p):
    mountains(p, 1080, 150, (130, 160, 150), 32, rim=(240, 250, 236))
    r = wave_ridge(-200, 1300, 1120, 30, 33, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (110, 150, 90), (34, 60, 34), 1100, 1900)
    rnd = random.Random(34)
    for _ in range(160):                            # grass blades
        x, y = rnd.uniform(-150, 1250), rnd.uniform(1150, 1950); h = 20 + (y - 1150) / 18
        p.line([(x, y), (x + rnd.uniform(-8, 8), y - h)], lc((60, 110, 50), (140, 190, 90), rnd.random()), 2 + (y - 1150) / 400, 220)
    # the stem and leaves of the lily
    p.line([(540, 1560), (548, 1380), (540, 1220)], (60, 120, 60), 12)
    p.poly([(544, 1460), (420, 1360), (548, 1420)], (70, 140, 70)); p.poly([(544, 1400), (680, 1320), (548, 1370)], (80, 150, 76))

def lily_fx(img, tt, info, x=540, y=1210, start=.3, open_s=3.5):
    """Six white petals open slowly from a closed bud."""
    q = ease((tt - info['start'] - start) / open_s); sway = 4 * math.sin(tt * 1.1)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(6):
        a = math.radians(-90 + (k - 2.5) * (14 + 22 * q))
        L = 120 + 30 * q
        tip = (x + sway + L * math.cos(a), y + L * math.sin(a) * (.55 + .45 * q))
        side = math.radians(90); w = 26 + 12 * q
        l = (x + sway + w * math.cos(a + side) * .6, y + 8); r = (x + sway + w * math.cos(a - side) * .6, y + 8)
        mid = ((x + sway + tip[0]) / 2, (y + tip[1]) / 2)
        d.polygon([l, (mid[0] + w * math.cos(a + side), mid[1] + w * math.sin(a + side)), tip,
                   (mid[0] + w * math.cos(a - side), mid[1] + w * math.sin(a - side)), r], fill=(252, 250, 255, 255))
    d.ellipse((x + sway - 14, y - 6, x + sway + 14, y + 18), fill=(255, 220, 140, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(lay)

# ---------------------------------------------------------------- "caused her to grow in a good manner": a young tree grows by a garden wall
def noon_sky(p):
    p.sky([(-.1, (90, 150, 210)), (.4, (160, 200, 236)), (.6, (246, 230, 200)), (1.1, (170, 150, 110))])
    p.glow(260, 520, 540, (255, 248, 226), .7, 1.6); sun(p, 260, 520, 58, (255, 252, 236))

def walled_garden(p):
    r = wave_ridge(-200, 1300, 1300, 20, 41, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (170, 150, 100), (70, 60, 40), 1280, 1900)
    wall = (200, 170, 130); shade = (150, 120, 90)
    p.rect(-200, 1080, 1300, 1310, wall)
    for row in range(5):
        y = 1080 + row * 46; off = (row % 2) * 60
        p.line([(-200, y), (1300, y)], shade, 3)
        for xx in range(-200 + off, 1300, 120): p.line([(xx, y), (xx, y + 46)], shade, 3)
    p.rect(-200, 1060, 1300, 1085, (220, 196, 156))
    # an arched gate
    p.rect(820, 1130, 960, 1310, (70, 56, 46)); p.ell(890, 1130, 70, 60, (70, 56, 46))

def grow_tree_fx(img, tt, info, x=420, base=1560, start=.2, grow=5.0):
    """A sapling rises, branches out and fills with leaves."""
    q = ease((tt - info['start'] - start) / grow); rnd = random.Random(42)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    h = 120 + 520 * q; top = (x, base - h)
    d.line([(x, base), top], fill=(90, 64, 44, 255), width=int(8 + 18 * q))
    for i in range(6):
        bq = clamp((q - .25 - i * .08) / .35)
        if bq <= 0: continue
        by = base - h * (.45 + i * .09); side = -1 if i % 2 else 1; L = (150 - i * 12) * bq
        d.line([(x, by), (x + side * L, by - L * .6)], fill=(90, 64, 44, 255), width=max(3, int(10 * bq)))
    for j in range(140):
        lq = clamp((q - .35 - rnd.uniform(0, .45)) / .2)
        ang = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, 1) ** .6
        cx = x + math.cos(ang) * rr * 230 * q; cy = base - h + 40 + math.sin(ang) * rr * 150 * q
        r = 16 * lq
        if r < 1: continue
        d.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=lc((60, 130, 60), (150, 200, 90), rnd.random()) + (255,))
    img.alpha_composite(lay)

# ---------------------------------------------------------------- the prayer chamber with provision (teal tiles, a covered basket)
def chamber(p):
    p.sky([(-.1, (16, 40, 48)), (.5, (24, 64, 70)), (1.1, (8, 20, 24))])
    for row in range(30):                           # tiles
        y = -100 + row * 80
        p.line([(-200, y), (1300, y)], (40, 90, 96), 2, 90)
        for xx in range(-200 + (row % 2) * 40, 1300, 80): p.ell(xx, y + 40, 10, 10, (60, 120, 124), 80)
    arch = [(260, 1440), (260, 780)] + [(540 - 280 * math.cos(a), 780 - 380 * math.sin(a) ** 1.25) for a in np.linspace(0, math.pi, 40)] + [(820, 780), (820, 1440)]
    p.poly([(x + (-30 if x < 540 else 30), y + (0 if y > 720 else -30)) for x, y in arch], (120, 96, 70))
    p.grad_poly(arch, (20, 44, 52), (40, 70, 70), 400, 1440)
    win = [(480, 700), (480, 600)] + [(540 - 60 * math.cos(a), 600 - 80 * math.sin(a)) for a in np.linspace(0, math.pi, 20)] + [(600, 600), (600, 700)]
    p.poly(win, (220, 236, 240)); p.glow(540, 630, 280, (230, 246, 250), .55, 1.6)
    p.grad_poly([(-200, 1440), (1300, 1440), (1300, 2300), (-200, 2300)], (90, 70, 56), (24, 18, 14), 1440, 1900)
    # a stone ledge and a covered basket (the Quran does not say what the provision was, so it stays covered)
    p.rect(360, 1320, 720, 1360, (150, 124, 96)); p.rect(360, 1360, 720, 1380, (100, 80, 62))
    p.poly([(440, 1320), (640, 1320), (610, 1230), (470, 1230)], (170, 120, 64))
    for i in range(5): p.line([(446 + i * 6, 1300 - i * 18), (634 - i * 6, 1300 - i * 18)], (120, 80, 40), 3)
    p.poly([(458, 1236), (622, 1236), (600, 1190), (540, 1170), (480, 1190)], (236, 226, 206))      # cloth cover
    p.glow(540, 1250, 260, WARM, .55)

def shaft_fx(img, tt, info, start=.0):
    """A shaft of light falls from the window onto the basket, with motes drifting down in it without end."""
    q = ease((tt - info['start'] - start) / 1.5)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(480 / 4, 650 / 4), (600 / 4, 650 / 4), (700 / 4, 1260 / 4), (380 / 4, 1260 / 4)], fill=(255, 236, 196, int(70 * q)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))
    pl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pl); rnd = random.Random(52)
    for i in range(60):
        ph = rnd.uniform(0, 1); f = (tt * rnd.uniform(.08, .16) + ph) % 1.0
        yy = 660 + f * 600; xx = 540 + rnd.uniform(-.5, .5) * (120 + 200 * f) + 14 * math.sin(tt + i)
        r = rnd.choice([2, 3, 4]); a = int(220 * q * math.sin(f * math.pi))
        pd.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 240, 200, a))
    img.alpha_composite(pl.filter(ImageFilter.GaussianBlur(4))); img.alpha_composite(pl)

# ---------------------------------------------------------------- "chosen you and purified you": a still lake at sunrise
def lake_sky(p):
    p.sky([(-.1, (40, 40, 100)), (.3, (110, 100, 170)), (.42, (220, 180, 210)), (.49, (255, 226, 214)), (.52, (255, 244, 232)), (1.1, (160, 170, 210))])
    p.glow(540, 960, 520, (255, 252, 240), .9, 1.6); sun(p, 540, 960, 66, (255, 255, 248))
    clouds(p, 61, 420, 820, col=(255, 236, 240), n=6, a=110)

def lake(p):
    mountains(p, 1000, 140, (150, 140, 190), 62, rim=(255, 240, 240))
    p.grad_poly([(-200, 1000), (1300, 1000), (1300, 2300), (-200, 2300)], (236, 226, 246), (90, 100, 150), 1000, 1900)
    p.glow(540, 1150, 360, (255, 252, 240), .6, 1.4)
    rnd = random.Random(63)
    for i in range(26):                             # light ripples on the still water
        y = 1020 + i ** 1.5 * 6; w = 60 + i * 14
        p.line([(540 - w + rnd.uniform(-30, 30), y), (540 + w + rnd.uniform(-30, 30), y)], (255, 250, 240), 2 + i * .1, 120)
    for x, y, s in ((200, 1500, 1.0), (880, 1640, 1.2), (330, 1780, 1.3), (760, 1420, .8)):   # lily pads with white lilies
        p.ell(x, y, 80 * s, 26 * s, (70, 120, 80)); p.ell(x, y - 14 * s, 24 * s, 16 * s, (252, 250, 255))

def swell_fx(img, tt, info, x=540, y=960):
    """The sunrise light swells and pulses gently over the lake."""
    q = ease((tt - info['start']) / 4.0)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, a in ((6.0, 34), (3.4, 60), (1.9, 100)):
        r = 66 * k * (.7 + .3 * q) / 4 * (1 + .03 * math.sin(tt * 2))
        d.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=(255, 250, 236, int(a * (.4 + .6 * q))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))

# ---- colour grade + film grain (as Reels 25-28)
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
    # before/after hook, spoken from 0.2 s: the start of the story and its end, in plain words
    dict(**HOOK, fx=[(window_fx, {}), 'dust'],
         lines=['A mother gave her unborn child to Allah.', 'Allah chose that child above the women of the worlds.']),
    dict(layers=[(night_sky, 0, 1), (night_house, .7)], fx=[(motes_fx, {}), 'twinkle'], cam='up', bloom=.75,
         verse=dict(key='3:35', ar=(4, 14), en='My Lord, indeed I have pledged to You what is in my womb, consecrated [for Your service], so accept this from me', line=1, ar_size=70, y=560),
         lines=['The wife of Imran prayed:', 'My Lord, indeed I have pledged to You what is in my womb, consecrated for Your service, so accept this from me.']),
    dict(layers=[(garden_sky, 0, 2), (garden_ground, .7)], fx=[(lily_fx, {}), 'dust'], cam='hold', bloom=.8,
         verse=dict(key='3:36', ar=(3, 7), en='My Lord, I have delivered a female', line=1, ar_size=80, y=560),
         lines=['When she delivered her, she said:', 'My Lord, I have delivered a female.', 'And she named her Maryam.']),
    dict(layers=[(noon_sky, 0, 1), (walled_garden, .6)], fx=[(grow_tree_fx, {}), 'dust'], cam='hold', bloom=.6,
         lines=['Her Lord accepted her with good acceptance,', 'and placed her in the care of Zakariya, peace be upon him.']),
    dict(layers=[(chamber, .5)], fx=['dust'], cam='in', bloom=.7, pause=.5,
         verse=dict(key='3:37', ar=(17, 22), en='O Mary, from where is this [coming] to you?', line=1, ar_size=80, y=470),
         lines=['Every time he entered her prayer chamber, he found provision with her.', 'He said: O Mary, from where is this coming to you?']),
    dict(layers=[(chamber, .5)], fx=[(shaft_fx, {})], cam='hold', bloom=.9, no_caption=(1,),
         verse=dict(key='3:37', ar=(23, 34), en='It is from Allah. Indeed, Allah provides for whom He wills without account', line=0, ar_size=70, y=470),
         lines=['She said: It is from Allah.', 'Indeed, Allah provides for whom He wills without account.']),
    dict(layers=[(lake_sky, 0, 2), (lake, .6)], fx=[(swell_fx, {}), 'twinkle'], cam='hold', bloom=.9,
         verse=dict(key='3:42', ar=(3, 12), en='O Mary, indeed Allah has chosen you and purified you and chosen you above the women of the worlds', line=1, ar_size=70, y=520),
         lines=['Then the angels said:', 'O Mary, indeed Allah has chosen you and purified you, and chosen you above the women of the worlds.']),
    dict(layers=[(dawn_sky, 0, 1), (sanctuary_hill, .7)], fx=[(window_fx, {}), 'dust'], cam='in', bloom=.8,
         lesson=dict(text='Give your best to Allah. He provides without account.', after=0, y=600, size=76), no_caption=(0,),
         lines=['Give your best to Allah. He provides without account.']),
    dict(**HOOK, fx=[(window_fx, {}), 'dust'],
         end=dict(after=0, line1='Share this with a mother', line2='who prays for her child'), no_caption=(0,),
         lines=['Share this with a mother who prays for her child. And follow for a new story from the Quran every day.']),
]

PRON = {'Zakariya': 'zˌækəɹˈiːjə', 'Maryam': 'mˈɑːɹjæm', 'Imran': 'ɪmɹˈɑːn', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """A mother gave her unborn child to Allah. Allah chose that child above the women of the worlds. 🤍

The wife of 'Imran prayed: "My Lord, indeed I have pledged to You what is in my womb, consecrated [for Your service], so accept this from me." (Quran 3:35)

When she delivered, she said: "My Lord, I have delivered a female," and she named her Mary (Maryam) (3:36). Her Lord accepted her with good acceptance and put her in the care of Zakariya (Zechariah), peace be upon him (3:37).

Every time he entered her prayer chamber, he found provision with her. "O Mary, from where is this [coming] to you?" She said, "It is from Allah. Indeed, Allah provides for whom He wills without account." (Quran 3:37)

"O Mary, indeed Allah has chosen you and purified you and chosen you above the women of the worlds." (Quran 3:42)

Give your best to Allah. He provides without account.

📖 Sources: Quran 3:35–37, 3:42 (Saheeh International)
Share this with a mother who prays for her child. Follow for a new story every day.

#QuranicStories #Maryam #IslamicReminder"""

FIRST_COMMENT = """What is one thing you have given to Allah, hoping He accepts it? 🤍

"...so accept this from me. Indeed, You are the Hearing, the Knowing." (Quran 3:35)

References: Quran, Surah Ali 'Imran 3:35–37 and 3:42 (Saheeh International translation)."""
