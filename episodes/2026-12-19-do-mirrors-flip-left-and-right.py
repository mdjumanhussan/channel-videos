"""Episode: do mirrors really flip left and right? (No: they flip front to back.)
Sources: C. Baird, Science Questions with Surprising Answers, West Texas A&M University, 'Why do mirrors flip left to
right and not up to down?' (mirrors flip front to back, not left to right; the apparent flip comes from turning; the
ambulance word reads correctly to a driver ahead who sees it without turning round).
BBC Science Focus, 'Why do mirrors reverse left and right, not up and down?' (reflection reversed front to back; a mole
on your left cheek still appears on the left of the reflection; we mentally rotate the image as if a person turned 180
degrees to face us). J. Baez et al., Physics FAQ, 'Why do mirrors reverse left and right but not up and down?'
(mirrors reverse in-out, and that's all; a mirror lying flat appears to reverse up-down; we swap left-right only when we
put ourselves in the image's shoes). E. Siegel, Big Think 'Ask Ethan' (mirrors flip front to back; a mirror on a
horizontal surface flips up and down). Wikipedia, 'Mirror image' (front-back axis reversed; turning a card to face a
mirror causes the reversal, 'the change in orientation rather than the mirror itself'; emergency vehicles often show
'AMBULANCE' reversed on the front so drivers ahead can read it in a rear-view mirror).
'Flip the book top to bottom and it shows upside down' follows from the same rule (front-back only); simple geometry."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *
from PIL import Image, ImageDraw

SHORT_TITLE = 'Do Mirrors Flip Left and Right?'
VOICE, SPEED = 'am_michael', 0.9
SHORT_HOOK = "Why don't mirrors flip up and down?"       # 35 chars
HITS = [(0, 2, 0.0), (2, 1, 0.0), (5, 0, 0.0)]           # "doesn't flip left and right either", "Front and back.", "You did."
THUMB = ['MIRRORS', "DON'T FLIP", 'LEFT & RIGHT']
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 1): 0.5, (4, 0): 3.4, (5, 0): 0.4}
SHORT_PAUSES = {(0, 1): 0.2, (2, 1): 0.2}
QZ = 7.1                                                  # length of the quiz line (set from tl.json after audio)

# Colour code: YE = your right hand (the one thing to follow); CY = the mirror; PK = what flips (front-back); GR = unchanged.
GLASS = (120, 200, 235); GLASS2 = (40, 70, 110); SKINC = (230, 180, 150); SHIRT = (90, 110, 200); SHIRT2 = (150, 120, 200)
QUIZ = (24, 52, 58); DARK = (8, 10, 22); WOOD = (150, 105, 70); WATER = (30, 70, 120); LEAF = (70, 170, 110)

hl_ = lambda T, i: fd(T(i)) if T(i) > -.1 else 0.0

def heads(c, T, items, size=72):
    n = len(items)
    for i, it in enumerate(items):
        a_in = 1.0 if i == 0 else (fd(T(i), .25, .35) if T(i) > -.1 else 0.0)
        a_out = 1.0 if i == n - 1 else (1 - fd(T(i + 1), 0, .25) if T(i + 1) > -.1 else 1.0)
        headline(c, it, a_in * a_out, size=size)

def headline(c, parts, a, size=72, y=172, bg=BG):
    if a <= .01: return
    tot = sum(c.tw(p, size, 'Bold') for p, _ in parts); x = 960 - tot / 2
    for p, col in parts:
        c.text(x, y, p, size, col, a, 'lm', 'Bold', bg=bg); x += c.tw(p, size, 'Bold')

def tag(c, x, y, txt, col, a, size=32, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def ttext(c, x, y, txt, size, col, a=1.0, sx=1.0, sy=1.0):
    """Text that can be mirrored (sx < 0), turned upside down by a flip (sy < 0) or squashed (|sx| < 1)."""
    if a <= .01 or abs(sx) < .02 or abs(sy) < .02: return
    f = F(size, 'Bold', c.k); l, t_, r, b = f.getbbox(txt)
    w, h = r - l + 6, b - t_ + 6
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((3 - l, 3 - t_), txt, font=f, fill=255)
    if sx < 0: m = m.transpose(Image.FLIP_LEFT_RIGHT)
    if sy < 0: m = m.transpose(Image.FLIP_TOP_BOTTOM)
    nw, nh = max(1, int(w * abs(sx))), max(1, int(h * abs(sy)))
    m = m.resize((nw, nh), Image.LANCZOS)
    if a < 1: m = m.point(lambda v: int(v * a))
    c.img.paste(col, (int(x * c.k - nw / 2), int(y * c.k - nh / 2)), m)

def ang(th): return math.cos(math.radians(th)), math.sin(math.radians(th))

# ---------- shapes ----------
def person_top(c, x, y, th, mirrored=False, point=0.0, a=1.0, shirt=SHIRT, s=1.0, bg=BG):
    """A person seen from above, facing angle th (0 = right, screen y down). The yellow hand is the right hand,
    or for a reflection (mirrored) the hand that copies your right hand. point: that arm reaches toward the window
    (straight down the screen)."""
    if a <= .01: return
    fx, fy = ang(th); side = th - 90 if mirrored else th + 90; rx, ry = ang(side)
    lx, ly = -rx, -ry
    # shoulders: a thick line across the body
    c.line([(x + lx * 70 * s, y + ly * 70 * s), (x + rx * 70 * s, y + ry * 70 * s)], shirt, 56 * s, a, bg)
    c.circ(x + lx * 70 * s, y + ly * 70 * s, 28 * s, shirt, a, bg=bg); c.circ(x + rx * 70 * s, y + ry * 70 * s, 28 * s, shirt, a, bg=bg)
    # left hand (plain) and right hand (yellow)
    c.circ(x + lx * 104 * s + fx * 24 * s, y + ly * 104 * s + fy * 24 * s, 17 * s, SKINC, a, bg=bg)
    hx, hy = x + rx * 104 * s + fx * 24 * s, y + ry * 104 * s + fy * 24 * s
    if point > .01:
        ex, ey = x + rx * 80 * s, y + ry * 80 * s
        tx, ty = ex + fx * 70 * s * point, ey + 190 * s * point
        c.line([(ex, ey), (tx, ty)], shirt, 26 * s, a, bg)
        hx, hy = tx, ty + 12 * s
    c.circ(hx, hy, 21 * s, YE, a, bg=bg)
    # head with a nose showing which way they face
    c.circ(x, y, 46 * s, (70, 50, 40), a, bg=shirt)
    nx, ny = x + fx * 46 * s, y + fy * 46 * s
    c.d.polygon([((nx + fx * 22 * s) * c.k, (ny + fy * 22 * s) * c.k), ((nx - fy * 14 * s) * c.k, (ny + fx * 14 * s) * c.k),
                 ((nx + fy * 14 * s) * c.k, (ny - fx * 14 * s) * c.k)], fill=mix(SKINC, a, bg))

def room(c, a, mirror=True, window=True):
    """Top-down room: floor card, the mirror as a bright vertical wall at x = 960, a window along the bottom wall."""
    if a <= .01: return
    c.rr(260, 250, 1660, 830, 24, (22, 28, 58), a, outline=(44, 52, 100), ow=3)
    if window:
        c.rr(420, 812, 1500, 846, 8, (150, 210, 255), a * .8)
        c.text(960, 872, 'window', 26, (150, 210, 255), a, w='Bold')
    if mirror:
        c.rr(948, 262, 972, 818, 6, GLASS, a)
        c.text(960, 236, 'mirror', 26, GLASS, a, w='Bold')

def mirror_frame(c, x0, y0, x1, y1, a=1.0, bg=BG):
    if a <= .01: return
    c.rr(x0 - 16, y0 - 16, x1 + 16, y1 + 16, 30, WOOD, a, bg=bg)
    c.rr(x0, y0, x1, y1, 20, GLASS2, a, bg=WOOD)
    c.line([(x0 + 40, y0 + 120), (x0 + 120, y0 + 40)], (180, 220, 245), 8, a * .5, GLASS2)
    c.line([(x0 + 40, y0 + 190), (x0 + 190, y0 + 40)], (180, 220, 245), 5, a * .35, GLASS2)

def person_front(c, x, y, s, a=1.0, hand=1, raise_=0.0, bg=BG):
    """A person facing us. hand = +1: the yellow hand is on the screen's right. raise_ lifts that hand."""
    if a <= .01: return
    c.rr(x - 60 * s, y - 40 * s, x + 60 * s, y + 140 * s, 40 * s, SHIRT, a, bg=bg)                 # body
    c.line([(x - 30 * s, y + 130 * s), (x - 36 * s, y + 250 * s)], (60, 70, 130), 30 * s, a, bg)
    c.line([(x + 30 * s, y + 130 * s), (x + 36 * s, y + 250 * s)], (60, 70, 130), 30 * s, a, bg)
    c.circ(x, y - 90 * s, 50 * s, SKINC, a, bg=bg)                                             # head
    c.circ(x - 17 * s, y - 96 * s, 6 * s, DARK, a, bg=SKINC); c.circ(x + 17 * s, y - 96 * s, 6 * s, DARK, a, bg=SKINC)
    for sd in (-1, 1):
        up = raise_ if sd == hand else 0.0
        sx, sy = x + sd * 62 * s, y - 20 * s
        hx = sx + sd * (40 - 10 * up) * s; hy = sy + (130 - 270 * up) * s
        c.line([(sx, sy), (hx, hy)], SHIRT, 26 * s, a, bg)
        c.circ(hx, hy, 20 * s, YE if sd == hand else SKINC, a, bg=bg)

