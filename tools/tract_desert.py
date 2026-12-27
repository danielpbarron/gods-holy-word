"""The drawings of the tract design "Desert road" (tools/tracts.py, and its QR code in tools/tract_codes.py): a red convertible on a road that will not lie
straight, bats in a blazing sky, neon that melts, a casino carpet, and ink thrown over all of it. Our own drawings, with nothing taken from any film, book or
its illustrations. Nobody in the car, no drink and no drugs."""
import math, random
from tract_creatures import P, f, put, limb
from tract_stripes import G, swirl
from tract_lanes import R, star
INK, SUN, FIRE, HOT, PINK, SAND, SKIN, TEAL, MINT, WHITE, PLUM = '#120d14', '#ffc928', '#ff7a1a', '#e8281e', '#ff3e8e', '#f0c878', '#c98a48', '#12a5a0', '#8ef0d0', '#fff8e4', '#5a1e6a'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = G('fy', ((0, '#e8281e', 1), (.45, '#ff7a1a', 1), (1, '#ffd84a', 1))) + G('nt', ((0, '#1c0a2a', 1), (1, '#7a1a6a', 1)))
def splat(r, seed=1, c=INK, fling=1):
    """A blot of thrown ink, with its drops and streaks."""
    q = random.Random(seed); n = 22; pts = []
    for i in range(n): a = 2 * math.pi * i / n; k = r * (q.uniform(.55, .8) if i % 2 else q.uniform(.85, 1.5 + .5 * (q.random() < .3))); pts.append((k * math.cos(a), k * math.sin(a)))
    m = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]; d = f'M{f(m[-1][0])} {f(m[-1][1])}' + ''.join(f'Q{f(p[0])} {f(p[1])} {f(u[0])} {f(u[1])}' for p, u in zip(pts, m)) + 'Z'
    for _ in range(int(16 * fling)):
        a = q.uniform(0, 7); k = r * q.uniform(1.4, 3.1); s = r * q.uniform(.03, .14); x, y = k * math.cos(a), k * math.sin(a); u, v = math.cos(a) * s, math.sin(a) * s; z = q.uniform(1, 4)
        d += f'M{f(x-v)} {f(y+u)}Q{f(x+u*z*2)} {f(y+v*z*2)} {f(x+v)} {f(y-u)}Q{f(x-u*2)} {f(y-v*2)} {f(x-v)} {f(y+u)}Z'
    return P(c, d)
def bat(s=1., c=INK):
    return P(c, 'M0 -10L-4 -20L-8 -10C-26 -30 -56 -34 -84 -18C-70 -14 -64 -2 -64 8C-54 -2 -42 -2 -36 10C-28 2 -18 4 -14 14L0 26L14 14C18 4 28 2 36 10C42 -2 54 -2 64 8C64 -2 70 -14 84 -18C56 -34 26 -30 8 -10L4 -20Z').replace('<path', f'<path transform="scale({s})"', 1)
def car():
    """A long red convertible with its roof down and nobody in it, facing left; wheels at y 0, about 330 wide."""
    w = lambda x: C(x, -24, 27, INK) + C(x, -24, 17, WHITE) + C(x, -24, 11, HOT) + C(x, -24, 5, WHITE)
    b = B('#8a1510', 'M40 -78L66 -108C90 -110 104 -104 108 -84V-66H20Z') + B(WHITE, 'M-46 -78L-22 -122L-12 -122L-26 -76Z') + B(WHITE, 'M64 -76V-104Q84 -112 98 -98L100 -76Z') + L('M6 -80L-6 -98M-14 -94L4 -106', INK, 6)
    b += B(HOT, 'M-168 -30C-172 -58 -166 -72 -150 -76L-46 -82L-24 -74H60L96 -84C130 -88 154 -92 172 -100L176 -92L160 -72C168 -60 170 -46 168 -28L150 -22H-150Z') + P('#ffffff', 'M-150 -70L-46 -76L-26 -68H60L140 -80L128 -72L62 -62H-28L-46 -69L-156 -62Z').replace('/>', ' opacity=".5"/>') + L('M-164 -46H164', WHITE, 5) + L('M-26 -72V-28M56 -72V-28', INK, 2.5)
    return b + C(-157, -60, 9, SUN, f'stroke="{INK}" stroke-width="3.5"') + B(WHITE, 'M-178 -40H-140V-28H-176ZM136 -38H178V-26H138Z') + B(HOT, 'M158 -66L170 -78L172 -62Z') + w(-102) + w(104)
