"""The QR code picture of holygods.org/tract/midnight/ in motion. The rows of panels run past, each against the next, and stop in their places; in them the rain falls, the ink blots flow,
the fire burns, the sword comes and the trumpet sounds (Ezekiel 33:3); and behind the title and the code a great blot opens to both sides and draws back. The clock has no hands,
here as in the tract: "And concerning that day or hour, no one knows" (Mark 13:32). The title, the code, the address and the words never move."""
import math, random
import tract_codes as tc, tract_midnight as d
from tract_creatures import P, f, put
from tract_lanes import R
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE = 'midnight', 'IMG_1332'       # Mark 13:32
W, H, GAP = 250, 284, 14
ROWS = [(-938, ('b4', 'sword', 'b3', 'fire', 'b1'), -3), (-640, ('street', 'b2', 'umb', 'lamp', 'window'), 3), (-342, ('trump', 'puddle', 'clock', 'b5', 'tower'), -3),
        (1530, ('window', 'fire', 'tower', 'trump', 'lamp'), 3), (1828, ('b1', 'umb', 'sword', 'b3', 'street'), -3), (2126, ('puddle', 'b4', 'clock', 'b2', 'umb'), 3)]      # where, which panels, and how many of them run past, to the right or the left
age = lambda t: shown(t) - 13


# ---- what is in a panel, at the moment t; at the still each is the one in tract_midnight.py
def fall(t, seed, n, c='#d9d0f0', l=20, w=150, h=150):
    """tract_midnight.rain(), falling."""
    q = random.Random(seed); o = ''; s = age(t) * (11 if t < T0 else 5)
    for _ in range(n): x, y = q.randint(0, w + 10), q.randint(-l, h); Y = (y + l + s) % (h + l + 1) - l; o += f'M{(x-.3*s)%(w+11):.1f} {Y:.1f}l{-l*.3:.0f} {l}'
    return d.L(o, c, 1.800, 'opacity=".75"')
def ink(seed):
    """The numbers of tract_midnight.blot()."""
    q = random.Random(seed); lobes = []
    for _ in range(4): cx, cy, z, n = q.randint(2, 30), q.randint(-36, 36), q.randint(13, 24), 9; lobes.append([(cx + z * q.uniform(.6, 1.5) * math.cos(a), cy + z * q.uniform(.6, 1.4) * math.sin(a)) for a in (i * math.tau / n for i in range(n))])
    return lobes, [(q.randint(34, 56), q.randint(-52, 52), q.choice((2, 3, 4, 5))) for _ in range(7)]
def smooth(pts): n = len(pts); return f'M{(pts[-1][0]+pts[0][0])/2:.1f} {(pts[-1][1]+pts[0][1])/2:.1f}' + ''.join(f'Q{x:.1f} {y:.1f} {(x+pts[(i+1)%n][0])/2:.1f} {(y+pts[(i+1)%n][1])/2:.1f}' for i, (x, y) in enumerate(pts)) + 'Z'
def flow(t, seeds, r=1.12, c=d.INK):
    """One blot flowing into the next, and at the still into the last of them."""
    n = len(seeds) - 1; z = n * go(t, -1, 12.9) ** .8; i = min(n - 1, int(z)) if n else 0; u = soft(min(1, z - i)); (A, a), (B, b) = ink(seeds[i]), ink(seeds[min(n, i + 1)]); m = lambda p, q: tuple(x + (y - x) * u for x, y in zip(p, q))
    half = ''.join(smooth([m(p, q) for p, q in zip(k, l)]) for k, l in zip(A, B)) + 'M-1 -44Q9 -10 5 0T6 46H-1Z' + ''.join(f'M{x-z:.1f} {y:.1f}a{z:.1f} {z:.1f} 0 1 1 {2*z:.1f} 0a{z:.1f} {z:.1f} 0 1 1 {-2*z:.1f} 0Z' for x, y, z in map(m, a, b)); w = (1 + .05 * wave(t, 2, .1 * seeds[-1])) if t > T0 else 1
    return f'<g transform="translate(75 75) scale({r*w:.4f} {r*(2-w):.4f})"><path fill="{c}" d="{half}"/><path fill="{c}" transform="scale(-1 1)" d="{half}"/></g>'
