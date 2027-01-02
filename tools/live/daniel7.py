"""The QR code picture of holygods.org/tract/daniel7/ in motion: "in my vision by night, and behold, the four winds of the heavens were stirring up the great sea. And four
great beasts came up from the sea" (Daniel 7:2-3). It is night, the winds blow in from both sides and behind the code, the sea stands high; then the beasts come up, one after
another in the order of the passage (7:4-7), and the colors with them. The title, the code, the address and the words never move."""
import math, random
import tract_codes as tc, tract_daniel7 as d
from tract_creatures import put
from common import D, FPS, T0, TOP, defs, go, halo, left, one_shape, shown, use, wave
NAME, FILE = 'daniel7', 'IMG_0703'        # Daniel 7:3
ROWS = [('w0', -130, 200, d.BLUE, d.SKY), ('w1', -84, 200, '#2f63a8', d.PARCH)] + [(f'w{i+2}', y, 320, c, k) for i, (y, c, k) in enumerate(((1900, d.BLUE, d.SKY), (1950, '#2f63a8', d.PARCH), (2000, '#17306a', d.SKY), (2050, d.BLUE, d.PARCH), (2100, '#2f63a8', d.SKY), (2150, '#17306a', d.PARCH), (2200, d.BLUE, d.SKY)))]
BEASTS = dict(Lion=(320, -76, 1.12, 1, 0, 8.6), Bear=(890, -76, 1.12, -1, 1.6, 10.2), Leopard=(300, 1960, 1.12, 1, 3.4, 11.8), Fourth=(906, 1960, 1.06, -1, 4.8, 12.8))
q = random.Random(7); GUSTS = [(y, g, s, k) for y, g, s, k in ((210, 1, .6, 1.5), (400, -1, 1.2, 1.9), (620, 1, 1.8, 2.1), (840, -1, 2.3, 2), (1040, 1, 2.9, 2.1), (1230, -1, 3.2, 1.8), (1400, 1, 3.6, 1.7), (520, 1, -24, 2), (980, -1, -21, 2), (1300, 1, -17, 1.8), (300, -1, -12, 1.8), (740, -1, -9, 2))]
NIGHT = lambda y, h, seed: d.R(-60, y, 1320, h, d.PLUM) + ''.join(d.star(r.uniform(-20, 1220), r.uniform(y + 20, y + h - 30), r.uniform(.6, 1.1)) for r in [random.Random(seed)] for _ in range(26))


def sky(t, name, sea, a, b):
    """The colors come up out of the sea over the night."""
    k = go(t, a, b) ** .8; return '' if k <= .01 else f'<g transform="translate(0 {sea*(1-k):.2f}) scale(1 {k:.4f})"><use href="#{name}"/></g>'
def winds(t):
    w = left(t, -4, 12.4, 1.15); a = max(0, t - T0); return ''.join(use('Wind', x - g * (880 * w + 300 * max(0, -.6 - (t - T0)) - 60 * a) + 12 * wave(t, 2, y * .01), y + 9 * wave(t, 3, x * .003), 0, 1.05, g) for x, y, g in ((250, -470, 1), (950, -470, -1), (230, -650, 1), (970, -650, -1)))
def gusts(t):
    """The winds on their way behind the title and the code."""
    z = shown(t); o = ''
    for y, g, s, k in GUSTS:
        x = -420 + 245 * (z - s) if s >= 0 else -420 + 150 * (z - s)
        if z > s and x < 1700 and t < T0: o += use('Wind', x if g > 0 else 1200 - x, y + 20 * math.sin(z * .6 + y), 0, k, g)
    return o
def beast(t, n):
    x, y, k, g, a, b = BEASTS[n]; w = left(t, a, b, 1.3); c = max(0, t - T0); i = list(BEASTS).index(n)
    return '' if w >= 1 else f'<g transform="translate({x - g*60*w + 7*wave(t,1,.2*i)*(c>0):.2f} {y + 372*w + 9*wave(t,2,.25*i)*(c>0) - 26*math.sin(math.pi*w):.2f}) rotate({-g*16*w + 1.6*wave(t,2,.3*i)*(c>0):.2f}) scale({k*g} {k})"><use href="#{n}"/></g>'
def row(t, i):
    """A row of waves, high at first, and blown along."""
    w = left(t, 0, 12.2, 1.1); a = t - T0; return use(f'w{i}', (1 if i % 2 else -1) * (250 * left(t, 0, 13, 1) + 330 * max(0, -.433 - a) - 70 * max(0, a)), -(150 - 10 * (i % 3)) * w - 26 * math.sin(shown(t) * .9 + i * 1.3) * min(1, w * 2) + 7 * wave(t, 2, i * .3) * (a > 0))
def moving(t):
    return {'sky': sky(t, 'Sky', -130, .8, 9.5), 'winds': winds(t), 'lion': beast(t, 'Lion'), 'bear': beast(t, 'Bear'), 'sea': row(t, 0) + row(t, 1), 'mid': gusts(t), 'sky2': sky(t, 'Sky2', 1900, 3, 11.5), 'leopard': beast(t, 'Leopard'), 'fourth': beast(t, 'Fourth'), 'sea2': ''.join(row(t, i) for i in range(2, 9))}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.daniel7()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:60]); b = b.replace(old, new)
    up, low = d.night(-760, (d.PLUM, d.VER, d.SAF), 180, -60, 1320, 4) + d.R(-60, -220, 1320, 200, d.SAF), d.night(1512, (d.VER, d.SAF, d.ROSE), 150, -60, 1320, 9)
    swap(up, NIGHT(-760, 760, 3) + g('sky')); swap(''.join(put(d.wind(), x, y, 1.05, e) for x, y, e in ((250, -470, 1), (950, -470, -1), (230, -650, 1), (970, -650, -1))), g('winds'))
    swap(put(d.lion(), 320, -76, 1.12), g('lion')); swap(put(d.bear(), 890, -76, 1.12, -1), g('bear')); swap(put(d.leopard(), 300, 1960, 1.12), g('leopard')); swap(put(d.fourth(), 906, 1960, 1.06, -1), g('fourth'))
    swap(''.join(d.waves(y, h, c, k, -60 - (30 if k == d.PARCH else 0), 1260) for _, y, h, c, k in ROWS[:2]), g('sea')); swap(''.join(d.waves(y, h, c, k, -60 - (30 if k == d.PARCH else 0), 1260) for _, y, h, c, k in ROWS[2:]), g('sea2'))
    panel = d.R(-60, -34, 1320, 1560, d.PLUM); swap(panel, panel + f'<svg x="-60" y="-34" width="1320" height="1546" viewBox="-60 -34 1320 1546">{g("mid")}</svg>'); swap(low, NIGHT(1512, 740, 5) + g('sky2'))
    return defs(Sky=up, Sky2=low, Wind=d.wind(), Lion=d.lion(), Bear=d.bear(), Leopard=d.leopard(), Fourth=d.fourth(), **{i: d.waves(y, h + 200, c, k, -60 - (30 if k == d.PARCH else 0) - 1200, 2460) for i, y, h, c, k in ROWS}) + halo(b, d.PLUM)
