"""The QR code picture of holygods.org/tract/babel/ in motion. Bricks go up through the whole picture, and the tower rises storey upon storey: "Come, let us build for
ourselves a city and a tower and its top will be in the heavens" (Genesis 11:4). Then their language is confused: the letters of many languages break out over the picture,
behind the title and the code, the bricks that were on the way up fall down again, and the men turn from one another and go: "So Yehvah scattered them from there upon the face
of the whole earth and they ceased building the city" (11:7-8). The title, the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_babel as d
from tract_creatures import put
from common import D, FPS, T0, TOP, defs, go, halo, left, one_shape, shown, use, wave
NAME, FILE = 'babel', 'IMG_1108'          # Genesis 11:8
Q = random.Random(11); CEASE = 7.2; AT, BASE, K = 600, -92, 1.36      # the frame in which they cease building; where the tower stands, and how large
TOWER, GY, GA = d.tower()


# ---- the tower
def rounds():
    """Each storey of d.tower(): its parts, the height of its foot and its width there, and how high it is."""
    part = re.findall(r'<(?:path|ellipse)[^>]*/>', TOWER); assert len(part) == 28 and ''.join(part) == TOWER; y, a, o = 0, 300, []
    for i in range(5): h = 96 * (1 - .07 * i); o.append((''.join(part[6 * i:6 * i + 6]), y, a, h)); y -= h; a *= .93 * .82
    return o
ROUNDS = rounds(); RISE = [(-4.6, .4), (.2, 2.4), (1.9, 4.2), (3.7, 6), (5.4, 7.6)]
def tower(t):
    """Every storey comes up out of the one below it."""
    o = ''
    for i, (_, y, a, h) in enumerate(ROUNDS):
        w = left(t, *RISE[i], 1.2)
        if w <= 0: o += use(f'Round{i}', AT, BASE, 0, K)
        elif w < 1: o += f'<g transform="translate({AT} {BASE}) scale({K})" clip-path="url(#foot{i})"><use href="#Round{i}" transform="translate(0 {w*(h+a*.13):.2f})"/></g>'
    return o
def tools(t):
    p, h = left(t, 6.2, 9), left(t, 6.8, 11.6, 1.3); up = 70 * K + BASE + GY * K; s = wave(t, 2, 0) * (t > T0) * 1.5
    return ('' if p >= 1 else f'<g transform="translate({AT-GA*.62:.2f} {up+GA*.2*K:.2f}) scale({K} {K*(1-p):.4f})"><use href="#Poles"/></g>') + ('' if h >= 1 else f'<g transform="translate({AT+GA*.7:.2f} {up+GA*.19*K:.2f}) rotate({s-64*h:.2f}) scale({K*(1-h*.7):.4f})"><use href="#Hoist"/></g>')
def measures(t):
    a, b = 1 - left(t, 5, 10.5), 1 - left(t, 5.5, 11.5); return ('' if a <= 0 else f'<g transform="translate(600 0) scale({a:.4f} 1) translate(-600 0)"><use href="#Wide"/></g>') + ('' if b <= 0 else f'<g transform="translate(0 {BASE}) scale(1 {b:.4f}) translate(0 {-BASE})"><use href="#High"/></g>')
CREW = ((300, 1), (370, 1), (820, -1), (900, -1), (60, 1), (1150, -1))
def crew(t):
    z = shown(t); a = max(0, t - T0 - .12); w = left(t, -12, 12.4, 1); o = ''
    for i, (x, k) in enumerate(CREW): o += use('Mate', x - k * (560 * w + 260 * a), -46 - 12 * abs(math.sin(z * .8 + i)) * min(1, w * 5) - 7 * abs(math.sin(a * 11 + i * (a > 0))), 0, .6, -k if a else k)
    return o


# ---- bricks on their way up to the tower, and down again
EDGE = lambda: Q.choice((Q.uniform(4, 118), Q.uniform(1084, 1194)))
STREAM = [(EDGE() if i % 5 else Q.uniform(150, 1050), -48 + i * .2 + Q.uniform(-.2, .2), AT + Q.uniform(-190, 190), Q.uniform(-330, -130), Q.uniform(-14, 14), Q.uniform(-50, 50)) for i in range(275)]; SPEED = 165
def bricks(t):
    z = shown(t); o = ''
    for x, s, X, end, a, turn in STREAM:
        u = min(z, CEASE) - s; f = max(0, z - CEASE - .1 * (turn % 3))
        if u <= 0: continue
        y = 1900 - SPEED * u
        if y < end: continue
        k = min(1, max(0, (330 - y) / 480)); x += (X - x) * k * k * (3 - 2 * k); y += -SPEED * .8 * f + 118 * f * f; x += turn * .7 * f
        if y < 1960 and t < T0: o += use('Brick', x, y, a + 9 * math.sin(z * .7 + s * 9) * (f == 0) + turn * f, 1 - .35 * k)
    return o


# ---- the letters
ORIGIN = (600, -250)
def published():
    """Every letter of the published picture: its outline, place, turn and size."""
    return [(p, float(x), float(y), float(a), float(s)) for x, y, a, s, p in re.findall(r'translate\((\S+) (\S+)\) rotate\((\S+)\) scale\((\S+)\)" d="([^"]+)"', d.scatter(4, 34, 40, 1160, 1540, 1760, '#fff', (.4, .95), .9, 120))]
LETTERS = published(); COLORS = ('#fff', '#a9cbf7', d.SAND, '#fff', '#ffb765')
def flung():
    """More of them, which fly out of the picture on every side: some from the tower, some out from behind the code."""
    o = []
    for i in range(150):
        if i % 2: x, y, a = 600 + Q.uniform(-60, 60), Q.uniform(230, 1180), Q.uniform(-.75, .75) + (0 if i % 4 == 1 else math.pi); x += 330 * math.cos(a)
        else: x, y, a = ORIGIN[0] + Q.uniform(-120, 120), ORIGIN[1] + Q.uniform(-160, 120), Q.uniform(0, math.tau)
        c, s = math.cos(a), math.sin(a); far = min(((1330 if c > 0 else -130) - x) / c if abs(c) > .01 else 9e9, ((2040 if s > 0 else -810) - y) / s if abs(s) > .01 else 9e9); b = CEASE - .9 + Q.uniform(0, 3.4)
        o.append((Q.randrange(len(d.LETTERS)), x, y, c * far, s * far, b, min(12.8, b + Q.uniform(3, 4.4)), Q.uniform(-50, 50), Q.uniform(-200, 200), Q.uniform(.9, 2), Q.choice(COLORS)))
    return o
FLUNG = flung()
def letters(t):
    z = shown(t); o = ''; a = t - T0
    for i, x, y, X, Y, b, e, r, turn, k, c in FLUNG:
        if b < z < e: u = (z - b) / (e - b); o += f'<use href="#l{i}" fill="{c}" transform="translate({x+X*u:.1f} {y+Y*u:.1f}) rotate({r+turn*u:.1f}) scale({k*min(1,.25+1.6*u):.3f})"/>'
    for j, (p, x, y, r, k) in enumerate(LETTERS):
        b = CEASE - .8 + j * 1.9 % 2.6; w = left(t, b, 12.85, 1.5)
        if w < 1: o += f'<use href="#p{j}" fill="#fff" opacity=".9" transform="translate({x+(ORIGIN[0]-x)*w+(7*wave(t,2,j*.37)+70*a*(x-600)/600)*(a>0):.2f} {y+(ORIGIN[1]-y)*w+9*wave(t,2,j*.61)*(a>0):.2f}) rotate({r+(260 if j%2 else -260)*w+5*wave(t,1,j*.23)*(a>0):.2f}) scale({k*(1+1.3*math.sin(math.pi*w)):.3f})"/>'
    return o


# ---- the men below
FOLK = [(372, 130, 1, -1, 7.6), (480, 480, 1, 1, 0), (760, 760, -1, -1, 0), (872, 1080, -1, 1, 7.3)]; GONE = [(262, -190, 1, -1, 7), (150, -260, 1, -1, 7.9), (985, 1390, -1, 1, 6.8), (1092, 1450, -1, 1, 7.7)]
def folk(t):
    z = shown(t); o = ''; a = max(0, t - T0)
    for i, (x, X, g, G, s) in enumerate(GONE + FOLK):
        w = left(t, s, 12.7, 1) if s else 0; on = z < 12.7 and (w < 1 or z < CEASE); p = X + (x - X) * w + (G * 150 * a if abs(X - 600) > 300 else 0)
        if -160 < p < 1360: o += use('Man', p, 1902 - 24 * on * abs(math.sin(z * .75 + i * 1.3)) - 11 * abs(math.sin(a * 9 + i * (a > 0))) * (abs(X - 600) > 300), 4 * on * math.sin(z * 1.5 + i), 1.9, G if s and w < 1 else g if s else g)
    return o


def moving(t):
    return {'tower': tower(t), 'tools': tools(t), 'measures': measures(t), 'crew': crew(t), 'mid': bricks(t) + letters(t), 'folk': folk(t)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.babel()); g = lambda i: f'<g id="{i}"></g>'; W = d.LINE
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    poles, hoist = d.poles(-30, 0, -104, 56, W), d.hoist(W, d.BLUE); wide, high = d.dimension(192, 1008, -8), d.upright(-92, -92 + GY * 1.36, 1090)
    swap(put(TOWER, 600, -92, 1.36), g('tower')); swap(put(poles, 600 - GA * .62, -92 + (GY + 70 + GA * .2) * 1.36, 1.36)); swap(put(hoist, 600 + GA * .7, -92 + (GY + 70 + GA * .19) * 1.36, 1.36), g('tools')); swap(wide + high, g('measures'))
    swap(''.join(put(d.man(W, 1, (26, -52)), x, -46, .6, k) for x, k in CREW), g('crew') + g('mid')); swap(d.scatter(4, 34, 40, 1160, 1540, 1760, '#fff', (.4, .95), .9, 120)); swap(''.join(put(d.man(d.TAR, 1, (34, -66), (-20, -46)), x, 1902, 1.9, k) for x, k in ((130, -1), (480, 1), (760, -1), (1080, 1))), g('folk'))
    clips = ''.join(f'<clipPath id="foot{i}"><path d="M-900 -2000H900V{y:.2f}H{a:.2f}A{a:.2f} {a*.13:.2f} 0 0 1 {-a:.2f} {y:.2f}H-900Z"/></clipPath>' for i, (_, y, a, h) in enumerate(ROUNDS))
    return f'<defs>{clips}</defs>' + defs(**{f'Round{i}': r[0] for i, r in enumerate(ROUNDS)}, Poles=poles, Hoist=hoist, Wide=wide, High=high, Mate=d.man(W, 1, (26, -52)), Man=d.man(d.TAR, 1, (34, -66), (-20, -46)), Brick=d.B(d.BRICK, d.TAR, 'M-58 -20H58V20H-58Z', 4),
                **{f'l{i}': f'<path d="{p}"/>' for i, p in enumerate(d.LETTERS)}, **{f'p{j}': f'<path d="{p[0]}"/>' for j, p in enumerate(LETTERS)}) + halo(b, d.BLUE)
