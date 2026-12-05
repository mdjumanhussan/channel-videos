"""Story 43 (cinematic special, built on Juman's request 5 Dec 2026, for him to post by hand): the man who killed ninety-nine.
Source: Sahih al-Bukhari 3470 (narrated by Abu Sa'id al-Khudri; Book 60, Hadith 137), confirmed on sunnah.com 5 Dec 2026.
Only details from Bukhari 3470 are used. Details found only in other narrations (Sahih Muslim 2766: the scholar, "a land where
people worship Allah", "an evil land", the hundredth victim counted as such) are left out.
Facts used (Bukhari 3470, English as on sunnah.com):
- "Amongst the men of Bani Israel there was a man who had murdered ninety-nine persons."
- He asked a monk if his repentance could be accepted; the monk replied in the negative, and the man killed him.
- He kept on asking till a man advised him to go to such and such village.
- Death overtook him on the way; while dying, he turned his chest towards that village.
- The angels of mercy and the angels of punishment quarrelled amongst themselves regarding him.
- Allah ordered the village he was going to to come closer to him, and the village he had come from to go far away.
- He ordered the angels to measure the distances between his body and the two villages.
- "So he was found to be one span closer to the village (he was going to). So he was forgiven."
No people are drawn: no killer, no monk, no adviser, no angels, no body, no figure or light-shaped person, nothing stands for
Allah. Shown instead: a dark road under stars, a hermit's stone cell whose lamp goes out, a forked road with a signpost,
a trail of footprints that stops, a sky split between gold light and storm cloud, two villages that move, a measuring line.
The footprints are marks in the dust only. The body is never shown; the last footprints simply turn toward the village.
Cinematic upgrades for this special: depth-of-field blur on far layers, live motion in every scene (lamp dying, trail
appearing, clouds clashing, villages moving, measuring ticks), grade + grain, bold-claim plain headline on frame 1."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  Hadith'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'He Killed 99 People. Allah Forgave Him.'
HITS = [(3, 0, 0.0), (8, 2, 0.0)]      # "So he killed him too." and "So he was forgiven."

GOLDL = (255, 214, 130); EMBER = (255, 150, 70); DUSK = (40, 30, 60); STONE = (80, 70, 80); MOSS = (60, 80, 60)

# ---------------------------------------------------------------- hadith quote card (episode-local; the engine's card is Quran-only)
def hadith_card(img, tt, info, text, line=0, y=600, ref='Sahih al-Bukhari 3470'):
    p = ease((tt - info['lines'][line][0] + .2) / .6)
    if p <= 0: return
    d0 = ImageDraw.Draw(img); fe = F(48, 'Lora-Italic-Bold'); fr = F(30, 'SemiBold')
    el = wrap(d0, '“' + text + '”', fe, 860); hh = len(el) * 64 + 70; y0 = y - hh / 2
    panel = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((60, y0 - 60, W - 60, y0 + hh + 30), 40, fill=(12, 8, 6, int(160 * p)), outline=GOLD + (int(170 * p),), width=3)
    stroke_text(pd, (W / 2, y0 - 22), "THE PROPHET'S WORDS", F(30, 'SemiBold'), GOLD + (int(230 * p),), 3)
    for i, ln in enumerate(el): stroke_text(pd, (W / 2, y0 + 30 + i * 64), ln, fe, CREAM + (int(255 * p),), 3)
    stroke_text(pd, (W / 2, y0 + 30 + len(el) * 64 + 20), ref.upper(), fr, (255, 210, 120, int(230 * p)), 3)
    img.alpha_composite(panel)

# ---------------------------------------------------------------- helpers
def village(d, cx, base, s, col, lit=None, a=255):
    """A small village drawn live (so it can move): flat-roofed houses, one dome, lit windows."""
    rnd = random.Random(int(cx) % 7 + 11)
    for i in range(7):
        w = (60 + rnd.uniform(0, 50)) * s; h = (50 + rnd.uniform(0, 90)) * s; x = cx + (i - 3.5) * 58 * s + rnd.uniform(-8, 8) * s
        d.rectangle((x, base - h, x + w, base), fill=col + (a,))
        if lit and rnd.random() < .8:
            wx = x + w * .35; wy = base - h * .6; d.rectangle((wx, wy, wx + 9 * s, wy + 14 * s), fill=lit + (a,))
    d.ellipse((cx - 40 * s, base - 170 * s, cx + 40 * s, base - 90 * s), fill=col + (a,)); d.rectangle((cx - 40 * s, base - 130 * s, cx + 40 * s, base), fill=col + (a,))

def hermit_cell(p, cx, base, s=1.0):
    """A small stone cell with a round tower and one window, on a hill."""
    p.rect(cx - 150 * s, base - 200 * s, cx + 90 * s, base, STONE)
    p.rect(cx + 60 * s, base - 330 * s, cx + 170 * s, base, lc(STONE, (0, 0, 0), .15))
    p.poly([(cx + 50 * s, base - 330 * s), (cx + 115 * s, base - 420 * s), (cx + 180 * s, base - 330 * s)], lc(STONE, (0, 0, 0), .3))
    p.poly([(cx - 170 * s, base - 200 * s), (cx - 30 * s, base - 270 * s), (cx + 110 * s, base - 200 * s)], lc(STONE, (0, 0, 0), .25))
    for k in range(5): p.line([(cx - 150 * s, base - 40 * s * k), (cx + 90 * s, base - 40 * s * k)], lc(STONE, (0, 0, 0), .2), 3)
    p.rect(cx - 70 * s, base - 120 * s, cx - 20 * s, base, (30, 24, 30))                  # door

def window_lamp_fx(img, tt, info, x=655, y=1000, die=None):
    """The cell's window glows; if die=(line index), the lamp gutters and goes out on that line."""
    k = .85 + .1 * math.sin(tt * 9) + .05 * math.sin(tt * 17)
    if die is not None:
        t0 = info['lines'][die][0]; q = clamp((tt - t0) / .7); k *= (1 - q) * (1 + .6 * math.sin(tt * 40) * (1 - q))
    d = ImageDraw.Draw(img)
    d.rectangle((x - 20, y - 34, x + 20, y + 34), fill=lc((20, 16, 20), GOLDL, clamp(k)) + (255,))
    if k > .02:
        lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); r = 40 * k
        ld.ellipse((x / 4 - r, y / 4 - r, x / 4 + r, y / 4 + r), fill=GOLDL + (int(90 * k),))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- hook / end: a dark road under stars, a far village glowing
