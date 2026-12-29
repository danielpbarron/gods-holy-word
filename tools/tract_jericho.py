"""The drawings of the tract design "The walls of Jericho" (tools/tracts.py, and its QR code in tools/tract_codes.py), seen from above at a slant and built of bricks
drawn one by one: the city shut up, the seven priests with seven rams' horns before the ark (Joshua 6:4-9), the horns, the wall falling under itself (6:20), and the
house of Rachab with the scarlet cord (2:18; 6:22-25). The ark is under its blue cloth, as Numbers 4:5-6 says it was carried. Our own drawings."""
from tract_kit import *
C30 = math.cos(math.pi / 6)
SANDS = ('#f0cf96', '#e4b874', '#cf9a58'); RED, TEAL, BLUE, IVORY, INK, GOLD, SKIN = '#b5342a', '#2c7a78', '#2450a0', '#fbf0d9', '#3a1f2b', '#e2a93b', '#a9683f'
HUES = (('#f6cf94', '#d99a5c', '#a8683c'), ('#f0c283', '#cf8c50', '#9c5c34'), ('#f9d9a6', '#e0a869', '#b27445'))
class Iso:
    def __init__(s, cx, cy, u): s.cx, s.cy, s.u = cx, cy, u
    def p(s, x, y, z=0): return s.cx + (x - y) * C30 * s.u, s.cy + (x + y) * .5 * s.u - z * s.u
    def box(s, x, y, z, w, d, h, c):
        """A block; c: its top, its left side and its right side."""
        q = lambda *pts: poly([s.p(*t) for t in pts]); return P(c[1], q((x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h))) + P(c[2], q((x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h))) + P(c[0], q((x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)))
def kinds(u, i):
    """The six bricks everything is built of: three shades, lying two ways."""
    o = Iso(0, 0, u); g = .06; return '<defs>' + ''.join(f'<g id="{i}{k}{n}">{o.box(g, g, g, w - 2 * g, d - 2 * g, 1 - 2 * g, h)}</g>' for k, w, d in (('x', 2, 1), ('y', 1, 2)) for n, h in enumerate(HUES)) + '</defs>'
def lay(o, i, bricks):
    """Puts bricks (kind, x, y, z, shade), the far ones first."""
    b = ''
    for k, x, y, z, n in sorted(bricks, key=lambda q: (q[1] + q[2] + (1.5 if q[0] == 'x' else 1.5) + q[3] * .01, q[3])): X, Y = o.p(x, y, z); b += f'<use href="#{i}{k}{n}" x="{f(X)}" y="{f(Y)}"/>'
    return b