def ambulance_front(c, x, y, a=1.0):
    """The front of an ambulance, with its name written mirror-wise across the bonnet."""
    if a <= .01: return
    c.rr(x - 300, y - 240, x + 300, y + 200, 50, (238, 240, 246), a)
    c.rr(x - 240, y - 200, x + 240, y - 60, 24, (60, 90, 130), a, bg=(238, 240, 246))            # windscreen
    c.rr(x - 300, y + 30, x + 300, y + 70, 0, (225, 50, 60), a, bg=(238, 240, 246))               # red stripe
    for sd in (-1, 1):
        c.circ(x + sd * 220, y + 130, 40, (255, 230, 150), a, bg=(238, 240, 246))                 # headlights
        c.rr(x + sd * 240 - 50, y + 200, x + sd * 240 + 50, y + 260, 14, (30, 30, 40), a)         # wheels
    c.rr(x - 70, y - 280, x + 70, y - 240, 14, (60, 120, 255), a)                                 # light bar
    ttext(c, x, y - 10, 'AMBULANCE', 58, (225, 50, 60), a, sx=-1)

def tree(c, x, base, h, a=1.0, flip=False, bg=BG, dim=1.0):
    """A tree standing on y = base, height h. flip: its reflection hanging below base."""
    if a <= .01: return
    sg = -1 if not flip else 1
    col_t = mix(WOOD, dim, bg); col_l = mix(LEAF, dim, bg)
    c.rr(x - 18, min(base, base + sg * h * .45), x + 18, max(base, base + sg * h * .45), 8, col_t, a, bg=bg)
    c.circ(x, base + sg * h * .66, h * .32, col_l, a, bg=bg)
    c.circ(x - h * .2, base + sg * h * .5, h * .2, col_l, a, bg=bg)
    c.circ(x + h * .2, base + sg * h * .5, h * .2, col_l, a, bg=bg)

