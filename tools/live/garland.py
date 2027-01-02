"""The QR code picture of holygods.org/tract/garland/ in motion. The flowers of the whole picture whirl together into the wreath, and the fire under the yellow house leaps up behind the title
and the code and sinks back: worship that looks lovely, and what it comes to. "You shall not do thus to Yehvah your Gods, for every abomination of Yehvah which he hates they do to
their Gods. For also they burn in the fire their sons and their daughters to their Gods" (Deuteronomy 12:31). The title, the code, the address and the words never move. The faint
lines between the boards are left out: Daniel's iPhone refused the Tower of Babel for a fine pattern like that behind so much movement."""
import math, random
import tract_codes as tc, tract_garland as d
from tract_creatures import P, put
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE, CRF = 'garland', 'IMG_1231', 20      # Deuteronomy 12:31
TAU, LEAVES, AT = math.tau, (d.GREEN, d.LEAF, '#2f7a45'), (600, -340)


# ---- the wreath
def pieces(r=232, seed=2, s=1.7):
    """Where each leaf and flower of tract_garland.wreath() is, how it is turned, how big."""
    n = int(TAU * r / (17 * s)); pts = [(r * math.cos(a), r * math.sin(a), math.degrees(a)) for a in (i * TAU / n for i in range(n))]; q = random.Random(seed); o = []; last = -1
    for x, y, a in pts:
        for e in (-1, 1): a_ = a + e * q.randint(38, 80); k = s * q.uniform(.8, 1.15); o.append((f'L{LEAVES.index(q.choice(LEAVES))}', x, y, a_, k))
    for i, (x, y, a) in enumerate(pts): k = q.choice([z for z in range(6) if z != last]); last = k; o.append((f'F{k}', x + q.uniform(-6, 6) * s, y + q.uniform(-6, 6) * s, 0, s * (1.25 if i % 2 == 0 else .85)))
    return o
Q = random.Random(1231); PIECES = [(*p, Q.uniform(250, 2300), Q.uniform(0, 2.5), Q.uniform(10.4, 12.9), Q.uniform(-400, 400), Q.uniform(.3, 1.1)) for p in pieces()]
def wreath(t):
    """It goes to pieces all over the picture in the blink before a lock screen begins, and whirls together again."""
    o = ''; z = shown(t); turn = 9 * (t - T0) if t > T0 else 0
    for n, x, y, a, k, far, s, e, spin, near in PIECES:
        w = left(t, s, e, 1.45) if z > 0 else soft(go(t, -9 + s, -1 + s * .4)); r, b = math.hypot(x, y), math.atan2(y, x) + math.radians(turn) - (2.7 * w if z > 0 else 2.7 + (TAU - 2.7) * (1 - w))
        R = r + far * w; X, Y = AT[0] + R * math.cos(b), AT[1] + R * math.sin(b) + 260 * w; o += use(n, X, Y, a + turn + spin * w, k * (1 + near * w)) if -120 < X < 1320 and -820 < Y < 2060 else ''
    return o


# ---- the fire
def tongues(t, x0, x1, n, y, up, seed, c, sway=1):
    """A front of fire: at y on the average, with n tongues that lick up from it, and fire below it."""
    q = random.Random(seed); st = (x1 - x0) / n; z = shown(t); x = x0; o = f'M{x0} 2400V{y + up*.5:.1f}'
    for i in range(n):
        p, v, m = q.uniform(0, TAU), q.uniform(.7, 1.25), q.uniform(.55, 1.15); h = up * m * (.78 + .34 * math.sin(z * v + p)); a = st * .42 * math.sin(z * v * .8 + p * 1.7) * sway; low = y + up * (.42 + .16 * math.sin(z * .9 + p * 2.3))
        o += f'C{x+st*.02:.1f} {y-h*.1:.1f} {x+st*.62+a*.3:.1f} {y-h*.34:.1f} {x+st*.5+a:.1f} {y-h:.1f}C{x+st*.98+a*.6:.1f} {y-h*.5:.1f} {x+st*.92:.1f} {y-h*.02:.1f} {x+st:.1f} {low:.1f}'; x += st
    return P(c, o + 'V2400Z')
