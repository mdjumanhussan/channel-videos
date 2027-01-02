"""Story 36: The man of the two gardens. Source: Quran 18:32-44 (Saheeh International), read in full.
The Quran presents this as an example (18:32: "present to them an example of two men"), and the narration says so.
No people are drawn: not the owner, not his companion, no figure or light-shaped person, no angel, nothing stands for Allah.
The "calamity from the sky" (18:40) is only the companion's warning; it is shown as gathering storm cloud while he speaks,
and the ruin itself (18:42) is shown only as the verse says: the fruit gone and the vines collapsed on their trellises.
The river and the palms are left as they were (18:42 does not say what happened to them).
Facts used, all from the verses:
- Two gardens of grapevines, bordered with palm trees, crops between them (18:32); a river gushed forth within them (18:33,
  verse card).
- He said to his companion: "I am greater than you in wealth and mightier in [numbers of] men" (18:34, verse card).
- He entered his garden while unjust to himself: "I do not think that this will perish - ever" (18:35, the hook and title
  Arabic), "And I do not think the Hour will occur" (18:36, verse card).
- His companion: why, when you entered your garden, did you not say "What Allah willed [has occurred]; there is no power
  except in Allah" (18:39, verse card); "send upon it a calamity from the sky" (18:40, verse card).
- "And his fruits were encompassed [by ruin]" ... "it had collapsed upon its trellises" (18:42, verse card); he turned his
  hands about and said "Oh, I wish I had not associated with my Lord anyone" (18:42, verse card).
- "He is best in reward and best in outcome" (18:44, verse card). 18:37-38, 18:41 and 18:43 are in the caption only.
Not used: names, places, how long the gardens stood, or any detail from tafsir reports.
Improvement tried today: an open-loop hook in the story's own words. Frame 1 is the man's boast from 18:35, quoted
exactly ("I do not think that this will perish - ever"), spoken word for word with its Arabic under it, then "A man said
this about his garden. Was he right?" The ruin is NOT shown in the first seconds (Reel 35 showed its ruin on frame 1 and
held 2 s at ~15 h); the answer is paid at the 18:42 collapse with a deep hit. The garden is alive from frame 1 (river
shimmer, glinting grapes) so frame 1 still moves."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *
from PIL import ImageChops

BADGE = 'Quranic Story  ·  36'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'The Garden He Said Would Never Perish'
HITS = [(6, 0, 0.0), (7, 1, 0.0)]                   # "encompassed by ruin"; "Oh, I wish..."

LEAF_D = (46, 96, 44); LEAF_L = (120, 170, 66); GRAPE = (96, 40, 110); GRAPE_L = (170, 90, 170)
WOOD = (92, 62, 40); RUIN = (150, 112, 72); RUIN_D = (88, 62, 40)
ROWS = (1170, 1240, 1320, 1420, 1550, 1710, 1900)

def rx(y): return 600 + 200 * math.sin((y - 1100) / 380)          # river centre
def rw(y): return 16 + (y - 1100) * .30                            # river width

def row_posts(y):
    s = .25 + (y - 1120) / 700; out = []; x = -220
    while x < 1320:
        if abs(x - rx(y)) > rw(y) / 2 + 40 * s: out.append(x)
        x += 120 + 160 * s
    return s, out

# ---------------------------------------------------------------- skies
def gold_sky(p):
    p.sky([(-.1, (40, 90, 150)), (.38, (120, 170, 200)), (.52, (250, 210, 150)), (.58, (255, 190, 120)), (1.1, (60, 50, 30))])
    p.glow(860, 1000, 380, (255, 210, 140), .8, 1.7); sun(p, 860, 1000, 60, (255, 236, 190))
    clouds(p, 361, 250, 800, col=(255, 236, 210), n=5, a=110)
    mountains(p, 1110, 90, (120, 110, 120), 362, rim=(255, 220, 170))

def dusk_sky(p):
    p.sky([(-.1, (30, 30, 70)), (.4, (110, 80, 120)), (.53, (230, 130, 100)), (.59, (250, 170, 110)), (1.1, (40, 24, 20))])
    p.glow(300, 1060, 420, (255, 150, 90), .7, 1.7)
    clouds(p, 363, 300, 820, col=(255, 170, 140), n=6, a=120)
    mountains(p, 1110, 90, (80, 60, 80), 364, rim=(255, 170, 120))

def storm_sky(p):
    p.sky([(-.1, (20, 22, 30)), (.45, (60, 62, 74)), (.58, (100, 96, 100)), (1.1, (30, 28, 26))])
    cloud_bank(p, 650, (34, 36, 46), (70, 72, 84), 365, bump=80, a=240)
    cloud_bank(p, 860, (50, 52, 62), (86, 86, 96), 366, bump=60, a=220)
    mountains(p, 1110, 90, (54, 54, 62), 367, rim=(120, 120, 130))

def dust_sky(p):
    p.sky([(-.1, (60, 56, 60)), (.45, (140, 120, 104)), (.58, (190, 160, 120)), (1.1, (50, 40, 30))])
    mountains(p, 1110, 90, (110, 96, 90), 368, rim=(210, 180, 140))

def dawn_sky(p):
    p.sky([(-.1, (40, 50, 100)), (.4, (140, 130, 170)), (.53, (250, 190, 150)), (.6, (255, 222, 180)), (1.1, (60, 46, 36))])
    rays(p, 540, 1080, (255, 230, 180), n=11, spread=80, length=1600, width=7, a=.2, angle=-90, seed=369)
    p.glow(540, 1080, 420, (255, 214, 160), .7, 1.6)
    mountains(p, 1110, 90, (110, 90, 110), 370, rim=(255, 214, 180))

# ---------------------------------------------------------------- the land
def _ground(p, top, bot, river_col, river_hi, tone):
    p.grad_poly([(-220, 1100), (1320, 1100), (1320, 2300), (-220, 2300)], lc(top, (0, 0, 0), 1 - tone), lc(bot, (0, 0, 0), 1 - tone), 1100, 1900)
    rnd = random.Random(371)
    for i in range(7):                               # crops between the gardens: far striped fields
        y0 = 1104 + i * 12
        p.rect(-220, y0, 1320, y0 + 6, lc(lc((200, 190, 90), (150, 160, 70), rnd.random()), (0, 0, 0), 1 - tone), 170)
    ys = list(range(1100, 2320, 20))
    left = [(rx(y) - rw(y) / 2, y) for y in ys]; right = [(rx(y) + rw(y) / 2, y) for y in reversed(ys)]
    p.poly(left + right, lc(river_col, (0, 0, 0), 1 - tone))
    for y in range(1120, 2300, 46):
        p.line([(rx(y) - rw(y) * .25, y), (rx(y) + rw(y) * .1, y)], lc(river_hi, (0, 0, 0), 1 - tone), 2 + (y - 1100) * .006, 150)

def _palms(p, tone, col=(30, 60, 36)):
    c = lc(col, (0, 0, 0), 1 - tone)
    for i, x in enumerate(range(-160, 1340, 150)):    # the palm border along the far edge
        palm(p, x + 30 * (i % 2), 1110, 70 + 14 * (i % 3), c, lean=.04 * ((i % 3) - 1))
    palm(p, -30, 1960, 760, c, lean=.08); palm(p, 1110, 1990, 720, c, lean=-.08)

def vineyard(p, tone=1.0):
    _ground(p, (150, 130, 70), (50, 40, 20), (80, 150, 190), (220, 240, 255), tone)
    _palms(p, tone)
    rnd = random.Random(372)
    for y in ROWS:
        s, xs = row_posts(y); hp = 190 * s
        for x in xs:
            p.line([(x, y), (x, y - hp)], lc(WOOD, (0, 0, 0), 1 - tone), max(2, 9 * s))
            p.ell(x, y + 3, 30 * s, 6 * s, (0, 0, 0), 80)
        for a, b in zip(xs, xs[1:]):
            if b - a > 400 * s: continue              # the river gap
            p.line([(a, y - hp), (b, y - hp)], lc(WOOD, (0, 0, 0), 1 - tone), max(1, 3 * s))
            for k in range(9):
                cx = lerp(a, b, (k + .5) / 9); r = rnd.uniform(40, 58) * s
                p.ell(cx, y - hp - r * .1, r, r * .7, lc(lc(LEAF_D, LEAF_L, rnd.random()), (0, 0, 0), 1 - tone))
            for k in range(3):                        # hanging bunches of grapes
                gx = lerp(a, b, rnd.uniform(.2, .8)); gy = y - hp + 18 * s
                for j in range(9):
                    row = int((-1 + math.sqrt(1 + 8 * j)) / 2); col_ = j - row * (row + 1) // 2
                    bx = gx + (col_ - row / 2) * 14 * s; by = gy + row * 13 * s
                    p.ell(bx, by, 8 * s, 8 * s, lc(lc(GRAPE, GRAPE_L, rnd.random() * .5), (0, 0, 0), 1 - tone))

def ruined(p):
    """Fruit gone, vines collapsed upon their trellises: posts leaning or down, dead vines heaped on the wires."""
    _ground(p, (140, 116, 84), (46, 36, 24), (70, 110, 130), (170, 190, 200), .85)
    _palms(p, .8, col=(44, 52, 40))
    rnd = random.Random(373)
    for y in ROWS:
        s, xs = row_posts(y); hp = 190 * s
        for x in xs:
            lean = rnd.uniform(-.9, .9) * hp; hh = hp * rnd.uniform(.25, .6)
            p.line([(x, y), (x + lean, y - hh)], RUIN_D, max(3, 12 * s))
        for a, b in zip(xs, xs[1:]):
            if b - a > 400 * s: continue
            p.line([(a, y - hp * .25), (lerp(a, b, .5), y - 4 * s), (b, y - hp * .3)], RUIN_D, max(1, 3 * s))
            for k in range(9):
                cx = lerp(a, b, (k + .5) / 9); r = rnd.uniform(40, 56) * s
                p.ell(cx, y - r * .3, r, r * .4, lc(RUIN, RUIN_D, rnd.random()))
                for j in range(3): p.line([(cx - r * .8, y - r * .3 - j * 4 * s), (cx + r * .8, y - r * .2 - j * 5 * s)], (130, 104, 70), max(1, 2 * s), 200)

def lush(p): vineyard(p, 1.0)
def lush_dusk(p): vineyard(p, .75)
def lush_dark(p): vineyard(p, .55)

GOLD_L = [(gold_sky, 0), (lush, 1.0)]
DUSK_L = [(dusk_sky, 0), (lush_dusk, 1.0)]

# ---------------------------------------------------------------- live effects (use with cam='hold')
_cache = {}
def _layer(fn):
    if fn not in _cache:
        p = P(); fn(p); im = p.finish()
        _cache[fn] = im.transform((W, H), Image.AFFINE, cam_view({'cam': 'hold'}, 1.0, 0), Image.BILINEAR)
    return _cache[fn]

def river_fx(img, tt, info, a=1.0):
    """Light running down the river and glints on the grapes: the garden is alive from frame 1."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(16):
        f = ((tt * .09 + i / 16) % 1.0); y = 1110 + f * f * 900
        x = rx(y) + rw(y) * .22 * math.sin(i * 2.1); L = 10 + (y - 1100) * .06
        d.line([(x - L, y), (x + L, y)], fill=(255, 250, 230, int(200 * a * math.sin(math.pi * f))), width=max(2, int(2 + (y - 1100) * .006)))
    rnd = random.Random(381)
    for y in ROWS[-3:]:
        s, xs = row_posts(y)
        for x in xs[::2]:
            gx = x + 60 * s; gy = y - 190 * s + 26 * s; k = .5 + .5 * math.sin(tt * 2.4 + x * .03 + y)
            d.ellipse((gx - 5 * s, gy - 5 * s, gx + 5 * s, gy + 5 * s), fill=(255, 230, 255, int(150 * a * k)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))