def book(c, x, y, a=1.0, sx=1.0, sy=1.0, front=True, bg=BG):
    """A book seen face-on; sx squashes it as it turns. front: we see its cover with READ; else its plain back."""
    if a <= .01 or abs(sx) < .03: return
    w, h = 220 * abs(sx), 300
    col = (200, 70, 90) if front else (120, 50, 70)
    c.rr(x - w, y - h / 2 * 1.0, x + w, y + h / 2, 20, col, a, bg=bg)
    if front: ttext(c, x, y, 'READ', 96, INK, a, sx=sx, sy=sy)
    else: c.text(x, y, 'back cover', 30, (230, 200, 210), a if abs(sx) > .5 else 0, w='Medium', bg=col)

# ---------- scenes ----------
def s_hook(c, T, t):
    """A person and their reflection in a big mirror; arrows for left-right; then up-down; then the twist."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('A mirror flips ', INK), ('left and right', YE), ('... right?', INK)],
                 [('So why not ', INK), ('up and down', PK), ('?', INK)],
                 [("It doesn't flip ", INK), ('left and right', YE), (' either', INK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    mirror_frame(c, 700, 280, 1220, 840, a0)
    person_front(c, 960, 560, 1.0, a0, hand=-1, raise_=fd(T(0), .6, .8), bg=GLASS2)
    lr = a0 * fd(T(0), 1.2) * (1 - .6 * m2)
    c.arrow(560, 560, 380, 560, YE, 8, lr, 26); c.arrow(1360, 560, 1540, 560, YE, 8, lr, 26)
    c.text(470, 610, 'left', 32, YE, lr, w='Bold'); c.text(1450, 610, 'right', 32, YE, lr, w='Bold')
    if m1 > .01:
        ua = m1 * (1 - .6 * m2)
        c.arrow(1720, 440, 1720, 300, PK, 8, ua, 26); c.arrow(1720, 680, 1720, 820, PK, 8, ua, 26)
        c.text(1720, 560, 'up / down?', 34, PK, ua, w='Bold')
    if m2 > .01:
        c.cross(470, 540, 120, PK, m2); c.cross(1450, 540, 120, PK, m2)

def s_test(c, T, t):
    """Top-down room: you face the mirror and point at the window; your reflection points at the window too."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Try it: point to your ', INK), ('right', YE)],
                 [('Your reflection points the ', INK), ('same way', YE)],
                 [('Head on top, feet at the bottom: ', INK), ('same', GR)],
                 [('Nothing swapped ', INK), ('left to right', YE)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    room(c, a0)
    p = fd(T(0), 1.0, .9) if T(0) > -.1 else 0
    person_top(c, 620, 470, 0, False, point=p, a=a0)
    c.text(620, 330, 'you', 30, INK, a0, w='Bold')
    person_top(c, 1300, 470, 180, True, point=fd(T(1), .2, .9) if T(1) > -.1 else 0, a=m1 * .9 + a0 * .1 * 0, shirt=SHIRT2)
    c.text(1300, 330, 'reflection', 30, INK, m1, w='Bold')
    if m1 > .01:
        g = .6 + .4 * math.sin(t * 4)
        c.circ(690, 752, 46, None, m1 * g, outline=YE, ow=5); c.circ(1230, 752, 46, None, m1 * g, outline=YE, ow=5)
    if m2 > .01:
        tag(c, 1540, 380, 'head: top', GR, m2, size=28, bg=(22, 28, 58)); tag(c, 1540, 450, 'feet: bottom', GR, m2, size=28, bg=(22, 28, 58))
    if m3 > .01:
        c.check(380, 380, 90, GR, m3, fd(T(3), .2, .6))

def s_frontback(c, T, t):
    """Same room: your nose points at the mirror, the reflection's nose points back at you. Then the axis summary."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So what ', INK), ('does', CY), (' a mirror flip?', INK)],
                 [('Front and back', PK)],
                 [('You face in. Your reflection faces ', INK), ('out', PK)],
                 [('It flips only the direction ', INK), ('into the mirror', CY)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5) * (1 - m3)
    room(c, a0)
    person_top(c, 620, 470, 0, False, a=a0)
    person_top(c, 1300, 470, 180, True, a=a0, shirt=SHIRT2)
    if m1 > .01 and a0 > .01:
        g = .7 + .3 * math.sin(t * 5)
        c.arrow(700, 470, 900, 470, PK, 10, a0 * m1 * g, 30); c.arrow(1220, 470, 1020, 470, PK, 10, a0 * m1 * g, 30)
    if m2 > .01 and a0 > .01:
        c.text(800, 410, 'facing in', 28, PK, a0 * m2, w='Bold', bg=(22, 28, 58))
        c.text(1120, 410, 'facing out', 28, PK, a0 * m2, w='Bold', bg=(22, 28, 58))
    if m3 > .01:
        rows = (('left - right', 'same', GR), ('up - down', 'same', GR), ('front - back', 'FLIPPED', PK))
        for k, (lab, res, col) in enumerate(rows):
            a = m3 * fd(T(3), .2 + k * .35)
            y = 360 + k * 160
            c.rr(460, y - 60, 1460, y + 60, 30, CARD, a, outline=col, ow=4)
            c.text(520, y, lab, 50, INK, a, 'lm', 'Bold', bg=CARD)
            c.text(1400, y, res, 50, col, a, 'rm', 'Bold', bg=CARD)
            if k < 2: c.check(1060, y, 60, GR, a, fd(T(3), .4 + k * .35, .5))

def s_turn(c, T, t):
    """You imagine walking round to where the reflection is: a real person who turns to face you has their right hand
    on your left. The reflection's yellow hand stays on your right."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('So why does it ', INK), ('feel', YE), (' swapped?', INK)],
                 [('You imagine ', INK), ('walking round', CY), (' to stand there', INK)],
                 [('A real person ', INK), ('turns', CY), (': right hand on your left', INK)],
                 [('Your reflection ', INK), ('never turned', PK)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    c.rr(260, 250, 1660, 830, 24, (22, 28, 58), a0, outline=(44, 52, 100), ow=3)
    BGR = (22, 28, 58)
    person_top(c, 520, 540, 0, False, a=a0, bg=BGR)
    c.text(520, 400, 'you', 30, INK, a0, w='Bold', bg=BGR)
    c.text(380, 330, 'your left', 24, DIM, a0, w='Medium', bg=BGR); c.text(380, 760, 'your right', 24, YE, a0, w='Medium', bg=BGR)
    # the imagined walk: from you, round the top, to (1250, 400), turning to face you
    p = fd(T(1), .2, 2.0) if T(1) > -.1 else 0
    if p > .01:
        q = p
        px = 520 + (1250 - 520) * q; py = 540 - 260 * math.sin(math.pi * q) * (1 - q) - 140 * q
        th = 180 * q
        if q < .98: c.line([(520 + (1250 - 520) * u, 540 - 260 * math.sin(math.pi * u) * (1 - u) - 140 * u) for u in [k / 30 * q for k in range(31)]], CY, 4, a0 * .6, BGR)
        person_top(c, px, py, th, False, a=a0, shirt=(80, 160, 140), bg=BGR, s=.85)
        if m2 > .01:
            c.text(1470, 300, 'a real person:', 26, INK, m2, w='Medium', bg=BGR)
            c.text(1470, 336, 'right hand on your left', 26, YE, m2, w='Bold', bg=BGR)
    if m3 > .01:
        person_top(c, 1250, 680, 180, True, a=m3, shirt=SHIRT2, bg=BGR, s=.85)
        c.text(1470, 640, 'your reflection:', 26, INK, m3, w='Medium', bg=BGR)
        c.text(1470, 676, 'flipped front to back', 26, PK, m3, w='Bold', bg=BGR)
        c.text(1470, 712, 'yellow hand: your right', 26, YE, m3 * fd(T(3), 1.0), w='Bold', bg=BGR)

def s_quiz(c, T, t):
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Writing looks ', INK), ('backwards', YE), ('. Who flipped it?', INK)], 1, size=66, bg=QUIZ)
    for k, (lab, col) in enumerate((('THE MIRROR', CY), ('YOU', YE))):
        x = 660 + k * 600
        c.rr(x - 280, 420, x + 280, 680, 40, CARD, fd(t, .4 + k * .4), outline=col, ow=6, bg=QUIZ)
        c.text(x, 550, lab, 70, col, fd(t, .4 + k * .4), w='Bold', bg=CARD)
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1800, 830, 64, YE, u, bg=QUIZ); c.text(1800, 830, str(k) if k else '?', 64, DARK, u, w='Bold', bg=YE)

def s_book(c, T, t):
    """You did. Left: the book turns round to face the mirror (spun about an up-down line). Right: the mirror shows
    the words backwards. Then the book is flipped top to bottom instead: the mirror shows them upside down."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('You', YE), (' did', INK)],
                 [('You ', INK), ('turned the book round', YE), (' to face the mirror', INK)],
                 [('Flip it ', INK), ('top to bottom', PK), (': upside down instead', INK)],
                 [('The mirror just shows ', INK), ("what's in front of it", CY)]])
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a0 = fd(T(0), 0, .5)
    c.text(560, 290, 'you hold it', 30, DIM, a0, w='Bold')
    c.text(1380, 290, 'the mirror shows', 30, GLASS, a0, w='Bold')
    mirror_frame(c, 1110, 330, 1650, 820, a0)
    if m2 < .01:
        # the turn about an up-down line
        p = fd(T(1), .2, 1.6) if T(1) > -.1 else 0
        sx = math.cos(math.pi * p)
        book(c, 560, 575, a0, sx=sx, front=(sx > 0))
        if p > .01: c.text(560, 790, 'turned round', 30, YE, m1, w='Bold')
        if p > .5:
            ttext(c, 1380, 575, 'READ', 110, YE, a0 * fd(T(1), 1.2, .6), sx=-1)
            c.text(1380, 720, 'backwards', 32, YE, a0 * fd(T(1), 1.6), w='Bold', bg=GLASS2)
        elif p < .01:
            book(c, 560, 575, 0)
    else:
        a2 = m2
        p = fd(T(2), .2, 1.6)
        sy = math.cos(math.pi * p)
        c.rr(560 - 220, 575 - 150 * abs(sy), 560 + 220, 575 + 150 * abs(sy), 20, (200, 70, 90) if sy > 0 else (120, 50, 70), a2)
        if sy > 0: ttext(c, 560, 575, 'READ', 96, INK, a2, sy=sy)
        c.text(560, 790, 'flipped top to bottom', 30, PK, a2, w='Bold')
        if p > .5:
            ttext(c, 1380, 575, 'READ', 110, PK, a2 * fd(T(2), 1.2, .6), sy=-1)
            c.text(1380, 720, 'upside down', 32, PK, a2 * fd(T(2), 1.6), w='Bold', bg=GLASS2)
    if m3 > .01:
        c.text(945, 540, 'no turning,', 30, CY, m3, w='Bold'); c.text(945, 582, 'no swapping', 30, CY, m3, w='Bold')

def s_ambulance(c, T, t):
    """An ambulance with its name written mirror-wise; the driver ahead sees it the right way round in the mirror."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Why some ambulances write it ', INK), ('backwards', YE)],
                 [('In a rear-view mirror it ', INK), ('reads right', GR)]])
    m1 = hl(1)
    a0 = fd(T(0), 0, .5)
    ambulance_front(c, 620 - 80 * m1, 560, a0)
    if m1 > .01:
        cx, cy = 1360, 520
        c.rr(cx - 300, cy - 110, cx + 300, cy + 110, 60, (40, 44, 60), m1)
        c.rr(cx - 280, cy - 92, cx + 280, cy + 92, 50, GLASS2, m1, bg=(40, 44, 60))
        c.line([(cx, cy - 110), (cx, cy - 190)], (40, 44, 60), 18, m1)
        ttext(c, cx, cy, 'AMBULANCE', 70, (240, 70, 80), m1 * fd(T(1), .4, .6))
        c.text(cx, cy + 170, "the driver ahead's mirror", 30, INK, m1, w='Bold')
        c.arrow(900, 520, 1030, 520, DIM, 6, m1, 22)
        c.check(cx + 330, cy - 120, 70, GR, m1, fd(T(1), 1.2, .5))

