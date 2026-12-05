"""Story 30: The birth of Isa. Sources: Quran 19:16-34 (Saheeh International), read in full.
No people are drawn: no Maryam, no Isa, no angel, no crowd, no figure or light-shaped person, and nothing stands for Allah.
Shown instead: a town at night with lanterns and a wooden cradle under a cloth (hook, end), a hanging screen toward the eastern
dawn, a starry sky with soft rays, a lone palm in a remote place at noon, a stream appearing beneath it, ripe dates falling,
a town by day, the cradle in warm light, the palm and stream at sunset.
Facts used, all from the verses (narration):
- Allah sent her His angel, the messenger of her Lord, to give her news of a pure boy (19:17, 19:19); she had withdrawn to a place
  toward the east and taken a screen (19:16-17), shown as the dawn screen.
- "How can I have a boy while no man has touched me" (19:20, verse card; the verse continues, not quoted on screen).
- The pains of childbirth drove her to the trunk of a palm tree; "Oh, I wish I had died before this and was in oblivion,
  forgotten" (19:23).
- She was called from below her: "Do not grieve; your Lord has provided beneath you a stream" (19:24, verse card). The narration
  does not say who called (the verse says only "he"): "a call came from below her".
- She was told to shake the palm tree, and it would drop ripe, fresh dates upon her (19:25).
- She brought him to her people, carrying him; they reproached her (19:27-28, said as "They blamed her").
- She pointed to him; "How can we speak to one who is in the cradle a child" (19:29).
- "[Jesus] said, 'Indeed, I am the servant of Allah. He has given me the Scripture and made me a prophet'" (19:30, verse card).
The caption also quotes 19:20 in full and 19:21 ("It is easy for Me...") exactly.
Not used: what the angel looked like (19:17 is not drawn or described), "sister of Aaron" (19:28), 19:26 (the vow of silence),
19:31-34 (left out for length; not paraphrased), any detail from outside the Quran (no place names, no season, no manger, no star).
The cradle is drawn as an empty object under a cloth; nothing is shown inside it.
Narration speaks the verses in Saheeh wording ("Mary") and otherwise says Maryam and Isa.
Improvement tried today: an Ayyub-style plain headline on frame 1 that matches the spoken bold-claim hook word for word
("A baby in the cradle spoke."), with the Arabic of 19:29 under it, and the karaoke caption hidden on that line. Reason: the
last three Reels with no frame-1 text held 3-5 s; Ayyub (plain headline = spoken hook) held 16-17 s; Virlo's Nov 2026 data on
735+ faith explainers found bold-claim hooks and first-frame on-screen text had the best hit rates (playbook 2026-12-05)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  30'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'A Baby in the Cradle Spoke'
TITLE_AR = ' '.join(quran()['verses']['19:29']['ar'].split()[7:10])      # "in the cradle a child"
HITS = [(4, 1, 0.0), (7, 1, 0.0)]      # 19:24 "Do not grieve", and 19:30 "Indeed, I am the servant of Allah"

AMBER = (255, 190, 100); CEDAR = (120, 74, 44); CLOTH = (246, 238, 222); INDIGO = (24, 22, 60); PALMG = (40, 70, 44)
WATER = (150, 220, 236)

# ---------------------------------------------------------------- new helper: a wooden cradle under a cloth (an object only)
def cradle(p, cx, base, s=1.0, wood=CEDAR, cloth=CLOTH):
    """A wooden cradle on two curved rockers, its top covered by a draped cloth. Nothing is drawn inside it."""
    dark = lc(wood, (0, 0, 0), .45)
    for side in (-1, 1):                            # two curved rockers
        pts = [(cx + side * 40 * s + 260 * s * math.cos(a), base - 40 * s + 60 * s * math.sin(a)) for a in np.linspace(math.radians(20), math.radians(160), 24)]
        p.line(pts, dark, 14 * s)
    body = [(cx - 230 * s, base - 260 * s), (cx + 230 * s, base - 260 * s), (cx + 200 * s, base - 40 * s), (cx - 200 * s, base - 40 * s)]
    p.poly(body, wood)
    for i in range(9):                              # slats
        x = cx - 190 * s + i * 47.5 * s
        p.line([(x, base - 250 * s), (x + (cx - x) * .06, base - 50 * s)], dark, 6 * s)
    p.rect(cx - 245 * s, base - 280 * s, cx + 245 * s, base - 252 * s, lc(wood, (255, 220, 170), .2))
    # the cloth: a soft cover across the top, falling in folds over both ends
    top = [(cx - 260 * s, base - 270 * s)] + [(cx + x * s, base - 300 * s - 18 * s * math.sin(x / 70)) for x in range(-240, 241, 40)] + [(cx + 260 * s, base - 270 * s)]
    p.poly(top + [(cx + 270 * s, base - 150 * s), (cx + 230 * s, base - 170 * s), (cx + 210 * s, base - 240 * s),
                  (cx - 210 * s, base - 240 * s), (cx - 230 * s, base - 170 * s), (cx - 270 * s, base - 150 * s)], cloth)
    for k in range(5):                              # fold lines
        x = cx + (-180 + k * 90) * s
        p.line([(x, base - 296 * s), (x + 10 * s, base - 244 * s)], lc(cloth, (150, 130, 110), .5), 3 * s, 160)

def date_palm(p, x, base, h, trunk=(92, 66, 42), fronds=PALMG, dates=(170, 70, 30), lean=0.0):
    """A date palm: ringed trunk, wide fronds, and hanging clusters of dates."""
    tx = x + lean * h
    for k in range(int(h / 26)):                    # ringed trunk, widest at the base
        f = k / (h / 26); yy = base - f * h; xx = x + (tx - x) * f; w = (26 - 10 * f) * max(1, h / 700)
        p.ell(xx, yy, w, 14 * max(1, h / 1000), lc(trunk, (40, 26, 16), (k % 2) * .3))
    for ang in (-170, -145, -120, -95, -70, -45, -20, 5, 30, 200, 225):
        a = math.radians(ang); pts = []
        for k in range(10):
            r = k * h * .06; pts.append((tx + r * math.cos(a), base - h + r * math.sin(a) + (k ** 2) * 2.2))
        p.line(pts, fronds, 12 * max(1, h / 900))
        for k in range(2, 10, 2):                   # leaflets
            px, py = pts[k]; p.line([(px, py), (px + 14 * math.cos(a + 1.2), py + 22)], lc(fronds, (120, 170, 90), .3), 4)
    for dx in (-70, -20, 40, 85):                   # date clusters under the crown
        for j in range(14):
            p.ell(tx + dx + (j % 4) * 9 - 14, base - h + 40 + (j // 4) * 16, 9, 12, lc(dates, (230, 140, 60), (j % 3) * .2))

# ---------------------------------------------------------------- hook and end: the town at night, the cradle in lantern light
def town_night_sky(p):
    p.sky([(-.1, (8, 8, 26)), (.35, INDIGO), (.55, (60, 44, 90)), (.62, (110, 70, 90)), (1.1, (14, 10, 18))])
    stars(p, 220, 301, 1000); moon(p, 820, 300, 50, crescent=True, col=(255, 246, 226))

def town_night(p):
    city(p, 1180, (34, 28, 48), 302, lights=AMBER)
    p.grad_poly([(-200, 1180), (1300, 1180), (1300, 2300), (-200, 2300)], (40, 30, 40), (10, 8, 12), 1180, 1900)

def cradle_near(p):
    p.glow(540, 1260, 520, AMBER, .55)
    lantern(p, 190, 1020, 1.0, AMBER); lantern(p, 890, 1060, .9, AMBER)
    cradle(p, 540, 1420, 1.0)

def lantern_fx(img, tt, info, pts=((190, 1040), (890, 1078), (540, 1250))):
    """Lantern glow flickers softly; the light on the cradle breathes."""
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (x, y) in enumerate(pts):
        k = .8 + .12 * math.sin(tt * 7 + i * 2) + .08 * math.sin(tt * 13 + i)
        r = (60 if i < 2 else 110) * k
        d.ellipse((x / 4 - r / 4 * 2, y / 4 - r / 4 * 2, x / 4 + r / 4 * 2, y / 4 + r / 4 * 2), fill=AMBER + (int(70 * k),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))

HOOK = dict(layers=[(town_night_sky, 0, 2), (town_night, .4, 2), (cradle_near, .9)], cam='in', bloom=.8)

# ---------------------------------------------------------------- a place toward the east: a hanging screen at dawn
def east_sky(p):
    p.sky([(-.1, (40, 60, 110)), (.3, (120, 130, 180)), (.46, (240, 180, 170)), (.55, (255, 220, 180)), (1.1, (70, 80, 90))])
    p.glow(560, 1060, 560, (255, 226, 190), .8, 1.6); sun(p, 560, 1090, 58, (255, 246, 230))
    clouds(p, 311, 420, 900, col=(255, 214, 200), n=6, a=110)

def east_hills(p):
    mountains(p, 1150, 170, (90, 110, 140), 312, rim=(255, 220, 200))
    r = wave_ridge(-200, 1300, 1200, 40, 313, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (150, 120, 110), (40, 34, 40), 1180, 1900)

def screen_posts(p):
    for x in (150, 930): p.rect(x - 12, 760, x + 12, 1640, (70, 50, 40)); p.ell(x, 756, 22, 22, (90, 66, 50))
    p.line([(150, 790), (930, 790)], (70, 50, 40), 10)

def screen_fx(img, tt, info, x0=150, x1=930, top=790, bot=1560):
    """A light cloth screen hangs between two posts and moves gently in the dawn air; the sun glows through it."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = 24; pts_top = [(x0 + (x1 - x0) * i / n, top) for i in range(n + 1)]
    pts_bot = [(x0 + (x1 - x0) * i / n + 18 * math.sin(tt * 1.3 + i * .5), bot + 20 * math.sin(tt * 1.1 + i * .7)) for i in range(n + 1)]
    d.polygon(pts_top + pts_bot[::-1], fill=(250, 240, 228, 150))
    for i in range(0, n + 1, 3):
        d.line([pts_top[i], pts_bot[i]], fill=(220, 200, 190, 110), width=4)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))

