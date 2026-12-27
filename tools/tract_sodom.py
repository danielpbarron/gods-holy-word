"""The drawings of the tract design "Sodom and Gomorrah" (tools/tracts.py, and its QR code in tools/tract_codes.py), from Genesis 19, in
the few hard colors of an old disaster film poster: the city in the evening with Lot in its gate and the two messengers coming (19:1), the men of the city
struck blind at the door (19:11), the messengers leading out Lot, his woman and his two daughters by the hand (19:16), the brimstone and fire from the
heavens (19:24), the pillar of salt (19:26), and Abraham looking down on the smoke, like the smoke of a furnace (19:28)."""
import math, random, re
from tract_creatures import P, f, limb, put
INK, RED, ORANGE, SULFUR, SALT, ASH = '#120a0a', '#d3200f', '#ff7a12', '#ffd21f', '#f7f3ea', '#6d6560'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
whole = lambda g: re.sub(r'-?\d+\.\d+', lambda m: str(round(float(m[0]))), g)
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = '<radialGradient id="hot"><stop stop-color="#ffe95c" stop-opacity=".95"/><stop offset=".4" stop-color="#ff7a12" stop-opacity=".6"/><stop offset="1" stop-color="#d3200f" stop-opacity="0"/></radialGradient><linearGradient id="dn" x2="0" y2="1"><stop stop-color="#120a0a"/><stop offset=".4" stop-color="#8f1c0e"/><stop offset=".85" stop-color="#ff8f2a"/></linearGradient>'


def town(seed, y, c, side, lit, x0=-900, x1=1800, k=1., low=700, broken=False):
    """Houses piled on houses, with towers; lit windows; broken: tops fallen in and leaning."""
    r = random.Random(seed); a = ''
    for row in (2, 1, 0):
        x = x0 - r.uniform(0, 60)
        while x < x1:
            w, h = r.uniform(46, 96) * k, (r.uniform(30, 62) + row * 54) * k; tower = row == 2 and r.random() < .3
            if tower: w, h = 40 * k, h * 1.55
            X, Y = round(x), round(y - h); W = round(w)
            if broken and r.random() < .55: top = f'L{X} {Y+round(18*k)}L{X+round(w*.2)} {Y+round(4*k)}L{X+round(w*.34)} {Y+round(24*k)}L{X+round(w*.6)} {Y-round(5*k)}L{X+round(w*.74)} {Y+round(14*k)}L{X+W} {Y+round(30*k)}'
            elif tower: top = f'L{X} {Y}' + ''.join(f'h{W/7:.1f}v{(-8 if i%2==0 else 8)*k:.0f}' for i in range(6)) + f'L{X+W} {Y}'
            elif r.random() < .2: top = f'L{X} {Y}Q{X+W/2:.0f} {Y-w*.62:.0f} {X+W} {Y}'
            else: top = f'L{X} {Y}H{X+W}'
            g = f'M{X} {low}{top}V{low}Z'; a += f'<path fill="{c}" stroke="{side}" stroke-width="{2.2*k:.1f}" d="{g}"/>'
            a += P(side, f'M{X+W*.76:.0f} {Y+(32*k if broken else 0):.0f}H{X+W}V{low}H{X+W*.76:.0f}Z')
            for j in range(int(h / (30 * k))):
                for i in range(2 if w > 60 * k else 1):
                    if r.random() < .62: u, v = X + W * (.18 + .3 * i), Y + (12 + j * 30) * k; a += P(lit, f'M{u:.0f} {v+13*k:.0f}v{-9*k:.0f}q{4*k:.0f} {-6*k:.0f} {8*k:.0f} 0v{9*k:.0f}Z')
            x += w * r.uniform(.72, 1.02)
    return a
def comet(x, y, n, s, a=2.15, seed=1):
    """Brimstone and fire on its way down; its stone at x, y and its tail n long, coming from the angle a."""
    r = random.Random(seed); ux, uy = math.cos(a), -math.sin(a); vx, vy = -uy, ux; o = ''
    for c, w, l in ((RED, 1.25, 1), (ORANGE, .92, .82), (SULFUR, .6, .6)):
        d = [limb([(x, y, s * w), (x + ux * n * l * .3 + vx * k * s * .5, y + uy * n * l * .3 + vy * k * s * .5, s * w * .62), (x + ux * n * l * (1 - abs(k) * .3) + vx * k * s * 1.1, y + uy * n * l * (1 - abs(k) * .3) + vy * k * s * 1.1, .6)], 3) for k in (-1, 0, 1)]; o += P(c, *d)
    q = [(x + s * .62 * r.uniform(.8, 1.1) * math.cos(t), y + s * .62 * r.uniform(.8, 1.1) * math.sin(t)) for t in [math.tau * i / 8 for i in range(8)]]
    return whole(o) + P(INK, 'M' + 'L'.join(f'{f(p)} {f(q_)}' for p, q_ in q) + 'Z') + P('#5a1a10', f'M{f(x-s*.3)} {f(y-s*.25)}L{f(x+s*.1)} {f(y-s*.35)}L{f(x-s*.05)} {f(y+s*.05)}Z')
