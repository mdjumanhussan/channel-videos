"""Story 32: The People of the Cave. Source: Quran 18:9-26 (Saheeh International), read in full.
No people are drawn: no youths, no sleepers, no townspeople, no figure or light-shaped person, no angel, and nothing stands
for Allah. Shown instead: a rocky hill with a cave mouth under a sky that races from night to day (time passing), a town at
dusk, a path up to the cave, the view from inside the cave out to the stars, the sun passing beside the cave mouth, the
dog lying at the entrance with forelegs stretched (18:18 names the dog; it is drawn as a plain dark silhouette), dawn light
filling the cave, and a starry sky over the hill.
Facts used, all from the verses:
- Youths who believed in their Lord; their people took deities besides Him (18:13-15).
- They retreated to the cave and prayed: "Our Lord, grant us from Yourself mercy and prepare for us from our affair right
  guidance" (18:10, verse card).
- Allah cast a cover of sleep over their ears within the cave for a number of years (18:11).
- The sun, when it rose, inclined away from their cave on the right, and when it set passed away from them on the left (18:17).
- Their dog stretched his forelegs at the entrance (18:18).
- Allah awakened them; one asked "How long have you remained?"; they said "We have remained a day or part of a day" (18:19, verse card).
- "And they remained in their cave for three hundred years and exceeded by nine" (18:25, verse card). The hook's
  "three hundred and nine years" is this verse.
- "Allah is most knowing of how long they remained" (18:26, verse card).
- Lesson from 18:16: "retreat to the cave. Your Lord will spread out for you of His mercy".
Not used: their number (18:22 says only Allah knows it, so it is never given or drawn), names, the coin being recognised
as old, the town's ruler, the building over them (18:21) and anything else from outside the Quran. 18:21 and 18:23-24 left
out for length, not paraphrased.
Improvement tried today: a specific-number bold claim ("They slept 309 years in a cave."), shown as the plain frame-1
headline and spoken word for word, with live proof by ~3 s: the sky over the cave races through days and nights while a
year counter climbs to 309. Reason: the hand-posted special "He killed 99 people. Allah forgave him." (number + bold
claim) reached 4,956 views with a 15 s average hold by 7 Dec, while Reels 28-30 stayed at 216-249 views and 3-4 s
(Metricool, read 7 Dec 2026). OpusClip: specific-number claims feel more concrete (playbook 2026-12-06)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  32'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 3.5
TITLE = 'They Slept 309 Years in a Cave'
TITLE_AR = ' '.join(quran()['verses']['18:25']['ar'].split()[3:8])   # "three hundred years and exceeded by nine"
HITS = [(0, 0, 2.6), (2, 2, 0.0), (7, 1, 0.0)]      # counter lands on 309; the dua; the verse 18:25

INDIGO = (24, 26, 58); NIGHT = (12, 14, 34); OCHRE = (150, 112, 74); ROCK = (92, 70, 54); ROCKD = (46, 34, 28)
DAYSKY = (130, 180, 236); DAWN = (255, 206, 150); MOONC = (236, 238, 255)

# ---------------------------------------------------------------- the hill with the cave mouth (outside)
RIDGE_Y = 980
def night_sky(p):
    p.sky([(-.1, NIGHT), (.4, INDIGO), (.55, (60, 56, 96)), (1.1, (30, 24, 30))])
    stars(p, 170, 401, 960)

def cave_hill(p):
    r = wave_ridge(-200, 1300, RIDGE_Y, 70, 402, 3, 10)
    r = [(x, y - 140 * math.exp(-((x - 540) / 360) ** 2)) for x, y in r]          # the hill rises over the cave
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], OCHRE, ROCKD, RIDGE_Y - 140, 1900)
    for x, y, rx, ry in ((200, 1180, 150, 60), (880, 1140, 170, 70), (420, 1020, 90, 30), (700, 1060, 110, 34)):
        p.ell(x, y, rx, ry, lc(OCHRE, ROCK, .5), 200)                                # ledges
    p.ell(540, 1330, 190, 200, (14, 10, 10)); p.rect(350, 1330, 730, 1460, (14, 10, 10))   # the cave mouth
    p.ell(540, 1340, 150, 160, (6, 4, 6))
    p.grad_poly([(330, 1460), (750, 1460), (860, 1560), (220, 1560)], (110, 84, 62), (70, 52, 40), 1460, 1560)  # threshold

def front_rocks(p):
    p.grad_poly([(-200, 1700), (180, 1620), (420, 1690), (700, 1650), (1000, 1600), (1300, 1660), (1300, 2300), (-200, 2300)],
                (70, 52, 40), (20, 14, 12), 1600, 2100)

HOOK = dict(layers=[(night_sky, 0), (cave_hill, .5), (front_rocks, 1)], cam='hold', bloom=.7)

def timelapse_fx(img, tt, info, line=0, t0=None, dur=3.0, cycles=7, counter=True, cy=880):
    """Days and nights race over the hill; a year counter climbs to 309 and stops on a still night."""
    start = info['lines'][line][0] if t0 is None else t0
    u = clamp((tt - start) / dur)
    ph = cycles * (u * u * (3 - 2 * u)) if tt >= start else 0.0                     # whole cycles: ends on night
    day = (1 - math.cos(2 * math.pi * ph)) / 2
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k in range(0, RIDGE_Y // 4 + 10, 2):                                          # daylight tint over the sky only
        a = int(190 * day * clamp(1 - (k * 4 - (RIDGE_Y - 260)) / 260)) if k * 4 > RIDGE_Y - 260 else int(190 * day)
        gd.rectangle((0, k, W // 4, k + 2), fill=lc(DAYSKY, DAWN, k * 4 / RIDGE_Y * .6) + (a,))
    fr = (2 * ph) % 1.0; isun = int(2 * ph) % 2 == 0                                   # one disc per half cycle
    if 0 < ph < cycles:
        x = -60 + 1200 * fr; y = RIDGE_Y - 60 - 620 * math.sin(math.pi * fr)
        col = (255, 236, 180) if isun else MOONC
        gd.ellipse((x / 4 - 14, y / 4 - 14, x / 4 + 14, y / 4 + 14), fill=col + (60,))
        gd.ellipse((x / 4 - 7, y / 4 - 7, x / 4 + 7, y / 4 + 7), fill=col + (255,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR))
    if counter and tt >= start - .2:
        n = int(round(309 * ease(u)))
        d = ImageDraw.Draw(img); pop = 1.0 if u < 1 else 1 + .12 * max(0.0, 1 - (tt - start - dur) / .3)
        stroke_text(d, (W / 2, cy), f'{n} YEARS', F(int(76 * pop), 'Bold'), GOLD + (255,), 7)

# ---------------------------------------------------------------- their people: a town at dusk
def dusk_sky(p):
    p.sky([(-.1, (40, 30, 70)), (.4, (130, 80, 110)), (.56, (240, 150, 110)), (.62, (255, 190, 140)), (1.1, (60, 40, 40))])
    p.glow(540, 1180, 480, (255, 170, 120), .6, 1.6)
    clouds(p, 411, 360, 900, col=(200, 120, 130), n=6, a=110)

def dusk_town(p):
    mountains(p, 1180, 160, (90, 60, 80), 412, rim=(255, 170, 130))
    city(p, 1260, (70, 46, 56), 413, lights=(255, 180, 110), domes=False)
    p.grad_poly([(-200, 1260), (1300, 1260), (1300, 2300), (-200, 2300)], (90, 62, 56), (24, 16, 18), 1260, 1900)

def smoke_fx(img, tt, info):
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(414)
    for i in range(12):
        x0 = rnd.uniform(150, 930); ph = (tt * .18 + rnd.random()) % 1
        x = x0 + 60 * ph; y = 1180 - 520 * ph; r = 30 + 90 * ph
        d.ellipse((x / 4 - r / 4, y / 4 - r / 5, x / 4 + r / 4, y / 4 + r / 5), fill=(60, 40, 50, int(110 * (1 - ph))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- the path up to the cave, before dawn
def predawn_sky(p):
    p.sky([(-.1, (20, 24, 60)), (.4, (60, 70, 120)), (.55, (150, 130, 150)), (.62, (230, 170, 150)), (1.1, (40, 30, 30))])
    stars(p, 90, 421, 700)
    moon(p, 820, 420, 46, True, MOONC)

def path_hill(p):
    cave_hill(p)

def lantern_path_fx(img, tt, info):
    """A soft glow moves up the empty path into the cave mouth: the retreat, with no figure drawn."""
    u = clamp((tt - info['start']) / max(.5, info['lines'][1][0] - info['start']))
    x = lerp(600, 540, u); y = lerp(1640, 1400, ease(u)); a = 1 - .7 * ease((u - .8) / .2)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for r, al in ((70, 40), (34, 90), (14, 200)):
        gd.ellipse((x / 4 - r / 4, y / 4 - r / 4, x / 4 + r / 4, y / 4 + r / 4), fill=(255, 210, 150, int(al * a)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- inside the cave, looking out
def outside_night(p):
    p.sky([(-.1, NIGHT), (.45, INDIGO), (.6, (50, 50, 90)), (1.1, (20, 20, 30))])
    stars(p, 160, 431, 1300)
    mountains(p, 1500, 220, (40, 40, 70), 432, rim=(120, 120, 170))
    p.grad_poly([(-200, 1500), (1300, 1500), (1300, 2300), (-200, 2300)], (40, 36, 60), (14, 12, 20), 1500, 1800)

def outside_day(p):
    p.sky([(-.1, (90, 140, 210)), (.45, (170, 200, 230)), (.6, (255, 226, 190)), (1.1, (120, 100, 80))])
    mountains(p, 1500, 220, (150, 140, 150), 432, rim=(255, 236, 210))
    p.grad_poly([(-200, 1500), (1300, 1500), (1300, 2300), (-200, 2300)], (170, 140, 100), (70, 52, 40), 1500, 1800)

def rock_frame(p): cave_frame(p, col=(34, 26, 24), top=520, w=470)

def rock_shade(p):                                              # rim light on the cave edge
    p.glow(540, 1100, 520, (90, 80, 120), .25)

def star_wheel_fx(img, tt, info):
    """Stars drift slowly past the cave mouth: nights going by."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(433)
    for i in range(40):
        x = (rnd.uniform(0, W) + (tt - info['start']) * 22) % W; y = rnd.uniform(560, 1300); r = rnd.uniform(1.5, 3.5)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 235, int(rnd.uniform(120, 230))))
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)                            # only inside the opening
    md.ellipse((540 - 400, 600, 540 + 400, 1400), fill=255)
    img.paste(Image.alpha_composite(img, lay), (0, 0), m)

