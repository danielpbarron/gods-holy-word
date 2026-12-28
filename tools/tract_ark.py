"""The drawings of the tract design "Noah's ark" (tools/tracts.py, and its QR code in tools/tract_codes.py), in the manner of an old
wood-block print: flat blues, cream foam and dark outlines. They follow Genesis 6-9: the ark a long box, 300 cubits by 50 by 30, of three
floors, with its door in the side and a cover a cubit above, and no mast, oars or rudder (6:14-16); the windows of the heavens and the springs of
the deep (7:11); the mountains covered (7:19-20); the raven and the dove with the olive leaf (8:7-11); the altar (8:20) and the bow (9:13)."""
import math, random, re
from tract_creatures import P, along as along3, f, limb, put
INK, DEEP, BLUE, MID, PALE, FOAM = '#0b1c36', '#12305a', '#1f4f86', '#4c86ae', '#9cc0cd', '#f5ecd6'
WOOD, DARKW, LITW, OCHRE, RED = '#a8662f', '#4a2611', '#d2944f', '#e2b45f', '#b5301f'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
along = lambda q, n: [(x, y) for x, y, *_ in along3([(x, y, 1) for x, y in q], n)]
pts_ = lambda q: 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in q)


def claws(q, seed, size, c=FOAM, ink=INK, side=1):
    """Foam along a crest: hooked fingers that break off the edge q, and drops thrown from them."""
    r = random.Random(seed); a = []; dots = ''
    for i in range(1, len(q) - 1):
        (x0, y0), (x, y), (x1, y1) = q[i - 1], q[i], q[i + 1]; t = math.atan2(y1 - y0, x1 - x0); n = t + side * math.pi / 2
        for j in range(2):
            z = size * r.uniform(.6, 1.15); u = n + r.uniform(-.5, .3) * side; e = [(x, y, z * .3)]
            for k, b in ((.45, .2), (.85, .75), (1.05, 1.5)): e.append((x + z * k * math.cos(u - b * side * .8), y + z * k * math.sin(u - b * side * .8), z * (.24 - .15 * k)))
            a.append(limb([p if m < 3 else (p[0], p[1], .5) for m, p in enumerate(e)], 2))
        a.append(limb([(x0, y0, size * .3), (x, y, size * .36), (x1, y1, size * .3)], 1))
        if r.random() < .7: z = size * r.uniform(1.3, 2.3); dots += f'<circle cx="{f(x+z*math.cos(n+r.uniform(-.6,.6)))}" cy="{f(y+z*math.sin(n+r.uniform(-.6,.6)))}" r="{f(size*r.uniform(.05,.12))}"/>'
    d = re.sub(r'-?\d+\.\d+', lambda m: str(round(float(m[0]))), ' '.join(a)) if size > 12 else ' '.join(a)
    return f'<path fill="{ink}" stroke="{ink}" stroke-width="5" stroke-linejoin="round" d="{d}"/><g fill="{c}"><path d="{d}"/>{dots}</g>'


def great():
    """The great wave, breaking to the right; its foot is at y 0 and its lip hangs at about 300, -230."""
    O = along([(-470, 40), (-330, -50), (-200, -190), (-80, -330), (50, -410), (180, -400), (270, -330), (306, -236)], 8); I = along([(430, 40), (240, -10), (130, -90), (92, -190), (112, -275), (176, -318), (250, -296), (306, -236)], 8)
    b = f'<path fill="{BLUE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" d="{pts_(O + I[::-1])}Z"/>'
    n = len(O); mix = lambda s, i: (O[i][0] + (I[i][0] - O[i][0]) * s, O[i][1] + (I[i][1] - O[i][1]) * s)
    for s, w, c, a, z in ((.2, .05, DEEP, 0, .86), (.36, .045, PALE, .1, .9), (.5, .06, DEEP, 0, .93), (.64, .04, PALE, .06, .95), (.77, .05, DEEP, 0, .97), (.89, .03, PALE, .02, .97)):
        i0, i1 = int(a * n), int(z * n); up = [mix(s - w * math.sin(math.pi * (i - i0) / (i1 - i0)) - .004, i) for i in range(i0, i1)]; dn = [mix(s + w * math.sin(math.pi * (i - i0) / (i1 - i0)) + .004, i) for i in range(i0, i1)]; b += P(c, pts_(up + dn[::-1]) + 'Z')
    k = int(n * .5); return b + claws(I[int(n * .62):n - 1][::2], 4, 44, side=1) + claws(O[k:][::2], 7, 34, side=-1)


