"""Episode: Websites Don't Store Your Password: a good site keeps a one-way hash, not the password; login hashes what you
type and compares; one changed letter gives a completely different hash; a random salt per account makes equal passwords
hash differently and defeats precomputed lists; password hashes are slow on purpose; a site that can email you your old
password kept it readable (red flag); reuse lets one leak open other accounts."""
import sys, os, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'How Websites Keep Passwords'                  # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Does a website know your password?'            # headline on the vertical Short
HITS = [(0, 1, 0.0), (2, 2, 0.0), (7, 1, 0.0)]               # "it doesn't have it", "You're in", the red flag
THUMB = ["WEBSITES DON'T", 'KNOW YOUR', 'PASSWORD']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.4, (1, 1): 0.3, (4, 0): 3.4, (5, 0): 0.4, (7, 1): 0.4}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 6.8                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'one two three': '123'}

# Colour code kept in every scene: your password yellow, the hash (scramble) cyan, salt white,
# the thief pink, slowness orange, "OK" green.
PW = YE; HASH = CY; SALT = INK; BAD = PK; SLOW = (255, 150, 80); OK = GR
QUIZ = (24, 52, 58); DARK = (20, 22, 38); GLASS = (36, 52, 84); METAL = (205, 212, 230); METAL_D = (140, 150, 175)
FRUIT = (235, 70, 90); LEAF = (90, 200, 110); SMOOTH = (240, 120, 150)

def H(s, n=16): return hashlib.sha256(s.encode()).hexdigest()[:n]   # real SHA-256 (demo hash only)
H_SUN, H_SUN2, H_K3, H_Q9 = H('sunshine'), H('Sunshine'), H('sunshinek3'), H('sunshineq9')

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0
sw_out = lambda T, i: 1 - fd(T(i), 0, .25) if T(i) > -.1 else 1.0
sw_in = lambda T, i: fd(T(i), .25, .35) if T(i) > -.1 else 0.0

def headline(c, parts, a, size=84, y=172, bg=BG):
    """3 to 6 word headline with one key word in colour (most mobile viewers watch muted)."""
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

# ---------- drawing helpers ----------
def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def field(c, x, y, txt, col=PW, a=1.0, w=420, bg=BG, size=46, mono=False):
    """A text box like a password field, centred at x, y."""
    if a <= .01: return
    c.rr(x - w / 2, y - 42, x + w / 2, y + 42, 16, CARD, a, outline=col, ow=4, bg=bg)
    c.text(x, y, txt, size, col, a, w='Mono' if mono else 'Bold', bg=CARD)

def hashbox(c, x, y, hx, a=1.0, col=HASH, bg=BG, size=40, hi=None):
    """The scramble: 16 hex characters in a mono font. hi: set of positions to draw in pink."""
    if a <= .01: return
    w = c.tw('0' * 16, size, 'Mono') + 50
    c.rr(x - w / 2, y - 38, x + w / 2, y + 38, 14, CARD, a, outline=col, ow=3, bg=bg)
    cw = c.tw('0', size, 'Mono'); x0 = x - cw * 8
    for k, ch in enumerate(hx):
        cc = BAD if hi and k in hi else col
        c.text(x0 + cw * (k + .5), y, ch, size, cc, a, w='Mono', bg=CARD)

def dots(c, x, y, n, a=1.0, col=PW, bg=CARD):
    for k in range(n): c.circ(x + (k - (n - 1) / 2) * 34, y, 10, col, a, bg=bg)