def cactus(h=120):
    b = limb([(0, 4, h * .1), (0, -h * .5, h * .11), (0, -h, h * .07)]) + limb([(0, -h * .4, 6), (-h * .3, -h * .42, h * .065), (-h * .33, -h * .74, h * .05)]) + limb([(0, -h * .28, 6), (h * .26, -h * .3, h * .06), (h * .3, -h * .56, h * .045)]); return P(INK, b)
def road():
    """The red car on a road that will not lie still, bats over it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#fy)') + C(330, 92, 58, WHITE) + ''.join(put(L(f'M0 0L{f(1300*math.cos(a))} {f(1300*math.sin(a))}', SUN, 20, 'opacity=".28"'), 330, 92) for a in [i * math.pi / 11 for i in range(22)]) + P(PLUM, 'M-900 236L-760 170L-660 176L-600 222L-420 214L-340 150L-240 156L-200 226H60L120 178L200 184L236 228H520L600 160L700 166L740 224H980L1060 156L1180 164L1240 228H1500L1580 180L1700 186L1800 230V260H-900Z')
    b += P(SAND, 'M-900 342V226H1800V342Z') + L(''.join(f'M{x} {236+(x*7)%14}h{30+(x*3)%40}' for x in range(-890, 1780, 84)), SKIN, 3) + ''.join(put(cactus(h), x, y) for x, y, h in ((168, 262, 110), (690, 254, 80), (-120, 262, 120), (-460, 252, 80), (900, 262, 116), (1200, 254, 84), (1500, 264, 110), (-760, 264, 104)))
    b += P(INK, 'M-900 262' + ''.join(f'Q{x+75} {262+(22 if i%2 else -16)} {x+150} 262' for i, x in enumerate(range(-900, 1800, 150))) + 'V342H-900Z') + P(SUN, ''.join(f'M{x} {304+(8 if (x//90)%2 else -4)}l46 {-6 if (x//90)%2 else 6}v9l-46 {6 if (x//90)%2 else -6}Z' for x in range(-900, 1800, 90)))
    b += ''.join(put(bat(s), x, y) for x, y, s in ((470, 60, .9), (560, 120, .6), (250, 38, .55), (630, 50, .5), (396, 150, .45), (100, 90, .7), (780, 90, .8), (-80, 60, .7), (-300, 100, .9), (-560, 60, .6), (960, 50, .6), (1180, 90, .9), (1440, 50, .7), (1640, 110, .8)))
    return b + put(L('M190 -20h70M186 -44h110M194 -66h60', WHITE, 6), 450, 312) + put(car(), 450, 316, .98) + put(splat(20, 3), 676, 214) + put(splat(15, 8), 288, 210)
def sign(k, w=1):
    """A sign on a pole, lit and melting; its foot at y 0."""
    dr = lambda x0, x1, y, c, q: B(c, f'M{x0} {y}' + ''.join(f'v{q.randint(10, 60)}a{f((x1-x0)/14)} {f((x1-x0)/14)} 0 0 0 {f((x1-x0)/7)} 0V{y}' for _ in range(7)) + 'Z', 4); q = random.Random(k)
    bulbs = lambda pts: ''.join(C(x, y, 5, WHITE, f'stroke="{SUN}" stroke-width="2"') for x, y in pts); a, c = ((HOT, SUN), (TEAL, PINK), (PINK, MINT), (FIRE, TEAL))[k % 4]
    if k % 4 == 0: b = B(INK, 'M-8 0V-170H8V0Z') + dr(-66, 66, -150, a, q) + B(a, 'M-66 -148C-80 -210 -40 -262 0 -262S80 -210 66 -148Q0 -132 -66 -148Z') + put(star(40, 12, c, WHITE, 0), 0, -200) + bulbs([(66 * math.cos(math.radians(t)) , -196 + 58 * math.sin(math.radians(t))) for t in range(180, 361, 20)])
    elif k % 4 == 1: b = B(INK, 'M-8 0V-130H8V0Z') + dr(-54, 54, -124, a, q) + B(a, 'M-54 -122V-270Q-40 -290 0 -284T54 -270V-122Q0 -108 -54 -122Z') + B(c, 'M0 -262C34 -240 34 -200 0 -140C-34 -200 -34 -240 0 -262Z') + bulbs([(x, y) for x in (-44, 44) for y in range(-262, -126, 22)])
    elif k % 4 == 2: b = B(INK, 'M-46 0V-120H-32V0ZM32 0V-120H46V0Z') + dr(-92, 92, -110, a, q) + B(a, 'M-92 -108V-196L-116 -196L0 -272L116 -196H92V-108Q0 -92 -92 -108Z') + L('M-62 -150C-40 -190 -20 -110 0 -150S40 -190 62 -150', c, 11) + bulbs([(-92 + i * 23, -196 - (4 - abs(4 - i)) * 15) for i in range(9)])
    else: b = B(INK, 'M-8 0V-100H8V0Z') + dr(-60, 60, -112, a, q) + C(0, -176, 78, a, f'stroke="{INK}" stroke-width="4"') + put(swirl(58, 3, c, 9), 0, -176) + bulbs([(68 * math.cos(i * math.pi / 8), -176 + 68 * math.sin(i * math.pi / 8)) for i in range(16)])
    return b
def neon():
    """A street of signs at night, melting; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#nt)') + ''.join(C((i * 197) % 2700 - 900, (i * 61) % 120, 1.8, WHITE) for i in range(70)) + ''.join(P('#2c0f3c', f'M{x} 342V{y}h{w}v{342-y}Z') + P(SUN, ''.join(f'M{x+10+a*22} {y+14+c*26}h9v12h-9Z' for a in range((w - 12) // 22) for c in range(6) if (a * 5 + c * 3 + x) % 4)) for x, y, w in [(-900 + i * 122, 120 + (i * 53) % 90, 108) for i in range(23)])
    p = lambda h: P(INK, limb([(0, 0, 9), (8, -h * .5, 7), (2, -h, 5)])) + P('#0f5a4a', ''.join(limb([(2, -h, 5), (s * h * u, -h - h * v, 6), (s * h * (u + .16), -h + h * (.24 - v * .3), 1)]) for s in (1, -1) for u, v in ((.2, .2), (.3, .08), (.24, -.04))))
    b += ''.join(put(p(200), x, 322) for x in (356, 566, 20, -330, 930, 1290, 1650, -700)) + ''.join(put(sign(i), x, 322, s) for i, x, s in ((3, 262, .92), (0, 450, 1.1), (1, 640, .98), (2, 800, .9), (3, 1010, 1), (0, 1180, .9), (1, 1380, 1.05), (2, 1560, .9), (3, 1740, 1), (2, 100, .9), (1, -80, 1), (0, -240, .95), (3, -430, 1), (2, -610, .9), (1, -810, 1)))
    return b + R(-900, 318, 2700, 24, INK) + P(PINK, ''.join(f'M{x} 326q{40+x%20} -8 {80+x%30} 0q-40 10 {-80-x%30} 0Z' for x in range(-880, 1800, 170))) + P(TEAL, ''.join(f'M{x} 334q30 -6 60 0q-30 8 -60 0Z' for x in range(-800, 1800, 170)))
