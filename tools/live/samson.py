"""The QR code picture of holygods.org/tract/samson/ in motion. Samson stands in Dagon's house with a hand on each of the two middle pillars, "and he pushed in strength
and the house fell upon the lords and upon all the people who were in it" (Judges 16:29-30): the roof breaks and falls, with those who were on it (16:27), down behind the title and
the code, black on the clay and clay on the black, and below it throws down the pillars and the people. The title, the code, the address and the words never move."""
import math, random
import tract_codes as tc, tract_samson as d
from common import D, FPS, T0, TOP, card_with, defs, go, halo, left, shown, soft, use
NAME, FILE = 'samson', 'IMG_1630'        # Judges 16:30
ARMS = lambda s, m: d.P(d.INK, d.limb([(s * 46, -236, 21), (s * (84 + 8 * m), -214 - 24 * m, 18), (s * (100 + 18 * m), -236 - 14 * m, 14), (s * (108 + 38 * m), -258 - 6 * m, 11)]), d.limb([(s * (104 + 38 * m), -250 - 4 * m, 9), (s * (110 + 40 * m), -268 - 4 * m, 12), (s * (111 + 41 * m), -286 - 4 * m, 9)]))


def samson(t):
    """d.samson(), with his arms bent first, and then stretched out as published."""
    m = soft(go(t, .8, 6)); b = HIM; x = (1 - m)
    for s in (-1, 1):
        old = d.P(d.INK, d.limb([(s * 46, -236, 21), (s * 92, -238, 18), (s * 118, -250, 14), (s * 146, -264, 11)]), d.limb([(s * 142, -254, 9), (s * 150, -272, 12), (s * 152, -290, 9)])); e = b.index(old); z = b.index('<path', e + len(old)); z = b.index('/>', z) + 2       # the arm and the lines on it
        cuff = b[z:b.index('<path', b.index('<ellipse', z))]; b = b.replace(b[e:z] + cuff, ARMS(s, m) + (b[e + len(old):z] if m == 1 else '') + f'<g transform="translate({-s*38*x:.2f} {6*x:.2f})">{cuff}</g>')
    k = 1 - .05 * math.sin(math.pi * go(t, .5, 9)); return f'<g transform="translate(600 0) scale(1.86 {1.86*k:.4f})">{b}</g>'


RUST = '#b5541e'        # darker than the letters
# what falls: where and how big, how fast it turns, when it breaks loose; the first seven are the roof itself
R_ = random.Random(21)
ROOF = [(-60 + 189 * i + 94, 189, 62, R_.uniform(-15, 15), 1 + .25 * abs(i - 3)) for i in range(7)]
FALL = [(x, w, h, a, s, None) for x, w, h, a, s in ROOF] + [(R_.uniform(-20, 1220), R_.uniform(70, 190), R_.uniform(40, 84), R_.uniform(-32, 32), R_.uniform(.8, 3.5), None) for _ in range(30)] + [(x, 0, 0, R_.uniform(-26, 26), s, k) for x, s, k in ((40, 1.2, 0), (1160, 1.7, 1), (110, 2.5, 2), (1090, 2.9, 0), (30, 3.3, 1), (1180, 3.6, 1), (420, 2, 0), (760, 2.6, 2))]
def fallen(t, on):
    """All that has broken loose, in one of the three parts of the picture; on: it is black there, and light is drawn on black."""
    z = shown(t); o = ''; c, e = ((d.INK, d.CLAY), (RUST, d.INK))[on]
    for i, (x, w, h, a, s, man) in enumerate(FALL):
        q = z - s; u = q / (12.7 - s); y = -640 + (3080 * (.3 * u + .7 * u * u) if q > 0 else 0) - (70 if i >= 7 else 0)
        if y > 2300 or (i >= 7 and q <= 0): continue
        streak = min(300, 26 * q) if q > 1.5 else 0
        if streak: o += d.L(f'M{x-w*.3:.1f} {y-h:.1f}v{-streak:.1f}M{x+w*.28:.1f} {y-h:.1f}v{-streak*.7:.1f}' if not man and man != 0 else f'M{x-20:.1f} {y-60:.1f}v{-streak:.1f}M{x+24:.1f} {y-60:.1f}v{-streak*.7:.1f}', c, 3, 'opacity=".55"')
        if man is not None: o += f'<use href="#p{on}{man}" transform="translate({x:.1f} {y:.1f}) rotate({a*q+150*(i%2):.1f}) scale(1.7)"/>'; continue
        o += f'<g transform="translate({x:.1f} {y:.1f}) rotate({a*max(0,q)*.9:.1f})">' + d.P(c, f'M{-w/2:.1f} {-h/2:.1f}H{w/2-4:.1f}L{w/2:.1f} {h/2-3:.1f}H{-w/2+3:.1f}Z') + d.S(f'M{-w/2+8:.1f} {-h/2+9:.1f}H{w/2-12:.1f}', 3, e) + (d.S(''.join(f'M{-w/2+14+26*j:.1f} {h/2-22:.1f}h9v9h-9Z' for j in range(int((w - 20) / 26))), 3, e) if i < 7 else '') + '</g>'
    return o