EAST = [(east_sky, 0, 1), (east_hills, .5), (screen_posts, .8)]

# ---------------------------------------------------------------- "It is easy for Me": a deep starry sky with soft rays over the desert
def sign_sky(p):
    p.sky([(-.1, (4, 6, 24)), (.5, (20, 26, 70)), (.7, (50, 50, 100)), (1.1, (16, 12, 30))])
    stars(p, 360, 321, 1300); p.glow(540, 300, 600, (180, 190, 255), .35, 1.6)
    rays(p, 540, -120, (220, 226, 255), n=11, spread=60, a=.16, seed=322)

def sign_dunes(p): dunes(p, 1450, 70, (60, 52, 80), (14, 12, 22), 323)

# ---------------------------------------------------------------- a remote place at noon: one palm, hot and empty
def noon_sky(p):
    p.sky([(-.1, (120, 150, 190)), (.35, (200, 200, 200)), (.55, (246, 226, 190)), (1.1, (190, 150, 100))])
    p.glow(860, 380, 520, (255, 250, 230), .8, 1.6); sun(p, 860, 380, 66, (255, 252, 240))

def remote_dunes(p):
    dunes(p, 1150, 60, (220, 180, 120), (170, 120, 70), 331)
    dunes(p, 1380, 90, (200, 150, 90), (120, 80, 44), 332)