def blender(c, x, y, s=1.0, a=1.0, t=0.0, fill=0.0, fcol=SMOOTH, spin=0.0, bg=BG):
    """A blender: glass jar on a base. fill 0..1 liquid level; spin>0 shows the blade whirring."""
    if a <= .01: return
    c.rr(x - 120 * s, y + 140 * s, x + 120 * s, y + 230 * s, 22 * s, METAL_D, a, bg=bg)
    c.circ(x, y + 185 * s, 16 * s, OK if spin > .5 else DARK, a, bg=METAL_D)
    c.d.polygon([((x - 120 * s) * c.k, (y - 150 * s) * c.k), ((x + 120 * s) * c.k, (y - 150 * s) * c.k),
                 ((x + 85 * s) * c.k, (y + 140 * s) * c.k), ((x - 85 * s) * c.k, (y + 140 * s) * c.k)], fill=mix(GLASS, a * .9, bg))
    if fill > .01:
        top = y + 140 * s - 280 * s * clamp(fill); wt = 85 + 35 * (y + 140 * s - top) / (290 * s)
        c.d.polygon([((x - wt * s) * c.k, top * c.k), ((x + wt * s) * c.k, top * c.k),
                     ((x + 85 * s) * c.k, (y + 140 * s) * c.k), ((x - 85 * s) * c.k, (y + 140 * s) * c.k)], fill=mix(fcol, a * .9, bg))
    for k in range(3):
        th = t * 14 * spin + k * 2.09
        c.line([(x, y + 110 * s), (x + 55 * s * math.cos(th), y + 110 * s + 12 * s * math.sin(th))], METAL, max(3, int(7 * s)), a, GLASS)
    c.rr(x - 130 * s, y - 175 * s, x + 130 * s, y - 145 * s, 10 * s, METAL_D, a, bg=bg)
    c.line([(x + 120 * s, y - 110 * s), (x + 165 * s, y - 100 * s), (x + 165 * s, y + 60 * s), (x + 100 * s, y + 80 * s)], METAL_D, max(4, int(10 * s)), a, bg)

def strawberry(c, x, y, r, a=1.0, bg=BG):
    if a <= .01: return
    c.circ(x, y, r, FRUIT, a, bg=bg); c.circ(x, y + r * .35, r * .8, FRUIT, a, bg=bg)
    for k in range(3): c.circ(x + (k - 1) * r * .45, y - r * .85, r * .32, LEAF, a, bg=bg)
    for k in range(6): c.circ(x + ((k * 37) % 100 - 50) / 100 * r * 1.1, y + ((k * 61) % 100 - 40) / 100 * r, r * .07, YE, a, bg=FRUIT)

def glass(c, x, y, s=1.0, a=1.0, bg=BG):
    """A glass of smoothie."""
    if a <= .01: return
    c.d.polygon([((x - 70 * s) * c.k, (y - 110 * s) * c.k), ((x + 70 * s) * c.k, (y - 110 * s) * c.k),
                 ((x + 50 * s) * c.k, (y + 110 * s) * c.k), ((x - 50 * s) * c.k, (y + 110 * s) * c.k)], fill=mix(SMOOTH, a, bg))
    c.line([(x + 30 * s, y - 100 * s), (x + 60 * s, y - 170 * s)], INK, max(3, int(8 * s)), a, bg)

def db(c, x, y, s=1.0, a=1.0, bg=BG, col=METAL_D):
    """A database: a stack of three discs."""
    if a <= .01: return
    for k in (2, 1, 0):
        yy = y + (k - 1) * 90 * s
        c.rr(x - 150 * s, yy - 45 * s, x + 150 * s, yy + 45 * s, 40 * s, CARD, a, outline=col, ow=4, bg=bg)
        c.circ(x + 110 * s, yy, 8 * s, OK, a, bg=CARD)

def person(c, x, y, s=1.0, a=1.0, col=INK, bg=BG):
    if a <= .01: return
    c.circ(x, y - 70 * s, 42 * s, col, a, bg=bg)
    c.rr(x - 70 * s, y - 15 * s, x + 70 * s, y + 110 * s, 50 * s, col, a, bg=bg)

def thief(c, x, y, s=1.0, a=1.0, bg=BG):
    """A hooded figure with a pink mask band."""
    if a <= .01: return
    c.circ(x, y - 70 * s, 58 * s, DARK, a, outline=BAD, ow=4, bg=bg)
    c.rr(x - 44 * s, y - 88 * s, x + 44 * s, y - 62 * s, 12 * s, BAD, a, bg=DARK)
    c.circ(x - 18 * s, y - 75 * s, 6 * s, DARK, a, bg=BAD); c.circ(x + 18 * s, y - 75 * s, 6 * s, DARK, a, bg=BAD)
    c.rr(x - 80 * s, y - 5 * s, x + 80 * s, y + 120 * s, 55 * s, DARK, a, outline=BAD, ow=4, bg=bg)

