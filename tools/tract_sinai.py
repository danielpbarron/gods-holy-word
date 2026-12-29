"""The drawings of the tract design "Mount Sinai" (tools/tracts.py, and its QR code in tools/tract_codes.py), scratched white and amber out of black: the people
at the foot of the mountain and the bounds around it (Exodus 19:12, 17), sounds, lightning and a heavy cloud (19:16), the smoke going up like the smoke of a
furnace and the whole mountain trembling (19:18), and the two tablets (31:18). Our own drawings; on the mountain there is only fire."""
from tract_kit import *
BLACK, WHITE, AMBER, HOT, GREY = '#0b0a0a', '#f4efe4', '#f0941f', '#ffd27a', '#8d8a86'
S = lambda c, d, w=1.8, o=1: f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" d="{d}"/>'
def ridge(x, peaks):
    """How high the mountain stands at x, and which way it falls there."""
    best = max(((h * max(0, 1 - abs(x - p) / w) ** .86, p, w, h) for p, w, h in peaks)); return best[0], (-1 if x < best[1] else 1)
def mountain(peaks, y0, x0, x1, light, seed=1, n=1500, c=WHITE, l=(9, 34), w=1.9, warm=None):
    """A mountain in scratches that run down its sides; light(x, y) from 0 to 1 says how thickly; warm(x, y): how much of it is lit by the fire."""
    r = random.Random(seed); A = {c: '', AMBER: '', HOT: ''}; top = lambda x: ridge(x, peaks)[0] * (1 + .09 * math.sin(x * .045 + seed) + .05 * math.sin(x * .13 + 2 * seed) + .025 * math.sin(x * .37))
    pts = [(x, y0 - top(x)) for x in range(int(x0), int(x1) + 1, 7)]; b = P(BLACK, poly(pts + [(x1, y0 + 60), (x0, y0 + 60)])); m = 0
    while m < n:
        x = r.uniform(x0, x1); h, s = ridge(x, peaks); h = top(x)
        if h < 6: m += .2; continue
        d = h * r.random() ** 1.15; y = y0 - h + d; m += .34
        rib = .5 + .5 * math.sin(x * .05 + d * .021 * s + seed) * math.sin(x * .021 - d * .013 + seed * 2)
        if r.random() > light(x, y) * (.25 + 1.1 * rib ** 1.6): continue
        a = math.atan2(1, s * r.uniform(.34, .8)); q = r.uniform(*l); u, v = x + q * math.cos(a), y + q * math.sin(a); k = c if not warm or r.random() > warm(x, y) else r.choice((AMBER, AMBER, HOT)); A[k] += f'M{x:.0f} {y:.0f}l{u-x:.0f} {v-y:.0f}'; m += 1
    return b + ''.join(S(k, d, w) for k, d in A.items() if d) + S(c, 'M' + 'L'.join(f'{x} {y:.0f}' for x, y in pts), 2, .8)
def billow(x, y, q, r, c, turns=5, w=1.8, o=.9, a0=2.4, a1=6.9):
    """One roll of smoke: arcs within arcs, broken."""
    d = ''
    for j in range(turns):
        k = q * (1 - j / (turns + .6)); a = a0 + r.uniform(-.2, .2)
        while a < a1 - .25: e = min(a1, a + r.uniform(.35, 1.1)); d += f'M{f(x+k*math.cos(a))} {f(y+k*.86*math.sin(a))}A{f(k)} {f(k*.86)} 0 0 1 {f(x+k*math.cos(e))} {f(y+k*.86*math.sin(e))}'; a = e + r.uniform(.06, .22)
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(q+2)}" ry="{f(q*.86+2)}" fill="{BLACK}"/>' + S(c, d, w, o)
def smoke(cx, y0, y1, seed=1, spread=.5, q0=26, q1=96, warm=.3, step=.52, w=1.8):
    """Smoke going up from cx, y0 like the smoke of a furnace."""
    r = random.Random(seed); o = []; y = y0
    while y > y1:
        t = (y0 - y) / (y0 - y1); q = q0 + (q1 - q0) * t; m = 1 + int(3.2 * t ** .7 * spread * 2)
        for i in range(m + 1): o.append((y + r.uniform(-.3, .3) * q, cx + (i - m / 2) * q * 1.16 + r.uniform(-.25, .25) * q, q * r.uniform(.8, 1.14), t))
        y -= q * step
    return ''.join(billow(x, y, q, r, (HOT if r.random() < .3 else AMBER) if r.random() < warm * (1.5 - 2.4 * t) else WHITE if r.random() < .72 else GREY, 5 if q > 40 else 4, w) for y, x, q, t in sorted(o))