def lone_palm(p): date_palm(p, 560, 1560, 720, lean=-.05)

def stream_fx(img, tt, info, start=None, grow=2.2):
    """A stream appears beneath the palm and runs toward the viewer, its surface glinting."""
    t0 = info['lines'][1][0] if start is None else info['start'] + start
    q = ease((tt - t0 + .3) / grow)
    if q <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    left, right = [], []
    for k in range(31):
        f = k / 30
        if f > q: break
        y = 1560 + f * 420; cx = 560 + 120 * math.sin(f * 3.2) + 60 * f; w = 30 + 170 * f
        left.append((cx - w, y)); right.append((cx + w, y))
    if len(left) > 1:
        d.polygon(left + right[::-1], fill=WATER + (230,))
        rnd = random.Random(333)
        for i in range(40):
            f = rnd.uniform(0, q); y = 1560 + f * 420; cx = 560 + 120 * math.sin(f * 3.2) + 60 * f; w = (30 + 170 * f) * .8
            xx = cx + rnd.uniform(-w, w) + 20 * math.sin(tt * 2 + i); a = int(200 * (.5 + .5 * math.sin(tt * 3 + i)))
            d.line([(xx - 14, y), (xx + 14, y)], fill=(255, 255, 255, a), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))

# ---------------------------------------------------------------- ripe, fresh dates fall from the palm
def palm_sky(p):
    p.sky([(-.1, (90, 140, 190)), (.4, (170, 206, 220)), (.6, (250, 230, 190)), (1.1, (150, 120, 80))])
    p.glow(300, 600, 500, (255, 246, 220), .6, 1.6)

def palm_close(p):
    date_palm(p, 620, 2100, 1700, lean=-.04)
    r = wave_ridge(-200, 1300, 1700, 30, 341, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (200, 160, 100), (110, 80, 50), 1680, 1900)