def shaker(c, x, y, s=1.0, a=1.0, t=0.0, pour=0.0, bg=BG):
    """A salt shaker, tilted while pouring, with white grains falling."""
    if a <= .01: return
    c.rr(x - 45 * s, y - 60 * s, x + 45 * s, y + 80 * s, 22 * s, (220, 226, 240), a, bg=bg)
    c.rr(x - 50 * s, y - 95 * s, x + 50 * s, y - 55 * s, 14 * s, METAL_D, a, bg=bg)
    for k in range(3): c.circ(x + (k - 1) * 22 * s, y - 75 * s, 5 * s, DARK, a, bg=METAL_D)
    if pour > .01:
        for k in range(9):
            ph = (t * 1.6 + k / 9) % 1
            c.circ(x + ((k * 41) % 60 - 30) * s, y - 100 * s - ph * -140 * s + 200 * s * ph, 4 * s, SALT, a * pour * (1 - ph), bg=bg)

def hourglass(c, x, y, s=1.0, a=1.0, t=0.0, bg=BG, col=SLOW):
    if a <= .01: return
    c.rr(x - 80 * s, y - 140 * s, x + 80 * s, y - 120 * s, 8 * s, METAL_D, a, bg=bg)
    c.rr(x - 80 * s, y + 120 * s, x + 80 * s, y + 140 * s, 8 * s, METAL_D, a, bg=bg)
    for sgn in (-1, 1):
        c.d.polygon([((x - 62 * s) * c.k, (y + sgn * 118 * s) * c.k), ((x + 62 * s) * c.k, (y + sgn * 118 * s) * c.k),
                     ((x + 8 * s) * c.k, y * c.k), ((x - 8 * s) * c.k, y * c.k)], fill=mix(GLASS, a, bg))
    u = (t * .15) % 1
    c.d.polygon([((x - 40 * s * (1 - u)) * c.k, (y - 75 * s * (1 - u)) * c.k), ((x + 40 * s * (1 - u)) * c.k, (y - 75 * s * (1 - u)) * c.k),
                 ((x + 6 * s) * c.k, (y - 6 * s) * c.k), ((x - 6 * s) * c.k, (y - 6 * s) * c.k)], fill=mix(col, a, GLASS))
    c.d.polygon([((x - 60 * s * (.3 + .7 * u)) * c.k, (y + 116 * s) * c.k), ((x + 60 * s * (.3 + .7 * u)) * c.k, (y + 116 * s) * c.k),
                 (x * c.k, (y + 116 * s - 70 * s * u) * c.k)], fill=mix(col, a, GLASS))
    c.line([(x, y), (x, y + 112 * s)], col, max(2, int(4 * s)), a, GLASS)

def envelope(c, x, y, s=1.0, a=1.0, bg=BG, col=INK):
    if a <= .01: return
    c.rr(x - 220 * s, y - 140 * s, x + 220 * s, y + 140 * s, 18 * s, CARD, a, outline=col, ow=4, bg=bg)
    c.line([(x - 216 * s, y - 136 * s), (x, y - 10 * s), (x + 216 * s, y - 136 * s)], col, 4, a * .7, CARD)

def flag(c, x, y, s=1.0, a=1.0, t=0.0, bg=BG):
    if a <= .01: return
    c.line([(x, y + 120 * s), (x, y - 120 * s)], METAL, max(4, int(9 * s)), a, bg)
    wv = 10 * s * math.sin(t * 4)
    c.d.polygon([(x * c.k, (y - 120 * s) * c.k), ((x + 150 * s) * c.k, (y - 90 * s + wv) * c.k), (x * c.k, (y - 50 * s) * c.k)], fill=mix(BAD, a, bg))