def flames(t):
    z = age(t); o = ''
    for i, (x, y, w, c) in enumerate(((36, 40, 26, d.ORG), (84, 14, 30, d.RED), (124, 52, 22, d.ORG), (84, 62, 16, d.YEL))):
        a = 1 if z < 0 else .55; Y = y + a * 17 * (math.sin(1.35 * z + i * 2) - math.sin(i * 2)); X = x + a * 11 * (math.sin(1.05 * z + i * 1.7) - math.sin(i * 1.7)); o += d.B(c, f'M{x-w} 152C{x-w} 110 {x-w*.2+(X-x)*.3:.1f} {104+(Y-y)*.3:.1f} {X:.1f} {Y:.1f}C{x+w*.2+(X-x)*.3:.1f} {104+(Y-y)*.3:.1f} {x+w} 110 {x+w} 152Z', 0)
    return R(0, 0, 150, 150, d.YEL) + d.houses(150, 5, c=d.INK, lit=d.RED, h0=30, h1=66) + o
def trumpet(t):
    w = left(t, 0, 12.9, 1.1); a = -150 * w + (10 * (t - T0) if t > T0 else 0); k = 1 + .13 * abs(math.sin(age(t) * .8)) * (w > 0) * (shown(t) > 0)
    return R(0, 0, 150, 150, d.RED) + f'<g transform="rotate({a:.2f} 75 75)">' + ''.join(P(d.ORG, f'M75 75L{f(75+150*math.cos(a))} {f(75+150*math.sin(a))}L{f(75+150*math.cos(a+.2))} {f(75+150*math.sin(a+.2))}Z') for a in (i * math.tau / 16 for i in range(16))) + f'</g><g transform="translate(72 76) rotate(-24) scale({.9*k:.3f})">{d.trumpet()}</g>'
FLAG = d.B(d.ORG, 'M0 -156Q14 -162 26 -154Q14 -148 0 -142Z', 3)
def flag(t): z = age(t) * (1 if t < T0 else .5); a, b = 9 * math.sin(z * 1.2), 9 * (math.sin(z * 1.2 - 1.4) - math.sin(-1.4)); return R(0, 0, 150, 150, d.ORG) + d.C(36, 40, 20, d.YEL) + d.houses(150, 9, c=d.RED, lit=d.YEL, h0=20, h1=44) + put(d.tower().replace(FLAG, d.B(d.ORG, f'M0 -156Q14 {-162+a:.1f} 26 {-154+b:.1f}Q14 {-148+a:.1f} 0 -142Z', 3)), 84, 152, .86)
def puddle(t):
    o = ''
    for i, (x, y, r) in enumerate(((44, 92, 10), (106, 80, 13), (92, 108, 8))): z = age(t) * (1.5 if t < T0 else .7); q = (r - 2 + z) % 20 + 2; o += f'<ellipse cx="{x}" cy="{y}" rx="{q:.1f}" ry="{q*.45:.1f}" fill="none" stroke="{d.PALE}" stroke-width="2"/>'
    return R(0, 0, 150, 150, d.INK) + ''.join(d.L(f'M0 {y}H150', '#2b2140', 3) for y in range(12, 150, 22)) + f'<ellipse cx="75" cy="86" rx="62" ry="38" fill="{d.PUR}" stroke="{d.PINK}" stroke-width="3"/>' + d.B(d.YEL, 'M66 108L71 66H79L84 108Z', 0) + f'<ellipse cx="75" cy="66" rx="12" ry="6" fill="{d.YEL}"/>' + o + fall(t, 3, 22)
def sword(t): w = left(t, 1, 12.5, 1.6); return R(0, 0, 150, 150, d.TEAL) + f'<g transform="translate({75+20*w:.1f} {78-170*w:.1f}) rotate({38+150*w+2*wave(t,2,0)*(t>T0):.2f})">' + d.p_sword().split('rotate(38)">')[1]
def umbrella(t): s, r = d.p_umbrella(), d.rain(12, 36, c=d.PALE); a = 9 * math.sin(age(t) * .7) * (1 if t < T0 else .4); k = R(0, 0, 150, 150, d.PINK); assert s.startswith(k) and s.endswith(r); return k + f'<g transform="rotate({a:.2f} 75 136)">{s[len(k):-len(r)]}</g>' + fall(t, 12, 36, d.PALE)
def wet(t, k, seed, n): s, r = d.PAN[k](), d.rain(seed, n); assert s.endswith(r); return s[:-len(r)] + fall(t, seed, n)
BLOTS = dict(b1=((12, 4, 1), d.PALE), b2=((15, 23, 4), d.PALE), b3=((4, 12, 23), d.YEL), b4=((23, 1, 12), d.PALE), b5=((1, 4, 15), d.PINK))
def panels(t):
    o = dict(street=wet(t, 'street', 2, 34), lamp=wet(t, 'lamp', 5, 30), window=wet(t, 'window', 8, 32), umb=umbrella(t), puddle=puddle(t), fire=flames(t), trump=trumpet(t), tower=flag(t), sword=sword(t)); o.update({k: R(0, 0, 150, 150, bg) + flow(t, s) for k, (s, bg) in BLOTS.items()}); return {f'p_{k}': v for k, v in o.items()}


