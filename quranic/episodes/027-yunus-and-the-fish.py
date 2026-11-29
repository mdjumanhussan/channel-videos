"""Story 27: Prophet Yunus and the fish. Sources: Quran 37:139-148, 21:87-88, 68:48-50, 10:98 (Saheeh International).
Made on Juman's request (chat, 30 Nov 2026): "a cinematic viral video for the FB page". Juman picked this story (ahead of row 26).
No people are drawn: no Yunus, no sailors, no people of the city, no figure or light-shaped person, and nothing stands for Allah.
Shown instead: the night sea, the laden ship, the great fish (an animal), the deep dark water, light breaking down through it,
the empty shore, the gourd vine, and the city's lights.
Facts used, all from the verses:
- Yunus was among the messengers (37:139). He went off in anger (21:87) and ran away to the laden ship (37:140).
- He drew lots and was among the losers (37:141). Then the fish swallowed him, while he was blameworthy (37:142).
- He called out within the darknesses: "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers." (21:87)
- Had he not been of those who exalt Allah, he would have remained inside its belly until the Day they are resurrected (37:143-144).
- "So We responded to him and saved him from the distress. And thus do We save the believers." (21:88)
- He was thrown onto the open shore while ill, and a gourd vine was made to grow over him (37:145-146).
- He was sent to a hundred thousand or more, and they believed (37:147-148; 10:98).
Not used: a storm (the Quran does not mention one), why the lots were drawn or what they decided, the "three darknesses" list,
the fish's species or size, how long he stayed, the city's name (Nineveh is not in the Quran), and any Israiliyyat.
The Quran says "the fish" (al-hut); the narration says "the fish", never "whale".
Improvement tried today: the one sentence is the payoff, and it is given to the viewer to keep. The hook promises it
("He said one sentence. You can say it too."), the verse card delivers it at the emotional low point, the rescue answers it,
and the lesson card hands it back. Pattern from the page's breakouts: one moment, one emotion, a hopeful payoff people can use.
Also: live motion in every scene (the fish glides, light breaks through the water, the vine grows, the city lights up),
cinematic grade + grain (from Reel 25), loop ending on the hook's picture."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

BADGE = 'Quranic Story  ·  27'
VOICE, SPEED = 'am_michael', 1.05
CAPTION_Y = 1470
THUMB_AT = 1.0
TITLE = 'One Prayer From the Belly of the Fish'
HITS = [(6, 1, 0.0), (4, 1, 0.0)]      # 21:88 "So We responded to him", and the dua itself

TEAL = (60, 200, 220); DEEP = (4, 14, 30); MOON = (230, 240, 255)

# ---------------------------------------------------------------- objects
def fish_shape(cx, cy, s, flip=False, mouth=0.0, tail=0.0):
    """Outline points of a great fish seen side-on, facing right (flip faces left). Length ~ 900*s.
    mouth opens the jaw (0..1); tail swings the tail fin (-1..1)."""
    k = -1 if flip else 1
    def P_(dx, dy): return (cx + k * dx * s, cy + dy * s)
    top = [P_(-330, -20), P_(-250, -95), P_(-100, -150), P_(80, -160), P_(250, -130), P_(380, -75), P_(450, -25 - 50 * mouth)]
    bot = [P_(450, 10 + 40 * mouth), P_(400, 35 + 20 * mouth), P_(300, 95), P_(120, 140), P_(-80, 135), P_(-240, 85), P_(-330, 25)]
    tw = 60 * tail
    fin = [P_(-330, 25), P_(-440, 140 + tw), P_(-470, 150 + tw), P_(-410, 0 + tw * .3), P_(-470, -150 + tw), P_(-440, -140 + tw), P_(-330, -20)]
    return top + bot + fin

def draw_fish(d, cx, cy, s, col, flip=False, mouth=0.0, tail=0.0, rim=None):
    pts = fish_shape(cx, cy, s, flip, mouth, tail)
    if rim: d.polygon([(x, y - 4 * s) for x, y in pts], fill=rim)
    d.polygon(pts, fill=col)
    k = -1 if flip else 1
    d.polygon([(cx + k * 20 * s, cy - 150 * s), (cx + k * 90 * s, cy - 250 * s), (cx + k * 140 * s, cy - 155 * s)], fill=col)   # dorsal fin
    d.polygon([(cx + k * 120 * s, cy + 90 * s), (cx + k * 40 * s, cy + 200 * s), (cx + k * 200 * s, cy + 110 * s)], fill=col)   # side fin

def ship(p, cx, y, s, hull=(46, 32, 30), sail=(196, 186, 168), lamp=(255, 196, 110)):
    """A laden merchant ship: hull, one mast, a square sail, bales piled on deck, a lamp. No people."""
    p.poly([(cx - 330 * s, y - 40 * s), (cx + 360 * s, y - 60 * s), (cx + 260 * s, y + 60 * s), (cx - 250 * s, y + 60 * s)], hull)
    p.line([(cx - 300 * s, y - 20 * s), (cx + 320 * s, y - 36 * s)], lc(hull, (255, 255, 255), .15), 4 * s)
    for i, (bx, bw, bh) in enumerate(((-210, 90, 60), (-110, 110, 76), (10, 96, 64), (120, 80, 54), (-160, 80, 46), (60, 70, 40))):
        yy = y - 40 * s - (0 if i < 4 else 60 * s)
        p.rect(cx + bx * s, yy - bh * s, cx + (bx + bw) * s, yy, lc((120, 86, 58), (0, 0, 0), .1 * (i % 3)))
        p.line([(cx + bx * s, yy - bh * s / 2), (cx + (bx + bw) * s, yy - bh * s / 2)], (80, 56, 38), 2 * s)
    p.line([(cx + 30 * s, y - 40 * s), (cx + 30 * s, y - 560 * s)], hull, 10 * s)
    p.poly([(cx - 170 * s, y - 520 * s), (cx + 230 * s, y - 520 * s), (cx + 250 * s, y - 210 * s), (cx - 190 * s, y - 210 * s)], sail, 235)
    p.line([(cx - 180 * s, y - 520 * s), (cx + 240 * s, y - 520 * s)], hull, 7 * s)
    p.line([(cx - 200 * s, y - 210 * s), (cx + 260 * s, y - 210 * s)], hull, 6 * s)
    p.line([(cx + 30 * s, y - 560 * s), (cx + 350 * s, y - 60 * s)], hull, 2 * s); p.line([(cx + 30 * s, y - 560 * s), (cx - 320 * s, y - 40 * s)], hull, 2 * s)
    p.ell(cx + 300 * s, y - 100 * s, 10 * s, 14 * s, lamp); p.glow(cx + 300 * s, y - 100 * s, 90 * s, lamp, .6)

def gourd_leaf(d, x, y, r, ang, col, vein):
    """A broad, lobed gourd leaf (ImageDraw, screen pixels)."""
    pts = []
    for q in np.linspace(0, 2 * math.pi, 28):
        rr = r * (1 + .18 * math.cos(5 * q)) * (.8 + .2 * math.cos(q))
        pts.append((x + rr * math.cos(q + ang), y + rr * .8 * math.sin(q + ang)))
    d.polygon(pts, fill=col)
    for q in (-.9, 0, .9):
        d.line([(x, y), (x + r * .8 * math.cos(ang + q), y + r * .65 * math.sin(ang + q))], fill=vein, width=max(1, int(r * .06)))

# ---------------------------------------------------------------- layer painters
def deep_sky(p):        # the deep sea: light from the surface far above, darkness below
    p.sky([(-.1, (40, 110, 140)), (.12, (16, 70, 104)), (.35, (8, 36, 66)), (.65, (4, 16, 36)), (1.1, (1, 4, 10))])
    rays(p, 560, -200, (140, 220, 240), n=8, spread=40, length=2000, width=60, a=.10, seed=3)
    p.glow(540, -60, 700, (150, 220, 240), .45, 1.5)

def deep_particles(p, seed=5, a=(30, 90)):
    rnd = random.Random(seed)
    for _ in range(260):
        x, y, r = rnd.uniform(-60, 1140), rnd.uniform(-60, 2000), rnd.uniform(.8, 2.6)
        p.ell(x, y, r, r, (170, 230, 240), int(rnd.uniform(*a)))

def hook_far(p): deep_sky(p); deep_particles(p, 5)

def hook_fg(p):         # out-of-focus drifting specks close to the lens
    rnd = random.Random(8)
    for _ in range(14):
        x, y, r = rnd.uniform(0, 1080), rnd.uniform(200, 1800), rnd.uniform(14, 40)
        p.ell(x, y, r, r, (140, 210, 230), int(rnd.uniform(25, 60)))

def harbor_sky(p):      # dusk at the harbor
    p.sky([(-.1, (20, 22, 56)), (.25, (70, 50, 96)), (.42, (196, 110, 106)), (.52, (250, 170, 120)), (.6, (120, 90, 110)), (1.1, (14, 20, 40))])
    p.glow(300, 980, 520, (255, 200, 140), .7, 1.6); sun(p, 300, 990, 54, (255, 226, 180))
    stars(p, 40, 11, 600)

def harbor_town(p):
    city(p, 1010, (36, 30, 52), 12, lights=(255, 196, 120), domes=False)

def harbor_sea(p):
    sea(p, 1010, (120, 90, 120), (10, 16, 36), 13, lines=(255, 200, 150))
    p.glow(300, 1060, 380, (255, 190, 130), .35, 1.4)

def harbor_ship(p): ship(p, 720, 1250, .95)

def night_sky(p):       # the open sea at night: moon behind low cloud
    p.sky([(-.1, (6, 10, 26)), (.3, (16, 28, 58)), (.5, (40, 60, 96)), (.56, (70, 90, 120)), (1.1, (8, 14, 30))])
    stars(p, 120, 21, 900); moon(p, 790, 420, 70, crescent=False, col=MOON)
    p.glow(790, 420, 380, (190, 210, 240), .5, 1.6)
    clouds(p, 22, 470, 760, col=(60, 74, 104), n=8, a=200)

def night_sea(p):
    sea(p, 1080, (40, 60, 96), (2, 6, 16), 23, lines=(200, 220, 255))
    for k in range(18):         # moon path
        y = 1100 + k * 40; w = 160 - k * 4
        p.line([(790 - w + (k % 3) * 20, y), (790 + w - (k % 2) * 30, y)], MOON, 3, 120 - k * 5)

def night_ship(p): ship(p, 430, 1230, .8, hull=(18, 18, 28), sail=(110, 116, 136), lamp=(255, 190, 110))

def swallow_far(p):     # underwater, just below the surface: the hull's shadow above, the fish below
    p.sky([(-.1, (60, 120, 150)), (.08, (24, 80, 110)), (.3, (8, 40, 70)), (.7, (2, 12, 28)), (1.1, (0, 2, 8))])
    rays(p, 300, -200, (150, 220, 240), n=6, spread=30, length=1800, width=50, a=.09, seed=31)
    p.ell(560, -30, 420, 70, (6, 18, 30), 220)          # the ship's hull seen from below
    deep_particles(p, 32)

def dark_far(p):        # the darknesses: almost black, faint particles
    p.sky([(-.1, (4, 10, 20)), (.4, (2, 6, 14)), (1.1, (0, 1, 4))])
    deep_particles(p, 41, (12, 40))
    p.glow(540, 760, 600, (40, 110, 140), .18, 1.4)

def remain_far(p):      # the deep: the fish far below, the sea floor, no light
    p.sky([(-.1, (8, 30, 56)), (.3, (4, 18, 38)), (.7, (2, 8, 18)), (1.1, (0, 2, 6))])
    deep_particles(p, 51, (20, 60))
    r = wave_ridge(-200, 1300, 1560, 40, 52, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (14, 30, 40), (2, 6, 10), 1500, 1900)
    for x in (160, 380, 820, 980):       # sea-grass on the floor
        for j in range(4):
            p.line([(x + j * 14, 1600), (x + j * 14 + 20 * math.sin(j), 1460 - j * 20)], (16, 50, 50), 5, 200)

def rescue_far(p):      # light breaking down through the water
    p.sky([(-.1, (150, 220, 230)), (.1, (60, 160, 190)), (.35, (16, 80, 120)), (.7, (6, 30, 56)), (1.1, (2, 10, 20))])
    rays(p, 540, -200, (220, 250, 255), n=10, spread=55, length=2200, width=80, a=.16, seed=61)
    p.glow(540, -50, 800, (230, 250, 255), .7, 1.4)
    deep_particles(p, 62, (40, 120))

def shore_sky(p):       # dawn over the open shore
    p.sky([(-.1, (60, 80, 130)), (.25, (150, 140, 170)), (.42, (250, 190, 150)), (.5, (255, 220, 170)), (1.1, (140, 110, 90))])
    p.glow(820, 900, 520, (255, 236, 200), .85, 1.6); sun(p, 820, 920, 64, (255, 246, 222))

def shore_land(p):
    sea(p, 930, (150, 170, 190), (70, 100, 130), 71, lines=(255, 240, 220))
    r = wave_ridge(-200, 1300, 1180, 50, 72, 3, 10)
    p.line(r, (255, 250, 240), 8, 200)                   # foam line
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (236, 206, 160), (150, 116, 80), 1160, 1900)
    rnd = random.Random(73)
    for _ in range(900):
        y = rnd.uniform(1180, 2000); r_ = rnd.uniform(.8, 2)
        p.ell(rnd.uniform(-80, 1160), y, r_, r_, (255, 236, 200), int(rnd.uniform(40, 120)))
    for x, y, rr in ((230, 1330, 34), (930, 1420, 26), (640, 1560, 18)):
        p.ell(x, y, rr * 1.5, rr * .7, (170, 140, 110)); p.ell(x - 4, y - 6, rr * 1.2, rr * .45, (210, 186, 150))   # shells / stones

def city_sky(p):        # morning over the city of a hundred thousand
    p.sky([(-.1, (40, 60, 110)), (.3, (110, 130, 180)), (.45, (240, 190, 160)), (.55, (255, 220, 170)), (1.1, (90, 80, 90))])
    p.glow(540, 960, 560, (255, 236, 200), .7, 1.6)

def city_far(p):
    mountains(p, 1020, 220, (120, 110, 140), 81, rim=(255, 220, 190))
    city(p, 1110, (70, 60, 86), 82, lights=None)

def city_near(p):
    city(p, 1240, (40, 34, 56), 83, lights=None)
    p.rect(-200, 1240, 1300, 2300, (40, 34, 56))
    r = wave_ridge(-200, 1300, 1420, 30, 84, 3, 10)
    p.grad_poly(r + [(1300, 2300), (-200, 2300)], (120, 100, 90), (50, 40, 44), 1400, 1900)

def lesson_sky(p):      # the calm sea surface at night, light rising from below
    p.sky([(-.1, (6, 10, 26)), (.35, (18, 32, 64)), (.55, (36, 64, 100)), (1.1, (4, 10, 22))])
    stars(p, 160, 91, 1000); moon(p, 880, 300, 50, crescent=True, col=MOON)

def lesson_sea(p):
    sea(p, 1120, (30, 70, 100), (2, 8, 18), 92, lines=(180, 230, 255))
    p.glow(540, 1500, 520, TEAL, .35, 1.5)

# ---------------------------------------------------------------- live effects
def fish_fx(img, tt, info, x0=1500, x1=-500, y=1150, s=1.0, col=(6, 18, 32, 255), rim=(40, 120, 150, 255), mouth=0.0, flip=True,
            dur=None, start=0.0, bob=18, blur=0):
    """The great fish gliding across the frame, tail swinging. Drawn every frame."""
    t = tt - info['start'] - start; dur = dur or max(1.0, info['end'] - info['start'] - start)
    f = clamp(t / dur); x = lerp(x0, x1, ease(f) * .6 + f * .4); yy = y + bob * math.sin(tt * .8)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    m = mouth(t) if callable(mouth) else mouth
    draw_fish(d, x, yy, s, col, flip=flip, mouth=m, tail=math.sin(tt * 2.4), rim=rim)
    if blur: lay = lay.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(lay)

def surface_fx(img, tt, info, y=0, col=(200, 240, 255)):
    """The wavy, bright underside of the sea surface."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(3):
        pts = [(x, y + 40 + k * 22 + 10 * math.sin(x / 70 + tt * (1.4 + k * .3) + k)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=col + (110 - k * 30,), width=5 - k)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))