def hail(seed, n, y0, y1, x0=-900, x1=1800, a=2.15, keep=None, s0=7, s1=17):
    r = random.Random(seed); o = ''
    for i in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(s0, s1)
        if keep and keep(x, y): continue
        o += comet(round(x), round(y), round(s * r.uniform(9, 14)), round(s, 1), a, i)
    return o
def flames(seed, y, h, c, x0=-900, x1=1800, step=54):
    r = random.Random(seed); d = []; x = x0
    while x < x1: k = h * r.uniform(.45, 1.1); w = step * r.uniform(.4, .62); d.append(limb([(x, y + 14, w), (x - w * .3, y - k * .35, w * .72), (x + w * .5, y - k * .72, w * .34), (x + w * r.uniform(-.4, .9), y - k, .6)], 3)); x += step * r.uniform(.6, 1)
    return whole(P(c, *d, f'M{x0} {y}H{x1}V{y+300}H{x0}Z'))
def billow(h, w, seed, c, dark, lit):
    """Smoke going up like the smoke of a furnace."""
    r = random.Random(seed); a, b = '', ''; n = int(h / 30)
    for i in range(n, -1, -1):
        y = -h * i / n; k = w * (.5 + .75 * (i / n) ** 1.3); sway = 14 * math.sin(i * .7 + seed)
        for s in (-1, 1, 0): X, Y, R_ = s * k * .6 + sway + r.uniform(-7, 7), y + r.uniform(-9, 9), k * r.uniform(.46, .62); a += C(X, Y, R_ + 2.5, dark) + C(X, Y, R_, c) + (L(f'M{f(X-R_*.7)} {f(Y)}A{f(R_*.7)} {f(R_*.7)} 0 0 1 {f(X+R_*.3)} {f(Y-R_*.63)}', lit, 3.5) if s <= 0 else '')
    return a


def man(c, step=1, arm=(20, -48), back=(-14, -36), woman=False, skirt=0):
    """Someone on the way, facing right, about 100 high, foot at y 0; arm: where the front hand is, back: the back hand."""
    g = [limb([(3, -36, 5.5), (12 * step, -20, 4.4), (14 * step, -4, 3)]), limb([(13 * step, -3, 3), (21 * step, -2, 2)]), limb([(-2, -36, 5.5), (-11 * step, -20, 4.4), (-20 * step, -7, 2.8)]), limb([(-20 * step, -7, 2.8), (-15 * step, -2, 2)])]
    hem = -12 if woman else -20; g += [f'M1 -80C-6 -79 -8 -72 -7 -62C-7 -54 -9 -46 {-13-skirt} {hem-10}L{-17-skirt} {hem}Q-8 {hem+5} 0 {hem+1}T{15+skirt} {hem-1}L12 {hem-14}C10 -46 11 -54 12 -64C13 -74 12 -79 7 -80Z']
    g += [limb([(6, -74, 4.6), ((6 + arm[0]) / 2, (-74 + arm[1]) / 2 + 6, 3.6), (*arm, 2.4)]), limb([(-2, -74, 4.6), ((-2 + back[0]) / 2 - 3, (-74 + back[1]) / 2 + 3, 3.6), (*back, 2.4)]), limb([(4, -78, 3.6), (7, -88, 3.2)])]
    g += ['M1 -92C2 -102 17 -103 18 -92L20 -88L17.500 -86C17 -81 11 -80 7 -83L4 -78C0 -70 -8 -64 -18 -60C-10 -70 -2 -80 1 -92Z' if woman else 'M2 -92C3 -101 16 -102 17 -92L19.500 -88L17 -86.500L16 -78L9 -82L3 -80L-2 -72C-2 -80 1 -86 2 -92Z']
    return f'<g fill="{c}">' + ''.join(f'<path d="{d}"/>' for d in g) + '</g>'
