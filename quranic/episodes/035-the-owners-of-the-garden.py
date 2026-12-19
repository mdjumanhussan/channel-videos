"""Story 35: The owners of the garden. Source: Quran 68:17-33 (Saheeh International), read in full.
No people are drawn: no owners, no poor people, no figure or light-shaped person, no angel, and nothing stands for Allah.
The "affliction" (68:19) is not shown as any being: only a dark sweep passing over the trees at night.
Shown instead: a fruit garden that is stripped to bare stumps in one sweep; the same garden at night under the moon;
a walled path at dawn where footprints appear; the stripped field at dawn; light rays breaking through cloud over the
field; a sunrise; the garden green again only in the lesson and end scenes (the loop back to frame 1), never presented
as the "better one" of 68:32 (the Quran does not say whether they were given one).
Facts used, all from the verses:
- They swore to cut its fruit in the early morning, without making exception (68:17-18, verse card 68:17).
- An affliction from your Lord came upon the garden while they were asleep (68:19, verse card); it became as though
  reaped (68:20, verse card).
- At morning they called one another: go early to your crop (68:21-22); they set out lowering their voices (68:23):
  "There will surely not enter it today upon you [any] poor person" (68:24, verse card).
- When they saw it: "Indeed, we are lost. Rather, we have been deprived" (68:26-27, verse card 68:27).
- The most moderate of them: "Did I not say to you, 'Why do you not exalt [Allah]?'" (68:28); "Exalted is our Lord!
  Indeed, we were wrongdoers" (68:29, verse card). 68:30-31 (blaming each other) in the caption only.
- "Perhaps our Lord will substitute for us [one] better than it. Indeed, we are toward our Lord desirous" (68:32, card).
- 68:33 quoted in the first comment.
Not used: the garden's location, how many brothers, their father, or any detail from tafsir reports. "Without making
exception" is quoted as is, with no explanation added.
Improvement tried today: peak on the turn back, not on the ruin. After the ruin is revealed, light breaks through the
cloud as they say "Exalted is our Lord" (deep hit) and the last story beat is their hope (68:32) under a rising sun,
then the loop returns to the green garden. Reason: Reel 34 (Luqman, hand-posted 18 Dec, hopeful moral, one small
object) held 6 s, the best regular Reel since November; the page's breakouts are one moment with a hopeful payoff,
while destruction-of-a-people stories stayed near 250 views. Kept: bold claim as the plain frame-1 headline, spoken
word for word, with its proof moving from frame 1 (the garden is stripped by a sweep that ends ~2 s)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  35'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'They Planned to Keep the Poor Out'
HITS = [(0, 1, 0.0), (6, 1, 0.0)]                   # "nothing left to pick"; "Exalted is our Lord!"

FRUIT = (255, 150, 60); FRUIT2 = (240, 80, 60); LEAF_D = (34, 80, 46); LEAF_L = (80, 150, 70)
TREES = [(x, y, h) for y, h, xs in ((1170, 170, (60, 200, 340, 480, 620, 760, 900, 1040)),
                                    (1260, 240, (-20, 170, 360, 550, 740, 930, 1120)),
                                    (1400, 330, (80, 330, 580, 830, 1080)))
         for x in xs]

# ---------------------------------------------------------------- the garden, lush and reaped
def garden_ground(p, top, bot, stubble=None):
    p.grad_poly([(-200, 1160), (1300, 1160), (1300, 2300), (-200, 2300)], top, bot, 1160, 1900)
    if stubble:
        rnd = random.Random(351)
        for i in range(160):
            x = rnd.uniform(-100, 1180); y = rnd.uniform(1170, 1900); h = 4 + (y - 1160) * .02
            p.line([(x, y), (x + rnd.uniform(-3, 3), y - h)], stubble, 2 + (y - 1160) * .004, 220)

def lush_trees(p, tone=1.0, fruit=True):
    rnd = random.Random(352)
    for x, y, h in TREES:
        tr = lc((70, 46, 32), (0, 0, 0), 1 - tone)
        p.poly([(x - h * .05, y), (x - h * .025, y - h * .5), (x + h * .025, y - h * .5), (x + h * .05, y)], tr)
        p.ell(x, y + 4, h * .32, h * .05, (0, 0, 0), 90)
        for k in range(9):
            ax, ay = x + rnd.uniform(-h * .3, h * .3), y - h * rnd.uniform(.55, .95); r = rnd.uniform(.16, .24) * h
            p.ell(ax, ay, r, r * .85, lc(lc(LEAF_D, LEAF_L, rnd.random()), (0, 0, 0), 1 - tone))
        if fruit:
            for k in range(10):
                fx_, fy = x + rnd.uniform(-h * .32, h * .32), y - h * rnd.uniform(.5, .95); r = h * .035
                p.ell(fx_, fy, r, r, lc(rnd.choice([FRUIT, FRUIT2]), (0, 0, 0), (1 - tone) * .8))

def reaped_trees(p, col=(36, 28, 26)):
    """Cut stumps where the trees stood: nothing left to pick."""
    rnd = random.Random(353)
    for x, y, h in TREES:
        s = h * rnd.uniform(.12, .2)
        p.poly([(x - h * .055, y), (x - h * .04, y - s), (x + h * .04, y - s * .85), (x + h * .055, y)], col)
        p.ell(x, y - s * .92, h * .04, h * .012, lc(col, (120, 100, 80), .5))
        p.ell(x, y + 4, h * .2, h * .035, (0, 0, 0), 90)

def low_wall(p, col):
    p.poly([(-200, 1170), (1300, 1170), (1300, 1150), (-200, 1150)], col)

# night palette (hook, vow, affliction, end)
def night_sky(p):
    p.sky([(-.1, (8, 10, 30)), (.42, (22, 30, 70)), (.58, (60, 56, 110)), (.64, (110, 90, 120)), (1.1, (14, 12, 18))])
    stars(p, 140, 361, y1=1000); moon(p, 840, 900, 52)
    p.glow(840, 900, 260, (220, 220, 255), .5, 1.8)
    mountains(p, 1150, 110, (34, 34, 66), 362, rim=(140, 140, 200))

def night_reaped(p):
    garden_ground(p, (44, 36, 40), (10, 8, 10), stubble=(70, 60, 58)); reaped_trees(p, (30, 24, 26))

def night_lush(p):
    garden_ground(p, (36, 60, 44), (8, 14, 10)); lush_trees(p, tone=.75)

# morning palette (reaped field at dawn, rays, sunrise)
def dawn_sky(p, sun_y=None):
    p.sky([(-.1, (50, 60, 110)), (.4, (150, 130, 170)), (.53, (240, 170, 140)), (.6, (255, 214, 170)), (1.1, (70, 50, 44))])
    p.glow(540, 1120, 460, (255, 200, 150), .7, 1.6)
    mountains(p, 1150, 120, (110, 86, 110), 371, rim=(255, 210, 180))

def grey_sky(p):
    p.sky([(-.1, (40, 42, 54)), (.45, (96, 92, 104)), (.6, (150, 130, 126)), (1.1, (40, 34, 34))])
    cloud_bank(p, 760, (70, 70, 84), (110, 104, 112), 372, bump=70, a=230)
    mountains(p, 1150, 120, (70, 64, 76), 373, rim=(170, 150, 150))

def dawn_reaped(p):
    garden_ground(p, (92, 70, 58), (24, 16, 14), stubble=(140, 112, 86)); reaped_trees(p, (54, 40, 34))

def day_sky(p):
    p.sky([(-.1, (70, 120, 200)), (.42, (160, 200, 235)), (.56, (240, 225, 190)), (.62, (255, 236, 200)), (1.1, (70, 90, 50))])
    clouds(p, 381, 300, 760, col=(255, 245, 230), n=5, a=110)
    mountains(p, 1150, 120, (120, 140, 150), 382, rim=(255, 240, 210))

def day_lush(p):
    garden_ground(p, (90, 140, 70), (24, 50, 22)); lush_trees(p, tone=1.0)

# ---------------------------------------------------------------- live effects
_cache = {}
def _layer(fn):
    """A painted layer as it appears on screen with cam='hold' (layers are painted bigger than the screen)."""
    if fn not in _cache:
        p = P(); fn(p); im = p.finish()
        _cache[fn] = im.transform((W, H), Image.AFFINE, cam_view({'cam': 'hold'}, 1.0, 0), Image.BILINEAR)
    return _cache[fn]

def sweep_fx(img, tt, info, lush=night_lush, t0=0.0, dur=1.8, line=None, done=False, back=False):
    """The lush garden is stripped by a dark sweep moving left to right (window t0..t0+dur after scene start, or over
    narration `line`). back=True: no sweep, just the lush layer (used for the loop end)."""
    if line is not None:
        a, b = info['lines'][line]; u = ease((tt - a) / max(.8, b - a))
    else:
        u = 1.0 if done else ease((tt - info['start'] - t0) / dur)
    if back: u = 0.0
    if u >= 1: return
    edge = lerp(-200, W + 200, u)
    m = Image.new('L', (W // 8, H // 8), 0); md = ImageDraw.Draw(m)
    md.rectangle((clamp(edge, 0, W) / 8, 0, W / 8, H / 8), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    lay = _layer(lush).copy()
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    img.alpha_composite(lay)
    if 0 < u < 1:                                    # a dark band riding the edge
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.rectangle(((edge - 90) / 4, 1000 / 4, (edge + 40) / 4, 1920 / 4), fill=(6, 4, 8, 170))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR))

def mist_fx(img, tt, info, line=1):
    """Dark mist drifting in over the sleeping garden while 68:19 is spoken."""
    a, b = info['lines'][line]; u = ease((tt - a + 1.2) / max(1.0, b - a + 1.2))
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); rnd = random.Random(391)
    for i in range(12):
        x = lerp(-500, 1300, u) - i * 90 + 40 * math.sin(tt * .7 + i); y = rnd.uniform(1050, 1500)
        gd.ellipse(((x - 260) / 4, (y - 70) / 4, (x + 260) / 4, (y + 70) / 4), fill=(8, 6, 12, int(110 * math.sin(math.pi * clamp(u)))))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))

def fruit_glow_fx(img, tt, info):
    """Ripe fruit catches the moonlight: gentle twinkle on the front row."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(392)
    for x, y, h in TREES[-5:]:
        for k in range(5):
            fx_, fy = x + rnd.uniform(-h * .3, h * .3), y - h * rnd.uniform(.55, .9)
            a = .5 + .5 * math.sin(tt * 2.2 + k * 1.7 + x)
            d.ellipse((fx_ - 6, fy - 6, fx_ + 6, fy + 6), fill=(255, 230, 170, int(170 * a)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)))