def bolt(x, y, y1, seed, w=5, lean=0, c=WHITE, fork=True):
    r = random.Random(seed); p = [(x, y)]
    while p[-1][1] < y1: p.append((p[-1][0] + r.uniform(-30, 30) + lean, p[-1][1] + r.uniform(20, 52)))
    up, dn = [], []
    for i, (a, b) in enumerate(p): k = w * (1 - i / len(p)) * .9 + .7; up.append((a - k, b)); dn.append((a + k, b))
    b = P(BLACK, poly([(a - 5, y) for a, y in up] + [(a + 5, y) for a, y in dn[::-1]])) + P(c, poly(up + dn[::-1]))
    if fork: b += ''.join(bolt(*p[i], p[i][1] + r.uniform(60, 130), seed * 7 + i, w * .45, r.choice((-16, 16)), c, False) for i in range(2, len(p) - 2, 3))
    return b
def rays_(cx, cy, r0, r1, n, seed, c=WHITE, w=1.7, a0=math.pi, a1=math.tau, o=.8):
    r = random.Random(seed); d = ''
    for i in range(n): a = a0 + (a1 - a0) * (i + r.uniform(.1, .9)) / n; p = r0 + (r1 - r0) * r.random() ** 1.3; q = p + r.uniform(18, 74); d += f'M{f(cx+p*math.cos(a))} {f(cy+p*math.sin(a))}L{f(cx+q*math.cos(a))} {f(cy+q*math.sin(a))}'
    return S(c, d, w, o)
def flames_(cx, y, w, h, seed, n=200):
    """The fire on the top of the mountain."""
    r = random.Random(seed); A = {AMBER: '', HOT: '', WHITE: ''}
    for _ in range(n):
        u = r.gauss(0, .3); x = cx + u * w; q = h * math.exp(-u * u * 3.4) * r.uniform(.25, 1); z = y + r.uniform(-.2, .12) * h; b_ = r.uniform(-.22, .22) * q
        A[WHITE if abs(u) < .13 and r.random() < .6 else HOT if abs(u) < .3 and r.random() < .6 else AMBER] += f'M{f(x)} {f(z)}q{f(b_)} {f(-q*.5)} {f(u*w*.12)} {f(-q)}'
    return ''.join(S(c, d, 2.4) for c, d in A.items())
CAST = [(0, (14, 14)), (1, (14, 14)), (2, (14, 14)), (3, (14, 14)), (0, (16, 118)), (3, (120, 16)), (1, (112, 118)), (2, (120, 16))]
def who(i, arms): c = (WHITE, WHITE, '#cfc8bb', AMBER)[i]; return person(BLACK, BLACK, BLACK, None, arms, None, AMBER if i == 0 else WHITE, 2.4, c, c, BLACK)
def crowd(y, k, x0, x1, step, seed):
    """The people, each one of a few drawings used again."""
    r = random.Random(seed); b = '<defs>' + ''.join(f'<g id="snc{seed}-{i}">{who(*q)}</g>' for i, q in enumerate(CAST)) + f'<g id="snc{seed}-8">{bowed(BLACK, BLACK, BLACK, 2.6, WHITE, WHITE)}</g></defs>'; x = x0
    while x < x1: b += f'<use href="#snc{seed}-{r.choice((0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 7, 8))}" transform="translate({x:.0f} {y+r.uniform(-3,3):.0f}) scale({k*r.uniform(.94,1.05):.2f})"/>'; x += step * r.uniform(.86, 1.16)
    return b
def cover(x0=-1300, x1=2300, y0=-900):
    lit = lambda x, y: max(.1, 1 - math.hypot(x - 450, (y - 200) * .9) / 640); hot = lambda x, y: max(0, .95 - math.hypot(x - 450, y - 190) / 190)
    b = R(x0, y0, x1 - x0, 1620, BLACK) + rays_(450, 190, 170, 1000, 420, 3) + smoke(450, 150, y0, 5, .8, 34, 150, .5) + ''.join(billow(x, y, q, random.Random(x + 9999), (WHITE, GREY)[x % 2], 6) for x, y, q in ((-60, 20, 120), (-240, 70, 140), (-430, 10, 150), (960, 30, 120), (1141, 70, 140), (1330, 10, 150), (130, -130, 130), (780, -120, 130), (-620, 60, 160), (1521, 60, 160), (-820, 0, 170), (1721, 0, 170)))
    b += bolt(236, -36, 340, 4, 7) + bolt(690, -40, 310, 9, 7) + bolt(-170, 90, 420, 6, 6) + bolt(1080, 80, 420, 12, 6)
    b += mountain(((450, 430, 372), (90, 300, 200), (830, 300, 210), (-300, 380, 170), (1230, 380, 170)), 560, x0 + 360, x1 - 360, lit, 2, 2300, warm=hot) + flames_(450, 196, 190, 150, 8, 260)
    b += R(x0, 556, x1 - x0, 200, BLACK) + S(WHITE, ''.join(f'M{x} {y}l{q} 0' for x, y, q in ((random.Random(i).randint(x0, x1), 560 + random.Random(i + 5).randint(0, 74), random.Random(i + 9).randint(14, 60)) for i in range(330))), 1.6, .7)
    b += ''.join(put(rock(17, i, BLACK, None, None, 2.2, WHITE), x, 566, 1) for i, x in enumerate(range(x0, x1, 58)))
    return b + crowd(604, .82, x0, x1, 46, 21) + crowd(640, 1.02, x0 + 20, x1, 56, 23)
