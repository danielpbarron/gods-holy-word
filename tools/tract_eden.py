"""The drawings of the tract design "Garden of Eden" (tools/tracts.py, and its QR code in tools/tract_codes.py), after Genesis 2-3, in the
manner of an old printed wallpaper: leaves, flowers and fruit on a dark ground. The tree of the knowledge of good and bad with the serpent in it (2:17,
3:1); the river with its four heads and the beasts that came to be named (2:10, 19); the light among the trees where they hid (3:8); the thorns and
thistles, and the serpent on its belly in the dust (3:14, 18); the tree of life (2:9); and the man and his woman sent out in their tunics of skin, with the
cherubs and the flaming turning sword behind them (3:21-24). The cherubs are those of Ezekiel 1 and 10, from
tract_ezekiel.py. Nakedness isn't drawn. What fruit it was isn't told, so it is like no fruit we know."""
import math, random, re
from tract_creatures import P, f, limb, put
from tract_wilderness import snake
NIGHT, DEEP, LEAF, FRESH, PALE, CREAM, GOLD, FRUIT, ROSE, BLUE = '#0c2a26', '#143f35', '#2f6b45', '#6f9a4a', '#a9c27a', '#f6ecd2', '#e3ab3f', '#c8352a', '#e08a7a', '#3f7f93'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda g, x, y, a=0, s=1., fl=1: f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({s*fl:.2f} {s:.2f})">{g}</g>'
U = lambda i, x, y, a, s, c: f'<use href="#{i}" color="{c}" transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})"/>'


def leaf(n, w):  # a plain leaf that points up from 0,0, with its vein
    return f'<path fill="currentColor" d="M0 0C{-w} {-n*.3:.0f} {-w*.8:.0f} {-n*.7:.0f} 0 {-n}C{w*.9:.0f} {-n*.66:.0f} {w} {-n*.28:.0f} 0 0Z"/>' + L(f'M0 -4V{-n*.8:.0f}' + ''.join(f'M0 {-n*t:.0f}l{-w*.5:.0f} {-n*.13:.0f}M0 {-n*t:.0f}l{w*.5:.0f} {-n*.13:.0f}' for t in (.2, .4, .58)), '#0c2a26', 1.3, 'opacity=".45"')
def acanthus():  # a long scrolling leaf, cut along its edge
    a = [(0, 0), (-14, -26), (-34, -30), (-22, -48), (-40, -62), (-22, -74), (-34, -96), (-12, -100), (-12, -124), (10, -122), (26, -142), (34, -118), (28, -96), (36, -78), (20, -66), (28, -46), (14, -38), (14, -16)]
    d = 'M0 0' + ''.join(f'Q{f((a[i][0]+a[i+1][0])/2+(-5 if i<9 else 5))} {f((a[i][1]+a[i+1][1])/2+4)} {a[i+1][0]} {a[i+1][1]}' for i in range(len(a) - 1)) + 'Z'
    return f'<path fill="currentColor" d="{d}"/>' + L('M0 -4C-6 -44 -6 -86 20 -130M-4 -34L-20 -44M-5 -58L-24 -68M-3 -82L-20 -94M-3 -48L14 -56M0 -78L20 -86', '#0c2a26', 2, 'opacity=".5"')
DEFS = f'<g id="lf">{leaf(34, 11)}</g><g id="lg">{leaf(58, 15)}</g><g id="ac">{acanthus()}</g><radialGradient id="lt"><stop stop-color="#fff7d0"/><stop offset=".35" stop-color="#ffe79a" stop-opacity=".75"/><stop offset="1" stop-color="#ffe79a" stop-opacity="0"/></radialGradient>'
DEFS += '<linearGradient id="gd"><stop stop-color="#a8741b"/><stop offset=".25" stop-color="#f3cf6a"/><stop offset=".45" stop-color="#fff2b8"/><stop offset=".7" stop-color="#d9a531"/><stop offset="1" stop-color="#8a5c12"/></linearGradient>'


