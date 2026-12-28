"""The great creatures of the tract design "Dinosaurs" (tools/tracts.py, and its QR code in tools/tract_codes.py): our own drawings,
as SVG. Behemoth (Job 40) stands by the river with a man beside him, and leviathan (Job 41) breathes fire in the sea. Nothing here
may suggest an age before man. Every creature faces right with its feet at 0,0; put() places it and can turn it around."""
import itertools, math, random
ids = itertools.count(1)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')


def along(pts, n=6):
    """Points on a smooth line through pts (x, y, radius), with the direction there."""
    p = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(p) - 2):
        for k in range(n + (i == len(p) - 3)):
            t = k / n
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*p[i - 1:i + 3])))
    q = []
    for i, (x, y, r) in enumerate(out):
        a, b = out[max(0, i - 1)], out[min(len(out) - 1, i + 1)]; q.append((x, y, max(r, .3), math.atan2(b[1] - a[1], b[0] - a[0])))
    return q
def smooth(q):
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); m = mid(q[-1], q[0]); d = f'M{f(m[0])} {f(m[1])}'
    for i in range(len(q)): e = mid(q[i], q[(i + 1) % len(q)]); d += f'Q{f(q[i][0])} {f(q[i][1])} {f(e[0])} {f(e[1])}'
    return d + 'Z'
def limb(pts, n=4):
    """A body part: a smooth line with its thickness at each point."""
    s = along(pts, n); up = [(x + r * math.sin(a), y - r * math.cos(a)) for x, y, r, a in s]; dn = [(x - r * math.sin(a), y + r * math.cos(a)) for x, y, r, a in s]
    cap = lambda e, sgn: [(e[0] + e[2] * math.cos(e[3] + w), e[1] + e[2] * math.sin(e[3] + w)) for w in ((-.8, 0, .8) if sgn > 0 else (math.pi - .8, math.pi, math.pi + .8))]
    return smooth(up + cap(s[-1], 1) + dn[::-1] + cap(s[0], -1))
def ridge(pts, a, b, n, h, lean=.35, wide=.62):
    """Plates or spikes along the back, from a to b of its length."""
    s = along(pts, 12); d = ''
    for i in range(n):
        t = a + (b - a) * i / (n - 1); x, y, r, w = s[round(t * (len(s) - 1))]; k = h * (.45 + .55 * math.sin(math.pi * (i + .6) / (n + .2))); ux, uy = math.cos(w), math.sin(w); nx, ny = uy, -ux
        bx, by = x + nx * r * .86, y + ny * r * .86; z = k * wide
        d += f'M{f(bx-ux*z)} {f(by-uy*z)}Q{f(bx+nx*k*.6-ux*z)} {f(by+ny*k*.6-uy*z)} {f(bx+nx*k-ux*k*lean)} {f(by+ny*k-uy*k*lean)}Q{f(bx+nx*k*.6+ux*z*.8)} {f(by+ny*k*.6+uy*z*.8)} {f(bx+ux*z)} {f(by+uy*z)}Z'
    return d
P = lambda c, *d: f'<path fill="{c}" d="{"".join(d)}"/>'
def hide(body, c, belly, mark, seed, spots=16, kind='spot'):
    """A body with a pale belly and marks on its back, both kept inside its outline."""
    n = f'cr{next(ids)}'; rnd = random.Random(seed); s = along(body, 6); m = ''
    for i in range(spots):
        x, y, r, a = s[round((i + .7) / (spots + .4) * (len(s) - 1))]
        if kind == 'spot': m += f'<ellipse cx="{f(x+math.sin(a)*r*rnd.uniform(.15,.8))}" cy="{f(y-math.cos(a)*r*rnd.uniform(.15,.8))}" rx="{f(r*rnd.uniform(.12,.24))}" ry="{f(r*rnd.uniform(.1,.18))}"/>'
        else: m += f'<path d="{limb([(x+math.sin(a)*r*1.1, y-math.cos(a)*r*1.1, r*.17), (x+math.sin(a)*r*.4+r*.1, y-math.cos(a)*r*.4, r*.12), (x-math.sin(a)*r*.15, y+math.cos(a)*r*.15, .4)], 2)}"/>'
    low = [(x - math.sin(a) * r * .95, y + math.cos(a) * r * .95, r * .5) for x, y, r, a in s[::3]]
    return f'<clipPath id="{n}"><path d="{limb(body)}"/></clipPath>{P(c, limb(body))}<g clip-path="url(#{n})">{P(belly, limb(low, 2))}<g fill="{mark}">{m}</g></g>'
