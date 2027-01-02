"""The QR code picture of holygods.org/tract/jericho/ in motion. The seven priests come along the wall, which still stands high, and blow on the seven rams' horns; the sound
goes out in rings over the whole picture, "and the wall fell under itself" (Joshua 6:20): above the code its upper bricks break loose and come down behind the title and the
code, and below it a wall that stood whole falls into the heap of the published picture. The title, the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_jericho as d
from common import D, FPS, T0, TOP, card_with, go, halo, left, shown, use
NAME, FILE = 'jericho', 'IMG_0620'        # Joshua 6:20
U, V = 30, 34; HIGH = 7; EAR = (600, -130); SPEED = 265        # the size of the bricks above and below; how many courses more stand at first; where the sound comes from, and how far it goes in a frame
Q = random.Random(61)


def wall(o, n0, n1, n, h0, h1):
    """The bricks of d.zig() from the h0-th course to the h1-th, as (kind, x, y, shade), the far ones first."""
    b = []
    for k in range(n0, n1): b += [q for q in d.wall_x(k * n, -k * n, n, h1, Q, teeth=False) + d.wall_y(k * n + n - 1, -k * n - n + 1, n, h1, Q, teeth=False) if q[3] >= h0]
    return [(k, *o.p(x, y, z), s) for k, x, y, z, s in sorted(b, key=lambda q: (q[1] + q[2] + q[3] * .01, q[3]))]
heard = lambda x, y: math.hypot(x - EAR[0], y - EAR[1]) / SPEED + .6         # the frame in which the sound gets there
def falling(i, o, *a):
    """Bricks that will fall out of the picture: where each stands, when it goes, and how it turns."""
    return [(f'{i}{k}{s}', x, y, min(5, heard(x, y) + Q.uniform(.6, 2.6)), Q.uniform(-26, 26), Q.uniform(-60, 60), Q.random() < .42) for k, x, y, s in wall(o, *a) if -130 < x < 1330]
O = d.Iso(600 - 8 * U * d.C30, -390, U); LOOSE = falling('qa', O, -3, 4, 8, 8, 8 + HIGH)
def heap():
    """The published heap: kind, x, y and turn of every brick in it."""
    u = d.random.Random(8); b = ''.join(d.tumble('qb', [(x + u.uniform(-20, 20), y + u.uniform(-26, 26)) for x in range(-40, 1280, s)], u) for y, s in ((1600, 210), (1700, 170), (1800, 130), (1900, 96), (1980, 80), (2060, 74), (2140, 70)))
    return [(i, float(x), float(y), float(a)) for i, x, y, a in re.findall(r'href="#(\w+)" transform="translate\((\S+) (\S+)\) rotate\((\S+)\)"', b)]
def fate():
    """A whole wall for the lower scene, and what becomes of each of its bricks: one of the published heap, or it falls away below."""
    w = [list(q) + [None] for q in wall(d.Iso(600 - 7 * V * d.C30, 1742, V), -4, 5, 7, 0, 8)]
    for i, x, y, a in heap():
        near = min((q for q in w if q[0] == i[2] and q[4] is None), key=lambda q: abs(q[1] - x) * 1.3 + abs(q[2] - y + 130)); near[3] = int(i[3]); near[4] = (x, y, a + 360 * Q.choice((-1, 0, 1)) if a > 40 else a)
    return [(f'qb{k}{s}', x, y, heard(x, y) * .5 + 2.6 + Q.uniform(0, 1.6), Q.uniform(60, 190), end or (x + Q.uniform(-160, 160), 2420, Q.uniform(-400, 400))) for k, x, y, s, end in w if -160 < x < 1360]
LOW = fate()


def drop(t, part):
    z = shown(t); o = ''
    for i, x, y, s, vx, a, mid in LOOSE:
        q = z - s; u = q / (12.8 - s)
        if part == 'mid' and (not mid or u <= 0): continue
        Y = y if u <= 0 else y + (2330 - y) * (.16 * u + .84 * u * u)
        if (part == 'up' and Y > 90) or (part == 'mid' and not -90 < Y < 1600) or Y > 2300: continue
        o += use(i, x + vx * max(0, q), Y, a * max(0, q))
    return o
def sound(t):
    z = shown(t); o = ''
    for a in (-30, -28.8, -27.6, -15, -13.8, -12.6, 0, 1.15, 2.3, 3.45):
        r = (z - a - .4) * SPEED; k = 1 - r / 2700
        if 30 < r < 2700 and t < T0: o += f'<circle cx="{EAR[0]}" cy="{EAR[1]}" r="{r:.1f}" fill="none" stroke="#fdeccb" stroke-width="{9+26*k:.1f}" opacity="{(.75 if a >= 0 else .3)*k**.6*left(t, 11, 12.9, 1):.3f}"/>'
    return o
PUFFS = [(Q.uniform(-60, 1260), -205 + Q.gauss(0, 34), Q.uniform(34, 92), Q.uniform(2.5, 5.5)) for _ in range(46)]
def puffs(t):
    """Dust at the foot of the wall above: up, and gone again."""
    return '<g fill="#f6dcae">' + ''.join(f'<circle cx="{x:.0f}" cy="{y-70*k:.1f}" r="{r*(.3+1.1*k):.1f}" opacity="{.75*math.sin(math.pi*k):.3f}"/>' for x, y, r, s in PUFFS if 0 < (k := go(t, s, s + 7.4)) < 1) + '</g>'
CLOUD = [(lambda q: [(q.uniform(-60, 1260), 1800 + q.gauss(0, 60), q.uniform(24, 70)) for _ in range(50)])(d.random.Random(5))][0]
def moving(t):
    a = max(0, t - T0); w = left(t, -3, 12.4, 1.1); step = lambda i: -9 * abs(math.sin(math.pi * (shown(t) * .25 + i * .5))) * (w > 0); jolt = 7 * go(t, 1, 3) * left(t, 8, 12.9) * math.sin(shown(t) * 2.6)
    priests = ''.join(use('priest', 70 + i * 176 - 1150 * w, 2 + step(i) - 5 * abs(math.sin(math.tau * (a * 1.2 + i * .14))) * (a > 0), 0, 2.9) for i in range(7))
    k = go(t, 4.6, 12.6); swell = 1 + 1.5 * math.sin(math.pi * k); dust = d.dust([(x, y - 90 * math.sin(math.pi * k) - 40 * a, q * swell * min(1, k * 2) + 22 * a) for x, y, q in CLOUD], o=.55 - .12 * a) if k > 0 else ''
    low = ''
    for i, x, y, s, up, (X, Y, A) in LOW:
        j = go(t, s, 12.9); low += use(i, x + (X - x) * j, y + (Y - y) * j ** 1.15 - up * 4 * j * (1 - j) + 26 * (1 - math.exp(-3 * a)), A * j + 9 * a * (1 if A > 0 else -1))
    return {'wall': f'translate({jolt:.2f} {-abs(jolt)*.6:.2f})' and f'<g transform="translate({jolt:.2f} {-abs(jolt)*.6:.2f})"><use href="#Wall"/>{drop(t, "up")}</g>' + puffs(t), 'priests': priests, 'mid': drop(t, 'mid'), 'cloud': dust, 'low': low,
            'sound': sound(t), 'dawn': '' if (o := left(t, .5, 11.5, 1)) <= 0 else f'<rect x="-60" y="-760" width="1320" height="3000" fill="#5d5296" opacity="{.8*o:.3f}" style="mix-blend-mode:multiply"/>'}


def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'; r = d.random.Random(3)
    b = '<defs><g id="priest">' + d.guy(d.IVORY, 'horn') + '</g></defs>' + d.R(-60, -760, 1320, 3000, '#7c3f63')
    b += d.pane(-760, 16, d.lin('qs', ((0, '#53396b'), (.5, '#b0597a'), (1, '#fbd79c')), 0, -760, 0, -160) + d.R(-60, -760, 1320, 800, 'url(#qs)') + d.kinds(U, 'qa') + d.ground(-190, 40, 4, -60, 1260, n=60) + '<defs><g id="Wall">' + d.zig(O, 'qa', r, -3, 4, 8, 8) + '</g></defs>' + g('wall') + g('priests'))
    b += d.pane(1500, 2240, d.R(-60, 1500, 1320, 760, '#d98a72') + d.ground(1800, 2260, 6, -60, 1260, n=90) + d.kinds(V, 'qb') + g('cloud') + g('low'))
    b += d.R(-60, 8, 1320, 1496, '#5a2c50') + d.pane(8, 1504, g('mid')) + d.R(-60, 8, 1320, 10, '#fbd079') + d.R(-60, 1494, 1320, 10, '#fbd079') + g('dawn') + g('sound')
    return halo(card_with(tc.jericho, b), '#5a2c50')
