"""The drawings of the tract design "The day the sun stood still" (tools/tracts.py, and its QR code in tools/tract_codes.py), made of nothing but circles, squares,
triangles and straight lines: the march up from the Gilgal all night (Joshua 10:9), the great stones Yehvah cast from the heavens on the slope of the House of
Horon (10:11), the sun still over Gibeon and the moon over the valley Aijalon (10:12-13), hour after hour in the same place. Our own drawings."""
from tract_kit import *
WHITE, INK, YEL, ORANGE, RED, BLUE, PALE, NAVY = '#f6f0e4', '#141414', '#ffc60b', '#ff7a1a', '#e2301c', '#1d55b5', '#a9d0ee', '#12244f'
T = lambda c, *q: P(c, poly(q)); half = lambda c, x, y, r, a=0: f'<path fill="{c}" transform="rotate({a} {x} {y})" d="M{x-r} {y}A{r} {r} 0 0 1 {x+r} {y}Z"/>'
quarter = lambda c, x, y, r, a=0: f'<path fill="{c}" transform="rotate({a} {x} {y})" d="M{x} {y}V{y-r}A{r} {r} 0 0 1 {x+r} {y}Z"/>'
def sun(x, y, r, seg=16, skip=()): return ''.join(f'<path fill="{ORANGE if i % 2 else RED}" transform="rotate({i*360/seg:.2f} {x} {y})" d="M{x-r*.075:.1f} {y-r*1.12:.1f}h{r*.15:.1f}v{-r*(.5 if i % 2 else .32):.1f}h{-r*.15:.1f}z"/>' for i in range(seg) if i not in skip) + C(x, y, r, YEL)
def moon(x, y, r, c=WHITE, back=PALE): return C(x, y, r, c) + f'<path fill="{back if back != c else WHITE}" d="M{x} {y-r}A{r} {r} 0 0 1 {x} {y+r}A{r*1.3:.1f} {r*1.3:.1f} 0 0 0 {x} {y-r}Z"/>'
def man(c=INK, s=None, k=1): return T(c, (-9, 0), (0, -30), (9, 0)) + C(0, -34, 6.5, s or c)
def gibeon(x, y, k=1):
    """The city on its hill, in squares."""
    b = ''
    for i, (u, h, c) in enumerate(((-90, 60, WHITE), (-60, 96, RED), (-30, 74, WHITE), (0, 124, ORANGE), (30, 88, WHITE), (60, 58, RED))): b += R(u, -h, 30, h, c) + ''.join(R(u + 9, -h + 12 + j * 24, 12, 12, INK) for j in range(int((h - 14) / 24)))
    return put(b, x, y, k)
def cover(x0=-1300, x1=2300, y0=-900):
    b = R(x0, y0, x1 - x0, 1700, BLUE) + ''.join(f'<circle cx="560" cy="180" r="{q}" fill="{c}"/>' for q, c in ((1500, '#1a4da6'), (1180, '#2360c4'), (880, '#1d55b5'), (640, '#2d6ed2'), (440, '#4f93e6'), (300, PALE)))
    b += sun(560, 180, 150, 20, (9, 10, 11)) + moon(268, 268, 58)
    b += T(NAVY, (x0, 640), (-700, 420), (-220, 600), (60, 430), (268, 640)) + T('#0c1a3a', (268, 640), (420, 480), (900, 640)) + T(NAVY, (900, 640), (1300, 400), (1700, 620), (2000, 440), (x1, 640)) + gibeon(596, 470, .92) + T(INK, (300, 700), (520, 452), (760, 452), (1200, 700))
    b += T(YEL, (x0, 700), (x0, 640), (150, 640), (520, 452), (548, 452), (330, 700)) + T(ORANGE, (x0, 700), (x0, 672), (160, 672), (330, 584), (330, 700)) + R(x0, 640, x1 - x0, 60, INK)
    r = random.Random(3); b += ''.join(put(man((INK, RED, NAVY)[i % 3]), 500 - i * 27, 466 + i * 13.8, .92) for i in range(13)) + ''.join(put(man((INK, RED, NAVY)[i % 3]), 126 - i * 30, 641, .92) for i in range(46))
    b += ''.join(C(x, y, q, WHITE) + f'<path fill="{PALE}" d="M{x} {y-q}A{q} {q} 0 0 1 {x} {y+q}Z"/>' + L(f'M{x+q*1.1:.0f} {y-q*1.5:.0f}l{q*1.6:.0f} {-q*1.9:.0f}', WHITE, 4) for x, y, q in ((392, 424, 15), (330, 476, 19), (428, 356, 11), (252, 470, 14), (206, 540, 18), (138, 500, 14), (70, 560, 19), (20, 480, 13), (-60, 540, 18), (-140, 480, 14), (-220, 556, 19), (-330, 500, 15), (-430, 560, 18), (-560, 490, 14), (-680, 556, 18), (-800, 500, 14)))
    return b