def swell(y, amp, seed, c=BLUE, low=700, x0=-900, x1=1800, lines=3, foam=True, wave=300):
    """A row of sea with stripes that follow it, and foam on the heads of its waves."""
    r = random.Random(seed); p1, p2 = r.uniform(0, 6), r.uniform(0, 6); h = lambda x: y - amp * (math.sin(math.tau * x / wave + p1) + .35 * math.sin(math.tau * x / wave * 2.3 + p2)); xs = range(x0, x1 + 1, 25)
    b = f'<path fill="{c}" stroke="{INK}" stroke-width="4" d="{pts_([(x, h(x)) for x in xs])}V{low}H{x0}Z"/>'
    for k in range(lines): b += L(pts_([(x, h(x) + amp * .5 * (k + 1) + amp * .22 * math.sin(x / 90 + k)) for x in xs]), (DEEP, PALE)[k % 2], amp * (.2, .1)[k % 2], 'opacity=".85"')
    if foam:
        hs = [(x, h(x)) for x in xs]
        for i in range(3, len(hs) - 5):
            if hs[i][1] < hs[i - 1][1] and hs[i][1] <= hs[i + 1][1]: b += claws(hs[i - 3:i + 5], seed + i, amp * .75, side=-1)
    return b


def ark(door=False):
    """About 420 long and 80 high, its bottom at y 0 and its middle at x 0, seen from a corner."""
    b = P(DARKW, 'M-214 4L-262 -10L-258 -78L-210 -72Z')
    side = 'M-212 0L-210 -72L200 -64L204 -2Z'; b += P(WOOD, side)
    b += P('#7c451d', 'M-212 0L-211.500 -14L203 -16L204 -2Z') + ''.join(L(f'M-211 {-72+i*9}L{201} {-64+i*7.8:.1f}', DARKW, 1.6, 'opacity=".75"') for i in range(1, 8))
    b += L('M-211 -49L201 -44M-211 -25L202 -23', LITW, 3.5) + ''.join(L(f'M{x} {-71+(x+210)*.02:.1f}L{x} -1', DARKW, 2.2, 'opacity=".8"') for x in range(-180, 200, 38))
    b += ''.join(L(f'M{x} -9L{x+1} -74', LITW, 1.6, 'opacity=".6"') for x in (-250, -236, -224)) + ''.join(L(f'M-261 {y}L-211 {y+5}', DARKW, 1.6) for y in (-62, -46, -30))
    b += (P('#160a04', 'M20 -2V-44H62V-2Z') + L('M20 -2V-44H62V-2', LITW, 3.5) + P(LITW, 'M20 -4H62L104 16H40Z') + L('M34 2H76M44 8H92', DARKW, 2)) if door else P('#8a4f22', 'M20 -3V-44H62V-3Z') + L('M20 -3V-44H62V-3M41 -44V-3M20 -30H62M20 -14H62', DARKW, 2.4)
    b += P('#1a0d06', 'M-252 -78L-206 -72L196 -64L190 -74L-200 -83Z') + ''.join(L(f'M{x} {-73+(x+210)*.02:.1f}V{-84+(x+210)*.02:.1f}', LITW, 3) for x in range(-196, 196, 28))
    b += P('#6b3a18', 'M-270 -84L-208 -80L212 -71L196 -88L-184 -104L-236 -104Z') + P(LITW, 'M-270 -84L-208 -80L212 -71L212 -76L-206 -86L-270 -90Z') + ''.join(L(f'M{x} {-86+(x+210)*.022:.1f}L{x+16} {-102+(x+210)*.03:.1f}', DARKW, 1.8, 'opacity=".7"') for x in range(-190, 196, 26))
    return f'<g stroke="{INK}" stroke-width="7" stroke-linejoin="round" fill="{INK}"><path d="M-214 4L-262 -10L-270 -84L-236 -104L-184 -104L196 -88L212 -71L204 -2Z"/></g>{b}'


