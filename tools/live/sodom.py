"""The QR code picture of holygods.org/tract/sodom/ in motion: the fire and brimstone falls (Genesis 19:24) and the flames burn.
Everything stands exactly as in the published picture at T0, the moment of the still; the motion repeats with the clip. The title,
the code, the address and the words never move. Used by make.py beside it; needs the site repo's tools/ on the path."""
import math, random, re
import tract_codes as tc, tract_sodom as so
from tract_creatures import P, limb, f
from common import D, T0, TOP, one_shape, swap, wave
NAME, FILE = 'sodom', 'IMG_1924'         # Genesis 19:24
LIFT = 128                               # the ground, the pillar of salt and the three who walk away come up by this much, or a phone cuts them off
LOW = ((2, 1792, 262, so.RED, 90), (5, 1812, 176, so.ORANGE, 80), (6, 1838, 104, so.SULFUR, 66))       # the flames before them, lower to match
A = 2.15; UX, UY = math.cos(A), -math.sin(A); VX, VY = -UY, UX      # the tails point this way; the fall goes the other


def comet(n, s, seed, t):
    """tract_sodom.comet() at 0,0, its tail licking and its stone turning."""
    r = random.Random(seed); q = random.Random(seed * 77 + 5); o = ''
    for c, w, l in ((so.RED, 1.25, 1), (so.ORANGE, .92, .82), (so.SULFUR, .6, .6)):
        d = []
        for k in (-1, 0, 1):
            a, b, e = (q.choice((5, 6, 7, 8)), q.random()), (q.choice((7, 8, 9, 10)), q.random()), (q.choice((6, 7, 8)), q.random())
            side = .22 * wave(t, *a); tip = .5 * wave(t, *b); L = n * l * (1 - abs(k) * .3) * (1 + .07 * wave(t, *e))
            d.append(limb([(0, 0, s * w), (UX * n * l * .3 + VX * s * (k * .5 + side), UY * n * l * .3 + VY * s * (k * .5 + side), s * w * .62),
                           (UX * L + VX * s * (k * 1.1 + tip), UY * L + VY * s * (k * 1.1 + tip), .6)], 3))
        o += P(c, *d)
    p = [(s * .62 * r.uniform(.8, 1.1) * math.cos(u), s * .62 * r.uniform(.8, 1.1) * math.sin(u)) for u in [math.tau * i / 8 for i in range(8)]]
    turn = (1, 2, -1, -2)[seed % 4] * 360 * (t - T0) / D
    return o + f'<g transform="rotate({turn:.1f})">' + P(so.INK, 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in p) + 'Z') + P('#5a1a10', f'M{f(-s*.3)} {f(-s*.25)}L{f(s*.1)} {f(-s*.35)}L{f(-s*.05)} {f(s*.05)}Z') + '</g>'


def seen(x, y, n, s, box=(5, -700, 1195, 2100)):
    """Whether any of a comet with its stone at x, y shows in the picture."""
    x1, y1 = x + UX * n * 1.1, y + UY * n * 1.1; m = s * 1.9
    return max(x, x1) + m > box[0] and min(x, x1) - m < box[2] and max(y, y1) + m > box[1] and min(y, y1) - m < box[3]


def sky():
    """Every comet: where it is at T0 (x, y), its tail, its size, its seed, and how far it falls in one clip. First the 34 of the
    picture; then those that stand outside it at T0 and come in before or after, as many to the same space."""
    r = random.Random(7); out = []; z = random.Random(41)
    for i in range(34):
        x, y, s = r.uniform(0, 1250), r.uniform(-620, 1500), r.uniform(16, 32); out.append([round(x), round(y), round(s * r.uniform(9, 14)), round(s, 1), i])
    i = 34
    while len(out) < 34 + 86:
        side, along, s = z.uniform(-1190, 1430), z.uniform(-2000, 2000), z.uniform(16, 32); n = round(s * z.uniform(9, 14))
        x, y = 600 + (side - 120) * UY * -1 - UX * along, 700 + (side - 120) * UX - UY * along      # across the fall, then along it
        if not seen(x, y, n, s): out.append([x, y, n, s, i]); i += 1
    for c in out:
        while True:
            fall = z.uniform(2800, 4300)
            if not any(seen(c[0] - UX * fall * k, c[1] - UY * fall * k, c[2], c[3]) for k in (-1, 1)): break
        c.append(fall)
    return out