def lightning_fx(img, tt, info, line=0):
    """Storm gathering while the warning is spoken: cloud darkens, two far flashes."""
    a, b = info['lines'][line][0], info['lines'][-1][1]
    for t0 in (a + .6, a + (b - a) * .7):
        k = max(0.0, 1 - abs(tt - t0) / .12)
        if k > 0:
            lay = Image.new('RGBA', (W, H), (230, 235, 255, int(70 * k))); img.alpha_composite(lay)
    u = ease((tt - a) / max(1.0, b - a))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((0, 0, W, 1100), fill=(10, 10, 16, int(80 * u)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)))

def collapse_fx(img, tt, info, line=0, dur=1.6):
    """The living vineyard sinks and fades into the collapsed one, with dust rising (no one is shown)."""
    a = info['lines'][line][0] - .15; u = ease((tt - a) / dur)
    if u < 1:
        lay = _layer(lush).copy()
        lay = lay.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -50 * u), Image.BILINEAR)
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle((0, 1080, W, H), fill=int(255 * (1 - u)))
        lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m.filter(ImageFilter.GaussianBlur(12))))
        img.alpha_composite(lay)
    k = math.sin(math.pi * clamp((tt - a) / (dur + 1.4)))
    if k > 0:
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); rnd = random.Random(382)
        for i in range(26):
            x = rnd.uniform(-50, 1130); y = rnd.uniform(1180, 1900) - 60 * (tt - a); r = rnd.uniform(60, 150)
            gd.ellipse(((x - r) / 4, (y - r * .6) / 4, (x + r) / 4, (y + r * .6) / 4), fill=(170, 140, 110, int(90 * k)))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR))