def sun_pass_fx(img, tt, info, line=0):
    """The sun rises on the right, swings past the cave mouth, and sets on the left; its light never falls inside."""
    u = clamp((tt - info['lines'][line][0]) / (info['lines'][-1][1] - info['lines'][line][0] + .3))
    x = lerp(980, 100, u); y = 1040 - 420 * math.sin(math.pi * u)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for r, al in ((140, 50), (70, 110), (34, 255)):
        gd.ellipse((x / 4 - r / 4, y / 4 - r / 4, x / 4 + r / 4, y / 4 + r / 4), fill=(255, 238, 190, al))
    m = Image.new('L', (W // 4, H // 4), 0); ImageDraw.Draw(m).ellipse(((540 - 380) / 4, 600 / 4, (540 + 380) / 4, 1500 / 4), fill=255)
    g.putalpha(ImageChops.multiply(g.getchannel('A'), m))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR))
from PIL import ImageChops

# ---------------------------------------------------------------- the dog at the entrance (silhouette)
def moon_outside(p):
    p.sky([(-.1, NIGHT), (.4, INDIGO), (.55, (70, 74, 120)), (.62, (110, 110, 150)), (1.1, (20, 20, 30))])
    stars(p, 160, 431, 1100)
    moon(p, 560, 900, 70, False, MOONC); p.glow(560, 1000, 460, MOONC, .55, 1.4)
    p.grad_poly([(-200, 1262), (1300, 1262), (1300, 2300), (-200, 2300)], (36, 34, 56), (12, 10, 18), 1262, 1700)