def fruit(x, y, r, c=FRUIT, lit='#f0705a', calyx=GOLD): return L(f'M{f(x)} {f(y-r*1.9)}V{f(y-r*.8)}', '#3a2414', r * .18) + C(x, y, r, c) + f'<path fill="{lit}" opacity=".85" d="M{f(x-r*.62)} {f(y+r*.1)}Q{f(x-r*.6)} {f(y-r*.62)} {f(x-r*.05)} {f(y-r*.66)}Q{f(x-r*.4)} {f(y-r*.3)} {f(x-r*.62)} {f(y+r*.1)}Z"/>' + P(calyx, f'M{f(x-r*.42)} {f(y+r*.84)}L{f(x-r*.36)} {f(y+r*1.36)}L{f(x-r*.12)} {f(y+r*1.08)}L{f(x)} {f(y+r*1.46)}L{f(x+r*.12)} {f(y+r*1.08)}L{f(x+r*.36)} {f(y+r*1.36)}L{f(x+r*.42)} {f(y+r*.84)}Z')
def bloom(r, c, d, mid=GOLD, n=7):
    """An open flower."""
    o = lambda k, col, off: P(col, *[limb([(r * k * .16 * math.cos(a), r * k * .16 * math.sin(a), r * k * .1), (r * k * .62 * math.cos(a), r * k * .62 * math.sin(a), r * k * .3), (r * k * math.cos(a), r * k * math.sin(a), r * k * .08)], 2) for a in [math.tau * i / n + off for i in range(n)]])
    return o(1, d, 0) + o(.76, c, math.pi / n) + C(0, 0, r * .22, mid) + ''.join(C(r * .32 * math.cos(a), r * .32 * math.sin(a), r * .045, mid) for a in [math.tau * i / 9 for i in range(9)])
def bell(r, c, d): return P(d, f'M0 0C{-r*.9:.0f} {-r*.1:.0f} {-r*.8:.0f} {-r:.0f} {-r*.7:.0f} {-r*1.5:.0f}L{-r*.3:.0f} {-r*1.1:.0f}L0 {-r*1.7:.0f}L{r*.3:.0f} {-r*1.1:.0f}L{r*.7:.0f} {-r*1.5:.0f}C{r*.8:.0f} {-r:.0f} {r*.9:.0f} {-r*.1:.0f} 0 0Z') + P(c, f'M0 {-r*.1:.0f}C{-r*.5:.0f} {-r*.3:.0f} {-r*.4:.0f} {-r*.9:.0f} 0 {-r*1.5:.0f}C{r*.4:.0f} {-r*.9:.0f} {r*.5:.0f} {-r*.3:.0f} 0 {-r*.1:.0f}Z')