def carpet():
    """A casino carpet that turns as you look at it; 340 high, repeats every 180."""
    b = R(-900, 0, 2700, 342, HOT)
    for j in range(-1, 3):
        for i in range(-1, 16):
            x = -900 + i * 180 + (j % 2) * 90; y = 20 + j * 110; k = 1 if (i + j) % 2 else -1; c = ((PLUM, SUN), (TEAL, WHITE), (INK, FIRE))[(i + 2 * j) % 3]
            b += P(c[0], 'M' + 'L'.join(f'{f(x+(66 if t%2 else 82)*math.cos(t*math.pi/12))} {f(y+(66 if t%2 else 82)*math.sin(t*math.pi/12))}' for t in range(24)) + 'Z') + put(swirl(56, 3, c[1], 9, k), x, y) + put(L('M0 -14C20 -34 44 -10 26 10M0 14C-20 34 -44 10 -26 -10', SUN, 7), x + 90, y + 2) + C(x + 90, y + 2, 8, WHITE)
    return b
def dice():
    """Cards, dice and chips sliding away; 190 high."""
    b = R(-900, 0, 2700, 192, '#0d6b4c') + L(''.join(f'M-900 {y}' + ''.join(f'q56 {16 if i%2 else -16} 112 0' for i in range(25)) for y in (34, 158)), SUN, 5); q = random.Random(5)
    suit = (lambda s: P(HOT, f'M0 {-14*s}L{11*s} 0L0 {14*s}L{-11*s} 0Z'), lambda s: P(INK, f'M0 {-15*s}C{4*s} {-6*s} {15*s} {-2*s} {13*s} {6*s}C{11*s} {12*s} {4*s} {10*s} {2*s} {6*s}L{5*s} {15*s}H{-5*s}L{-2*s} {6*s}C{-4*s} {10*s} {-11*s} {12*s} {-13*s} {6*s}C{-15*s} {-2*s} {-4*s} {-6*s} 0 {-15*s}Z'), lambda s: P(HOT, f'M0 {14*s}C{-22*s} {-4*s} {-12*s} {-20*s} 0 {-7*s}C{12*s} {-20*s} {22*s} {-4*s} 0 {14*s}Z'))
    for i, x in enumerate(range(-880, 1800, 108)):
        a = q.randint(-40, 40); y = 96 + q.randint(-22, 22); k = i % 4
        if k in (0, 2): g = B(WHITE, 'M-36 -50Q0 -58 36 -50Q44 0 36 50Q0 42 -36 50Q-44 0 -36 -50Z') + suit[i % 3](1.6) + put(suit[i % 3](.6), -24, -36) + put(suit[i % 3](.6), 24, 34)
        elif k == 1: g = B(HOT, 'M-30 -22L4 -36L34 -18L30 20L-4 36L-34 16Z') + L('M-30 -22L0 -6L34 -18M0 -6L-4 36', INK, 4) + ''.join(C(u, v, 4.5, WHITE) for u, v in ((-24, -6), (-11, 22), (-17, 8), (10, 6), (22, 14), (2, -22)))
        else: g = C(0, 0, 36, (PINK, SUN, TEAL)[i % 3], f'stroke="{INK}" stroke-width="4"') + ''.join(P(WHITE, f'M{f(35*math.cos(t-.2))} {f(35*math.sin(t-.2))}L{f(35*math.cos(t+.2))} {f(35*math.sin(t+.2))}L{f(24*math.cos(t+.2))} {f(24*math.sin(t+.2))}L{f(24*math.cos(t-.2))} {f(24*math.sin(t-.2))}Z') for t in [z * math.pi / 3 for z in range(6)]) + C(0, 0, 20, WHITE, f'stroke="{INK}" stroke-width="3"') + put(star(14, 10, INK, INK, 0), 0, 0)
        b += f'<g transform="translate({x} {y}) rotate({a})">{g}</g>'
    return b