PATH = [(540 + 160 * math.sin(k * .35) * (1 - k / 14), 1900 - k * (600 / 14)) for k in range(15)]

def walled_path(p):
    p.grad_poly([(-200, 1250), (1300, 1250), (1300, 2300), (-200, 2300)], (110, 84, 66), (30, 20, 18), 1250, 1900)
    # garden wall across the back with a closed wooden gate; the garden is hidden behind it
    p.poly([(-200, 1280), (-200, 1080), (1300, 1080), (1300, 1280)], (150, 108, 84))
    p.poly([(-200, 1080), (1300, 1080), (1300, 1062), (-200, 1062)], (150, 116, 92))
    p.rect(470, 1130, 610, 1280, (70, 46, 32)); p.line([(540, 1130), (540, 1280)], (40, 26, 18), 5)
    rnd = random.Random(393)
    for i in range(26):                              # tree tops showing over the wall
        x = -120 + i * 52 + rnd.uniform(-15, 15); r = rnd.uniform(55, 85)
        p.ell(x, 1060 - r * .35, r, r * .75, lc((46, 70, 50), (90, 120, 80), rnd.random() * .5))
    p.line(PATH, (170, 140, 110), 70, 200)

def steps_fx(img, tt, info, line=1):
    """Footprints appear one by one along the path toward the gate (no walkers are shown)."""
    a, b = info['lines'][0][0], info['lines'][-1][1]; u = clamp((tt - a) / max(1.0, b - a))
    n = int(u * 13)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        x, y = PATH[i]; s = 1 - i / 18; off = 22 * s * (1 if i % 2 else -1)
        d.ellipse((x + off - 11 * s, y - 20 * s, x + off + 11 * s, y + 20 * s), fill=(60, 40, 30, 190))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))