TOPS = ((540, -640, 84, 40, 24), (690, -610, 70, 36, -36), (420, -610, 60, 32, 50), (800, -640, 60, 32, -18)); LOW = ((300, 1700, 90, 44, 30), (560, 1680, 80, 40, -20), (860, 1720, 96, 46, 50), (1100, 1690, 70, 40, -40), (110, 1840, 80, 40, 10), (640, 1860, 90, 44, 70), (1000, 1900, 80, 40, 20), (350, 1960, 100, 46, -30))
LEAN = ((160, -40), (420, 52), (700, -28), (940, 46), (1180, -56))
def people(spots, seed): r = random.Random(seed); return [(x, y, k, *(r.randrange(3), r.randint(-160, 160))) for x, y, k in spots]      # as d.falling() casts them
UP, DOWN = people(((90, -430, 1.7), (1120, -400, 1.7)), 5), people(((220, 1840, 1.7), (520, 1960, 1.7), (800, 1880, 1.7), (1080, 2010, 1.7), (400, 2090, 1.6), (700, 2100, 1.6)), 9); HIM = d.samson()
def moving(t):
    a = t - T0; go_on = max(0, a); push = soft(go(t, .8, 6)); lean = go(t, 3, 12.6) ** 1.5; shake = lambda n: (0 if a >= 0 else 1) * 9 * go(t, 2, 4) * left(t, 9, 13) * math.sin(shown(t) * 2.4 + n); w = left(t, 3.5, 12.6, 1.2)
    pillars = ''.join(use(f'pil{i}', 262 + s * 74 * (1 - push) if i == 0 else 938 - 74 * (1 - push), 0, s * (-5 * lean - 16 * go_on ** 2), 1) for i, s in ((0, 1), (1, -1)))
    stones = ''.join(d.block(x, y - 620 * w ** 1.1 + 900 * go_on ** 2 + 120 * go_on, v, h, q - 200 * w * (1 if i % 2 else -1) + 90 * go_on) for i, (x, y, v, h, q) in enumerate(TOPS))
    folk = ''.join(use(f'qm{k}', x, y - 640 * w + 900 * go_on ** 2 + 120 * go_on, q + 170 * w * (1 if x < 600 else -1) + 60 * go_on, s) for x, y, s, k, q in UP)
    down = left(t, 7.2, 12.8, 1.15); hit = 1 - down; bob = lambda i: 13 * abs(math.sin(math.pi * (4 * t / D + i * .37))) * (hit <= 0)
    low = ''.join(use(f'low{i}', x, 2110 + 14 * go_on, q * (hit ** 1.3) + 5 * go_on * (1 if q > 0 else -1), 1.1) for i, (x, q) in enumerate(LEAN))
    low += ''.join(d.block(x, y - 760 * left(t, 5.6, 12.6, 1.1) + 260 * go_on ** 2 + 30 * go_on, v, h, q + 210 * down * (1 if i % 2 else -1) + 40 * go_on) for i, (x, y, v, h, q) in enumerate(LOW))
    low += ''.join(use(f'qm{k}', x + (sx - x) * down, y + (1900 - y) * down - 210 * math.sin(math.pi * hit) * (hit < 1) - bob(i) + 30 * go_on, q * hit + 8 * go_on, s) for i, ((x, y, s, k, q), sx) in enumerate(zip(DOWN, (275, 545, 815, 1065, 60, 1180))))
    return {'up': f'<g transform="translate({shake(0):.2f} {shake(2):.2f})">{pillars}{fallen(t, 0)}{stones}{samson(t)}{folk}</g>', 'mid': fallen(t, 1), 'low': f'<g transform="translate({shake(1):.2f} {shake(3):.2f})">{low}{fallen(t, 0)}</g>', 'dim': '' if (k := left(t, 1, 8)) <= 0 else f'<rect x="-60" y="-760" width="1320" height="3000" fill="#7d4a33" opacity="{.75*k:.3f}" style="mix-blend-mode:multiply"/>'}


def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'
    b = defs(pil0=d.pillar(620, 96, 3, True), pil1=d.pillar(620, 96, 7, True), **{f'low{i}': d.pillar(420, 66, i, True) for i in range(5)}, **{f'p0{k}': d.soul(k) for k in range(3)}, **{f'p1{k}': d.soul(k, RUST).replace(d.WINE, RUST).replace(f'stroke="{d.CLAY}"', f'stroke="{d.INK}"') for k in range(3)})
    b += d.slip(-60, 1260, -760, 2240, 3, n=120) + d.cast('qm') + d.pane(-760, 16, g('up') + d.tongues(-712, 44, -60, 1260, 40) + d.R(-60, -4, 1320, 10, d.INK)) + d.R(-60, 6, 1320, 1504, d.INK) + d.pane(8, 1508, g('mid')) + d.pane(1510, 2240, d.pane(1604, 2240, g('low')) + d.key(1528, 66, -60, 1260)) + g('dim')
    return halo(card_with(tc.samson, b), d.INK)