def rain(seed, n, y0, y1, c=PALE, w=2, o=.55, x0=-900, x1=1800, lean=.22):
    r = random.Random(seed); d = ''
    for _ in range(n): x, y, z = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(26, 90); d += f'M{x:.0f} {y:.0f}l{-z*lean:.0f} {z:.0f}'
    return L(d, c, w, f'opacity="{o}"')
def cloud(x, y, s, seed, c='#243a5c', edge=INK, lit='#4a688f'):
    r = random.Random(seed); q = [(-150, 0, 40), (-100, -30, 54), (-34, -48, 66), (40, -40, 60), (104, -18, 50), (154, 6, 34)]; q = [(a, b, k * r.uniform(.88, 1.12)) for a, b, k in q]
    g = ''.join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(k)}"/>' for a, b, k in q) + '<rect x="-190" y="-6" width="380" height="46" rx="23"/>'
    arcs = ''.join(f'M{f(a-k*j)} {f(b)}A{f(k*j)} {f(k*j)} 0 0 1 {f(a+k*j*.5)} {f(b-k*j*.86)}' for a, b, k in q for j in (.74, .5))
    return f'<g transform="translate({x} {y}) scale({s})"><g fill="{edge}" stroke="{edge}" stroke-width="7">{g}</g><g fill="{c}">{g}</g>{L(arcs, lit, 4)}</g>'
def pour(x, y, w, h, c=PALE):
    """A window of the heavens opened: water let down in a column."""
    r = random.Random(x); return f'<path fill="{c}" opacity=".5" d="M{x-w*.35} {y}H{x+w*.35}L{x+w*.62-h*.1} {y+h}H{x-w*.62-h*.1}Z"/>' + L(''.join(f'M{x+k*w*.35:.0f} {y}L{x+k*w*.6-h*.1:.0f} {y+h}' for k in [r.uniform(-.95, .95) for _ in range(9)]), FOAM, 2, 'opacity=".75"')


def peaks(y, seed, c, line, h=150, low=400, x0=-900, x1=1800, snow=None, step=210):
    r = random.Random(seed); b = ''; x = x0
    while x < x1:
        t, w = h * r.uniform(.6, 1.1), step * r.uniform(.75, 1.15); L1 = [(x - w, y), (x - w * .5, y - t * .42), (x - w * .2, y - t * .8), (x, y - t), (x + w * .16, y - t * .74), (x + w * .55, y - t * .36), (x + w, y)]
        b += P(c, pts_(L1) + f'V{low}H{x-w:.0f}Z') + L(pts_(L1), INK, 3.5) + L(''.join(f'M{x+k*w*.1:.0f} {y-t*(.82-abs(k)*.1):.0f}q{r.uniform(-14,14):.0f} {t*.2:.0f} {k*w*.12:.0f} {t*r.uniform(.3,.5):.0f}' for k in (-2, -1, 0, 1, 2)), line, 3, 'opacity=".7"')
        if snow: b += P(snow, pts_([(x, y - t), (x - w * .2, y - t * .8), (x - w * .11, y - t * .74), (x - w * .03, y - t * .8), (x + w * .05, y - t * .7), (x + w * .16, y - t * .74)]) + 'Z')
        x += w * r.uniform(.8, 1.25)
    return b