def led_out(m, p):
    """The two messengers, with Lot, his woman and his daughters by the hand; the women look like p, the rest like m. 420 wide."""
    return ''.join((put(man(m, 1, (30, -44), (-30, -44)), 178, 0, 1.08), put(man(p, 1, (32, -44), (-26, -44)), 116, 0), put(man(p, 1, (28, -42), (-30, -42), woman=True, skirt=3), 58, 0, .94), put(man(m, 1, (30, -44), (-30, -44)), -4, 0, 1.08), put(man(p, 1, (28, -42), (-28, -42), woman=True, skirt=3), -62, 0, .86), put(man(p, 1, (26, -44), (-24, -36), woman=True, skirt=3), -114, 0, .82)))
def salt(s=1.):
    """She looked from behind him, and became a pillar of salt; 170 high, foot at y 0."""
    E = 'stroke="#b9b2a4" stroke-width="1.6" stroke-linejoin="round"'; q = lambda c, d: f'<path fill="{c}" {E} d="{d}"/>'
    b = q('#fffdf6', 'M-20 -128L-8 -150L10 -154L20 -140L18 -122L28 -110L30 -70L38 -30L42 0H-40L-34 -34L-28 -74L-30 -108Z')
    for c, d in (('#e3dccd', 'M20 -140L18 -122L28 -110L30 -70L38 -30L42 0H18L14 -50L6 -96L4 -124L10 -154Z'), ('#cfc6b4', 'M28 -110L30 -70L38 -30L42 0H30L24 -54Z'), ('#fffdf6', 'M4 -124L6 -96L-16 -100L-20 -128L-8 -150Z'), ('#f0eadc', 'M-16 -100L6 -96L14 -50L-10 -56L-28 -74Z'), ('#fffdf6', 'M-10 -56L14 -50L18 0H-16L-34 -34L-28 -74Z'), ('#e9e2d3', 'M-34 -34L-16 0H-40Z')): b += q(c, d)
    r = random.Random(4); b += ''.join(f'<g transform="translate({x} {y}) rotate({r.randrange(-30,40)})"><rect x="{-w/2}" y="{-w}" width="{w}" height="{w}" fill="#fffdf6" {E}/><path fill="#d8d0c0" d="M{w*.1} {-w}H{w/2}V0H{w*.1}Z"/></g>' for x, y, w in ((-48, 4, 15), (-30, 8, 11), (46, 5, 16), (28, 9, 10), (66, 7, 9), (-66, 7, 9), (4, 10, 12)))
    return b + ''.join(L(f'M{x-6} {y}H{x+6}M{x} {y-6}V{y+6}', '#ffffff', 2) for x, y in ((-44, -120), (44, -138), (52, -60), (-50, -62)))
def gate(c, side, lit):
    """The gate of the city, with a man sitting in it; 260 wide, 210 high."""
    b = f'<path fill="{c}" stroke="{side}" stroke-width="3" d="M-130 0V-196h18v14h18v-14h18v14h18v-14h18V-150H40V-196h18v14h18v-14h18v14h18v-14h18V0Z"/>' + P(side, 'M96 -196H130V0H96ZM-66 -150H-40V0H-66Z') + P(lit, 'M-40 0V-84Q0 -136 40 -84V0Z') + L('M-124 -40H-70M-110 -80H-72M-122 -120H-76M52 -50H92M60 -96H90M50 -130H90', side, 2.5)
    return b + P(INK, 'M8 0V-20H38V0Z') + P(INK, limb([(24, -22, 10), (22, -40, 9), (20, -52, 6)]), limb([(24, -20, 6), (4, -20, 6), (0, -4, 4.5), (-6, -2, 3)]), limb([(20, -46, 4), (8, -34, 3.5), (2, -26, 3)])) + C(18, -62, 7.5, INK) + P(INK, 'M12 -58L8 -48L20 -54Z')
def door(c, side, lit):
    """Lot's house with its door shut; 300 wide, 220 high."""
    return f'<path fill="{c}" stroke="{side}" stroke-width="3" d="M-150 0V-206H-130V-220H-104V-206H-76V-220H-50V-206H50V-220H76V-206H104V-220H130V-206H150V0Z"/>' + P(lit, 'M-46 0V-136H46V0Z') + P('#3a1a10', 'M-38 0V-128H38V0Z') + L('M-19 -4V-124M0 -4V-124M19 -4V-124', '#1d0b07', 3) + L('M-38 -100H38M-38 -34H38', side, 6) + C(26, -64, 4.5, lit) + ''.join(P(lit, f'M{x-13} -128V-156Q{x} -170 {x+13} -156V-128Z') + L(f'M{x-5} -161V-128M{x+5} -161V-128', side, 3) for x in (-100, 100)) + L('M-140 -60H-96M-130 -96H-80M70 -30H130M84 -76H142M-138 -24H-70M-120 -186H-60M70 -186H126', side, 2.4)
