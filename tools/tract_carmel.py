"""The drawings of the tract design "Mount Carmel" (tools/tracts.py, and its QR code in tools/tract_codes.py), as if cut in lino and printed in black, orange, yellow
and blue: the prophets of Baal calling from morning to noon and nobody answering (1 Kings 18:26-29), the altar of twelve stones and the water poured on it three
times (18:31-35), Yehvah's fire falling (18:38), the people on their faces (18:39), and the little cloud rising from the sea (18:44). Our own drawings; nobody's
face is seen."""
from tract_kit import *
INK, PAPER, ORANGE, YEL, BLUE, RED, PALE, CLAY = '#15110f', '#f5ead2', '#ee5a1c', '#fbb934', '#2b7299', '#b8280f', '#a9cfdc', '#c98b52'
def nick(x, y, n, a, w):
    """The mark of one push of the cutting tool."""
    c, s = math.cos(a), math.sin(a); p = lambda u, v: f'{f(x+u*c-v*s)} {f(y+u*s+v*c)}'
    return f'M{p(0,0)}Q{p(n*.35,-w)} {p(n,0)}Q{p(n*.35,w)} {p(0,0)}Z'
def burst(cx, cy, r0, r1, c, rings=9, seed=1, w=3.4, o=1, a0=0, a1=math.tau, dens=26):
    """Cuts going out on every side from cx, cy."""
    r = random.Random(seed); d = ''; step = (r1 - r0) / rings
    for i in range(rings):
        q = r0 + i * step; n = int(dens + q * (a1 - a0) / 46)
        for j in range(n): a = a0 + (a1 - a0) * (j + r.uniform(.1, .9)) / n; m = q + r.uniform(-.3, .3) * step; d += nick(cx + m * math.cos(a), cy + m * math.sin(a), step * r.uniform(.5, 1.05), a, w * r.uniform(.6, 1.2) * (1 + q / 900))
    return P(c, d) if o == 1 else P(c, d).replace('<path', f'<path opacity="{o}"')
def grain(x0, x1, y0, y1, c, n, seed, a=0, l=(24, 70), w=2.2, o=1):
    """Cuts lying all one way, for ground and water."""
    r = random.Random(seed); return P(c, ''.join(nick(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*l), a + r.uniform(-.09, .09), w * r.uniform(.6, 1.3)) for _ in range(n))).replace('<path', f'<path opacity="{o}"')
def jag(pts, k, seed):
    """An outline with the small corners a knife leaves."""
    r = random.Random(seed); out = []
    for (x, y), (u, v) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(math.hypot(u - x, v - y) / 26))
        for i in range(n): t = i / n; out.append((x + (u - x) * t + r.uniform(-k, k), y + (v - y) * t + r.uniform(-k, k)))
    return poly(out)
def stones(w=250, h=132, lit=True, seed=4):
    """The altar of twelve stones (18:31), three rows of four; stands on 0,0."""
    r = random.Random(seed); b = P(INK, jag([(-w/2-9, 6), (-w/2-6, -h-7), (w/2+6, -h-7), (w/2+9, 6)], 3, seed))
    for j in range(3):
        e = [-w/2] + sorted(-w/2 + w * (i + r.uniform(-.14, .14)) / 4 for i in (1, 2, 3)) + [w/2]
        for i in range(4):
            x, u, y = e[i] + 4, e[i+1] - 4, -h * j / 3; q = [(x + r.uniform(0, 5), y - 3), (x + r.uniform(-1, 4), y - h/3 + 8), (x + 12, y - h/3 + 3), (u - 11, y - h/3 + 4), (u - r.uniform(0, 4), y - h/3 + 11), (u - r.uniform(0, 5), y - 4)]
            b += P((YEL if j == 2 else ORANGE if j == 1 else CLAY) if lit else CLAY, jag(q, 1.6, seed * 40 + j * 4 + i)) + grain(x + 6, u - 30, y - h/3 + 12, y - 8, INK, 6, seed + j * 4 + i, .1, (10, 26), 1.6)
    return b