def dates_fx(img, tt, info, start=.6):
    """Ripe dates drop one by one from the clusters and land softly in the sand."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(342)
    for i in range(22):
        t0 = info['start'] + start + i * .32 + rnd.uniform(0, .2)
        f = clamp((tt - t0) / .9)
        if f <= 0: continue
        x0 = 620 - 68 + rnd.uniform(-90, 120); y0 = 460 + rnd.uniform(0, 80); y1 = 1720 + rnd.uniform(0, 160)
        y = y0 + (y1 - y0) * f * f; x = x0 + rnd.uniform(-20, 20) * f
        col = lc((150, 60, 24), (220, 120, 50), rnd.random())
        d.ellipse((x - 13, y - 18, x + 13, y + 18), fill=col + (255,)); d.ellipse((x - 5, y - 12, x + 2, y - 4), fill=(255, 200, 140, 160))
    img.alpha_composite(lay)

# ---------------------------------------------------------------- her people: a town by day
def day_sky(p):
    p.sky([(-.1, (110, 160, 210)), (.45, (190, 214, 230)), (.6, (246, 226, 196)), (1.1, (160, 120, 90))])
    clouds(p, 351, 360, 760, col=(255, 255, 255), n=6, a=150)

def town_day(p):
    city(p, 1260, (190, 130, 90), 352, lights=None)
    p.grad_poly([(-200, 1260), (1300, 1260), (1300, 2300), (-200, 2300)], (200, 160, 110), (100, 70, 44), 1260, 1900)
    p.poly([(470, 1260), (610, 1260), (1000, 2300), (80, 2300)], (220, 186, 136))      # the path into town

# ---------------------------------------------------------------- the cradle in warm light (the answer)
def room(p):
    p.sky([(-.1, (60, 34, 24)), (.5, (120, 70, 40)), (1.1, (30, 18, 12))])
    arch = [(240, 1500), (240, 820)] + [(540 - 300 * math.cos(a), 820 - 360 * math.sin(a)) for a in np.linspace(0, math.pi, 40)] + [(840, 820), (840, 1500)]
    p.poly(arch, (250, 210, 160)); p.glow(540, 760, 420, (255, 236, 200), .7, 1.6)
    p.grad_poly([(-200, 1500), (1300, 1500), (1300, 2300), (-200, 2300)], (110, 70, 44), (30, 18, 12), 1500, 1900)

def cradle_room(p):
    p.glow(540, 1380, 460, AMBER, .5); cradle(p, 540, 1640, 1.15)

def answer_fx(img, tt, info, x=540, y=1320):
    """When the answer is spoken, warm light swells around the cradle."""
    q = ease((tt - info['lines'][1][0]) / 1.5)
    if q <= 0: return
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, a in ((5.0, 30), (3.0, 55), (1.8, 90)):
        r = 60 * k * (.6 + .4 * q) / 4 * (1 + .03 * math.sin(tt * 2))
        d.ellipse((x / 4 - r, y / 4 - r * .7, x / 4 + r, y / 4 + r * .7), fill=(255, 226, 170, int(a * q)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- lesson: the palm and the stream at sunset
def sunset_sky(p):
    p.sky([(-.1, (50, 30, 80)), (.3, (140, 70, 110)), (.47, (250, 140, 100)), (.55, (255, 200, 140)), (1.1, (60, 40, 50))])
    p.glow(300, 1080, 520, (255, 200, 150), .8, 1.6); sun(p, 300, 1100, 70, (255, 236, 200))

def sunset_land(p):
    dunes(p, 1160, 50, (120, 70, 70), (50, 30, 34), 361)
    date_palm(p, 700, 1600, 700, trunk=(50, 30, 30), fronds=(40, 26, 34), dates=(70, 30, 30), lean=-.04)
    pts = [(700 + 100 * math.sin(f * 3) - 80 * f + w * s, 1600 + f * 380) for s in (-1, 1) for f, w in [(k / 20, 30 + 160 * k / 20) for k in range(21)]]
    p.poly(pts[:21] + pts[21:][::-1], (255, 190, 140)); p.glow(640, 1800, 260, (255, 200, 150), .4)

# ---- colour grade + film grain (as Reels 25-29)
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
    # 0 bold-claim hook: plain headline = the spoken first line, word for word, visible from frame 1
    dict(**HOOK, fx=[(lantern_fx, {}), 'twinkle'],
         title=dict(text='A baby in the cradle spoke', arabic=TITLE_AR, hold=99, plain=True), no_caption=(0,),
         lines=['A baby in the cradle spoke.', 'His words are in the Quran.']),
    # 1 a place toward the east, a screen
    dict(layers=EAST, fx=[(screen_fx, {}), 'dust'], cam='in', bloom=.8,
         lines=['An angel brought Maryam news of a pure boy.']),
    # 2
    dict(layers=EAST, fx=[(screen_fx, {})], cam='hold', bloom=.7,
         verse=dict(key='19:20', ar=(1, 8), en='How can I have a boy while no man has touched me', line=1, ar_size=74, y=560),
         lines=['She said:', 'How can I have a boy, while no man has touched me?']),
    # 3 the low point
    dict(layers=[(noon_sky, 0, 1), (remote_dunes, .5), (lone_palm, .8)], fx=['sand'], cam='in', bloom=.6, pause=.5,
         lines=['The pains of childbirth drove her to a palm tree.',
                'She said: Oh, I wish I had died before this, and was in oblivion, forgotten.']),
    # 4 the turn: a stream appears
    dict(layers=[(noon_sky, 0, 1), (remote_dunes, .5), (lone_palm, .8)], fx=[(stream_fx, {}), 'dust'], cam='hold', bloom=.8,
         verse=dict(key='19:24', ar=(3, 10), en='Do not grieve; your Lord has provided beneath you a stream', line=1, ar_size=74, y=520),
         lines=['Then a call came from below her:', 'Do not grieve; your Lord has provided beneath you a stream.']),
    # 5
    dict(layers=[(palm_sky, 0, 1), (palm_close, .7)], fx=[(dates_fx, {})], cam='hold', bloom=.6,
         lines=['She was told to shake the palm for ripe, fresh dates.']),
    # 6
    dict(layers=[(day_sky, 0, 1), (town_day, .6)], fx=['dust'], cam='in', bloom=.55, pause=.5,
         lines=['She brought him to her people. They blamed her.', 'So she pointed to him.']),
    # 7 the answer
    dict(layers=[(room, .3), (cradle_room, .8)], fx=[(answer_fx, {}), 'dust'], cam='hold', bloom=.85,
         verse=dict(key='19:30', ar=(1, 8), en='Indeed, I am the servant of Allah. He has given me the Scripture and made me a prophet', line=1, ar_size=74, y=560),
         lines=['They said: How can we speak to one who is in the cradle a child?',
                'Isa, peace be upon him, said: Indeed, I am the servant of Allah. He has given me the Scripture and made me a prophet.']),
    # 8 lesson
    dict(layers=[(sunset_sky, 0, 1), (sunset_land, .7)], fx=['dust'], cam='in', bloom=.8,
         lesson=dict(text='Do not grieve. Allah provides in your hardest hour.', after=0, y=600, size=72), no_caption=(0,),
         lines=['Do not grieve. Allah provides in your hardest hour.']),
    # 9 end, back on the hook's cradle
    dict(**HOOK, fx=[(lantern_fx, {}), 'twinkle'],
         end=dict(after=0, line1='Share this with someone', line2='in their hardest hour'), no_caption=(0,),
         lines=['Share this with someone in their hardest hour. And follow for a new story from the Quran every day.']),
]

PRON = {'Maryam': 'mˈɑːɹjæm', 'Isa': 'ˈiːsɑː', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """A baby in the cradle spoke. His words are in the Quran. 🤍