def one():
    """The people brought out of the camp to meet with God, standing at the foot of the mountain, and the bounds set round it."""
    b = R(-900, 0, 2700, 342, BLACK) + rays_(450, 40, 60, 900, 300, 31, a0=0, a1=math.pi, o=.55) + mountain(((450, 520, 210), (-250, 460, 130), (1150, 460, 130)), 236, -900, 1800, lambda x, y: max(.12, .95 - abs(x - 450) / 900), 13, 900) + ''.join(billow(x, y, q, random.Random(x + 99), (WHITE, AMBER, GREY)[abs(x) % 3], 5) for x, y, q in ((450, 26, 62), (372, 8, 54), (531, 10, 54), (300, -8, 50), (603, -8, 50), (222, -20, 46), (681, -20, 46)))
    tent = B(BLACK, 'M-64 0L-8 -72L60 0Z', 2.4, WHITE) + S(WHITE, 'M-8 -72L-20 0M-8 -72L10 0M-46 -8l26 -36M-34 -4l18 -40M24 -6l-22 -46M38 -6l-28 -46', 1.8)
    b += R(-900, 234, 2700, 120, BLACK) + ''.join(put(tent, x, y, k) for x, y, k in ((-40, 262, .8), (-180, 256, .74), (-330, 264, .8), (-480, 256, .74), (-640, 264, .8), (-790, 256, .74), (950, 262, .8), (1090, 256, .74), (1240, 264, .8), (1390, 256, .74), (1540, 264, .8), (1690, 256, .74)))
    b += ''.join(put(rock(15, i + 3, BLACK, None, None, 2.2, AMBER), x, 252, 1) for i, x in enumerate(range(110, 800, 46)))
    return b + crowd(300, .74, -880, 1800, 40, 33) + crowd(336, .94, -900, 1800, 50, 35)
