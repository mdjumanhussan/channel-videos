"""Episode: who sets your phone's clock? (quartz drift, network time checks, round-trip delay, atomic clocks, UTC).
Sources: Explain that Stuff 'Quartz clocks and watches' (crystal shaped like a tuning fork; oscillates exactly 32,768 times a
second; divided by two 15 times to make one pulse a second; typical quartz clocks up to a second a day out, a few seconds a
month overall). NIST 'Keeping U.S. time' (phones have internal clocks that drift and are corrected by cell towers; towers
have GPS receivers; GPS satellites carry onboard atomic clocks; NIST's Internet Time Service runs around 20 servers and gets
more than a million hits per second). NIST news, 8 Mar 2016 (20 servers at 12 sites, linked to the NIST atomic-clock time
scale). Android Open Source Project 'Time source priority' (automatic time from Telephony (NITZ) and Network (NTP);
Android 12+ puts NTP first). Wikipedia 'Network Time Protocol' (four timestamps; round-trip delay minus server processing;
assumes equal delay both ways; usually within tens of milliseconds over the public internet). BIPM 'SI unit: second'
(caesium frequency fixed at 9 192 631 770 Hz). ITU 'Coordinated Universal Time: an overview' (UTC based on about 450
atomic clocks in 85 national time laboratories; computed by the BIPM as a weighted average).
The drift race and the round-trip numbers are drawings for teaching, labelled Illustrative."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = "Who Sets Your Phone's Clock?"
VOICE, SPEED = 'am_michael', 0.95
SHORT_HOOK = "Who sets your phone's clock?"           # 28 chars
HITS = [(0, 3, 0.0), (6, 1, 0.0), (8, 1, 0.0)]           # title line; the definition of a second; the answer
THUMB = ['WHO SETS', 'YOUR CLOCK?']                      # 4 words (vidIQ 2026 thumbnail study: median 5)
THUMB_COLS = [INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 3): 0.4, (3, 1): 1.6, (6, 1): 0.3, (8, 1): 0.3}
SHORT_PAUSES = {(0, 1): 0.3, (3, 1): 0.2}
CAPTION_FIXES = {
    'thirty-two thousand, seven hundred and sixty-eight': '32,768',
    'nine billion, one hundred and ninety-two million, six hundred and thirty-one thousand, seven hundred and seventy': '9,192,631,770',
}

# Colour code: time / clock = CY; drift / error = PK; atoms = YE; network = GR; world time = PU.
OR = (255, 150, 60); WH = (250, 250, 255); SCREEN = (8, 12, 30); METAL = (150, 160, 190)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=62, bg=BG):
    n = len(items)
    for i, it in enumerate(items):
        if it is None: continue
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        j = i + 1
        while j < n and items[j] is None: j += 1
        a_out = 1.0 if j >= n else (1 - fd(T(j), 0, .25) if T(j) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size, bg=bg)

def headline(c, parts, a, size=62, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    while tot > 1760: size -= 2; tot = sum(c.tw(p, size, 'Bold') for p, _ in parts)
    x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def pill(c, x, y, txt, col, a, size=30, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 46
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def small(c, x, y, txt, a, col=DIM, bg=BG, size=24):
    c.text(x, y, txt, size, col, a, w='Medium', bg=bg)

def hms(sec):
    sec = int(sec) % 86400
    h, m, s = sec // 3600, sec // 60 % 60, sec % 60
    return f'{(h % 12) or 12}:{m:02d}:{s:02d}'

# ---------- shapes ----------
def phone(c, x, y, s=1.0, a=1.0, top='', mid='', bot='', col=CY, bg=BG, glow=0.0):
    """Phone standing centred on (x, y): body, screen, three text rows."""
    if a <= .01: return
    w, h = 150 * s, 290 * s
    if glow > .01: c.rr(x - w - 24, y - h - 24, x + w + 24, y + h + 24, 70 * s, mix(col, .18 * glow, bg), a, bg=bg)
    c.rr(x - w, y - h, x + w, y + h, 46 * s, (44, 50, 84), a, outline=(90, 100, 150), ow=3, bg=bg)
    c.rr(x - w + 14 * s, y - h + 30 * s, x + w - 14 * s, y + h - 30 * s, 30 * s, SCREEN, a, bg=(44, 50, 84))
    c.rr(x - 30 * s, y - h + 12 * s, x + 30 * s, y - h + 20 * s, 4, (20, 24, 44), a, bg=(44, 50, 84))
    if top: c.text(x, y - 120 * s, top, 34 * s, DIM, a, w='Medium', bg=SCREEN)
    if mid:
        sz = 74 * s
        while c.tw(mid, sz, 'Bold') > 2 * w - 50 * s: sz -= 2
        c.text(x, y - 20 * s, mid, sz, col, a, w='Bold', bg=SCREEN)
    if bot: c.text(x, y + 80 * s, bot, 36 * s, YE, a, w='Bold', bg=SCREEN)

def clockface(c, x, y, r, sec, a=1.0, col=CY, bg=BG, label='', lcol=DIM):
    """Analogue clock showing `sec` seconds past twelve (minute and second hands)."""
    if a <= .01: return
    c.circ(x, y, r, CARD, a, outline=col, ow=5, bg=bg)
    for k in range(12):
        ang = k * math.pi / 6
        c.line([(x + r * .82 * math.sin(ang), y - r * .82 * math.cos(ang)), (x + r * .93 * math.sin(ang), y - r * .93 * math.cos(ang))], DIM, 4, a, CARD)
    am = sec / 3600 * 2 * math.pi; asec = sec / 60 * 2 * math.pi
    c.line([(x, y), (x + r * .62 * math.sin(am), y - r * .62 * math.cos(am))], INK, 8, a, CARD)
    c.line([(x, y), (x + r * .85 * math.sin(asec), y - r * .85 * math.cos(asec))], col, 4, a, CARD)
    c.circ(x, y, 9, col, a, bg=CARD)
    if label: c.text(x, y + r + 44, label, 32, lcol, a, w='Bold', bg=bg)

def fork(c, x, y, s, a, t=0.0, vib=0.0, bg=BG):
    """Quartz crystal cut as a tiny tuning fork; vib 0..1 makes the prongs shake."""
    if a <= .01: return
    q = (200, 225, 245)
    d = 10 * s * vib * math.sin(t * 60)
    c.rr(x - 26 * s, y + 40 * s, x + 26 * s, y + 190 * s, 14 * s, q, a, bg=bg)
    c.rr(x - 90 * s, y, x + 90 * s, y + 60 * s, 22 * s, q, a, bg=bg)
    c.rr(x - 90 * s - d, y - 230 * s, x - 40 * s - d, y + 40 * s, 22 * s, q, a, bg=bg)
    c.rr(x + 40 * s + d, y - 230 * s, x + 90 * s + d, y + 40 * s, 22 * s, q, a, bg=bg)
    if vib > .01:
        for side in (-1, 1):
            for k in range(3):
                xx = x + side * (115 + k * 26) * s
                c.line([(xx, y - 170 * s), (xx + side * 8 * s, y - 120 * s), (xx, y - 70 * s)], CY, 4, a * vib * (1 - k * .3), bg)

def tower(c, x, y, s, a, bg=BG, t=0.0, waves=0.0):
    """Cell tower with its base at (x, y)."""
    if a <= .01: return
    top = y - 330 * s
    c.line([(x - 70 * s, y), (x, top)], METAL, 7, a, bg); c.line([(x + 70 * s, y), (x, top)], METAL, 7, a, bg)
    for k in range(1, 5):
        yy = y - k * 66 * s; hw = 70 * s * (1 - k * 66 / 330)
        c.line([(x - hw, yy), (x + hw, yy)], METAL, 4, a, bg)
    c.rr(x - 18 * s, top - 30 * s, x + 18 * s, top + 30 * s, 6, GR, a, bg=bg)
    if waves > .01:
        for k in range(3):
            ph = (t * .8 + k / 3) % 1
            r = (40 + 110 * ph) * s
            for side in (-1, 1):
                pts = [(x + side * r * math.cos(u), top + r * math.sin(u)) for u in [(-.6 + .12 * j) for j in range(11)]]
                c.line(pts, GR, 4, a * waves * (1 - ph), bg)

def rack(c, x, y, s, a, bg=BG, t=0.0, label=''):
    """Server rack centred on (x, y) with blinking lights."""
    if a <= .01: return
    w, h = 130 * s, 200 * s
    c.rr(x - w, y - h, x + w, y + h, 18 * s, (40, 46, 80), a, outline=(90, 100, 150), ow=3, bg=bg)
    for k in range(4):
        yy = y - h + 30 * s + k * 92 * s
        c.rr(x - w + 20 * s, yy, x + w - 20 * s, yy + 66 * s, 10 * s, (24, 28, 54), a, bg=(40, 46, 80))
        for j in range(3):
            on = (int(t * 5 + k * 3 + j * 2) % 4) != 0
            c.circ(x + w - 50 * s - j * 30 * s, yy + 33 * s, 7 * s, GR if on else (40, 70, 60), a, bg=(24, 28, 54))
        c.rr(x - w + 40 * s, yy + 26 * s, x - 10 * s, yy + 40 * s, 5, (60, 70, 110), a, bg=(24, 28, 54))
    if label: c.text(x, y + h + 40 * s, label, 30, GR, a, w='Bold', bg=bg)

def satellite(c, x, y, s, a, bg=BG):
    if a <= .01: return
    c.rr(x - 40 * s, y - 40 * s, x + 40 * s, y + 40 * s, 10 * s, (210, 190, 120), a, bg=bg)
    for side in (-1, 1):
        x0 = x + side * 60 * s; x1 = x + side * 190 * s
        c.rr(min(x0, x1), y - 32 * s, max(x0, x1), y + 32 * s, 6 * s, (60, 90, 200), a, outline=(120, 150, 240), ow=2, bg=bg)
        c.line([(x + side * 40 * s, y), (x0, y)], METAL, 4, a, bg)
    c.circ(x, y, 14 * s, YE, a, bg=(210, 190, 120))

def caesium(c, x, y, s, a, t=0.0, bg=BG, wave=1.0, col=YE):
    """A caesium atom: nucleus, one orbit, an electron, and a little light wave ticking out."""
    if a <= .01: return
    c.circ(x, y, 150 * s, mix(col, .08, bg), a, bg=bg)
    c.circ(x, y, 38 * s, col, a, bg=mix(col, .08, bg))
    c.text(x, y, 'Cs', 30 * s, BG, a, w='Bold', bg=col)
    c.circ(x, y, 110 * s, None, a, outline=DIM, ow=3, bg=bg)
    ang = t * 2.2
    c.circ(x + 110 * s * math.cos(ang), y + 110 * s * math.sin(ang), 13 * s, CY, a, bg=bg)
    if wave > .01:
        pts = [(x + 160 * s + k * 6 * s, y + 26 * s * math.sin(k * .45 - t * 10)) for k in range(int(36 * wave))]
        if len(pts) > 1: c.line(pts, col, 5, a, bg)

def packet(c, x, y, a, col=GR, bg=BG, label=''):
    if a <= .01: return
    c.rr(x - 44, y - 28, x + 44, y + 28, 10, CARD, a, outline=col, ow=3, bg=bg)
    c.line([(x - 40, y - 24), (x, y + 4), (x + 40, y - 24)], col, 3, a, CARD)
    if label: c.text(x, y - 52, label, 26, col, a, w='Bold', bg=bg)

def lerp(p, q, f): return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)

# ---------- scenes ----------
def s_hook(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Midnight, New Year: millions of phones ', INK), ('flip together', CY)],
                     [('Nobody', PK), (' set them', INK)],
                     [('Rarely off by even ', INK), ('a second', CY)],
                     [('So who ', INK), ('sets your phone', YE), ('?', INK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m2 < .01:
        sec = 86395 + clamp(T(0) / 5.0) * 5 if T(0) > -.1 else 86395
        flip = sec >= 86400
        for k in range(5):
            x = 320 + k * 320; yy = 560 + (18 if k % 2 else 0)
            phone(c, x, yy, .78, a0, '31 Dec' if not flip else '1 Jan', hms(sec) if not flip else '12:00:00',
                  '' if not flip else 'New Year', YE if flip else CY, glow=fd(T(0), 1.1, .4) if flip else 0)
        if m1 > .01:
            pill(c, 960, 860, 'no one touched them', PK, m1, 32)
    else:
        sec = 30 + T(2)
        phone(c, 760, 560, 1.0, m2, 'now', hms(43200 + sec), '', CY, glow=.6)
        clockface(c, 1260, 520, 170, sec, m2, CY)
        if m3 > .01:
            c.circ(1580, 300, 70, YE, m3)
            c.text(1580, 302, '?', 90, BG, m3, w='Bold', bg=YE)

def s_crystal(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Your phone has its own ', INK), ('clock', CY), (' inside', INK)],
                     [('A quartz ', INK), ('tuning fork', CY), (': 32,768 shakes a second', INK)],
                     [('Halve it ', INK), ('15 times', YE), (' = one tick a second', INK)],
                     [('No crystal is perfect: it ', INK), ('drifts', PK)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m3 > .01:
        real = 10 + T(3) * 1.0
        mine = 10 + T(3) * 1.0 + 6 * fd(T(3), 1.0, 3.0)
        clockface(c, 640, 540, 210, real, m3, CY, label='real time', lcol=CY)
        clockface(c, 1280, 540, 210, mine, m3, PK, label='your clock', lcol=PK)
        pill(c, 960, 860, 'a typical quartz watch: up to 1 s a day', PK, m3 * fd(T(3), 1.5, .4), 30)
        small(c, 960, 262, 'Illustrative: drift sped up', m3, DIM)
        return
    if m1 < .01:
        phone(c, 760, 560, .9, a0, '', hms(43200 + 600 + t), '', CY)
        clockface(c, 1240, 540, 170, 600 + t, a0 * fd(T(0), 1.2, .4), CY, label='quartz watch', lcol=DIM)
        return
    if m2 < .01:
        fork(c, 800, 500, 1.2, m1, t, fd(T(1), .8, .4))
        n = int(32768 * fd(T(1), 1.4, 2.0))
        c.text(1380, 470, f'{n:,}', 96, CY, m1, w='Bold')
        small(c, 1380, 560, 'vibrations every second', m1, INK, size=34)
        small(c, 1380, 620, '(electricity keeps it shaking)', m1, DIM, size=28)
        return
    vals = [32768 >> k for k in range(16)]
    shown = int(clamp(T(2) / 2.6) * 16) + 1
    for k, v in enumerate(vals[:shown]):
        row, colk = divmod(k, 8)
        x = 250 + colk * 203; y = 420 + row * 230
        last = k == 15
        c.rr(x - 90, y - 60, x + 90, y + 60, 20, CARD, m2, outline=YE if last else DIM, ow=4 if last else 2)
        c.text(x, y, f'{v:,}', 40 if v > 999 else 52, YE if last else INK, m2, w='Bold', bg=CARD)
        if colk < 7 and k < shown - 1: c.arrow(x + 92, y, x + 112, y, DIM, 3, m2, 8)
    if shown >= 16:
        pill(c, 960, 820, '1 tick every second', YE, m2 * fd(T(2), 2.8, .4), 34)

def s_ask(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('So your phone ', INK), ('keeps checking', GR), (' the real time', INK)],
                     [('From a ', INK), ('cell tower', GR), (', or a ', INK), ('time server', GR), (' online', INK)],
                     [('Newer Android phones ask the ', INK), ('internet', GR), (' first', INK)]], size=60)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    phone(c, 400, 580, .85, a0, 'checking', hms(43200 + 630 + t), '', CY)
    if m1 < .01:
        for k in range(3):
            ph = (t * .6 + k / 3) % 1
            c.circ(400 + 200 + 120 * ph, 450 - 60 * ph, 10, GR, a0 * (1 - ph))
        c.text(1200, 540, '?', 200, GR, a0 * fd(T(0), 1.0, .4), w='Bold')
        small(c, 1200, 700, 'what time is it, exactly?', a0 * fd(T(0), 1.0, .4), GR, size=34)
        return
    tower(c, 1060, 820, 1.25, m1, t=t, waves=1.0)
    small(c, 1060, 860, 'cell tower', m1, GR, size=30)
    rack(c, 1560, 560, 1.0, m1 * fd(T(1), 1.3, .4), t=t, label='time server')
    for k, (tx, ty) in enumerate(((1060, 400), (1430, 470))):
        for j in range(2):
            ph = (t * .5 + j / 2 + k * .25) % 1
            p = lerp((560, 470), (tx, ty), ph)
            c.circ(p[0], p[1], 9, GR, m1 * (1 - abs(ph - .5) * 1.6) * (1 if k == 0 else fd(T(1), 1.3, .4)))
    if m2 > .01:
        c.rr(1380, 260, 1740, 330, 30, CARD, m2, outline=GR, ow=3)
        c.text(1560, 295, 'asked first', 32, GR, m2, w='Bold', bg=CARD)

def s_quiz(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('But the answer takes ', INK), ('time to travel', PK)],
                     [('So how is it still ', INK), ('exact', CY), ('? ', INK), ('Pause', YE), (' and guess', INK)]], size=60)
    m1 = hl(1)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    phone(c, 380, 580, .8, a0, '', hms(43200 + 640 + t), '', CY)
    rack(c, 1540, 560, 1.0, a0, t=t, label='time server')
    ph = clamp((T(0) % 3.2) / 2.6) if m1 < .01 else 1.0
    p = lerp((1380, 520), (560, 520), ph)
    packet(c, p[0], p[1], a0, GR, label='12:10:40')
    if m1 < .01:
        pill(c, 960, 760, 'already a little late', PK, a0 * fd(T(0), 2.0, .4), 32)
    else:
        c.circ(960, 760, 50, YE, m1)
        c.text(960, 760, '?', 64, BG, m1, w='Bold', bg=YE)
        k = int(clamp(T(1) / 1.8) * 3)
        for j in range(3): c.circ(1080 + j * 50, 760, 12, YE if j <= k else DIM, m1)

def s_trip(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('1: your phone notes when it ', INK), ('asks', CY)],
                     [('2, 3: the server stamps ', INK), ('arrived', GR), (' and ', INK), ('replied', GR)],
                     [('4: your phone notes when the ', INK), ('answer lands', CY)],
                     [('Take out the server pause, ', INK), ('halve the trip', YE), (', add it on', INK)],
                     [('Usually right to ', INK), ('a few hundredths', CY), (' of a second', INK)]], size=58)
    m1, m2, m3, m4 = hl(1), hl(2), hl(3), hl(4)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    xl, xr, yt, yb = 560, 1360, 300, 760
    c.line([(xl, yt), (xl, yb)], CY, 6, a0); c.line([(xr, yt), (xr, yb)], GR, 6, a0)
    c.text(xl, yb + 50, 'your phone', 32, CY, a0, w='Bold'); c.text(xr, yb + 50, 'time server', 32, GR, a0, w='Bold')
    pts = [((xl, 340), (xr, 470), 1, m1), ((xr, 560), (xl, 690), 3, m2)]
    def stamp(x, y, n, col, a, side):
        if a <= .01: return
        c.circ(x, y, 30, col, a); c.text(x, y, str(n), 34, BG, a, w='Bold', bg=col)
    stamp(xl, 340, 1, CY, a0, -1)
    if m1 > .01:
        f = fd(T(1), 0, .9)
        c.arrow(xl, 340, *lerp((xl, 340), (xr, 470), f), CY, 5, m1, 18)
        stamp(xr, 470, 2, GR, m1 * fd(T(1), .9, .3), 1)
        c.line([(xr + 50, 470), (xr + 50, 560)], YE, 5, m1 * fd(T(1), 1.4, .3))
        small(c, xr + 150, 515, 'server pause', m1 * fd(T(1), 1.4, .3), YE, size=28)
        stamp(xr, 560, 3, GR, m1 * fd(T(1), 1.8, .3), 1)
    if m2 > .01:
        f = fd(T(2), 0, .9)
        c.arrow(xr, 560, *lerp((xr, 560), (xl, 690), f), GR, 5, m2, 18)
        stamp(xl, 690, 4, CY, m2 * fd(T(2), .9, .3), -1)
        c.line([(xl - 60, 340), (xl - 60, 690)], PK, 5, m2 * fd(T(2), 1.2, .4))
        small(c, xl - 200, 515, 'round trip', m2 * fd(T(2), 1.2, .4), PK, size=28)
    if m3 > .01:
        b = m3 * (1 - m4)
        c.rr(620, 380, 1300, 640, 30, CARD, b, outline=YE, ow=4)
        c.text(960, 440, 'one-way delay', 34, YE, b, w='Bold', bg=CARD)
        c.text(960, 510, '(round trip - server pause) / 2', 34, INK, b, w='Medium', bg=CARD)
        c.text(960, 585, 'e.g. (60 ms - 20 ms) / 2 = 20 ms', 30, DIM, b * fd(T(3), 1.2, .4), w='Medium', bg=CARD)
        small(c, 960, 360, 'Illustrative numbers', b * fd(T(3), 1.2, .4), DIM)
    if m4 > .01:
        c.rr(620, 440, 1300, 580, 30, CARD, m4, outline=CY, ow=4)
        c.text(960, 490, 'over the internet', 34, CY, m4, w='Bold', bg=CARD)
        c.text(960, 540, 'usually within tens of milliseconds', 30, INK, m4, w='Medium', bg=CARD)

def s_servers(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('Where do the ', INK), ('servers', GR), (' get the time?', INK)],
                     [('From ', INK), ('atomic clocks', YE)],
                     [('NIST, USA: about 20 servers, ', INK), ('1,000,000+ requests a second', GR)],
                     [('Cell towers: ', INK), ('GPS satellites', CY), (' with atomic clocks', INK)]], size=58)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m3 > .01:
        satellite(c, 1260, 330, 1.0, m3)
        small(c, 1260, 420, 'atomic clocks on board', m3, YE, size=28)
        tower(c, 760, 780, 1.1, m3, t=t, waves=0)
        for j in range(3):
            ph = (t * .5 + j / 3) % 1
            p = lerp((1180, 380), (790, 410), ph)
            c.circ(p[0], p[1], 9, CY, m3 * (1 - ph))
        small(c, 760, 815, 'tower with a GPS receiver', m3, GR, size=28)
        return
    rack(c, 700, 560, 1.1, a0, t=t, label='time server')
    c.text(1000, 520, '?', 120, GR, a0 * (1 - m1), w='Bold')
    if m1 > .01:
        caesium(c, 1330, 520, 1.0, m1 * (1 - m2), t)
        c.arrow(1150, 540, 880, 540, YE, 5, m1 * (1 - m2), 18)
    if m2 > .01:
        n = int(1_000_000 * fd(T(2), .4, 2.2))
        c.text(1330, 480, f'{n:,}' + ('+' if n >= 1_000_000 else ''), 90, GR, m2, w='Bold')
        small(c, 1330, 570, 'requests every second', m2, INK, size=34)
        small(c, 1330, 630, "NIST's Internet Time Service", m2, DIM, size=28)

def s_atom(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[("An atomic clock doesn't count a crystal. It counts an ", INK), ('atom', YE)],
                     [('1 second = ', INK), ('9,192,631,770', YE), (' caesium ticks', INK)],
                     [('Every caesium atom is the same, ', INK), ('in every lab', CY)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    if m2 > .01:
        for k in range(4):
            x = 360 + k * 400
            c.rr(x - 170, 330, x + 170, 760, 30, CARD, m2 * fd(T(2), k * .25, .3), outline=CY, ow=3)
            caesium(c, x - 30, 520, .7, m2 * fd(T(2), k * .25, .3), t, CARD, .6)
            c.text(x, 700, ('Paris', 'Boulder', 'Tokyo', 'Sydney')[k], 32, INK, m2 * fd(T(2), k * .25, .3), w='Bold', bg=CARD)
        small(c, 960, 830, 'same atom, same count', m2, CY, size=32)
        return
    fork(c, 420, 560, .8, a0 * (1 - m1), t, .5)
    if m1 < .01: c.cross(420, 560, 120, PK, a0 * fd(T(0), 1.0, .3))
    caesium(c, 1000 if m1 < .01 else 520, 540, 1.3 if m1 < .01 else 1.1, a0 * fd(T(0), .8, .4), t)
    if m1 > .01:
        f = fd(T(1), .5, 4.5)
        n = int(9192631770 * f)
        c.text(1420, 500, f'{n:,}', 74, YE, m1, w='Bold')
        small(c, 1420, 580, 'cycles of the caesium signal', m1, INK, size=32)
        pill(c, 1420, 680, '= exactly 1 second', CY, m1 * fd(T(1), 5.0, .4), 34)

def s_world(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('But which ', INK), ('atomic clock', YE), (' is right?', INK)],
                     [('About ', INK), ('450 atomic clocks', YE), (' in ', INK), ('85 labs', CY), (' are compared', INK)],
                     [('The BIPM, near Paris, averages them: ', INK), ('UTC', PU)],
                     [("That's the time your phone ", INK), ('copies', CY)]], size=60)
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    gx, gy, gr = 760, 540, 300
    c.circ(gx, gy, gr, (22, 30, 66), a0, outline=(60, 80, 140), ow=3)
    for k in (-2, -1, 0, 1, 2):
        c.line([(gx - gr * math.cos(k * .5), gy + gr * math.sin(k * .5)), (gx + gr * math.cos(k * .5), gy + gr * math.sin(k * .5))], (50, 64, 120), 2, a0, (22, 30, 66))
    rng = [(math.cos(k * 2.39996) * (.25 + .7 * ((k * 37) % 11) / 11), math.sin(k * 2.39996) * (.25 + .7 * ((k * 53) % 13) / 13)) for k in range(40)]
    nshow = int(40 * fd(T(1), .2, 1.6)) if m1 > .01 else 4
    for k, (u, v) in enumerate(rng[:nshow]):
        x, y = gx + u * gr * .9, gy + v * gr * .9
        if m2 > .01:
            c.line([(x, y), lerp((x, y), (1350, 540), fd(T(2), .2 + k * .01, .8))], mix(YE, .35), 2, m2 * (1 - m3 * .5))
        c.circ(x, y, 8, YE, a0 * (1 if k < 4 else m1), bg=(22, 30, 66))
    if m1 < .01:
        for k in range(3):
            small(c, 1400, 380 + k * 110, ('12:00:00.000', '12:00:00.001', '11:59:59.999')[k], a0 * fd(T(0), .6 + k * .3, .3), YE, size=40)
        small(c, 1400, 700, 'Illustrative', a0 * fd(T(0), 1.4, .3), DIM)
    if m2 > .01:
        c.circ(1350, 540, 110, PU, m2)
        c.text(1350, 520, 'UTC', 64, INK, m2, w='Bold', bg=PU)
        c.text(1350, 580, 'world time', 26, INK, m2, w='Medium', bg=PU)
        small(c, 1350, 690, 'BIPM, near Paris', m2, PU, size=30)
    if m3 > .01:
        c.arrow(1470, 540, 1590, 540, CY, 5, m3, 16)
        phone(c, 1720, 540, .55, m3, '', 'UTC', '', CY)

def s_answer(c, T, t, hd=True):
    hl = lambda i: hl_(T, i)
    if hd:
        heads(c, T, [[('So who ', INK), ('sets your phone', YE), ('?', INK)],
                     [('A chain: ', INK), ('atomic clocks', YE), (' > ', INK), ('servers + satellites', GR), (' > ', INK), ('you', CY)],
                     [('Your crystal ticks in between. Each check ', INK), ('fixes the slip', GR)]], size=58)
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    xs = (330, 760, 1190, 1600)
    if m1 < .01:
        phone(c, 960, 560, 1.0, a0, '', hms(43200 + 700 + t), '', CY)
        c.circ(1300, 330, 60, YE, a0); c.text(1300, 332, '?', 76, BG, a0, w='Bold', bg=YE)
        return
    for k in range(4):
        on = fd(T(1), .3 + k * .9, .4)
        if k < 3: c.arrow(xs[k] + 120, 520, xs[k + 1] - 120, 520, DIM, 5, m1 * fd(T(1), .3 + (k + 1) * .9, .3), 16)
        if k == 0: caesium(c, xs[k], 520, .75, m1 * on, t, wave=0)
        if k == 1:
            c.circ(xs[k], 520, 95, PU, m1 * on); c.text(xs[k], 520, 'UTC', 50, INK, m1 * on, w='Bold', bg=PU)
        if k == 2:
            rack(c, xs[k] - 50, 520, .55, m1 * on, t=t); satellite(c, xs[k] + 70, 360, .45, m1 * on)
        if k == 3: phone(c, xs[k], 500, .55, m1 * on, '', hms(43200 + 700 + t), '', CY, glow=m2)
        c.text(xs[k], 730, ('atomic clocks', 'world time', 'servers', 'your phone')[k], 32, (YE, PU, GR, CY)[k], m1 * on, w='Bold')
    if m2 > .01:
        fork(c, 1600, 820, .2, m2, t, .6)
        c.check(1700, 810, 40, GR, m2, fd(T(2), .6, .6))

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    rows = ((1, 'Your phone\'s crystal clock drifts', 'so it keeps checking the real time', PK),
            (2, 'It asks a server or a cell tower', 'and times the round trip to correct the delay', GR),
            (3, 'The time comes from atomic clocks', 'hundreds of them, averaged into UTC', YE))
    for ln, l1, l2, col in rows:
        m = hl(ln); y = 290 + (ln - 1) * 175; dx = 60 * (1 - m); a = .35 + .65 * m
        c.rr(260 + dx, y, 1660 + dx, y + 145, 30, CARD, a, outline=col, ow=4)
        c.text(330 + dx, y + 72, str(ln), 64, col, a, 'lm', w='Bold', bg=CARD)
        if ln == 1: clockface(c, 480 + dx, y + 72, 46, 610, a, PK, bg=CARD)
        elif ln == 2: c.arrow(440 + dx, y + 72, 520 + dx, y + 72, GR, 6, a, 16)
        else: c.circ(480 + dx, y + 72, 34, YE, a, bg=CARD)
        c.text(580 + dx, y + 52, l1, 40, col, a, 'lm', w='Bold', bg=CARD)
        c.text(580 + dx, y + 102, l2, 32, INK, a, 'lm', w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    phone(c, 1540, 540, 1.25, 1, '1 Jan', '12:00:00', 'New Year', CY, glow=1)
    caesium(c, 1250, 260, .6, 1, 1.0, wave=0)

SCENES = [
 ('THE QUESTION', ["At midnight on New Year's Eve, millions of phones changed to the new year at the same moment.",
                   "Nobody set them.",
                   "And your phone's clock is rarely off by even a second.",
                   "So who sets it?"], s_hook),
 ('THE CRYSTAL', ["Your phone does have its own clock inside, a bit like a quartz watch.",
                  "A tiny quartz crystal, shaped like a tuning fork, shakes exactly thirty-two thousand, seven hundred and sixty-eight times a second.",
                  "A chip halves that number fifteen times, and gets one tick every second.",
                  "But no crystal is perfect. A typical quartz watch can drift by up to a second a day."], s_crystal),
 ('THE CHECK', ["So your phone keeps checking. It asks the network for the real time.",
                "The answer comes from the cell tower, or from a time server on the internet.",
                "Newer Android phones ask the internet server first."], s_ask),
 ('QUICK QUESTION', ["But a message takes time to travel. By the time the answer arrives, it's already a little late.",
                     "So how can the time still be exact? Pause and guess."], s_quiz),
 ('THE ROUND TRIP', ["Your phone notes the moment it sends the question.",
                     "The server stamps when the question arrived, and when it sent the reply.",
                     "Then your phone notes when the answer lands.",
                     "Take out the server's own pause, halve the round trip, and add that on.",
                     "Over the internet, that's usually right to within a few hundredths of a second."], s_trip),
 ('THE SOURCE', ["So where do the time servers get the time?",
                 "From atomic clocks.",
                 "In the US, the national lab NIST runs about twenty time servers. They get more than a million requests every second.",
                 "Cell towers get theirs from GPS satellites, which carry atomic clocks on board."], s_servers),
 ('THE ATOM', ["An atomic clock doesn't count a crystal. It counts an atom.",
               "Officially, one second is nine billion, one hundred and ninety-two million, six hundred and thirty-one thousand, seven hundred and seventy ticks of a caesium atom.",
               "Every caesium atom is the same, so the count is the same in every lab on Earth."], s_atom),
 ('WORLD TIME', ["But which atomic clock is right?",
                 "About four hundred and fifty atomic clocks, in eighty-five labs around the world, are compared.",
                 "An office near Paris, called the B I P M, averages them into one world time, called U T C.",
                 "That's the time your phone is quietly copying."], s_world),
 ('THE ANSWER', ["So who sets your phone's clock?",
                 "A chain. Hundreds of atomic clocks, then time servers and satellites, then your phone.",
                 "Its own crystal keeps it ticking in between, and every check fixes the slip."], s_answer),
 ('RECAP', ["Three things to remember.",
            "One: your phone's crystal clock drifts, so it keeps checking the real time.",
            "Two: it asks a time server or a cell tower, and times the round trip to correct for the delay.",
            "Three: the time itself comes from atomic clocks, averaged into one world time called U T C.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]
CAPTION_FIXES.update({'B I P M': 'BIPM', 'U T C': 'UTC', 'four hundred and fifty': '450', 'eighty-five': '85', 'about twenty': 'about 20'})

# ---------- the Short: its own complete mini-story ----------
def short_hook(c, T, t):
    """Line 0: the phones flip at midnight (s_hook 0); line 1: nobody set them, so who? (s_hook 1, then 3 without 2)."""
    s_hook(c, lambda i: (T(0) if i == 0 else (T(1) if i == 1 else -99)), t, hd=False)
    a0 = fd(T(0), 0, .3) if T(0) > -.1 else 1.0
    headline(c, [('Midnight: millions of phones ', INK), ('flip together', CY)], a0 * (1 - hl_(T, 1)))
    headline(c, [('Nobody', PK), (' set them. So ', INK), ('who did', YE), ('?', INK)], hl_(T, 1))

def short_crystal(c, T, t):
    """Line 0: phone + watch (s_crystal 0); line 1: the drift race (s_crystal 3)."""
    s_crystal(c, lambda i: (T(0) if i == 0 else (T(1) if i in (1, 2, 3) and T(1) > -.1 else -99)), t, hd=False)
    headline(c, [('Your phone has a ', INK), ('quartz clock', CY), (' inside', INK)], fd(T(0), 0, .3) * (1 - hl_(T, 1)))
    headline(c, [('But it ', INK), ('drifts', PK), (', a little every day', INK)], hl_(T, 1))

def short_check(c, T, t):
    """Line 0: asks a tower or server (s_ask 1); line 1: times the round trip (s_trip, all stamps)."""
    if T(1) < -.05:
        s_ask(c, lambda i: (T(0) if i == 0 else (T(0) - .2 if i == 1 else -99)), t, hd=False)
        headline(c, [('It keeps asking a ', INK), ('cell tower', GR), (' or ', INK), ('time server', GR)], fd(T(0), 0, .3))
    else:
        s_trip(c, lambda i: (T(1) + 3 if i == 0 else (T(1) + 2 - i * .6 if i in (1, 2) else -99)), t, hd=False)
        headline(c, [('It times the ', INK), ('round trip', PK), (' to cancel the delay', INK)], fd(T(1), 0, .3))

def short_source(c, T, t):
    """Line 0: servers get time from atomic clocks (s_atom 0); line 1: 450 clocks averaged into UTC (s_world 1-2)."""
    if T(1) < -.05:
        s_atom(c, lambda i: (T(0) if i == 0 else -99), t, hd=False)
        headline(c, [('The servers copy ', INK), ('atomic clocks', YE)], fd(T(0), 0, .3))
    else:
        s_world(c, lambda i: (T(1) + 2 if i == 0 else (T(1) if i == 1 else (T(1) - 2.2 if i == 2 else -99))), t, hd=False)
        headline(c, [('About ', INK), ('450', YE), (', averaged into one world time: ', INK), ('UTC', PU)], fd(T(1), 0, .3))

SHORT_SCENES = [
 ('THE QUESTION', ["At midnight on New Year's Eve, millions of phones changed over at the same moment.",
                   "Nobody set them. So who did?"], short_hook),
 ('THE DRIFT', ["Your phone has its own quartz clock inside, like a watch.",
                "But no crystal is perfect, so it drifts a little every day."], short_crystal),
 ('THE CHECK', ["So it keeps asking the network for the real time, from a cell tower or a time server.",
                "It even times the round trip, to cancel out the delay."], short_check),
 ('THE SOURCE', ["And those servers get their time from atomic clocks, which count the ticks of caesium atoms.",
                 "About four hundred and fifty of them, around the world, are averaged into one world time."], short_source),
 ('SO', ["So your phone is set by atomic clocks.",
         "Its own crystal just fills the gaps."], card('Set by atomic clocks.', 'Your phone just copies them.', size=80)),
]
SHORT_HITS = [(4, 0, 0.0)]