def dog(p, x=540, base=1700, s=1.0, col=(18, 14, 14)):
    """Lying dog, side view, forelegs stretched forward along the ground (18:18)."""
    X = lambda dx: x + dx * s; Y = lambda dy: base + dy * s
    p.ell(X(-40), Y(-52), 130 * s, 50 * s, col)                                      # body
    p.ell(X(-150), Y(-40), 50 * s, 42 * s, col)                                      # haunch
    p.line([(X(-190), Y(-40)), (X(-250), Y(-20)), (X(-280), Y(-6))], col, 16 * s)   # tail
    p.ell(X(110), Y(-92), 44 * s, 38 * s, col)                                       # head
    p.poly([(X(130), Y(-108)), (X(205), Y(-86)), (X(200), Y(-70)), (X(130), Y(-70))], col)   # muzzle
    p.poly([(X(84), Y(-118)), (X(96), Y(-168)), (X(122), Y(-122))], col)             # ear
    p.rect(X(40), Y(-20), X(220), Y(0), col); p.ell(X(222), Y(-10), 14 * s, 10 * s, col)     # forelegs stretched
    p.rect(X(30), Y(-34), X(200), Y(-16), col); p.ell(X(202), Y(-25), 13 * s, 9 * s, col)
    p.ell(X(140), Y(-98), 5 * s, 5 * s, (180, 180, 200))                             # eye glint (awake-looking)

