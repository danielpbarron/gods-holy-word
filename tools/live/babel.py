"""The QR code picture of holygods.org/tract/babel/ in motion. Heaps of bricks go up on ropes, and the tower rises storey upon storey: "Come, let us build for ourselves a city
and a tower and its top will be in the heavens" (Genesis 11:4). Then their language is confused: the letters of many languages break out over the picture, behind the title and
the code, no more bricks come, and the men turn from one another and go: "So Yehvah scattered them from there upon the face of the whole earth and they ceased building the
city" (11:7-8). The title, the code, the address and the words never move.

The fine grid of the published picture is left out, in the still as well. Daniel's iPhone refused three versions that had it as a lock screen ("Motion Not Available": IMG_1108,
IMG_1109, IMG_1107). Then, on January 1, 2027, he tried four that each changed one thing, and it played them all: this movement without the grid, and the grid with only the bricks
or only the tower moving. So the two together are what it refuses; why isn't known."""
import math, random, re
import tract_codes as tc, tract_babel as d
from tract_creatures import put
from common import D, FPS, T0, TOP, defs, go, halo, left, one_shape, shown, use, wave
NAME, FILE = 'babel', 'IMG_1104'          # Genesis 11:4
Q = random.Random(11); AT, BASE, K = 600, -92, 1.36      # where the tower stands, and how large
TOWER, GY, GA = d.tower()


# ---- the tower
def rounds():
    """Each storey of d.tower(): its parts, the height of its foot and its width there, and how high it is."""
    part = re.findall(r'<(?:path|ellipse)[^>]*/>', TOWER); assert len(part) == 28 and ''.join(part) == TOWER; y, a, o = 0, 300, []
    for i in range(5): h = 96 * (1 - .07 * i); o.append((''.join(part[6 * i:6 * i + 6]), y, a, h)); y -= h; a *= .93 * .82
    return o
ROUNDS = rounds(); RISE = [(-30, -17), (-17, -3), (-.5, 2.8), (2, 5.2), (4.6, 7.8)]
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
    for i, (x, k) in enumerate(CREW): o += use('Mate', x - k * (560 * w + 260 * a), -46 - 7 * abs(math.sin(z * .5 + i)) * min(1, w * 5) - 7 * abs(math.sin(a * 11 + i * (a > 0))), 0, .6, -k if a else k)
    return o


# ---- loads of bricks on their way up, on a rope at each side
def climbed(z, a=16, b=112, z0=-4, z1=2):
    """How far the loads have come since a lock screen began: a for each frame before z0, b for each from z1."""
    f = lambda z: a * z + (b - a) * (0 if z < z0 else (z1 - z0) * ((u := (min(z, z1) - z0) / (z1 - z0)) ** 3 - u ** 4 / 2) + max(0, z - z1)); return f(z) - f(0)
LOADS = [(66, (-560, -140, 280, 700)), (1124, (-770, -350, 70, 490))]; 
def load(i):
    """A heap of bricks in a sling, no two heaps alike."""
    r = random.Random(40 + i); o = ''
    for row, n in enumerate(((4, 3, 2), (4, 4, 1), (3, 3, 2), (4, 2, 1))[i]):
        for j in range(n): o += f'<g transform="translate({(j-(n-1)/2)*36+r.uniform(-5,5):.1f} {-12-row*21+r.uniform(-2,2):.1f}) rotate({r.uniform(-9,9) if row else 0:.1f})">' + d.B(r.choice((d.BRICK, '#c8653f', '#96401f')), d.TAR, 'M-19 -10H19V10H-19Z', 2.5) + '</g>'
    return d.L('M0 -150L-70 -4M0 -150L70 -4', d.LINE, 4) + o + d.L('M-76 0H76', d.LINE, 5)
def bricks(t):
    o = ''; c = climbed(shown(t))
    for x, ys in LOADS:
        if ys[-1] - c > -690: o += f'<path d="M{x} -700V{ys[-1]-c-150:.2f}" stroke="{d.LINE}" stroke-width="4" fill="none"/>' + ''.join(use(f'Load{i}', x, y - c) for i, y in enumerate(ys) if -690 < y - c < 2080)
    return o


# ---- the letters
ORIGIN = (600, -250)
def published():
    """Every letter of the published picture: its outline, place, turn and size."""
    return [(p, float(x), float(y), float(a), float(s)) for x, y, a, s, p in re.findall(r'translate\((\S+) (\S+)\) rotate\((\S+)\) scale\((\S+)\)" d="([^"]+)"', d.scatter(4, 34, 40, 1160, 1540, 1760, '#fff', (.4, .95), .9, 120))]