# ---- the rows, and the great blot
def row(t, j):
    y, ks, n = ROWS[j]; s = (W + GAP) * n * left(t, -.3 + .25 * (j % 2), 12.6 + .1 * (j % 3), 1.35) + (34 * (t - T0) * (1 if n > 0 else -1) if t > T0 else 0); a = -52 + s
    return ''.join(use(f'F_{ks[i%5]}', a + i * (W + GAP), y) for i in range(-5, 10) if -300 < a + i * (W + GAP) < 1260)
ARMS = [(-83, 10, 900, 2.4, 11), (-57, 8, 860, .8, 11.9), (-37, 11, 745, 2.2, 12.5), (-16, 5, 655, 3.4, 11.2), (-1, 9, 770, .6, 12.1), (17, 4.5, 640, 3, 12.6), (35, 12, 760, 1.4, 11.7), (55, 5, 840, 3.2, 12.4), (71, 8, 900, .9, 12.7)]      # at which degree, how broad, how far out, and when
def great(t):
    """The ink blot behind the title and the code, the same on both sides."""
    z = shown(t); o = []; drops = ''; up = lambda s, e: math.sin(math.pi * go(t, s, e) ** .8)
    if not 0 < z < 12.9: return ''
    for i in range(121):
        a = -90 + 1.5 * i; b = math.radians(a); edge = 1 / max(abs(math.cos(b)) / 440, abs(math.sin(b)) / 640); r = edge * (.3 + .66 * up(-1.5, 13.2) + .05 * math.sin(a * .11 + z * .35))
        for at, w, far, s, e in ARMS: k = max(0, up(s, e)) ** .75; q = math.exp(-abs((a - at - 3 * math.sin(z * .5 + at)) / (w * (1.3 - .35 * k))) ** 2.4) * k; r += max(0, far - r) * q
        o.append((r * math.cos(b), r * math.sin(b)))
    for j, (at, w, far, s, e) in enumerate(ARMS[:-2]):        # no drops between the words below
        k = max(0, up(s + .6, e + .1)); b = math.radians(at + 6 * math.sin(j * 2.1))
        for m, (c, v) in enumerate(((.99, 34), (1.1, 19), (1.2, 11), (.86, 15))): v *= min(1, k * 1.8) * (1 + .3 * math.sin(j + m)); u = b + .075 * (m + 1) * math.sin(3 * j + m); x, y = far * (.4 + .72 * k ** .7) * c * math.cos(u), far * (.4 + .72 * k ** .7) * c * math.sin(u); drops += f'M{x-v:.1f} {y:.1f}a{v:.1f} {v:.1f} 0 1 1 {2*v:.1f} 0a{v:.1f} {v:.1f} 0 1 1 {-2*v:.1f} 0Z' if v > .8 else ''
    half = f'M-2 {o[0][1]:.1f}' + ''.join(f'L{x:.1f} {y:.1f}' for x, y in o) + f'L-2 {o[-1][1]:.1f}Z' + drops; return f'<g fill="{d.PUR}" transform="translate(600 690)"><path d="{half}"/><path transform="scale(-1 1)" d="{half}"/></g>'
def moving(t): return panels(t) | {'up': row(t, 0) + row(t, 1) + row(t, 2), 'great': great(t), 'low': row(t, 3) + row(t, 4) + row(t, 5)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.midnight()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    grid = lambda *j: d.grid([list(ROWS[i][1]) for i in j], -52, ROWS[j[0]][0], W, H, GAP)
    swap(grid(1, 2)); swap(grid(0), g('up')); swap(grid(3, 4, 5), g('low')); pale = f'<rect x="-60" y="-760" width="1320" height="718" fill="{d.PALE}"/>'; swap(pale, f'<svg x="-60" y="-50" width="1320" height="1570" viewBox="-60 -50 1320 1570">{g("great")}</svg>' + pale)
    b = b.replace('<text ', f'<text stroke="{d.YEL}" stroke-width="18" paint-order="stroke" stroke-linejoin="round" ').replace(f'stroke="{d.YEL}" stroke-width="18" paint-order="stroke" stroke-linejoin="round" x="600" y="1158"', 'x="600" y="1158"')      # the great blot leaves an edge around the words
    frame = lambda k: f'<svg width="{W}" height="{H}" viewBox="0 0 150 150" preserveAspectRatio="xMidYMid slice">{g("p_" + k) if k != "clock" else d.p_clock()}</svg><rect width="{W}" height="{H}" fill="none" stroke="{d.INK}" stroke-width="4"/>'
    return defs(**{f'F_{k}': frame(k) for k in {k for _, ks, _ in ROWS for k in ks}}) + b