def wall_x(x, y, n, h, r, gone=lambda *a: False, teeth=True):
    """A wall n long running down to the right."""
    o = []
    for z in range(h + (1 if teeth else 0)):
        for a in range(0, n, 2):
            q = a + (z % 2)
            if z == h and (a // 2) % 2: continue
            if q < n and not gone(x + q, y, z): o.append(('x', x + q, y, z, r.randrange(3)))
    return o
def wall_y(x, y, n, h, r, gone=lambda *a: False, teeth=True): return [('y', x, y + (q[1] - x), q[3], q[4]) for q in wall_x(x, 0, n, h, r, lambda a, b, z: gone(x, y + a - x, z), teeth)]
def guy(c, kind='', dark=None):
    """One of the marchers, 46 high, on 0,0."""
    d = dark or {IVORY: '#d9c3a0', RED: '#8a2018', TEAL: '#1d5654', BLUE: '#173a78', GOLD: '#b07d1f'}[c]; b = '<ellipse cx="6" cy="1" rx="15" ry="5" fill="#3a1f2b" opacity=".25"/>'
    b += P(c, 'M-10 0L-7 -27Q0 -33 7 -27L10 0Q0 6 -10 0Z') + P(d, 'M1 3.500L1 -30Q5 -30 7 -27L10 0Q6 3 1 3.500Z') + C(0, -35, 6.6, SKIN) + P(IVORY if c != IVORY else RED, 'M-7.500 -33C-8.500 -44 8.500 -44 7.500 -33L6 -28C4 -36 -4 -36 -6 -28Z')
    if kind == 'horn': b += L('M4 -22L13 -30', SKIN, 4.4) + P(GOLD, 'M4 -34C14 -30 18 -42 27 -50L35 -44C28 -30 16 -24 4 -31Z') + P(IVORY, 'M27 -50C32 -54 38 -48 35 -44Z') + L('M13 -34L17 -30M19 -40L24 -35', '#8a5a14', 1.6)
    if kind == 'spear': b += L('M12 6V-58', INK, 2.6) + P('#cfd6da', 'M12 -70L16 -56H8Z') + C(-5, -15, 8.6, GOLD) + C(-5, -15, 5.4, RED) + C(-5, -15, 2, GOLD)
    return b
def ark(o, x, y):
    """The ark under its cloth of blue, on its poles."""
    pole = lambda a: o.box(x - 1.6, y + a, 1.05, 6.4, .14, .14, ('#e9b95a', '#b07d1f', '#8a5a14')); return pole(.05) + o.box(x, y, .9, 3.2, 1.7, 1.7, ('#3c70cc', '#2450a0', '#173a78')) + o.box(x, y + 1.7, .9, 3.2, .02, .3, (GOLD, GOLD, GOLD)) + o.box(x + 3.2, y, .9, .02, 1.7, .3, (GOLD, GOLD, '#b07d1f')) + pole(1.6)
def house(o, x, y, w, d, h, c, cord=False):
    b = o.box(x, y, 0, w, d, h, c) + o.box(x + .3, y + .3, h, w - .6, d - .6, .01, (c[1], c[1], c[1])); a, e = o.p(x + w * .3, y + d, 0), o.p(x + w * .3, y + d, 0); q = lambda *t: poly([o.p(*k) for k in t])
    b += P(INK, q((x + w * .55, y + d, 0), (x + w * .85, y + d, 0), (x + w * .85, y + d, h * .5), (x + w * .55, y + d, h * .5))) + P(INK, q((x + w * .16, y + d, h * .56), (x + w * .4, y + d, h * .56), (x + w * .4, y + d, h * .8), (x + w * .16, y + d, h * .8))) + P('#00000055' if False else INK, q((x + w, y + d * .7, h * .5), (x + w, y + d * .36, h * .5), (x + w, y + d * .36, h * .78), (x + w, y + d * .7, h * .78)))
    if cord: X, Y = o.p(x + w * .28, y + d, h * .56); u = o.u; b += L(f'M{f(X-u*.1)} {f(Y)}q{f(u*.35)} {f(u*.6)} 0 {f(u*1.1)}t{f(u*.1)} {f(u*1.1)}', '#e0182d', max(4, u * .26)) + L(f'M{f(X-u*.5)} {f(Y)}h{f(u)}', '#e0182d', max(4, u * .26))
    return b
def rings(x, y, r0, n, step, a0, a1, c=IVORY, w=4): return ''.join(L(f'M{f(x+q*math.cos(a0))} {f(y+q*math.sin(a0))}A{q} {q} 0 0 1 {f(x+q*math.cos(a1))} {f(y+q*math.sin(a1))}', c, w * (1 - i / n * .5), f'opacity="{1-i/n*.75:.2f}"') for i, q in enumerate(range(r0, r0 + n * step, step)))
def tumble(i, spots, r): return ''.join(f'<use href="#{i}{r.choice("xy")}{r.randrange(3)}" transform="translate({x:.0f} {y:.0f}) rotate({r.randint(0,359)})"/>' for x, y in spots)
def dust(spots, c='#f4d9ac', o=.8): return f'<g fill="{c}" opacity="{o}">' + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.0f}"/>' for x, y, q in spots) + '</g>'
def ground(y0, y1, seed, x0=-900, x1=1800, c='#e9c78e', n=170): r = random.Random(seed); return R(x0, y0, x1 - x0, y1 - y0, c) + ''.join(P(q, f'M{x:.0f} {y:.0f}l{a} {-a*.5:.1f}l{a} {a*.5:.1f}l{-a} {a*.5:.1f}z') for x, y, a, q in ((r.uniform(x0, x1), r.uniform(y0, y1), r.randint(3, 12), r.choice(('#dcb377', '#f3d8a8', '#cfa267'))) for _ in range(n)))
def palm(k=1): return put(L('M0 0Q6 -40 0 -78', '#8a5a34', 8) + ''.join(turn(P(c, 'M0 0Q18 -16 44 4Q18 -4 0 6Z'), 0, -78, a, 1) for a, c in ((-150, '#1d5654'), (-120, '#2c7a78'), (-70, '#2c7a78'), (-30, '#3f9a88'), (10, '#1d5654'), (40, '#2c7a78'), (170, '#3f9a88'), (140, '#2c7a78'))), 0, 0, k)
def cover(x0=-1300, x1=2300, y0=-900):
    b = lin('jrs', ((0, '#53396b'), (.45, '#b0597a'), (.78, '#ef9a6c'), (1, '#fbd79c')), 0, y0, 0, 210) + R(x0, y0, x1 - x0, 1200, 'url(#jrs)') + kinds(16, 'ja') + hills(196, '#a5607a', 50, 200, 5, x0, x1, 700) + hills(214, '#c98470', 30, 170, 8, x0, x1, 700) + ground(200, 700, 3, x0, x1, n=420)
    o = Iso(450, 156, 16); r = random.Random(4); N = 18; H = 8
    b += P('#d2a468', poly([o.p(-3, -3), o.p(N + 4, -3), o.p(N + 4, N + 4), o.p(-3, N + 4)])) + P('#b98a55', poly([o.p(0, 0), o.p(N + 1, 0), o.p(N + 1, N + 1), o.p(0, N + 1)]))
    b += lay(o, 'ja', wall_x(0, 0, N, H, r) + wall_y(0, 1, N, H, r)); PLA = (('#fbe9c8', '#e3bd88', '#b98a5c'), ('#f7d9ae', '#d6a26c', '#a8744a'), ('#fff3da', '#ead0a4', '#c39a6c'))
    for x, y, w, d, h in ((2, 2, 4, 4, 9), (8, 2, 5, 3, 8), (14, 2, 3, 4, 10), (2, 8, 3, 5, 9), (7, 7, 5, 5, 12), (13.5, 8, 3.5, 4, 9), (2, 14, 4, 3, 8), (8, 13.6, 4, 3.4, 9), (13.6, 13.8, 3.4, 3.2, 10)): b += house(o, x, y, w, d, h, r.choice(PLA))
    gone = lambda x, y, z: z > 2.2 + .5 * (abs(x - N) + abs(y - N)) * 1.05
    b += lay(o, 'ja', wall_x(1, N, N, H, r, gone) + wall_y(N, 0, N, H, r, gone))
    X, Y = o.p(N, N, 5); q = random.Random(9); b += dust([(X + q.gauss(0, 62), Y + 40 + q.gauss(0, 22), q.uniform(8, 26)) for _ in range(46)]) + tumble('ja', [(X + q.gauss(0, 78), Y - 10 + q.gauss(0, 44)) for _ in range(34)], q) + tumble('ja', [(X + q.gauss(0, 80), Y + 74 + abs(q.gauss(0, 14))) for _ in range(20)], q)
    M = N + 5; march = ''
    path = [(o.p(M, t)) for t in [M - 1.2 - i * 1.75 for i in range(40)]]; left = [(o.p(t, M)) for t in [M - 1.4 - i * 1.75 for i in range(40)]]
    for i in range(16, -1, -1): (x, y) = path[i]; march += put(guy((RED, TEAL, GOLD)[i % 3], 'spear'), x, y, 1.14)
    for i in range(17, -1, -1):
        (x, y) = left[i]
        if i < 7: march += put(guy(IVORY, 'horn'), x, y, 1.14)
        elif i == 9: march += ark(o, M - 1.4 - i * 1.75 - 1.8, M - .9)
        if i in (8, 10): march += put(guy(IVORY), x, y + 4, 1.14)
        elif i > 11: march += put(guy((TEAL, RED, GOLD)[i % 3], 'spear'), x, y, 1.14)
    b += march + ''.join(rings(*left[i], 40, 3, 13, -1.2, -.35, IVORY, 3.4) for i in (0, 2, 4, 6))
    return b + ''.join(put(palm(), x, y, k) for x, y, k in ((-60, 380, 1.3), (-130, 470, 1.6), (980, 370, 1.3), (1060, 480, 1.6), (-330, 420, 1.4), (1290, 440, 1.5), (-560, 520, 1.7), (1500, 540, 1.7), (-820, 430, 1.4), (1750, 430, 1.4)))
