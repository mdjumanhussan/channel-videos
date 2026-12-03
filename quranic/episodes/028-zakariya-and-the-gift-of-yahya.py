"""Story 28: Zakariya's prayer and the gift of Yahya. Sources: Quran 19:2-15, 3:38-41, 21:89-90 (Saheeh International).
No people are drawn: no Zakariya, no wife, no Yahya, no angels, no figure or light-shaped person, and nothing stands for Allah.
Shown instead: an empty prayer chamber with a hanging lamp, an old olive tree silvered by the moon, a night sky, dawn over hills,
dry cracked earth, stars appearing out of darkness, green shoots rising from the same earth.
Facts used, all from the verses:
- He called to his Lord a private supplication (19:3).
- "My Lord, indeed my bones have weakened, and my head has filled with white, and never have I been in my supplication to You,
  my Lord, unhappy" (19:4).
- His wife had been barren; "so give me from Yourself an heir" (19:5).
- "O Zechariah, indeed We give you good tidings of a boy whose name will be John. We have not assigned to any before [this] name" (19:7).
- "My Lord, how will I have a boy when my wife has been barren and I have reached extreme old age" (19:8).
- "your Lord says, 'It is easy for Me, for I created you before, while you were nothing" (19:9).
- Allah gave him John (Yahya) (21:90). Yahya was given judgement while yet a boy, and was dutiful to his parents (19:12, 19:14).
Not used: the three nights of silence (19:10-11, cut for length), Maryam's provision (3:37, it belongs to Reel 29),
Yahya's death, his mother's name, any age in years, any Israiliyyat. Narration speaks the verses in Saheeh wording ("Zechariah",
"John") and otherwise says Zakariya and Yahya.
Improvement tried today: a stacked-statement hook. Three short, concrete facts from the verses ("An old man. A barren wife.
And a prayer made in secret.") spoken from 0.2 s over a moving picture, no question and no headline. Reason: our statement hooks
held best (Fire 13 s, Ayyub 16 s, moon-splitting 18 s); question hooks held 2-7 s; Reels 24 and 21 held 2-4 s at ~15 h. And this is
a mercy story with a hopeful payoff, the pattern of the page's day-2 breakouts."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  28'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'An Old Man, a Barren Wife, and a Secret Prayer'
HITS = [(3, 1, 0.0), (5, 1, 0.0)]      # 19:7 the good news, and 19:9 "It is easy for Me"

AMBER = (255, 196, 110); MOON = (226, 232, 250); SAGE = (120, 170, 110)

# ---------------------------------------------------------------- the prayer chamber (hook and end)
def chamber_far(p):
    p.sky([(-.1, (20, 16, 26)), (.4, (40, 30, 36)), (.7, (30, 22, 24)), (1.1, (10, 8, 10))])
    rnd = random.Random(3)
    for row in range(26):                         # faint stone courses
        y = -60 + row * 84
        p.line([(-200, y), (1300, y)], (60, 46, 46), 2, 70)
        off = (row % 2) * 90
        for x in range(-200 + off, 1300, 180): p.line([(x, y), (x, y + 84)], (60, 46, 46), 2, 50)
    # the arched niche: pointed arch, deeper inside
    arch = [(300, 1420), (300, 760)] + [(540 - 240 * math.cos(a), 760 - 330 * math.sin(a) ** 1.25) for a in np.linspace(0, math.pi, 40)] + [(780, 760), (780, 1420)]
    p.poly([(x + (-26 if x < 540 else 26), y + (0 if y > 700 else -26)) for x, y in arch], (78, 58, 52))
    p.grad_poly(arch, (24, 18, 30), (46, 30, 28), 430, 1420)
    # high window with moonlight
    win = [(470, 620), (470, 540)] + [(540 - 70 * math.cos(a), 540 - 90 * math.sin(a)) for a in np.linspace(0, math.pi, 20)] + [(610, 540), (610, 620)]
    p.poly(win, (150, 170, 210)); p.glow(540, 560, 300, (170, 190, 240), .55, 1.6)
    p.line([(540, 450), (540, 620)], (40, 30, 34), 6); p.line([(470, 560), (610, 560)], (40, 30, 34), 6)
    # floor
    p.grad_poly([(-200, 1420), (1300, 1420), (1300, 2300), (-200, 2300)], (70, 50, 44), (20, 14, 14), 1420, 1900)
    # a prayer rug inside the niche (an object)
    rug = [(370, 1460), (710, 1460), (760, 1620), (320, 1620)]
    p.poly(rug, (110, 32, 36)); p.poly([(395, 1478), (685, 1478), (725, 1602), (355, 1602)], (150, 52, 46))
    p.poly([(500, 1490), (580, 1490), (590, 1530), (540, 1515), (490, 1530)], (214, 166, 80))

def chamber_near(p):
    lantern(p, 540, 960, 1.1, AMBER)
    p.glow(540, 1050, 520, AMBER, .35, 1.5)
    p.glow(540, 1500, 300, AMBER, .18, 1.5)

def lamp_fx(img, tt, info, x=540, y=960):
    """The lamp's light breathes and flickers."""
    k = .75 + .15 * math.sin(tt * 7.3) + .1 * math.sin(tt * 13.1 + 1)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = 70 * k; d.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=AMBER + (int(70 * k),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR))