def tree(seed, bark='#5a3a22', lit='#8a5f38', leaves=(LEAF, '#3f7d4b', FRESH, PALE), fr=None, n=9, H=420, W=250, dark='#0a211e', full=1.):
    """A tree with its boughs in scrolls, foot at y 0."""
    r = random.Random(seed); b = P(dark, *[limb([(x, y, k), (x + 8, y - 4, k)], 2) for x, y, k in [(W * .78 * math.cos(a) * q, -H * .66 + H * .27 * math.sin(a) * q, H * .13) for q in (.95, .5) for a in [math.tau * i / 12 for i in range(12)]]]).replace('/>', ' opacity=".55"/>')
    boughs = []; tips = []
    for i in range(n):
        t = i / (n - 1) * 2 - 1; ex, ey = W * t * (.95 if abs(t) > .3 else 1.4), -H * (.98 - .52 * abs(t) ** 1.7); sx, sy = t * 9, -H * (.40 + .06 * (1 - abs(t))); k = 1 if t >= 0 else -1
        q = [(sx, sy, 10 - 3 * abs(t)), (sx + (ex - sx) * .3, sy + (ey - sy) * .55, 7), (sx + (ex - sx) * .72, sy + (ey - sy) * .95, 4.5), (ex, ey + 8, 3), (ex + k * 16, ey + 30, 2), (ex + k * 2, ey + 40, 1)]; boughs.append(limb(q)); tips.append(q)
    b += P(bark, limb([(-46, 6, 5), (-22, -10, 11), (-6, -50, 21), (3, -H * .25, 17), (-2, -H * .45, 15)]), limb([(46, 8, 5), (22, -8, 10), (8, -46, 16), (2, -90, 12)]), limb([(4, 10, 6), (2, -20, 16), (0, -60, 14)])) + ''.join(P(bark, d) for d in boughs) + L(f'M-10 -30Q-14 -{H*.2:.0f} -6 -{H*.4:.0f}M6 -20Q2 -{H*.18:.0f} 8 -{H*.38:.0f}', lit, 4)
    fruits = ''
    for q in tips:
        for j in range(len(q) - 2):
            (x0, y0, _), (x1, y1, _) = q[j], q[j + 1]
            for m in range(5 if j else 2):
                t = (m + .5) / (5 if j else 2); x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; a = math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90
                for s in (-1, 1): b += U(r.choice(('lf', 'lg', 'lf')), x, y, a + s * r.uniform(38, 74), r.uniform(.8, 1.25) * full, r.choice(leaves))
        x, y, _ = q[3]; b += ''.join(U('lg', x, y, r.uniform(0, 360), r.uniform(.7, 1) * full, r.choice(leaves)) for _ in range(5))
        if fr: fruits += fruit(x, y + 34, r.uniform(12, 15), *fr) + (fruit(q[2][0] + r.uniform(-12, 12), q[2][1] + 30, r.uniform(11, 14), *fr) if r.random() < .75 else '')
    return b + fruits
def undergrowth(seed, y, x0=-900, x1=1800, s=1., cs=(LEAF, '#3f7d4b', FRESH), flowers=True, step=46):
    """Leaves and flowers along the ground."""
    r = random.Random(seed); b = ''; x = x0
    while x < x1:
        k = r.random(); X, Y = round(x), round(y + r.uniform(-6, 10) * s)
        if k < .4: b += U('ac', X, Y + 20 * s, r.uniform(-34, 34), r.uniform(.55, .85) * s, r.choice(cs))
        else: b += ''.join(U('lg', X, Y + 8 * s, a + r.uniform(-8, 8), r.uniform(.8, 1.2) * s, r.choice(cs)) for a in (-56, -26, 4, 32, 60))
        if flowers and r.random() < .55:
            h = r.uniform(44, 82) * s; w = r.uniform(-14, 14); c, d = r.choice(((CREAM, '#d9c79a'), (ROSE, '#b5503f'), (GOLD, '#b0741c'), ('#8fc0cc', BLUE))); b += L(f'M{X} {Y+10}Q{X-w:.0f} {Y-h*.5:.0f} {X+w:.0f} {Y-h:.0f}', FRESH, 3 * s) + G(bloom(17, c, d) if r.random() < .6 else bell(15, c, d), X + w, Y - h, r.uniform(-14, 14), s)
        x += step * s * r.uniform(.7, 1.3)
    return b
def serpent(k=1.):
    """Wound on the tree, its head put forward to speak; made to go over tree() at its foot 0,0."""
    pts = [(38, -34), (6, -44), (-26, -56), (-2, -78), (28, -92), (4, -112), (-24, -126), (-2, -148), (26, -160), (10, -182), (-26, -196), (-62, -190), (-84, -166), (-108, -160)]
    return snake(pts, '#d9c23a', '#1d3b2a', 10 * k, FRUIT)