def site(c, x, y, a=1.0, bg=BG, col=METAL_D, hacked=0.0):
    """A small browser window standing for one website."""
    if a <= .01: return
    c.rr(x - 120, y - 85, x + 120, y + 85, 16, CARD, a, outline=BAD if hacked > .5 else col, ow=4, bg=bg)
    c.rr(x - 120, y - 85, x + 120, y - 50, 16, BAD if hacked > .5 else col, a, bg=bg)
    for k in range(3): c.circ(x - 95 + k * 22, y - 67, 6, CARD, a, bg=BAD if hacked > .5 else col)
    c.rr(x - 80, y - 20, x + 80, y + 10, 8, (50, 58, 100), a, bg=CARD); c.rr(x - 80, y + 25, x + 30, y + 55, 8, (50, 58, 100), a, bg=CARD)

def flow_arrow(c, x0, x1, y, a, col=DIM, p=1.0):
    if a <= .01: return
    c.arrow(x0, y, x0 + (x1 - x0) * clamp(p), y, col, 6, a, head=20)

# ---------- scenes ----------
def s_hook(c, T, t):
    """A login card with a forgot-password link; the site's database holds only a cyan scramble, the yellow word is crossed out."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Forgot your ', INK), ('password', PW), ('?', INK)], sw_out(T, 1))
    headline(c, [("The site doesn't ", INK), ('have it', BAD)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('So how does it ', INK), ('check', OK), ('?', INK)], sw_in(T, 2))
    c.rr(320, 300, 900, 800, 30, CARD, 1, outline=(60, 70, 120), ow=4)
    c.text(610, 360, 'Log in', 50, INK, 1, w='Bold', bg=CARD)
    c.rr(390, 430, 830, 510, 14, (40, 48, 90), 1, bg=CARD); c.text(420, 470, 'you@mail.com', 34, DIM, 1, 'lm', 'Medium', bg=(40, 48, 90))
    c.rr(390, 540, 830, 620, 14, (40, 48, 90), 1, outline=PW, ow=3, bg=CARD); dots(c, 610, 580, 8, 1, PW, (40, 48, 90))
    c.rr(390, 650, 830, 720, 35, CY, 1, bg=CARD); c.text(610, 685, 'Log in', 36, DARK, 1, w='Bold', bg=CY)
    c.text(610, 760, 'Forgot password?', 32, PW, .6 + .4 * math.sin(t * 3) ** 2, w='Bold', bg=CARD)
    m1 = hl(1)
    if m1 > .01:
        db(c, 1400, 470, 1.0, m1)
        field(c, 1400, 700, 'sunshine', PW, m1, 380)
        c.cross(1400, 700, 110, BAD, m1 * fd(T(1), .6))
    m2 = hl(2)
    if m2 > .01:
        c.text(1400, 820, '?', 90, OK, m2 * (.7 + .3 * math.sin(t * 4)), w='Bold')

def s_blender(c, T, t, heads=True):
    """Strawberry -> blender -> smoothie; then the password goes in and a cyan scramble comes out; no way back."""
    hl = lambda i: hl_(T, i)
    if heads:
        headline(c, [('It goes through a ', INK), ('hash', HASH)], sw_out(T, 1))
        headline(c, [("You can't ", INK), ('un-blend', BAD), (' a smoothie', INK)], sw_in(T, 1) * sw_out(T, 2))
        headline(c, [('Password in, ', PW), ('scramble out', HASH)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    spin = 1.0 if (T(1) > .5 and T(1) < 3.5) or T(2) > .8 else 0.0
    fill = (fd(T(1), .8, 2.0) if T(1) > -.1 else 0) * (1 - m2)
    blender(c, 960, 520, 1.0, 1, t, fill, SMOOTH, spin)
    # fruit and smoothie (line 1), password and scramble (line 0 / 2)
    pw_a = (1 - m1) if m2 < .01 else m2
    if m1 > .01 and m2 < .99:
        a = m1 * (1 - m2)
        strawberry(c, 440, 520, 70, a)
        flow_arrow(c, 560, 780, 520, a, DIM, fd(T(1), .3, .8))
        glass(c, 1480, 540, 1.0, a * fd(T(1), 2.2, .6))
        flow_arrow(c, 1140, 1360, 520, a * fd(T(1), 2.0), DIM)
        bk = fd(T(1), 3.4, .5)
        if bk > .01:
            c.arrow(1400, 760, 520, 760, BAD, 6, a * bk, head=22); c.cross(960, 760, 80, BAD, a * bk)
    if pw_a > .01:
        field(c, 420, 520, 'sunshine', PW, pw_a, 320)
        flow_arrow(c, 590, 790, 520, pw_a, PW)
        if m2 > .01:
            hashbox(c, 1490, 520, H_SUN, m2 * fd(T(2), 1.2), size=34)
            flow_arrow(c, 1130, 1250, 520, m2 * fd(T(2), 1.0), HASH)
            ow = fd(T(2), 3.8, .5)
            if ow > .01:
                c.arrow(1490, 640, 1490, 700, DIM, 5, ow); tag(c, 1490, 760, 'one way only', HASH, ow, size=34)

def s_check(c, T, t):
    """The site keeps the scramble and bins the password; at login it blends the typed word and compares."""
    hl = lambda i: hl_(T, i)
    headline(c, [('It keeps the ', INK), ('scramble', HASH)], sw_out(T, 1))
    headline(c, [('Log in: blend it again, ', INK), ('compare', HASH)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Same scramble? ', HASH), ("You're in", OK)], sw_in(T, 2))
    db(c, 1500, 520, 1.0, 1)
    hashbox(c, 1500, 750, H_SUN, 1, size=34)
    m0 = 1 - hl(1)
    if m0 > .01:
        drop = fd(T(0), 1.2, 1.2) if T(0) > -.1 else 0
        field(c, 620, 420 + 300 * drop, 'sunshine', PW, m0 * (1 - .6 * drop), 320)
        c.rr(520, 740, 720, 840, 16, CARD, m0, outline=DIM, ow=3)
        c.line([(540, 760), (700, 760)], DIM, 4, m0, CARD)
        c.text(620, 865, 'deleted', 32, DIM, m0 * drop, w='Bold')
    m1 = hl(1)
    if m1 > .01:
        field(c, 360, 420, 'sunshine', PW, m1, 300)
        c.text(360, 340, 'you type', 32, DIM, m1, w='Medium')
        blender(c, 690, 470, .55, m1, t, 0, spin=1.0)
        hashbox(c, 1000, 680, H_SUN, m1 * fd(T(1), 1.0), size=34)
        c.text(1250, 715, '=', 80, HASH, m1 * fd(T(1), 1.6), w='Bold')
    m2 = hl(2)
    if m2 > .01:
        c.circ(1000, 520, 70, OK, m2 * .25); c.check(1000, 520, 60, OK, m2, fd(T(2), 0, .6))

def s_onechar(c, T, t):
    """sunshine vs Sunshine: one letter changes the whole scramble (real SHA-256, first 16 characters)."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Change ', INK), ('one letter', BAD)], sw_out(T, 2))
    headline(c, [('No ', INK), ('"almost right"', BAD)], sw_in(T, 2))
    m0 = max(.35, hl(0)); m1 = hl(1)
    for k, (w, hx, a) in enumerate((('sunshine', H_SUN, m0), ('Sunshine', H_SUN2, m1))):
        y = 400 + k * 220
        if a <= .01: continue
        c.rr(260, y - 42, 600, y + 42, 16, CARD, a, outline=PW, ow=4)
        cw = c.tw('S', 46, 'Bold'); c.text(300, y, w[0], 46, BAD if k == 1 else PW, a, 'lm', 'Bold', bg=CARD)
        c.text(300 + cw, y, w[1:], 46, PW, a, 'lm', 'Bold', bg=CARD)
        flow_arrow(c, 630, 860, y, a, DIM, fd(T(1), .8) if k else 1)
        hashbox(c, 1250, y, hx, a * (fd(T(1), 1.0) if k else 1), size=40)
    if m1 > .01:
        c.text(1250, 790, 'demo hash: SHA-256, first 16 characters', 28, DIM, m1 * fd(T(1), 1.5), w='Medium')
    m2 = hl(2)
    if m2 > .01:
        c.cross(1650, 510, 70, BAD, m2)