def wood(w=230): return ''.join(turn(P(INK, 'M-62 9L-60 -9L60 -10L63 8Z') + P(CLAY, 'M-57 5L-56 -5L56 -6L58 4Z') + grain(-50, 20, -3, 3, INK, 4, x, 0, (18, 34), 1.4), x, y, a, 1) for x, y, a in ((-66, 0, 3), (62, -2, -4), (-14, -16, -3), (50, -20, 5), (-60, -21, 6), (0, -36, 2)))
def firefall(top=-560, seed=3):
    """Yehvah's fire falling from the heavens; it lands on 0,0."""
    r = random.Random(seed); b = ''
    for c, w, k, z in ((RED, 1.22, 9, 0), (ORANGE, 1, 8, 1), (YEL, .66, 6, 2), (PAPER, .3, 4, 3)):
        L_, R_ = [], []
        for i in range(17): t = i / 16; y = top * (1 - t); u = (64 + 26 * math.sin(t * 9.4 + .6) + 150 * max(0, t - .72) ** 1.4 * 3.4) * w; m = 30 * math.sin(t * 7.2) * (1 - t); L_.append((m - u + r.uniform(-k, k) * 1.7, y)); R_.append((m + u + r.uniform(-k, k) * 1.7, y))
        b += P(c, poly(L_ + [(-112 * w, 24), (0, 40 * w), (112 * w, 24)] + R_[::-1]))
        for s in (-1, 1):
            for x, h, q in ((150, 96, .9), (104, 150, 1), (190, 54, .7)): b += turn(tongue(h * (1 - z * .17), c, 1, x + z), s * x * w, 30, s * 16, 1, s)
    return b + grain(-40, 24, top, -60, YEL, 26, seed + 3, math.pi / 2, (30, 90), 3) + grain(-86, 80, top, -90, RED, 34, seed + 4, math.pi / 2, (24, 80), 2.6)
def trench(w=330, h=44): return f'<ellipse cx="0" cy="0" rx="{w}" ry="{h}" fill="{INK}"/><ellipse cx="0" cy="-2" rx="{w-10}" ry="{h-8}" fill="{BLUE}"/>' + grain(-w * .7, w * .6, -h * .5, h * .5, PALE, 26, 6, 0, (26, 70), 2.6) + f'<ellipse cx="0" cy="-6" rx="{w-58}" ry="{h-20}" fill="{INK}"/>'
def prophet(k=1, arms=(150, 142)):
    """Elijahu, seen from behind, his arms spread out to the heavens; 100 high."""
    return person(PAPER, CLAY, BLUE, ORANGE, arms=arms, hair=INK, w=2.6, e=INK) + P(INK, nick(-9, -40, 34, math.pi * .54, 1.5), nick(1, -38, 32, math.pi / 2, 1.4), nick(10, -40, 34, math.pi * .46, 1.5))
low = lambda c=INK, e=PAPER, a=ORANGE: bowed(c, c, c, 2.2, e, a)
def cover(x0=-1300, x1=2300, y0=-560):
    b = R(x0, y0, x1 - x0, 1300, INK) + burst(450, 380, 150, 1100, PAPER, 12, 2, 3.6, dens=34) + burst(450, 380, 120, 560, YEL, 6, 5, 3.2, dens=26)
    b += P(BLUE, jag([(x0, 470), (-400, 452), (0, 470), (190, 440), (300, 430), (600, 430), (720, 444), (900, 468), (1300, 450), (x1, 470), (x1, 700), (x0, 700)], 4, 3)) + P(INK, jag([(x0, 520), (-300, 500), (60, 492), (240, 462), (660, 462), (860, 494), (1300, 500), (x1, 520), (x1, 720), (x0, 720)], 5, 5)) + grain(x0, x1, 510, 640, ORANGE, 330, 7, 0, (24, 90), 2.8) + grain(x0, x1, 500, 640, PAPER, 130, 8, 0, (16, 60), 2)
    b += put(trench(300, 40), 450, 540, 1) + put(stones(206, 112), 450, 546, 1) + put(firefall(-1000), 450, 430, .92) + grain(330, 540, 520, 552, PALE, 14, 11, -math.pi / 2, (30, 80), 3)
    b += put(prophet(), 238, 560, 1.5) + ''.join(put(low(), x, y, k, g) for x, y, k, g in ((640, 566, .84, -1), (716, 590, .96, -1), (820, 566, .84, -1), (930, 600, 1, -1), (1040, 570, .86, -1), (1170, 604, 1, -1), (1290, 574, .9, -1), (60, 598, 1, 1), (-60, 566, .86, 1), (-190, 602, 1, 1), (-330, 572, .9, 1), (-470, 604, 1, 1), (560, 622, 1, -1), (350, 626, 1, 1), (170, 632, 1, 1), (680, 636, 1.04, -1), (840, 640, 1.04, -1)))
    return b
def leap(c, s=1):
    """One of the prophets of Baal, leaping."""
    return P(c, limb([(-8, -40, 8), (-26, -24, 5.5), (-34, -4, 4)]), limb([(8, -40, 8), (22, -28, 5.5), (12, -12, 4)]), 'M-13 -84C-20 -60 -24 -44 -22 -30L24 -32C22 -48 18 -66 13 -84Q0 -92 -13 -84Z', limb([(-10, -80, 5.5), (-26, -98, 4.6), (-20, -120, 3.6)]), limb([(10, -80, 5.5), (28, -92, 4.6), (34, -114, 3.6)])) + C(1, -96, 9, c)
