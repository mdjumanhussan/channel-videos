"""Episode: how AI image generators (diffusion models) turn static into a picture.
Sources: IBM Think, 'What are diffusion models?' (Bergmann and Stryker, 21 Aug 2024): forward diffusion turns a training
image into pure (gaussian) noise and involves no machine learning; the model learns to predict the noise and remove a
fraction of it at each step; a trained model generates by denoising 'a random initial sample of pure noise'; text-to-image
pairs diffusion with a language model and CLIP-style text embeddings; latent diffusion (Stable Diffusion) works in a
lower-dimensional latent space; Stable Diffusion, DALL-E 2 and later, Midjourney and Imagen listed as text-to-image models.
Hugging Face, 'Stable Diffusion with Diffusers' (22 Aug 2022): VAE + U-Net + CLIP text encoder; 3x512x512 image <-> 4x64x64
latent (factor 8 each way); default 50 denoising steps, 15 steps visibly worse; generation starts from random latent noise;
a fixed seed gives the same image every time, no seed gives a different image each run; trained on a LAION-5B subset.
Ho, Jain and Abbeel 2020, 'Denoising Diffusion Probabilistic Models' (arXiv 2006.11239). Radford et al. 2021, CLIP (ICML):
'a dataset of 400 million (image, text) pairs collected from the internet'.
Not claimed: that every AI image maker uses diffusion (some do not), or that outputs can never resemble training images.
All pictures on screen are simple drawings, labelled 'Illustration' where they stand for a real model's output."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *
from PIL import ImageFilter

SHORT_TITLE = 'How AI Turns Static Into a Picture'
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = 'How does static become a picture?'      # 33 chars
HITS = [(0, 1, 0.0), (4, 2, 0.0), (5, 3, 0.0)]          # "pure static", fifty steps, words steer
THUMB = ['HOW AI TURNS', 'STATIC INTO', 'A PICTURE']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 2): 0.6, (6, 0): 3.2}
QZ = 5.4                                                # length of the quiz line (set from tl.json after audio)

# Colour code: NOISE pink, WORDS cyan, STEPS yellow, training green, apple red.
NOISE, WORDS, STEP, TRAIN = PK, CY, YE, GR
RED = (240, 72, 72); QUIZ = (48, 26, 60); DARK = (8, 10, 22)

# ---------- pictures (drawn here, then shrunk to a 64x64 grid like a real latent) ----------
R = 64
def _shrink(im, r): return np.asarray(im.resize((r, r), Image.LANCZOS), np.float32) / 255.0

def make_apple(r=R, dx=0.0, leaf=1, col=(214, 38, 44)):
    s = 256; im = Image.new('RGB', (s, s), (46, 34, 70)); d = ImageDraw.Draw(im)
    d.rectangle((0, int(s * .70), s, s), fill=(150, 98, 58))
    d.rectangle((0, int(s * .70), s, int(s * .73)), fill=(180, 125, 80))
    cx, cy, rr = s * (.5 + dx), s * .52, s * .24
    d.ellipse((cx - rr * 1.05, cy - rr, cx + rr * 1.05, cy + rr), fill=col)
    d.ellipse((cx - rr * .6, cy - rr * .6, cx - rr * .15, cy - rr * .2), fill=tuple(min(255, v + 70) for v in col))
    d.line((cx, cy - rr * .85, cx + rr * .1, cy - rr * 1.35), fill=(90, 60, 30), width=10)
    lx = cx + leaf * rr * .45
    d.ellipse((lx - rr * .3, cy - rr * 1.35, lx + rr * .3, cy - rr * 1.05), fill=(70, 170, 70))
    return _shrink(im, r)

def make_sunset(r=R):
    s = 256; im = Image.new('RGB', (s, s)); d = ImageDraw.Draw(im)
    for y in range(s):
        u = min(1, y / (s * .6))
        d.line((0, y, s, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((80, 46, 120), (250, 150, 70))))
    d.ellipse((s * .36, s * .44, s * .64, s * .72), fill=(255, 215, 90))
    d.rectangle((0, int(s * .62), s, s), fill=(28, 46, 96))
    for k in range(6):
        y = s * .66 + k * 14; w = 50 - k * 6
        d.line((s / 2 - w, y, s / 2 + w, y), fill=(240, 150, 80), width=5)
    return _shrink(im, r)

def make_house(r=R):
    s = 256; im = Image.new('RGB', (s, s), (110, 180, 240)); d = ImageDraw.Draw(im)
    d.rectangle((0, int(s * .72), s, s), fill=(70, 160, 80))
    d.rectangle((s * .3, s * .45, s * .7, s * .74), fill=(240, 230, 210))
    d.polygon([(s * .24, s * .47), (s * .5, s * .22), (s * .76, s * .47)], fill=(200, 60, 50))
    d.rectangle((s * .45, s * .58, s * .55, s * .74), fill=(110, 70, 40))
    return _shrink(im, r)

def make_noise(seed, r=R):
    rng = np.random.default_rng(seed)
    g = rng.random((r, r, 1)).astype(np.float32)
    return np.clip(g * .9 + .05 + rng.normal(0, .07, (r, r, 3)), 0, 1).astype(np.float32)

APPLE, APPLE2 = make_apple(), make_apple(dx=-.16, leaf=-1, col=(185, 22, 58))
SUNSET, HOUSE = make_sunset(), make_house()
APPLE_BIG = make_apple(256)
EPS = [make_noise(s) for s in range(1, 9)]

def noisy(img, n, eps):
    """Mix a picture with noise. n = 1: pure static; the picture is also blurred, so detail arrives last."""
    n = clamp(n)
    if n > .02:
        rad = 7.0 * n * img.shape[0] / R
        im = Image.fromarray((img * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rad))
        img = np.asarray(im, np.float32) / 255.0
    return (1 - n) * img + n * eps

def rough(img, eps):
    """Too few steps: soft, smeared and a little grainy (not pure static)."""
    im = Image.fromarray((img * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))
    return .85 * np.asarray(im, np.float32) / 255.0 + .15 * eps

def flick(t): return EPS[int(t * 12) % len(EPS)]

def panel(c, x, y, size, arr, a=1.0, outline=None, ow=5, bg=BG):
    """Paste a pixel picture centred on (x, y)."""
    if a <= .01: return
    k = c.k; px = int(size * k); x0, y0 = int((x - size / 2) * k), int((y - size / 2) * k)
    im = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).resize((px, px), Image.NEAREST)
    if a < .99: im = Image.blend(c.img.crop((x0, y0, x0 + px, y0 + px)), im, a)
    c.img.paste(im, (x0, y0))
    if outline: c.rr(x - size / 2 - 4, y - size / 2 - 4, x + size / 2 + 4, y + size / 2 + 4, 10, None, a, outline=outline, ow=ow, bg=bg)

# ---------- text helpers ----------
hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def headline(c, parts, a, size=74, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def heads(c, T, items, size=74):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def prompt_box(c, x, y, txt, a, w=760, size=38, bg=BG):
    if a <= .01: return
    c.rr(x - w / 2, y - 40, x + w / 2, y + 40, 40, CARD, a, outline=WORDS, ow=3, bg=bg)
    c.text(x - w / 2 + 34, y, txt, size, INK, a, 'lm', 'Medium', bg=CARD)
    c.rr(x + w / 2 - 70, y - 26, x + w / 2 - 18, y + 26, 26, WORDS, a, bg=CARD)
    c.arrow(x + w / 2 - 58, y, x + w / 2 - 30, y, DARK, 5, a, 10)

def illus(c, x, y, a): c.text(x, y, 'Illustration', 24, DIM, a, w='Medium')

# ---------- scenes ----------
def s_hook(c, T, t):
    """Prompt typed; a finished apple flashes up; then it's static; then static -> ? -> apple."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Type: ', INK), ('"a red apple on a table"', WORDS)],
                 [('It starts as ', INK), ('pure static', NOISE)],
                 [('How does ', INK), ('static', NOISE), (' become an ', INK), ('apple', RED), ('?', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    prompt_box(c, 960, 300, typed('a red apple on a table', T(0) / 1.6), a0 * (1 - m2))
    if m2 < .01:
        done = fd(T(0), 2.4, .5) * (1 - m1)
        arr = noisy(APPLE, 1 - done, flick(t)) if m1 < .01 else flick(t)
        panel(c, 960, 620, 420, arr, a0 * fd(T(0), 1.6), outline=NOISE if m1 > .5 else DIM)
        if m1 > .01: c.text(1300, 620, 'no signal', 36, NOISE, m1, 'lm', 'Bold')
    else:
        panel(c, 560, 560, 400, flick(t), m2, outline=NOISE)
        c.arrow(800, 560, 1080, 560, INK, 8, m2, 26)
        panel(c, 1340, 560, 400, APPLE, m2 * fd(T(2), .4) * .35, outline=RED)
        c.text(1340, 560, '?', 200, INK, m2 * fd(T(2), .4) * (.7 + .3 * math.sin(t * 4)), w='Bold')

def s_copy(c, T, t):
    """Search-and-paste guess crossed out; then diffusion: noise cleaned step by step."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Does it ', INK), ('search', PK), (' for a photo?', INK)],
                 [("It doesn't. It uses ", INK), ('diffusion', STEP)],
                 [('It ', INK), ('cleans away noise', STEP), (', step by step', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    lx = 960 - 420 * m1
    for k in range(3):                                   # a pile of photos with a magnifier
        panel(c, lx - 90 + k * 90, 560 - 40 * k, 260, [APPLE2, SUNSET, APPLE][k], a0 * (1 - .5 * m1), outline=DIM)
    c.circ(lx + 190, 420, 70, None, a0 * (1 - .5 * m1), outline=INK, ow=10)
    c.line([(lx + 240, 470), (lx + 310, 540)], INK, 16, a0 * (1 - .5 * m1))
    c.text(lx, 800, 'find a photo and paste it?', 34, DIM, a0 * (1 - m1), w='Medium')
    if m1 > .01:
        c.cross(lx + 40, 540, 300, PK, m1 * fd(T(1), .3))
        x2 = 1320
        p = (t * .25) % 1.4
        panel(c, x2, 560, 400, noisy(APPLE, 1 - clamp(p), EPS[0]), m1, outline=STEP)
        tag(c, x2, 830, 'a new picture, built from noise', STEP, m2, size=32)

def s_addnoise(c, T, t):
    """Training: a sunset photo, then more and more noise until it's static."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Training: take a ', INK), ('real photo', TRAIN)],
                 [('Add ', INK), ('noise', NOISE), ('. More. More.', INK)],
                 [('Like a window ', INK), ('fogging up', NOISE)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    xs = (300, 740, 1180, 1620); ns = (0, .35, .7, 1.0)
    for k, (x, n) in enumerate(zip(xs, ns)):
        a = a0 if k == 0 else m1 * fd(T(1), .4 + (k - 1) * .9)
        panel(c, x, 540, 320, noisy(SUNSET, n, EPS[1]), a, outline=TRAIN if k == 0 else NOISE)
        c.text(x, 750, ('real photo', 'a little noise', 'more noise', 'pure static')[k], 32, TRAIN if k == 0 else NOISE, a, w='Bold')
        if k: c.arrow(x - 210, 540, x - 170, 540, INK, 6, a, 16)
    c.text(960, 840, 'this part needs no learning: it just adds noise', 30, DIM, m2, w='Medium')

def s_spot(c, T, t):
    """Noisy photo - AI's guess of the noise = a cleaner photo. Then lots of practice."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('One job: ', INK), ('guess the noise', NOISE)],
                 [('Take the guess away: ', INK), ('cleaner', TRAIN)],
                 [('Practise on a ', INK), ('huge number', TRAIN), (' of pictures', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    eps = EPS[2]
    if m2 < .01:
        panel(c, 380, 540, 340, noisy(SUNSET, .55, eps), a0, outline=DIM)
        c.text(380, 750, 'noisy photo', 32, INK, a0, w='Bold')
        c.text(670, 540, '−', 110, INK, a0, w='Bold')
        if m1 < .01:
            c.rr(790, 370, 1130, 710, 20, CARD, a0 * fd(T(0), .8), outline=NOISE, ow=4)
            c.text(960, 540, '?', 160, NOISE, a0 * fd(T(0), .8) * (.7 + .3 * math.sin(t * 4)), w='Bold')
        else:
            panel(c, 960, 540, 340, eps * .9 + .05, m1, outline=NOISE)
        c.text(960, 750, "AI's guess of the noise", 32, NOISE, a0 * fd(T(0), .8), w='Bold')
        c.text(1250, 540, '=', 110, INK, m1, w='Bold')
        panel(c, 1540, 540, 340, noisy(SUNSET, .3, eps), m1 * fd(T(1), .6), outline=TRAIN)
        c.text(1540, 750, 'a bit cleaner', 32, TRAIN, m1 * fd(T(1), .6), w='Bold')
    else:
        pics = (SUNSET, APPLE, HOUSE, APPLE2)
        nshow = int(4 + 40 * fd(T(2), .2, 4.0))
        for i in range(nshow):
            r, k = divmod(i, 11)
            x, y = 260 + k * 140, 330 + r * 140
            if y > 640: break
            panel(c, x, y, 120, noisy(pics[i % 4], .25 + .5 * ((i * 37) % 10) / 10, EPS[i % 8]), m2 * .9, outline=None)
        tag(c, 960, 760, 'like spotting typos after thousands of pages', TRAIN, hl(3), size=34)

def s_make(c, T, t):
    """Generation: pure static, then 50 small cleanup steps; blobs -> shapes -> detail."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Now flip it: start with ', INK), ('pure static', NOISE)],
                 [('Guess the noise. ', INK), ('Remove a little.', STEP), (' Repeat.', INK)],
                 [('About ', INK), ('50 small steps', STEP)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    steps = 0 if m1 < .01 else 8 * fd(T(1), .5, 3.5) + 42 * fd(T(2), .3, 6.5)
    k = int(steps); n = 1 - (k / 50) ** .85
    arr = flick(t) if k == 0 else noisy(APPLE, n, EPS[0])
    panel(c, 640, 540, 480, arr, a0, outline=STEP if k else NOISE)
    if m1 < .01:
        tag(c, 640, 840, 'no apple hidden in it: just random dots', NOISE, a0 * fd(T(0), 1.5), size=30)
    x0 = 1060
    c.text(x0, 380, f'step {k} / 50', 64, STEP, m1, 'lm', 'Bold')
    c.rr(x0, 450, x0 + 640, 480, 15, CARD, m1, outline=DIM, ow=2)
    if k: c.rr(x0, 450, x0 + 640 * k / 50, 480, 15, STEP, m1, bg=CARD)
    for j, (lab, at) in enumerate((('blobs', 4), ('shapes', 16), ('fine detail', 36))):
        on = m2 * (1.0 if k >= at else .3)
        c.text(x0 + 10, 570 + j * 80, ('1. ', '2. ', '3. ')[j] + lab, 44, STEP if k >= at else DIM, on, 'lm', 'Bold')
    c.text(640, 815, 'Illustration', 24, DIM, m1 * fd(T(1), 1.0), w='Medium')

def s_words(c, T, t):
    """Static could be anything; the prompt is read by CLIP; words steer each step towards an apple."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Static could become ', INK), ('anything', NOISE)],
                 [('A separate part ', INK), ('reads your prompt', WORDS)],
                 [('CLIP', WORDS), (' reads your words', INK)],
                 [('Your words ', WORDS), ('steer every step', STEP)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    if m1 < .01:
        panel(c, 520, 540, 360, flick(t), a0, outline=NOISE)
        for j, pic in enumerate((APPLE, SUNSET, HOUSE)):
            y = 330 + j * 210; a = a0 * fd(T(0), .5 + j * .3)
            c.arrow(730, 540, 1110, y, DIM, 5, a, 18)
            panel(c, 1240, y, 180, pic, a * .8, outline=DIM)
        c.text(1500, 540, '...?', 80, INK, a0 * fd(T(0), 1.4), 'lm', 'Bold')
        return
    m3, m4 = hl(3), hl(4)
    if m3 < .01:
        prompt_box(c, 960, 320, 'a red apple on a table', m1)
        c.arrow(960, 370, 960, 450, WORDS, 6, m2, 18)
        tag(c, 960, 500, 'CLIP: learned from about 400 million pictures paired with text', WORDS, m2, size=32)
        for j, (pic, cap) in enumerate(((APPLE2, 'an apple'), (SUNSET, 'sunset at sea'), (HOUSE, 'a small house'))):
            x = 600 + j * 360; a = m2 * fd(T(2), 1.0 + j * .4)
            panel(c, x, 680, 150, pic, a, outline=DIM)
            c.text(x, 790, '"' + cap + '"', 28, WORDS, a, w='Medium')
        return
    k = 50 * fd(T(3), .4, 7.0)
    panel(c, 1180, 560, 440, noisy(APPLE, 1 - (k / 50) ** .85, EPS[0]), m3, outline=STEP)
    for j, w in enumerate(('red', 'apple', 'table')):
        y = 400 + j * 150; a = m3 * fd(T(3), .2 + j * .3)
        tag(c, 470, y, w, WORDS, a, size=44)
        c.arrow(580, y, 940, 560 + (j - 1) * 90, WORDS, 5, a, 18)
    tag(c, 960, 850, 'a sculptor with a note: remove what does not fit', STEP, m4, size=30)

def s_quiz(c, T, t):
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Same words twice: ', INK), ('same picture?', WORDS)], 1, size=70, bg=QUIZ)
    for j, x in enumerate((560, 1360)):
        a = fd(t, .2 + j * .3)
        prompt_box(c, x, 330, 'a red apple on a table', a, w=640, size=32, bg=QUIZ)
        c.rr(x - 180, 420, x + 180, 780, 20, CARD, a, outline=DIM, ow=3, bg=QUIZ)
        c.text(x, 600, '?', 140, WORDS, a * (.6 + .4 * math.sin(t * 4 + j)), w='Bold', bg=CARD)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_answer(c, T, t):
    """Different static -> different apples. Same seed -> same picture."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Usually ', INK), ('not', PK), (': different static each time', INK)],
                 [('Same ', INK), ('seed', STEP), (' + same settings = ', INK), ('same picture', TRAIN)]])
    m1 = hl(1)
    a0 = fd(T(0), 0, .4)
    for j, x in enumerate((560, 1360)):
        if m1 < .01:
            eps, tgt = (EPS[3], APPLE) if j == 0 else (EPS[5], APPLE2)
            p = fd(T(0), .6, 2.6)
            tg = 'static A' if j == 0 else 'static B'
        else:
            eps, tgt, p, tg = EPS[3], APPLE, fd(T(1), 1.2, 2.4), 'seed 42'
        panel(c, x, 520, 360, noisy(tgt, 1 - p, eps), a0, outline=STEP if m1 > .01 else NOISE)
        tag(c, x, 770, tg, STEP if m1 > .01 else NOISE, a0, size=34)
    if m1 < .01:
        c.text(960, 520, '≠', 120, PK, a0 * fd(T(0), 2.8), w='Bold')
    else:
        c.text(960, 520, '=', 120, TRAIN, m1 * fd(T(1), 2.6), w='Bold')
    illus(c, 960, 860, a0)