def city(seed, y, c, edge, low=400, x0=-900, x1=1800):
    """What men had built, empty now under the water."""
    r = random.Random(seed); b = ''; x = x0
    while x < x1:
        w, h, k = r.uniform(54, 110), r.uniform(50, 150), r.randrange(4); x_ = round(x); w = round(w); h = round(h)
        if k == 3: g = f'M{x_} {low}' + ''.join(f'V{y-h*(i+1)*.3:.0f}h{w*.14:.0f}' for i in range(3)) + f'h{w*.3:.0f}' + ''.join(f'V{y-h*(2-i)*.3:.0f}h{w*.14:.0f}' for i in range(3)) + f'V{low}Z'
        elif k == 2: g = f'M{x_} {low}V{y-h*.7:.0f}Q{x_+w/2:.0f} {y-h*1.35:.0f} {x_+w} {y-h*.7:.0f}V{low}Z'
        else: g = f'M{x_} {low}V{y-h}' + f'h{w/7:.1f}v9h{w/7:.1f}v-9' * 3 + f'h{w/7:.1f}V{low}Z'
        b += f'<path fill="{c}" stroke="{edge}" stroke-width="3" d="{g}"/>'
        for i in range(int(h // 44)):
            for j in range(2 if w > 76 else 1): X = x + w * ((j + 1) / (3 if w > 76 else 2)); b += P(edge, f'M{X-7:.0f} {y-h*.55+i*40+20:.0f}v-14q7 -9 14 0v14Z')
        x += w * r.uniform(.96, 1.5)
    return b
def bubbles(seed, n, y0, y1, c=PALE, x0=-880, x1=1780): r = random.Random(seed); return f'<g fill="none" stroke="{c}" stroke-width="2.2" opacity=".7">' + ''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(2,9):.1f}"/>' for _ in range(n)) + '</g>'
def spring(h, seed=1):
    """One of the springs of the great deep, broken up."""
    r = random.Random(seed); jets = [limb([(x * .2, 0, 13), (x * .5, -h * .5 * k, 11), (x * .8, -h * k * .85, 7), (x, -h * k, 1)]) for x, k in ((-60, .72), (-28, .92), (0, 1.05), (32, .88), (66, .7))]
    d = ' '.join(jets); return P(INK, 'M-120 14L-70 -4L-40 8L-10 -10L30 6L64 -8L124 14L70 30L20 22L-30 34L-80 26Z') + f'<path fill="{INK}" stroke="{INK}" stroke-width="6" d="{d}"/>' + P(PALE, d) + L(f'M0 -4V{-h*.9:.0f}M-14 -6Q-24 {-h*.5:.0f} -30 {-h*.8:.0f}M14 -6Q26 {-h*.4:.0f} 34 {-h*.76:.0f}', FOAM, 5) + ''.join(claws([(x - 16, -h * k + 9), (x - 7, -h * k + 1), (x + 3, -h * k - 1), (x + 13, -h * k + 8)], seed + i, 19, side=-1) for i, (x, k) in enumerate(((-60, .7), (66, .68), (-28, .9), (32, .86), (0, 1.02))))


def bird(c, edge, leaf=False):
    """Flying to the left."""
    b = f'<g stroke="{edge}" stroke-width="3" stroke-linejoin="round" fill="{c}"><path d="{limb([(-50, -6, 3), (-34, -8, 10), (0, 0, 14), (34, 6, 7), (74, 12, 11), (84, 14, 1)])}"/><path d="M-12 -4C-10 -50 14 -86 58 -104C54 -84 56 -76 50 -66C54 -56 44 -48 42 -42C44 -30 30 -10 18 0Z"/><path d="M-6 0C-22 -30 -26 -60 -14 -92C2 -76 14 -50 16 -6Z"/></g>' + P(edge, 'M-52 -9L-66 -3L-51 -1Z') + f'<circle cx="-40" cy="-11" r="2.4" fill="{edge}"/>'
    return b + (L('M-62 -4Q-72 8 -88 8', '#4d6b22', 3) + P('#7c9a35', 'M-70 2q-4 -14 -16 -14q2 12 16 14ZM-74 6q0 14 -12 18q-4 -12 12 -18ZM-84 8q-8 -8 -20 -2q8 10 20 2Z') if leaf else '')
def altar():
    r = random.Random(6); b = ''
    for i, (w, y) in enumerate(((150, 0), (136, -28), (120, -56))):
        x = -w / 2
        while x < w / 2 - 8: k = min(r.uniform(28, 46), w / 2 - x); b += f'<rect x="{x:.0f}" y="{y-28}" width="{k:.0f}" height="28" rx="7" fill="{r.choice(["#b9a98c", "#a3937a", "#cbbd9f"])}" stroke="{INK}" stroke-width="3"/>'; x += k
    fl = lambda s, c: P(c, limb([(-34 * s, -84, 16 * s), (-40 * s, -84 - 40 * s, 10 * s), (-26 * s, -84 - 84 * s, 1)]), limb([(0, -84, 22 * s), (6 * s, -84 - 60 * s, 14 * s), (-4 * s, -84 - 124 * s, 1)]), limb([(34 * s, -84, 16 * s), (42 * s, -84 - 36 * s, 9 * s), (30 * s, -84 - 78 * s, 1)]))
    return P('#e9dfca', limb([(0, -180, 10), (26, -250, 20), (-10, -330, 26), (40, -430, 34), (10, -560, 20)])) + fl(1, RED) + fl(.62, OCHRE) + b + L('M-56 -88L50 -92M-46 -94L58 -86', DARKW, 10)
def bow(x, y, r, w=13, cs=('#b5301f', '#dc7a2c', '#ecc452', '#6f9a4a', '#3f82b0', '#26508c', '#5b3a7c')): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r-i*w}" fill="none" stroke="{c}" stroke-width="{w+.6}"/>' for i, c in enumerate(cs))