def night_sky(p):
    p.sky([(-.1, (4, 4, 14)), (.4, (14, 16, 44)), (.58, (50, 36, 70)), (.64, (110, 70, 70)), (1.1, (8, 6, 10))])
    stars(p, 300, 431, 1150); p.glow(540, 1150, 420, (255, 170, 110), .5, 1.6)

def far_village(p):
    mountains(p, 1180, 150, (30, 26, 44), 432, rim=(150, 100, 100))
    p.grad_poly([(-200, 1180), (1300, 1180), (1300, 2300), (-200, 2300)], (40, 30, 34), (8, 6, 8), 1180, 1900)

def road(p):
    p.poly([(520, 1185), (560, 1185), (1050, 2300), (30, 2300)], (90, 70, 60))
    p.grad_poly([(520, 1185), (560, 1185), (1050, 2300), (30, 2300)], (110, 84, 70), (40, 30, 26), 1185, 1900, a=200)
    rnd = random.Random(433)
    for _ in range(70):
        y = rnd.uniform(1200, 2200); f = (y - 1185) / 1115; x = 540 + rnd.uniform(-1, 1) * (20 + 500 * f)
        p.ell(x, y, 3 + 8 * f, 2 + 4 * f, (60, 46, 40))

def far_lights_fx(img, tt, info):
    d = ImageDraw.Draw(img); village(d, 540, 1185, .45, (26, 20, 30), lit=GOLDL)

HOOK = dict(layers=[(night_sky, 0, 2), (far_village, .3, 3), (road, .9)], fx=[(far_lights_fx, {}), 'twinkle'], cam='in', bloom=.85)

