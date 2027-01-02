"""The QR code picture of holygods.org/tract/serpent/ in motion, woven anew thread by thread for every frame. It is dark in the camp, the fiery snakes crawl, and the bitten
lie on the ground. The serpent of bronze is lifted up (Numbers 21:8-9; John 3:14), light goes out from it in diamonds over the whole rug, and those who were bitten stand up
and live. The title, the code, the address and the words never move."""
import math
import tract_codes as tc, tract_serpent as d
from common import D, FPS, T0, TOP, card_with, go, halo, left, shown
NAME, FILE = 'serpent', 'IMG_2109'        # Numbers 21:9
MID = (600, -350)        # the middle of the diamonds, where the light comes from
def night(c): r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5)); return '#%02x%02x%02x' % (round(r * .42), round(g * .45), round(b * .62))
for c in 'rkwgbvnozsy': d.KEY['-' + c] = night(d.KEY[c])
d.KEY['+'] = '#ffefb0'
DOWN = [''.join(d.MAN[len(d.MAN) - 1 - b][a] for b in range(len(d.MAN))) for a in range(11)][::-1]        # a man lying on the ground


def band(q):
    """The published diamonds by their distance from the middle, and more of them past the edge."""
    if q <= 58: return 'y' if q <= 14 else 'k' if q <= 28 else 'w' if q <= 30 else 'g' if q <= 38 else 'b' if q <= 46 else 'w' if q <= 48 else 'k' if q <= 50 else 'r'
    q = (q - 59) % 30; return 'w' if q < 2 else 'g' if q < 10 else 'b' if q < 18 else 'w' if q < 20 else 'k' if q < 22 else 'r'
def front(t): return -40 if shown(t) < 1.3 else 2500 * go(t, 1.3, 11.4)        # how far the light has come, in the picture's own measure
def lit(L, t):
    """Night on all that the light hasn't reached, and a bright edge where it is just now."""
    f = front(t)
    if f > 2490: return L
    for j, row in enumerate(L.g):
        y = abs(L.y0 + (j + .5) * L.u - MID[1])
        for i, c in enumerate(row):
            q = abs(L.x0 + (i + .5) * L.u - MID[0]) + y - f
            if q > 0: row[i] = '-' + c
            elif q > -58: row[i] = '+' if q > -34 else 'w'
    return L
def snake(L, i, j, c, flip, m, n=4, c2='w', period=14, amp=5, fat=2):
    """d.snake(), m threads back on its way: the track stays, and the snake goes along it."""
    s = -1 if flip else 1; mid = j - amp - fat; h = period // 2; q = [(a, mid + round(amp * (2 * (min(a % period, period - a % period)) / h - 1))) for a in range(-m, n * period + 1 - m)]
    for a, b in q: [L.put(i + s * a, b + e, 'k') for e in range(-fat - 1, fat + 2)]
    for a, b in q: [L.put(i + s * a, b + e, c) for e in range(-fat, fat + 1)]
    for a, b in q[2:-2]: L.put(i + s * a, b, c2 if a % 4 < 2 else c)
    x, y = i + s * q[-1][0], q[-1][1]
    for e in range(-4, 5): [L.put(x + s * a, y + e, 'k') for a in range(0, 9 - abs(e))]
    for e in range(-3, 4): [L.put(x + s * a, y + e, c) for a in range(0, 7 - abs(e))]
    L.put(x + s * 2, y - 1, c2)
    if m % 3 != 1: [L.put(x + s * a, y, 'k') for a in range(8, 11)]; [L.put(x + s * 11, y + e, 'k') for e in (-1, 1)]; [L.put(x + s * 12, y + e, 'k') for e in (-2, 2)]


def moving(t):
    z = shown(t); a = max(0, t - T0); flow = 4.2 * (13 - z) if 0 <= z < 13 else 54.6 - 1.1 * z if z < 0 else 7 * math.sin(math.tau * a / 1.5); run = round(2.2 * max(0, 13 - z) - 22 * a)
    plain = 90 * go(t, 5, 12.6)        # the red ground comes after the last of the diamonds
    T = d.Loom(-60, 1260, -760, 20, 13, 'r'); c, _ = T.at(600, 0)
    for j in range(T.h):
        for i in range(T.w): e = abs(i - c) + abs(j - 31); q = max(0, e + round(flow)); T.g[j][i] = 'r' if q > 58 and e < plain else band(q)
    up = round(60 * left(t, -.5, 8.5, 1.15)); d.pole(T, c, 7 + up, 58 + up, 8, 3, 12)
    for i, q, s in ((-42, 'b', 7), (-28, 'o', 5.6), (28, 'v', 6.3), (42, 'g', 7.7)):
        if z >= s: d.person_(T, c + i, 56, q, True)
        else: T.figure(c + i + (4 if i < 0 else -4), 58, DOWN, i > 0, {'c': q})
    M = d.Loom(-60, 1260, 20, 1510, 12, 'k'); v = round(3.1 * max(0, 13 - z) - 30 * a); cs = ('wrrg', 'wbbg', 'wvvg', 'woog', 'wrrg', 'wbbg')
    for i in (6, 104):
        for m in range(-4, 24):
            j = 20 + 13 * m - v
            for n, q in enumerate(cs[m % 6]): [M.put(i + x, j + y, q) for y in range(n - 6, 7 - n) for x in range(-(6 - n - abs(y)), 7 - n - abs(y)) if 14 <= j + y <= 91]
    M.band(0, ['wwwgggwwwooo'], run); M.band(123, ['wwwgggwwwooo'], -run)
    U = d.Loom(-60, 1260, 1510, 2240, 13, 'g'); c, _ = U.at(600, 0); U.band(0, d.TOOTH, 6 - run); m = round(-100 * t / .95 if t < .95 else 96 * left(t, -3, 12.6, 1.05) - 26 * a)        # once out of the picture, and then in again
    for i, j, q, f in ((-32, 26, 'r', False), (30, 41, 'b', True), (-32, 56, 'v', False)): snake(U, c + i, j, q, f, m)
    return {'up': lit(T, t).svg('qa'), 'mid': lit(M, t).svg('qb'), 'low': lit(U, t).svg('qc')}


def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'
    return halo(card_with(tc.serpent, d.pane(-760, 20, g('up')) + d.pane(20, 1512, g('mid')) + d.pane(1510, 2240, g('low'))), d.DARK)
