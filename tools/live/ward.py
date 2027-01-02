"""The QR code picture of holygods.org/tract/ward/ in motion. It is night in the locked ward. Then the window breaks, and the wired glass flies out over the whole picture, behind
the title and the code; the morning comes in, wild geese go off over the hills, and the cards are blown off the table and come down on it again. "Therefore, if the son sets you
free, you shall be free indeed" (John 8:36). The title, the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_ward as d
from tract_creatures import put
from common import D, FPS, T0, TOP, burst, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE = 'ward', 'IMG_0836'           # John 8:36
Q = random.Random(836); BREAK = 1.1       # the frame in which the glass gives way
W, H, AT = 620, 560, (290, -650)          # the window, and where it is
CUT = 1606 * 1190 / 886 - 671             # the table's edge, where a row of the movie's pixels begins
WHOLE = d.window(W, H, 1); GEESE = f'<g transform="translate({d.f(W*.62)} {d.f(H*.36)}) rotate(-8) scale({d.f(W/360)})">{d.geese(9)}</g>'
HOLE = [tuple(map(float, p.split())) for p in WHOLE.split(f'M0 0H{W}V{H}H0Z')[1].split('Z')[0][1:].split('L')]


# ---- the glass
def cells():
    """The pieces that the hole was: three rings of them."""
    c = (W / 2 + 8, H / 2 - 6); at = lambda p, k, j=.08: (c[0] + (p[0] - c[0]) * (k + Q.uniform(-j, j)), c[1] + (p[1] - c[1]) * (k + Q.uniform(-j, j))); n = len(HOLE)
    mid = [at(HOLE[i], .56) for i in range(0, n, 2)]; near = [at(mid[i], .45) for i in range(0, len(mid), 2)]; m, k = len(mid), len(near); o = []
    for j in range(m): a, b = mid[j], mid[(j + 1) % m]; o += [(HOLE[2 * j], HOLE[2 * j + 1], a), (HOLE[2 * j + 1], HOLE[(2 * j + 2) % n], b, a)]
    for j in range(k): p, q = near[j], near[(j + 1) % k]; o += [(mid[2 * j], mid[(2 * j + 1) % m], p), (mid[(2 * j + 1) % m], mid[(2 * j + 2) % m], q, p)] if 2 * j + 1 < m else [(mid[2 * j], mid[0], q, p)]; o.append((p, q, c))
    return o
def wires(p, st=33):
    """The wire in a piece of it, clipped to its outline."""
    o = ''
    for s in (1, -1):
        v = [x - s * y for x, y in p]
        for k in range(math.ceil(min(v) / st), math.floor(max(v) / st) + 1):
            hit = []
            for (a, b), e, g in zip(zip(p, p[1:] + p[:1]), v, v[1:] + v[:1]):
                if (e - k * st) * (g - k * st) < 0: u = (k * st - e) / (g - e); hit.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
            if len(hit) == 2: o += 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in hit)
    return o
def piece(p):
    x, y = sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p); q = [(a - x, b - y) for a, b in p]; path = 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in q) + 'Z'
    return (x, y), f'<path fill="#e3f1ec" fill-opacity=".93" d="{path}"/>' + d.L(wires(q), '#7f999b', 1.8) + d.L(path, d.WHITE, 6) + d.L(path, d.INK, 2.5)
PIECES = [piece(list(p)) for p in cells()]
def fly():
    """For each piece: which one, from where, how fast aside and up, how it turns, how near it comes, and when it is gone."""
    o = []
    for i, ((x, y), _) in enumerate(PIECES):
        a, b = (x - W / 2) / 250, (y - H / 2) / 250; end = Q.uniform(7.6, 11.5); vy = 46 * b - Q.uniform(4, 34)
        o.append((i, AT[0] + x, AT[1] + y, 88 * a * Q.uniform(.7, 1.5) + Q.uniform(-14, 14), vy, 2 * (2100 - AT[1] - y - vy * end) / end ** 2, Q.uniform(-34, 34), Q.uniform(.09, .2), Q.uniform(.1, .32), Q.uniform(0, 3)))
    return o
FLY = fly()
def shards(t):
    z = shown(t) - BREAK; o = ''
    if z <= 0: return o
    for i, x, y, vx, vy, g, a, near, tip, ph in sorted(FLY, key=lambda s: s[7]):
        X, Y = x + vx * z, y + vy * z + g * z * z / 2
        if Y < 2100 and -260 < X < 1460: k = 1 + near * z; o += f'<g transform="translate({X:.1f} {Y:.1f}) rotate({a*z:.1f}) scale({k*max(.28, abs(math.cos(tip*z)))*1:.3f} {k:.3f})"><use href="#s{i}"/></g>'
    return o
CRACKS = [[(W / 2 + 8, H / 2 - 6)] for _ in range(11)]
for i, c in enumerate(CRACKS):
    a = math.tau * (i + Q.uniform(-.25, .25)) / len(CRACKS)
    for k in range(1, 6): c.append((c[0][0] + 74 * k * math.cos(a + Q.uniform(-.13, .13)), c[0][1] + 66 * k * math.sin(a + Q.uniform(-.13, .13))))
def glass(t):
    """The window while it is whole, and the cracks that run through it."""
    k = go(t, -.6, BREAK) * 5
    if shown(t) >= BREAK: return ''
    line = ''.join('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in c[:1] + [((p[0] + (q[0] - p[0]) * min(1, k - j)), (p[1] + (q[1] - p[1]) * min(1, k - j))) for j, (p, q) in enumerate(zip(c, c[1:])) if k > j]) for c in CRACKS) if k > 0 else ''
    return '<use href="#Glass"/>' + (d.L(line, d.WHITE, 9) + d.L(line, d.INK, 3.5) if line else '')


# ---- the morning
def geese(t):
    """Off over the hills, near at first and then farther and farther."""
    w = left(t, BREAK, 12.9, 1.15); a = max(0, t - T0); z = shown(t); o = ''
    for i in range(9):
        up, x, y = (1 if i % 2 else -.7), -abs(i - 4) * 30 * .6 * 1.4, (i - 4) * 17 * .6 * 1.8; ph = 0 if i % 2 else math.pi; flap = .15 + .85 * math.cos(ph + math.tau * (z - 13) * .19 * (1 if t < T0 else .6))
        o += put(d.goose(d.INK, flap if abs(z - 13) > .01 else up), x - (250 - 26 * i) * w + 150 * a, y + (150 + 22 * (i % 3)) * w - 26 * a, .6 * .72 * (1 + 1.5 * w) / (1 + .35 * a))
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g transform="translate({d.f(W*.62)} {d.f(H*.36)}) rotate(-8) scale({d.f(W/360)})">{o}</g></svg>'
def light(t):
    """The morning that comes in through it."""
    k = go(t, BREAK, 7.5); return '' if not 0 < k or shown(t) >= 12.9 else f'<path fill="#ffdf9e" opacity="{left(t, 5, 12.9, 1):.3f}" d="{burst(600, -370, 260 + 2500 * k ** .8, 14, .1, .62)}"/>'
def night(t, y, h):
    k = left(t, BREAK, 6.5, 1); return '' if k <= 0 else f'<rect x="-60" y="{y}" width="1320" height="{h}" fill="#4f7f86" opacity="{.74*k:.3f}" style="mix-blend-mode:multiply"/>'
def clock(t):
    """Slow before the window breaks, and then the hours fly."""
    z = shown(t) - 13; run = z * .25 if z > 0 else z if z > -12 else -12 + (z + 12) * .1; return f'<g transform="scale({d.f(92/60)})"><g transform="rotate({3.2*run:.2f})">{HANDS[0]}</g><g transform="rotate({38*run:.2f})">{HANDS[1]}</g><g transform="rotate({(50*run):.2f})">{HANDS[2]}</g>' + d.C(0, 0, 4, d.RED) + '</g>'
HANDS = (d.L('M0 0L-17 -20', d.INK, 6), d.L('M0 0L6 -36', d.INK, 4), d.L('M-4 10L10 -30', d.RED, 2))
def keys(t):
    z = shown(t) - BREAK; a = 34 * math.sin(z * .95) * left(t, BREAK, 12.9, .9) * (z > 0) * min(1, z) + 5 * wave(t, 2, 0) * (t > T0) + (2.5 * math.sin(z * .3) if z < 0 else 0); return f'<g transform="translate(1066 -470) scale(1.22) rotate({a:.2f} 0 -40)"><use href="#Keys"/></g>'


# ---- the cards
CARDS = ((150, 230, -14, 'h', 5, 0), (420, 270, 9, 's', 4, 0), (690, 220, -6, 'd', 1, 0), (980, 270, 16, 'c', 7, 0), (270, 560, 12, 's', 1, 1), (820, 570, -10, 'h', 3, 1))
GO = ((2.6, 11.4, 1250, -60, 1), (3.6, 12.6, 700, -380, -1), (3.2, 12.2, 760, 400, 1), (2.2, 11.9, 1420, 70, -1), (4.2, 12.9, 980, -190, -1), (3.9, 12.8, 1080, 330, 1))      # when each is blown up and down again, how high, how far aside, which way it turns
def cards(t):
    o = ''
    for i, ((x, y, a, *_), (s, e, up, side, g)) in enumerate(zip(CARDS, GO)):
        u = go(t, s, e); b = 4 * u * (1 - u); turn = soft(u) if u < 1 else 1; o += f'<g transform="translate({x+side*b:.1f} {1490+y-up*b:.1f}) rotate({a-360*g*(1-turn)*(u>0)+2.4*wave(t,2,i*.21)*(t>T0):.2f}) scale({2.3*(1+.16*b):.3f} {2.3*(1+.16*b)*(1-.5*b*abs(math.sin(u*9))):.3f})"><use href="#k{i}"/></g>'
    return o


def moving(t):
    low = lambda s: f'<svg x="-100" y="{CUT:.3f}" width="1400" height="760" viewBox="-100 {CUT:.3f} 1400 760">{s}</svg>' if s else ''; c, s = cards(t), shards(t)
    return {'light': light(t), 'geese': geese(t), 'glass': glass(t), 'hands': clock(t), 'keys': keys(t), 'mid': c, 'night': night(t, -760, CUT + 760) + s, 'edge': use('Edge', o=go(t, BREAK, 3.2)) if shown(t) > BREAK else '', 'cards': c, 'low': low(s) + night(t, CUT, 760)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.ward()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    hole = 'M' + 'L'.join(f'{d.f(x)} {d.f(y)}' for x, y in HOLE) + 'Z'; edge = d.L(hole, d.INK, 2.5); swap(edge, edge + g('glass')); swap(GEESE, g('geese'))
    hands = ''.join(HANDS) + d.C(0, 0, 4, d.RED) + '</g>'; swap(hands, f'</g>'); swap(put(d.keys(), 1066, -470, 1.22), g('keys') + g('mid') + g('night') + g('edge')); swap(put(d.window(W, H, 1), *AT).replace(edge, edge + g('glass')).replace(GEESE, g('geese')), g('light') + put(d.window(W, H, 1), *AT).replace(edge, edge + g('glass')).replace(GEESE, g('geese')))
    face = put(d.clock(92), 118, -420).replace(hands, '</g>'); swap(face, face + f'<g transform="translate(118 -420)">{g("hands")}</g>')
    swap(''.join(f'<g transform="translate({x} {y}) rotate({a}) scale(2.3)">{d.card(s, n, k)}</g>' for x, y, a, s, n, k in CARDS) + '</g>', '</g>')
    words = ''.join(re.sub(r' fill="[^"]*"', f' fill="{d.PALE}" stroke="{d.PALE}" stroke-width="16" stroke-linejoin="round"', x) for x in re.findall(r'<text .*?</text>', b))      # an edge around the words, for what passes behind them; it comes with the morning
    return defs(Edge=words, Glass=f'<rect width="{W}" height="{H}" fill="#dcebe6"/>' + d.mesh(0, 0, W, H), Keys=d.keys(), **{f's{i}': s for i, (_, s) in enumerate(PIECES)}, **{f'k{i}': d.card(s, n, k) for i, (*_, s, n, k) in enumerate(CARDS)}) + b + f'<svg x="-100" y="{CUT:.3f}" width="1400" height="760" viewBox="-100 {CUT:.3f} 1400 760">{g("cards")}</svg>' + g('low')