def lizards():
    """Lizards over hot sand; 190 high."""
    b = R(-900, 0, 2700, 192, SAND) + L(''.join(f'M{x} {20+(x*13)%160}q20 -10 42 0' for x in range(-890, 1780, 46)), SKIN, 3); q = random.Random(8)
    z = lambda c, d: P(INK, limb([(-84, 0, 7), (-56, -2, 17), (-30, 0, 13), (0, 4, 19), (40, 0, 15), (70, -14, 9), (110, -6, 5), (140, 16, 1)])) + P(INK, ''.join(limb([(x, 0, 7), (x + u, s * 26, 6), (x + u + w, s * 40, 4)]) for x, u, w in ((-20, -14, -16), (34, 16, 14)) for s in (1, -1))) + L(''.join(f'M{x+u+w} {s*40}l{e} {s*9}' for x, u, w in ((-20, -14, -16), (34, 16, 14)) for s in (1, -1) for e in (-9, 0, 9)), INK, 3.5) + P(c, limb([(-80, 0, 4), (-56, -2, 13), (-30, 0, 9), (0, 4, 15), (40, 0, 11), (70, -14, 5), (110, -6, 2.500), (132, 12, .5)])) + ''.join(P(d, f'M{x} {y-9}l8 9l-8 9l-8 -9Z') for x, y in ((-24, 0), (-4, 3), (16, 2), (36, 0))) + ''.join(C(-60, y, 4.5, WHITE) + C(-61, y, 2, INK) for y in (-13, 9))
    return b + ''.join(f'<g transform="translate({x} {96+(38 if i%2 else -30)}) rotate({q.randint(-30,30)+(180 if i%3==1 else 0)}) scale(.95)">{z(*((TEAL, SUN), (PINK, WHITE), (FIRE, INK), (MINT, PLUM))[i%4])}</g>' for i, x in enumerate(range(-830, 1800, 176)))