def s_quiz(c, T, t):
    """Mid-video question with a countdown: two people, same password: same scramble?"""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Same password, ', PW), ('same scramble', HASH), ('?', INK)], 1, bg=QUIZ, size=76)
    for k in range(2):
        x = 560 + k * 800; u = fd(t, .6 + .4 * k)
        person(c, x, 380, 1.0, u, INK if k == 0 else (180, 190, 230), QUIZ)
        field(c, x, 600, 'sunshine', PW, u, 300, QUIZ)
        c.arrow(x, 660, x, 720, DIM, 5, u, head=16)
        hashbox(c, x, 780, '????????????????', u * .9, bg=QUIZ, size=34)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_salt(c, T, t, heads=True, idx=None):
    """Same password -> same scramble (thief's list matches); salt shaker adds k3 / q9 -> two different scrambles."""
    hl = lambda i: hl_(T, i)
    if heads:
        headline(c, [('Without salt: ', INK), ('yes', BAD)], sw_out(T, 1))
        headline(c, [('A thief ', BAD), ('pre-blends', INK), (' common passwords', INK)], sw_in(T, 1) * sw_out(T, 2), size=76)
        headline(c, [('Add ', INK), ('salt', SALT), (': random, per account', INK)], sw_in(T, 2) * sw_out(T, 3), size=80)
        headline(c, [('Same password, ', PW), ('different scramble', HASH)], sw_in(T, 3), size=80)
    m1 = hl(1); m2 = hl(2); m3 = hl(3)
    salted = m2 > .01
    for k in range(2):
        x = 470 + k * 620
        person(c, x, 360, .8, 1, INK if k == 0 else (180, 190, 230))
        field(c, x, 540, 'sunshine', PW, 1, 280, size=40)
        if salted:
            s_a = fd(T(2), 1.5, .5)
            tag(c, x + 210, 540, ('k3', 'q9')[k], SALT, s_a, size=34)
        c.arrow(x, 590, x, 640, DIM, 5, 1, head=16)
        hx = (H_K3, H_Q9)[k] if m3 > .01 else H_SUN
        ha = 1 - m2 * (1 - m3) * .8
        hashbox(c, x, 700, hx, ha, size=30)
    if m2 > .01:
        shaker(c, 780, 420, 1.0, m2 * (1 - m3 * .5), t, pour=fd(T(2), .4) * (1 - m3))
    m0 = hl(0) * (1 - m2)
    if m0 > .01:
        c.text(780, 700, '=', 70, BAD, m0, w='Bold')
    if m1 > .01:
        a = m1 * (1 - m2)
        thief(c, 1580, 420, 1.0, a)
        c.rr(1430, 560, 1730, 800, 16, CARD, a, outline=BAD, ow=3)
        for k in range(5):
            c.line([(1460, 595 + k * 42), (1540, 595 + k * 42)], PW, 6, a, CARD)
            c.line([(1560, 595 + k * 42), (1700, 595 + k * 42)], HASH, 6, a, CARD)
        c.check(1350, 700, 40, BAD, a * fd(T(1), 1.4), 1)
    if m3 > .01:
        tag(c, 780, 800, 'salt is kept right beside the scramble', SALT, m3 * fd(T(3), 2.6), size=30)