def s_steps(c, T, t):
    """15 steps vs 50 steps (illustration); then the small 64x64 working picture blown up to 512x512."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Why so ', INK), ('many steps', STEP), ('?', INK)],
                 [('15 steps', PK), (': visibly worse than ', INK), ('50', STEP)],
                 [('It works ', INK), ('small', CY), (', then scales up', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .4)
    if m2 < .01:
        for j, (lab, n, col) in enumerate((('15 steps', .38, PK), ('50 steps', 0.0, STEP))):
            x = 620 + j * 680; a = a0 if j else a0 * (1 - .3 * m1)
            panel(c, x, 520, 380, rough(APPLE, EPS[4]) if n else APPLE, a, outline=col)
            c.text(x, 760, lab, 44, col, a * (1 if m1 > .01 else .5), w='Bold')
        illus(c, 960, 850, m1)
        return
    panel(c, 420, 540, 130, APPLE, m2, outline=CY)
    c.text(420, 660, '64 × 64', 40, CY, m2, w='Bold')
    c.text(420, 710, 'a small, squashed version', 26, DIM, m2, w='Medium')
    illus(c, 960, 860, m2)
    c.arrow(560, 540, 900, 540, INK, 8, m2 * fd(T(2), .6), 26)
    c.text(730, 490, '×8 each way', 30, INK, m2 * fd(T(2), .6), w='Bold')
    panel(c, 1240, 540, 460, APPLE_BIG, m2 * fd(T(2), 1.0), outline=STEP)
    c.text(1240, 820, '512 × 512', 40, STEP, m2 * fd(T(2), 1.0), w='Bold')

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Training:', 'it learns to', 'spot the noise', TRAIN),
            (2, 'Making:', 'start from static,', 'remove noise in steps', STEP),
            (3, 'Your words', 'steer', 'every step', WORDS))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            panel(c, x, 470 + dy, 200, noisy(SUNSET, .5, EPS[2]), a, bg=CARD)
        elif ln == 2:
            panel(c, x - 115, 470 + dy, 160, EPS[0], a, bg=CARD)
            c.arrow(x - 25, 470 + dy, x + 25, 470 + dy, INK, 5, a, 14)
            panel(c, x + 115, 470 + dy, 160, APPLE, a, bg=CARD)
        else:
            c.rr(x - 200, 430 + dy, x + 200, 510 + dy, 40, BG, a, outline=WORDS, ow=3, bg=CARD)
            c.text(x, 470 + dy, '"a red apple"', 36, INK, a, w='Medium', bg=BG)
        c.text(x, 640 + dy, l1, 38, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 36, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 36, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """One picture: static on the left melting into an apple on the right."""
    u = np.linspace(0, 1, R)[None, :, None]
    mask = np.clip((u - .3) / .4, 0, 1)
    arr = EPS[0] * (1 - mask) + APPLE * mask
    panel(c, 1540, 470, 560, arr, outline=YE, ow=8)

SCENES = [
 ('STATIC TO PICTURE', ["Type, a red apple on a table, and seconds later, an AI draws it.",
                        "But that picture didn't start as a sketch. It started as pure static, like an old TV with no signal.",
                        "So how does static turn into an apple?"], s_hook),
 ('NOT COPY AND PASTE', ["You might guess it searches for a matching photo and pastes it in.",
                         "It doesn't. Many image makers, like Stable Diffusion and Midjourney, use a method called diffusion.",
                         "It builds a new picture by cleaning away noise, one small step at a time."], s_copy),
 ('TRAINING: ADD NOISE', ["It starts with training. Take a real photo, say a sunset over the sea.",
                          "Sprinkle on a little random noise. Then more. And more. Until it's nothing but static.",
                          "Like a window slowly fogging up, until you can't see through it at all."], s_addnoise),
 ('TRAINING: SPOT THE NOISE', ["Now the AI gets a noisy photo, and one job: guess which part is the noise.",
                               "Take its guess away, and you get a slightly cleaner photo.",
                               "After practising on a huge number of pictures, it gets very good at this.",
                               "Like spotting typos after reading thousands of pages."], s_spot),
 ('MAKING A PICTURE', ["Now flip it around. Start with pure static. There's no apple hidden in it. Just random dots.",
                       "The AI guesses the noise, and takes a little away. Then it does it again.",
                       "Stable Diffusion takes about fifty small steps by default. First blobs, then shapes, then fine detail."], s_make),
 ('YOUR WORDS STEER IT', ["But static could become anything. Your words steer it.",
                          "A separate part reads your prompt.",
                          "Stable Diffusion uses one called CLIP. It learned from about four hundred million pictures paired with text.",
                          "At every step, the cleanup leans toward what matches your words.",
                          "Like a sculptor holding a note that says apple. Every chip removes what doesn't fit."], s_words),
 ('QUICK QUESTION', ["Quick question. Type the exact same words twice. Do you get the same picture?"], s_quiz),
 ('THE ANSWER', ["Usually not. Each try starts from different random static, so you get a different apple.",
                 "But start from the same static, called the same seed, with the same settings, and you get the same picture again."], s_answer),
 ('WHY SO MANY STEPS', ["So why so many steps? Because cutting corners shows.",
                        "In a Stable Diffusion guide, fifteen steps gave visibly worse pictures than fifty.",
                        "And to save time, it works on a small, squashed version of the picture, sixty four by sixty four, then scales it up to full size."], s_steps),
 ('RECAP', ["Three things to remember.",
            "One: in training, the AI learns to spot the noise in pictures.",
            "Two: to make a picture, it starts from static and removes noise in small steps.",
            "Three: your words steer every step.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: prompt typed, apple flashes; then (line 1 timing) static and '?'."""
    s_hook(c, T, t)