def end():
    """The road running straight into the sun, a cow's skull beside it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#fy)') + ''.join(P(SUN, f'M450 196L{f(450+1500*math.cos(a))} {f(196+1500*math.sin(a))}L{f(450+1500*math.cos(a+.11))} {f(196+1500*math.sin(a+.11))}Z').replace('/>', ' opacity=".5"/>') for a in [-math.pi + i * .224 for i in range(15)]) + C(450, 196, 96, WHITE) + P(PLUM, 'M-900 206L-700 160L-560 200L-300 170L-120 204L90 150L220 204H680L800 156L960 204L1200 166L1400 204L1620 160L1800 204V230H-900Z') + R(-900, 204, 2700, 138, SAND)
    b += P(INK, 'M444 204H456C470 236 520 250 500 280C486 306 560 320 640 342H250C330 320 420 306 416 280C412 250 432 236 444 204Z') + P(SUN, 'M449 212h3l3 14h-6ZM452 236l5 0l6 14h-9ZM458 262h9l-2 16h-11ZM450 290h14l6 20h-24ZM446 320h26l8 22h-40Z') + ''.join(put(cactus(h), x, y) for x, y, h in ((250, 262, 120), (690, 270, 130), (340, 226, 44), (590, 224, 40), (60, 300, 150), (-200, 260, 110), (-520, 300, 150), (900, 300, 150), (1200, 250, 100), (1500, 300, 150), (-780, 250, 90)))
    k = B(WHITE, 'M-20 -58C-60 -56 -86 -70 -88 -98C-70 -80 -46 -84 -22 -80Q0 -90 22 -80C46 -84 70 -80 88 -98C86 -70 60 -56 20 -58L26 -30L10 6H-10L-26 -30Z') + P(INK, 'M-20 -46q12 -8 12 6q-8 10 -14 2ZM20 -46q-12 -8 -12 6q8 10 14 2ZM-5 -8l3 -12l1 12ZM5 -8l-3 -12l-1 12Z')
    return b + ''.join(put(k, x, 322, .8) for x in (596, -80, 1060, -640, 1400)) + ''.join(put(bat(s), x, y) for x, y, s in ((330, 60, .7), (560, 44, .9), (620, 110, .5), (270, 110, .5), (90, 60, .8), (860, 80, .7), (-200, 70, .8), (1180, 60, .8), (1500, 90, .7), (-560, 80, .8)))