LETTERS = published(); COLORS = ('#fff', '#86aee6', '#86aee6', d.SAND)
def flung():
    """More of them, which fly out of the picture: two rings of them from the tower, and some at each side from behind the code."""
    o = []; pick = lambda: (Q.randrange(len(d.LETTERS)), Q.uniform(-40, 40), Q.choice((-1, 1)) * Q.uniform(30, 70), Q.choice(COLORS))
    for ring, (b, n) in enumerate(((4.4, 11), (6.2, 10))):
        for i in range(n): a = math.tau * (i + .5 * ring + Q.uniform(-.15, .15)) / n; o.append((*pick(), ORIGIN[0] + 70 * math.cos(a), ORIGIN[1] + 70 * math.sin(a), 960 * math.cos(a), 960 * math.sin(a), b, 12.8 + ring, Q.uniform(.9, 1.5)))
    for side in (-1, 1):
        for row, b in enumerate((4.6, 7)):
            for i in range(5): y = 250 + 185 * i + 92 * row + 40 * (side > 0); o.append((*pick(), 600 + side * 420, y, side * 330, (y - 620) * .25, b + .35 * (i * 2 % 5), b + .35 * (i * 2 % 5) + 5.4, Q.uniform(1, 1.5)))
    return o
FLUNG = flung(); BOX = (600, 1120)
def letters(t):
    z = shown(t); o = ''; a = t - T0
    for i, r, turn, c, x, y, X, Y, b, e, k in FLUNG:
        if b < z < min(e, 12.85): u = (z - b) / (e - b); o += f'<use href="#l{i}" fill="{c}" transform="translate({x+X*u:.1f} {y+Y*u:.1f}) rotate({r+turn*u:.1f}) scale({k*min(1,.3+1.5*u):.3f})"/>'
    w = left(t, 4.8, 12.85, 1.5)
    for j, (p, x, y, r, k) in enumerate(LETTERS):
        if w < 1: o += f'<use href="#p{j}" fill="#fff" opacity=".9" transform="translate({x+(BOX[0]-x)*w*.9+(7*wave(t,2,j*.37)+70*a*(x-600)/600)*(a>0):.2f} {y+(BOX[1]-y)*w+9*wave(t,2,j*.61)*(a>0):.2f}) rotate({r+(70 if j%2 else -70)*w+5*wave(t,1,j*.23)*(a>0):.2f}) scale({k*(1-.4*w):.3f})"/>'
    return o


# ---- the men below
FOLK = [(330, 130, 1, -1), (480, 480, 1, 1), (760, 760, -1, -1), (900, 1080, -1, 1), (190, -190, 1, -1), (1040, 1390, -1, 1)]      # from where to where, and which way they look
def folk(t):
    z = shown(t); o = ''; a = max(0, t - T0); w = left(t, 3.8, 12.7, 1.1)
    for i, (x, X, g, G) in enumerate(FOLK):
        p = X + (x - X) * w + (G * 150 * a if x != X else 0); turn = math.cos(math.pi * go(t, 2.6 + i * .5, 4.6 + i * .5)); b = 0 if x == X else 9 * abs(math.sin(z * .6 + i * 1.3)) * min(1, w * 6) * go(t, 3, 5)
        if -160 < p < 1360: o += use('Man', p, 1902 - b - 11 * abs(math.sin(a * 9 + i * (a > 0))) * (x != X), 0, 1.9, g if g == G else g * (turn if abs(turn) > .2 else .2))
    return o


def moving(t):
    return {'tower': tower(t), 'tools': tools(t), 'measures': measures(t), 'crew': crew(t), 'mid': bricks(t) + letters(t), 'folk': folk(t)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.babel()); g = lambda i: f'<g id="{i}"></g>'; W = d.LINE
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    swap(f'<rect {tc.ALL} fill="url(#gr)"/>')      # the grid
    poles, hoist = d.poles(-30, 0, -104, 56, W), d.hoist(W, d.BLUE); wide, high = d.dimension(192, 1008, -8), d.upright(-92, -92 + GY * 1.36, 1090)
    swap(put(TOWER, 600, -92, 1.36), g('tower')); swap(put(poles, 600 - GA * .62, -92 + (GY + 70 + GA * .2) * 1.36, 1.36)); swap(put(hoist, 600 + GA * .7, -92 + (GY + 70 + GA * .19) * 1.36, 1.36), g('tools')); swap(wide + high, g('measures'))
    swap(''.join(put(d.man(W, 1, (26, -52)), x, -46, .6, k) for x, k in CREW), g('crew') + g('mid')); swap(d.scatter(4, 34, 40, 1160, 1540, 1760, '#fff', (.4, .95), .9, 120)); swap(''.join(put(d.man(d.TAR, 1, (34, -66), (-20, -46)), x, 1902, 1.9, k) for x, k in ((130, -1), (480, 1), (760, -1), (1080, 1))), g('folk'))
    clips = ''.join(f'<clipPath id="foot{i}"><path d="M-900 -2000H900V{y:.2f}H{a:.2f}A{a:.2f} {a*.13:.2f} 0 0 1 {-a:.2f} {y:.2f}H-900Z"/></clipPath>' for i, (_, y, a, h) in enumerate(ROUNDS))
    return f'<defs>{clips}</defs>' + defs(**{f'Round{i}': r[0] for i, r in enumerate(ROUNDS)}, Poles=poles, Hoist=hoist, Wide=wide, High=high, Mate=d.man(W, 1, (26, -52)), Man=d.man(d.TAR, 1, (34, -66), (-20, -46)), **{f'Load{i}': load(i) for i in range(4)},
                **{f'l{i}': f'<path d="{p}"/>' for i, p in enumerate(d.LETTERS)}, **{f'p{j}': f'<path d="{p[0]}"/>' for j, p in enumerate(LETTERS)}) + halo(b, d.BLUE)