def wave_fx(img, tt, info, y=1080, col=(200, 220, 255)):
    """Moving wave glints on the night sea."""
    d = ImageDraw.Draw(img); rnd = random.Random(4)
    for i in range(70):
        yy = y + (i / 70) ** 1.5 * 820; w = 30 + (yy - y) * .12
        x = (rnd.uniform(0, W) + tt * rnd.uniform(10, 30)) % (W + 200) - 100
        a = int(60 + 80 * (.5 + .5 * math.sin(tt * 2 + i)))
        d.line([(x, yy), (x + w, yy)], fill=col + (a,), width=2 + int((yy - y) / 300))

def rise_light_fx(img, tt, info, start=0.0):
    """On 'So We responded', the darkness lifts: a bright wash spreads down from the surface."""
    t = tt - info['start'] - start; q = ease(t / 2.2)
    if q <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(12):
        x = 540 + (i - 5.5) * 110 + 30 * math.sin(tt * .7 + i)
        d.polygon([(x - 30, -40), (x + 30, -40), (x + 120 + i * 6, H * q * 1.1), (x - 120 - i * 6, H * q * 1.1)], fill=(230, 250, 255, int(36 * q)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))

def vine_fx(img, tt, info, start=0.3, grow=4.5):
    """The gourd vine grows across the empty shore, leaf by leaf (37:146)."""
    t = tt - info['start'] - start; q = clamp(t / grow)
    if q <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(80 + 920 * f, 1370 - 200 * math.sin(f * math.pi) - 40 * math.sin(f * 9)) for f in np.linspace(0, 1, 60)]
    n = max(2, int(len(pts) * q))
    d.line(pts[:n], fill=(60, 110, 50, 255), width=10, joint='curve')
    rnd = random.Random(7)
    for i in range(0, n, 3):
        x, y = pts[i]; age = clamp((n - i) / 8)
        side = -1 if (i // 3) % 2 else 1; r = (34 + rnd.uniform(0, 26)) * ease(age)
        if r < 2: continue
        lx, ly = x + side * 12, y + side * (r * .9)
        d.line([(x, y), (lx, ly)], fill=(70, 120, 56, 255), width=4)
        gourd_leaf(d, lx, ly, r, rnd.uniform(-.6, .6), (74, 150, 70, 255), (150, 210, 120, 255))
        if i % 9 == 0 and r > 20:    # a curling tendril
            d.arc((x - 18, y - 40, x + 18, y - 4), 180, 470, fill=(110, 170, 80, 255), width=3)
    img.alpha_composite(lay)

def city_lights_fx(img, tt, info, start=0.4):
    """Window lights come on across the city, one by one: they believed (37:148)."""
    t = tt - info['start'] - start; d = ImageDraw.Draw(img); rnd = random.Random(12)
    for i in range(140):
        x, y = rnd.uniform(-20, W + 20), rnd.uniform(1010, 1400); on = clamp((t - i * .035) / .4)
        if on <= 0: continue
        a = int(230 * on); d.rectangle((x, y, x + 9, y + 15), fill=(255, 210, 130, a))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(lay); rnd = random.Random(12)
    for i in range(140):
        x, y = rnd.uniform(-20, W + 20), rnd.uniform(1010, 1400); on = clamp((t - i * .035) / .4)
        if on > 0: gd.ellipse((x - 20, y - 14, x + 30, y + 30), fill=(255, 200, 120, int(60 * on)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))

def pulse_fx(img, tt, info):
    """A faint teal glow that breathes in the dark, like a heartbeat."""
    k = .5 + .5 * math.sin(tt * 2.2); lay = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse((W // 8 - 110, 280 - 110, W // 8 + 110, 280 + 110), fill=(40, 140, 170, int(30 + 40 * k)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR))

# ---- colour grade + film grain
_GRAIN = None
def POST(img, tt):
    global _GRAIN
    if _GRAIN is None:
        rng = np.random.default_rng(5); _GRAIN = [rng.normal(0, 6, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(img.convert('RGB')).astype(np.float32) / 255.0
    lum = a.mean(2, keepdims=True)
    a = a + (lum - .5) * .08
    shadow = np.clip(.45 - lum, 0, .45) / .45; high = np.clip(lum - .55, 0, .45) / .45
    a = a + shadow * np.array([-.01, .01, .03]) + high * np.array([.025, .012, -.015])
    g = _GRAIN[int(tt * 24) % 6]; g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] / 255.0
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')

HOOK = dict(layers=[(hook_far, 0, 6), (hook_fg, 1, 14)], cam='hold', bloom=.7)

# ---------------------------------------------------------------- scenes
SCENES = [
    dict(**HOOK, fx=[(surface_fx, {}), (fish_fx, dict(x0=700, x1=-250, y=1180, s=1.15, start=0, dur=9)), 'bubbles'],
         title=dict(text='Swallowed in the dark.', plain=True, hold=3.2), no_caption=(0,),
         lines=['Swallowed by a fish, deep in the dark sea.', 'He said one sentence. You can say it too.']),
    dict(layers=[(harbor_sky, 0, 2), (harbor_town, .35, 1), (harbor_sea, .6), (harbor_ship, .8)], fx=['dust'], cam='right', bloom=.7,
         lines=['Yunus, peace be upon him, was a messenger of Allah.', 'He went off in anger, and ran to a loaded ship.']),
    dict(layers=[(night_sky, 0, 1), (night_sea, .6), (night_ship, .8)], fx=[(wave_fx, {}), 'twinkle'], cam='in', bloom=.65,
         lines=['On the ship, he drew lots,', 'and he was among the losers.']),
    dict(layers=[(swallow_far, 0, 2)], fx=[(surface_fx, dict(y=-20)), 'bubbles',
                                           (fish_fx, dict(x0=-450, x1=200, y=1100, s=1.4, flip=False, start=0, dur=2.6, mouth=lambda t: clamp(t / 1.0) * (1 - clamp((t - 1.6) / .6))))],
         cam='in', bloom=.6,
         verse=dict(key='37:142', ar=(0, 2), en='Then the fish swallowed him', line=0, ar_size=88, y=520),
         lines=['Then the fish swallowed him.']),
    dict(layers=[(dark_far, 0, 4)], fx=[(pulse_fx, {}), 'bubbles'], cam='in', bloom=.5, pause=.6,
         verse=dict(key='21:87', ar=(14, 23), en='There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers', line=1, ar_size=66, y=620),
         lines=['Within the darknesses, he called out:', 'There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers.']),
    dict(layers=[(remain_far, 0, 3)], fx=[(fish_fx, dict(x0=1300, x1=-300, y=1130, s=.9, col=(10, 30, 48, 255), rim=(60, 140, 170, 255), blur=1)), 'bubbles'],
         cam='down', bloom=.5,
         lines=['Had he not been of those who exalt Allah,', 'he would have remained inside its belly until the Day they are resurrected.']),
    dict(layers=[(rescue_far, 0, 3)], fx=[(rise_light_fx, dict(start=1.2)), (surface_fx, dict(y=-10)), 'bubbles', 'dust'], cam='up', bloom=.9,
         verse=dict(key='21:88', en='So We responded to him and saved him from the distress. And thus do We save the believers', line=1, y=600),
         lines=['And Allah answered him.', 'So We responded to him and saved him from the distress. And thus do We save the believers.']),
    dict(layers=[(shore_sky, 0, 2), (shore_land, .6)], fx=[(vine_fx, {}), 'dust'], cam='hold', bloom=.75,
         lines=['He was cast onto the open shore, ill,', 'and a gourd vine grew over him.']),
    dict(layers=[(city_sky, 0, 2), (city_far, .4, 1), (city_near, .8)], fx=[(city_lights_fx, {}), 'dust'], cam='in', bloom=.8,
         lines=['Then he was sent to a hundred thousand or more.', 'And they believed.']),
    dict(layers=[(lesson_sky, 0, 1), (lesson_sea, .6)], fx=[(wave_fx, dict(y=1120, col=(180, 230, 255))), 'twinkle'], cam='in', bloom=.7,
         lesson=dict(text='No darkness is too deep to call on Allah.', after=0, y=600, size=78), no_caption=(0,),
         lines=['No darkness is too deep to call on Allah.']),
    dict(**HOOK, fx=[(surface_fx, {}), (fish_fx, dict(x0=1500, x1=820, y=1180, s=1.15, start=0)), 'bubbles'],
         end=dict(after=0, line1='Share this with', line2='someone in a dark place'), no_caption=(0,),
         lines=['Share this with someone in a dark place. And follow for a new story every day.']),
]

PRON = {'Yunus': 'jˈuːnʊs', 'Quran': 'kʊɹˈɑːn', 'Allah': 'ɐlˈɑː'}

CAPTION = """Swallowed by a fish, deep in the dark sea. He said one sentence, and you can say it too. 🌊

Yunus (Jonah), peace be upon him, was one of the messengers (Quran 37:139). He went off in anger and ran to the laden ship (21:87, 37:140). He drew lots and was among the losers (37:141). "Then the fish swallowed him" (37:142).

"And he called out within the darknesses, 'There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers.'" (Quran 21:87)

"So We responded to him and saved him from the distress. And thus do We save the believers." (Quran 21:88)

He was sent to a hundred thousand or more, and they believed (37:147–148).

No darkness is too deep to call on Allah.

📖 Sources: Quran 37:139–148, 21:87–88 (Saheeh International)
Share this with someone who needs it. Follow for a new story every day.

#QuranicStories #ProphetYunus #IslamicReminder"""

FIRST_COMMENT = """When did you last call on Allah from a dark place? Keep his words close: "There is no deity except You; exalted are You. Indeed, I have been of the wrongdoers." 🤍

References: Quran, Surah As-Saffat 37:139–148 and Surah Al-Anbiya 21:87–88 (Saheeh International translation)."""