HOOK = dict(layers=[(chamber_far, 0, 1), (chamber_near, .7)], cam='in', bloom=.8)

# ---------------------------------------------------------------- old olive tree under the moon
def olive_sky(p):
    p.sky([(-.1, (8, 12, 30)), (.35, (24, 34, 70)), (.55, (60, 70, 110)), (.62, (80, 86, 120)), (1.1, (10, 12, 24))])
    stars(p, 140, 12, 900); moon(p, 800, 380, 80, crescent=False, col=MOON); p.glow(800, 380, 420, (190, 200, 240), .55, 1.6)

def olive_hills(p):
    mountains(p, 1200, 220, (34, 38, 62), 13, rim=(150, 160, 200))
    r = wave_ridge(-200, 1300, 1330, 40, 14, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (40, 44, 60), (12, 12, 20), 1300, 1900)

def olive_tree(p):
    x, base = 500, 1540; trunk = (50, 42, 46)
    p.poly([(x - 70, base), (x - 34, base - 220), (x - 80, base - 360), (x - 12, base - 390), (x + 30, base - 270), (x + 44, base - 410),
            (x + 100, base - 390), (x + 56, base - 220), (x + 80, base)], trunk)                   # gnarled split trunk
    for a, b, w in (((x - 60, base - 360), (x - 260, base - 500), 18), ((x + 80, base - 400), (x + 280, base - 540), 16),
                    ((x - 10, base - 390), (x + 10, base - 620), 14), ((x - 160, base - 430), (x - 300, base - 440), 8), ((x + 180, base - 470), (x + 330, base - 470), 8)):
        p.line([a, b], trunk, w)
    rnd = random.Random(15)
    for _ in range(420):                           # small silver-white olive leaves catching the moonlight
        ang = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, 1) ** .6
        ax = x + 10 + math.cos(ang) * rr * 400; ay = base - 560 + math.sin(ang) * rr * 190
        L = rnd.uniform(16, 28); t = rnd.uniform(-.8, .8); c = lc((96, 104, 128), (236, 240, 252), rnd.uniform(.15, .95) * (1 - .4 * (ay > base - 520)))
        p.poly([(ax - L * math.cos(t), ay - L * math.sin(t)), (ax - 3 * math.sin(t), ay + 5), (ax + L * math.cos(t), ay + L * math.sin(t)), (ax + 3 * math.sin(t), ay - 5)], c, 240)
    p.glow(x + 140, base - 640, 460, (220, 228, 255), .22, 1.5)

# ---------------------------------------------------------------- night prayer rising
def night_sky(p):
    p.sky([(-.1, (4, 6, 20)), (.4, (14, 20, 52)), (.62, (40, 40, 80)), (.7, (70, 56, 80)), (1.1, (10, 8, 16))])
    stars(p, 260, 21, 1250)
    p.glow(540, 1400, 700, (120, 90, 140), .3, 1.6)