def zig(o, i, r, n0=-14, n1=15, n=8, h=8, gone=lambda *a: False):
    """The city wall running across the page, folded like a screen."""
    b = ''
    for k in sorted(range(n0, n1), key=lambda k: 0): b += lay(o, i, wall_x(k * n, -k * n, n, h, r, gone) + wall_y(k * n + n - 1, -k * n - n + 1, n, h, r, gone))
    return b
SK = lambda i, a='#f3b27c', c='#fbdca4', h=342: lin(i, ((0, a), (1, c)), 0, 0, 0, h) + R(-900, 0, 2700, h, f'url(#{i})')
def one():
    """Seven priests carrying seven rams' horns before the ark."""
    r = random.Random(12); b = SK('jr1') + kinds(16, 'jb') + ground(170, 342, 13); b += zig(Iso(450 - 8 * 16 * C30, 142, 16), 'jb', r, -7, 7)
    o = Iso(314, 266, 15); b += ark(o, 0, 0) + ''.join(put(guy(IVORY), x, y, 1.3) for x, y in ((286, 288), (362, 316)))
    b += ''.join(put(guy(IVORY, 'horn'), 410 + i * 40, 318 - (i % 2) * 14, 1.4) for i in range(7)) + ''.join(put(guy((RED, TEAL, GOLD)[i % 3], 'spear'), x, 320 - (i % 2) * 16, 1.4) for i, x in enumerate(range(716, 1800, 52))) + ''.join(put(guy((TEAL, GOLD, RED)[i % 3], 'spear'), x, 320 - (i % 2) * 16, 1.4) for i, x in enumerate(range(190, -900, -52)))
    return b
