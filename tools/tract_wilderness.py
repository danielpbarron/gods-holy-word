"""The drawings of the tract design "40 years in the wilderness" (tools/tracts.py, and its QR code in tools/tract_codes.py), in flat colors
like an old travel poster: the pillar of fire over the dwelling with the tribes camped round it (Numbers 2; 9:15-18), the pillar of cloud that led them
(Exodus 13:21), mount Sinai in smoke and fire (Exodus 19:18), the calf (Exodus 32), the rock and the water (Exodus 17:6), the manna and the quail
(Exodus 16), the fiery snakes and the serpent of bronze on its pole (Numbers 21:6-9), and the corpses that fell in the wilderness (Numbers 14:29-35)."""
import math, random
from tract_creatures import P, along as along3, f, limb, put
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
R = lambda x, y, w, h, c, x_='': f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" {x_}/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = '''<linearGradient id="pf" x2="0" y2="1"><stop stop-color="#ffb347" stop-opacity="0"/><stop offset=".3" stop-color="#ffb347" stop-opacity=".9"/><stop offset="1" stop-color="#ff7a1f"/></linearGradient><linearGradient id="pf2" x2="0" y2="1"><stop stop-color="#fff0b0" stop-opacity="0"/><stop offset=".35" stop-color="#ffe58a"/><stop offset="1" stop-color="#fffbe0"/></linearGradient>
<radialGradient id="fg"><stop stop-color="#ffcf6a" stop-opacity=".95"/><stop offset=".45" stop-color="#ff8a35" stop-opacity=".45"/><stop offset="1" stop-color="#ff8a35" stop-opacity="0"/></radialGradient>'''


def dunes(y, c, shade, seed, x0=-900, x1=1800, low=700, up=40, step=330):
    """Ridges of sand, each with its dark side."""
    r = random.Random(seed); b = P(c, f'M{x0} {low}V{y}H{x1}V{low}Z'); x = x0 - 100
    while x < x1: w, h = step * r.uniform(.8, 1.4), up * r.uniform(.5, 1.2); b += P(c, f'M{x:.0f} {y+4}Q{x+w*.35:.0f} {y-h*.2:.0f} {x+w*.55:.0f} {y-h:.0f}Q{x+w*.7:.0f} {y-h*.3:.0f} {x+w*1.2:.0f} {y+4}V{low}H{x:.0f}Z') + P(shade, f'M{x+w*.55:.0f} {y-h:.0f}Q{x+w*.7:.0f} {y-h*.3:.0f} {x+w*1.2:.0f} {y+4}H{x+w*.3:.0f}Q{x+w*.62:.0f} {y-h*.3:.0f} {x+w*.55:.0f} {y-h:.0f}Z'); x += w
    return b
def mesas(y, c, shade, seed, x0=-900, x1=1800, low=700, up=110):
    r = random.Random(seed); b = P(c, f'M{x0} {low}V{y}H{x1}V{low}Z'); x = x0
    while x < x1:
        w, h = r.uniform(120, 260), up * r.uniform(.5, 1.1); q = [(x, y), (x + w * .1, y - h * .45), (x + w * .16, y - h * .5), (x + w * .2, y - h), (x + w * .5, y - h * 1.04), (x + w * .74, y - h * .97), (x + w * .8, y - h * .52), (x + w * .88, y - h * .44), (x + w * 1.06, y)]
        b += P(c, 'M' + 'L'.join(f'{a:.0f} {k:.0f}' for a, k in q) + f'V{low}H{x:.0f}Z') + P(shade, f'M{x+w*.5:.0f} {y-h*1.04:.0f}L{x+w*.74:.0f} {y-h*.97:.0f}L{x+w*.8:.0f} {y-h*.52:.0f}L{x+w*.88:.0f} {y-h*.44:.0f}L{x+w*1.06:.0f} {y}H{x+w*.62:.0f}L{x+w*.56:.0f} {y-h*.5:.0f}Z') + L(f'M{x+w*.19:.0f} {y-h*.8:.0f}H{x+w*.5:.0f}M{x+w*.17:.0f} {y-h*.6:.0f}H{x+w*.48:.0f}', shade, 3, 'opacity=".6"'); x += w * r.uniform(.9, 1.5)
    return b
def stars(seed, n, y0, y1, x0=-900, x1=1800): r = random.Random(seed); return '<g fill="#fdf0cf">' + ''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.choice([1.2,1.6,2.4]):.1f}"/>' for _ in range(n)) + '</g>'


def tent(c='#e8c48a', dark='#a86a3a', door='#3a1c14', stripe=None):
    """One tent, 120 wide, foot at y 0."""
    b = L('M-62 0L0 -66M62 0L6 -66M0 -66V-76', dark, 3) + P(c, 'M-58 0Q-26 -26 -8 -62Q0 -68 6 -62Q28 -28 58 0Z') + P(dark, 'M6 -62Q28 -28 58 0H26Q12 -30 6 -62Z')
    if stripe: b += L('M-41 -14Q-14 -38 -2 -64M-24 -1Q-6 -30 1 -64', stripe, 5)
    return b + P(door, 'M-10 0Q-4 -26 0 -42Q6 -22 12 0Z')
TENTS = (('#e8c48a', '#a86a3a', '#3a1c14', '#b5432a'), ('#6b4a3c', '#3d2820', '#1d110d', None), ('#d99a5b', '#8f5230', '#3a1c14', '#f1dcb0'), ('#c9b79a', '#7d6a55', '#2a1c16', '#2f6d72'))
def dwelling(gate=True):
    """The dwelling in its court, from the east: the court 50 cubits across, linen on pillars, its gate of 20 cubits; foot at y 0. 300 wide."""
    b = P('#d9b27a', 'M-150 0L-104 -74H104L150 0Z')
    for a, k, c in ((-104, -74, '#cdbfa2'),): b += P(c, f'M{a} {k}V{k-17}H{-a}V{k}Z') + L(''.join(f'M{x} {k}v-19' for x in range(-104, 105, 16)), '#a9662b', 2)
    for k in (-1, 1): b += P('#e9dcc0' if k < 0 else '#c4b291', f'M{104*k} -74V-91L{150*k} -30V0Z') + L(''.join(f'M{(104+46*t)*k:.0f} {-74+74*t:.0f}V{-93+61*t:.0f}' for t in (.2, .4, .6, .8)), '#a9662b', 2)
    # the tent of meeting, with its covers of skins, and the screen at its door
    b += P('#7a2f1c', 'M-34 -58L-28 -104L-20 -112H20L28 -104L34 -58Z') + P('#94402a', 'M-34 -58V-98L-24 -108H24L34 -98V-58Z') + R(-26, -96, 52, 38, '#4a2f7a') + ''.join(R(x, -96, 7, 38, c) for x, c in ((-17, '#8a2468'), (-3, '#b3242c'), (11, '#8a2468'))) + L('M-26 -58V-97M-13 -58V-97M0 -58V-97M13 -58V-97M26 -58V-97', '#e2b04a', 2.6)
    # the altar and its smoke
    b += R(-15, -40, 30, 18, '#a9662b') + P('#ff8a35', 'M-12 -40Q-10 -52 -4 -58Q-2 -50 2 -62Q8 -52 12 -40Z')
    if gate: b += ''.join(P('#f3e8d0', f'M{x0} 0V-32H{x1}V0Z') for x0, x1 in ((-150, -58), (58, 150))) + ''.join(R(x, -32, 14.6, 32, c) for x, c in zip([-58 + 14.5 * i for i in range(8)], ('#4a2f7a', '#8a2468', '#b3242c', '#f3e8d0') * 2)) + L(''.join(f'M{x:.0f} 1V-35' for x in (-150, -127, -104, -81, -58, -29, 0, 29, 58, 81, 104, 127, 150)), '#a9662b', 3) + L('M-150 -33H150', '#d9d4c8', 2)
    return b
def pillar_fire(h, w=46, seed=2):
    r = random.Random(seed); tong = lambda c, k, n: P(c, *[limb([(x * .5, -r.uniform(0, h * .55), 7 * k), (x * .9, -r.uniform(h * .3, h * .6), 12 * k), (x * 1.3 + r.uniform(-8, 8), -r.uniform(h * .62, h * .8), .6)]) for x in [r.uniform(-w, w) for _ in range(n)]])
    q = lambda k: 'M' + f'{-w*k*.55:.0f} 0' + ''.join(f'Q{-w*k*(1.05 if i%2 else .6):.0f} {-h*(i+.5)/8:.0f} {-w*k*.82:.0f} {-h*(i+1)/8:.0f}' for i in range(8)) + f'H{w*k*.82:.0f}' + ''.join(f'Q{w*k*(.62 if i%2 else 1.08):.0f} {-h*(7.5-i)/8:.0f} {w*k*.82:.0f} {-h*(7-i)/8:.0f}' for i in range(7)) + f'L{w*k*.55:.0f} 0Z'
    return f'<ellipse cx="0" cy="{-h*.4:.0f}" rx="{w*5}" ry="{h*.62:.0f}" fill="url(#fg)"/>' + P('url(#pf)', q(1.25)) + tong('#ff9b3a', 1, 7).replace('<path', '<path opacity=".75"') + P('url(#pf2)', q(.62)) + tong('#fff3c0', .5, 6)
def pillar_cloud(h, w=60, seed=4):
    r = random.Random(seed); a, b, c = [], [], []; n = int(h / 26)
    for i in range(n):
        y = -h * i / n; k = w * (.72 + .5 * (i / n) ** 2)
        for s in (-1, 0, 1): a.append((s * k * .62 + r.uniform(-6, 6), y + r.uniform(-8, 8), k * r.uniform(.42, .6)))
        b.append((-k * .4, y, k * .46)); c.append((k * .72 + r.uniform(-4, 4), y + 8, k * .3))
    circ = lambda q, col, x='': f'<g fill="{col}" {x}>' + ''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(k)}"/>' for x, y, k in q) + '</g>'
    return circ(a, '#fffaf0') + circ(c, '#e2d3c0', 'opacity=".9"') + circ(b, '#ffffff') + L(''.join(f'M{x-k*.7:.0f} {y+k*.3:.0f}q{k*.7:.0f} {k*.5:.0f} {k*1.3:.0f} 0' for x, y, k in a[1::4]), '#d9c6ae', 3)


def walker(c, head, staff=True, load=False, child=False):
    """One of the people on the way, facing left; foot at y 0, about 70 high."""
    b = P(c, limb([(2, -56, 7), (4, -40, 11), (6, -20, 13), (8, -5, 14)])) + P('#2a1712', limb([(-4, -3, 4), (-11, -1, 3)]), limb([(14, -3, 4), (8, -1, 3)])) + P(c, limb([(2, -50, 5), (-10, -38, 4), (-17, -36, 3.5)])) + C(0, -66, 7, '#a8683f') + P(head, 'M-8 -68C-8 -80 10 -80 10 -66C11 -56 9 -50 7 -47L2 -58Q4 -68 -8 -68Z')
    return (L('M-19 -58L-16 0', '#5a3520', 3) if staff else '') + (C(17, -46, 11, '#b5432a') + L('M8 -52L22 -40', '#5a3520', 2) if load else '') + b
def folk(seed, x0, x1, y, step=46, s=1.):
    r = random.Random(seed); b = ''; x = x0; cs = ('#b5432a', '#2f6d72', '#e8c48a', '#7a3b2a', '#d98a3a', '#f1dcb0', '#4a2f5a')
    while x < x1: k = s * r.choice((1, 1, .95, .62)); b += put(walker(r.choice(cs), r.choice(('#f1dcb0', '#7a3b2a', '#e8c48a', '#3f6f74')), r.random() < .5, r.random() < .3), round(x), round(y + r.uniform(-5, 6)), k); x += step * r.uniform(.75, 1.3)
    return b


def sinai():
    """The mountain, all of it in smoke, because Yehvah came down on it in the fire; foot at y 0, 760 wide, 300 high."""
    b = '<circle cx="0" cy="-262" r="230" fill="url(#fg)"/>' + P('#3a1620', 'M-380 0L-250 -92L-196 -104L-110 -210L-70 -216L-24 -282L26 -290L62 -238L112 -200L170 -112L250 -84L380 0Z') + P('#5e2024', 'M-24 -282L26 -290L4 -236L20 -190L-24 -130L-10 -60L-70 0H-250L-150 -110L-70 -216Z') + P('#ff8a35', 'M-30 -276L26 -288L58 -240L30 -252L20 -200L6 -240L-14 -170L-20 -244L-50 -222Z') + P('#ffe58a', 'M-14 -280L18 -286L34 -262L14 -262L6 -230L0 -262Z')
    r = random.Random(3); fl = [limb([(x, -272, 13), (x * 1.15, -300 - h * .4, 11), (x * 1.3, -290 - h, .6)]) for x, h in ((-26, 44), (-8, 84), (12, 100), (30, 60), (46, 30))]; b += P('#ff8a35', *fl) + P('#ffe58a', *[limb([(x, -276, 6), (x * 1.1, -290 - h * .3, 6), (x * 1.2, -290 - h * .7, .5)]) for x, h in ((-6, 70), (12, 84), (26, 44))])
    return b
def smoke(x, y, s, seed, c, lit):
    r = random.Random(seed); q = [(-120, 6, 34), (-78, -18, 44), (-26, -36, 54), (34, -30, 50), (84, -10, 42), (124, 10, 30)]; q = [(a, b, k * r.uniform(.86, 1.14)) for a, b, k in q]
    return f'<g transform="translate({x} {y}) scale({s})"><g fill="{c}">' + ''.join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(k)}"/>' for a, b, k in q) + '<rect x="-140" y="6" width="280" height="34" rx="17"/></g>' + L(''.join(f'M{f(a-k*.7)} {f(b)}A{f(k*.7)} {f(k*.7)} 0 0 1 {f(a+k*.35)} {f(b-k*.6)}' for a, b, k in q), lit, 4) + '</g>'
def calf():
    """The molten calf on its altar, foot at y 0."""
    G, D = '#f0bb3c', '#a8741b'
    b = R(-86, -46, 172, 46, '#8a6a52') + L('M-86 -24H86M-50 -46V-24M-6 -46V-24M40 -46V-24M-66 -24V0M-26 -24V0M18 -24V0M62 -24V0', '#5a4233', 2.5) + R(-94, -54, 188, 10, '#a58468')
    b += P(D, limb([(-34, -94, 9), (-30, -72, 7), (-36, -56, 7)]), limb([(38, -94, 9), (44, -72, 6), (40, -56, 7)])) + P(G, limb([(-48, -108, 17), (-14, -110, 21), (22, -112, 21), (48, -124, 17), (66, -140, 13), (84, -132, 9), (94, -126, 6)]), limb([(-52, -98, 12), (-48, -74, 7), (-52, -56, 7)]), limb([(26, -98, 12), (26, -74, 7), (22, -56, 7)]), limb([(54, -146, 3), (42, -150, 7), (34, -146, 2)]))
    return b + L('M-64 -112Q-80 -96 -74 -66', G, 5) + P(D, limb([(-74, -70, 5), (-74, -56, 2)])) + L('M62 -152Q60 -170 72 -176M70 -152Q74 -166 86 -168', '#fff0b0', 5) + C(76, -140, 3, '#3a1c14') + L('M-40 -122Q0 -132 34 -128', '#fff0b0', 5, 'opacity=".9"') + ''.join(f'<path stroke="#fff0b0" stroke-width="3" stroke-linecap="round" d="M{100*math.cos(a)*1.25:.0f} {-116+88*math.sin(a):.0f}L{126*math.cos(a)*1.25:.0f} {-116+112*math.sin(a):.0f}"/>' for a in [math.pi + math.pi * i / 10 for i in range(1, 10)])
def tablets():
    """The tablets, thrown down and broken at the foot of the mountain (Exodus 32:19)."""
    S, D = '#cbbfae', '#7d7062'; w = lambda x, y, n: L(''.join(f'M{x} {y+i*8}h{18-(i%2)*6}' for i in range(n)), D, 2.4)
    return ''.join(f'<g transform="translate({x} {y}) rotate({a})">{P(D, d.replace("M", "M", 1))}<g transform="translate(-3 -3)">{P(S, d)}{w(-10, -26, 3)}</g></g>' for x, y, a, d in ((-46, -4, -24, 'M-22 0V-34C-22 -56 22 -56 22 -34L12 -20L18 -10L4 0Z'), (8, 2, 14, 'M-22 0L-14 -16L-20 -34C-14 -54 22 -54 22 -34V0Z'), (54, 2, 64, 'M-18 0L-10 -18L-16 -30L16 -36V0Z'), (-6, 6, -80, 'M-10 0L-14 -18L8 -22L12 -2Z')))


def snake(pts, c, mark, w=9, tongue='#ffd35c'):
    q = [(x, y, w * (.35 + .75 * min(1, i / 2)) if i < len(pts) - 2 else w * (1.0, 1.35)[i - len(pts) + 2]) for i, (x, y) in enumerate(pts)]; s = along3(q, 8); x, y, r, a = s[-1]
    b = L(f'M{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}l{14*math.cos(a-.3):.0f} {14*math.sin(a-.3):.0f}M{x+r*math.cos(a):.0f} {y+r*math.sin(a):.0f}l{14*math.cos(a+.3):.0f} {14*math.sin(a+.3):.0f}', tongue, 2.4) + P(c, limb(q, 6))
    b += P(mark, *[f'M{f(X+R_*.9*math.cos(A))} {f(Y+R_*.9*math.sin(A))}L{f(X-R_*.7*math.sin(A))} {f(Y+R_*.7*math.cos(A))}L{f(X-R_*.9*math.cos(A))} {f(Y-R_*.9*math.sin(A))}L{f(X+R_*.7*math.sin(A))} {f(Y-R_*.7*math.cos(A))}Z' for X, Y, R_, A in s[6:-6:3]])
    return b + ''.join(C(x + r * .1 * math.cos(a) + k * r * .5 * math.sin(a), y - k * r * .5 * math.cos(a), 2.2, '#ffe58a') for k in (-1, 1))
def bronze():
    """The serpent of bronze upon the pole, foot at y 0, 300 high."""
    b = '<circle cx="0" cy="-230" r="150" fill="url(#fg)"/>' + R(-6, -286, 12, 288, '#5a3520') + R(-6, -286, 4, 288, '#8a5a34'); B = '#9c4f17'
    pts = [(30, -112), (0, -120), (-30, -134), (0, -152), (32, -166), (0, -184), (-32, -198), (0, -216), (34, -230), (4, -250), (-26, -262), (-22, -292), (14, -304), (44, -292)]
    b += snake(pts, B, '#f3bd6c', 11, '#ffe58a')
    return b + R(-6, -160, 12, 16, '#8a5a34') + R(-6, -224, 12, 16, '#8a5a34')
def rock():
    """The rock in Horeb, struck, and the water that came out; foot at y 0."""
    W, w = '#4fa3a8', '#c9ece4'
    b = P('#8f3d24', 'M-190 0L-176 -96L-130 -168L-84 -186L-40 -240L36 -250L92 -206L128 -132L176 -98L196 0Z') + P('#b9593a', 'M-190 0L-176 -96L-130 -168L-84 -186L-40 -240L-6 -246L-22 -180L-60 -130L-50 -60L-90 0Z') + P('#6b2a1a', 'M92 -206L128 -132L176 -98L196 0H110L120 -80L84 -140Z') + P('#3a1610', 'M-8 -168L10 -150L2 -130L18 -112L30 -128L24 -152L12 -174Z')
    b += P(W, 'M2 -138C-10 -90 -34 -60 -44 0H92C78 -60 44 -90 26 -134Q14 -120 2 -138Z') + L('M10 -126C0 -84 -14 -52 -20 -4M16 -122C18 -80 24 -50 26 -4M22 -124C36 -88 52 -52 62 -4', w, 5)
    return b + P(W, 'M-60 -6Q20 -26 110 -6Q180 10 330 14V40H-300V20Q-140 12 -60 -6Z') + L('M-40 8Q20 -6 90 8M-180 24Q-100 14 -30 24M110 22Q170 14 250 26', w, 4) + ''.join(C(x, y, r, w) for x, y, r in ((-48, -22, 5), (96, -26, 6), (-30, -44, 3.5), (78, -50, 4), (112, -40, 3)))
def quail(c='#7a4a2c', flip=1): return f'<g transform="scale({flip} 1)">' + P(c, limb([(-22, 0, 3), (-10, -3, 10), (8, -3, 11), (22, -9, 6), (30, -10, 2)])) + P('#c99a66', limb([(-2, -4, 6), (-14, -26, 7), (-30, -40, .8)])) + P('#4a2a18', limb([(4, -4, 6), (4, -28, 7), (-4, -46, .8)])) + C(24, -11, 1.6, '#fff') + '</g>'
def manna(seed, y, n, x0=-900, x1=1800, h=36): r = random.Random(seed); return '<g fill="#fffaf0">' + ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{y+r.uniform(0,h):.0f}" rx="{r.uniform(2.5,5.5):.1f}" ry="{r.uniform(1.6,3):.1f}"/>' for _ in range(n)) + '</g>'
def bones(c='#f6ead0', d='#b8a27c'):
    """What was left of a man in the sand."""
    b = P(c, 'M-86 -4C-94 -38 -44 -42 -46 -8C-46 0 -54 2 -56 8H-76C-78 2 -85 2 -86 -4Z') + C(-76, -12, 5, '#3a1c14') + C(-59, -12, 5, '#3a1c14') + P('#3a1c14', 'M-68 -6L-64 1H-72Z') + L('M-73 3V8M-67 3V8M-61 3V8', '#3a1c14', 1.6)
    b += L('M-40 6Q0 -6 44 6', c, 6) + L(''.join(f'M{x} 2Q{x-4} {-34+abs(x-4)*.3:.0f} {x+16} {-32+abs(x-4)*.3:.0f}' for x in (-28, -14, 0, 14, 28)), c, 5.5) + L('M58 6L96 -4M62 14L104 12', c, 6)
    return b + ''.join(C(x, y, 5, c) for x, y in ((56, 3), (58, 10), (98, -8), (99, -1), (106, 8), (106, 15)))
def vulture(c='#2a1712'): return P(c, 'M-60 -8Q-34 -26 -8 -6Q0 -12 8 -6Q34 -26 60 -8Q36 -12 14 6Q0 14 -14 6Q-36 -12 -60 -8Z')