eye = lambda x, y, r=5, c='#ffd23a': f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><ellipse cx="{x+r*.2:.1f}" cy="{y}" rx="{r*.32:.1f}" ry="{r*.8:.1f}" fill="#1a1408"/>'
toes = lambda x, y=-1, n=3, s=7: ''.join(f'<ellipse cx="{x+i*s}" cy="{y-2}" rx="{s*.42:.1f}" ry="4" fill="#f6e9c8"/>' for i in range(n))
teeth = lambda x0, y0, x1, y1, n, h: ''.join(f'M{f(x0+(x1-x0)*i/n)} {f(y0+(y1-y0)*i/n)}L{f(x0+(x1-x0)*(i+.5)/n)} {f(y0+(y1-y0)*(i+.5)/n+h*(1 if i%2 else .72))}L{f(x0+(x1-x0)*(i+1)/n)} {f(y0+(y1-y0)*(i+1)/n)}Z' for i in range(n))


def behemoth(c='#6f8f4a', far='#506a35', belly='#c9cf8e', mark='#55723a'):
    b = [(-290, -128, 5), (-235, -92, 14), (-175, -92, 25), (-115, -122, 40), (-50, -146, 62), (15, -152, 68), (72, -160, 50), (112, -200, 30), (140, -262, 21), (166, -318, 17), (200, -345, 15)]
    leg = lambda x, r, k=0: limb([(x, -120, r * 1.45), (x + k, -62, r), (x + k * .6, -16, r * .95), (x + k * .6 + 3, -9, r * 1.02)])
    return (P(far, leg(-22, 21, -4), leg(84, 19, 5)) + toes(-30, s=8) + toes(82, s=8) + hide(b, c, belly, mark, 3, 30) + P(c, leg(-70, 25, -4), leg(44, 22, 4)) + toes(-78, s=9) + toes(42, s=8)
            + P(c, limb([(190, -350, 16), (212, -354, 17), (238, -345, 12), (252, -340, 9)])) + P(belly, limb([(208, -338, 4), (232, -333, 5), (249, -332, 3)])) + f'<path fill="none" stroke="{far}" stroke-width="3" stroke-linecap="round" d="M256 -338Q236 -334 220 -340"/><circle cx="250" cy="-347" r="2" fill="{far}"/>' + eye(217, -357, 5))
def rex(c='#b5532c', far='#83371a', belly='#f0c98a', mark='#7f3319'):
    b = [(-250, -196, 3), (-190, -180, 11), (-125, -172, 23), (-60, -168, 40), (0, -178, 50), (48, -208, 40), (78, -248, 33), (98, -276, 33)]
    leg = lambda x: limb([(x, -160, 42), (x + 26, -108, 27), (x - 2, -62, 13), (x + 4, -22, 10), (x + 16, -9, 9), (x + 40, -7, 7)])
    top = [(88, -292, 34), (128, -302, 33), (168, -293, 25), (204, -283, 17), (216, -279, 13)]; jaw = [(92, -268, 22), (122, -244, 17), (158, -230, 12), (188, -227, 8)]
    claws = lambda x: P('#f6e9c8', ''.join(f'M{x+a} -13L{x+a+17} -3L{x+a-2} -2Z' for a in (30, 42)))
    arm = lambda x, y: limb([(x, y, 11), (x + 24, y + 14, 7), (x + 22, y + 32, 5), (x + 36, y + 38, 4)]) + f'M{x+34} {y+33}l14 6l-13 3z'
    return (P(far, leg(12), arm(66, -196)) + claws(12) + hide(b, c, belly, mark, 5, 12, 'stripe') + P('#5a1210', 'M104 -276L212 -270L190 -226L120 -244Z') + P('#e0695a', limb([(118, -254, 6), (150, -246, 7), (178, -246, 4)])) + P('#fff8e4', teeth(122, -270, 220, -267, 8, 17), teeth(130, -243, 192, -232, 6, -12))
            + P(c, limb(jaw)) + P(c, limb(top)) + P(mark, limb([(112, -330, 5), (134, -331, 8), (156, -319, 4)])) + eye(139, -314, 7) + f'<path stroke="{far}" stroke-width="5" stroke-linecap="round" d="M124 -326L152 -319"/><ellipse cx="209" cy="-288" rx="4" ry="3" fill="{far}"/>' + P(c, leg(-38)) + claws(-38) + P(c, arm(50, -190)))