SKY = sky()


def hail(t):
    o = ''
    for x, y, n, s, seed, fall in SKY:
        for k in (-1, 0, 1):
            d = fall * ((t - T0) / D + k); X, Y = x - UX * d, y - UY * d
            if seen(X, Y, n, s): o += f'<g transform="translate({X:.2f} {Y:.2f})">{comet(n, s, seed, t)}</g>'
    return o


def flames(seed, y, h, c, t, x0=-60, x1=1260, step=54):
    """tract_sodom.flames(), each tongue rising and swaying; the sway climbs from its foot to its tip."""
    r = random.Random(seed); q = random.Random(seed * 131 + round(h)); d = []; x = x0
    while x < x1:
        k = h * r.uniform(.45, 1.1); w = step * r.uniform(.4, .62); lean = r.uniform(-.4, .9)
        n1, n2, p1, p2 = q.choice((4, 5, 6)), q.choice((7, 8, 9)), q.random(), q.random()
        k *= 1 + .1 * wave(t, n1, p1) + .05 * wave(t, n2, p2); sway = lambda lag: wave(t, n1, p2 - lag) * .7 + wave(t, n2, p1 - lag) * .3
        d.append(limb([(x, y + 14, w), (x - w * .3 + w * .16 * sway(0), y - k * .35, w * .72), (x + w * .5 + w * .34 * sway(.14), y - k * .72, w * .34), (x + w * lean + w * .62 * sway(.3), y - k, .6)], 3))
        x += step * r.uniform(.6, 1)
    return P(c, *d, f'M{x0} {y}H{x1}V{y+300}H{x0}Z')


STARS = ((-44, -120), (44, -138), (52, -60), (-50, -62))      # the glints on the pillar of salt
star = lambda x, y, k: so.L(f'M{x-6*k:.2f} {y}H{x+6*k:.2f}M{x} {y-6*k:.2f}V{y+6*k:.2f}', '#ffffff', 2)
def glints(t):
    return f'<g transform="translate(300 {2010-LIFT}) scale(1.35)">' + ''.join(star(x, y, max(.15, 1 + .55 * wave(t, (2, 3, 4, 3)[i], (.1, .45, .7, .9)[i]))) for i, (x, y) in enumerate(STARS)) + '</g>'


def moving(t):
    """What moves, by the id of its group."""
    return {'hail': hail(t), 'top': flames(2, -110, 170, so.RED, t, step=80) + flames(5, -90, 110, so.ORANGE, t, step=70) + flames(6, -70, 60, so.SULFUR, t, step=56),
            'low': ''.join(flames(s, y, h, c, t, step=st) for s, y, h, c, st in LOW), 'glints': glints(t)}


def still_parts():
    """The published picture with its comets, flames and glints taken out and empty groups in their places."""
    tc.load(tc.address(NAME)); b = one_shape(tc.sodom())
    fl = lambda *v: ''.join(so.flames(s, y, h, c, -60, 1260, st) for s, y, h, c, st in v)
    b = swap(b, so.hail(7, 34, -620, 1500, 0, 1250, s0=16, s1=32), 'hail')
    b = swap(b, fl((2, -110, 170, so.RED, 80), (5, -90, 110, so.ORANGE, 70), (6, -70, 60, so.SULFUR, 56)), 'top')
    b = swap(b, fl((2, 1880, 300, so.RED, 90), (5, 1900, 200, so.ORANGE, 80), (6, 1930, 120, so.SULFUR, 66)), 'low')
    stars = ''.join(so.L(f'M{x-6} {y}H{x+6}M{x} {y-6}V{y+6}', '#ffffff', 2) for x, y in STARS); salt = so.salt(); assert salt.endswith(stars)
    ground = '<path d="M-20 2200V2010Q300 1950 640 1990T1220 1940V2200Z" fill="#0d0606"/>'; words = '<g transform="rotate(-1.2 600 1330) skewX(-5)">'
    i, k = b.index(ground), b.index(words); assert b.count(ground) == b.count(words) == 1 and i < k
    return b[:i] + f'<g transform="translate(0 {-LIFT})">' + b[i:k].replace(stars, '') + '</g><g id="glints"></g>' + b[k:]