def s_lake(c, T, t):
    """Lay a mirror flat, like still water: the direction into it is up and down, so the tree hangs upside down."""
    hl = lambda i: hl_(T, i)
    heads(c, T, [[('Lay a mirror ', INK), ('flat', CY), (', like a still lake', INK)],
                 [('Now "into the mirror" is ', INK), ('up and down', PK)],
                 [('So the tree hangs ', INK), ('upside down', PK)]])
    m1, m2 = hl(1), hl(2)
    a0 = fd(T(0), 0, .5)
    base = 520
    c.rr(260, base, 1660, 850, 20, WATER, a0)
    c.line([(260, base), (1660, base)], GLASS, 6, a0)
    for k in range(5):
        y = base + 60 + k * 60
        c.line([(320 + k * 40, y), (520 + k * 40, y)], (70, 120, 170), 4, a0 * .6, WATER)
    tree(c, 760, base, 300, a0)
    tree(c, 1200, base, 220, a0)
    rp = m2
    if rp > .01:
        tree(c, 760, base, 300, rp, flip=True, bg=WATER, dim=.75)
        tree(c, 1200, base, 220, rp, flip=True, bg=WATER, dim=.75)
    if m1 > .01:
        g = .7 + .3 * math.sin(t * 4)
        c.arrow(1500, base - 20, 1500, base - 170, PK, 8, m1 * g, 24)
        c.arrow(1500, base + 20, 1500, base + 170, PK, 8, m1 * g, 24, )
        c.text(1500, base - 200, 'up', 30, PK, m1, w='Bold'); c.text(1500, base + 210, 'down', 30, PK, m1, w='Bold', bg=WATER)