def horned(c='#c78a3a', far='#93601f', belly='#f3d79a', mark='#a56d26'):
    b = [(-205, -40, 3), (-165, -62, 15), (-105, -96, 45), (-35, -112, 62), (35, -106, 58), (85, -108, 40)]
    leg = lambda x, r: limb([(x, -78, r * 1.4), (x - 2, -40, r), (x, -14, r * .95), (x + 3, -9, r)])
    hn = lambda *p: P('#f6e9c8', limb(p))
    r = 74; cx, cy = 104, -146; fr = smooth([(cx + r * (1 + (.12 if i % 2 else 0)) * math.cos(a) * .82, cy + r * (1 + (.12 if i % 2 else 0)) * math.sin(a)) for i in range(26) for a in [2 * math.pi * i / 26]])
    n = smooth([(cx + 52 * math.cos(a) * .8, cy + 54 * math.sin(a)) for i in range(14) for a in [2 * math.pi * i / 14]])
    return (P(far, leg(-52, 20), leg(62, 18)) + toes(-58) + toes(58) + hide(b, c, belly, mark, 8, 14) + P(c, leg(-90, 23), leg(24, 21)) + toes(-97, s=8) + toes(18, s=8) + P(far, fr) + P('#e2643c', n)
            + hn((136, -140, 9), (166, -176, 6), (204, -196, .6)) + P(c, limb([(104, -118, 42), (142, -100, 34), (180, -84, 20), (200, -72, 9)])) + P('#f6e9c8', limb([(190, -86, 8), (208, -74, 7), (210, -58, 1)])) + hn((124, -140, 11), (152, -182, 7), (190, -212, .6)) + hn((176, -100, 10), (186, -122, 5), (194, -134, .6))
            + eye(141, -116, 6) + f'<path fill="none" stroke="{far}" stroke-width="3" stroke-linecap="round" d="M198 -64Q172 -58 152 -72"/>')
def plated(c='#4d8a7c', far='#33655a', belly='#c4dcb4', mark='#3b7366', plate='#e2643c'):
    b = [(-230, -66, 3), (-180, -72, 12), (-120, -98, 34), (-50, -132, 58), (15, -128, 56), (72, -92, 33), (110, -66, 18), (138, -58, 15), (164, -52, 9)]
    leg = lambda x, h, r: limb([(x, -h, r * 1.5), (x + 3, -h * .5, r), (x, -14, r * .9), (x + 3, -9, r)])
    sp = ''.join(limb([(x, y, 6), (x - 16, y - 24, 4), (x - 34, y - 38, .5)]) for x, y in ((-212, -70), (-190, -78)))
    return (P('#f6e9c8', sp) + P('#b84a28', ridge(b, .16, .8, 8, 50, wide=.5)) + P(far, leg(-38, 86, 19), leg(58, 62, 15)) + toes(-44) + toes(54, s=6) + P(plate, ridge(b, .12, .84, 9, 62, wide=.5)) + hide(b, c, belly, mark, 9, 18) + P(c, leg(-80, 92, 23), leg(26, 66, 18)) + toes(-87, s=8) + toes(20)
            + eye(143, -64, 4.5) + f'<path fill="none" stroke="{far}" stroke-width="3" stroke-linecap="round" d="M172 -48Q158 -44 146 -49"/>')
