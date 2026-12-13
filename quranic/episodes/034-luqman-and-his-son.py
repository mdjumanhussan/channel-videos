"""Story 34: Luqman's advice to his son. Source: Quran 31:12-19 (Saheeh International), read in full.
No people are drawn: no Luqman, no son, no mother, no figure or light-shaped person, no angel, and nothing stands for
Allah. Shown instead: a rock in a night desert that splits open on a glowing mustard seed; an old tree on a hill at
sunrise; a night sky where one star brightens; a small house with one lit window under the moon; the seed lifting out of
the rock into the stars; the seed sprouting; a mosque at dawn; a quiet path drawing itself slowly across a field.
Facts used, all from the verses:
- Allah gave Luqman wisdom and said "Be grateful to Allah" (31:12, verse card). Luqman is not called a prophet here:
  the Quran does not say he was one, so no salutation is used. His son is not named (the Quran gives no name).
- Luqman said to his son, instructing him: "O my son, do not associate [anything] with Allah" (31:13, verse card).
- 31:14 is Allah's own command, not Luqman's words, and the narration says so: "Allah enjoined care for parents",
  "weakness upon weakness", "Be grateful to Me and to your parents" (verse card). 31:15 left out for length.
- "O my son, indeed if wrong should be the weight of a mustard seed and should be within a rock or [anywhere] in the
  heavens or in the earth, Allah will bring it forth" (31:16, verse card); "Indeed, Allah is Subtle and Acquainted" (31:16).
- Establish prayer, enjoin what is right, forbid what is wrong, be patient over what befalls you (31:17).
- Do not walk through the earth exultantly; be moderate in your pace and lower your voice (31:18-19). The donkey
  comparison and "turn your cheek" are in the caption only, quoted exactly.
Not used: anything about who Luqman was, where or when he lived, his son's name, or any saying of his from outside the
Quran.
Improvement tried today: one tiny object as the whole hook. The plain frame-1 headline is the spoken hook word for word
("A wrong as small as a mustard seed"), and the proof moves from frame 1: a rock is already splitting open and a
glowing mustard seed is revealed inside it by ~1.4 s (deep hit). The same rock and seed return at the verse peak
(31:16), where the seed lifts out of the rock into the stars as "Allah will bring it forth" is spoken. Reason: Reel 32
(hand-posted 12 Dec, specific-number hook, proof at ~3 s) held 3 s; Reel 33 moved the proof to frame 1 but has not gone
out yet; the page's best Reel (special 43, 15 s hold) states its claim in one plain line. A single small, concrete
object a child can picture (OnePath / The Sunnah Guy: a hook simple enough for a child) is the next test of the
bold-claim-with-proof-on-frame-1 formula."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *
from PIL import ImageChops

BADGE = 'Quranic Story  ·  34'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 2.0
TITLE = 'A Wrong as Small as a Mustard Seed'
TITLE_AR = ' '.join(quran()['verses']['31:16']['ar'].split()[4:8])   # "the weight of a mustard seed"
HITS = [(0, 0, 1.4), (4, 1, 0.0)]                 # seed revealed in the hook; 31:16

NIGHT = (14, 18, 44); VIOLET = (52, 40, 90); SAND_D = (40, 30, 34); ROCK = (92, 84, 96); ROCK_D = (40, 34, 46)
SEED = (255, 214, 110); LEAF = (110, 200, 120)
RX, RY = 540, 1240                                 # where the seed sits inside the rock

# ---------------------------------------------------------------- night desert with a rock
def night_sky(p):
    p.sky([(-.1, (6, 8, 24)), (.4, NIGHT), (.58, VIOLET), (.66, (120, 80, 110)), (1.1, (20, 14, 20))])
    stars(p, 160, 341, y1=1050)
    p.glow(540, 1150, 380, (150, 120, 200), .5, 1.8)

def night_ground(p):
    dunes(p, 1180, 50, (90, 66, 76), SAND_D, 342)
    mountains(p, 1150, 120, (50, 40, 66), 343, rim=(170, 150, 210))

ROCK_PTS = [(-250, 0), (-235, -110), (-170, -200), (-60, -240), (70, -235), (180, -190), (245, -90), (255, 0)]

def rock_fx(img, tt, info, t0=0.0, open_=(0.0, 1.3), done=False, lift=None, big=1.4):
    """A boulder splits into two halves and reveals a glowing mustard seed. Window `open_` is seconds after t0.
    lift=(line, secs): the seed rises out of the rock into the sky while that narration line is spoken."""
    s = tt - (info['start'] + t0)
    o = 1.0 if done else ease((s - open_[0]) / (open_[1] - open_[0]))
    gap = 70 * o * big
    sc = big; base = RY + 70 * big
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # seed position (may lift)
    sx, sy = RX, RY - 40 * big
    if lift is not None:
        a, b = info['lines'][lift[0]]
        u = ease((tt - a) / max(1.0, (b - a)))
        sy = lerp(sy, 960, u)
    # glow behind the halves
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    pulse = .85 + .15 * math.sin(tt * 4)
    gr = (60 + 160 * o) * big * pulse
    gd.ellipse(((sx - gr) / 4, (sy - gr) / 4, (sx + gr) / 4, (sy + gr) / 4), fill=SEED + (int(200 * o),))
    gd.rectangle(((RX - gap) / 4, (base - 260 * big) / 4, (RX + gap) / 4, base / 4), fill=(255, 190, 90, int(160 * o)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))
    # the two halves, split along a jagged vertical crack
    crack = [(0, -245), (18, -190), (-12, -130), (14, -70), (-8, -20), (6, 0)]
    left = [(x, y) for x, y in ROCK_PTS if x <= 0] + [(cx, cy) for cx, cy in crack[::-1]][::-1]
    lp = [(-250, 0), (-235, -110), (-170, -200), (-60, -240)] + crack + []
    lp = [(-250, 0), (-235, -110), (-170, -200), (-60, -240), (0, -245)] + crack[1:] + [(6, 0)]
    rp = [(0, -245), (70, -235), (180, -190), (245, -90), (255, 0), (6, 0)] + crack[::-1][1:-1]
    for pts, dx, tint in ((lp, -gap, 0.0), (rp, gap, .08)):
        P2 = [(RX + dx + x * sc, base + y * sc) for x, y in pts]
        d.polygon(P2, fill=lc(ROCK, ROCK_D, .25 + tint) + (255,))
        # inner faces lit by the seed
        if o > 0:
            inner = [(RX + dx + x * sc, base + y * sc) for x, y in crack]
            d.line(inner, fill=lc(ROCK, SEED, .7 * o) + (255,), width=int(10 * sc))
    # top rim light and texture
    for pts, dx in ((lp, -gap), (rp, gap)):
        top = [(RX + dx + x * sc, base + y * sc) for x, y in pts[:5]] if dx < 0 else [(RX + dx + x * sc, base + y * sc) for x, y in pts[:5]]
        d.line(top, fill=(170, 160, 210, 140), width=int(5 * sc))
    rnd = random.Random(344)
    for i in range(14):
        x = rnd.uniform(-200, 200); y = rnd.uniform(-180, -30); dx = -gap if x < 0 else gap
        d.ellipse((RX + dx + x * sc - 14 * sc, base + y * sc - 5 * sc, RX + dx + x * sc + 14 * sc, base + y * sc + 5 * sc), fill=ROCK_D + (110,))
    d.ellipse((RX - 300 * sc, base - 18 * sc, RX + 300 * sc, base + 22 * sc), fill=(10, 8, 12, 120))
    img.alpha_composite(lay)
    # the seed itself
    if o > .15:
        k = clamp((o - .15) / .4)
        sd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s2 = ImageDraw.Draw(sd)
        r = 18 * big
        s2.ellipse((sx - r * 1.2, sy - r, sx + r * 1.2, sy + r), fill=(200, 150, 50, int(255 * k)))
        s2.ellipse((sx - r * .9, sy - r * .8, sx + r * .6, sy + r * .3), fill=SEED + (int(255 * k),))
        s2.ellipse((sx - r * .5, sy - r * .6, sx - r * .1, sy - r * .25), fill=(255, 250, 220, int(230 * k)))
        img.alpha_composite(sd.filter(ImageFilter.GaussianBlur(.8)))

def sparkle_fx(img, tt, info, n=30, y0=900, y1=1300):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(345)
    for i in range(n):
        ph = (tt * rnd.uniform(.12, .25) + rnd.random()) % 1
        x = RX + rnd.uniform(-90, 90) + 30 * math.sin(tt + i); y = lerp(y1, y0, ph); r = rnd.uniform(2, 4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 230, 160, int(200 * math.sin(math.pi * ph))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1))); img.alpha_composite(lay)

def trail_fx(img, tt, info, line=1):
    """A soft golden trail from the rock up into the stars while the seed lifts."""
    a, b = info['lines'][line]; u = ease((tt - a) / max(1.0, b - a))
    if u <= 0: return
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    ytop = lerp(RY - 56, 960, u)
    gd.rectangle(((RX - 18) / 4, ytop / 4, (RX + 18) / 4, (RY - 40) / 4), fill=SEED + (110,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))

ROCK_LAYERS = [(night_sky, 0), (night_ground, .6)]
HOOK = dict(layers=ROCK_LAYERS, cam='hold', bloom=.8)

# ---------------------------------------------------------------- an old tree on a hill at sunrise
def sunrise_sky(p):
    p.sky([(-.1, (60, 80, 150)), (.38, (190, 150, 170)), (.5, (255, 190, 140)), (.58, (255, 226, 170)), (1.1, (90, 70, 50))])
    p.glow(820, 1060, 480, (255, 210, 150), .9, 1.5); sun(p, 820, 1080, 70, (255, 240, 200))
    clouds(p, 351, 300, 820, col=(255, 220, 200), n=6, a=110)

def hill_tree(p):
    mountains(p, 1150, 150, (150, 110, 120), 352, rim=(255, 210, 170))
    p.grad_poly([(-200, 1500), (100, 1300), (400, 1220), (700, 1250), (1300, 1420), (1300, 2300), (-200, 2300)],
                (120, 120, 70), (30, 34, 20), 1220, 1900)
    tree(p, 420, 1235, 470, (70, 50, 40), (90, 130, 70), 353, glow=(255, 220, 150))

def leaves_fx(img, tt, info):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(354)
    for i in range(16):
        ph = (tt * rnd.uniform(.05, .09) + rnd.random()) % 1
        x = 300 + rnd.uniform(-150, 300) + 260 * ph + 30 * math.sin(tt * 1.5 + i); y = 820 + 900 * ph
        a = math.sin(math.pi * ph); r = 9
        ang = tt * 2 + i
        d.ellipse((x - r, y - r * .5 * (1 + .6 * math.sin(ang)), x + r, y + r * .5 * (1 + .6 * math.sin(ang))),
                  fill=(150, 190, 90, int(220 * a)))
    img.alpha_composite(lay)

# ---------------------------------------------------------------- one star brightens
def deep_sky(p):
    p.sky([(-.1, (4, 6, 18)), (.5, (16, 20, 50)), (.7, (40, 34, 70)), (1.1, (10, 8, 16))])
    stars(p, 220, 361, y1=1300, col=(200, 200, 220))

def low_hills(p):
    mountains(p, 1380, 110, (24, 22, 40), 362, rim=(110, 110, 170))
    p.grad_poly([(-200, 1450), (1300, 1450), (1300, 2300), (-200, 2300)], (20, 18, 30), (6, 4, 10), 1450, 1900)

def one_star_fx(img, tt, info):
    u = ease((tt - info['start'] - .2) / 2.5)
    x, y = 540, 1020
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for r, a in ((260, 50), (120, 110), (40, 255)):
        rr = r * (.4 + .6 * u)
        gd.ellipse(((x - rr) / 4, (y - rr) / 4, (x + rr) / 4, (y + rr) / 4), fill=(255, 240, 200, int(a * u)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    L = 90 * u * (1 + .08 * math.sin(tt * 3))
    for ang in (0, 90):
        dx, dy = math.cos(math.radians(ang)) * L, math.sin(math.radians(ang)) * L
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=(255, 250, 230, int(230 * u)), width=4)
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(255, 255, 245, int(255 * u)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))

# ---------------------------------------------------------------- a home with one lit window
def home_sky(p):
    p.sky([(-.1, (10, 16, 40)), (.5, (34, 44, 90)), (.66, (70, 70, 120)), (1.1, (20, 16, 26))])
    stars(p, 90, 371, y1=900); moon(p, 790, 420, 70)
    p.glow(790, 420, 260, (220, 220, 255), .5, 1.8)

def home(p):
    mountains(p, 1260, 120, (36, 36, 70), 372, rim=(150, 150, 210))
    p.grad_poly([(-200, 1330), (1300, 1330), (1300, 2300), (-200, 2300)], (40, 40, 50), (10, 10, 14), 1330, 1900)
    # a small house of clay with a flat roof and a door
    p.poly([(330, 1340), (330, 1010), (750, 1010), (750, 1340)], (120, 92, 76))
    p.poly([(310, 1010), (770, 1010), (770, 975), (310, 975)], (96, 72, 60))
    p.rect(500, 1180, 580, 1340, (60, 42, 34))
    p.ell(540, 1342, 300, 18, (14, 12, 16), 150)
    palm(p, 860, 1340, 380, (40, 46, 40), lean=.12)

def window_fx(img, tt, info):
    f = .85 + .1 * math.sin(tt * 7) + .05 * math.sin(tt * 13)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for (x0, y0, x1, y1) in ((380, 1070, 460, 1150), (620, 1070, 700, 1150)):
        gd.ellipse(((x0 - 90) / 4, (y0 - 80) / 4, (x1 + 90) / 4, (y1 + 80) / 4), fill=(255, 180, 90, int(120 * f)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for (x0, y0, x1, y1) in ((380, 1070, 460, 1150), (620, 1070, 700, 1150)):
        d.rectangle((x0, y0, x1, y1), fill=(255, int(200 * f), 110, 255))
        d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(80, 56, 40, 255), width=5)
    img.alpha_composite(lay)

# ---------------------------------------------------------------- the seed sprouts
def sprout_fx(img, tt, info):
    u = ease((tt - info['start'] - .1) / 2.6)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    bx, by = 540, 1330
    h = 380 * u
    pts = [(bx + 18 * math.sin(k / 10 * 2.2) * u, by - h * k / 10) for k in range(11)]
    d.line(pts, fill=(90, 170, 90, 255), width=10, joint='curve')
    tip = pts[-1]
    for side in (-1, 1):
        lw = 120 * clamp((u - .45) / .55)
        if lw > 2:
            d.polygon([tip, (tip[0] + side * lw, tip[1] - lw * .45), (tip[0] + side * lw * 1.15, tip[1] - lw * .15),
                       (tip[0] + side * lw * .3, tip[1] + 6)], fill=LEAF + (255,))
    d.ellipse((bx - 16, by - 8, bx + 16, by + 10), fill=(200, 150, 50, 255))
    d.ellipse((bx - 140, by - 8, bx + 140, by + 30), fill=(30, 22, 26, 160))
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse(((bx - 200) / 4, (by - 160 - h) / 4, (bx + 200) / 4, (by + 60) / 4), fill=(255, 220, 140, 70))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))
    img.alpha_composite(lay)

def soft_ground(p):
    dunes(p, 1300, 30, (80, 64, 70), (24, 18, 22), 381)

# ---------------------------------------------------------------- mosque at dawn
def dawn_sky(p):
    p.sky([(-.1, (30, 40, 90)), (.42, (120, 110, 160)), (.55, (240, 170, 140)), (.62, (255, 214, 160)), (1.1, (60, 40, 40))])
    p.glow(540, 1080, 460, (255, 200, 150), .8, 1.6)
    moon(p, 240, 380, 46)

def dawn_mosque(p):
    mountains(p, 1180, 120, (90, 70, 100), 391, rim=(255, 200, 170))
    p.grad_poly([(-200, 1330), (1300, 1330), (1300, 2300), (-200, 2300)], (70, 56, 60), (16, 12, 16), 1330, 1900)
    mosque(p, 540, 1335, 1.25, (46, 36, 52), windows=(255, 200, 120))

# ---------------------------------------------------------------- a quiet path, drawn slowly
def field_sky(p):
    p.sky([(-.1, (70, 110, 180)), (.42, (170, 190, 220)), (.56, (250, 214, 170)), (.62, (255, 230, 190)), (1.1, (80, 90, 50))])
    clouds(p, 401, 300, 760, col=(255, 240, 220), n=5, a=110)

def field(p):
    mountains(p, 1160, 130, (120, 120, 140), 402, rim=(255, 230, 200))
    p.grad_poly([(-200, 1230), (1300, 1230), (1300, 2300), (-200, 2300)], (140, 150, 80), (40, 50, 24), 1230, 1900)
    rnd = random.Random(403)
    for i in range(70):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(1250, 1900); h = 12 + (y - 1230) * .05
        p.line([(x, y), (x + rnd.uniform(-4, 4), y - h)], (90, 120, 50), 3, 200)

def path_fx(img, tt, info):
    u = ease((tt - info['start'] - .2) / 6.0)          # slow on purpose: "be moderate in your pace"
    pts = [(540 + 220 * math.sin(k * .45) * (1 - k / 16), 1900 - k * (660 / 16)) for k in range(17)]
    n = max(2, int(2 + u * 15))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n - 1):
        w = int(110 * (1 - i / 17) + 6)
        d.line([pts[i], pts[i + 1]], fill=(226, 204, 160, 235), width=w, joint='curve')
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))

# ---- colour grade + film grain (as Reels 25-33)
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
    # 0 bold claim; proof on frame 1: the rock is already splitting, the seed shows by ~1.4 s (deep hit)
    dict(**HOOK, fx=[(rock_fx, {'open_': (0.0, 1.3)}), (sparkle_fx, {})],
         title=dict(text='A wrong as small as a mustard seed', hold=99, plain=True), no_caption=(0,),
         lines=['A wrong as small as a mustard seed, hidden inside a rock.', 'A father warned his son about it.']),
    # 1 31:12
    dict(layers=[(sunrise_sky, 0), (hill_tree, .8)], fx=[(leaves_fx, {})], cam='hold', bloom=.7,
         verse=dict(key='31:12', ar=(4, 7), en='Be grateful to Allah', line=1, ar_size=84, y=470),
         lines=['Allah gave Luqman wisdom.', 'And said: Be grateful to Allah.']),
    # 2 31:13
    dict(layers=[(deep_sky, 0), (low_hills, .7)], fx=[(one_star_fx, {}), 'twinkle'], cam='hold', bloom=.8,
         verse=dict(key='31:13', ar=(6, 10), en='O my son, do not associate [anything] with Allah', line=1, ar_size=80, y=560),
         lines=['He taught his son:', 'O my son, do not associate anything with Allah.']),
    # 3 31:14 (Allah's own words)
    dict(layers=[(home_sky, 0), (home, .8)], fx=[(window_fx, {})], cam='hold', bloom=.7, pause=.5,
         verse=dict(key='31:14', ar=(11, 15), en='Be grateful to Me and to your parents', line=2, ar_size=80, y=560),
         lines=['And Allah enjoined care for parents.', 'His mother carried him, weakness upon weakness.',
                'Be grateful to Me and to your parents.']),
    # 4 peak (31:16): the seed lifts out of the rock into the heavens
    dict(**HOOK, fx=[(rock_fx, {'done': True, 'lift': (1, 0)}), (trail_fx, {'line': 1}), (sparkle_fx, {})],
         verse=dict(key='31:16', ar=(0, 20), line=1, ar_size=56, y=600,
                    en='O my son, indeed if wrong should be the weight of a mustard seed and should be within a rock or [anywhere] in the heavens or in the earth, Allah will bring it forth'),
         lines=['Then he said:', 'O my son, indeed if wrong should be the weight of a mustard seed and should be within a rock, '
                                 'or anywhere in the heavens or in the earth, Allah will bring it forth.']),
    # 5
    dict(layers=[(deep_sky, 0), (soft_ground, .7)], fx=[(sprout_fx, {}), 'twinkle'], cam='hold', bloom=.75,
         lines=['Indeed, Allah is Subtle and Acquainted.']),
    # 6 31:17
    dict(layers=[(dawn_sky, 0), (dawn_mosque, .8)], fx=['dust'], cam='in', bloom=.7,
         lines=['He told him: establish prayer, enjoin what is right, forbid what is wrong.', 'Be patient over what befalls you.']),
    # 7 31:18-19
    dict(layers=[(field_sky, 0), (field, .8)], fx=[(path_fx, {}), 'petals'], cam='hold', bloom=.6,
         lines=['Do not walk through the earth exultantly.', 'Be moderate in your pace, and lower your voice.']),
    # 8 lesson, back on the rock and the seed
    dict(**HOOK, fx=[(rock_fx, {'done': True}), (sparkle_fx, {})],
         lesson=dict(text='Allah sees even a mustard seed. Live like it.', after=0, y=600, size=74), no_caption=(0,),
         lines=['Allah sees even a mustard seed. Live like it.']),
    # 9 end, back on the hook's rock (loop)
    dict(**HOOK, fx=[(rock_fx, {'done': True}), (sparkle_fx, {})],
         end=dict(after=0, line1='Share this with a parent', line2='raising a good child'), no_caption=(0,),
         lines=['Share this with a parent raising a good child. And follow for a new story from the Quran every day.']),
]

PRON = {'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː', 'Luqman': 'lʊkmˈɑːn'}

CAPTION = """A wrong as small as a mustard seed, hidden inside a rock. Allah will bring it out. 🌱

Allah gave Luqman wisdom and said: "Be grateful to Allah." (Quran 31:12) Then Luqman taught his son.

"O my son, do not associate [anything] with Allah. Indeed, association [with him] is great injustice." (31:13)

"O my son, indeed if wrong should be the weight of a mustard seed and should be within a rock or [anywhere] in the heavens or in the earth, Allah will bring it forth. Indeed, Allah is Subtle and Acquainted." (Quran 31:16)

Pray, enjoin what is right, forbid what is wrong, be patient (31:17). Walk humbly and lower your voice (31:18–19).

Allah sees even a mustard seed. Live like it.

📖 Sources: Quran 31:12–19 (Saheeh International)
Share this with a parent raising a good child. Follow for a new story every day.

#QuranicStories #Luqman #IslamicReminder"""

FIRST_COMMENT = """Which of Luqman's advice do you want your children to remember most? 🤍

"O my son, establish prayer, enjoin what is right, forbid what is wrong, and be patient over what befalls you. Indeed, [all] that is of the matters [requiring] determination." (Quran 31:17)

Reference: Quran, Surah Luqman 31:12–19 (Saheeh International translation)."""