FRONTS = (('#e23a1c', 0, 560, 6, 11), ('#ff7a1f', 330, 520, 7, 12), ('#ffae2b', 640, 470, 6, 13), ('#ffe14a', 960, 430, 7, 14), ('#ffee9a', 1620, 420, 6, 15))      # from the back to the front: how far behind the first it comes, how high its tongues, how many
SPARKS = [(Q.uniform(-40, 1240), Q.uniform(-200, 900), Q.uniform(5, 13), Q.choice(('#ffe14a', '#ff7a1f', '#fff0a0')), Q.uniform(.8, 1.3), Q.uniform(0, TAU)) for _ in range(70)]
def height(t):
    """How high the fire stands: 0 in the house below, 1 over the whole picture."""
    z = shown(t); return 0 if z <= 0 or z >= 12.9 else soft(go(t, 0, 5)) if z < 5 else 1 - soft(go(t, 5, 12.9)) ** .9
def blaze(t):
    k = height(t); z = shown(t)
    if k <= 0: return ''
    top = 2150 - 2650 * k; o = ''.join(tongues(t, -160 - 40 * i, 1360 + 30 * i, n, top + lag * (.35 + .65 * k), up, s, c) for i, (c, lag, up, n, s) in enumerate(FRONTS))
    for x, dy, r, c, v, p in SPARKS: y = top + dy - 260 - 40 * z * v; o += f'<circle cx="{x+34*math.sin(z*.7*v+p):.1f}" cy="{y:.1f}" r="{r*min(1, k*2.2):.1f}" fill="{c}"/>' if -760 < y < 1700 else ''
    return o
def fire(t, w, h, seed):
    """tract_garland.fire(), burning."""
    q = random.Random(seed); b = ''; a = shown(t) - 13; u = 1 + .75 * height(t)
    for j, (k, c, z) in enumerate(((1, '#e23a1c', 0), (.76, '#ff9a1f', 1), (.46, '#ffe14a', 2))):
        n = 9; x = -w / 2 * (1 - z * .06); st = -2 * x / n; o = f'M{x:.1f} 0'
        for i in range(n):
            p = i * 2.1 + seed * 1.3 + j; v = .62 + .07 * ((i * 3 + seed) % 5); s = a * v * (1 if t < T0 else .7); g = h * k * (1 - abs((i + .5) / n - .5) * 1.1) * q.uniform(.75, 1.08) * u * (1 + .2 * (math.sin(s + p) - math.sin(p))); e = st * .5 * (math.sin(s * .9 + p * 1.6) - math.sin(p * 1.6))
            o += f'C{x-st*.2+e*.4:.1f} {-g*.5:.1f} {x+st*.7+e*.5:.1f} {-g*.6:.1f} {x+st*.45+e:.1f} {-g:.1f}C{x+st*1.1+e*.6:.1f} {-g*.7:.1f} {x+st*1.15+e*.3:.1f} {-g*.45:.1f} {x+st:.1f} {-h*k*.24:.1f}'; x += st
        b += P(c, o + 'V0Z')
    return b
ROW = [(x, 80 + (i * 37) % 60, i) for i, x in enumerate(range(-40, 1260, 130))]


# ---- the meadow and the garlands
def stems(seed, x0, x1, y, n, lo, hi):
    q = random.Random(seed); o = []
    for i in range(n): s = (q.randint(0, 5), q.randint(lo, hi), q.choice((d.GREEN, '#2f7a45')), q.randint(-22, 22)); o.append((s, x0 + (i + q.random() * .7) * (x1 - x0) / n, y + q.randint(0, 16)))
    return o