def dog_frame(p):
    rock_frame(p); dog(p, 520, 1268, 1.25)

# ---------------------------------------------------------------- waking: dawn fills the cave
def dawn_outside(p):
    p.sky([(-.1, (70, 90, 160)), (.4, (200, 170, 180)), (.55, (255, 200, 150)), (.62, (255, 226, 180)), (1.1, (100, 70, 50))])
    p.glow(540, 1300, 520, DAWN, .9, 1.4); sun(p, 540, 1380, 70, (255, 246, 220))
    mountains(p, 1500, 220, (150, 110, 110), 432, rim=(255, 220, 180))
    p.grad_poly([(-200, 1500), (1300, 1500), (1300, 2300), (-200, 2300)], (150, 110, 80), (60, 40, 30), 1500, 1800)

def dawn_fill_fx(img, tt, info, line=0):
    q = ease((tt - info['lines'][line][0]) / 2.0)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.polygon([(320 / 4, 1700 / 4), (760 / 4, 1700 / 4), (1200 / 4, 2000 / 4), (-120 / 4, 2000 / 4)], fill=DAWN + (int(120 * q),))
    gd.ellipse((540 / 4 - 120, 1300 / 4 - 100, 540 / 4 + 120, 1300 / 4 + 100), fill=DAWN + (int(50 * q),))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR))

# ---------------------------------------------------------------- lesson: mercy spread over the hill at night
def mercy_sky(p):
    p.sky([(-.1, (16, 20, 50)), (.45, (40, 50, 100)), (.6, (100, 90, 140)), (1.1, (30, 24, 30))])
    stars(p, 220, 451, 1000)
    p.glow(540, 700, 600, (180, 190, 255), .35, 1.5)

def mercy_fx(img, tt, info):
    """A soft canopy of light opens over the cave and settles on the hill."""
    q = ease((tt - info['start']) / 2.4)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    r = 80 + 120 * q
    gd.pieslice((540 / 4 - r, 1330 / 4 - r * .9, 540 / 4 + r, 1330 / 4 + r * .9), 180, 360, fill=(255, 230, 190, int(70 * q)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)).resize((W, H), Image.BILINEAR))

# ---- colour grade + film grain (as Reels 25-31)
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

INSIDE_N = [(outside_night, 0), (rock_shade, .6), (rock_frame, 1)]