def ram():
    """A ram's horn, its mouth to the right, 200 long."""
    return P('#8a5a2c', 'M-104 40C-70 74 6 66 52 4C68 -18 84 -40 108 -50L86 -96C48 -84 22 -54 2 -26C-26 10 -66 30 -100 30Z') + P('#d9a352', 'M-104 36C-70 64 0 56 44 -2C60 -24 76 -46 102 -58L86 -96C48 -84 22 -54 2 -26C-26 10 -66 30 -100 30Z') + ''.join(L(f'M{x} {y}Q{x+12} {y+h*.4:.0f} {x+g} {y+h}', '#8a5a2c', 3.4) for x, y, h, g in ((-74, 26, 28, 6), (-50, 18, 36, 10), (-26, 2, 44, 16), (-4, -18, 48, 24), (18, -44, 46, 32), (40, -66, 40, 36))) + '<ellipse cx="96" cy="-74" rx="13" ry="25" transform="rotate(-24 96 -74)" fill="#3a1f2b" stroke="#f6d79a" stroke-width="6"/>'
def two():
    """The horns, and the great shout of all the people."""
    r = random.Random(22); b = R(-900, 0, 2700, 342, '#7c3f63') + ''.join(rings(x, 150, 60, 26, 30, -.95, .8, ('#f2a56c', '#fbd79c')[i % 2], 9) for i, x in enumerate((360,))) + ''.join(P(c, f'M-900 {y}H1800V342H-900Z') for y, c in ((292, '#5a2c50'),))
    b += ''.join(put(ram(), x, 212, 1) for x in (330, 130, -70, -270, -470, -670, -870)) + kinds(16, 'jc')
    o = Iso(700, 118, 16); gone = lambda x, y, z: z > 1 + (x - y - 1) * .55; w = ''
    for k in range(0, 5): w += lay(o, 'jc', wall_x(k * 8, -k * 8, 8, 8, r, gone) + wall_y(k * 8 + 7, -k * 8 - 7, 8, 8, r, gone))
    q = random.Random(5); return b + w + dust([(660 + q.gauss(0, 60), 236 + q.gauss(0, 30), q.uniform(7, 22)) for _ in range(40)]) + tumble('jc', [(620 + q.gauss(0, 66), 170 + q.gauss(0, 62)) for _ in range(26)], q)
