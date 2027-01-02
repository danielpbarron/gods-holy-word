"""The QR code picture of holygods.org/tract/sinai/ in motion, scratched out of black. A heavy cloud is on the mountain, with lightnings; Yehvah comes down upon it in the fire,
"and his smoke went up like the smoke of a furnace. And the whole mountain trembled exceedingly!" (Exodus 19:16-18). Light and sparks go out from it over the whole picture,
lightning runs down beside the code, and below it the two tablets are written, stroke after stroke (31:18). On the mountain there is only fire, as on the tract. The title,
the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_sinai as d
from common import D, FPS, T0, TOP, card_with, defs, go, halo, left, shown, soft, use, wave
NAME, FILE = 'sinai', 'IMG_1918'        # Exodus 19:18
FIRE = (600, -330)


def smoke(cx, y0, y1, seed, spread, q0, q1, warm, step=.52, w=1.8):
    """The rolls of d.smoke(), one by one: where each is, how big, how far up, and its drawing around 0,0."""
    r = random.Random(seed); o = []; y = y0
    while y > y1:
        t = (y0 - y) / (y0 - y1); q = q0 + (q1 - q0) * t; m = 1 + int(3.2 * t ** .7 * spread * 2)
        for i in range(m + 1): o.append((y + r.uniform(-.3, .3) * q, cx + (i - m / 2) * q * 1.16 + r.uniform(-.25, .25) * q, q * r.uniform(.8, 1.14), t))
        y -= q * step
    return [(x, y, t, d.billow(0, 0, q, r, (d.HOT if r.random() < .3 else d.AMBER) if r.random() < warm * (1.5 - 2.4 * t) else d.WHITE if r.random() < .72 else d.GREY, 5 if q > 40 else 4, w)) for y, x, q, t in sorted(o)]
SMOKE = smoke(600, -370, -900, 5, 1, 44, 130, .7, w=2.6)
def flames(t):
    """The fire, as d.flames_() draws it; it comes down from above, and then blazes up."""
    down = go(t, .2, 4.2); H = 1.7 - .9 * down if down < 1 else .8 + 1.15 * math.sin(math.pi * min(1, go(t, 4.2, 12.8) * 1.25) ** .8) * (go(t, 4.2, 12.8) < .8) + .2 * go(t, 9.5, 12.8); H = 1 if t >= T0 else H; dy = -640 * (1 - down) ** 1.1
    if down <= 0: return ''
    r = random.Random(8); A = {d.AMBER: '', d.HOT: '', d.WHITE: ''}; w, h = 250, 190
    for i in range(240):
        u = r.gauss(0, .3); x = 600 + u * w; q = h * math.exp(-u * u * 3.4) * r.uniform(.25, 1); z = -318 + r.uniform(-.2, .12) * h; b = r.uniform(-.22, .22) * q; c = d.WHITE if abs(u) < .13 and r.random() < .6 else d.HOT if abs(u) < .3 and r.random() < .6 else d.AMBER
        m = H * (1 + .3 * wave(t, 5 + i % 4, i * .137)); s = 26 * wave(t, 4, .11 * (i % 9)) * (q / h)
        A[c] += f'M{x*1 if down == 1 else 600+u*w*(.55+.45*down):.1f} {z+dy:.1f}q{b+s*.3:.1f} {-q*.5*m:.1f} {u*w*.12+s:.1f} {-q*m:.1f}'
    return ''.join(d.S(c, v, 2.4) for c, v in A.items())
def rolling(t):
    k = go(t, 3.4, 12.8); a = max(0, t - T0); o = ''
    if k <= 0: return ''
    for i, (x, y, far, g) in enumerate(SMOKE):
        e = min(1, k * 1.5 - far * .5)
        if e > 0: e = 1 - (1 - e) ** 1.4; o += use(f'sm{i}', 600 + (x - 600) * e ** .7 + 5 * wave(t, 2, i * .21) * (a > 0), -350 + (y + 350) * e - 60 * a * (.4 + far), 0, max(.12, .25 + .75 * e) * (1 + .1 * a))
    return o
SP = random.Random(44); SPARKS = [(SP.uniform(.06, math.pi - .06) if SP.random() < .8 else SP.uniform(-math.pi, 0), SP.uniform(4, 7.6), SP.uniform(230, 420), SP.uniform(50, 190), SP.choice((d.AMBER, d.HOT, d.HOT, d.WHITE))) for _ in range(330)]
def sparks(t):
    """Light flying out from the fire, over everything, and gone before the still."""
    A = {}; z = shown(t)
    if t >= T0: return ''
    for a, s, v, n, c in SPARKS:
        p = (z - s) * v
        if 0 < p < 2700: A[c] = A.get(c, '') + f'M{FIRE[0]+p*math.cos(a):.0f} {FIRE[1]+p*math.sin(a):.0f}l{n*math.cos(a):.0f} {n*math.sin(a):.0f}'
    return ''.join(d.S(c, v, 3.4) for c, v in A.items())
def strike(i, t, a, b, y0, y1, stays=False):
    """Lightning that runs down from y0 to y1 between the a-th and the b-th frame."""
    k = go(t, a, b); z = shown(t); o = 1 if stays else max(0, 1 - max(0, z - b) / 2)
    return '' if k <= 0 or o <= 0 else f'<clipPath id="c{i}"><rect x="-300" y="{y0-60}" width="1800" height="{60+(y1-y0)*k:.0f}"/></clipPath><g clip-path="url(#c{i})" opacity="{o:.2f}"><use href="#{i}"/></g>'
def grown(x, y, s, name): return f'<g transform="translate({x} {y}) scale({s:.4f}) translate({-x} {-y})"><use href="#{name}"/></g>' if s > .02 else ''
def letters(n, t):
    """The strokes written so far; the newest are white with heat."""
    w = WRIT[n]; k = go(t, 4.5, 12.7) ** 1.1 * len(w) if t < T0 else len(w); new = '' if t >= T0 else ''.join(w[max(0, int(k) - 16):int(k)])
    return d.S(d.HOT, ''.join(w[:int(k)]) or 'M0 0', 3) + (d.S(d.WHITE, new, 6.5) if new else '')


def moving(t):
    z = shown(t); a = max(0, t - T0); fire = go(t, 3, 8); dim = .34 + .66 * soft(fire); big = 11 * go(t, 3.6, 5) * left(t, 8, 12.9, .8) + 5 * a * math.exp(-2 * a); quake = lambda n: f'translate({big*math.sin(z*2.3+n):.2f} {big*.55*math.sin(z*3.1+n*2):.2f})'
    cloud = '' if z > 9 else f'<g opacity="{.95 if z < 3 else max(0, 1 - (z - 3) / 5):.2f}">' + use('cloud', 26 * wave(t, 1, .2), -420 * go(t, 3, 9) ** 1.2) + '</g>'
    bolts = strike('b2', t, -38, -37, -720, -150) + strike('b3', t, -24, -23, -720, -150) + strike('b4', t, -12, -11, -720, -150) + strike('b2', t, 1, 2.4, -720, -150).replace('cb2', 'cb5') + strike('b3', t, 3, 4.4, -720, -150).replace('cb3', 'cb6') + strike('b0', t, 6, 8, -720, -100, True) + strike('b1', t, 7.4, 9.4, -720, -100, True)
    rise = left(t, .5, 11, 1.2); ray = go(t, 5, 12.8)
    return {'streaks': f'<g opacity="{min(1, .2+fire):.2f}">' + (grown(*FIRE, .12 + .88 * go(t, 4, 12.8) ** .8 + .1 * a, 'Streaks') if fire > 0 else '') + '</g>', 'smoke': cloud + rolling(t), 'bolts': bolts, 'mount': f'<g opacity="{dim:.3f}" transform="{quake(0)}"><use href="#Mount"/></g>', 'fire': f'<g transform="{quake(0)}">{flames(t)}</g>',
            'crowd': f'<g opacity="{dim:.3f}" transform="{quake(1.7)}"><use href="#Crowd"/></g>', 'mid': strike('m0', t, 5.4, 8.6, -40, 1560) + strike('m1', t, 7, 10.2, -40, 1560) + sparks(t), 'up': sparks(t), 'down': sparks(t),
            'rays': grown(600, 1830, .1 + .9 * ray + .12 * a, 'Hot') + grown(600, 1830, .1 + .9 * ray ** 1.3 + .2 * a, 'White'),
            'tab': f'<g opacity="{.5+.5*go(t,1,8):.2f}" transform="translate(0 {330*rise:.1f})">' + ''.join(f'<g transform="translate({x} 2060) rotate({r - 5*s*rise:.2f}) scale(1.86)"><use href="#Stone{n}"/>{letters(n, t)}</g>' for n, x, r, s in ((3, 432, -4, 1), (9, 770, 4, -1))) + '</g>'}


STONE, WRIT = {}, {}
for n in (3, 9): b = d.tablet(n); q = re.search(rf'<path fill="none" stroke="{d.HOT}"[^>]* d="([^"]+)"/>', b); STONE[n] = b.replace(q[0], ''); WRIT[n] = re.findall(r'M[^M]+', q[1])
def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'; m = d.math; lit = lambda x, y: max(.16, 1 - m.hypot(x - 600, (y + 330) * .9) / 760); hot = lambda x, y: max(0, .95 - m.hypot(x - 600, y + 330) / 230)
    b = defs(Streaks=d.rays_(600, -330, 150, 900, 300, 3, w=2.6), b0=d.bolt(250, -720, -170, 4, 10), b1=d.bolt(980, -720, -190, 9, 10), b2=d.bolt(110, -720, -220, 31, 11), b3=d.bolt(1090, -720, -230, 37, 11), b4=d.bolt(420, -720, -330, 52, 9), m0=d.bolt(70, -20, 1480, 61, 12), m1=d.bolt(1130, -20, 1480, 66, 12),
             Mount=d.mountain(((600, 640, 350), (60, 420, 170), (1150, 420, 170)), 20, -60, 1260, lit, 2, 1500, l=(14, 46), w=2.8, warm=hot), Crowd=d.crowd(14, 1.2, -40, 1260, 70, 21), Hot=d.rays_(600, 1830, 260, 1000, 420, 71, d.HOT, 2.8, 0, m.tau, .8), White=d.rays_(600, 1830, 270, 1000, 300, 73, d.WHITE, 2.4, 0, m.tau, .7),
             cloud=''.join(d.billow(x, y, q, random.Random(x + 99), (d.GREY, d.WHITE)[i % 3 == 1], 7, 2.6) for i, (x, y, q) in enumerate(((60, -640, 170), (1140, -650, 180), (340, -690, 190), (860, -680, 190), (210, -540, 130), (990, -545, 130), (600, -650, 200), (450, -520, 130), (750, -530, 130), (600, -440, 110)))), **{f'Stone{n}': s for n, s in STONE.items()}, **{f'sm{i}': q[3] for i, q in enumerate(SMOKE)})
    b += d.R(-60, -760, 1320, 3000, d.BLACK) + d.pane(-760, 16, ''.join(map(g, ('streaks', 'smoke', 'bolts', 'mount', 'fire', 'up', 'crowd')))) + d.pane(20, 1502, g('mid')) + d.pane(1500, 2240, g('rays') + g('down') + g('tab')) + d.S(d.WHITE, 'M-60 1504H1260M-60 18H1260', 4)
    return halo(card_with(tc.sinai, b), d.BLACK)