edge = lambda s, c, w: f'<g stroke="{c}" stroke-width="{w}" stroke-linejoin="round">{s}</g>'
def one():
    """From morning to noon they called on Baal: no voice, and no one answering."""
    b = R(-900, 0, 2700, 342, YEL) + burst(450, 70, 74, 1500, ORANGE, 13, 21, 4.4, 1, 0, math.pi, dens=30) + burst(450, 70, 74, 260, ORANGE, 3, 22, 4, 1, math.pi, math.tau) + C(450, 70, 56, PAPER)
    b += P(INK, jag([(-900, 268), (-300, 258), (300, 264), (900, 256), (1800, 266), (1800, 350), (-900, 350)], 4, 9)) + grain(-900, 1800, 276, 336, ORANGE, 170, 12, 0, (24, 80), 2.6)
    cold = P(INK, jag([(-98, 6), (-92, -92), (92, -92), (98, 6)], 3, 5)) + P(CLAY, jag([(-90, 0), (-85, -86), (85, -86), (90, 0)], 2, 6)) + grain(-80, 50, -78, -8, INK, 30, 15, 0, (18, 44), 2) + put(wood(), 0, -100, .84)
    b += ''.join(put(cold, x, 306, k) for x, k in ((450, .92), (-330, .8), (1230, .8))) + ''.join(turn(edge(leap(YEL), YEL, 5) + leap(INK), x, y, a, k, g) for x, y, a, k, g in ((300, 316, -6, 1.02, 1), (606, 312, 8, 1.02, -1), (190, 292, 5, .92, -1), (720, 296, -6, .92, 1), (60, 318, -4, 1, 1), (850, 316, 6, 1, -1), (-60, 296, 6, .92, 1), (980, 298, -4, .92, -1), (-190, 318, -5, 1, -1), (1090, 318, 6, 1, 1), (-480, 316, 5, 1, 1), (-600, 296, -5, .92, -1), (1380, 316, -6, 1, -1), (1500, 298, 5, .92, 1), (-740, 316, 6, 1, -1), (1640, 316, -4, 1, 1)))
    return b
def jar(): return P(INK, 'M-24 -4C-52 -30 -48 -76 -16 -90L-22 -108H22L16 -90C48 -76 52 -30 24 -4Z') + P(CLAY, 'M-20 -9C-44 -32 -40 -72 -10 -85L-14 -102H14L10 -85C40 -72 44 -32 20 -9Z') + grain(-26, 0, -74, -20, INK, 9, 3, .2, (18, 40), 2) + P(BLUE, 'M-40 -56L-34 -64L-28 -56L-20 -64L-12 -56L-4 -64L4 -56L12 -64L20 -56L28 -64L34 -56L40 -56V-50H-40Z')
def two():
    """Four jars of water on the offering and the wood, and again, and a third time, until the trench was full."""
    b = R(-900, 0, 2700, 342, PAPER) + burst(450, 200, 170, 1500, PALE, 12, 31, 4, 1, dens=28) + P(INK, jag([(-900, 296), (-200, 288), (450, 292), (1100, 286), (1800, 296), (1800, 350), (-900, 350)], 4, 29)) + grain(-900, 1800, 300, 338, BLUE, 130, 32, 0, (26, 80), 2.8)
    b += put(trench(270, 32), 450, 304, 1) + put(wood(), 450, 164, .9) + put(stones(220, 124, False), 450, 306, 1)
    fall = lambda x, g: P(INK, f'M{x} 58C{x+g*34} 62 {x+g*46} 96 {x+g*50} 176L{x+g*88} 182C{x+g*86} 100 {x+g*60} 40 {x+g*6} 34Z') + P(BLUE, f'M{x+g*3} 54C{x+g*38} 58 {x+g*51} 96 {x+g*55} 172L{x+g*83} 178C{x+g*80} 102 {x+g*56} 46 {x+g*8} 40Z') + grain(min(x + g * 44, x + g * 74), max(x + g * 44, x + g * 74), 74, 130, PALE, 10, int(abs(x)), math.pi * .5 - g * .16, (26, 50), 2.6)
    for x, g in ((318, 1), (582, -1)): b += fall(x, g) + turn(jar(), x - g * 62, 70, g * 104, .92, g)
    b += grain(330, 560, 180, 300, PALE, 40, 36, math.pi / 2, (20, 60), 3)
    for i, (x, c) in enumerate(((110, 1), (-10, 1), (-130, 1), (-250, 1), (790, 1), (910, 1), (1030, 1), (1150, 1), (-370, 1), (-490, 1), (1270, 1), (1390, 1))): b += put(jar(), x, 316, .96)
    return b