def band():
    r = random.Random(32); o = Iso(450, 114, 21); return SK('jr3', h=182) + kinds(21, 'jd') + zig(o, 'jd', r, -8, 8, 6, 5) + ''
def three():
    """And the wall fell under itself."""
    r = random.Random(42); b = SK('jr4', '#d98a72', '#fbd79c') + kinds(16, 'je') + ground(200, 342, 43); o = Iso(450 - 8 * 16 * C30, 128, 16); N = lambda x, y, z: z > max(.4, abs((x - y) - 8) * .16 - 1.4 + 1.6 * math.sin((x - y) * .9 + 1))
    b += zig(o, 'je', r, -8, 8, gone=N); q = random.Random(45)
    b += dust([(q.uniform(-900, 1800), 236 + q.gauss(0, 26), q.uniform(10, 34)) for _ in range(150)], o=.6) + tumble('je', [(450 + q.gauss(0, 330), 150 + q.gauss(0, 64)) for _ in range(90)], q) + tumble('je', [(q.uniform(-900, 1800), 300 + q.gauss(0, 14)) for _ in range(120)], q)
    return b
def rubble():
    q = random.Random(52); return R(-900, 0, 2700, 182, '#a8683c') + kinds(21, 'jf') + ''.join(tumble('jf', [(x + q.uniform(-14, 14), y + q.uniform(-10, 10)) for x in range(-900, 1830, 44)], q) for y in range(4, 200, 30))
def four():
    """The house of Rachab still standing, the scarlet cord in its window; and the people went up, each man straight ahead."""
    q = random.Random(62); b = SK('jr6', '#8a4a68', '#f7b27a') + kinds(15, 'jg') + ''.join(dust([(x + q.gauss(0, 40), 70 + q.gauss(0, 40), q.uniform(20, 50)) for _ in range(9)], '#5a3550', .4) for x in range(-860, 1800, 190)) + ground(196, 342, 63) + tumble('jg', [(q.uniform(-900, 1800), 214 + q.gauss(0, 12)) for _ in range(120)], q)
    b += house(Iso(450, 208, 17), -3.4, -3.4, 7, 6, 7.6, ('#fff3da', '#ead0a4', '#c39a6c'), True) + tumble('jg', [(x, 268 + q.gauss(0, 16)) for x in list(range(270, 390, 17)) + list(range(530, 650, 17))], q)
    return b + ''.join(put(guy((RED, TEAL, GOLD)[i % 3], 'spear'), x, y, 1.4) for i, (x, y) in enumerate([(230 - i * 58, 318 - (i % 2) * 22) for i in range(19)] + [(686 + i * 58, 318 - (i % 2) * 22) for i in range(19)]))