def rays_fx(img, tt, info, line=1):
    """Light breaks through the grey cloud and reaches the stripped field as they glorify their Lord."""
    a, b = info['lines'][line]; u = ease((tt - a + .2) / 2.2)
    if u <= 0: return
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    ox, oy = 620, 800
    for i, ang in enumerate(range(62, 122, 7)):
        r = math.radians(ang); L = 1500 * u
        x1, y1 = ox + math.cos(r) * L, oy + math.sin(r) * L; wdt = 30 + 10 * math.sin(i)
        dx, dy = -math.sin(r) * wdt, math.cos(r) * wdt
        gd.polygon([(ox / 4, oy / 4), ((x1 - dx) / 4, (y1 - dy) / 4), ((x1 + dx) / 4, (y1 + dy) / 4)],
                   fill=(255, 226, 170, int((110 + 30 * math.sin(tt * 1.3 + i)) * u)))
    gd.ellipse(((ox - 140) / 4, (oy - 60) / 4, (ox + 140) / 4, (oy + 60) / 4), fill=(255, 240, 200, int(200 * u)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((0, 1160, W, H), fill=(255, 200, 140, int(45 * u)))
    img.alpha_composite(lay)

def sunrise_fx(img, tt, info):
    u = ease((tt - info['start']) / max(2.0, info['end'] - info['start']))
    y = lerp(1230, 1020, u)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for r, a in ((420, 50), (220, 90), (110, 160)):
        gd.ellipse(((540 - r) / 4, (y - r) / 4, (540 + r) / 4, (y + r) / 4), fill=(255, 214, 150, a))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((540 - 80, y - 80, 540 + 80, y + 80), fill=(255, 246, 214, 255))
    lay2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay2.paste(lay.crop((0, 0, W, 1155)), (0, 0))
    img.alpha_composite(lay2)
    # redraw the ground band in front of the sun so it rises from behind the hills
    img.alpha_composite(_layer(dawn_reaped))

from PIL import ImageChops

# ---- colour grade + film grain (as Reels 25-34)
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

NIGHT = [(night_sky, 0), (night_reaped, 1.0)]
DAWN = [(grey_sky, 0), (dawn_reaped, 1.0)]

# ---------------------------------------------------------------- scenes
SCENES = [
    # 0 bold claim; proof from frame 1: the ripe garden is stripped by a dark sweep, done by ~1.8 s (hit on line 2)
    dict(layers=NIGHT, cam='hold', bloom=.75, fx=[(sweep_fx, {'t0': 0.0, 'dur': 1.8}), 'twinkle'],
         title=dict(text='They planned to keep the poor out', hold=99, plain=True), no_caption=(0,),
         lines=['They planned to keep the poor out.', 'By morning, there was nothing left to pick.']),
    # 1 68:17-18
    dict(layers=NIGHT, cam='hold', bloom=.8, fx=[(sweep_fx, {'back': True}), (fruit_glow_fx, {}), 'twinkle'],
         verse=dict(key='68:17', ar=(6, 10), en='they swore to cut its fruit in the [early] morning', line=0, ar_size=84, y=560),
         lines=['The owners of a garden swore to cut its fruit in the early morning,', 'without making exception.']),
    # 2 68:19
    dict(layers=NIGHT, cam='hold', bloom=.8, fx=[(sweep_fx, {'back': True}), (mist_fx, {'line': 1}), 'twinkle'],
         verse=dict(key='68:19', line=1, ar_size=74, y=600),
         lines=['Then, while they were asleep,', 'there came upon the garden an affliction from your Lord.']),
    # 3 68:20: the sweep, slower, over the line
    dict(layers=NIGHT, cam='hold', bloom=.75, fx=[(sweep_fx, {'line': 0}), 'twinkle'],
         verse=dict(key='68:20', line=0, ar_size=92, y=560),
         lines=['And it became as though reaped.']),
    # 4 68:21-24: footprints toward the closed gate
    dict(layers=[(dawn_sky, 0), (walled_path, 1.0)], cam='hold', bloom=.7, fx=[(steps_fx, {}), 'dust'], pause=.5,
         verse=dict(key='68:24', line=2, en='There will surely not enter it today upon you [any] poor person', ar_size=80, y=600),
         lines=['At morning they called one another: go early to your crop.', 'They set out, lowering their voices:',
                'There will surely not enter it today upon you any poor person.']),
    # 5 68:26-27: what they saw
    dict(layers=DAWN, cam='in', bloom=.5, fx=['dust'],
         verse=dict(key='68:27', line=1, ar_size=96, y=560),
         lines=['But when they saw it, they said: Indeed, we are lost.', 'Rather, we have been deprived.']),
    # 6 68:28-29: the turn back; light breaks through (hit)
    dict(layers=DAWN, cam='hold', bloom=.8, fx=[(rays_fx, {'line': 1}), 'dust'],
         verse=dict(key='68:29', line=1, en='Exalted is our Lord! Indeed, we were wrongdoers', ar_size=80, y=560),
         lines=['The most moderate of them said: Did I not say to you, why do you not exalt Allah?',
                'They said: Exalted is our Lord! Indeed, we were wrongdoers.']),
    # 7 68:32: hope, under a rising sun
    dict(layers=[(dawn_sky, 0), (dawn_reaped, 1.0)], cam='hold', bloom=.85, fx=[(sunrise_fx, {}), 'dust'],
         verse=dict(key='68:32', line=0, ar_size=62, y=580), no_caption=(1,),
         lines=['Perhaps our Lord will substitute for us one better than it.', 'Indeed, we are toward our Lord desirous.']),
    # 8 lesson
    dict(layers=[(day_sky, 0), (day_lush, 1.0)], cam='hold', bloom=.6, fx=['petals'],
         lesson=dict(text='Never shut the poor out of what Allah gave you.', after=0, y=600, size=74), no_caption=(0,),
         lines=['Never shut the poor out of what Allah gave you.']),
    # 9 end, back on the hook's garden, green again (loop to frame 1)
    dict(layers=NIGHT, cam='hold', bloom=.8, fx=[(sweep_fx, {'back': True}), (fruit_glow_fx, {}), 'twinkle'],
         end=dict(after=0, line1='Share this with someone', line2='who loves to give'), no_caption=(0,),
         lines=['Share this with someone who loves to give. And follow for a new story from the Quran every day.']),
]

PRON = {'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """They planned to keep the poor out. By morning, there was nothing left to pick. 🌳

The owners of a garden swore to cut its fruit in the early morning, without making exception (Quran 68:17–18).

"So there came upon the garden an affliction from your Lord while they were asleep. And it became as though reaped." (Quran 68:19–20)

At dawn they set out, lowering their voices: "There will surely not enter it today upon you [any] poor person." (68:24)

When they saw it: "Indeed, we are lost. Rather, we have been deprived." (68:26–27) They blamed each other, then turned to their Lord: "Exalted is our Lord! Indeed, we were wrongdoers." (68:29) "Perhaps our Lord will substitute for us [one] better than it. Indeed, we are toward our Lord desirous." (Quran 68:32)

Never shut the poor out of what Allah gave you.

📖 Sources: Quran 68:17–33 (Saheeh International)
Share this with someone who loves to give. Follow for a new story every day.

#QuranicStories #OwnersOfTheGarden #IslamicReminder"""

FIRST_COMMENT = """When did giving something away bring you more than you gave? 🤍

"Such is the punishment [of this world]. And the punishment of the Hereafter is greater, if they only knew." (Quran 68:33)

Reference: Quran, Surah Al-Qalam 68:17–33 (Saheeh International translation)."""