def three():
    """Yehvah's fire fell and consumed the offering and the wood and the stones and the dust, and licked up the water in the trench."""
    b = R(-900, 0, 2700, 342, INK) + burst(450, 230, 180, 1500, ORANGE, 13, 41, 4.6, dens=30) + burst(450, 230, 170, 520, YEL, 4, 42, 4) + put(trench(330, 34), 450, 312, 1) + put(stones(230, 124), 450, 318, 1)
    r = random.Random(4); b += clip('cmc', 'M-900 0H1800V342H-900Z', put(firefall(-620, 8), 450, 226, 1.06) + ''.join(put(tongue(r.uniform(70, 150), c, 1, r.random()), x + r.uniform(-9, 9), 330, 1) for c in (RED, ORANGE, YEL) for x in (290, 322, 350, 552, 580, 610)))
    b += ''.join(turn(P(INK, jag([(-16, 12), (-13, -11), (12, -13), (17, 10)], 2, i)) + P(YEL, jag([(-11, 8), (-9, -7), (8, -9), (12, 6)], 1.4, i)), x, y, a, 1) for i, (x, y, a) in enumerate(((300, 130, 20), (610, 110, -30), (268, 210, 50), (640, 200, 14), (330, 60, -20), (580, 44, 40))))
    return b + ''.join(put(low(INK, PAPER, YEL), x, y, k, g) for x, y, k, g in ((120, 322, 1, 1), (0, 300, .9, 1), (-120, 326, 1, 1), (-250, 304, .9, 1), (-380, 326, 1, 1), (-520, 306, .9, 1), (790, 322, 1, -1), (900, 300, .9, -1), (1030, 326, 1, -1), (1160, 304, .9, -1), (1300, 326, 1, -1), (1440, 306, .9, -1), (-660, 326, 1, 1), (1580, 326, 1, -1)))
def four():
    """And all the people saw and fell upon their faces."""
    b = R(-900, 0, 2700, 342, ORANGE) + burst(450, 90, 60, 1500, YEL, 14, 51, 4.6, dens=30) + burst(450, 90, 50, 700, PAPER, 6, 52, 3.4, dens=22) + C(450, 90, 44, PAPER)
    b += P(INK, jag([(-900, 170), (-500, 128), (-200, 158), (100, 120), (450, 96), (800, 122), (1100, 156), (1400, 126), (1800, 168), (1800, 350), (-900, 350)], 5, 53)) + grain(-900, 1800, 150, 330, RED, 260, 54, 0, (24, 80), 2.6)
    for j, (y, k, st) in enumerate(((186, .62, 74), (226, .8, 92), (272, .98, 112), (326, 1.2, 136))): b += ''.join(put(low((PAPER, YEL, BLUE, CLAY)[(i + j) % 4], INK, INK), x + (j % 2) * st * .5, y, k, 1 if x < 450 else -1) for i, x in enumerate(range(-880, 1800, st)))
    return b
def ring(): return R(-900, 0, 2700, 182, BLUE) + grain(-900, 1800, 12, 172, PALE, 260, 61, 0, (26, 90), 3) + ''.join(put(P(INK, jag([(-56, 44), (-60, -30), (-40, -46), (42, -46), (60, -28), (56, 44)], 3, i)) + P((ORANGE, YEL, CLAY)[i % 3], jag([(-49, 37), (-52, -26), (-36, -39), (37, -39), (52, -24), (49, 37)], 2, i + 9)) + grain(-42, 14, -30, 28, INK, 12, i + 70, .1, (14, 36), 2), x, 96, 1) for i, x in enumerate(range(-840, 1800, 129)))
def cloud():
    """A little cloud, as small as a man's hand, coming up from the sea."""
    b = R(-900, 0, 2700, 182, PAPER) + burst(450, 118, 90, 1500, YEL, 12, 71, 4, 1, math.pi, math.tau, dens=20) + R(-900, 118, 2700, 64, BLUE) + grain(-900, 1800, 124, 178, INK, 150, 72, 0, (30, 100), 2.8) + grain(-900, 1800, 122, 178, PALE, 120, 73, 0, (24, 80), 2.6)
    return b + P(INK, 'M396 110C378 108 380 84 398 84C398 64 430 60 436 74C446 54 482 58 482 78C504 76 508 104 488 110Z') + P(PAPER, 'M402 104C390 102 392 90 403 91C404 73 428 70 436 84C446 66 474 68 474 86C492 85 494 102 482 104Z') + grain(410, 462, 86, 100, BLUE, 9, 74, 0, (14, 30), 2)
