"""Episode: What Your Phone Sees That You Can't (a TV remote's infrared flash on a phone camera: the visible band, the remote's coded pulses, the 38 kHz flicker, silicon sensors, IR-blocking filters, the remote test)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Infrared on Your Phone Camera'                # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Why can your phone see this flash?'            # headline on the vertical Short
HITS = [(0, 2, 0.0), (5, 0, 0.0)]                            # "Your phone is seeing light you can't", "It's the ordinary sensor"
THUMB = ['YOUR EYES', "CAN'T SEE", 'THIS LIGHT']
THUMB_COLS = [GR, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.1
PAUSES = {(0, 1): 0.6, (2, 1): 0.4, (4, 0): 3.4, (7, 1): 0.4}
SHORT_PAUSES = {}
QZ = 10.1                                                    # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {'thirty-eight thousand': '38,000', 'a thousand nanometres': '1,000 nanometres'}

# Colour code kept in every scene:
# infrared (invisible light) purple, visible light yellow, the camera / sensor cyan, the eye green, the code pulses pink.
IR = PU; VIS = YE; CAM = CY; EYE = GR; CODE = PK
QUIZ = (54, 30, 22); QUIZ2 = (90, 52, 36)
BODY = (44, 48, 70); BTN = (86, 92, 124); SCREEN = (10, 12, 26); PHONE = (70, 76, 110); TV = (30, 34, 56)
DARK = (20, 22, 38)
hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0
sw_out = lambda T, i: 1 - fd(T(i), 0, .25) if T(i) > -.1 else 1.0
sw_in = lambda T, i: fd(T(i), .25, .35) if T(i) > -.1 else 0.0
RAINBOW = [(150, 90, 255), (70, 110, 255), (60, 200, 255), (80, 220, 120), (240, 230, 70), (255, 160, 50), (240, 60, 60)]

def headline(c, parts, a, size=84, y=172, bg=BG):
    """3 to 6 word headline with one key word in colour (most mobile viewers watch muted)."""
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def blink(t, rate=5.0):
    """Remote-style burst: on/off pattern, 1 when lit."""
    ph = (t * rate) % 1
    return 1.0 if ph < .55 else 0.0

# ---------- drawing helpers ----------
def remote(c, x, y, s, a, lit=0.0, bg=BG):
    """A TV remote lying sideways, its infrared LED at the right-hand end (x + 230 s)."""
    if a <= .01: return
    c.rr(x - 230 * s, y - 52 * s, x + 230 * s, y + 52 * s, 40 * s, BODY, a, outline=(70, 76, 108), ow=3, bg=bg)
    c.circ(x - 160 * s, y, 20 * s, CODE, a, bg=BODY)                                        # power button
    for k in range(3):
        for j in range(2):
            c.rr(x - 100 * s + k * 62 * s, y - 32 * s + j * 40 * s, x - 62 * s + k * 62 * s, y - 6 * s + j * 40 * s, 8 * s, BTN, a, bg=BODY)
    c.rr(x + 110 * s, y - 34 * s, x + 170 * s, y + 34 * s, 14 * s, BTN, a, bg=BODY)          # volume rocker
    c.rr(x + 212 * s, y - 20 * s, x + 238 * s, y + 20 * s, 8 * s, (60, 56, 80), a, bg=BODY)  # the dark LED window

def led_glow(c, x, y, r, a, col=IR, bg=BG):
    if a <= .01: return
    for k, f in enumerate((1.0, .55, .25)):
        c.circ(x, y, r * (1 + k * .9), col, a * f * (.9 if k else 1), bg=bg)
    c.circ(x, y, r * .5, (240, 225, 255), a, bg=col)

def phone(c, x, y, s, a, bg=BG):
    """A phone standing upright; returns the screen box (x0, y0, x1, y1)."""
    if a <= .01: return (0, 0, 0, 0)
    c.rr(x - 150 * s, y - 290 * s, x + 150 * s, y + 290 * s, 40 * s, PHONE, a, bg=bg)
    sx0, sy0, sx1, sy1 = x - 132 * s, y - 262 * s, x + 132 * s, y + 262 * s
    c.rr(sx0, sy0, sx1, sy1, 26 * s, SCREEN, a, bg=PHONE)
    c.circ(x, y - 240 * s, 7 * s, (40, 44, 70), a, bg=SCREEN)
    return (sx0, sy0, sx1, sy1)

def eye(c, x, y, s, a, col=EYE, shut=0.0, bg=BG):
    """A simple eye: almond outline and iris."""
    if a <= .01: return
    h = 46 * s * (1 - shut)
    top = [(x - 90 * s + 180 * s * u / 20, y - h * math.sin(math.pi * u / 20)) for u in range(21)]
    bot = [(x - 90 * s + 180 * s * u / 20, y + h * math.sin(math.pi * u / 20)) for u in range(21)]
    c.line(top, col, 7 * s, a, bg=bg); c.line(bot, col, 7 * s, a, bg=bg)
    if shut < .5:
        c.circ(x, y, 30 * s, col, a, bg=bg); c.circ(x, y, 13 * s, DARK, a, bg=col)

def wiggle(c, x0, y0, x1, y1, a, t, col=IR, w=6, amp=12, cyc=4, head=True, bg=BG):
    """A wavy arrow: light travelling."""
    if a <= .01: return
    L = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = []
    for k in range(41):
        u = k / 40; o = amp * math.sin(u * cyc * 6.283 - t * 8)
        pts.append((x0 + (x1 - x0) * u + nx * o, y0 + (y1 - y0) * u + ny * o))
    c.line(pts, col, w, a, bg=bg)
    if head: c.arrow(pts[-3][0], pts[-3][1], x1, y1, col, w, a, 18)

def spectrum(c, x0, x1, y, h, a, ir=1.0, irw=None, bg=BG):
    """The visible band as a rainbow strip from x0 to x1; then a dark-purple infrared band of width irw."""
    if a <= .01: return
    n = 70; w = (x1 - x0) / n
    for k in range(n):
        u = k / (n - 1) * (len(RAINBOW) - 1); i = min(int(u), len(RAINBOW) - 2); f = u - i
        col = tuple(int(RAINBOW[i][j] + (RAINBOW[i + 1][j] - RAINBOW[i][j]) * f) for j in range(3))
        c.rr(x0 + k * w, y - h / 2, x0 + (k + 1) * w + 1, y + h / 2, 0, col, a, bg=bg)
    if ir > .01:
        irw = irw or (x1 - x0) * .45
        c.rr(x1, y - h / 2, x1 + irw * ir, y + h / 2, 0, (46, 30, 84), a, bg=bg)
        for k in range(int(irw * ir / 36)):
            xx = x1 + 14 + k * 36
            c.line([(xx, y + h / 2 - 8), (xx + 22, y - h / 2 + 8)], IR, 5, a * .8, bg=(46, 30, 84))

def tv(c, x, y, s, a, vol=0.0, bg=BG):
    if a <= .01: return
    c.rr(x - 230 * s, y - 150 * s, x + 230 * s, y + 140 * s, 18 * s, (70, 76, 110), a, bg=bg)
    c.rr(x - 214 * s, y - 134 * s, x + 214 * s, y + 110 * s, 10 * s, TV, a, bg=(70, 76, 110))
    c.rr(x - 50 * s, y + 140 * s, x + 50 * s, y + 170 * s, 6 * s, (70, 76, 110), a, bg=bg)
    c.circ(x + 190 * s, y + 126 * s, 8 * s, IR, a, bg=(70, 76, 110))                         # the receiver window
    if vol > .01:   # a volume bar on the TV screen
        c.rr(x - 150 * s, y + 40 * s, x + 150 * s, y + 70 * s, 8 * s, (50, 56, 90), a, bg=TV)
        c.rr(x - 150 * s, y + 40 * s, x - 150 * s + 300 * s * vol, y + 70 * s, 8 * s, GR, a, bg=TV)
        c.text(x, y - 10 * s, 'VOL', 40 * s, INK, a, w='Bold', bg=TV)

def pulses(c, x0, y, x1, h, a, t, col=CODE, pattern=(1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1), scroll=True, bg=BG):
    """A row of on/off pulses (the remote's code) scrolling to the right."""
    if a <= .01: return
    n = len(pattern); w = (x1 - x0) / n; off = (t * 1.2 % 1) * w if scroll else 0
    pts = []
    for k in range(-1, n):
        b = pattern[k % n]; xa = x0 + k * w + off; xb = xa + w
        yy = y - h if b else y
        pts += [(max(x0, xa), yy), (min(x1, xb), yy)]
    pts = [p for p in pts if x0 <= p[0] <= x1]
    c.line(pts, col, 6, a, bg=bg)

def sensor(c, x, y, s, a, glow=0.0, bg=BG):
    """A camera sensor: a grid of pixel wells; glow lights some of them purple."""
    if a <= .01: return
    c.rr(x - 200 * s, y - 160 * s, x + 200 * s, y + 160 * s, 16 * s, (60, 66, 100), a, outline=CAM, ow=4, bg=bg)
    for i in range(7):
        for j in range(6):
            px, py = x - 170 * s + i * 50 * s, y - 135 * s + j * 50 * s
            g = glow * (.5 + .5 * math.sin(i * 1.3 + j * .9)) if glow > .01 else 0
            c.rr(px, py, px + 40 * s, py + 40 * s, 6 * s, mix(IR, g, (28, 32, 60)), a, bg=(60, 66, 100))

# ---------- scenes ----------
def s_trick(c, T, t):
    """Frame one: the wow. Remote on the left, phone on the right; the phone screen shows the flash, the real remote shows nothing."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Point a ', INK), ('remote', CODE), (' at your ', INK), ('phone camera', CAM)], sw_out(T, 1), size=80)
    headline(c, [('Your eyes see ', INK), ('nothing', EYE)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Your phone sees ', INK), ('light you can\'t', IR)], sw_in(T, 2), size=80)
    on = blink(t)
    # the real remote: its tip stays dark to our eyes
    remote(c, 470, 520, 1.0, 1)
    c.text(470, 640, 'what you see', 38, EYE, 1, w='Bold')
    eye(c, 470, 760, .8, 1)
    c.text(700, 420, 'nothing', 36, DIM, hl(1), w='Bold')
    c.arrow(700, 445, 700, 500, DIM, 4, hl(1), 14)
    # the phone pointed at the remote: its screen shows the remote and a purple flash
    sx0, sy0, sx1, sy1 = phone(c, 1400, 540, 1.0, 1)
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    remote(c, cx - 30, cy, .45, 1, bg=SCREEN)
    led_glow(c, cx - 30 + 230 * .45, cy, 22, on, IR, bg=SCREEN)
    c.text(1400, 860, 'what the camera sees', 38, CAM, 1, w='Bold')
    m2 = hl(2)
    if m2 > .01:
        c.rr(cx - 30 + 230 * .45 - 60, cy - 60, cx - 30 + 230 * .45 + 60, cy + 60, 20, None, m2, outline=VIS, ow=5, bg=SCREEN)

def s_band(c, T, t):
    """The spectrum: the eye's narrow visible band, violet to red, then infrared just past red."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Your eyes see a ', INK), ('narrow band', VIS)], sw_out(T, 1))
    headline(c, [('Just past red: ', INK), ('infrared', IR)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Your remote ', INK), ('glows in infrared', IR)], sw_in(T, 2))
    m0, m1, m2 = hl(0), hl(1), hl(2)
    x0, x1 = 300, 1120; y = 470
    spectrum(c, x0, x1, y, 120, 1, ir=m1, irw=520)
    c.text(x0, y + 105, 'violet', 38, (170, 120, 255), 1, w='Bold')
    c.text(x1 - 40, y + 105, 'red', 38, (240, 80, 80), 1, w='Bold')
    # the eye's range bracket
    c.line([(x0, y - 90), (x0, y - 110), (x1, y - 110), (x1, y - 90)], EYE, 5, m0)
    c.text((x0 + x1) / 2, y - 150, 'what eyes detect', 38, EYE, m0, w='Bold')
    c.text((x0 + x1) / 2, y + 170, 'about 380 to 700 nanometres', 36, DIM, m0, w='Medium')
    if m1 > .01:
        c.text(x1 + 260, y - 150, 'infrared', 42, IR, m1, w='Bold')
        c.text(x1 + 330, y + 105, 'real light, invisible to us', 34, IR, m1, w='Medium')
        eye(c, x1 + 380, y + 270, .7, m1, DIM, shut=.65)
        c.cross(x1 + 380, y + 270, 60, CODE, m1)
    if m2 > .01:
        remote(c, 920, 790, .7, m2)
        led_glow(c, 920 + 230 * .7, 790, 16, m2 * blink(t) * .9, IR)
        wiggle(c, 920 + 230 * .7 + 30, 770, x1 + 110, y + 75, m2, t, IR, 6, 10, 3)

def s_code(c, T, t):
    """The remote's LED flashes a pattern of pulses; the TV's sensor reads it and turns the volume up."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A tiny ', INK), ('infrared LED', IR)], sw_out(T, 1))
    headline(c, [('Each button: a ', INK), ('code of flashes', CODE)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('The TV ', INK), ('reads the pattern', CODE)], sw_in(T, 2))
    m0, m1, m2 = hl(0), hl(1), hl(2)
    remote(c, 420, 560, 1.0, 1)
    lx = 420 + 230
    if m0 > .01:
        c.arrow(lx + 10, 430, lx - 4, 500, IR, 5, m0 * (1 - m1 * .6), 16)
        c.text(lx - 20, 400, 'LED', 40, IR, m0 * (1 - m1 * .6), w='Bold')
        led_glow(c, lx, 560, 16, m0 * (blink(t, 2.2) if m1 < .01 else 0), IR)
    if m1 > .01:
        led_glow(c, lx, 560, 16, m1 * blink(t, 6), IR)
        c.rr(130, 660, 710, 740, 24, CARD, m1, outline=CODE, ow=3)
        c.text(420, 700, 'you press: volume up', 36, CODE, m1, w='Bold', bg=CARD)
        pulses(c, lx + 60, 590, 1320, 70, m1, t)
        c.text(990, 640, 'on  off  on on  off ...', 32, DIM, m1 * (1 - m2), w='Medium')
    tv(c, 1560, 520, 1.0, 1, vol=.35 + .5 * fd(T(2), .6, 1.4) if m2 > .01 else 0.0)
    if m2 > .01:
        c.arrow(1800, 720, 1756, 655, IR, 5, m2, 16)
        c.text(1800, 760, 'sensor', 36, IR, m2, w='Bold')
        c.check(1560, 780, 44, GR, m2, fd(T(2), .9, .6))

def s_flicker(c, T, t):
    """Zoom into one pulse: it flickers about 38,000 times a second; the TV listens only for that, not lamps or sunlight."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Each flash ', INK), ('flickers', CODE), (' too', INK)], sw_out(T, 1))
    headline(c, [('The TV listens for ', INK), ('that flicker', CODE)], sw_in(T, 1))
    m0, m1 = hl(0), hl(1)
    # one long pulse at the top, then a zoom box showing its fast flicker
    pulses(c, 220, 360, 1700, 60, 1, t, pattern=(0, 1, 1, 1, 0, 0, 1, 0), scroll=False)
    c.rr(560, 290, 900, 380, 10, None, m0, outline=VIS, ow=4)
    c.line([(560, 380), (240, 470)], VIS, 3, m0); c.line([(900, 380), (1680, 470)], VIS, 3, m0)
    c.rr(240, 470, 1680, 680, 24, CARD, m0, outline=VIS, ow=3)
    if m0 > .01:
        pts = []
        for k in range(36):
            xa = 270 + k * 38; up = k % 2 == 0
            pts += [(xa, 520 if up else 630), (xa + 38, 520 if up else 630)]
        c.line(pts, CODE, 5, m0, bg=CARD)
        c.text(960, 730, 'about 38,000 flickers a second', 46, CODE, m0, w='Bold')
    if m1 > .01:
        for k, (x, lab) in enumerate(((560, 'lamp'), (960, 'sunlight'), (1360, 'remote'))):
            c.rr(x - 150, 790, x + 150, 870, 22, CARD, m1, outline=(60, 66, 110), ow=3)
            c.text(x - 30, 830, lab, 38, INK, m1, w='Bold', bg=CARD)
            if k < 2: c.cross(x + 100, 830, 40, DIM, m1)
            else: c.check(x + 100, 830, 40, GR, m1, fd(T(1), .5, .6))

def s_quiz(c, T, t):
    """Mid-video question with a countdown, on a warm brown pattern-interrupt background."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('What lets your ', INK), ('phone', CAM), (' see it?', INK)], 1, bg=QUIZ, size=76)
    for k, txt in enumerate(('A   A special infrared lens', 'B   The ordinary camera sensor')):
        u = fd(t, .8 + .3 * k)
        c.rr(200, 360 + k * 200, 1240, 500 + k * 200, 26, QUIZ2, u, outline=(170, 120, 90), ow=3, bg=QUIZ)
        c.text(250, 430 + k * 200, txt, 54, INK, u, 'lm', 'Bold', bg=QUIZ2)
    phone(c, 1560, 520, .62, fd(t, .5), bg=QUIZ)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1560, 790, 70, VIS, u, bg=QUIZ); c.text(1560, 790, str(k) if k else '?', 70, DARK, u, w='Bold', bg=VIS)

def s_sensor(c, T, t):
    """It's B: silicon sensors respond past red, out to about 1,000 nm; the eye's band vs the sensor's band."""
    hl = lambda i: hl_(T, i)
    headline(c, [("It's B: the ", INK), ('sensor', CAM)], sw_out(T, 1))
    headline(c, [('Silicon reacts ', INK), ('past red', IR)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Infrared shows up as ', INK), ('purple', IR)], sw_in(T, 2))
    m0, m1, m2 = hl(0), hl(1), hl(2)
    if m1 < .99:
        sensor(c, 960, 540, 1.1, 1 - m1, glow=.0)
        c.text(960, 760, 'camera sensor: made of silicon', 40, CAM, m0 * (1 - m1), w='Bold')
        for k in range(3):
            wiggle(c, 300, 380 + k * 110, 700, 420 + k * 70, m0 * (1 - m1), t + k, (VIS, IR, (240, 80, 80))[k], 6, 10, 4)
    if m1 > .01:
        x0, x1 = 260, 1000; y = 450
        spectrum(c, x0, x1, y, 100, m1, ir=1, irw=560)
        c.line([(x0, y - 80), (x0, y - 100), (x1, y - 100), (x1, y - 80)], EYE, 5, m1)
        c.text((x0 + x1) / 2, y - 135, 'your eyes', 40, EYE, m1, w='Bold')
        c.line([(x0, y + 80), (x0, y + 100), (x1 + 560, y + 100), (x1 + 560, y + 80)], CAM, 5, m1)
        c.text((x0 + x1 + 560) / 2, y + 140, 'a silicon camera sensor', 40, CAM, m1, w='Bold')
        c.text(x1 + 560, y - 90, 'to about 1,000 nm', 34, IR, m1, 'rm', 'Bold')
        c.text(x0, y + 190, '380 nm', 30, DIM, m1, 'lm', 'Medium'); c.text(x1, y + 190, '700 nm', 30, DIM, m1, 'mm', 'Medium')
    if m2 > .01:
        sx0, sy0, sx1, sy1 = phone(c, 1560, 735, .42, m2)
        led_glow(c, 1560, 735, 18, m2 * blink(t), IR, bg=SCREEN)
        c.text(1250, 735, 'often a faint purple', 36, IR, m2, 'rm', 'Bold')

def s_filter(c, T, t):
    """Cameras carry a filter that blocks most infrared; a little gets through, enough for a bright flash up close."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Most cameras ', INK), ('block', CODE), (' infrared', IR)], sw_out(T, 1))
    headline(c, [('But a little ', INK), ('gets through', IR)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Some phones show it ', INK), ('better', CAM)], sw_in(T, 2))
    m0, m1, m2 = hl(0), hl(1), hl(2)
    fx = 960
    # incoming light from the left: yellow (visible) and purple (infrared)
    for k in range(2):
        wiggle(c, 200, 420 + k * 70, fx - 30, 420 + k * 70, 1, t + k, VIS, 6, 10, 4)
    for k in range(3):
        wiggle(c, 200, 600 + k * 60, fx - 30, 600 + k * 60, 1, t + k + .5, IR, 6, 10, 4)
    c.text(300, 360, 'visible', 36, VIS, 1, w='Bold'); c.text(300, 820, 'infrared', 36, IR, 1, w='Bold')
    # the filter
    c.rr(fx - 22, 340, fx + 22, 800, 12, (70, 110, 200), max(.3, m0), outline=CAM, ow=3)
    c.text(fx, 845, 'IR-blocking filter', 38, CAM, m0, w='Bold')
    # out the other side: visible passes; most infrared stopped, one thin purple line gets through
    for k in range(2):
        wiggle(c, fx + 30, 420 + k * 70, 1400, 420 + k * 70, 1, t + k, VIS, 6, 10, 4)
    if m0 > .01:
        for k in range(3): c.cross(fx + 60, 600 + k * 60, 30, CODE, m0 * (1 - (m1 if k == 1 else 0)))
        c.text(1500, 300, 'so photos look natural', 36, INK, m0 * (1 - m2), w='Medium')
    if m1 > .01:
        wiggle(c, fx + 30, 660, 1400, 660, m1, t, IR, 3, 6, 4)
        c.text(1180, 720, 'a little leaks', 34, IR, m1, w='Bold')
    sensor(c, 1580, 560, .6, 1, glow=.4 * m1)
    if m2 > .01:
        c.rr(1330, 700, 1870, 830, 24, CARD, m2, outline=CAM, ow=3)
        c.text(1600, 742, 'filters differ', 40, CAM, m2, w='Bold', bg=CARD)
        c.text(1600, 792, 'try both cameras on yours', 34, INK, m2, w='Medium', bg=CARD)

def s_test(c, T, t):
    """The practical use: a remote checker. Flash means the remote is sending; no flash on any camera, try batteries."""
    hl = lambda i: hl_(T, i)
    headline(c, [('A free ', INK), ('remote tester', CAM)], sw_out(T, 1))
    headline(c, [('Flash? ', IR), ('The remote is sending', INK)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('No flash? ', CODE), ('Check the batteries', INK)], sw_in(T, 2), size=80)
    m0, m1, m2 = hl(0), hl(1), hl(2)
    tv(c, 380, 500, .8, 1)
    c.text(380, 690, 'TV ignores you?', 40, DIM, 1, w='Bold')
    # left phone: flash; right phone: no flash
    for k, (x, ln) in enumerate(((1020, 1), (1520, 2))):
        m = hl(ln); a = .25 + .75 * m if T(1) > -.1 else .25 + .75 * m0
        sx0, sy0, sx1, sy1 = phone(c, x, 560, .8, a)
        cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
        remote(c, cx - 24, cy, .36, a, bg=SCREEN)
        if k == 0:
            led_glow(c, cx - 24 + 230 * .36, cy, 18, a * blink(t), IR, bg=SCREEN)
            c.check(x, 850, 44, GR, m, fd(T(1), .5, .6))
        else:
            c.cross(x, 850, 50, CODE, m)
            # a battery icon
            c.rr(x - 50, 240 + 0, x + 40, 290, 8, None, m, outline=INK, ow=4)
            c.rr(x + 40, 255, x + 52, 275, 3, INK, m)
            c.rr(x - 42, 248, x - 18, 282, 4, CODE, m)

def s_recap(c, T, t):
    """Recap as three stacked frames of a phone screen, each with a small icon."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', VIS)], 1)
    items = ((1, 'your remote talks in infrared', 'light just past red, invisible to us', IR),
             (2, 'silicon sensors see past red', 'out to about 1,000 nanometres', CAM),
             (3, 'a filter blocks most of it', 'but a bright flash still gets through', CODE))
    for ln, l1, l2, col in items:
        m = hl(ln); y = 330 + (ln - 1) * 170; dx = 60 * (1 - m); a = .25 + .75 * m
        c.rr(250 + dx, y - 70, 1670 + dx, y + 70, 30, CARD, a, outline=col if m > .5 else (60, 66, 110), ow=4)
        if ln == 1:
            remote(c, 380 + dx, y, .3, a, bg=CARD); led_glow(c, 380 + dx + 69, y, 10, a * blink(t), IR, bg=CARD)
        elif ln == 2:
            sensor(c, 380 + dx, y, .3, a, glow=.8, bg=CARD)
        else:
            c.rr(372 + dx, y - 50, 388 + dx, y + 50, 6, (70, 110, 200), a, outline=CAM, ow=2, bg=CARD)
        c.text(500 + dx, y - 22, str(ln) + '.  ' + l1, 48, col, a, 'lm', 'Bold', bg=CARD)
        c.text(575 + dx, y + 30, l2, 34, DIM, m, 'lm', 'Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A phone screen showing a remote with a bright purple flash, in the upper right, clear of the duration badge."""
    sx0, sy0, sx1, sy1 = phone(c, 1560, 430, .95, 1)
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    remote(c, cx - 40, cy, .5, 1, bg=SCREEN)
    led_glow(c, cx - 40 + 115, cy, 34, 1, IR, bg=SCREEN)
    c.rr(cx + 75 - 70, cy - 70, cx + 75 + 70, cy + 70, 22, None, 1, outline=VIS, ow=8, bg=SCREEN)

SCENES = [
 ('TRY THIS', ["Point your TV remote at your phone's camera, and press a button.",
               "On the screen, the tip of the remote flashes. Look at the remote itself, and you see nothing.",
               "Your phone is seeing light that you can't."], s_trick),
 ('THE RAINBOW', ["Light comes in many wavelengths. Our eyes detect only a narrow band, from violet to red.",
                  "Just past red is infrared. It's real light. Our eyes just can't detect it.",
                  "And that's the light your remote sends."], s_band),
 ('THE CODE', ["At the front of the remote is a tiny bulb, an LED, that glows in infrared.",
               "Press volume up, and it flashes a quick pattern of pulses. A code, a bit like Morse code made of light.",
               "A sensor on the TV reads that pattern, and turns up the sound."], s_code),
 ('THE FLICKER', ["And each flash isn't steady. It flickers on and off about thirty-eight thousand times a second.",
                  "The TV listens for that flicker. It's the remote's signature, so the TV knows when to pay attention."], s_flicker),
 ('QUICK QUESTION', ["Quick question. Your eyes can't see infrared. So what lets your phone see it? A special infrared lens, or the ordinary camera sensor?"], s_quiz),
 ('THE SENSOR', ["It's the ordinary sensor. Camera sensors are made of silicon.",
                 "And silicon reacts to more than visible light. It picks up near infrared too, out to about a thousand nanometres, well past red.",
                 "The camera has to show that light as some colour. Often, a faint purple."], s_sensor),
 ('THE FILTER', ["In fact, cameras usually carry a filter that blocks most infrared. Without it, photos would look unnatural.",
                 "But the filter doesn't catch everything. A remote's flash, right up close, is bright enough to get through.",
                 "That's why it shows up better on some phones than others. Try both cameras on yours."], s_filter),
 ('A HANDY TEST', ["This makes a free remote tester. If your TV ignores you, point the remote at your phone camera.",
                   "If you see a flash, the remote is sending, so the problem is probably somewhere else.",
                   "If there's no flash on either camera, try fresh batteries first."], s_test),
 ('RECAP', ["Three things to keep.",
            "One: your remote talks in infrared, light just past red that our eyes can't see.",
            "Two: camera sensors are made of silicon, and silicon sees past red.",
            "Three: a filter blocks most of it, but a bright flash still gets through.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (the flash, the answer early, how, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Your eyes see ', INK), ('nothing', EYE)], sw_out(T, 1), size=84)
    headline(c, [('Your phone sees ', INK), ('infrared', IR)], sw_in(T, 1), size=84)
    on = blink(t)
    remote(c, 470, 520, 1.0, 1)
    c.text(470, 640, 'what you see', 38, EYE, 1, w='Bold')
    eye(c, 470, 760, .8, 1)
    sx0, sy0, sx1, sy1 = phone(c, 1400, 540, 1.0, 1)
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2
    remote(c, cx - 30, cy, .45, 1, bg=SCREEN)
    led_glow(c, cx - 30 + 230 * .45, cy, 22, on, IR, bg=SCREEN)
    c.text(1400, 860, 'what the camera sees', 38, CAM, 1, w='Bold')

def short_band(c, T, t):
    s_band(c, lambda i: T(0) + 4 if i <= 1 else (T(0) - 3.4 if i == 2 else -99), t)

def short_sensor(c, T, t):
    s_sensor(c, lambda i: T(0) + 4 if i <= 1 else -99, t)

def short_filter(c, T, t):
    s_filter(c, lambda i: T(0) + 4 if i == 0 else (T(0) - 2.6 if i == 1 else -99), t)

SHORT_SCENES = [
 ('TRY THIS', ["Point a TV remote at your phone camera and press a button. See that flash? Your eyes can't.",
               "That's because your phone can see infrared light, and you can't."], short_hook),
 ('THE RAINBOW', ["Our eyes only see light from violet to red. The remote sends infrared, just past red, as a code of quick flashes."], short_band),
 ('THE SENSOR', ["Camera sensors are made of silicon, and silicon picks up near infrared too, out to about a thousand nanometres, well past red."], short_sensor),
 ('THE FILTER', ["Cameras block most infrared with a filter. But a remote's flash, right up close, is bright enough to get through."], short_filter),
 ('SO', ["So your camera shows the flash your eyes miss.",
         "And now you have a free remote tester. No flash at all? Check the batteries."], card('Silicon sees infrared.', "Your eyes don't.")),
]
SHORT_HITS = [(4, 0, 0.0)]