FIRE = [(262, -214, 9), (310, -218, 24), (360, -204, 40), (404, -222, 34), (446, -206, 15), (492, -214, .6)]
def leviathan(c='#1f6f78', belly='#e9d9a0', mark='#124a52', fin='#e2643c', fire=True):
    b = [(-420, -96, 1), (-385, -74, 10), (-335, -20, 22), (-275, 30, 28), (-215, -42, 34), (-155, -84, 38), (-95, -28, 40), (-40, 44, 42), (20, -40, 42), (62, -132, 38), (106, -192, 33), (156, -214, 30)]
    fl = P('#ff7a1f', limb(FIRE), limb([(330, -214, 14), (366, -252, 16), (420, -272, .6)]), limb([(340, -196, 14), (386, -166, 14), (438, -158, .6)])) + P('#ffd23a', limb([(x, y, r * .55) for x, y, r in FIRE[:-1]] + [(462, -209, .5)])) + P('#fff6c8', limb([(260, -214, 4), (300, -216, 9), (340, -211, 11), (378, -212, .6)]))
    return (P(fin, ridge(b, .03, .97, 30, 30, wide=.55), 'M-420 -96Q-452 -122 -444 -150Q-420 -138 -408 -112Q-396 -140 -372 -146Q-376 -112 -404 -86Z') + hide(b, c, belly, mark, 11, 44) + P('#5a1210', 'M160 -226L262 -236L256 -196L170 -196Z') + (fl if fire else '')
            + P('#fff8e4', teeth(182, -222, 274, -234, 9, 15), teeth(186, -194, 262, -192, 8, -12)) + P(c, limb([(150, -200, 24), (186, -186, 14), (228, -184, 9), (262, -188, 7)])) + P(c, limb([(146, -224, 30), (184, -240, 24), (226, -240, 13), (262, -245, 12), (272, -245, 10)]))
            + P(fin, 'M150 -248Q118 -276 96 -282Q112 -254 128 -226ZM136 -226Q100 -240 74 -236Q98 -216 124 -202Z') + eye(190, -250, 7) + f'<path stroke="{mark}" stroke-width="5" stroke-linecap="round" d="M176 -262L204 -254"/><circle cx="266" cy="-252" r="3" fill="{mark}"/>')
def flyer(c='#7a4a5c', wing='#a86a72'):
    return P(wing, 'M0 0C-40 -50 -110 -78 -190 -62C-150 -44 -128 -22 -116 8C-92 -8 -70 -6 -54 14C-38 2 -18 4 0 22C18 4 38 2 54 14C70 -6 92 -8 116 8C128 -22 150 -44 190 -62C110 -78 40 -50 0 0Z') + P(c, 'M0 -4C-40 -54 -110 -82 -194 -64C-112 -68 -46 -40 0 14C46 -40 112 -68 194 -64C110 -82 40 -54 0 -4Z', limb([(-26, 34, 1), (-8, 16, 9), (6, -8, 12), (16, -44, 8), (28, -72, 10), (52, -70, 5), (88, -60, .6)]), limb([(26, -74, 6), (8, -88, 4), (-14, -96, .6)])) + eye(33, -74, 3.5)
def man(robe='#f2e3c2', sash='#b03a22'):
    return P('#8a5a2c', limb([(30, 0, 1.6), (29, -40, 1.6), (31, -84, 1.8)])) + P(robe, 'M-15 0C-13 -30 -13 -52 -8 -62Q0 -67 8 -62C13 -50 14 -30 16 0Z', limb([(4, -54, 5), (16, -44, 4), (28, -48, 3.500)])) + P(sash, 'M-12.500 -36L12.500 -36L13 -31L-13 -31Z') + '<circle cx="1" cy="-72" r="8.500" fill="#a9714a"/>' + P('#3a2414', 'M-8.500 -72C-10 -84 8 -86 10 -76Q2 -78 -2 -73Q-3 -66 -8 -64ZM3 -68Q9 -66 9.500 -71Q11 -62 5 -60Q0 -62 3 -68Z') + '<g fill="#a9714a"><circle cx="29" cy="-48" r="3.500"/></g>'