def s_slow(c, T, t):
    """Guess after guess: the thief feeds a pile of words into a blender; an hourglass slows each one."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Thieves can still ', INK), ('guess', BAD)], sw_out(T, 1))
    headline(c, [('So the blender is ', INK), ('slow on purpose', SLOW)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Guessing gets ', INK), ('expensive', SLOW)], sw_in(T, 2))
    thief(c, 300, 480, 1.0, 1)
    words = ('123456', 'password123', 'qwerty', 'iloveyou', 'dragon')
    sp = .25 if hl(1) > .01 else 1.2
    for k, w in enumerate(words):
        ph = (t * sp * .35 + k / 5) % 1
        c.text(470 + 330 * ph, 380 + k * 60, w, 32, PW, (1 - ph) * .9, 'lm', 'Bold')
    blender(c, 960, 500, .8, 1, t, .4, (120, 120, 150), spin=1.0)
    m1 = hl(1)
    if m1 > .01:
        hourglass(c, 1290, 500, 1.0, m1, t)
    m2 = hl(2)
    if m2 > .01:
        person(c, 1600, 400, .7, m2)
        hourglass(c, 1720, 430, .35, m2, t * 3)
        tag(c, 1650, 610, 'you: a blink', OK, m2, size=30)
        tag(c, 400, 750, 'a thief: guess after guess', BAD, m2 * fd(T(2), 1.2), size=30)

def s_flag(c, T, t, heads=True):
    """Reset link = good; an email showing your old password = red flag; one reused password opens three sites."""
    hl = lambda i: hl_(T, i)
    if heads:
        headline(c, [('Forgot it? You get a ', INK), ('reset link', OK)], sw_out(T, 1), size=80)
        headline(c, [('Emails your password? ', INK), ('Red flag', BAD)], sw_in(T, 1) * sw_out(T, 2), size=80)
        headline(c, [("Don't ", INK), ('reuse', BAD), (' passwords', PW)], sw_in(T, 2))
    m1 = hl(1); m2 = hl(2)
    a0 = 1 - m2
    if a0 > .01:
        envelope(c, 600, 520, 1.0, a0, col=OK)
        c.rr(470, 510, 730, 570, 30, OK, a0, bg=CARD); c.text(600, 540, 'Reset password', 30, DARK, a0, w='Bold', bg=OK)
        c.check(600, 330, 50, OK, a0, fd(T(0), .6) if T(0) > -.1 else 1)
    if m1 > .01:
        a = m1 * (1 - m2)
        envelope(c, 1320, 520, 1.0, a, col=BAD)
        c.text(1320, 500, 'Your password is:', 30, DIM, a, w='Medium', bg=CARD)
        c.text(1320, 560, 'sunshine', 44, PW, a, w='Bold', bg=CARD)
        flag(c, 1600, 380, 1.0, a, t)
    if m2 > .01:
        field(c, 360, 520, 'sunshine', PW, m2, 300)
        for k in range(3):
            y = 330 + k * 200; hk = 1.0 if k == 0 else fd(T(2), 2.0 + k * .6, .3)
            site(c, 1100, y, m2, hacked=hk)
            c.line([(520, 520), (970, y)], PW if hk < .5 else BAD, 4, m2 * .8)
        thief(c, 1520, 520, .9, m2 * fd(T(2), 1.2))

def s_recap(c, T, t):
    """Recap: three tiles in a row, each with a small picture."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', YE)], 1)
    cols = ((1, 'A scramble,', 'not your', 'password', HASH),
            (2, 'Salt + slow', 'make guessing', 'costly', SALT),
            (3, 'Emails your', 'password?', 'Red flag', BAD))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            blender(c, x, 420 + dy, .45, a, t, .5, SMOOTH, spin=1.0, bg=CARD)
        elif ln == 2:
            shaker(c, x - 80, 450 + dy, .8, a, t, bg=CARD); hourglass(c, x + 90, 440 + dy, .6, a, t, bg=CARD)
        else:
            envelope(c, x - 40, 450 + dy, .45, a, CARD, BAD); flag(c, x + 130, 440 + dy, .6, a, t, CARD)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A blender with a yellow password going in and a cyan scramble on top; kept clear of the bottom-right corner."""
    blender(c, 1500, 470, .9, 1, 1.0, .45, (60, 150, 200), spin=1.0)
    field(c, 1500, 160, 'sunshine', PW, 1, 330)
    hashbox(c, 1500, 800, H_SUN[:10] + '...', 1, size=32)

SCENES = [
 ('FORGOT IT?', ["Forget your password, and a good website can't tell you what it was.",
                 "Not because it's hiding it. Because it doesn't have it.",
                 "So how does it know you typed the right one?"], s_hook),
 ('THE BLENDER', ["When you sign up, the site runs your password through something called a hash.",
                  "Think of a blender. A strawberry goes in, a smoothie comes out. But you can't turn a smoothie back into a strawberry.",
                  "A hash works the same way. Your password goes in, and a long scramble of letters and numbers comes out. It only runs one way."], s_blender),
 ('THE CHECK', ["The site keeps that scramble, and throws your password away.",
                "Next time you log in, it blends whatever you typed, and compares the two scrambles.",
                "Same scramble, same password. You're in."], s_check),
 ('ONE LETTER', ["And the scramble is fussy. Here's sunshine, with a small s.",
                 "Now with a capital S. Same blender, and the scramble looks completely different.",
                 "So there's no such thing as almost right. Close guesses get no clues."], s_onechar),
 ('QUICK QUESTION', ["Quick question. If you and a stranger both pick the same password, do you get the same scramble?"], s_quiz),
 ('THE SALT', ["Without one extra step, yes. And that's a problem.",
               "A thief could blend millions of common passwords ahead of time, then simply look up any match.",
               "So sites add salt. A random string, different for every account, mixed in before blending.",
               "Same password, different salt, completely different scramble. The salt isn't even secret. It's stored right next to the scramble."], s_salt),
 ('SLOW ON PURPOSE', ["A thief who steals the scrambles can still guess. Blend password one two three, and see if it matches.",
                      "So password hashes are built to be slow on purpose.",
                      "A tiny wait for you is a heavy cost for someone guessing over and over. It doesn't make a weak password safe. It makes guessing expensive."], s_slow),
 ('THE RED FLAG', ["That's why, when you forget your password, you get a reset link, not your old password.",
                   "If a site ever emails you your actual password, it kept it in a form it could read. That's a red flag.",
                   "And don't reuse passwords. If one site leaks yours, thieves try it on your other accounts."], s_flag),
 ('RECAP', ["Three things to keep.",
            "One: a good website keeps a scramble of your password, not the password itself.",
            "Two: salt makes every scramble different, and slow hashing makes guessing costly.",
            "Three: a site that can email you your old password is a red flag.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, answer in the first seconds, why, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Does it know your ', INK), ('password', PW), ('?', INK)], sw_out(T, 1), size=80)
    headline(c, [('No. Only a ', INK), ('scramble', HASH)], sw_in(T, 1), size=84)
    db(c, 960, 470, 1.1, 1)
    field(c, 600, 760, 'sunshine', PW, 1 - .6 * hl(1), 320)
    c.cross(600, 760, 100, BAD, hl(1))
    hashbox(c, 1300, 760, H_SUN, hl(1), size=34)

def short_blend(c, T, t):
    """Line 0: password -> blender -> scramble. Line 1: log in, blend again, compare."""
    if T(1) < -.05:
        s_blender(c, lambda i: (T(0) - 99 if i == 1 else (T(0) - .01 if i == 2 else -99)), t, heads=False)
        headline(c, [('Like a ', INK), ('blender', HASH), (': one way only', INK)], 1, size=80)
    else:
        s_check(c, lambda i: (T(1) + 3.0 if i == 1 else (T(1) - 4.2 if i == 2 else -99)), t)

def short_salt(c, T, t):
    s_salt(c, lambda i: (T(0) + 3 if i == 2 else (T(0) - 1.6 if i == 3 else (5 if i == 0 else -99))), t, heads=False)
    headline(c, [('Plus ', INK), ('salt', SALT), (': unique per account', INK)], 1, size=80)

def short_flag(c, T, t):
    s_flag(c, lambda i: (T(0) + 5 if i == 0 else (T(0) - .01 if i == 1 else -99)), t, heads=False)
    headline(c, [('Emails your password? ', INK), ('Red flag', BAD)], 1, size=80)

SHORT_SCENES = [
 ('THE QUESTION', ["Does a website know your password?",
                   "A good one doesn't. It only keeps a scramble of it."], short_hook),
 ('THE HASH', ["Your password goes through a hash, like fruit in a blender. And you can't un-blend a smoothie.",
               "When you log in, the site blends what you typed, and checks that the two scrambles match."], short_blend),
 ('THE SALT', ["Good sites even add salt: a random extra bit, different for each account. So two people with the same password still get different scrambles."], short_salt),
 ('THE RED FLAG', ["So if a site ever emails you your old password, it kept something it shouldn't. That's a red flag."], short_flag),
 ('SO', ["So a good website never keeps your password.",
         "It keeps a scramble."], card("Not your password.", "A scramble.", size=84)),
]
SHORT_HITS = [(4, 1, 0.0)]
