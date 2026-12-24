"""Episode: why voice typing mishears you, and how speech recognition works (sound -> spectrogram -> neural network -> context).
Sources: Wikipedia 'Speech segmentation' (in normal speech many consecutive words are said with no pauses between them;
'How to wreck a nice beach' sounds very similar to 'How to recognize speech'). Radford et al. 2022, 'Robust Speech
Recognition via Large-Scale Weak Supervision' (OpenAI Whisper; arXiv 2212.04356): 680,000 hours of labelled audio; all
audio re-sampled to 16,000 Hz; 80-channel log-Mel spectrogram on 25 ms windows with a 10 ms stride (100 slices a second);
the decoder predicts text tokens; log WER strongly correlated with log training data per language (r^2 = 0.83); all models
degrade as additive noise increases (section 3.7). Microsoft Research blog, 20 Aug 2017 'Microsoft researchers achieve new
conversational speech recognition milestone' (5.1 percent word error rate on Switchboard telephone conversations, equal to
the 5.1 percent measured for a multi-transcriber human process; the language model uses the dialog history as context).
Our arithmetic: 680,000 h / 8,766 h a year = 77.6 years. The spectrogram, the context bars, the misheard-name example and
the data-vs-errors curve are drawn for teaching and labelled Illustrative on screen."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Why Voice Typing Mishears You"
VOICE, SPEED = 'am_michael', 0.92
SHORT_HOOK = "How does your phone know what you said?"   # 39 chars
HITS = [(0, 1, 0.0), (5, 3, 0.0)]                        # 'same sounds'; 'the sentence that fits wins'
THUMB = ['WHY YOUR PHONE', 'MISHEARS YOU']
THUMB_COLS = [INK, PK]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.4, (0, 1): 0.5, (2, 2): 0.5, (5, 2): 0.6, (7, 1): 1.4}
SHORT_PAUSES = {(0, 0): 0.3}

# Colour code: sound / waveform = CY; the network = PU; right words = GR; wrong words / errors = PK; numbers to notice = YE.
QUIZ_BG = (52, 26, 58); PHONE = (34, 40, 78); SCREEN = (10, 14, 30); HEAT_LO = (24, 30, 70)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=64, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=64, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def pill(c, x, y, txt, col, a, size=30, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 46
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def poly(c, pts, col, a=1.0, bg=BG):
    if a <= .01: return
    c.d.polygon([(x * c.k, y * c.k) for x, y in pts], fill=mix(col, a, bg))

def illus(c, x, y, a, anchor='rm', bg=BG):
    c.text(x, y, 'Illustrative', 22, DIM, a, anchor, w='Medium', bg=bg)

# ---------- shapes ----------
def speech(x):
    """A speech-like signal value at position x (0..1): syllable envelope that never drops to silence."""
    env = .45 + .55 * abs(math.sin(x * math.pi * 7.3)) ** .6
    return env * (math.sin(x * 120) * .6 + math.sin(x * 250 + 1.3) * .3 + math.sin(x * 47 + .4) * .25)

def wave(c, x0, x1, y, amp, col, a, bg=BG, t=0.0, p=1.0, w=3, flat=0.0):
    """Waveform drawn from x0 to x0 + (x1 - x0) * p. flat > 0 adds true silences (for contrast only)."""
    if a <= .01 or p <= .01: return
    n = int((x1 - x0) / 2)
    pts = []
    for i in range(int(n * p) + 1):
        u = i / n
        v = speech(u + t * .02)
        pts.append((x0 + (x1 - x0) * u, y - amp * v))
    if len(pts) > 1: c.line(pts, col, w, a, bg)

def bubble(c, x, y, txt, col, a, size=40, bg=BG, tail=1):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 60; h = size * 1.9
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, CARD, a, outline=col, ow=4, bg=bg)
    tx = x - w * .25 * tail
    poly(c, [(tx - 16, y + h / 2 - 3), (tx + 18, y + h / 2 - 3), (tx - 22 * tail, y + h / 2 + 30)], col, a, bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def phone(c, x, y, w, h, a, bg=BG, screen=SCREEN):
    """Phone centred on (x, y). Returns the screen box."""
    if a <= .01: return (x - w / 2 + 14, y - h / 2 + 30, x + w / 2 - 14, y + h / 2 - 30)
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30, PHONE, a, outline=(90, 100, 150), ow=4, bg=bg)
    c.rr(x - w / 2 + 14, y - h / 2 + 30, x + w / 2 - 14, y + h / 2 - 30, 14, screen, a, bg=PHONE)
    c.circ(x, y + h / 2 - 15, 6, (90, 100, 150), a, bg=PHONE)
    return (x - w / 2 + 14, y - h / 2 + 30, x + w / 2 - 14, y + h / 2 - 30)

def head_icon(c, x, y, col, a, bg=BG, r=70):
    if a <= .01: return
    c.circ(x, y, r, col, a, bg=bg)
    c.rr(x - r * 1.3, y + r * 1.1, x + r * 1.3, y + r * 2.6, r * .7, col, a, bg=bg)

def chip(c, x, y, a, bg=BG, s=90):
    if a <= .01: return
    for k in range(5):
        o = -s * .7 + k * s * .35
        for dx, dy in ((o, -s - 22), (o, s + 22)):
            c.line([(x + dx, y + dy * .82), (x + dx, y + dy)], DIM, 6, a, bg)
        for dx, dy in ((-s - 22, o), (s + 22, o)):
            c.line([(x + dx * .82, y + dy), (x + dx, y + dy)], DIM, 6, a, bg)
    c.rr(x - s, y - s, x + s, y + s, 18, PHONE, a, outline=PU, ow=5, bg=bg)
    c.text(x, y, 'AI', 64, PU, a, w='Bold', bg=PHONE)

SEGS = [(0, .07, 'sil'), (.07, .2, 'ah'), (.2, .3, 's'), (.3, .44, 'ee'), (.44, .5, 'sil'),
        (.5, .58, 'k'), (.58, .72, 's'), (.72, .88, 'ah'), (.88, 1, 'sil')]

def energy(u, r):
    """Illustrative spectrogram energy at time u (0..1) and pitch row r (0 = low, 1 = high)."""
    kind = next(k for a0, a1, k in SEGS if a0 <= u <= a1 + 1e-9)
    j = math.sin(u * 91 + r * 37) * .5 + .5
    if kind == 'sil': return .04 + .04 * j
    if kind == 's': return clamp(.15 + 1.0 * fd(r, .5, .3) * (.6 + .4 * j))
    if kind == 'k': return clamp(.25 + .4 * j * (1 - abs(r - .45)))
    f1, f2, f3 = (.12, .38, .62) if kind == 'ah' else (.07, .55, .72)
    g = lambda f, wdt: math.exp(-((r - f) / wdt) ** 2)
    return clamp(.08 + .95 * g(f1, .06) + .8 * g(f2, .06) + .45 * g(f3, .05) + .06 * j)

def heat(e):
    if e < .5: return mix(CY, e * 2, HEAT_LO)
    return mix(YE, (e - .5) * 2, CY)

def spectro(c, x0, y0, x1, y1, a, p=1.0, cols=48, rows=16, noise=0.0, t=0.0, bg=BG):
    if a <= .01: return
    c.rr(x0 - 8, y0 - 8, x1 + 8, y1 + 8, 10, HEAT_LO, a, bg=bg)
    cw, rh = (x1 - x0) / cols, (y1 - y0) / rows
    for ci in range(int(cols * clamp(p) + .999)):
        u = (ci + .5) / cols
        for ri in range(rows):
            r = (ri + .5) / rows
            e = energy(u, r)
            if noise > 0:
                e = clamp(e + noise * (.55 + .45 * math.sin(ci * 12.9 + ri * 78.2 + t * 5)) * .8)
            c.d.rectangle(((x0 + ci * cw + 1) * c.k, (y1 - (ri + 1) * rh + 1) * c.k, (x0 + (ci + 1) * cw - 1) * c.k, (y1 - ri * rh - 1) * c.k),
                          fill=mix(heat(e), a, bg))

def net(c, x0, x1, y, a, t, bg=BG, h=300):
    """Three-layer network between x0 and x1, centred at y. Nodes pulse left to right."""
    if a <= .01: return
    layers = [5, 6, 5]
    xs = [x0 + (x1 - x0) * k / 2 for k in range(3)]
    pos = [[(xs[l], y - h / 2 + h * (i + .5) / n) for i in range(n)] for l, n in enumerate(layers)]
    for l in range(2):
        for p0 in pos[l]:
            for p1 in pos[l + 1]: c.line([p0, p1], mix(PU, .35, bg), 2, a, bg)
    for l in range(3):
        for i, (px, py) in enumerate(pos[l]):
            glow = .5 + .5 * math.sin(t * 4 - l * 1.4 + i * .7)
            c.circ(px, py, 18, mix(PU, .5 + .5 * glow, CARD), a, bg=bg)

# ---------- scenes ----------
def s_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Say it fast: two sentences, ', INK), ('one sound', YE)],
                 [('Your phone hears the ', INK), ('same sounds', YE)],
                 [('So how does it ', INK), ('pick the words', CY), ('?', INK)]])
    m1, m2 = hl(1), hl(2)
    a1 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    a2 = fd(T(0), 2.4, .4) if T(0) > -.1 else 1.0
    lx, rx = 560, 1360
    bubble(c, lx, 330, 'how to recognise speech', GR, a1, 40)
    bubble(c, rx, 330, 'how to wreck a nice beach', PK, a2, 40)
    wave(c, lx - 260, lx + 260, 520, 80, CY, a1, t=t, p=fd(T(0), .2, 1.6) if T(0) > -.1 else 1)
    wave(c, rx - 260, rx + 260, 520, 80, CY, a2, t=t, p=fd(T(0), 2.6, 1.6) if T(0) > -.1 else 1)
    if m1 > .01:
        c.text(960, 520, '=', 120, YE, m1, w='Bold')
        c.text(960, 620, 'nearly the same sound', 32, YE, m1 * (1 - m2), w='Bold')
    if m2 > .01:
        sx0, sy0, sx1, sy1 = phone(c, 960, 740, 180, 250, m2)
        c.text(960, (sy0 + sy1) / 2, '?', 110, YE, m2 * (.6 + .4 * math.sin(t * 4)), w='Bold', bg=SCREEN)
        c.arrow(860, 680, lx + 120, 590, GR, 5, m2, 18)
        c.arrow(1060, 680, rx - 120, 590, PK, 5, m2, 18)

def s_mic(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('What does your phone ', INK), ('actually get', YE), ('?', INK)],
                 [('Measured ', INK), ('thousands of times a second', CY)],
                 [('Whisper', CY), (' uses ', INK), ('16,000 a second', YE)],
                 [('Just numbers. ', INK), ('No letters. No words', PK)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    head_icon(c, 260, 470, (120, 130, 180), a0, r=70)
    # air pushes travelling from the mouth to the phone
    for k in range(4):
        p = ((t * .5 + k / 4) % 1)
        rr_ = 30 + 150 * p
        c.d.arc(((340 + rr_ * .2 - rr_) * c.k, (480 - rr_) * c.k, (340 + rr_ * .2 + rr_) * c.k, (480 + rr_) * c.k), -40, 40,
                fill=mix(CY, a0 * (1 - p), BG), width=int(5 * c.k))
    phone(c, 620, 500, 130, 230, a0)
    c.circ(620, 600, 7, CY, a0, bg=PHONE)
    c.text(620, 650, 'mic', 28, CY, a0, w='Bold')
    x0, x1, y = 760, 1760, 500
    if m1 > .01:
        wave(c, x0, x1, y, 150, CY, m1, t=0, p=fd(T(1), 0, 1.5))
        # the measurements: dots on a zoomed stretch
        n = int(45 * fd(T(1), 1.0, 1.5))
        for i in range(n):
            u = i / 45 * .3
            c.circ(x0 + (x1 - x0) * u, y - 150 * speech(u), 6, YE, m1 * (1 - m3 * .5))
        c.text(x0, 700, 'each dot = one measurement', 28, YE, m1 * (1 - m3), 'lm', w='Bold')
    if m2 > .01:
        pill(c, 1500, 720, '16,000 measurements / second', YE, m2 * (1 - m3), 32)
        c.text(1500, 780, 'OpenAI Whisper, 2022', 24, DIM, m2 * (1 - m3), w='Medium')
    if m3 > .01:
        nums = '0.12  -0.40  0.33  0.71  -0.08  -0.52  0.26  0.64  -0.19  0.05  -0.37  0.48'
        c.text(1260, 720, nums, 30, INK, m3, w='Medium')
        c.cross(1260, 810, 30, PK, m3)
        c.text(1310, 810, 'no words in here', 32, PK, m3, 'lm', w='Bold')

def s_gaps(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[("Here's the first ", INK), ('problem', PK)],
                 [("We don't ", INK), ('pause', YE), (' between words', INK)],
                 [('The gaps in writing ', INK), ("aren't in the sound", PK)],
                 [('Your ', INK), ('brain', PU), (' adds them', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    words = ['how', 'to', 'recognise', 'speech']
    size = 64; gap = 96
    widths = [c.tw(w_, size, 'Bold') for w_ in words]
    tot = sum(widths) + gap * 3; x = 960 - tot / 2
    gaps = []
    for i, (w_, ww) in enumerate(zip(words, widths)):
        c.text(x, 340, w_, size, INK, a0, 'lm', w='Bold')
        x += ww
        if i < 3: gaps.append(x + gap / 2); x += gap
    if m2 > .01:
        for gx in gaps:
            c.rr(gx - 26, 300, gx + 26, 380, 10, None, m2, outline=CY, ow=4)
    # the sound: one continuous stream
    wx0, wx1 = 360, 1560
    wave(c, wx0, wx1, 580, 120, CY, a0, t=0, p=fd(T(0), .2, 1.4) if T(0) > -.1 else 1)
    if m1 > .01:
        for gx in gaps:
            for k in range(6):
                c.line([(gx, 450 + k * 44), (gx, 472 + k * 44)], PK, 4, m1)
        c.text(960, 760, 'no silence where the gaps should be', 34, PK, m1 * (1 - m3), w='Bold')
    if m3 > .01:
        c.circ(960, 790, 50, PU, m3)
        c.line([(930, 780), (950, 765), (970, 795), (990, 775)], INK, 5, m3, PU)
        c.text(1040, 790, 'the gaps come from you', 34, PU, m3, 'lm', w='Bold')

def s_picture(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Step one: turn sound into a ', INK), ('picture', YE)],
                 [('Slice it: ', INK), ('100 slices a second', CY)],
                 [('Every sound leaves its own ', INK), ('pattern', YE)],
                 [('A picture of sound: a ', INK), ('spectrogram', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    x0, x1 = 400, 1560
    wave(c, x0, x1, 300, 55, CY, a0 * (1 - .5 * m2), t=0)
    if m1 > .01:
        n = int(48 * fd(T(1), 0, 2.0))
        for i in range(n + 1):
            xx = x0 + (x1 - x0) * i / 48
            c.line([(xx, 245), (xx, 355)], DIM, 2, m1 * .6 * (1 - m2))
    y0, y1 = 410, 790
    p = fd(T(1), .8, 3.0) if T(1) > -.1 else 0
    if m2 > .01: p = 1
    spectro(c, x0, y0, x1, y1, a0 if p > 0 else 0, p)
    c.text(x0 - 24, y0 + 10, 'high', 26, DIM, a0, 'rm', w='Medium')
    c.text(x0 - 24, y1 - 10, 'low', 26, DIM, a0, 'rm', w='Medium')
    c.text(x0 - 24, (y0 + y1) / 2, 'pitch', 26, DIM, a0, 'rm', w='Medium')
    c.text(x0, 830, 'time', 26, DIM, a0, 'lm', w='Medium'); c.arrow(x0 + 70, 830, x0 + 170, 830, DIM, 3, a0, 10)
    illus(c, x1, 830, a0 * (p > .05))
    if m2 > .01:
        for (u0, u1, lab, col) in ((.58, .72, 'sss: bright up high', YE), (.72, .88, 'ah: bands down low', CY)):
            bx0, bx1 = x0 + (x1 - x0) * u0, x0 + (x1 - x0) * u1
            c.rr(bx0 - 4, y0 - 12, bx1 + 4, y1 + 12, 10, None, m2, outline=col, ow=5)
        c.text(x0 + (x1 - x0) * .65, 390 - 0, 'sss', 34, YE, m2 * (1 - m3), w='Bold')
        c.text(x0 + (x1 - x0) * .80, 390 - 0, 'ah', 34, CY, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        pill(c, 960, 300, 'spectrogram', YE, m3, 40)

def s_network(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Step two: a ', INK), ('neural network', PU), (' reads it', INK)],
                 [('It learned from speech ', INK), ('with the words typed out', CY)],
                 [('680,000 hours', YE), (' = over 77 years of talk', INK)],
                 [('Patterns ', INK), ('become', DIM), (' pieces of words', GR)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    spectro(c, 180, 380, 520, 640, a0, 1, cols=24, rows=10)
    c.arrow(560, 510, 700, 510, DIM, 5, a0, 18)
    net(c, 780, 1140, 510, a0, t)
    c.text(960, 690, 'neural network', 30, PU, a0, w='Bold')
    if m1 > .01:
        a1 = m1 * (1 - m2)
        c.rr(640, 760, 1280, 840, 20, CARD, a1, outline=CY, ow=3)
        wave(c, 670, 900, 800, 22, CY, a1, bg=CARD)
        c.text(940, 800, '+  "the words, typed out"', 30, INK, a1, 'lm', w='Bold', bg=CARD)
    if m2 > .01:
        a2 = m2
        hrs = int(680000 * fd(T(2), 0, 1.6))
        c.text(960, 790, f'{hrs:,} hours', 56, YE, a2, w='Bold')
        c.text(960, 850, 'about 77 years of talking, nonstop (Whisper)', 28, INK, a2 * fd(T(2), 1.2, .5), w='Medium')
    c.arrow(1220, 510, 1340, 510, DIM, 5, m3 if m3 > .01 else 0, 18)
    if m3 > .01:
        for i, piece in enumerate(['re', 'cog', 'nise']):
            ap = m3 * fd(T(3), .3 + i * .35, .3)
            pill(c, 1500, 400 + i * 110, piece, GR, ap, 44)
        c.text(1500, 740, 'pieces of words', 30, GR, m3, w='Bold')

def s_context(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Step three: ', INK), ('context', CY)],
                 [('Which words ', INK), ('fit together', CY), ('?', INK)],
                 [('After "my phone can..."', INK)],
                 [('The sentence that ', INK), ('fits', GR), (' wins', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.text(300, 320, 'my phone can ...', 48, INK, a0 * (.4 + .6 * m2), 'lm', w='Bold')
    rows = (('recognise speech', GR, .92, 460), ('wreck a nice beach', PK, .08, 620))
    for txt, col, val, y in rows:
        if m1 <= .01: break
        win = col == GR
        aa = m1 * (1 - .5 * m3 * (not win))
        c.rr(300, y - 55, 1620, y + 55, 26, CARD, aa, outline=col, ow=4)
        c.text(340, y, txt, 44, col, aa, 'lm', w='Bold', bg=CARD)
        bx0, bx1 = 1000, 1440
        c.rr(bx0, y - 16, bx1, y + 16, 16, (40, 48, 90), aa, bg=CARD)
        v = (.5 if m2 < .01 else .5 + (val - .5) * fd(T(2), .2, 1.0))
        c.rr(bx0, y - 16, bx0 + max(32, (bx1 - bx0) * v), y + 16, 16, col, aa, bg=CARD)
        if m2 < .01: c.text(1530, y, '?', 44, DIM, aa, w='Bold', bg=CARD)
        elif m3 > .01:
            if win: c.check(1530, y, 30, GR, m3)
            else: c.cross(1530, y, 26, PK, m3)
    if m2 > .01:
        c.text(1220, 720, 'how well each fits (Illustrative)', 26, DIM, m2, w='Medium')
    if m3 > .01:
        pill(c, 960, 820, 'like finishing a friend\'s sentence', GR, m3, 32)

def s_mishear(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So why does it ', INK), ('mishear', PK), (' you?', INK)],
                 [('1. ', INK), ('Noise', PK), (' smudges the picture', INK)],
                 [('2. ', INK), ('Rare words', YE), (' lose to common ones', INK)],
                 [('3. ', INK), ('Less training audio', PU), (', more mistakes', INK)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    cx = (400, 960, 1520)
    for i, (m, col, title) in enumerate(((m1, PK, 'noise'), (m2, YE, 'rare words'), (m3, PU, 'less data'))):
        if m <= .01: continue
        x = cx[i]; dy = 30 * (1 - m)
        c.rr(x - 250, 290 + dy, x + 250, 830 + dy, 30, CARD, m, outline=col, ow=4)
        c.text(x, 340 + dy, title, 40, col, m, w='Bold', bg=CARD)
    if m1 > .01:
        x = cx[0]; dy = 30 * (1 - m1)
        spectro(c, x - 200, 400 + dy, x + 200, 540 + dy, m1, 1, cols=24, rows=8, bg=CARD)
        spectro(c, x - 200, 600 + dy, x + 200, 740 + dy, m1, 1, cols=24, rows=8, noise=.7, t=t, bg=CARD)
        c.text(x, 570 + dy, 'quiet room', 24, DIM, m1, w='Medium', bg=CARD)
        c.text(x, 780 + dy, 'busy café', 26, PK, m1, w='Bold', bg=CARD)
    if m2 > .01:
        x = cx[1]; dy = 30 * (1 - m2)
        bubble(c, x, 450 + dy, 'Zebulon', YE, m2, 40, bg=CARD)
        c.arrow(x, 520 + dy, x, 610 + dy, DIM, 5, m2, 18)
        c.text(x, 660 + dy, '"zebra lawn"', 44, PK, m2, w='Bold', bg=CARD)
        c.text(x, 730 + dy, 'name it rarely heard', 26, INK, m2, w='Medium', bg=CARD)
        illus(c, x, 790 + dy, m2, 'mm', CARD)
    if m3 > .01:
        x = cx[2]; dy = 30 * (1 - m3)
        ox, oy = x - 190, 720 + dy
        c.line([(ox, oy - 300), (ox, oy), (ox + 380, oy)], DIM, 4, m3, CARD)
        pts = [(ox + 20 + 340 * u, oy - 270 + 230 * (1 - (1 - u) ** 2)) for u in [k / 20 for k in range(21)]]
        n = int(21 * fd(T(3), .2, 1.2))
        if n > 1: c.line(pts[:n], PU, 6, m3, CARD)
        c.text(ox + 12, oy - 300, 'mistakes', 24, DIM, m3, 'lm', w='Medium', bg=CARD)
        c.text(ox + 380, oy + 30, 'training audio', 24, DIM, m3, 'rm', w='Medium', bg=CARD)
        c.text(x, oy + 70, 'Illustrative shape (Whisper tests)', 20, DIM, m3, w='Medium', bg=CARD)

def s_quiz(c, T, t):
    hl = lambda i: hl_(T, i)
    a0 = fd(T(0), 0, .4) if T(0) > -.1 else 1.0
    c.rr(120, 240, 1800, 900, 40, QUIZ_BG, a0)
    heads(c, T, [[('Typing up a phone call: who makes ', INK), ('more mistakes', YE), ('?', INK)],
                 [('Pause and ', INK), ('guess', YE)],
                 [('2017: a ', INK), ('tie', GR), (', about 5 words in 100', INK)],
                 [('The best systems slip up ', INK), ('as often as careful people', CY)]], size=54, bg=QUIZ_BG)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    head_icon(c, 520, 420, (230, 200, 170), a0, bg=QUIZ_BG, r=60)
    c.d.arc(((520 - 75) * c.k, (420 - 75) * c.k, (520 + 75) * c.k, (420 + 75) * c.k), 180, 360, fill=mix(INK, a0, QUIZ_BG), width=int(8 * c.k))
    c.text(520, 650, 'professional transcriber', 30, INK, a0, w='Bold', bg=QUIZ_BG)
    chip(c, 1400, 480, a0, QUIZ_BG, 80)
    c.text(1400, 650, 'computer', 30, INK, a0, w='Bold', bg=QUIZ_BG)
    if m2 < .01:
        c.text(960, 480, 'vs', 60, DIM, a0, w='Bold', bg=QUIZ_BG)
        if m1 > .01:
            r = 3.2 - T(1); c.circ(960, 760, 60, None, m1, outline=YE, ow=8, bg=QUIZ_BG)
            if r > 0: c.text(960, 760, str(int(r) + 1) if r < 3 else '3', 64, YE, m1, w='Bold', bg=QUIZ_BG)
    else:
        # 100 words, about 5 wrong
        gx0, gy0, s = 960 - 110, 340, 22
        for k in range(100):
            ix, iy = k % 10, k // 10
            wrong = k in (7, 23, 48, 61, 86)
            col = PK if wrong else (90, 70, 110)
            c.rr(gx0 + ix * s, gy0 + iy * s, gx0 + ix * s + 17, gy0 + iy * s + 17, 3, col, m2 * fd(T(2), k * .008, .2), bg=QUIZ_BG)
        c.text(960, 600, '5 in 100 wrong', 30, PK, m2, w='Bold', bg=QUIZ_BG)
        c.text(520, 730, '5.1%', 72, GR, m2, w='Bold', bg=QUIZ_BG)
        c.text(1400, 730, '5.1%', 72, GR, m2, w='Bold', bg=QUIZ_BG)
        c.text(960, 730, '=', 72, GR, m2, w='Bold', bg=QUIZ_BG)
        c.text(960, 850, 'Microsoft Research, Aug 2017: word errors on recorded phone calls', 24, DIM, m2, w='Medium', bg=QUIZ_BG)

def s_tips(c, T, t):
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('How to ', INK), ('help it', GR)],
                 [('Say the ', INK), ('whole sentence', CY)],
                 [('Get ', INK), ('closer', YE), (', away from noise', INK)],
                 [('Rare name? ', INK), ('Type it', PU)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    cx = (400, 960, 1520)
    for i, (m, col) in enumerate(((m1, CY), (m2, YE), (m3, PU))):
        if m <= .01: continue
        x = cx[i]; dy = 30 * (1 - m)
        c.rr(x - 250, 300 + dy, x + 250, 820 + dy, 30, CARD, m, outline=col, ow=4)
    if m1 > .01:
        x = cx[0]; dy = 30 * (1 - m1)
        c.text(x, 380 + dy, 'chopped', 28, DIM, m1, w='Medium', bg=CARD)
        ws = ['remind...', 'me...', 'at...', 'six']
        tot = sum(c.tw(w_, 26, 'Bold') for w_ in ws) + 22 * 3; xx = x - tot / 2
        for w_ in ws:
            c.text(xx, 440 + dy, w_, 26, PK, m1, 'lm', w='Bold', bg=CARD); xx += c.tw(w_, 26, 'Bold') + 22
        c.cross(x + 200, 380 + dy, 16, PK, m1)
        c.text(x, 570 + dy, 'one go', 28, DIM, m1, w='Medium', bg=CARD)
        bubble(c, x, 650 + dy, 'remind me at six', CY, m1, 32, bg=CARD)
        c.check(x + 200, 570 + dy, 20, GR, m1)
        c.text(x, 770 + dy, 'more words, more context', 26, CY, m1, w='Bold', bg=CARD)
    if m2 > .01:
        x = cx[1]; dy = 30 * (1 - m2)
        head_icon(c, x - 110, 470 + dy, (120, 130, 180), m2, bg=CARD, r=50)
        phone(c, x + 60, 520 + dy, 90, 160, m2, bg=CARD)
        for k in range(3):
            c.d.arc(((x - 60 - 20 - k * 18) * c.k, (470 + dy - 20 - k * 18) * c.k, (x - 60 + 20 + k * 18) * c.k, (470 + dy + 20 + k * 18) * c.k),
                    -40, 40, fill=mix(CY, m2, CARD), width=int(4 * c.k))
        for k in range(5):
            xx = x + 150 + 14 * math.sin(t * 6 + k)
            c.line([(xx - 30, 400 + dy + k * 30), (xx, 410 + dy + k * 30), (xx + 30, 400 + dy + k * 30)], DIM, 3, m2 * .7, CARD)
        c.cross(x + 165, 470 + dy, 40, PK, m2)
        c.text(x, 770 + dy, 'closer, quieter', 28, YE, m2, w='Bold', bg=CARD)
    if m3 > .01:
        x = cx[2]; dy = 30 * (1 - m3)
        keys = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM']
        for r_, row in enumerate(keys):
            for k, ch in enumerate(row):
                kx = x - 205 + r_ * 20 + k * 41; ky = 520 + dy + r_ * 52
                c.rr(kx, ky, kx + 36, ky + 44, 6, (44, 52, 100), m3, bg=CARD)
                c.text(kx + 18, ky + 22, ch, 20, INK, m3, w='Bold', bg=(44, 52, 100))
        c.rr(x - 200, 400 + dy, x + 200, 470 + dy, 14, SCREEN, m3, bg=CARD)
        c.text(x - 180, 435 + dy, typed('Zebulon', fd(T(3), .4, 1.2)), 34, PU, m3, 'lm', w='Bold', bg=SCREEN)
        c.text(x, 770 + dy, 'often quicker', 28, PU, m3, w='Bold', bg=CARD)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Sound becomes a picture', 'your voice: numbers, then a spectrogram', CY),
            (2, 'Patterns, then context', 'a trained network guesses; fit picks the words', PU),
            (3, 'Why it mishears', 'noise, rare words, little training audio', PK))
    for ln, l1, l2, col in cols:
        m = hl(ln); y = 300 + (ln - 1) * 170; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 140, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 70, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: spectro(c, 440 + dx, y + 30, 600 + dx, y + 110, a, 1, cols=12, rows=6, bg=CARD)
        elif ln == 2: net(c, 450 + dx, 590 + dx, y + 70, a, t, bg=CARD, h=110)
        else: c.cross(520 + dx, y + 70, 30, PK, a)
        c.text(680 + dx, y + 50, l1, 38, col, a, 'lm', w='Bold', bg=CARD)
        c.text(680 + dx, y + 98, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    sx0, sy0, sx1, sy1 = phone(c, 1560, 640, 330, 560, 1)
    spectro(c, sx0 + 20, sy0 + 260, sx1 - 20, sy1 - 30, 1, 1, cols=16, rows=8, bg=SCREEN)
    c.text((sx0 + sx1) / 2, sy0 + 90, 'wreck a', 44, PK, 1, w='Bold', bg=SCREEN)
    c.text((sx0 + sx1) / 2, sy0 + 150, 'nice beach?', 44, PK, 1, w='Bold', bg=SCREEN)
    bubble(c, 1500, 250, 'recognise speech', GR, 1, 46)

SCENES = [
 ('TWO SENTENCES', ["Say 'how to recognise speech' fast, and it sounds a lot like 'how to wreck a nice beach'.",
                    "Your phone hears almost the same sounds either way.",
                    "So how does voice typing pick the right words, and why does it get them wrong?"], s_hook),
 ('WHAT IT HEARS', ["Start with what your phone actually gets.",
                    "Your voice pushes the air. The microphone measures each push thousands of times a second.",
                    "OpenAI's Whisper, a popular speech system, uses sixteen thousand every second.",
                    "That's just a long, wiggly line of numbers. No letters. No words."], s_mic),
 ('NO GAPS', ["And here's the first problem.",
              "When we talk, we don't pause between words.",
              "The gaps you see in writing mostly aren't in the sound.",
              "Your brain adds them. A language you don't know just sounds like one long stream."], s_gaps),
 ('A PICTURE', ["So first, the system turns the sound into a picture.",
                "It cuts the sound into slices, a hundred a second, and measures which pitches are loud in each.",
                "Each sound leaves a pattern. A hiss like 'sss' is bright up high. A vowel like 'ah' makes bands down low.",
                "This picture of sound is called a spectrogram."], s_picture),
 ('THE NETWORK', ["Next, a neural network reads that picture.",
                  "It learned from huge amounts of speech, with the words typed out.",
                  "Whisper was trained on six hundred and eighty thousand hours. That's over seventy-seven years of nonstop talking.",
                  "So it learned which patterns go with which pieces of words."], s_network),
 ('CONTEXT', ["But sounds aren't enough. It also uses context.",
              "It asks: which words fit together?",
              "After 'my phone can', 'recognise speech' makes sense. 'Wreck a nice beach' doesn't.",
              "So the sentence that fits wins, a bit like finishing a friend's sentence."], s_context),
 ('MISHEARING', ["So why does it still get things wrong?",
                 "Noise. A busy café smudges the picture, and every system does worse as noise goes up.",
                 "Rare words. A name it hardly ever heard can lose to a common word that sounds alike.",
                 "And less practice. In Whisper's tests, languages with less training audio got more wrong."], s_mishear),
 ('QUICK QUESTION', ["Quick question. Typing up a phone call, who makes more mistakes: a professional transcriber, or a computer?",
                     "Pause and guess.",
                     "In 2017, Microsoft's system matched professional transcribers: about five words wrong in a hundred.",
                     "So the best systems slip up about as often as careful people do."], s_quiz),
 ('HELP IT', ["So you can help it.",
              "Say the whole sentence in one go: more words, more context.",
              "Get closer to the microphone, and away from noise.",
              "And for a rare name, typing it is often quicker."], s_tips),
 ('RECAP', ["Three things to remember.",
            "One: your phone turns your voice into a picture of sound.",
            "Two: a trained network guesses the sounds, and context picks the words that fit.",
            "Three: noise, rare words and too little training audio trip it up.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: the two sentences (s_hook 0-1); line 1: the phone with the question (s_hook 2)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(0) - 4.6 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_picture(c, T, t):
    """Line 0: slices, spectrogram, patterns (s_picture 1-3)."""
    s_picture(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 3.2 if i == 2 else (T(0) - 5.2 if i == 3 else -99)))), t)

def short_network(c, T, t):
    """Line 0: the network, 680,000 hours, pieces of words (s_network 1-3)."""
    s_network(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 1.6 if i == 2 else (T(0) - 4.6 if i == 3 else -99)))), t)

def short_context(c, T, t):
    """Line 0: candidates (s_context 1-2); line 1: the winner (s_context 3)."""
    s_context(c, lambda i: (T(0) + 3 if i == 0 else (T(0) + 1 if i == 1 else (T(0) - .6 if i == 2 else (T(1) if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('TWO SENTENCES', ["Say 'how to recognise speech' fast, and it sounds like 'how to wreck a nice beach'.",
                    "So how does your phone know which one you actually said?"], short_hook),
 ('A PICTURE', ["First, it turns your voice into a picture of sound, called a spectrogram, where every sound leaves its own pattern."], short_picture),
 ('THE NETWORK', ["A neural network, trained on hundreds of thousands of hours of speech, matches those patterns to pieces of words."], short_network),
 ('CONTEXT', ["Then context decides. After 'my phone can', 'recognise speech' fits, and 'wreck a nice beach' doesn't.",
              "So the sentence that fits wins."], short_context),
 ('SO', ["So your phone hears the sounds, and context picks the words.",
         "That's also why noise and rare names can trip it up."], card('Context picks the words.', 'Noise and rare names trip it up.', size=76)),
]
SHORT_HITS = [(4, 0, 0.0)]
