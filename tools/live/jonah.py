"""The QR code picture of holygods.org/tract/jonah/ in motion. The storm is over the whole chart (Jonah 1:4, 11; 2:3), the ship pitches, and the man is hurled out of
her; then "the sea ceased from its raging" (1:15): the waves go down behind the title and the code, and out of the deep comes the great fish that Yehvah had
appointed to swallow him (1:17). The title, the code, the address and the words never move."""
import math, random
import tract_codes as tc, tract_jonah as d
from common import D, FPS, T0, TOP, card_with, defs, go, left, shown, use, wave
NAME, FILE = 'jonah', 'IMG_0117'        # Jonah 1:17
ROWS = (('r1', -330, 1.5, '#c4d5bd', 4), ('r2', -160, 1.6, d.SEA, 5), ('r3', -40, 1.5, '#8fb5a6', 6))       # the published rows of waves: y, size, color, seed
FLOOD = (('f1', 0, 1.9, d.SEA, 11), ('f2', 250, 2.2, '#8fb5a6', 12), ('f3', 540, 2.5, '#7ba79b', 13), ('f4', 860, 2.8, d.DEEP, 14), ('f5', 1210, 3, '#5f8e86', 15))


def row(i, y, k, c, seed, low=700):
    """jn.storm()'s row of waves as published, and more of them past both edges, so that it can roll."""
    st = int(150 * k); b = d.storm(i + 'w', y, k, c, -80, 1280, seed, low=y + 60); b, n = b[b.index('</defs>') + 7:], b[:b.index('</defs>') + 7]; b = b[b.index('<use'):]; last = [*range(-140, 1280, st)][-1]; r = random.Random(seed + 50)
    more = lambda xs: ''.join(f'<use href="#{i}w" transform="translate({x+r.uniform(-14,14):.1f} {y+r.uniform(-9,9):.1f}) scale({k*r.uniform(.86,1.14):.2f})"/>' for x in xs)
    return n + f'<rect x="-2600" y="{y+26*k:.1f}" width="5200" height="{low-y:.1f}" fill="{c}"/>' + more(range(-140 - st * 7, -140, st)) + b + more(range(last + st, last + st * 5, st))


def sea(t):
    """The flood over the chart, going down."""
    z = -130 + 1760 * (1 - left(t, 1, 11.6, 1.1)); return '' if z > 1560 else ''.join(use(i, -(150 + 110 * n) * left(t, 0, 12) + wave(t, 1, .2 * n) * 40 - 60 * max(0, T0 - .43 - t) * (n + 1), z + 26 * wave(t, 2, n * .31)) for n, (i, *_) in enumerate(FLOOD))
def man(t):
    """Jonah, hurled out of the ship, and down into the sea."""
    k = go(t, .6, 13); a = t - T0
    if k <= 0: return ''
    if a > 0: return use('Man', 1010 + 90 * a, -190 + 420 * a + 500 * a * a, 60 + 150 * a, 1.5) if a < .7 else ''
    return use('Man', 560 + 450 * k, -470 - 560 * k + 840 * k * k, 60 - 330 * (1 - k), 1.15 + .35 * k)
def moving(t):
    w = left(t, 0, 12.4); a = t - T0; ago = max(0, -.43 - a); calm = math.exp(-max(0, a) * 1.3)      # the storm goes on before; after the still it lies down
    roll = lambda A, n, ph, h: (-A * w - 260 * ago + 30 * max(0, a) + 14 * wave(t, n, ph), h * wave(t, 2, ph) * calm + .5 * h * w)
    ship = (-150 * w + 24 * wave(t, 2, .1), 84 * math.sin(math.tau * (1 - w)) + 22 * wave(t, 2, .6) * calm, 34 * w * math.cos(3.2 * (1 - w)) - 7 * wave(t, 3, .3) * calm)
    fish = left(t, .6, 12.6, 1.15)
    return {'clouds': use('cl', -620 * w - 300 * ago + 70 * max(0, a)), 'blast': use('bl', -900 * w, 0) + use('bl', -900 * w - 640, 120) + use('bl', 700 - 900 * w, 60),
            's1': use('r1', *roll(300, 1, .1, 24)), 'ship': f'<g transform="translate({560+ship[0]:.2f} {-270+ship[1]:.2f}) rotate({-10+ship[2]:.2f}) scale(1.62)"><use href="#Ship"/></g>', 's2': use('r2', *roll(430, 1, .4, 34)), 'man': man(t), 's3': use('r3', *roll(600, 1, .7, 30)),
            'dark': '' if w <= 0 else f'<rect x="-60" y="-760" width="1320" height="3000" fill="#5b7480" opacity="{.62*min(1,w*1.15):.3f}" style="mix-blend-mode:multiply"/>', 'sea': sea(t),
            'fish': use('Fish', 610 - 760 * fish + 40 * max(0, a), 1826 + 520 * fish + 10 * wave(t, 1, .2), -8 - 44 * fish + 3 * wave(t, 2, .5) * (a > 0), 1.96)}


def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'
    b = defs(cl=d.put(d.cloud(1.5), 150, -640, 1) + d.put(d.cloud(1.4), 1060, -650, 1) + d.put(d.cloud(1.6), -560, -630, 1) + d.put(d.cloud(1.3), -160, -660, 1), bl=d.blast(260, -690, 300, 1, 3), Ship=d.ship(), Man=d.dove(), Fish=d.great_fish(), **{q[0]: row(*q) for q in ROWS}, **{q[0]: row(*q, low=2000) for q in FLOOD})
    b += d.chart(-60, 1260, -760, 2240, 3) + d.rhumbs(600, -380, 32, 2600, .05, .24) + d.pane(-760, 14, ''.join(map(g, ('clouds', 'blast', 's1', 'ship', 's2', 'man', 's3'))))
    b += d.R(-60, 12, 1320, 1500, d.PAPER) + d.chart(-60, 1260, 12, 1510, 6) + d.rhumbs(600, 640, 32, 1500, .05, .2) + d.pane(14, 1510, g('sea'))
    b += d.pane(1504, 2240, d.R(-60, 1504, 1320, 740, d.DEEP) + d.rippled(-60, 1260, 1520, 2110, 7, 130, .5) + g('fish') + d.storm('qj6', 2090, 1.5, d.SEA, -80, 1280, 9, low=2300)) + g('dark')
    return card_with(tc.jonah, b + d.border(1488, 30, -60, 1260, 60) + d.border(2, 30, -60, 1260, 60))
