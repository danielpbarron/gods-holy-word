"""The drawings of the tract design "The Red Sea" (tools/tracts.py, and its QR code in tools/tract_codes.py), in layers of clear blue water: the strong east wind
dividing the sea all night (Exodus 14:21), the waters a wall on the right and on the left (14:22), Pharaoh's chariots losing their wheels in the midst of it
(14:23-25), and the sea returning at day break over the whole army (14:27-28). Our own drawings; nobody's face is seen."""
from tract_kit import *
NIGHT, DEEP, SEA, TEAL, AQUA, PALE, FOAM, SAND, DUNE, GOLD, FIRE, RED = '#06172b', '#0a2f4d', '#0d4f6e', '#12788a', '#35aeb4', '#9fe3dc', '#f1fffb', '#e7c68c', '#b98a4e', '#ffd27a', '#ff9a3c', '#c8402b'
ROBES = ('#f4e7cd', '#c8573a', '#e0b45c', '#5f8f8a', '#d9c3a0', '#8f4a3c', '#eedfc4', '#6d7fa3')
mix = lambda a, b, t: '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1, 3, 5))
def shade(t):
    """Color of the water at height t, from the bottom of the wall (0) to its crest (1)."""
    q = (DEEP, SEA, TEAL, AQUA, PALE); i = min(3, int(t * 4)); return mix(q[i], q[i+1], t * 4 - i)