def river(c=BLUE, lit='#a8d3d6'):
    """The river that went out from Eden and became four heads; 900 wide, from y 0 to 200."""
    ends = (-520, 130, 700, 1420); w = 20; o = [limb([(450, -8, 9), (452, 34, 15), (450, 62, 20), (450 + (x - 450) * .34, 104, 20), (450 + (x - 450) * .72, 150, 26), (x, 214, 40)]) for x in ends]
    return P('#1d4a52', *[limb([(450, -8, 13), (452, 34, 20), (450, 62, 26), (450 + (x - 450) * .34, 104, 26), (450 + (x - 450) * .72, 150, 33), (x, 214, 48)]) for x in ends]) + ''.join(P(c, d) for d in o) + L(''.join(f'M{450+(x-450)*t-12-26*t:.0f} {104+(t-.34)*122+o:.0f}q{7+9*t:.0f} -7 {14+18*t:.0f} 0t{14+18*t:.0f} 0' for x in ends for t, o in ((.2, 2), (.42, -6), (.5, 8), (.64, -4), (.74, 10), (.88, 0), (.97, 14))) + 'M444 8q4 -4 8 0t8 0M440 30q5 -4 10 0t10 0M438 56q6 -5 12 0t12 0', lit, 3)
def bramble(seed, x0, x1, y, c='#5a3a22', lit='#8a6238', up=90, w=7):
    """Thorns: long bent canes with hooks on them."""
    r = random.Random(seed); b = ''; x = x0
    while x < x1:
        n = r.uniform(170, 300); h = up * r.uniform(.6, 1.2); p = [(x, y + 20), (x + n * .2, y - h * .8), (x + n * .55, y - h), (x + n * .85, y - h * .3), (x + n, y + 24)]; q = [(a, k, w * (1, .9, .8, .6, .4)[i]) for i, (a, k) in enumerate(p)]; b += P(c, limb(q))
        d = ''
        for i in range(1, 16):
            t = i / 16 * 4; j = int(t); u = t - j; a, k = p[j], p[j + 1]; X, Y = a[0] + (k[0] - a[0]) * u, a[1] + (k[1] - a[1]) * u - math.sin(math.pi * u) * h * .06 * (1 if j in (1, 2) else 0); g = math.atan2(k[1] - a[1], k[0] - a[0]); s = 1 if i % 2 else -1; nx, ny = -math.sin(g) * s, math.cos(g) * s; z = r.uniform(12, 18)
            d += f'M{X-5*math.cos(g):.0f} {Y-5*math.sin(g):.0f}L{X+nx*z+6*math.cos(g):.0f} {Y+ny*z+6*math.sin(g):.0f}L{X+5*math.cos(g):.0f} {Y+5*math.sin(g):.0f}Z'
        b += P(c, d); x += n * r.uniform(.45, .7)
    return b
def thistle(h=120, c='#8a4a7a', g='#5f6b3a'):
    b = P(g, limb([(0, 4, 4), (3, -h * .5, 3), (0, -h, 3)]))
    for y, k in ((-h * .2, 1), (-h * .38, -1), (-h * .56, 1)): b += P(g, f'M0 {y:.0f}L{k*16} {y-16:.0f}L{k*18} {y-6:.0f}L{k*34} {y-20:.0f}L{k*34} {y-6:.0f}L{k*52} {y-12:.0f}L{k*34} {y+6:.0f}L{k*24} {y+2:.0f}L{k*12} {y+10:.0f}Z')
    b += P(c, *[f'M{-4+i*.5} {-h-14:.0f}L{(i-4)*6} {-h-44+abs(i-4)*3:.0f}L{4+i*.5} {-h-14:.0f}Z' for i in range(9)]) + f'<ellipse cx="0" cy="{-h-8:.0f}" rx="14" ry="13" fill="{g}"/>' + L(f'M-10 {-h-12:.0f}L-16 {-h-18:.0f}M10 {-h-12:.0f}L16 {-h-18:.0f}M-12 {-h-4:.0f}L-19 {-h-6:.0f}M12 {-h-4:.0f}L19 {-h-6:.0f}M-7 {-h-6:.0f}L7 {-h-12:.0f}M-7 {-h:.0f}L7 {-h-6:.0f}', '#c9c08a', 2)
    return b