STEMS = [stems(3, -60, 370, -40, 11, 50, 170), stems(4, 840, 1260, -40, 11, 50, 170)]
def meadow(t, j):
    z = shown(t); k = left(t, 0, 12.9, .9) * (1 if z > 0 else .25 * go(t, -44, -30)); o = ''
    for i, (_, x, y) in enumerate(STEMS[j]): o += f'<g transform="translate({x:.1f} {y}) rotate({24*k*math.sin(z*.8+i*.9+j) + 2.5*wave(t,2,i*.13)*(t>T0):.2f})"><use href="#S{j}{i}"/></g>'
    return o
def swags(t): z = shown(t); k = left(t, 0, 12.9, .9) if z > 0 else .12 * go(t, -44, -30); return ''.join(d.swag(x, x + 440, 1530, 90 * (1 + .85 * k * math.sin(z * .85 + i * 1.3) + .06 * wave(t, 2, i * .3) * (t > T0)), x + 700, 1.7) for i, x in enumerate((-60, 380, 820)))
def moving(t):
    cut = lambda y, h: f'<svg x="-60" y="{y}" width="1320" height="{h}" viewBox="-60 {y} 1320 {h}">{f}</svg>' if f else ''; f = blaze(t); w = wreath(t)
    return {'fire1': cut(-760, 730), 'wreath': w, 'left': meadow(t, 0), 'right': meadow(t, 1), 'fire2': cut(-25, 1745) + (f'<svg x="-60" y="-25" width="1320" height="1745" viewBox="-60 -25 1320 1745">{w}</svg>' if 0 < height(t) or -9 < shown(t) < 13 else ''), 'swags': swags(t),
            'fire3': f'<svg x="-60" y="150" width="1320" height="560" viewBox="-60 1710 1320 560">{f}</svg>' if f else '', 'home': fire(t, 330, 215, 4), 'row': ''.join(f'<g transform="translate({x} 540)">{fire(t, 170, h, i)}</g>' for x, h, i in ROW)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.garland()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    lines = ''.join(f'<rect x="-60" y="{y}" width="1320" height="4" fill="#d9d3c0"/>' for y in range(-740, 2200, 64)); swap(lines)
    home = put(d.house(), 600, -178, 1.15); swap(home + put(d.wreath(232, 2, 1.7), *AT), g('fire1') + home + g('wreath'))
    for j, (seed, x0, x1, i) in enumerate(((3, -60, 370, 'left'), (4, 840, 1260, 'right'))): swap(d.meadow(x0, x1, -40, seed, 11, 50, 170), d.grass(x0, x1, -46, 60, seed, '#5da649') + g(i) + d.grass(x0, x1, -22, 34, seed + 1, d.GREEN))
    edge = f'<rect x="-60" y="-34" width="1320" height="9" fill="{d.BLUE}"/>'; swap(edge, edge + g('fire2')); swap(''.join(d.swag(x, x + 440, 1530, 90, x + 700, 1.7) for x in (-60, 380, 820)), g('swags'))
    line = f'<rect x="-60" y="150" width="1320" height="13" fill="{d.BLUE}"/>'; swap(line, g('fire3') + line); inside = put(d.fire(330, 215, 4), 0, 6); swap(inside, f'<g transform="translate(0 6)">{g("home")}</g>'); swap(''.join(put(d.fire(170, h, i), x, 540) for x, h, i in ROW), g('row'))
    b = b.replace('<text ', f'<text stroke="{d.BOARD}" stroke-width="20" paint-order="stroke" stroke-linejoin="round" ')
    return defs(**{f'F{k}': d.flower(k) for k in range(6)}, **{f'L{i}': d.leaf(c) for i, c in enumerate(LEAVES)}, **{f'S{j}{i}': d.stem(*s) for j, S in enumerate(STEMS) for i, (s, *_) in enumerate(S)}) + b