# ---------------------------------------------------------------- the monk's cell at dusk
def dusk_sky(p):
    p.sky([(-.1, (20, 20, 50)), (.35, (70, 50, 90)), (.52, (190, 100, 90)), (.6, (240, 150, 100)), (1.1, (30, 20, 26))])
    p.glow(300, 1100, 500, (255, 160, 110), .7, 1.6)
    clouds(p, 441, 380, 900, col=(200, 120, 120), n=7, a=120)

def cell_hill(p):
    r = wave_ridge(-200, 1300, 1150, 90, 442, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (50, 40, 50), (10, 8, 12), 1100, 1900)
    hermit_cell(p, 540, 1160, 1.0)

# ---------------------------------------------------------------- the forked road and the signpost
def morning_sky(p):
    p.sky([(-.1, (60, 90, 150)), (.4, (150, 170, 200)), (.58, (250, 210, 170)), (1.1, (120, 90, 70))])
    p.glow(820, 1000, 520, (255, 230, 190), .7, 1.6); sun(p, 820, 1040, 56, (255, 246, 226))

def fork(p):
    mountains(p, 1100, 140, (110, 110, 140), 451, rim=(255, 220, 190))
    p.grad_poly([(-200, 1100), (1300, 1100), (1300, 2300), (-200, 2300)], (170, 140, 100), (70, 54, 40), 1100, 1900)
    p.poly([(500, 2300), (620, 2300), (560, 1500)], (200, 170, 130))
    p.poly([(530, 1520), (590, 1520), (180, 1110), (160, 1110)], (200, 170, 130))     # to the old village (left, behind)
    p.poly([(530, 1520), (590, 1520), (930, 1110), (960, 1110)], (215, 186, 140))     # to the new village (right)
    p.rect(552, 1300, 568, 1560, (80, 56, 40))                                         # signpost
    p.poly([(568, 1320), (760, 1320), (800, 1350), (760, 1380), (568, 1380)], (120, 84, 56))
    p.poly([(552, 1400), (380, 1400), (340, 1430), (380, 1460), (552, 1460)], (100, 70, 48))

def fork_villages_fx(img, tt, info):
    d = ImageDraw.Draw(img)
    village(d, 170, 1110, .35, (90, 80, 90)); village(d, 950, 1110, .4, (150, 120, 100), lit=GOLDL)