def frond(length, bend, c, n=11):
    """One fern leaf rising from 0,0."""
    s = along([(0, 0, 1), (bend * .25, -length * .5, 1), (bend, -length * .9, 1), (bend * 1.7, -length * .86, 1)], 12); d = limb([(0, 0, 3.4), (bend * .25, -length * .5, 2.4), (bend, -length * .9, 1.6), (bend * 1.7, -length * .86, .5)])
    for i in range(1, n + 1):
        x, y, _, a = s[round(i / (n + 1) * (len(s) - 1))]; k = length * .3 * math.sin(math.pi * (i + 1.2) / (n + 2.4)) ** .8
        for sg in (-1, 1):
            w = a + sg * 1.05; ex, ey = x + k * math.cos(w), y + k * math.sin(w); px, py = -math.sin(w) * k * .17, math.cos(w) * k * .17; mx, my = (x + ex) / 2, (y + ey) / 2
            d += f'M{f(x)} {f(y)}Q{f(mx+px)} {f(my+py)} {f(ex)} {f(ey)}Q{f(mx-px)} {f(my-py)} {f(x)} {f(y)}Z'
    return P(c, d)
def plants():
    """The plants, once, to be used many times: #fa #fb (ferns), #pa (a palm), #re (reeds). They take the color of their place."""
    fern = lambda L: ''.join(f'<g transform="rotate({a})">{frond(L*k, b, "currentColor")}</g>' for a, b, k in ((-58, -34, .8), (-30, -26, .95), (0, 14, 1.05), (30, 28, .95), (60, 36, .78)))
    palm = P('currentColor', limb([(0, 6, 15), (10, -90, 10), (4, -190, 8), (18, -262, 8)])) + '<g transform="translate(18 -262)">' + ''.join(f'<g transform="rotate({a})">{frond(120, b, "currentColor")}</g>' for a, b in ((-108, -40), (-72, -40), (-34, -34), (4, 20), (40, 36), (76, 40), (110, 40))) + '</g>'
    r = random.Random(2); reeds = ''.join(P('currentColor', limb([(x, 6, 2.6), (x + b * .3, -h * .5, 2), (x + b, -h, .6)])) + (P('#7b4a24', limb([(x + b * .8, -h * .84, 5.5), (x + b * .95, -h * 1.02, 5.5)])) if i % 3 == 0 else '') for i in range(17) for x, h, b in [(i * 9 - 72 + r.uniform(-3, 3), r.uniform(70, 150), r.uniform(-22, 22))])
    return f'<g id="fa">{fern(120)}</g><g id="pa">{palm}</g><g id="re">{reeds}</g>'
use = lambda i, x, y, s, c, flip=1: f'<use href="#{i}" color="{c}" transform="translate({x} {y}) scale({s*flip:.2f} {s})"/>'
put = lambda g, x, y, s=1, flip=1: f'<g transform="translate({x} {y}) scale({s*flip:.3f} {s})">{g}</g>'
def hills(c, y, seed, x0=-900, x1=1700, low=340, step=130, up=34):
    r = random.Random(seed); q = f'M{x0} {low}V{y}'; x = x0
    while x < x1: q += f'Q{x+step/2:.0f} {y-r.uniform(-.3,1)*up:.0f} {x+step} {y+r.uniform(-.25,.25)*up:.0f}'; x += step
    return P(c, q + f'V{low}Z')
def waves(c, y, h=16, x0=-900, x1=1700, low=340, step=64): return P(c, f'M{x0} {low}V{y}' + f'q{step/4} {-h} {step/2} 0t{step/2} 0' * round((x1 - x0) / step) + f'V{low}Z')
track = lambda c: P(c, limb([(0, 8, 9), (0, -6, 8)]), limb([(-4, -8, 5), (-17, -26, 4.5), (-22, -37, .6)]), limb([(0, -10, 5), (0, -32, 5), (0, -46, .6)]), limb([(4, -8, 5), (17, -26, 4.5), (22, -37, .6)]))