def two():
    """Sounds and lightnings, and a heavy cloud on the mountain."""
    b = R(-900, 0, 2700, 342, BLACK) + rays_(450, 330, 100, 1100, 420, 41, o=.6); r = random.Random(43)
    b += ''.join(billow(x, y, q, r, WHITE if (x // 7) % 3 else GREY, 6) for y, x, q in sorted((r.uniform(-20, 74), x, r.uniform(58, 100)) for x in range(-930, 1860, 62)))
    b += ''.join(bolt(x, y, 330, s, w, l, c) for x, y, s, w, l, c in ((330, 86, 3, 8, 3, WHITE), (560, 92, 14, 7, -3, AMBER), (90, 90, 6, 7, 3, AMBER), (820, 86, 8, 8, -2, WHITE), (-140, 92, 11, 7, 0, WHITE), (1060, 92, 13, 7, 2, AMBER), (-390, 88, 17, 8, 3, WHITE), (1310, 88, 19, 7, -3, WHITE), (-650, 90, 22, 7, -2, AMBER), (1560, 90, 25, 8, 2, WHITE)))
    return b
def sound():
    """The sound of a horn, very strong: rings going out."""
    return R(-900, 0, 2700, 182, BLACK) + ''.join(S((WHITE, AMBER, WHITE, HOT)[i % 4], ''.join(f'M{f(450+q*math.cos(a))} {f(91+q*math.sin(a))}A{q} {q} 0 0 1 {f(450+q*math.cos(e))} {f(91+q*math.sin(e))}' for a, e in ((k * math.tau / n + .02 * (i % 3), (k + .8) * math.tau / n + .02 * (i % 3)) for k in range(n)) if abs(q * math.sin((a + e) / 2)) < 130), 2.6 - (i % 3) * .5, .95) for i, (q, n) in enumerate((q, max(8, int(q / 7))) for q in range(14, 1370, 17)))
def three():
    """All of Mount Sinai smoked, for Yehvah came down upon it in the fire, and the whole mountain trembled greatly."""
    hot = lambda x, y: max(0, 1 - math.hypot(x - 450, y - 150) / 230)
    b = R(-900, 0, 2700, 342, BLACK) + smoke(450, 112, -190, 51, 1.1, 34, 92, .9, .5) + ''.join(billow(x, y, q, random.Random(x + 77), (WHITE, GREY)[x % 2], 5) for x, y, q in ((20, 30, 70), (-111, 60, 76), (-250, 26, 78), (-391, 62, 78), (-540, 26, 80), (-701, 60, 80), (-850, 30, 80), (880, 30, 70), (1011, 60, 76), (1150, 26, 78), (1291, 62, 78), (1440, 26, 80), (1601, 60, 80), (1750, 30, 80)))
    b += mountain(((450, 470, 250), (-300, 480, 170), (1200, 480, 170)), 350, -900, 1800, lambda x, y: max(.2, 1 - math.hypot(x - 450, (y - 120) * .8) / 760), 53, 1700, warm=hot) + flames_(450, 130, 170, 124, 55, 230)
    r = random.Random(57); d = ''
    for x, y, a in ((400, 170, 2.2), (520, 176, 1), (300, 230, 2), (620, 236, 1.2), (120, 270, 1.9), (800, 276, 1.3), (-200, 250, 1.8), (1120, 256, 1.4)):
        d += f'M{x} {y}'
        for _ in range(5): x += 24 * math.cos(a) + r.uniform(-11, 11); y += 24 * math.sin(a) + r.uniform(-4, 9); d += f'L{x:.0f} {y:.0f}'
    return b + S(BLACK, d, 9) + S(AMBER, d, 3) + ''.join(turn(rock(q, i, BLACK, None, None, 2.4, WHITE), x, y, a, 1) for i, (x, y, q, a) in enumerate(((262, 326, 26, 14), (640, 330, 24, -10), (330, 300, 15, 30), (580, 306, 14, -30), (40, 326, 28, 10), (870, 326, 28, -12), (-300, 328, 30, 10), (1210, 328, 30, -8))))
def teeth():
    """The top of the cloud, lit from within."""
    r = random.Random(61); return R(-900, 0, 2700, 182, BLACK) + ''.join(billow(x, y, q, r, (WHITE, WHITE, GREY, AMBER)[i % 4], 4) for i, (y, x, q) in enumerate(sorted((r.uniform(64, 190), x, r.uniform(38, 66)) for x in range(-930, 1860, 36))))
def tablet(seed):
    """A tablet of stone, written upon; the writing is only strokes."""
    r = random.Random(seed); d = ''
    for j in range(8):
        x = -58
        while x < 52: q = r.uniform(5, 13); d += r.choice((f'M{f(x)} {-196+j*22}l{f(q*.6)} 9M{f(x+q*.6)} {-196+j*22}l{f(-q*.3)} 12', f'M{f(x)} {-196+j*22}v12M{f(x)} {-196+j*22}h{f(q*.7)}', f'M{f(x)} {-194+j*22}h{f(q*.8)}l-3 10', f'M{f(x)} {-184+j*22}l{f(q*.4)} -12l{f(q*.4)} 12')); x += q + r.uniform(4, 9)
    h = ''.join(f'M{f(x)} {f(y)}l{f(r.uniform(6,16))} {f(r.uniform(-3,3))}' for x, y in ((r.uniform(-72, 60), r.uniform(-226, -6)) for _ in range(90)))
    return B(BLACK, 'M-78 0V-196C-78 -248 78 -248 78 -196V0Z', 3.4, WHITE) + S(GREY, h, 1.3, .6) + S(HOT, d, 3) + S(WHITE, 'M78 -196L92 -188V10L78 0M92 10H-62L-78 0', 2.4)
def four():
    """The two tablets of stone, written with the finger of God."""
    b = R(-900, 0, 2700, 342, BLACK) + rays_(450, 200, 170, 1200, 560, 71, HOT, 1.8, 0, math.tau, .75) + rays_(450, 200, 190, 1200, 420, 73, WHITE, 1.6, 0, math.tau, .6)
    b += turn(tablet(3), 356, 300, -4, 1.08) + turn(tablet(9), 548, 300, 4, 1.08)
    return b + R(-900, 306, 2700, 40, BLACK) + S(WHITE, ''.join(f'M{x} {y}l{q} 0' for x, y, q in ((random.Random(i).randint(-900, 1800), 308 + random.Random(i + 5).randint(0, 30), random.Random(i + 9).randint(20, 80)) for i in range(260))), 1.7, .8)