def short_train(c, T, t):
    """Line 0: adding noise (s_addnoise line 1); line 1: noisy - guess = cleaner (s_spot line 1)."""
    if T(1) < 0:
        s_addnoise(c, lambda i: (T(0) + 2 if i == 0 else (T(0) if i == 1 else -99)), t)
    else:
        s_spot(c, lambda i: (T(1) + 2 if i == 0 else (T(1) if i == 1 else -99)), t)

def short_make(c, T, t):
    """Line 0: static -> 50 steps (s_make); line 1: words steer (s_words line 2)."""
    if T(1) < 0:
        s_make(c, lambda i: (T(0) + 4 if i == 0 else (T(0) if i == 1 else (T(0) - 1.5 if i == 2 else -99))), t)
    else:
        s_words(c, lambda i: (T(1) + 9 if i in (0, 1, 2) else (T(1) * 2.6 if i == 3 else -99)), t)

SHORT_SCENES = [
 ('THE QUESTION', ["Type, a red apple, and an AI draws it in seconds.",
                   "But that picture didn't start as a sketch. It started as pure static.",
                   "So how does static become an apple?"], short_q),
 ('TRAINING', ["First, training. It takes real photos and adds more and more noise, until they're just static.",
               "Then it practises one job: guess which part is the noise, and take it away."], short_train),
 ('MAKING IT', ["To make your picture, it starts from fresh static, removes a little noise, and repeats, about fifty times. Blobs, then shapes, then detail.",
                "Your words steer every step toward an apple."], short_make),
 ('SO', ["So it doesn't find a photo and paste it in.",
         "It cleans static into a brand new picture, one small step at a time."],
  card("It doesn't find a photo.", 'It cleans static into one.', size=80)),
]
SHORT_HITS = [(3, 1, 0.0)]
