"""Story 33: Dhul-Qarnayn and the great wall. Source: Quran 18:83-98 (Saheeh International), read in full.
No people are drawn: no Dhul-Qarnayn, no workers, no people of the pass, no Gog and Magog, no figure or light-shaped
person, no angel, and nothing stands for Allah. Shown instead: a narrow pass between two mountains, the wall of iron
sheets rising in it, glowing like fire, then sealed with molten copper; a road across the earth; the sun setting in the
west and rising in the east over open land; a small pile of gold coins (the payment offered, 18:94); storm cloud beyond
the wall; dawn on the finished wall.
Facts used, all from the verses:
- "They ask you about Dhul-Qarnayn" (18:83). He is not called a prophet here: the Quran does not say he was one, so no
  salutation is used and he is called "a man" only.
- Allah established him upon the earth and gave him to everything a way (18:84).
- He followed a way (18:85); he reached the setting of the sun (18:86), then the rising of the sun (18:90).
  The "spring of dark mud" image (18:86), the judgement of 18:86-88 and the people of 18:90 are left out for length.
- A pass between two mountains (18:93). The people there (who could hardly understand his speech) are not drawn.
- They said Gog and Magog are corrupters in the land and offered him payment (an expenditure) for a barrier (18:94).
- "That in which my Lord has established me is better" ... "assist me with strength" (18:95, verse card).
- Sheets of iron levelled between the two mountain walls, "Blow", made like fire, molten copper poured over (18:96).
- "So Gog and Magog were unable to pass over it, nor were they able [to effect] in it any penetration" (18:97, verse card).
- "This is a mercy from my Lord" (18:98, verse card). The rest of 18:98 (the promise) is in the caption only, quoted exactly.
Not used: any identification of Dhul-Qarnayn with a historical king, where the wall is, what Gog and Magog look like,
their number, anything about the end times beyond the exact words of 18:98, and anything from outside the Quran.
Improvement tried today: the proof starts moving on frame 1, not at ~3 s. The bold-claim headline ("A wall they could
not climb") sits over a wall that is already rising: iron sheets stack in the pass from 0.0 s, glow like fire by ~1 s,
and are sealed with copper by ~2.6 s (deep hit). Reason: Reel 31 (clay bird) put its proof at ~3 s and held only 1 s on
average (Metricool, read 8 Dec 2026: 199 views / 1 s); viewers were gone before the proof. OpusClip: test one hook
formula about five times before judging it, so the bold-claim headline is kept and only the timing of the proof changes."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  33'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 3.0
TITLE = 'He Built a Wall They Could Not Climb'
TITLE_AR = ' '.join(quran()['verses']['18:97']['ar'].split()[:4])   # "So they were unable to pass over it"
HITS = [(0, 0, 2.4), (7, 0, 0.0), (8, 1, 0.0)]      # wall sealed in the hook; 18:97; "a mercy from my Lord"

DUSK = (64, 44, 70); EMBER = (255, 120, 40); IRON = (66, 70, 82); IRON_L = (104, 110, 124)
COPPER = (142, 82, 46); COPPER_L = (236, 168, 108); STONE = (84, 70, 72); STONE_D = (30, 24, 30)

# ---------------------------------------------------------------- the pass between two mountains
PASS_BOT, WALL_TOP = 1460, 800
def _xl(y): return 380 - (380 - 150) * (PASS_BOT - y) / (PASS_BOT - 700)          # inner edge of the left mountain
def _xr(y): return 700 + (930 - 700) * (PASS_BOT - y) / (PASS_BOT - 700)          # inner edge of the right mountain

def pass_sky(p, mood='dusk'):
    if mood == 'dusk':
        p.sky([(-.1, (30, 22, 50)), (.35, DUSK), (.5, (170, 90, 90)), (.6, (250, 160, 100)), (1.1, (60, 30, 30))])
        p.glow(540, 1000, 420, (255, 170, 110), .7, 1.6)
    elif mood == 'storm':
        p.sky([(-.1, (16, 16, 26)), (.4, (40, 38, 56)), (.55, (80, 60, 70)), (1.1, (20, 14, 18))])
        clouds(p, 331, 300, 900, col=(70, 60, 80), n=8, a=200)
    elif mood == 'dawn':
        p.sky([(-.1, (70, 100, 170)), (.4, (200, 170, 190)), (.52, (255, 206, 160)), (.6, (255, 232, 190)), (1.1, (110, 80, 60))])
        p.glow(540, 980, 520, (255, 220, 170), .9, 1.4); sun(p, 540, 1010, 60, (255, 248, 225))
    else:  # plain day
        p.sky([(-.1, (80, 130, 200)), (.45, (170, 200, 230)), (.6, (240, 220, 190)), (1.1, (120, 90, 70))])

def two_mountains(p, col=STONE, dark=STONE_D, rim=(255, 180, 130)):
    left = [(-200, 2300), (-200, 420), (60, 500), (150, 700), (380, PASS_BOT), (380, 2300)]
    right = [(1300, 2300), (1300, 400), (1020, 480), (930, 700), (700, PASS_BOT), (700, 2300)]
    p.grad_poly(left, col, dark, 420, 1900); p.grad_poly(right, col, dark, 400, 1900)
    p.line([(60, 500), (150, 700), (380, PASS_BOT)], rim, 5, 150)                  # rim light on the inner edges
    p.line([(1020, 480), (930, 700), (700, PASS_BOT)], rim, 5, 150)
    for x, y, rx, ry in ((120, 1000, 90, 26), (260, 1260, 70, 20), (980, 980, 100, 28), (840, 1250, 80, 22)):
        p.ell(x, y, rx, ry, lc(col, (255, 200, 150), .15), 160)                    # ledges
    p.grad_poly([(-200, PASS_BOT), (1300, PASS_BOT), (1300, 2300), (-200, 2300)], (70, 54, 50), (18, 12, 14), PASS_BOT, 1900)

def far_hills(p, col=(110, 70, 80)):
    mountains(p, 1180, 200, col, 332, rim=(255, 190, 140))

PASS = lambda mood, col=STONE, rim=(255, 180, 130): [((lambda p: pass_sky(p, mood)), 0), (far_hills, .4),
                                                     ((lambda p: two_mountains(p, col, rim=rim)), 1)]
ZN = 1.05                                                                         # 'hold' camera zoom of the depth-1 layer
def MAP(x, y): return (540 + (x - 540) * ZN, 960 + (y - 960) * ZN)

def wall_fx(img, tt, info, t0=None, line=None, stack=(0, 1.2), heat=(.5, 1.6), pour=(1.5, 2.6), done=False):
    """The wall rises in the pass: iron sheets stack row by row, glow like fire, then molten copper runs down over them.
    Windows are seconds from t0 (scene start by default, or the start of narration line `line`)."""
    if t0 is None: t0 = info['lines'][line][0] if line is not None else info['start']
    s = tt - t0
    if done: us, h, c = 1.0, 0.0, 1.0
    else:
        us = clamp((s - stack[0]) / (stack[1] - stack[0]))
        hu = clamp((s - heat[0]) / (heat[1] - heat[0])); c = ease((s - pour[0]) / (pour[1] - pour[0]))
        h = math.sin(math.pi * min(1.0, hu)) if hu < 1 else 1.0
        h = h * (1 - c * .85)                                                     # the glow cools as the copper seals it
    rows = 14; rh = (PASS_BOT - WALL_TOP) / rows
    nrow = us * rows
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    glow = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for r in range(rows):
        f = clamp(nrow - r)                                                       # this row's arrival (0..1)
        if f <= 0: break
        yb = PASS_BOT - r * rh; yt = yb - rh * ease(f)
        xl, xr = _xl(yt) - 6, _xr(yt) + 6
        n = 4 + (r % 2); wsh = (xr - xl) / n
        for k in range(n):
            x0 = xl + k * wsh + (wsh * .5 if r % 2 else 0) - (wsh * .5 if r % 2 and k == 0 else 0)
            x1 = min(xr, x0 + wsh)
            if x1 - x0 < 8: continue
            col = lc(lc(IRON, IRON_L, ((r * 7 + k * 3) % 5) / 8), EMBER, h)
            pts = [MAP(x0 + 3, yt + 3), MAP(x1 - 3, yt + 3), MAP(x1 - 3, yb - 3), MAP(x0 + 3, yb - 3)]
            d.polygon(pts, fill=col + (255,))
            d.line([pts[0], pts[1]], fill=lc(col, (255, 230, 200), .35) + (255,), width=3)
        if h > .02:
            a, b = MAP(xl, yt), MAP(xr, yb)
            gd.rectangle((a[0] / 4, a[1] / 4, b[0] / 4, b[1] / 4), fill=EMBER + (int(150 * h),))
    if c > 0:                                                                     # molten copper runs down from the top
        ytop = PASS_BOT - nrow * rh; yc = lerp(ytop, PASS_BOT, c)
        poly = []
        for i in range(25):
            y = lerp(ytop, yc, i / 24); poly.append(MAP(_xl(y) - 6, y))
        for i in range(12, -1, -1):                                               # a wavy leading edge with drips
            x = lerp(_xl(yc), _xr(yc), i / 12)
            poly.append(MAP(x, yc + 18 * math.sin(i * 1.7 + tt * 3) + (26 if i % 3 == 1 else 0) * (1 - c)))
        for i in range(24, -1, -1):
            y = lerp(ytop, yc, i / 24); poly.insert(25 + 13 + (24 - i), MAP(_xr(y) + 6, y))
        cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(cl)
        cd.polygon(poly, fill=COPPER + (232,))
        for k in range(7):                                                        # moving highlights on the copper
            y = ytop + (yc - ytop) * ((k / 7 + tt * .08) % 1)
            cd.line([MAP(_xl(y) + 20, y), MAP(_xr(y) - 20, y + 30)], fill=COPPER_L + (120,), width=5)
        lay.alpha_composite(cl.filter(ImageFilter.GaussianBlur(1.5)))
        if not done and c < 1:
            a, b = MAP(_xl(yc), yc - 40), MAP(_xr(yc), yc + 20)
            gd.ellipse((a[0] / 4, a[1] / 4, b[0] / 4, b[1] / 4), fill=(255, 190, 90, int(170 * (1 - c))))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR))
    img.alpha_composite(lay)

def sparks_fx(img, tt, info, line=1):
    """Sparks fly up from the glowing iron while it is blown on (18:96)."""
    t0 = info['lines'][line][0]; t1 = info['lines'][line][1] + .6
    if not (t0 - .2 < tt < t1): return
    a = clamp((tt - t0) / .4) * clamp((t1 - tt) / .4)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(333)
    for i in range(70):
        ph = (tt * rnd.uniform(.5, .9) + rnd.random()) % 1
        x = rnd.uniform(300, 780) + 60 * math.sin(ph * 6 + i); y = 1440 - 700 * ph; r = rnd.uniform(2, 5) * (1 - ph * .6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, rnd.randint(150, 220), 80, int(230 * a * (1 - ph))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1))); img.alpha_composite(lay)

# ---------------------------------------------------------------- a road across the earth
def wide_sky(p):
    p.sky([(-.1, (40, 70, 140)), (.4, (140, 170, 220)), (.55, (240, 210, 170)), (.62, (255, 226, 180)), (1.1, (110, 80, 50))])
    clouds(p, 341, 300, 800, col=(255, 236, 210), n=6, a=120)

def wide_land(p):
    mountains(p, 1150, 180, (120, 100, 120), 342, rim=(255, 220, 180))
    dunes(p, 1260, 40, (200, 150, 100), (120, 80, 50), 343)

def road_fx(img, tt, info):
    """A road draws itself across the land toward the horizon: 'he followed a way'."""
    u = ease((tt - info['start'] - .2) / 3.0)
    pts = [(540 + 300 * math.sin(k * .5) * (1 - k / 16), 1900 - k * (640 / 16)) for k in range(17)]
    n = max(2, int(2 + u * 15))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n - 1):
        w = int(90 * (1 - i / 17) + 6)
        d.line([pts[i], pts[i + 1]], fill=(236, 200, 150, 235), width=w, joint='curve')
    tip = pts[n - 1]
    d.ellipse((tip[0] - 16, tip[1] - 16, tip[0] + 16, tip[1] + 16), fill=GOLD + (200,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1)))

# ---------------------------------------------------------------- west, then east
def plain_sky(p):
    p.sky([(-.1, (20, 24, 60)), (.45, (60, 60, 110)), (.6, (120, 90, 120)), (1.1, (40, 28, 30))])

def open_plain(p):
    p.grad_poly([(-200, 1240), (1300, 1240), (1300, 2300), (-200, 2300)], (90, 70, 60), (26, 18, 18), 1240, 1900)
    for x in (140, 330, 760, 950):
        p.ell(x, 1300 + (x % 7) * 6, 60, 10, (60, 44, 40), 200)                    # low stones, no trees: no shelter

def sun_west_east_fx(img, tt, info):
    """Line 0: the sun sets low on the left in red-orange. Line 1: it rises on the right, white-gold, over open land."""
    (a0, b0), (a1, b1) = info['lines'][0], info['lines'][1]
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if tt < a1 - .1:
        u = clamp((tt - a0 + .3) / (b0 - a0 + .3)); x, y = 240, lerp(1080, 1250, u); col = (255, 120, 60); tint = (255, 110, 60)
        k = 1 - .5 * u
    else:
        u = clamp((tt - a1 + .1) / (b1 - a1 + .4)); x, y = 840, lerp(1260, 980, ease(u)); col = (255, 240, 200); tint = (255, 220, 160)
        k = .4 + .6 * u
    d.rectangle((0, 0, W // 4, 1240 // 4), fill=tint + (int(90 * k),))
    for r, al in ((200, 70), (90, 140), (44, 255)):
        d.ellipse((x / 4 - r / 4, y / 4 - r / 4, x / 4 + r / 4, y / 4 + r / 4), fill=col + (al,))
    m = Image.new('L', (W // 4, H // 4), 0); ImageDraw.Draw(m).rectangle((0, 0, W // 4, 1244 // 4), fill=255)   # behind the horizon
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR))
    gl = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rectangle((0, 1240 // 4, W // 4, H // 4), fill=tint + (int(40 * k),))
    img.alpha_composite(gl.resize((W, H), Image.BILINEAR))
from PIL import ImageChops

# ---------------------------------------------------------------- the pass: dust, then the danger beyond, the coins
def wind_dust_fx(img, tt, info):
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(351)
    for i in range(14):
        ph = (tt * .12 + rnd.random()) % 1
        x = lerp(380, 700, rnd.random()) + 300 * ph - 150; y = 1400 - 120 * ph - rnd.uniform(0, 300); r = 40 + 80 * ph
        d.ellipse((x / 4 - r / 4, y / 4 - r / 6, x / 4 + r / 4, y / 4 + r / 6), fill=(230, 180, 140, int(70 * math.sin(math.pi * ph))))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))

def storm_beyond_fx(img, tt, info):
    """Dark cloud churns behind the pass: the danger on the other side (no creatures drawn)."""
    lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(352)
    k = ease((tt - info['start']) / 1.5)
    for i in range(16):
        x = 540 + 260 * math.sin(tt * .4 + i) + rnd.uniform(-200, 200); y = 860 + rnd.uniform(-120, 160)
        r = rnd.uniform(90, 170)
        d.ellipse((x / 4 - r / 4, y / 4 - r / 5, x / 4 + r / 4, y / 4 + r / 5), fill=(30, 22, 34, int(150 * k)))
    if int(tt * 1.3) % 5 == 2 and (tt * 1.3) % 1 < .12:                             # a far flash of lightning
        d.rectangle((0, 0, W // 4, 1200 // 4), fill=(200, 190, 230, 60))
    m = Image.new('L', (W // 4, H // 4), 0); md = ImageDraw.Draw(m)
    md.polygon([(MAP(150, 700)[0] / 4, 0), (MAP(930, 700)[0] / 4, 0), (MAP(930, 700)[0] / 4, MAP(0, 700)[1] / 4),
                (MAP(700, PASS_BOT)[0] / 4, MAP(0, PASS_BOT)[1] / 4), (MAP(380, PASS_BOT)[0] / 4, MAP(0, PASS_BOT)[1] / 4),
                (MAP(150, 700)[0] / 4, MAP(0, 700)[1] / 4)], fill=255)
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR))

def coins_fx(img, tt, info, line=1, fade_line=None):
    """A small pile of gold coins in the foreground (the payment offered, 18:94); it dims when he refuses it."""
    a = ease((tt - info['lines'][line][0] + .2) / .5)
    if fade_line is not None: a = 1.0 - .75 * ease((tt - info['lines'][fade_line][0]) / 1.0)
    if a <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rnd = random.Random(353)
    for i in range(26):
        row = i // 7; x = 540 + (i % 7 - 3) * 34 * (1 - row * .18) + rnd.uniform(-6, 6); y = 1720 - row * 22
        d.ellipse((x - 30, y - 12, x + 30, y + 12), fill=(150, 104, 30, int(255 * a)))
        d.ellipse((x - 26, y - 14, x + 26, y + 8), fill=(255, 205, 90, int(255 * a)))
        d.ellipse((x - 12, y - 8, x + 4, y - 2), fill=(255, 245, 200, int(200 * a)))
    sh = .5 + .5 * math.sin(tt * 3)
    d.ellipse((560 - 8, 1650 - 8, 560 + 8, 1650 + 8), fill=(255, 255, 240, int(230 * a * sh)))
    img.alpha_composite(lay)

def dawn_mercy_fx(img, tt, info):
    q = ease((tt - info['start']) / 2.2)
    g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.polygon([(MAP(380, PASS_BOT)[0] / 4, MAP(0, PASS_BOT)[1] / 4), (MAP(700, PASS_BOT)[0] / 4, MAP(0, PASS_BOT)[1] / 4),
                (W / 4 + 60, H / 4), (-60, H / 4)], fill=(255, 220, 160, int(90 * q)))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR))

# ---- colour grade + film grain (as Reels 25-32)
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

HOOK = dict(layers=PASS('dusk'), cam='hold', bloom=.75)

# ---------------------------------------------------------------- scenes
SCENES = [
    # 0 bold claim; the proof is moving on frame 1: iron stacks, glows like fire, copper seals it by ~2.6 s (deep hit)
    dict(**HOOK, fx=[(wall_fx, {'t0': 0.0, 'stack': (0, 1.1), 'heat': (.4, 1.4), 'pour': (1.4, 2.5)}), 'embers'],
         title=dict(text='A wall they could not climb', hold=99, plain=True), no_caption=(0,),
         lines=['He built a wall that Gog and Magog could not climb.', 'And he refused their money.']),
    # 1
    dict(layers=[(wide_sky, 0), (wide_land, .7)], fx=[(road_fx, {}), 'dust'], cam='hold', bloom=.6,
         lines=['Allah gave a man called Dhul-Qarnayn power on the earth.', 'And he followed a way.']),
    # 2
    dict(layers=[(plain_sky, 0), (open_plain, 1)], fx=[(sun_west_east_fx, {})], cam='hold', bloom=.8,
         lines=['He travelled to where the sun set.', 'Then to where it rose.']),
    # 3
    dict(layers=PASS('day'), fx=[(wind_dust_fx, {})], cam='hold', bloom=.55,
         lines=['Then he reached a pass between two mountains.']),
    # 4 the danger, and the offer
    dict(layers=PASS('storm', rim=(170, 160, 210)), fx=[(storm_beyond_fx, {}), (coins_fx, {'line': 1})], cam='hold', bloom=.5,
         lines=['The people there said Gog and Magog spread corruption in the land.', 'And they offered him money for a barrier.']),
    # 5 he refuses the money
    dict(layers=PASS('storm', rim=(170, 160, 210)), fx=[(storm_beyond_fx, {}), (coins_fx, {'line': 0, 'fade_line': 0})], cam='hold', bloom=.6,
         verse=dict(key='18:95', ar=(1, 7), en='That in which my Lord has established me is better', line=0, ar_size=74, y=560),
         lines=['He said: That in which my Lord has established me is better.', 'He asked only for their help.']),
    # 6 the building (18:96): iron, fire, copper
    dict(layers=PASS('dusk'), fx=[(wall_fx, {'line': 0, 'stack': (0, 1.8), 'heat': (1.9, 4.6), 'pour': (5.5, 7.6)}),
                                  (sparks_fx, {'line': 1})], cam='hold', bloom=.8,
         lines=['Bring me sheets of iron.', 'He filled the gap. They blew until it glowed like fire.',
                'Then he poured molten copper over it.']),
    # 7 peak 1 (18:97)
    dict(layers=PASS('storm', rim=(170, 160, 210)), fx=[(wall_fx, {'done': True}), (storm_beyond_fx, {})], cam='hold', bloom=.6, pause=.5,
         verse=dict(key='18:97', line=0, ar_size=70, y=540),
         lines=['So Gog and Magog were unable to pass over it, nor were they able to effect in it any penetration.']),
    # 8 peak 2 (18:98): he gives the credit to Allah
    dict(layers=PASS('dawn', col=(110, 90, 90), rim=(255, 220, 170)), fx=[(wall_fx, {'done': True}), (dawn_mercy_fx, {}), 'dust'],
         cam='hold', bloom=.85,
         verse=dict(key='18:98', ar=(0, 4), en='This is a mercy from my Lord', line=1, ar_size=84, y=560),
         lines=['He did not take the credit.', 'He said: This is a mercy from my Lord.']),
    # 9 lesson (18:95, 18:98)
    dict(layers=PASS('dawn', col=(110, 90, 90), rim=(255, 220, 170)), fx=[(wall_fx, {'done': True}), (dawn_mercy_fx, {}), 'dust'],
         cam='hold', bloom=.8,
         lesson=dict(text='Use your strength to help. Thank Allah for it.', after=0, y=600, size=74), no_caption=(0,),
         lines=['Use your strength to help, and thank Allah for it.']),
    # 10 end, back on the hook's pass at dusk (loop)
    dict(**HOOK, fx=[(wall_fx, {'done': True}), 'embers'],
         end=dict(after=0, line1='Share this with someone', line2='who helps for Allah'), no_caption=(0,),
         lines=['Share this with someone who helps for Allah. Follow for a new story from the Quran every day.']),
]

PRON = {'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː', 'Dhul-Qarnayn': 'ðʊlqɑɹnˈeɪn', 'Magog': 'mˈeɪɡɒɡ'}

CAPTION = """He built a wall that Gog and Magog could not climb. And he turned down the money. 🧱

Allah established Dhul-Qarnayn upon the earth and gave him to everything a way (Quran 18:84). He travelled to the setting of the sun, then to its rising (18:86, 18:90).

Between two mountains he found a people who could hardly understand his speech. They said Gog and Magog spread corruption in the land, and offered to pay him for a barrier (18:93–94).

He said: "That in which my Lord has established me is better [than what you offer], but assist me with strength; I will make between you and them a dam." (Quran 18:95)

Iron, then fire, then molten copper (18:96). "So Gog and Magog were unable to pass over it, nor were they able [to effect] in it any penetration." (Quran 18:97)

And he said: "This is a mercy from my Lord." (18:98)

Use your strength to help. Thank Allah for it.

📖 Sources: Quran 18:83–98 (Saheeh International)
Share this with someone who helps others for Allah. Follow for a new story every day.

#QuranicStories #DhulQarnayn #IslamicReminder"""

FIRST_COMMENT = """What strength has Allah given you that you could use to help someone this week? 🤍

"This is a mercy from my Lord; but when the promise of my Lord comes, He will make it level, and ever is the promise of my Lord true." (Quran 18:98)

Reference: Quran, Surah Al-Kahf 18:83–98 (Saheeh International translation)."""