def wall(k, x, y, a0, a1, far=2300, n=13, seed=1):
    """One wall of water going off to the point x, y; k: -1 on the left, 1 on the right; a0, a1: slopes of its foot and of its crest."""
    r = random.Random(seed); b = ''; at = lambda s, m, q=0: (x + k * s, y + m * s + q)
    edge = lambda m, p, w: [at(s, m, math.sin(math.log(s + 9) * 9 + p) * s * w) for s in [2 * 1.17 ** i for i in range(46) if 2 * 1.17 ** i < far]]
    E = [edge(a0 + (a1 - a0) * i / n, r.uniform(0, 6), 0 if i == 0 else .018) for i in range(n + 1)]
    for i in range(n): b += P(shade((i + .5) / n), poly(E[i] + E[i+1][::-1]))
    for i in range(n * 3):
        t = r.uniform(.05, .97); m = a0 + (a1 - a0) * t; s = r.uniform(20, 900); e = s * r.uniform(1.2, 1.7); p = r.uniform(0, 6)
        q = [at(s + (e - s) * j / 8, m, math.sin(j + p) * s * .012) for j in range(9)]; b += L('M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in q), PALE if t > .4 else AQUA, s * .012 + .6, f'opacity="{r.uniform(.25,.6):.2f}"')
    s = 6
    while s < far * .7:       # the crest, breaking into foam
        w = s * .1; u, v = at(s, a1); b += C(u, v + w * .3, w * .95, PALE) + C(u + k * w * .3, v - w * .2, w * .8, FOAM) + C(u - k * w * .5, v - w * .9, w * .26, FOAM) + C(u + k * w * .2, v - w * 1.5, w * .15, FOAM); s *= 1.13
    return b
def path(x, y, hw, low=700):
    """The dry ground in the midst of the sea."""
    r = random.Random(4); b = P('url(#rsp)', f'M{x-14} {y}H{x+14}L{x+hw} {low}H{x-hw}Z')
    for i in range(46): t = r.random() ** 1.6; yy = y + 8 + (low - y) * t; w = (yy - y) * hw / (low - y); u = x + r.uniform(-.9, .9) * w; q = 5 + 34 * t; b += L(f'M{f(u-q)} {f(yy)}q{f(q)} {f(-q*.22)} {f(q*2)} 0', DUNE, .8 + 2 * t, 'opacity=".55"')
    return b
def crossing(x, y, hw, rows, seed=3, low=700):
    """The sons of Israel going through, seen from behind."""
    r = random.Random(seed); b = ''
    for yy in rows:
        s = (yy - y) / (low - y) * 1.12; w = (yy - y) * hw / (low - y) * .78; u = x - w + r.uniform(0, 18) * s
        while u < x + w: c = r.choice(ROBES); b += put(person(c, cloth=r.choice(ROBES), sash=r.choice((RED, SEA, '#8a5a2c')), arms=(r.randint(8, 24), r.randint(8, 40)), staff='stood' if r.random() < .3 else None, fold=mix(c, '#3a2412', .45)), u, yy + r.uniform(-5, 5) * s, s * r.uniform(.8, 1.05)); u += 54 * s * r.uniform(.85, 1.5)
    return b
def cover(low=700):
    x, y = 450, 326; b = lin('rsp', ((0, '#fff0c8'), (.3, SAND), (1, '#a97a45')), 0, y, 0, low) + glow('rsd', x, y, 520, '#ffe2a0', .95) + stars(3, 110, -420, 250, x0=-300, x1=1200)
    b += wall(-1, x - 14, y, .84, -.86, seed=2) + wall(1, x + 14, y, .84, -.86, seed=5)
    r = random.Random(8)
    for k, s, m, q in ((-1, 210, .1, 1), (1, 230, -.2, .9), (-1, 330, -.36, 1), (1, 330, .2, 1), (1, 420, -.42, .8), (-1, 560, .1, 1), (1, 620, .1, 1), (-1, 760, -.4, 1), (1, 800, -.35, 1)): b += turn(fish(mix(DEEP, SEA, .3)), x + k * s, y + m * s, k * m * 40, s / 330 * q, -k)
    b += path(x, y, 340, low) + glow('rsw', x, 700, 330, FIRE, .5) + crossing(x, y, 340, (342, 352, 366, 388, 420, 466, 530, 618))
    return b
def swell(y, c, foam, amp, step, seed, x0=-900, x1=1800, low=360, k=1):
    """A row of breaking waves, hooked to the right (k=1) or the left."""
    r = random.Random(seed); d = ''; tips = []; x = x0 - step
    while x < x1 + step:
        s = step * r.uniform(.8, 1.25); h = amp * r.uniform(.7, 1.1); d += f'C{f(x+s*.3)} {f(y)} {f(x+s*.4)} {f(y-h)} {f(x+s*.68)} {f(y-h)}C{f(x+s*.86)} {f(y-h)} {f(x+s*.94)} {f(y-h*.66)} {f(x+s*.84)} {f(y-h*.46)}C{f(x+s*.82)} {f(y-h*.7)} {f(x+s*.66)} {f(y-h*.6)} {f(x+s*.7)} {f(y-h*.3)}C{f(x+s*.74)} {f(y-h*.1)} {f(x+s*.9)} {f(y)} {f(x+s)} {f(y)}'; tips.append((x + s, y, s, h)); x += s
    b = P(c, f'M{x0-step} {low}V{f(y)}' + d + f'V{low}Z')
    for x, yy, s, h in tips:
        b += L(f'M{f(x-s*.72)} {f(yy-h*.62)}C{f(x-s*.6)} {f(yy-h*.98)} {f(x-s*.4)} {f(yy-h*1.02)} {f(x-s*.3)} {f(yy-h)}C{f(x-s*.12)} {f(yy-h*.98)} {f(x-s*.05)} {f(yy-h*.66)} {f(x-s*.16)} {f(yy-h*.46)}', foam, h * .1) + ''.join(C(x - s * u, yy - h * v, h * q, foam) for u, v, q in ((.1, .5, .07), (.04, .72, .06), (.13, .98, .09), (.28, 1.08, .08), (.02, .94, .04), (.18, 1.18, .035), (.2, .34, .04)))
        b += L(f'M{f(x-s*1.02)} {f(yy-h*.02)}C{f(x-s*.74)} {f(yy-h*.1)} {f(x-s*.62)} {f(yy-h*.5)} {f(x-s*.46)} {f(yy-h*.72)}M{f(x-s*.86)} {f(yy+h*.12)}C{f(x-s*.62)} {f(yy+h*.02)} {f(x-s*.52)} {f(yy-h*.24)} {f(x-s*.42)} {f(yy-h*.5)}', foam, h * .025, 'opacity=".6"')
    return b if k > 0 else f'<g transform="translate({x0+x1} 0) scale(-1 1)">{b}</g>'
sky = lambda i, q, h=342: lin(i, q, 0, 0, 0, h) + R(-900, 0, 2700, h, f'url(#{i})')
def wind(y0, y1, n, seed, c=FOAM, o=.35): r = random.Random(seed); return ''.join(L(f'M{x} {f(y)}q{-s*.25:.0f} {f(-s*.05)} {-s*.5:.0f} 0t{-s*.5:.0f} 0' + (f'q-22 6 -16 -12q8 -12 16 0' if s > 260 else ''), c, r.uniform(1.4, 3.4), f'opacity="{o}"') for x, y, s in ((r.randint(-700, 1800), r.uniform(y0, y1), r.randint(120, 420)) for _ in range(n)))
def one():
    """Moses stretches out his hand over the sea, and the east wind drives it back all that night."""
    b = sky('rs1', ((0, NIGHT), (.6, '#10395a'), (1, SEA))) + stars(5, 90, 4, 150) + wind(16, 190, 34, 4)
    b += swell(214, DEEP, AQUA, 26, 120, 3) + clip('rsc', 'M-900 -20H560L520 342H-900Z', swell(262, SEA, PALE, 60, 190, 6, k=-1) + swell(312, TEAL, FOAM, 78, 230, 9, k=-1)) + lin('rsq', ((0, '#8c7a5c'), (.35, '#c9a56c'), (1, SAND)), 0, 200, 0, 342) + P('url(#rsq)', 'M540 204C526 244 520 290 492 342H770C716 300 622 250 566 204Z') + ''.join(L(f'M{x} {y}q{q} -5 {q*2} 0', DUNE, 2, 'opacity=".7"') for x, y, q in ((546, 226, 8), (548, 244, 14), (566, 262, 16), (532, 282, 18), (600, 290, 20), (530, 312, 24), (620, 318, 26), (670, 330, 20), (560, 332, 22))) + clip('rse', 'M574 -20H1800V342H738L566 204Z', swell(262, SEA, PALE, 60, 190, 12) + swell(318, TEAL, FOAM, 84, 230, 15))
    b += ''.join(C(540 - 44 * t * t - 6 + (i % 3) * 3, 204 + 138 * t, 3 + 9 * t, FOAM) + C(566 + 172 * t ** 1.25 + 4 - (i % 3) * 3, 204 + 138 * t, 3 + 9 * t, FOAM) for i, t in ((i, i / 22) for i in range(23)))
    b += P(NIGHT, 'M-900 342V300C-600 286 -300 300 -60 288C80 280 170 262 250 268C310 272 340 290 420 292C450 296 470 318 480 342Z') + ''.join(put(person(NIGHT, NIGHT, NIGHT, arms=(12, 12), staff='stood' if i % 3 == 0 else None, wood=NIGHT, hair=NIGHT), x, 292 + (i % 3) * 5, .62 + (i % 4) * .05) for i, x in enumerate(range(-880, 210, 38)))
    return b + put(person('#e9d3a6', cloth='#f4e7cd', sash=RED, arms=(20, 84), staff='held', fold='#a98a58', wood='#4a2f1a'), 356, 296, 2.05)
def two():
    """A wall of water beside them, and fish in it."""
    b = sky('rs2', ((0, AQUA), (.35, TEAL), (.8, DEEP), (1, NIGHT))) + ''.join(P(FOAM, f'M{x} 0h{w}l-70 290h{-w*1.6:.0f}Z').replace('<path', '<path opacity=".1"') for x, w in ((-780, 60), (-520, 90), (-260, 50), (-30, 80), (230, 60), (470, 100), (690, 50), (930, 90), (1180, 60), (1450, 90), (1700, 60)))
    r = random.Random(9); b += ''.join(turn(fish(c), x, y, r.uniform(-8, 8), s, g) for x, y, s, g, c in ((470, 92, 1.9, 1, '#0a3b56'), (330, 150, 1.1, 1, FIRE), (590, 160, 1.2, -1, GOLD), (150, 110, 1.6, 1, '#0a3b56'), (60, 180, 1, 1, GOLD), (780, 90, 1.5, -1, '#0a3b56'), (900, 170, 1.1, -1, FIRE), (-160, 90, 1.8, 1, '#0a3b56'), (-300, 170, 1, 1, FIRE), (1100, 100, 1.7, -1, '#0a3b56'), (1300, 170, 1.1, 1, GOLD), (1540, 100, 1.6, -1, '#0a3b56'), (-560, 120, 1.4, 1, GOLD), (-760, 170, 1.2, 1, '#0a3b56')))
    b += ''.join(C(r.uniform(-890, 1790), r.uniform(20, 230), r.uniform(2, 6), 'none', 1.6, PALE, 'opacity=".5"') for _ in range(110)) + ''.join(L(f'M{x} 262q{r.choice((-9,9))} -20 0 -38t0 -{r.randint(20,44)}', TEAL, 6, 'opacity=".8"') for x in range(-890, 1800, 37))
    b += P(SAND, 'M-900 342V262Q-600 250 -300 260T300 258T900 262T1500 256T1800 260V342Z') + ''.join(L(f'M{x} {y}q16 -5 32 0', DUNE, 2, 'opacity=".6"') for x, y in ((r.randint(-890, 1770), r.randint(276, 334)) for _ in range(120)))
    x = -880
    while x < 1800: c = r.choice(ROBES); s = r.uniform(.72, .92); b += put(person(c, cloth=r.choice(ROBES), sash=r.choice((RED, SEA)), arms=(r.randint(10, 24), r.randint(10, 40)), staff='stood' if r.random() < .35 else None, fold=mix(c, '#3a2412', .45)), x, 318 + r.uniform(-14, 12), s); x += r.randint(40, 74)
    return b
def team(c, m, w=True, seed=0):
    """A chariot of Pharaoh with its horse and two men."""
    man = lambda x, q, h: B(q, f'M{x-9} -34C{x-12} -60 {x-10} -76 {x} -78C{x+10} -76 {x+12} -60 {x+9} -34Z') + C(x, -88, 8.5, '#7a4a2c') + P(h, f'M{x-10} -90C{x-11} -106 {x+11} -106 {x+10} -90L{x+12} -76H{x+5}L{x+2} -90Z')
    return put(horse(c, m), 150, 0, 1) + man(-18, '#efe0c0', '#1f4f86') + man(6, '#efe0c0', '#c8402b') + L('M8 -62L46 -66', '#7a4a2c', 6) + L('M46 -66C80 -78 130 -76 196 -92', '#3a2412', 2) + chariot('#c8402b', GOLD, '#3a2412', w)
def three():
    """Pharaoh's chariots in the midst of the sea, and their wheels coming off."""
    b = sky('rs3', ((0, '#0c4560'), (.5, SEA), (1, DEEP))) + swell(120, SEA, AQUA, 74, 210, 21) + swell(176, TEAL, PALE, 104, 260, 25) + swell(236, SEA, AQUA, 60, 200, 28)
    b += P('#c99f63', 'M-900 342V246Q-500 232 -100 246T700 244T1500 246T1800 244V342Z') + ''.join(L(f'M{x} {y}q20 -6 40 0', '#8f683a', 2.4, 'opacity=".6"') for x, y in ((random.Random(i).randint(-890, 1770), random.Random(i + 99).randint(262, 336)) for i in range(110)))
    for x, y, s, c, m, w, a in ((-640, 300, .95, '#6b3a22', '#2a1712', True, 0), (-330, 316, 1, '#efe6d6', '#8f7a62', False, -6), (-30, 292, .9, '#3a2018', '#160c0a', True, 0), (328, 316, 1.12, '#e9dcc6', '#6d5642', False, -7), (800, 294, .92, '#6b3a22', '#2a1712', True, 0), (1090, 316, 1, '#3a2018', '#160c0a', False, -6), (1430, 300, .95, '#efe6d6', '#8f7a62', True, 0)): b += turn(team(c, m, w), x, y, a, s)
    return b + ''.join(turn(roller(GOLD, '#3a2412'), x, y, a, s) for x, y, a, s in ((262, 330, 20, 1.15), (-392, 334, -24, 1), (1010, 334, 30, 1), (596, 338, 74, .9)))
def four():
    """The waters return and cover the chariots, the horsemen, and the whole army of Pharaoh."""
    spear = L('M0 40V-90', '#7a5230', 5) + P(GOLD, 'M0 -118L9 -90H-9Z')
    b = sky('rs4', ((0, '#f2a65a'), (.3, '#c9705a'), (.62, SEA), (1, DEEP))) + swell(150, SEA, PALE, 84, 240, 31) + turn(roller(GOLD, '#3a2412', 34, 6), 540, 196, 24, 1) + turn(spear, 330, 170, -24, .9) + turn(spear, -210, 176, 18, .9) + turn(roller(GOLD, '#3a2412', 30, 6), -480, 190, -14, 1) + turn(spear, 860, 170, 26, .9) + turn(roller(GOLD, '#3a2412', 32, 6), 1130, 190, 10, 1)
    b += swell(226, TEAL, FOAM, 96, 270, 34, k=-1) + turn(B('#8f2f22', 'M-24 -44C-24 -66 24 -66 24 -44V34H-24Z', 4, GOLD) + L('M-24 -6H24', GOLD, 4), 418, 236, 62, .82) + turn(spear, 610, 236, 40, .84) + turn(B('#8f2f22', 'M-24 -44C-24 -66 24 -66 24 -44V34H-24Z', 4, GOLD), 40, 240, -50, .8) + turn(spear, 1010, 240, -34, .84)
    return b + swell(300, SEA, FOAM, 88, 250, 38) + swell(350, DEEP, AQUA, 50, 190, 41, k=-1)
def crests(): return sky('rs5', ((0, NIGHT), (1, SEA)), 182) + stars(7, 60, 4, 60) + swell(96, SEA, PALE, 50, 170, 51) + swell(140, TEAL, FOAM, 62, 200, 54, k=-1) + swell(184, DEEP, AQUA, 40, 150, 57)
def between():
    """The pillar of cloud between the two camps: darkness to the one, and light to the other (14:19-20)."""
    b = R(-900, 0, 2700, 182, NIGHT) + lin('rs6', ((0, (FIRE, 0)), (.3, (FIRE, .5)), (1, ('#7a3a1c', .25))), 440, 0, 1800, 0) + R(440, 0, 1360, 182, 'url(#rs6)') + glow('rs7', 470, 90, 330, GOLD, .9)
    b += P('#0b0f18', 'M-900 182V150Q-300 140 460 150V182Z') + P('#a9763f', 'M440 182V150Q1100 140 1800 150V182Z')
    tent = lambda c, d: P(c, 'M-44 0L0 -52L44 0Z') + P(d, 'M-10 0L0 -52L12 0Z')
    b += ''.join(put(tent('#1a2233', '#0a0e18'), x, 156, 1) for x in range(-860, 350, 110)) + ''.join(put(tent('#f0cf94', '#8a4a24'), x, 156, 1) for x in range(590, 1800, 110))
    r = random.Random(3); b += ''.join(C(450 - r.uniform(0, 74), y + r.uniform(-8, 8), r.uniform(26, 44), c) for y in range(-10, 176, 18) for c in ('#141b29', '#232c3d')) + ''.join(put(tongue(r.uniform(60, 110), c, .8, r.random()), 470 + r.uniform(-20, 30), y, 1) for y in range(60, 184, 20) for c in (FIRE, GOLD))
    return b
def morning():
    """Day break over the sea, and Israel on the shore."""
    b = sky('rs8', ((0, '#f7c77a'), (.45, '#fbe3b0'), (.5, '#7cc8c4'), (1, TEAL))) + rays(450, 168, 1500, 44, '#fff3cf', .5, math.pi, math.tau) + C(450, 168, 62, '#fffbe8')
    b += R(-900, 168, 2700, 90, '#7cc8c4') + ''.join(L(f'M{450-w} {y}H{450+w}', '#fff8dc', 4, 'opacity=".85"') for y, w in ((178, 90), (190, 60), (202, 110), (216, 50), (230, 84))) + ''.join(L(f'M{x} {y}q18 -6 36 0t36 0', FOAM, 2.4, 'opacity=".6"') for x, y in ((random.Random(i).randint(-890, 1720), random.Random(i + 50).randint(180, 250)) for i in range(70)))
    b += P(SAND, 'M-900 342V262Q-500 246 -60 258T760 256T1800 252V342Z') + L('M-900 262Q-500 246 -60 258T760 256T1800 252', FOAM, 7)
    r = random.Random(6); x = -880
    while x < 1800:
        if not 380 < x < 520: c = r.choice(ROBES); b += put(person(c, cloth=r.choice(ROBES), sash=RED, arms=r.choice(((14, 14), (150, 150), (20, 140), (130, 30))), staff='stood' if r.random() < .2 else None, fold=mix(c, '#3a2412', .45)), x, 326 + r.uniform(-10, 8), r.uniform(.84, 1))
        x += r.randint(42, 80)
    return b