def flaming_sword():
    """The flaming sword that turned every way; middle of the blade at 0,0, 300 high."""
    b = C(0, 0, 170, 'url(#lt)'); r = random.Random(5)
    for c, k in (('#c9331a', 1), ('#f08a2c', .74), ('#ffd35c', .5)): b += P(c, *[limb([(s * 6 * k, y, 13 * k), (s * (24 + 8 * math.sin(y)) * k, y - 22, 10 * k), (s * (34 + 10 * math.cos(y)) * k, y - 58 * k, .8)], 3) for y in range(100, -110, -26) for s in (-1, 1)], limb([(0, -100, 14 * k), (3, -140, 9 * k), (-3, -186 * k, .8)]))
    b += P('#fff8e0', 'M0 -140L11 -112L9 92H-9L-11 -112Z') + L('M0 -116V84', '#e3ab3f', 2.4) + P(GOLD, limb([(-44, 98, 6), (-22, 92, 6), (0, 94, 8), (22, 92, 6), (44, 98, 6)])) + P('#7a4a1c', 'M-6 98H6V136H-6Z') + C(0, 143, 9, GOLD)
    return b + ''.join(L(f'M{152*k*math.cos(a):.0f} {152*math.sin(a):.0f}A152 152 0 0 {1 if k>0 else 0} {152*k*math.cos(a+.7):.0f} {152*math.sin(a+.7):.0f}', '#ffb52e', 5, 'opacity=".7" stroke-dasharray="40 12 14 12"') for a in (-1.2, .4) for k in (1, -1))


def tile(leaf1, leaf2, stem, flower=None, thorns=False, size=260, vein='#0c2a26'):
    """One square of wallpaper, as the inside of an SVG that repeats every way."""
    r = random.Random(7); o = ''
    if thorns: item = lambda x, y, m: L(f'M{x-60*m} {y+70}Q{x-50*m} {y-20} {x} {y}T{x+64*m} {y-72}', stem, 6) + P(stem, *[f'M{x+a*m-4} {y+b}l{c*m} {d}l{8} 0Z' for a, b, c, d in ((-54, 40, -14, -10), (-44, 4, -8, -16), (-16, -4, 10, 14), (12, -8, -8, -16), (38, -26, 16, 6), (54, -50, -14, -6))]) + ''.join(G(leaf(26, 8).replace('currentColor', leaf1), x + a * m, y + b, c * m) for a, b, c in ((-30, -8, -40), (24, -14, 140), (56, -56, 40)))
    else: item = lambda x, y, m: L(f'M{x-66*m} {y+66}C{x-60*m} {y-10} {x-10*m} {y+30} {x} {y-6}S{x+50*m} {y-60} {x+70*m} {y-66}', stem, 4) + G(acanthus().replace('currentColor', leaf1), x - 34 * m, y + 18, -52 * m, .62, m) + G(acanthus().replace('currentColor', leaf2), x + 14 * m, y - 20, 118 * m, .56, m) + ''.join(G(leaf(34, 11).replace('currentColor', c), x + a * m, y + b, t * m) for a, b, t, c in ((-56, 28, -70, leaf2), (-46, 14, 30, leaf1), (40, -46, 10, leaf1), (52, -58, 120, leaf2))) + (G(bloom(21, *flower), x + 2 * m, y + 2) if flower else '')
    for bx, by, m in ((size / 4, size / 4, 1), (size * 3 / 4, size * 3 / 4, -1)):
        for dx in (-size, 0, size):
            for dy in (-size, 0, size):
                if -105 < bx + dx < size + 105 and -105 < by + dy < size + 105: o += item(round(bx + dx), round(by + dy), m)
    return o.replace('#0c2a26', vein)
def paper(*a, size=260, **k):  # the same, as a CSS background
    g = re.sub(r'\d+\.\d+', lambda m: str(round(float(m[0]))), tile(*a, size=size, **k)); return "url(\"data:image/svg+xml," + f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}'>{g}</svg>".replace('"', "'").replace('<', '%3C').replace('>', '%3E').replace('#', '%23') + '")'