def night_land(p):
    r = wave_ridge(-200, 1300, 1420, 50, 22, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (24, 20, 30), (6, 6, 10), 1400, 1900)
    # a small house with one lit window: the place of the private prayer (no one drawn)
    p.poly([(430, 1440), (430, 1300), (540, 1230), (650, 1300), (650, 1440)], (30, 26, 34))
    p.rect(515, 1320, 565, 1380, AMBER); p.glow(540, 1350, 220, AMBER, .6)

def rising_light_fx(img, tt, info, x=540, y=1340):
    """Small warm lights lift from the lit window toward the sky."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(31)
    for i in range(26):
        ph = rnd.uniform(0, 1); sp = rnd.uniform(.08, .16)
        f = (tt * sp + ph) % 1.0
        yy = y - f * 1100; xx = x + rnd.uniform(-60, 60) + 50 * math.sin(tt * .7 + i) * f
        r = 5 + 4 * (1 - f); a = int(200 * math.sin(f * math.pi))
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 220, 150, a))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2))); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))

# ---------------------------------------------------------------- dawn: the good news
def dawn_sky(p):
    p.sky([(-.1, (40, 50, 100)), (.25, (130, 110, 160)), (.45, (250, 170, 140)), (.55, (255, 214, 160)), (1.1, (120, 90, 80))])
    clouds(p, 41, 500, 880, col=(255, 200, 170), n=7, a=120)
    p.glow(540, 1120, 420, (255, 230, 180), .8, 1.6); sun(p, 540, 1120, 72, (255, 246, 220))

def dawn_hills(p):
    mountains(p, 1180, 200, (110, 90, 120), 42, rim=(255, 220, 180))
    r = wave_ridge(-200, 1300, 1300, 60, 43, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (90, 110, 80), (24, 30, 24), 1280, 1900)
    for x, h in ((140, 260), (930, 300), (1010, 220)): palm(p, x, 1330, h, (30, 34, 30), lean=.05 if x < 500 else -.06)

def sunrise_fx(img, tt, info, x=540, y=1120):
    """The sun's light swells over the hills as the good news comes."""
    t = tt - info['start']; q = ease(t / 4.0)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, a in ((5.5, 40), (3.2, 70), (1.8, 110)):
        r = 70 * k * (.7 + .3 * q) / 4
        d.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=(255, 220, 160, int(a * (.35 + .65 * q))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- barren earth: "how will I have a boy"
def dry_sky(p):
    p.sky([(-.1, (150, 140, 130)), (.4, (214, 190, 160)), (.6, (236, 210, 170)), (1.1, (160, 120, 90))])
    p.glow(760, 500, 600, (255, 240, 210), .6, 1.6); sun(p, 760, 500, 60, (255, 248, 230))

def dry_ground(p):
    r = wave_ridge(-200, 1300, 1080, 30, 51, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (200, 160, 120), (120, 84, 56), 1060, 1900)
    rnd = random.Random(52)
    for _ in range(46):                            # cracks in the dry earth
        x, y = rnd.uniform(-100, 1180), rnd.uniform(1120, 1980); pts = [(x, y)]
        for _ in range(rnd.randint(3, 7)):
            x += rnd.uniform(-90, 90); y += rnd.uniform(-20, 40) * (1 + (y - 1100) / 600); pts.append((x, y))
        p.line(pts, (96, 64, 42), 2 + (y - 1100) / 250, 220)

def dead_tree(p):
    x, base = 700, 1240; col = (70, 52, 42)
    p.poly([(x - 18, base), (x - 8, base - 300), (x + 8, base - 300), (x + 18, base)], col)
    for a, b, w in (((x, base - 220), (x - 160, base - 380), 10), ((x, base - 280), (x + 140, base - 440), 9), ((x - 100, base - 320), (x - 170, base - 450), 6),
                    ((x + 80, base - 360), (x + 60, base - 500), 6), ((x, base - 300), (x + 10, base - 470), 8)):
        p.line([a, b], col, w)

# ---------------------------------------------------------------- "while you were nothing": light out of darkness
def void_far(p):
    p.sky([(-.1, (2, 2, 8)), (.5, (6, 6, 18)), (1.1, (2, 2, 6))])
    p.glow(540, 1100, 700, (60, 50, 110), .2, 1.6)

def stars_appear_fx(img, tt, info, start=.6, n=180):
    """Out of the dark, points of light appear one by one and gather into a bright field."""
    t = tt - info['start'] - start; rnd = random.Random(61)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        x, y = rnd.uniform(40, W - 40), rnd.uniform(860, 1420) if i % 3 else rnd.uniform(100, 1460)
        on = clamp((t - i * .03) / .5)
        if on <= 0: continue
        r = rnd.choice([2, 3, 3, 4, 6]) * (1 + .3 * math.sin(tt * 3 + i))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 240, 220, int(230 * on)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); img.alpha_composite(lay)
    q = clamp(t / 6)
    if q > 0:
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.ellipse((W / 8 - 120, 1140 / 4 - 50, W / 8 + 120, 1140 / 4 + 50), fill=(200, 180, 255, int(70 * q)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- the gift: green from the dry earth
def green_sky(p):
    p.sky([(-.1, (90, 150, 210)), (.35, (160, 200, 230)), (.55, (240, 236, 210)), (1.1, (150, 160, 110))])
    p.glow(300, 600, 560, (255, 250, 230), .7, 1.6); sun(p, 300, 600, 56, (255, 252, 236))
    clouds(p, 71, 380, 760, col=(255, 255, 255), n=6, a=150)

def green_ground(p):
    mountains(p, 1080, 160, (120, 150, 130), 72, rim=(240, 250, 230))
    r = wave_ridge(-200, 1300, 1100, 30, 51, 3, 10)        # same line as the dry earth
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (150, 140, 96), (84, 80, 50), 1060, 1900)
    for x, h in ((120, 330), (960, 360)): palm(p, x, 1160, h, (40, 80, 44), lean=.04 if x < 500 else -.05)

def sprout_fx(img, tt, info, start=.2, grow=3.5):
    """Green shoots rise across the field and open their leaves."""
    t = tt - info['start'] - start; rnd = random.Random(73)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(70):
        x = rnd.uniform(-20, W + 20); y = rnd.uniform(1150, 1900); sc = .5 + (y - 1150) / 750
        q = ease((t - rnd.uniform(0, 1.6)) / grow)
        if q <= 0: continue
        h = 120 * sc * q; sway = 8 * sc * math.sin(tt * 1.3 + i)
        top = (x + sway, y - h)
        d.line([(x, y), (x + sway * .4, y - h * .5), top], fill=(70, 140, 60, 255), width=max(2, int(6 * sc)))
        for side in (-1, 1):
            lw = 46 * sc * q
            lx, ly = top[0] + side * lw * .5, top[1] + 10 * sc
            d.polygon([top, (lx, ly - 14 * sc), (top[0] + side * lw, ly + 6 * sc), (lx, ly + 10 * sc)], fill=(110, 190, 80, 255))
    img.alpha_composite(lay)

# ---------------------------------------------------------------- lesson: night, the lamp in the window again
def lesson_sky(p):
    p.sky([(-.1, (6, 8, 24)), (.4, (20, 26, 60)), (.6, (50, 46, 86)), (1.1, (10, 8, 16))])
    stars(p, 200, 81, 1200); moon(p, 820, 320, 56, crescent=True, col=MOON)

# ---- colour grade + film grain (as Reels 25-27)
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(5); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    a = a + (lum - .5) * .08
    shadow = np.clip(.45 - lum, 0, .45) / .45; high = np.clip(lum - .55, 0, .45) / .45
    a = a + shadow * np.array([-.005, .0, .03]) + high * np.array([.03, .015, -.015])
    g = _GRAIN[int(tt * 24) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] / 255.0
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')

# ---------------------------------------------------------------- scenes
SCENES = [
    # no headline: the stacked-statement hook is spoken from 0.2 s over the lamp-lit chamber
    dict(**HOOK, fx=[(lamp_fx, {}), 'dust'],
         lines=['An old man. A barren wife.', 'And a prayer made in secret.']),
    dict(layers=[(olive_sky, 0, 1), (olive_hills, .5), (olive_tree, .85)], fx=['twinkle'], cam='in', bloom=.7,
         verse=dict(key='19:4', ar=(1, 9), en='My Lord, indeed my bones have weakened, and my head has filled with white', line=1, ar_size=72, y=500),
         lines=['Zakariya, peace be upon him, called to his Lord in private.', 'My Lord, indeed my bones have weakened, and my head has filled with white.']),
    dict(layers=[(night_sky, 0, 1), (night_land, .7)], fx=[(rising_light_fx, {}), 'twinkle'], cam='up', bloom=.75, pause=.6,
         verse=dict(key='19:4', ar=(9, 14), en='never have I been in my supplication to You, my Lord, unhappy', line=0, ar_size=78, y=560),
         lines=['And never have I been in my supplication to You, my Lord, unhappy.', 'So give me from Yourself an heir.']),
    dict(layers=[(dawn_sky, 0, 1), (dawn_hills, .7)], fx=[(sunrise_fx, {}), 'dust'], cam='hold', bloom=.9,
         verse=dict(key='19:7', ar=(0, 6), en='O Zechariah, indeed We give you good tidings of a boy whose name will be John', line=1, ar_size=72, y=560),
         lines=['Then came the good news.', 'O Zechariah, indeed We give you good tidings of a boy whose name will be John.']),
    dict(layers=[(dry_sky, 0, 2), (dry_ground, .6), (dead_tree, .8)], fx=['sand'], cam='right', bloom=.5,
         lines=['He said: My Lord, how will I have a boy,', 'when my wife has been barren and I have reached extreme old age?']),
    dict(layers=[(void_far, 0)], fx=[(stars_appear_fx, {})], cam='hold', bloom=.9,
         verse=dict(key='19:9', ar=(4, 14), en='It is easy for Me, for I created you before, while you were nothing', line=1, ar_size=72, y=560),
         lines=['Your Lord says:', 'It is easy for Me, for I created you before, while you were nothing.']),
    dict(layers=[(green_sky, 0, 2), (green_ground, .6)], fx=[(sprout_fx, {}), 'dust'], cam='hold', bloom=.75,
         lines=['And Allah gave him Yahya,', 'given judgement while yet a boy, and dutiful to his parents.']),
    dict(layers=[(lesson_sky, 0, 1), (night_land, .7)], fx=[(rising_light_fx, {}), 'twinkle'], cam='in', bloom=.7,
         lesson=dict(text='Nothing is too hard for Allah. Keep asking.', after=0, y=600, size=78), no_caption=(0,),
         lines=['Nothing is too hard for Allah. Keep asking.']),
    dict(**HOOK, fx=[(lamp_fx, {}), 'dust'],
         end=dict(after=0, line1='Share this with someone', line2='still waiting for an answer'), no_caption=(0,),
         lines=['Share this with someone still waiting for an answer. And follow for a new story from the Quran every day.']),
]

PRON = {'Zakariya': 'zˌækəɹˈiːjə', 'Yahya': 'jˈɑːjɐ', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """An old man. A barren wife. And a prayer made in secret. 🤍

Zakariya (Zechariah), peace be upon him, called to his Lord in private (Quran 19:3): "My Lord, indeed my bones have weakened, and my head has filled with white, and never have I been in my supplication to You, my Lord, unhappy." (19:4) His wife had been barren, and he asked: "give me from Yourself an heir" (19:5).

"O Zechariah, indeed We give you good tidings of a boy whose name will be John." (Quran 19:7)

He asked how, at his age. "Your Lord says, 'It is easy for Me, for I created you before, while you were nothing.'" (19:9)

Allah gave him Yahya (John), given judgement while yet a boy, and dutiful to his parents (19:12–14, 21:90).

Nothing is too hard for Allah. Keep asking.

📖 Sources: Quran 19:2–15, 21:89–90 (Saheeh International)
Share this with someone still waiting for an answer. Follow for a new story every day.

#QuranicStories #ProphetZakariya #IslamicReminder"""

FIRST_COMMENT = """What are you still asking Allah for? Keep asking. 🤍

"And never have I been in my supplication to You, my Lord, unhappy." (Quran 19:4)

References: Quran, Surah Maryam 19:2–15 and Surah Al-Anbiya 21:89–90 (Saheeh International translation)."""