def sign_glow_fx(img, tt, info):
    q = ease((tt - info['lines'][1][0]) / 1.0)
    if q <= 0: return
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([(568 / 4, 1320 / 4), (760 / 4, 1320 / 4), (800 / 4, 1350 / 4), (760 / 4, 1380 / 4), (568 / 4, 1380 / 4)], fill=GOLDL + (int(160 * q),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- the journey: footprints appear, then stop and turn
def journey_sky(p):
    p.sky([(-.1, (30, 40, 80)), (.4, (110, 100, 140)), (.55, (230, 160, 130)), (1.1, (60, 40, 40))])
    p.glow(540, 1000, 500, (255, 200, 160), .6, 1.6)

def journey_land(p):
    dunes(p, 1050, 50, (150, 110, 100), (80, 56, 50), 461)
    p.grad_poly([(-200, 1100), (1300, 1100), (1300, 2300), (-200, 2300)], (170, 130, 100), (60, 44, 34), 1100, 1900)
    p.poly([(470, 1100), (610, 1100), (1100, 2300), (-20, 2300)], (190, 150, 115))

def journey_village_fx(img, tt, info):
    d = ImageDraw.Draw(img); village(d, 540, 1100, .5, (110, 80, 80), lit=GOLDL)

def footprints_fx(img, tt, info, stop_line=1, turn_line=2):
    """Footprints appear one by one up the road toward the village, stop on stop_line, and a gold glow points from the last
    pair toward the village on turn_line. Marks in the dust only."""
    d = ImageDraw.Draw(img); t0 = info['start'] + .2
    stop_t = info['lines'][stop_line][0] + .5
    n_max = int(clamp((min(tt, stop_t) - t0) / 1.6) * 12)
    last = (540, 1900)
    for i in range(n_max):
        f = i / 12; y = 1900 - f * 760; x = 540 + (1 if i % 2 else -1) * (46 - 26 * f); sx = 1.3 - .7 * f
        d.ellipse((x - 16 * sx, y - 30 * sx, x + 16 * sx, y + 30 * sx), fill=(52, 34, 26, 255))
        d.ellipse((x - 12 * sx, y - 48 * sx, x + 12 * sx, y - 34 * sx), fill=(52, 34, 26, 255))
        last = (540, y)
    if tt > info['lines'][turn_line][0]:
        q = ease((tt - info['lines'][turn_line][0]) / 1.2); x, y = last
        lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.polygon([(x / 4 - 16, y / 4), (x / 4 + 16, y / 4), (x / 4, (y - (y - 1110) * q) / 4)], fill=GOLDL + (int(150 * q),))
        ld.ellipse((x / 4 - 22 * q, y / 4 - 10 * q, x / 4 + 22 * q, y / 4 + 10 * q), fill=GOLDL + (int(170 * q),))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- the dispute: a sky split between gold light and storm
def split_sky(p):
    p.sky([(-.1, (10, 10, 20)), (.6, (30, 26, 40)), (1.1, (8, 6, 10))])

def split_land(p):
    dunes(p, 1350, 60, (40, 30, 34), (10, 8, 10), 471)

def clash_fx(img, tt, info):
    """Two cloud masses fill the sky: dark storm from the left, gold light from the right, pressing against each other."""
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(472)
    edge = 540 + 60 * math.sin(tt * .8)
    for i in range(26):                                  # storm side
        x = rnd.uniform(-150, edge - 40) + 20 * math.sin(tt * .7 + i); y = rnd.uniform(150, 1150); r = rnd.uniform(110, 220)
        d.ellipse(((x - r) / 4, (y - r * .7) / 4, (x + r) / 4, (y + r * .7) / 4), fill=lc((30, 32, 52), (70, 70, 96), rnd.random()) + (235,))
    for i in range(26):                                  # light side
        x = rnd.uniform(edge + 40, 1230) - 20 * math.sin(tt * .7 + i); y = rnd.uniform(150, 1150); r = rnd.uniform(110, 220)
        d.ellipse(((x - r) / 4, (y - r * .7) / 4, (x + r) / 4, (y + r * .7) / 4), fill=lc((255, 190, 110), (255, 236, 190), rnd.random()) + (225,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR))
    if (tt % 2.7) < .12:                                 # a faint flicker of lightning on the storm side
        fl = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
        fd.rectangle((0, 0, edge / 4, 1200 / 4), fill=(200, 210, 255, 50)); img.alpha_composite(fl.filter(ImageFilter.GaussianBlur(20)).resize((W, H)))

# ---------------------------------------------------------------- the villages move
def move_sky(p):
    p.sky([(-.1, (20, 24, 60)), (.4, (80, 70, 120)), (.56, (230, 170, 140)), (1.1, (40, 30, 30))])
    stars(p, 120, 481, 700)

def move_land(p):
    p.grad_poly([(-200, 1000), (1300, 1000), (1300, 2300), (-200, 2300)], (120, 90, 80), (30, 22, 20), 1000, 1900)

def villages_move_fx(img, tt, info, mark=(540, 1200)):
    """The village ahead slides closer and grows; the village behind slides away and shrinks. A small gold mark is the spot."""
    q1 = ease((tt - info['lines'][0][0]) / 3.0); q2 = ease((tt - info['lines'][1][0]) / 3.0)
    d = ImageDraw.Draw(img)
    village(d, lerp(180, -60, q2), lerp(1040, 1010, q2), lerp(.45, .22, q2), (70, 60, 70), a=int(255 - 120 * q2))
    village(d, lerp(900, 800, q1), lerp(1040, 1150, q1), lerp(.45, .85, q1), (150, 110, 90), lit=GOLDL)
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); x, y = mark
    ld.ellipse((x / 4 - 14, y / 4 - 5, x / 4 + 14, y / 4 + 5), fill=GOLDL + (200,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- the measuring: two lines, one span longer
def measure_fx(img, tt, info, mark=(540, 1200)):
    d = ImageDraw.Draw(img); x, y = mark
    village(d, -60, 1010, .22, (70, 60, 70), a=135); village(d, 800, 1150, .85, (150, 110, 90), lit=GOLDL)
    q = ease((tt - info['lines'][0][0]) / 2.0)
    # line to the village behind (left, long) and to the village ahead (right, short)
    for (tx, ty), col in (((60, 1020), (200, 200, 220)), ((700, 1160), GOLDL)):
        ex, ey = lerp(x, tx, q), lerp(y, ty, q)
        d.line([(x, y), (ex, ey)], fill=col + (230,), width=6)
        n = int(14 * q)
        for k in range(n + 1):
            f = k / 14; px, py = lerp(x, tx, f), lerp(y, ty, f)
            d.line([(px, py - 14), (px, py + 14)], fill=col + (230,), width=4)
    q3 = ease((tt - info['lines'][1][0]) / .8)
    if q3 > 0:                                                  # "one span": the gap glows
        lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse((620 / 4 - 30 * q3, 1180 / 4 - 18 * q3, 620 / 4 + 30 * q3, 1180 / 4 + 18 * q3), fill=GOLDL + (int(220 * q3),))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))
        stroke_text(d, (620, 1260), 'ONE SPAN', F(56, 'Bold'), GOLD + (int(255 * q3),), 6)
    q4 = ease((tt - info['lines'][2][0]) / 1.4)
    if q4 > 0:                                                  # forgiven: warm light floods from the village ahead
        lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        r = 400 * q4 / 4; ld.ellipse((800 / 4 - r, 1080 / 4 - r, 800 / 4 + r, 1080 / 4 + r), fill=(255, 220, 160, int(110 * q4)))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- lesson: the road at dawn toward the village
def dawn_sky(p):
    p.sky([(-.1, (60, 60, 120)), (.35, (170, 140, 170)), (.52, (255, 200, 160)), (.58, (255, 230, 190)), (1.1, (90, 70, 60))])
    p.glow(540, 1150, 560, (255, 230, 190), .9, 1.6); sun(p, 540, 1170, 70, (255, 248, 230))

def dawn_road(p):
    p.grad_poly([(-200, 1185), (1300, 1185), (1300, 2300), (-200, 2300)], (150, 110, 90), (40, 30, 26), 1185, 1900)
    p.poly([(520, 1185), (560, 1185), (1050, 2300), (30, 2300)], (210, 170, 130))

def dawn_village_fx(img, tt, info):
    d = ImageDraw.Draw(img); village(d, 540, 1190, .5, (120, 80, 70), lit=GOLDL)

# ---- colour grade + film grain (as Reels 25-30)
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(5); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    a = a + (lum - .5) * .1
    shadow = np.clip(.45 - lum, 0, .45) / .45; high = np.clip(lum - .55, 0, .45) / .45
    a = a + shadow * np.array([.0, .006, .035]) + high * np.array([.035, .012, -.012])
    g = _GRAIN[int(tt * 24) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] / 255.0
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')

H1 = 'Amongst the men of Bani Israel there was a man who had murdered ninety-nine persons.'
H2 = 'So he was found to be one span closer to the village (he was going to). So he was forgiven.'

# ---------------------------------------------------------------- scenes
SCENES = [
    # 0 bold-claim hook: plain headline = the spoken lines, visible from frame 1
    dict(**HOOK, title=dict(text='He killed 99 people. Allah forgave him.', hold=99, plain=True), no_caption=(0, 1),
         lines=['He killed ninety-nine people.', 'Allah forgave him.']),
    # 1 the source
    dict(layers=[(night_sky, 0, 2), (far_village, .3, 3), (road, .9)], fx=[(far_lights_fx, {}), (hadith_card, dict(text=H1, line=1)), 'twinkle'], cam='hold', bloom=.7, no_caption=(1,),
         lines=['The Prophet Muhammad, peace and blessings be upon him, told us:', 'A man had murdered ninety-nine persons.']),
    # 2 the monk
    dict(layers=[(dusk_sky, 0, 2), (cell_hill, .7)], fx=[(window_lamp_fx, {}), 'dust'], cam='in', bloom=.75,
         lines=['He went to a monk, and asked: could his repentance be accepted?', 'The monk said no.']),
    # 3 the lamp goes out
    dict(layers=[(dusk_sky, 0, 2), (cell_hill, .7)], fx=[(window_lamp_fx, dict(die=0))], cam='hold', bloom=.6, pause=.5,
         lines=['So he killed him too.']),
    # 4 he kept asking
    dict(layers=[(morning_sky, 0, 2), (fork, .7)], fx=[(fork_villages_fx, {}), (sign_glow_fx, {}), 'dust'], cam='in', bloom=.7,
         lines=['But he kept on asking.', 'Until a man told him to go to a certain village.']),
    # 5 the journey and death on the way
    dict(layers=[(journey_sky, 0, 2), (journey_land, .7)], fx=[(journey_village_fx, {}), (footprints_fx, {})], cam='hold', bloom=.7,
         lines=['He set out on the road.', 'But death overtook him on the way.', 'While dying, he turned his chest towards that village.']),
    # 6 the dispute
    dict(layers=[(split_sky, 0, 1), (split_land, .7)], fx=[(clash_fx, {})], cam='in', bloom=.8,
         lines=['The angels of mercy and the angels of punishment argued over him.']),
    # 7 the villages move
    dict(layers=[(move_sky, 0, 2), (move_land, .7)], fx=[(villages_move_fx, {}), 'twinkle'], cam='hold', bloom=.75,
         lines=['Allah ordered the village ahead to come closer.', 'And the village behind to go far away.']),
    # 8 measuring
    dict(layers=[(move_sky, 0, 2), (move_land, .7)], fx=[(measure_fx, {}), (hadith_card, dict(text=H2, line=2, y=560))], cam='hold', bloom=.85, pause=.4,
         lines=['Then the distances were measured.', 'He was one span closer.', 'So he was forgiven.']),
    # 9 lesson
    dict(layers=[(dawn_sky, 0, 2), (dawn_road, .8)], fx=[(dawn_village_fx, {}), 'dust'], cam='in', bloom=.85,
         lesson=dict(text='It is never too late. Keep walking back to Allah.', after=0, y=600, size=72), no_caption=(0,),
         lines=['It is never too late. Keep walking back to Allah.']),
    # 10 end, back on the hook's road
    dict(**HOOK, end=dict(after=0, line1='Share this with someone', line2='who thinks it is too late'), no_caption=(0,),
         lines=['Share this with someone who thinks it is too late. And follow for a new story every day.']),
]

PRON = {'Allah': 'ɐlˈɑː'}

CAPTION = """He killed 99 people. Allah forgave him. 🤍

The Prophet Muhammad ﷺ told us: "Amongst the men of Bani Israel there was a man who had murdered ninety-nine persons." He asked a monk if his repentance could be accepted. The monk said no, and he killed him too.

He kept on asking, until a man told him to go to a certain village. Death overtook him on the way. While dying, he turned his chest towards that village.

The angels of mercy and the angels of punishment disputed over him. Allah ordered the village ahead to come closer, and the village behind to go far away. The distances were measured:

"So he was found to be one span closer to the village (he was going to). So he was forgiven." (Sahih al-Bukhari 3470)

It is never too late. Keep walking back to Allah.

📖 Source: Sahih al-Bukhari 3470, narrated by Abu Sa'id al-Khudri (sunnah.com/bukhari:3470)
Share this with someone who thinks it is too late. Follow for a new story every day.

#IslamicStories #Hadith #IslamicReminder"""

FIRST_COMMENT = """Who do you know that needs to hear "it is never too late" today? Tag them. 🤍

Source: Sahih al-Bukhari 3470 (narrated by Abu Sa'id al-Khudri): https://sunnah.com/bukhari:3470"""