def s_recap(c, T, t):
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things to ', INK), ('remember', YE)], 1)
    cols = ((1, 'Front to back', 'not left and right:', 'the way into it', PK),
            (2, 'The swap is', 'in your head:', 'you picture turning', YE),
            (3, 'Backwards text', 'comes from you', 'turning the page', CY))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.rr(x - 10, 400 + dy, x + 10, 580 + dy, 4, GLASS, a, bg=CARD)
            c.arrow(x - 40, 490 + dy, x - 170, 490 + dy, PK, 8, a, 24); c.arrow(x + 40, 490 + dy, x + 170, 490 + dy, PK, 8, a, 24)
        elif ln == 2:
            c.circ(x, 490 + dy, 90, None, a, outline=YE, ow=6, bg=CARD)
            c.arrow(x + 64, 426 + dy, x + 90, 470 + dy, YE, 6, a, 20)
            c.text(x, 490 + dy, '?', 80, YE, a, w='Bold', bg=CARD)
        else:
            ttext(c, x, 470 + dy, 'READ', 80, CY, a, sx=-1)
        c.text(x, 640 + dy, l1, 40, col, a, w='Bold', bg=CARD)
        c.text(x, 694 + dy, l2, 34, INK, a, w='Medium', bg=CARD)
        c.text(x, 742 + dy, l3, 34, INK, a, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A mirror with a person raising a yellow hand, and a big arrow pointing into the glass."""
    mirror_frame(c, 1240, 230, 1800, 860)
    person_front(c, 1520, 560, 1.05, hand=-1, raise_=1.0, bg=GLASS2)

SCENES = [
 ('THE PUZZLE', ["A mirror flips your left and right. Everyone says so.",
                 "So here's a puzzle. Why doesn't it flip your top and bottom too?",
                 "The surprising answer: it doesn't flip left and right either."], s_hook),
 ('TRY IT', ["Try this. Stand facing a mirror and point to your right, toward a window.",
             "Your reflection points toward the same window. Same side of the room.",
             "Your head is still at the top. Your feet are still at the bottom.",
             "So nothing actually moved from left to right."], s_test),
 ('WHAT FLIPS', ["So what does a mirror really flip?",
                 "Front and back.",
                 "Your nose points into the mirror. Your reflection's nose points back out, at you.",
                 "A mirror only flips one direction: the one that goes straight into the glass."], s_frontback),
 ('WHY IT FEELS SWAPPED', ["So why does it feel like left and right swapped?",
                           "Because, without noticing, you imagine walking round and standing where your reflection is.",
                           "A real person who walks round to face you has to turn. So their right hand ends up on your left.",
                           "But your reflection never turned. It was flipped front to back. Your brain calls that a left right swap."], s_turn),
 ('QUICK QUESTION', ["Quick question. Hold a book up to a mirror, and the words look backwards. Who flipped them? The mirror, or you?"], s_quiz),
 ('THE ANSWER', ["You did.",
                 "To show the page to the mirror, you turned the book around. That turn is what reversed the words.",
                 "Flip the book over top to bottom instead, and the mirror shows the words upside down, not backwards.",
                 "The mirror just shows what is in front of it."], s_book),
 ('AMBULANCE', ["That's why many ambulances have their name written backwards on the front.",
                "A driver ahead sees it in the rear-view mirror, without turning round, and it reads the right way."], s_ambulance),
 ('STILL WATER', ["Now lay a mirror flat, like the surface of a still lake.",
                  "The direction into the mirror is now up and down.",
                  "So the reflection of a tree hangs upside down. Same rule, every time."], s_lake),
 ('RECAP', ["Three things to remember.",
            "One: a mirror doesn't flip left and right. It flips front to back, the direction into the glass.",
            "Two: the left right swap happens in your head, when you picture turning round to stand in your reflection's place.",
            "Three: writing looks backwards because you turned the page. Lay a mirror flat, and it flips up and down instead.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, how, payoff) ----------
def short_q(c, T, t):
    """Line 0: the puzzle (s_hook lines 0-1); line 1: the twist (s_hook line 2)."""
    if T(1) < 0: s_hook(c, lambda i: (T(0) + 1.5 if i == 0 else (T(0) - 1.8 if i == 1 else -99)), t)
    else: s_hook(c, lambda i: (T(1) + 6 if i == 0 else (T(1) + 3 if i == 1 else (T(1) if i == 2 else -99))), t)

def short_how(c, T, t):
    """Line 0: both point at the window (s_test lines 0-1); line 1: noses in and out (s_frontback lines 1-2)."""
    if T(1) < 0: s_test(c, lambda i: (T(0) + 1 if i == 0 else (T(0) - 2.0 if i == 1 else -99)), t)
    else: s_frontback(c, lambda i: (T(1) + 3 if i == 0 else (T(1) if i == 1 else (T(1) - 1.5 if i == 2 else -99))), t)

def short_turn(c, T, t):
    """Line 0: the imagined walk round (s_turn lines 1-2); line 1: the reflection never turned (s_turn line 3)."""
    if T(1) < 0: s_turn(c, lambda i: (T(0) + 3 if i == 0 else (T(0) if i == 1 else (T(0) - 3.0 if i == 2 else -99))), t)
    else: s_turn(c, lambda i: (T(1) + 9 if i == 0 else (T(1) + 6 if i == 1 else (T(1) + 3 if i == 2 else (T(1) if i == 3 else -99)))), t)

SHORT_SCENES = [
 ('THE PUZZLE', ["Mirrors flip left and right. So why don't they flip up and down?",
                 "Here's the twist. They don't flip left and right either."], short_q),
 ('WHAT FLIPS', ["Point to your right. Your reflection points to the same side of the room, not the other side.",
                 "What a mirror really flips is front and back. Your nose points in. Your reflection's nose points out."], short_how),
 ('THE TRICK', ["So why does it feel swapped? You imagine walking round to stand where your reflection is. A real person facing you has turned around.",
                "But your reflection never turned. It was flipped front to back."], short_turn),
 ('SO', ["So a mirror only ever flips front to back.",
         "The left right swap only happens in your head."], card('Mirrors flip front to back.', 'Left-right? Only in your head', size=76)),
]
SHORT_HITS = [(3, 1, 0.0)]