# the beasts, plain shapes that walk to the right, with their feet at y 0
def beasts(c, tusk=FOAM):
    legs = lambda xs, top, w, d=5: [limb([(x, top, w * 1.35), (x + (d if i % 2 else -d) * .5, top * .5, w), (x + (d if i % 2 else -d), -4, w * .85), (x + (d if i % 2 else -d) + w * .5, -3, w * .85)]) for i, x in enumerate(xs)]
    return {
     'elephant': P(c, limb([(-72, -76, 22), (-34, -92, 40), (12, -92, 40), (48, -100, 30), (74, -98, 24), (90, -76, 13), (96, -44, 9), (98, -18, 6), (108, -10, 4)]), *legs((-66, -44, 22, 44), -56, 12), limb([(-90, -88, 4), (-100, -60, 3), (-98, -44, 4)])) + L('M46 -116C30 -108 30 -74 50 -66', tusk, 2.5, 'opacity=".5"') + L('M88 -66Q100 -54 114 -58', tusk, 5),
     'camel': P(c, limb([(-58, -84, 13), (-30, -86, 24), (6, -84, 24), (34, -80, 16), (54, -76, 9), (72, -98, 8), (76, -126, 8), (90, -134, 9), (108, -128, 5)]), limb([(-46, -98, 12), (-30, -128, 7), (-22, -130, 5), (-14, -98, 12)]), limb([(0, -98, 12), (12, -126, 7), (18, -126, 5), (28, -94, 10)]), *legs((-54, -40, 22, 36), -70, 7), limb([(-68, -84, 3), (-76, -56, 2)])),
     'giraffe': P(c, limb([(-50, -96, 14), (-20, -104, 21), (18, -112, 22), (36, -134, 15), (54, -184, 9), (68, -226, 8), (84, -232, 8), (104, -222, 4)]), limb([(70, -232, 2.5), (68, -250, 3)]), *legs((-50, -36, 20, 34), -84, 6), limb([(-62, -100, 2.5), (-70, -66, 3)])),
     'lion': P(c, limb([(-56, -54, 13), (-20, -56, 16), (20, -58, 18), (44, -68, 15), (66, -72, 9)]), limb([(26, -56, 16), (34, -78, 18), (46, -72, 22)]), *legs((-52, -40, 22, 36), -44, 7), limb([(-66, -58, 3), (-86, -44, 2.5), (-98, -58, 2.5), (-104, -62, 6)])),
     'sheep': P(c, limb([(-34, -40, 12), (-14, -44, 18), (12, -44, 18), (28, -44, 12)]), limb([(28, -52, 8), (42, -58, 8), (56, -50, 4)]), *legs((-30, -20, 14, 24), -30, 4, 3)),
     'ox': P(c, limb([(-68, -72, 14), (-34, -74, 23), (8, -76, 25), (36, -80, 20), (58, -74, 13), (78, -60, 7)]), *legs((-62, -44, 20, 36), -54, 8), limb([(-82, -74, 3), (-90, -44, 2.5), (-90, -34, 4)])) + L('M58 -86Q64 -108 84 -106M54 -86Q50 -106 62 -114', c, 5)}