# ---- colour grade + film grain (as Reels 25-35)
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(6); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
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
    # 0 open loop in the story's own words (18:35), spoken word for word; the garden alive from frame 1
    dict(layers=GOLD_L, cam='hold', bloom=.7, fx=[(river_fx, {}), 'dust'],
         title=dict(text='“I do not think that this will perish, ever”', hold=99, plain=True, arabic='مَآ أَظُنُّ أَن تَبِيدَ هَٰذِهِۦٓ أَبَدٗا'),
         no_caption=(0,),
         lines=['I do not think that this will perish, ever.', 'A man said this about his garden. Was he right?']),
    # 1 18:32-33
    dict(layers=GOLD_L, cam='hold', bloom=.7, fx=[(river_fx, {}), 'dust'],
         verse=dict(key='18:33', line=1, en='Each of the two gardens produced its fruit and did not fall short thereof in anything', ar_size=74, y=580),
         lines=['The Quran gives an example of two men.',
                'One was given two gardens of grapevines, with palms around them and a river within.']),
    # 2 18:34
    dict(layers=GOLD_L, cam='in', bloom=.7, fx=['dust'],
         verse=dict(key='18:34', ar=(7, 13), en='I am greater than you in wealth and mightier in [numbers of] men', line=0, ar_size=84, y=600),
         lines=['He told his companion: I am greater than you in wealth.']),
    # 3 18:35-36, the light going down
    dict(layers=DUSK_L, cam='hold', bloom=.75, fx=[(river_fx, {'a': .6}), 'dust'],
         verse=dict(key='18:36', ar=(0, 4), en='And I do not think the Hour will occur', line=1, ar_size=92, y=580),
         lines=['Unjust to himself, he entered his garden and said:', 'I do not think the Hour will occur.']),
    # 4 18:39
    dict(layers=DUSK_L, cam='in', bloom=.7, fx=['dust'],
         verse=dict(key='18:39', ar=(5, 12), en='What Allah willed [has occurred]; there is no power except in Allah', line=1, ar_size=84, y=580),
         lines=['His companion asked: when you entered your garden,',
                'why did you not say: What Allah willed; there is no power except in Allah?']),
    # 5 18:40 the warning: storm gathering (only his words; nothing falls yet)
    dict(layers=[(storm_sky, 0), (lush_dark, 1.0)], cam='hold', bloom=.6, fx=[(lightning_fx, {})], pause=.5,
         verse=dict(key='18:40', ar=(7, 12), en='send upon it a calamity from the sky', line=0, ar_size=84, y=580),
         lines=['He warned: It may be that my Lord will send upon it a calamity from the sky.']),
    # 6 18:42 the answer: the vineyard collapses onto its trellises (hit)
    dict(layers=[(dust_sky, 0), (ruined, 1.0)], cam='hold', bloom=.5, fx=[(collapse_fx, {})],
         verse=dict(key='18:42', ar=(0, 2), en='And his fruits were encompassed [by ruin]', line=0, ar_size=100, y=580),
         lines=['And his fruits were encompassed by ruin.', 'It collapsed upon its trellises.']),
    # 7 18:42 regret (hit)
    dict(layers=[(dust_sky, 0), (ruined, 1.0)], cam='in', bloom=.5, fx=['dust'],
         verse=dict(key='18:42', ar=(13, 19), en='Oh, I wish I had not associated with my Lord anyone', line=1, ar_size=80, y=580),
         lines=['He turned his hands about in dismay, and said:', 'Oh, I wish I had not associated with my Lord anyone.']),
    # 8 18:44
    dict(layers=[(dawn_sky, 0), (ruined, 1.0)], cam='hold', bloom=.85, fx=['dust'],
         verse=dict(key='18:44', ar=(4, 9), en='He is best in reward and best in outcome', line=0, ar_size=80, y=600),
         lines=['Allah is best in reward and best in outcome.']),
    # 9 lesson, back in the living garden
    dict(layers=GOLD_L, cam='hold', bloom=.6, fx=[(river_fx, {}), 'petals'],
         lesson=dict(text='See a blessing? Say: What Allah willed.', after=0, y=600, size=76), no_caption=(0,),
         lines=['See a blessing? Say: What Allah willed.']),
    # 10 end, the hook's garden again (loop to frame 1)
    dict(layers=GOLD_L, cam='hold', bloom=.7, fx=[(river_fx, {}), 'dust'],
         end=dict(after=0, line1='Share this with someone', line2='who counts their blessings'), no_caption=(0,),
         lines=['Share this with someone who counts their blessings. And follow for a new story from the Quran every day.']),
]

PRON = {'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """"I do not think that this will perish - ever." A man said this about his garden. 🍇

The Quran gives an example of two men. One had two gardens of grapevines, bordered with palm trees, with crops between them and a river gushing within (Quran 18:32–33).

He told his companion: "I am greater than you in wealth and mightier in [numbers of] men." (18:34) He said: "And I do not think the Hour will occur." (18:36)

His companion asked why he did not say: "What Allah willed [has occurred]; there is no power except in Allah." (Quran 18:39)

Then: "And his fruits were encompassed [by ruin], so he began to turn his hands about [in dismay] over what he had spent on it, while it had collapsed upon its trellises." (Quran 18:42)

See a blessing? Say: What Allah willed (Ma sha Allah).

📖 Sources: Quran 18:32–44 (Saheeh International)
Share this with someone who counts their blessings. Follow for a new story every day.

#QuranicStories #SurahAlKahf #IslamicReminder"""

FIRST_COMMENT = """What blessing in your life will you say "Ma sha Allah" for today? 🤍

"There the authority is [completely] for Allah, the Truth. He is best in reward and best in outcome." (Quran 18:44)

Reference: Quran, Surah Al-Kahf 18:32–44 (Saheeh International translation)."""