def one():
    """He went up from the Gilgal all the night."""
    b = R(-900, 0, 2700, 342, NAVY) + ''.join(R(x, y, 6, 6, WHITE) for x, y in ((random.Random(i).randint(-900, 1800), random.Random(i + 300).randint(8, 150)) for i in range(70)))
    b += moon(600, 70, 40) + ''.join(T(c, (-900, 342), (-900, y), (1800, y - s), (1800, 342)) for y, s, c in ((560, 480, '#1d3a7a'), (650, 480, BLUE), (740, 480, INK))); at = lambda x, y: y - (x + 900) * 480 / 2700
    for y, k, st, cs in ((560, 1.15, 34, (WHITE, YEL)), (650, 1.45, 44, (YEL, ORANGE, RED)), (740, 1.7, 52, (WHITE, PALE))): b += ''.join(put(man(cs[i % len(cs)]) + (R(12, -58, 3, 60, cs[i % len(cs)]) if i % 2 else ''), x, round(at(x, y) + 2, 1), k) for i, x in enumerate(range(-890, 1800, st)))
    return b
def two():
    """Yehvah cast upon them great stones from the heavens; more died in the hailstones than by the sword."""
    b = R(-900, 0, 2700, 342, RED) + ''.join(T('#c42414', (x, 0), (x + 60, 0), (x - 140, 342), (x - 200, 342)) for x in range(-800, 2100, 120)) + T(INK, (-900, 342), (-900, 316), (1800, 270), (1800, 342)); r = random.Random(5); pts = []
    while len(pts) < 62:
        x, y, q = r.uniform(-900, 1800), r.uniform(-10, 250), r.choice((13, 18, 24, 32))
        if all(math.hypot(x - u, y - v) > q + w + 12 for u, v, w in pts): pts.append((round(x), round(y), q))
    b += ''.join(put(turn(man(YEL if i % 4 == 0 else WHITE), 0, 0, (-12, -24, -18)[i % 3], 1), x, round(316 - (x + 900) * 46 / 2700 + 2), 1.2) for i, x in enumerate(range(-880, 1800, 44)))
    return b + ''.join(T(WHITE, (x + q * .5, y - q * .86), (x + q * 2.6, y - q * 3), (x + q * .87, y - q * .2)).replace('<path', '<path opacity=".5"') + C(x, y, q, WHITE) + f'<path fill="{PALE}" transform="rotate(35 {x} {y})" d="M{x} {y-q}A{q} {q} 0 0 1 {x} {y+q}Z"/>' for x, y, q in pts)
def hours(what):
    """Twelve hours side by side: everything round it changes, it stays where it is."""
    cs = ((PALE, WHITE), (YEL, WHITE), (WHITE, PALE), (ORANGE, YEL), (BLUE, PALE), (RED, ORANGE)) if what == 'sun' else ((NAVY, BLUE), (INK, NAVY), (BLUE, NAVY), (INK, '#30415f'), (NAVY, PALE), (BLUE, INK)); b = ''
    for i, x in enumerate(range(-945, 1800, 180)):
        c, e = cs[i % 6]; b += R(x, 0, 180, 182, c) + (R(x, 132, 180, 50, INK) + C(x + 90, 66, 40, YEL if c not in (YEL,) else RED, 0) + T(e if e != c else WHITE, (x + 90, 132), (x + 78, 132), (x + 90, 104), (x + 102, 132)) if what == 'sun' else T(e, (x, 182), (x, 96), (x + 90, 170), (x + 180, 96), (x + 180, 182)) + moon(x + 90, 70, 36)) + R(x + 176, 0, 4, 182, INK)
    return b
def three():
    """The sun stood in the half of the heavens, and did not hasten to go in about a complete day."""
    b = R(-900, 0, 2700, 342, YEL) + ''.join(half(c, 450, 342, q) for q, c in ((1320, WHITE), (1180, YEL), (1040, WHITE), (900, ORANGE), (760, YEL), (620, WHITE), (480, ORANGE), (352, RED))) + half(YEL, 450, 342, 236)
    return b + ''.join(f'<path fill="{INK}" transform="rotate({a} 450 342)" d="M446 {342-(332 if a % 30 == 0 else 312)}h8v{34 if a % 30 == 0 else 16}h-8z"/>' for a in range(-80, 81, 10)) + T(INK, (436, 342), (450, 122), (464, 342)) + C(450, 342, 40, INK)
def four():
    """Yehvah fought for Israel: the sun over Gibeon, the moon over the valley Aijalon."""
    b = R(-900, 0, 1350, 342, NAVY) + R(450, 0, 1350, 342, YEL) + ''.join(half(c, 450, 176, q, -90) for q, c in ((170, WHITE), (120, PALE), (70, BLUE))) + ''.join(half(c, 450, 176, q, 90) for q, c in ((170, RED), (120, ORANGE), (70, WHITE)))
    b += ''.join(T(c, (x, 342), (x, 342 - h), (x + 110, 332), (x + 220, 342 - h), (x + 220, 342)) for x, h, c in ((-870, 120, BLUE), (-650, 150, INK), (-430, 120, BLUE), (-210, 150, INK), (10, 120, BLUE), (230, 0, INK))) + ''.join(moon(x, 110, 40) for x in (-760, -540, -320, -100, 120))
    b += ''.join(C(x, 104, 44, RED) for x in (780, 1000, 1220, 1440, 1660)) + R(690, 312, 1110, 30, INK) + ''.join(gibeon(x, 312, .92) for x in (780, 1000, 1220, 1440, 1660))
    return b