# ---------------------------------------------------------------- scenes
SCENES = [
    # 0 specific-number bold claim, proved on screen by ~3 s: days and nights race, the counter climbs to 309
    dict(**HOOK, fx=[(timelapse_fx, {'t0': .15, 'dur': 3.0, 'cy': 880}), 'twinkle'],
         title=dict(text='They slept 309 years in a cave', hold=99, plain=True), no_caption=(0,),
         lines=['They slept three hundred and nine years in a cave.', 'When they woke, they thought it had been a day.']),
    # 1
    dict(layers=[(dusk_sky, 0), (dusk_town, .7)], fx=[(smoke_fx, {}), 'dust'], cam='in', bloom=.6,
         lines=['They were young men who believed in their Lord.', 'But their people worshipped others besides Allah.']),
    # 2 the dua (peak 1)
    dict(layers=[(predawn_sky, 0), (path_hill, .6), (front_rocks, 1)], fx=[(lantern_path_fx, {}), 'twinkle'], cam='hold', bloom=.7,
         verse=dict(key='18:10', ar=(6, 16), en='Our Lord, grant us from Yourself mercy and prepare for us from our affair right guidance',
                    line=2, ar_size=70, y=560),
         lines=['So they left, and took shelter in a cave.', 'And they prayed:',
                'Our Lord, grant us from Yourself mercy, and prepare for us from our affair right guidance.']),
    # 3
    dict(layers=INSIDE_N, fx=[(star_wheel_fx, {})], cam='hold', bloom=.6,
         lines=['So Allah covered them with sleep, for years.']),
    # 4
    dict(layers=[(outside_day, 0), (rock_shade, .6), (rock_frame, 1)], fx=[(sun_pass_fx, {}), 'dust'], cam='hold', bloom=.8,
         lines=['The sun rose, and turned away from their cave.', 'It set, and passed them by.']),
    # 5
    dict(layers=[(moon_outside, 0), (rock_shade, .6), (dog_frame, 1)], fx=[(star_wheel_fx, {}), 'dust'], cam='hold', bloom=.6, pause=.5,
         lines=['Their dog lay at the entrance, forelegs stretched out.']),
    # 6 waking
    dict(layers=[(dawn_outside, 0), (rock_shade, .6), (rock_frame, 1)], fx=[(dawn_fill_fx, {}), 'dust'], cam='hold', bloom=.85,
         verse=dict(key='18:19', ar=(10, 15), en='We have remained a day or part of a day', line=1, ar_size=80, y=470),
         lines=['Then Allah woke them, and one asked: How long?', 'They said: We have remained a day or part of a day.']),
    # 7 the truth (peak 2): the years race again
    dict(**HOOK, fx=[(timelapse_fx, {'line': 1, 'dur': 3.4, 'cycles': 8, 'cy': 1000}), 'twinkle'],
         verse=dict(key='18:25', line=1, ar_size=78, y=520),
         lines=['But it was not a day.', 'And they remained in their cave for three hundred years and exceeded by nine.']),
    # 8
    dict(layers=[(mercy_sky, 0), (cave_hill, .5), (front_rocks, 1)], fx=['twinkle'], cam='in', bloom=.7,
         verse=dict(key='18:26', ar=(1, 5), en='Allah is most knowing of how long they remained', line=0, ar_size=84, y=560),
         lines=['Allah is most knowing of how long they remained.']),
    # 9 lesson (from 18:16)
    dict(layers=[(mercy_sky, 0), (cave_hill, .5), (front_rocks, 1)], fx=[(mercy_fx, {}), 'dust'], cam='hold', bloom=.8,
         lesson=dict(text='Run to Allah. His mercy will cover you.', after=0, y=600, size=78), no_caption=(0,),
         lines=['Run to Allah. Your Lord will spread His mercy over you.']),
    # 10 end, back on the hook's hill at night
    dict(**HOOK, fx=['twinkle'],
         end=dict(after=0, line1='Share this with someone', line2='who needs a refuge'), no_caption=(0,),
         lines=['Share this with someone who needs a refuge. And follow for a new story from the Quran every day.']),
]

PRON = {'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """They slept 309 years in a cave. When they woke, they thought it was a day. 🌙

Young men who believed in their Lord left a people who worshipped others besides Allah (Quran 18:13–16). They took shelter in a cave and prayed: "Our Lord, grant us from Yourself mercy and prepare for us from our affair right guidance." (Quran 18:10)

Allah covered them with sleep. The sun turned away from their cave, and their dog lay at the entrance, forelegs stretched out (18:17–18).

When they woke, one asked how long they had stayed. They said: "We have remained a day or part of a day." (18:19)

"And they remained in their cave for three hundred years and exceeded by nine." (Quran 18:25) "Allah is most knowing of how long they remained." (18:26)

Run to Allah. His mercy will cover you (18:16).

📖 Sources: Quran 18:9–26 (Saheeh International)
Share this with someone who needs a refuge today. Follow for a new story every day.

#QuranicStories #PeopleOfTheCave #IslamicReminder"""

FIRST_COMMENT = """Save this dua of the young men of the cave 🤍

"Our Lord, grant us from Yourself mercy and prepare for us from our affair right guidance." (Quran 18:10)

Reference: Quran, Surah Al-Kahf 18:9–26 (Saheeh International translation)."""