Maryam (Mary) withdrew from her family to a place toward the east (Quran 19:16). Allah sent her His angel with news of a pure boy (19:19). She said: "How can I have a boy while no man has touched me and I have not been unchaste?" (19:20) "your Lord says, 'It is easy for Me, and We will make him a sign to the people and a mercy from Us.'" (19:21)

The pains of childbirth drove her to the trunk of a palm tree (19:23). She was called: "Do not grieve; your Lord has provided beneath you a stream." (Quran 19:24) "it will drop upon you ripe, fresh dates." (19:25)

She brought him to her people and pointed to him. They said: "How can we speak to one who is in the cradle a child?" (19:29)

"[Jesus] said, 'Indeed, I am the servant of Allah. He has given me the Scripture and made me a prophet.'" (Quran 19:30)

Do not grieve. Allah provides in your hardest hour.

📖 Sources: Quran 19:16–30 (Saheeh International)
Share this with someone in their hardest hour. Follow for a new story every day.

#QuranicStories #ProphetIsa #IslamicReminder"""

FIRST_COMMENT = """When did Allah make a way for you at your hardest moment? 🤍

"Do not grieve; your Lord has provided beneath you a stream." (Quran 19:24)

Reference: Quran, Surah Maryam 19:16–30 (Saheeh International translation)."""
