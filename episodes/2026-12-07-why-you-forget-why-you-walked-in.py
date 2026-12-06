"""Episode: Why You Forget Why You Walked Into a Room: the 'doorway effect' (Notre Dame lab tests, virtual and real rooms,
imagined doorways), event boundaries, going back doesn't help, a 2021 study found it mainly under a busy mind,
and a simple fix: say the plan out loud (the production effect)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'pipeline'))
from engine import *

SHORT_TITLE = 'Why You Forget Why You Walked In'             # shown top-right on every frame
VOICE, SPEED = 'am_michael', 0.88                            # about 150 wpm (lesson of 2026-11-25)
SHORT_HOOK = 'Why do you forget why you walked in?'          # headline on the vertical Short
HITS = [(0, 2, 0.0), (3, 2, 0.0), (5, 0, 0.0)]               # "that door", "a doorway is a strong sign", "No."
THUMB = ['WALKED IN.', 'FORGOT WHY.', 'THE DOORWAY?']
THUMB_COLS = [INK, INK, YE]
MUSIC_LEVEL = 0.006
LEAD_IN = 0.15
PAUSES = {(0, 0): 0.3, (4, 0): 3.4, (5, 0): 0.6, (3, 0): 0.3}
SHORT_PAUSES = {(0, 0): 0.3}
QZ = 9.1                                                     # length of the quiz line (set from tl.json after audio)
CAPTION_FIXES = {}

# Colour code kept in every scene:
# the plan you're holding in mind (the key) yellow, doorways / boundaries cyan, events / memory chunks purple,
# the busy mind pink, walls and rooms neutral.
PLAN = YE; DOOR = CY; EVT = PU; BUSY = PK
WALL = (92, 100, 140); FLOOR = (48, 54, 92); ROOM = (24, 30, 60); QUIZ = (24, 52, 58); DARK = (20, 22, 38)
BODY = (226, 232, 250)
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
def rooms(c, x0, x1, y0, y1, doors, a=1.0, glow=0.0, bg=BG):
    """Side-on cutaway of rooms between x0..x1, floor at y1, ceiling at y0. doors = x positions of inner walls with a doorway."""
    if a <= .01: return
    c.rr(x0, y0, x1, y1, 8, ROOM, a, bg=bg)
    c.rr(x0 - 10, y1, x1 + 10, y1 + 16, 4, FLOOR, a, bg=bg)
    c.line([(x0, y0), (x1, y0)], WALL, 10, a, bg)
    c.line([(x0, y0), (x0, y1)], WALL, 10, a, bg)
    c.line([(x1, y0), (x1, y1)], WALL, 10, a, bg)
    dh = (y1 - y0) * .68
    for dx in doors:
        c.rr(dx - 14, y0, dx + 14, y1 - dh, 2, WALL, a, bg=ROOM)
        c.line([(dx - 40, y1 - dh), (dx - 40, y1), ], DOOR, 6, a, ROOM)
        c.line([(dx + 40, y1 - dh), (dx + 40, y1)], DOOR, 6, a, ROOM)
        c.line([(dx - 40, y1 - dh), (dx + 40, y1 - dh)], DOOR, 6, a, ROOM)
        if glow > .01:
            c.rr(dx - 34, y1 - dh + 6, dx + 34, y1, 4, DOOR, a * .25 * glow, bg=ROOM)

def person(c, x, yf, s=1.0, ph=0.0, a=1.0, col=BODY, bg=ROOM, walking=True, carry=False):
    """Stick figure standing on floor y = yf, facing right. ph animates the stride."""
    if a <= .01: return
    sw = math.sin(ph * 2 * math.pi) * (22 if walking else 0) * s
    hip = (x, yf - 78 * s); neck = (x + 4 * s, yf - 150 * s)
    c.line([(hip[0] - sw, yf), hip, (hip[0] + sw, yf)], col, int(9 * s), a, bg)
    c.line([hip, neck], col, int(10 * s), a, bg)
    if carry:
        c.line([(neck[0], neck[1] + 18 * s), (x + 36 * s, yf - 112 * s)], col, int(8 * s), a, bg)
        c.rr(x + 30 * s, yf - 138 * s, x + 78 * s, yf - 96 * s, 6 * s, (150, 110, 70), a, bg=bg)
    else:
        c.line([(hip[0] + sw * .7, yf - 100 * s), (neck[0], neck[1] + 18 * s), (hip[0] - sw * .7, yf - 100 * s)], col, int(8 * s), a, bg)
    c.circ(x + 6 * s, yf - 178 * s, 24 * s, col, a, bg=bg)

def bubble(c, x, y, r, a, bg=ROOM, outline=PLAN, src=None):
    """Thought bubble centred (x, y); small dots trail towards src (the head)."""
    if a <= .01: return
    if src:
        for k, f in enumerate((.25, .5)):
            c.circ(src[0] + (x - src[0]) * f, src[1] + (y - src[1]) * f, 7 + 5 * k, CARD, a, outline=outline, ow=2, bg=bg)
    c.circ(x, y, r, CARD, a, outline=outline, ow=4, bg=bg)

def key(c, x, y, s=1.0, col=PLAN, a=1.0, bg=CARD):
    """A simple key, bow on the left."""
    if a <= .01: return
    c.circ(x - 26 * s, y, 18 * s, None, a, outline=col, ow=int(8 * s), bg=bg)
    c.line([(x - 8 * s, y), (x + 40 * s, y)], col, int(8 * s), a, bg)
    c.line([(x + 26 * s, y), (x + 26 * s, y + 14 * s)], col, int(7 * s), a, bg)
    c.line([(x + 38 * s, y), (x + 38 * s, y + 18 * s)], col, int(7 * s), a, bg)

def qmark(c, x, y, size, col=INK, a=1.0, bg=CARD):
    c.text(x, y, '?', size, col, a, w='Bold', bg=bg)

def walk_x(t, xa, xb, t0, dur):
    u = clamp((t - t0) / dur); return xa + (xb - xa) * u, u

def tag(c, x, y, txt, col, a, size=36, bg=BG):
    if a <= .01: return
    w = c.tw(txt, size, 'Bold') + 48
    c.rr(x - w / 2, y - size * .8, x + w / 2, y + size * .8, size * .8, CARD, a, outline=col, ow=3, bg=bg)
    c.text(x, y, txt, size, col, a, w='Bold', bg=CARD)

def folder(c, x, y, w, h, col, a, bg=BG, label=None):
    if a <= .01: return
    c.rr(x - w / 2, y - h / 2 - 16, x - w / 2 + w * .4, y - h / 2 + 10, 8, col, a, bg=bg)
    c.rr(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 12, col, a, bg=bg)
    if label: c.text(x, y, label, 28, DARK, a, w='Bold', bg=col)

def head(c, x, y, s, a, bg=BG, col=BODY):
    """Side profile head and shoulders facing right (simple)."""
    if a <= .01: return
    c.circ(x, y, 70 * s, col, a, bg=bg)
    c.rr(x - 110 * s, y + 70 * s, x + 90 * s, y + 200 * s, 60 * s, col, a, bg=bg)
    c.line([(x + 18 * s, y - 10 * s), (x + 42 * s, y - 8 * s)], DARK, max(2, 5 * s), a, col)

# ---------- scenes ----------
FL = 760      # floor line of the main cutaway

def s_hook(c, T, t):
    """Frame one: a person walks from the living room through a doorway into the kitchen, holding a key in mind; the key turns to '?'."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Why did I ', INK), ('come in here', PLAN), ('?', INK)], sw_out(T, 1))
    headline(c, [('You knew ', INK), ('a second ago', PLAN)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Then you walked through ', INK), ('a door', DOOR)], sw_in(T, 2), size=80)
    rooms(c, 160, 1760, 300, FL, [960], 1, glow=hl(2))
    c.text(560, 340, 'living room', 30, DIM, 1, w='Medium', bg=ROOM)
    c.text(1360, 340, 'kitchen', 30, DIM, 1, w='Medium', bg=ROOM)
    # simple furniture: sofa on the left, counter and fridge on the right
    c.rr(260, FL - 90, 520, FL, 20, (70, 70, 120), 1, bg=ROOM)
    c.rr(1300, FL - 110, 1600, FL, 8, (60, 80, 110), 1, bg=ROOM)
    c.rr(1620, FL - 290, 1730, FL, 12, (80, 95, 130), 1, bg=ROOM)
    x, u = walk_x(t, 640, 1180, 0.0, 3.4)
    person(c, x, FL, 1.0, t * 1.1, 1, walking=u < 1)
    hx, hy = x + 6, FL - 178
    passed = x > 990
    lost = fd(t, 3.0, .6) if passed else 0
    bubble(c, hx + 120, hy - 130, 58, 1, src=(hx + 20, hy - 30), outline=lerpc(PLAN, INK, lost))
    key(c, hx + 120, hy - 130, 1.0, PLAN, 1 - lost)
    qmark(c, hx + 120, hy - 128, 72, INK, lost)

def lerpc(c0, c1, u):
    return tuple(int(c0[k] + (c1[k] - c0[k]) * clamp(u)) for k in range(3))

def lane(c, y, doors, label, t, a, result=0.0, bad=False):
    """One experiment lane: a long cutaway, a figure carrying a hidden box across it."""
    if a <= .01: return
    rooms(c, 200, 1360, y - 190, y, doors, a)
    c.text(180, y - 210, label, 32, DOOR if doors else INK, a, 'lm', 'Bold')
    # tables at both ends
    for tx in (280, 1280):
        c.rr(tx - 50, y - 60, tx + 50, y - 48, 3, (150, 110, 70), a, bg=ROOM)
        c.line([(tx - 40, y - 48), (tx - 40, y)], (150, 110, 70), 6, a, ROOM)
        c.line([(tx + 40, y - 48), (tx + 40, y)], (150, 110, 70), 6, a, ROOM)
    ph = (t * .22) % 1
    x = 340 + ph * 860
    person(c, x, y, .62, t * 1.4, a, carry=True)
    if result > .01:
        if bad:
            tag(c, 1630, y - 95, 'slower, more mistakes', PK, a * result, size=30)
        else:
            tag(c, 1630, y - 95, 'fewer mistakes', GR, a * result, size=30)

def s_lab(c, T, t):
    """Two lanes: the same distance inside one room vs through a doorway. The doorway lane gets the 'more mistakes' tag."""
    hl = lambda i: hl_(T, i)
    headline(c, [('2011: a ', INK), ('lab test', PLAN)], sw_out(T, 1))
    headline(c, [('Carry it. ', INK), ("Can't see it.", PLAN)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Which one are you ', INK), ('carrying', PLAN), ('?', INK)], sw_in(T, 2) * sw_out(T, 3), size=80)
    headline(c, [('Doorway = ', DOOR), ('more forgetting', PK)], sw_in(T, 3))
    m0 = hl(0)
    if hl(1) < .01:
        # line 0: a screen with a little virtual room on it
        c.rr(660, 330, 1260, 700, 20, (40, 46, 80), m0, outline=DIM, ow=4)
        rooms(c, 700, 1220, 380, 660, [960], m0, bg=(40, 46, 80))
        person(c, 780 + ((t * .3) % 1) * 360, 660, .55, t * 1.4, m0, carry=True)
        c.text(960, 760, 'University of Notre Dame', 36, INK, m0, w='Bold')
        return
    a = max(hl(1), .0)
    lane(c, 500, [], 'same distance, one room', t, a, hl(3), bad=False)
    lane(c, 820, [780], 'through a doorway', t + 1.3, a, hl(3), bad=True)
    m2 = hl(2)
    if m2 > .01:
        bubble(c, 1630, 640, 62, m2, bg=BG, outline=PLAN)
        c.text(1630, 640, '?', 76, PLAN, m2, w='Bold', bg=CARD)

def s_real(c, T, t):
    """Real rooms with tables and shoeboxes; then a head imagining a walk through a doorway."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Then: ', INK), ('real rooms', PLAN)], sw_out(T, 1))
    headline(c, [('Same result', PK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Even ', INK), ('imagining', EVT), (' a doorway', DOOR)], sw_in(T, 2))
    m2 = hl(2)
    a = 1 - m2
    if a > .01:
        rooms(c, 220, 1700, 320, FL, [960], a)
        for tx in (420, 1500):
            c.rr(tx - 80, FL - 90, tx + 80, FL - 74, 3, (150, 110, 70), a, bg=ROOM)
            c.line([(tx - 66, FL - 74), (tx - 66, FL)], (150, 110, 70), 7, a, ROOM)
            c.line([(tx + 66, FL - 74), (tx + 66, FL)], (150, 110, 70), 7, a, ROOM)
            c.rr(tx - 44, FL - 140, tx + 44, FL - 90, 6, (150, 110, 70), a, bg=ROOM)
        c.text(1500, FL - 170, 'box: no peeking', 26, DIM, a, w='Medium', bg=ROOM)
        x = 520 + ((t * .2) % 1) * 860
        person(c, x, FL, .95, t * 1.2, a, carry=True)
        m1 = hl(1)
        if m1 > .01:
            c.rr(1140, 360, 1680, 450, 20, CARD, a * m1, outline=PK, ow=3, bg=ROOM)
            c.text(1410, 405, 'doorway effect: again', 36, PK, a * m1, w='Bold', bg=CARD)
    if m2 > .01:
        head(c, 560, 520, 1.4, m2)
        c.text(560, 860, 'eyes closed', 32, DIM, m2, w='Medium')
        bubble(c, 1200, 520, 290, m2, bg=BG, outline=EVT, src=(680, 420))
        rooms(c, 990, 1410, 360, 640, [1200], m2, bg=CARD)
        x = 1040 + ((t * .25) % 1) * 300
        person(c, x, 640, .6, t * 1.3, m2)
        c.text(1200, 700, 'imagined walk', 30, EVT, m2, w='Bold', bg=CARD)
        c.text(1560, 860, '2014 study: more forgetting', 30, INK, m2 * fd(T(2), 1.0), w='Medium')

def s_events(c, T, t):
    """A filmstrip of the day; it gets cut into chunks at the doorways; the old chunk becomes a folder and slides away."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Why a ', INK), ('doorway', DOOR), ('?', INK)], sw_out(T, 1))
    headline(c, [('Life, cut into ', INK), ('events', EVT)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Doorway = ', DOOR), ('new event', EVT)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('The old one gets ', INK), ('filed away', EVT)], sw_in(T, 3))
    m1, m2, m3 = hl(1), hl(2), hl(3)
    y = 520
    # the strip scrolls left slowly; frames 180 wide
    off = (t * 40) % 180
    n = 12
    for k in range(n):
        x = 80 + k * 180 - off
        if x < -100 or x > 1960: continue
        chunk = int((k * 180 - 0) // 540)       # 3 frames per event
        col = [EVT, (110, 150, 255), (90, 200, 170), (230, 140, 200)][chunk % 4] if m1 > .01 else (70, 76, 110)
        colr = lerpc((70, 76, 110), col, m1)
        c.rr(x - 80, y - 90, x + 80, y + 90, 10, colr, 1)
        c.rr(x - 64, y - 66, x + 64, y + 66, 6, ROOM, 1, bg=colr)
        # a tiny scene in each frame
        if k % 3 == 2:
            c.line([(x - 10, y + 60), (x - 10, y - 30), (x + 30, y - 30), (x + 30, y + 60)], DOOR, 5, 1, ROOM)
        else:
            c.circ(x, y - 10, 14, BODY, 1, bg=ROOM); c.line([(x, y + 4), (x, y + 44)], BODY, 6, 1, ROOM)
        for j in range(4):
            c.rr(x - 70 + j * 40, y - 86, x - 56 + j * 40, y - 76, 2, DARK, 1, bg=colr)
            c.rr(x - 70 + j * 40, y + 76, x - 56 + j * 40, y + 86, 2, DARK, 1, bg=colr)
        if m2 > .01 and k % 3 == 2:
            cx = x + 90
            c.line([(cx, y - 130), (cx, y + 130)], DOOR, 6, m2)
            c.text(cx, y - 160, 'cut', 30, DOOR, m2 * (1 - m3), w='Bold')
    if m3 > .01:
        fx = 960 + 0 * m3
        folder(c, fx - 420 * fd(T(3), .5, 1.2), 800, 330, 130, EVT, m3, label='before the door')
        c.arrow(fx - 120, 790, fx - 300 * fd(T(3), .5, 1.2), 790, EVT, 5, m3 * (1 - fd(T(3), 1.4)), head=16)
        key(c, fx - 420 * fd(T(3), .5, 1.2), 700, .9, lerpc(PLAN, DIM, fd(T(3), 1.0)), m3, bg=EVT)
        tag(c, 1360, 800, 'harder to reach', PLAN, m3 * fd(T(3), 1.2))

def s_quiz(c, T, t):
    """Mid-video question: room A -> room B -> back to room A. Did it help? Countdown."""
    c.rr(0, 120, 1920, 900, 0, QUIZ, 1)
    headline(c, [('Back in the ', INK), ('first room', PLAN), (': does it help?', INK)], 1, bg=QUIZ, size=70)
    rooms(c, 220, 1180, 360, 700, [700], 1, bg=QUIZ)
    c.text(460, 400, 'room A', 32, DIM, 1, w='Bold', bg=ROOM)
    c.text(940, 400, 'room B', 32, DIM, 1, w='Bold', bg=ROOM)
    ph = (t * .2) % 2
    x = 320 + (ph if ph < 1 else 2 - ph) * 720
    person(c, x, 700, .8, t * 1.3, 1)
    c.arrow(520, 760, 880, 760, DIM, 5, fd(t, .5), head=16)
    c.arrow(880, 800, 520, 800, PLAN, 5, fd(t, 1.0), head=16)
    for k, txt in enumerate(('A   Yes, memory came back', "B   No, it didn't help")):
        u = fd(t, 1.2 + .4 * k)
        c.rr(1230, 380 + k * 170, 1880, 500 + k * 170, 24, (40, 80, 88), u, outline=(100, 170, 175), ow=3, bg=QUIZ)
        c.text(1260, 440 + k * 170, txt, 38, INK, u, 'lm', 'Bold', bg=(40, 80, 88))
    if T(0) > 0:
        e = T(0) - QZ; k = max(0, 3 - int(max(0, e) / 1.0)) if e > 0 else 3
        u = fd(T(0), QZ - .3)
        c.circ(1700, 790, 70, YE, u, bg=QUIZ); c.text(1700, 790, str(k) if k else '?', 70, DARK, u, w='Bold', bg=YE)

def s_answer(c, T, t):
    """The figure is back in room A; the bubble still shows '?'. Then: it's the new event, not the room."""
    hl = lambda i: hl_(T, i)
    headline(c, [("B: it ", INK), ("didn't help", PK)], sw_out(T, 1))
    headline(c, [('A new ', INK), ('event', EVT), (', not just a new room', INK)], sw_in(T, 1), size=76)
    rooms(c, 220, 1700, 320, FL, [960], 1)
    c.text(590, 360, 'room A (again)', 32, DIM, 1, w='Bold', bg=ROOM)
    c.text(1330, 360, 'room B', 32, DIM, 1, w='Bold', bg=ROOM)
    x, u = walk_x(t, 1250, 560, 0, 3.0)
    person(c, x, FL, 1.0, t * 1.1, 1, walking=u < 1)
    hx, hy = x + 6, FL - 178
    bubble(c, hx + 130, hy - 130, 58, 1, outline=INK, src=(hx + 20, hy - 30))
    qmark(c, hx + 130, hy - 128, 72, INK, 1)
    m1 = hl(1)
    if m1 > .01:
        for k, col in enumerate((EVT, (110, 150, 255), (90, 200, 170))):
            folder(c, 1120 + k * 190, 520, 150, 90, col, m1 * fd(T(1), .3 * k), bg=ROOM, label=f'event {k + 1}')
        c.text(1310, 640, 'each trip = a new event', 32, INK, m1, w='Bold', bg=ROOM)

def s_twist(c, T, t):
    """Four experiment tiles from 2021: three show no clear effect; the one with counting backwards lights up. Then a busy mind."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Not ', INK), ('every', PK), (' doorway', DOOR)], sw_out(T, 1))
    headline(c, [('2021: ', INK), ('four', PLAN), (' new experiments', INK)], sw_in(T, 1) * sw_out(T, 2))
    headline(c, [('Only with a ', INK), ('busy mind', BUSY)], sw_in(T, 2) * sw_out(T, 3))
    headline(c, [('Juggling thoughts? ', BUSY), ('Watch out', PLAN)], sw_in(T, 3))
    m1, m2, m3 = hl(1), hl(2), hl(3)
    a = 1 - m3
    if a > .01:
        if m1 < .01:
            rooms(c, 640, 1280, 320, 620, [960], hl(0) * a)
            person(c, 760 + ((t * .3) % 1) * 400, 620, .8, t * 1.3, hl(0))
        if m1 > .01:
            labels = (('VR', 'no clear effect'), ('VR + counting', 'effect showed up'), ('video', 'no clear effect'), ('real hallway', 'no clear effect'))
            for k, (l1, l2) in enumerate(labels):
                x = 300 + k * 440
                on = k == 1 and m2 > .01
                col = BUSY if on else DIM
                u = m1 * fd(T(1), .25 * k) * a
                c.rr(x - 190, 360, x + 190, 820, 24, CARD, u, outline=col, ow=5 if on else 3)
                c.text(x, 420, f'test {k + 1}', 40, col if on else INK, u, w='Bold', bg=CARD)
                c.text(x, 500, l1, 34, INK, u, w='Medium', bg=CARD)
                if on:
                    for j in range(3):
                        c.text(x - 60 + j * 60, 580 + 6 * math.sin(t * 4 + j), str(9 - j * 3), 40, BUSY, u, w='Bold', bg=CARD)
                c.text(x, 740, l2, 32, col if on or m2 < .01 else DIM, u * (1 if (on or m2 < .01) else .7), w='Bold', bg=CARD)
            if m2 < .01:
                pass
    if m3 > .01:
        rooms(c, 300, 1620, 320, FL, [960], m3)
        x = 620 + ((t * .18) % 1) * 640
        person(c, x, FL, 1.0, t * 1.1, m3)
        hx, hy = x + 6, FL - 178
        for k in range(6):
            ang = t * 1.5 + k * 1.05
            c.circ(hx + 110 * math.cos(ang), hy - 60 + 50 * math.sin(ang), 16, BUSY if k % 2 else (230, 140, 200), m3, bg=ROOM)
        key(c, hx, hy - 120, .7, PLAN, m3 * (.4 + .6 * (x < 960)), bg=ROOM)

def s_fix(c, T, t):
    """Say it out loud: a speech bubble with the key and the word 'KEYS!'. Then read silently vs aloud. Then it survives the doorway."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Say it ', INK), ('out loud', PLAN), (' before you go', INK)], sw_out(T, 1), size=80)
    headline(c, [('Said aloud: ', PLAN), ('remembered better', GR)], sw_in(T, 1) * sw_out(T, 2), size=80)
    headline(c, [('Your plan ', INK), ('stands out', PLAN)], sw_in(T, 2))
    m1, m2 = hl(1), hl(2)
    if m1 < .01 or m2 > .01:
        a = 1.0 if m1 < .01 else m2
        rooms(c, 200, 1720, 320, FL, [1100], a)
        if m2 > .01:
            x, u = walk_x(T(2), 560, 1380, 0, 3.2)
        else:
            x, u = 560, 0
        person(c, x, FL, 1.0, t * 1.1, a, walking=0 < u < 1)
        hx, hy = x + 6, FL - 178
        c.rr(hx + 50, hy - 200, hx + 330, hy - 70, 40, CARD, a * fd(t, .3), outline=PLAN, ow=4, bg=ROOM)
        c.line([(hx + 60, hy - 90), (hx + 30, hy - 30), (hx + 100, hy - 74)], PLAN, 4, a * fd(t, .3), ROOM)
        key(c, hx + 120, hy - 135, .8, PLAN, a * fd(t, .3))
        c.text(hx + 250, hy - 135, 'keys!', 44, PLAN, a * fd(t, .5), w='Bold', bg=CARD)
    if m1 > .01 and m2 < .01:
        a = m1
        for k, (lbl, col, sub) in enumerate((('read silently', DIM, 'remembered less'), ('read aloud', PLAN, 'remembered better'))):
            x = 560 + k * 800
            c.rr(x - 300, 320, x + 300, 800, 30, CARD, a, outline=col, ow=5 if k else 3)
            c.text(x, 400, lbl, 48, col, a, w='Bold', bg=CARD)
            if k == 0:
                c.circ(x, 560, 70, BODY, a, bg=CARD)
                c.line([(x - 30, 590), (x + 30, 590)], DARK, 6, a, BODY); c.circ(x - 24, 540, 8, DARK, a, bg=BODY); c.circ(x + 24, 540, 8, DARK, a, bg=BODY)
            else:
                c.circ(x, 560, 70, BODY, a, bg=CARD)
                c.circ(x, 595, 20, DARK, a, bg=BODY); c.circ(x - 24, 540, 8, DARK, a, bg=BODY); c.circ(x + 24, 540, 8, DARK, a, bg=BODY)
                for j in range(3):
                    r = 90 + j * 26 + 10 * math.sin(t * 5)
                    c.line([(x + r * math.cos(th), 560 + r * math.sin(th)) for th in [i / 10 - .6 for i in range(13)]], PLAN, 5, a * (1 - j * .25), CARD)
            c.text(x, 720, sub, 40, GR if k else DIM, a, w='Bold', bg=CARD)
        c.text(960, 860, "memory researchers call it 'the production effect'", 30, DIM, a, w='Medium')

def s_recap(c, T, t):
    """Recap: three tiles with small pictures."""
    hl = lambda i: hl_(T, i)
    headline(c, [('Three things ', INK), ('to keep', YE)], 1)
    cols = ((1, 'Doorways', 'in lab tests, people', 'forgot more after one', DOOR),
            (2, 'Events', 'your brain cuts life', 'into chunks', EVT),
            (3, 'Busy mind', 'say your plan', 'out loud first', PLAN))
    for ln, l1, l2, l3, col in cols:
        m = hl(ln); x = 360 + (ln - 1) * 600; dy = 40 * (1 - m); a = .35 + .65 * m
        c.rr(x - 270, 280 + dy, x + 270, 800 + dy, 30, CARD, a, outline=col, ow=4)
        if ln == 1:
            c.line([(x - 50, 520 + dy), (x - 50, 360 + dy), (x + 50, 360 + dy), (x + 50, 520 + dy)], DOOR, 8, a, CARD)
            person(c, x - 5, 520 + dy, .6, t, a, bg=CARD)
        elif ln == 2:
            for k, fc in enumerate((EVT, (110, 150, 255), (90, 200, 170))):
                folder(c, x - 120 + k * 120, 460 + dy, 100, 70, fc, a, bg=CARD)
        else:
            c.rr(x - 140, 380 + dy, x + 140, 500 + dy, 36, ROOM, a, outline=PLAN, ow=3, bg=CARD)
            key(c, x - 50, 440 + dy, .8, PLAN, a, bg=ROOM)
            c.text(x + 70, 440 + dy, 'keys!', 36, PLAN, a, w='Bold', bg=ROOM)
        c.text(x, 600 + dy, f'{ln}. {l1}', 40, col, a, w='Bold', bg=CARD)
        c.text(x, 665 + dy, l2, 34, INK, m, w='Medium', bg=CARD)
        c.text(x, 712 + dy, l3, 34, INK, m, w='Medium', bg=CARD)
    c.text(960, 860, 'Short Story Long Thinking', 52, CY, hl(4), w='Bold')

def thumb_art(c):
    """A big doorway with a figure stepping through and a thought bubble holding a '?', in the right third."""
    c.rr(1300, 150, 1700, 760, 10, ROOM, 1)
    c.line([(1360, 760), (1360, 230), (1640, 230), (1640, 760)], DOOR, 16, 1, ROOM)
    c.rr(1372, 242, 1628, 760, 4, DOOR, .18, bg=ROOM)
    person(c, 1480, 740, 1.7, .2, 1, bg=ROOM)
    bubble(c, 1640, 220, 80, 1, bg=BG, outline=YE, src=(1520, 400))
    qmark(c, 1640, 222, 110, YE, 1)

SCENES = [
 ('THE KITCHEN', ["You walk into the kitchen, and you stop. Why did you come in here?",
                  "You knew a second ago.",
                  "Then you walked through a door. And psychologists think that door may be part of the reason."], s_hook),
 ('THE LAB TEST', ["In 2011, psychologists at the University of Notre Dame tested this.",
                   "People walked through rooms on a screen, carrying objects they could no longer see, and swapping them at tables.",
                   "Every so often, they were asked: which object are you carrying?",
                   "After walking through a doorway, people answered more slowly and made more mistakes than after walking the same distance inside one room."], s_lab),
 ('REAL ROOMS', ["Then they built real rooms in the lab, with real tables, and the objects hidden in boxes.",
                 "The doorway effect showed up again.",
                 "Later, another team found that even imagining walking through a doorway made people forget more."], s_real),
 ('WHY A DOORWAY?', ["So why would a doorway do that?",
                     "Your brain doesn't store your day as one long video. It cuts it into chunks, called events.",
                     "A doorway is a strong sign that one event has ended, and a new one has started.",
                     "So the old chunk gets filed away, and the plan you made in it is harder to reach."], s_events),
 ('QUICK QUESTION', ["Quick question. In one test, people walked back through a door, into the room where they started. Did going back help them remember?"], s_quiz),
 ('THE ANSWER', ["No. In that test, going back to the first room didn't help.",
                 "The researchers took that as a sign that what matters is starting a new event, not just being in a different room."], s_answer),
 ('THE TWIST', ["But doorways don't always make us forget.",
                "In 2021, another team ran four new experiments, and mostly didn't find the effect.",
                "It only showed up when people's minds were busy, counting backwards as they moved.",
                "So a doorway is most likely to wipe your plan when you're juggling other thoughts on the way."], s_twist),
 ('THE FIX', ["So here's a simple thing to try. Before you go, say what you're going for, out loud.",
              "In memory studies, words read aloud are remembered better than words read silently. It's called the production effect.",
              "Saying it may help your plan stand out, so it's easier to find on the other side of the door."], s_fix),
 ('RECAP', ["Three things to keep.",
            "One: in lab tests, walking through a doorway made people forget more than walking the same distance in one room.",
            "Two: your brain cuts life into events, and a doorway can mark a new one.",
            "Three: it bites hardest when your mind is busy, so say your plan out loud before you go.",
            "Subscribe to Short Story Long Thinking for more."], s_recap),
]

# ---------- the Short: its own complete mini-story (question, test, why, fix, payoff) ----------
def short_hook(c, T, t):
    hl = lambda i: hl_(T, i)
    s_hook(c, lambda i: T(0) - .1 if i == 0 else (T(1) if i in (1, 2) else -99), t)

def short_lab(c, T, t):
    s_lab(c, lambda i: (T(0) + 9) if i == 1 else (T(0) - 3.2 if i == 3 else (-99 if i in (0, 2) else -99)), t)

def short_events(c, T, t):
    s_events(c, lambda i: T(0) + 9 if i == 0 else (T(0) if i == 1 else (T(1) if i == 2 else (T(1) - 2.0 if i == 3 else -99))), t)

def short_fix(c, T, t):
    s_fix(c, lambda i: T(1) if i in (1, 2) else -99, t)

SHORT_SCENES = [
 ('THE QUESTION', ["Why do you forget why you walked into a room?",
                   "Part of the answer may be the doorway."], short_hook),
 ('THE TEST', ["In lab tests, people who walked through a doorway forgot more about the object they were carrying than people who walked the same distance inside one room."], short_lab),
 ('WHY', ["Your brain cuts your day into chunks, called events.",
          "A doorway tells it one event has ended, so the plan you made in the last room gets filed away."], short_events),
 ('THE FIX', ["It hits hardest when your mind is busy. So before you go, say what you're going for, out loud.",
              "Words said aloud are easier to remember."], short_fix),
 ('SO', ["The doorway files your plan away.",
         "So say it out loud first."], card("The doorway files it away.", "Say it out loud first.", size=80)),
]
SHORT_HITS = [(4, 0, 0.0)]
