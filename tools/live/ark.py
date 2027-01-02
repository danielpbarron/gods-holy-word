"""The QR code picture of holygods.org/tract/ark/ in motion. It is day, and the ark stands on the dry ground before the mountains; the beasts and the birds go in two by two, and
the door is shut (Genesis 7:14-16; a lock screen doesn't show this first second). Then "all the springs of the great deep were broken up and the windows of the heavens were opened" (7:11): water shoots up out of the earth beside the code, clouds come together, and the rain falls down over the
whole picture. "And the waters increased and lifted up the ark, and it rose up high from the earth" (7:17): we go up with it, so the mountains sink down behind the title and the
code until the waters have "covered all the high mountains which were under all the heavens" (7:19). The title, the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_ark as d
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE = 'ark', 'IMG_0717'            # Genesis 7:17
Q = random.Random(7)


def along(z, *k):
    """A smooth way through the frames and values k."""
    if z <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if z < b: return x + (y - x) * soft((z - a) / (b - a))
    return k[-1][1]


# ---- the earth, and how it goes down under the water
LAND = [  # of the far mountains, the nearer ones and the ground: the height of their foot, how high they are, how wide, the seed, their colors by day and in the storm, and when they are gone
    ('Far', 1120, 1010, 430, 12, ('#9db9bd', '#7d9da6', d.FOAM), ('#3d6381', '#2b4c69', '#a9c3cf'), 12.7), ('Near', 1560, 820, 380, 5, ('#7f9c6e', '#62804f', None), ('#2c4f5c', '#1d3a49', None), 11.6), ('Low', 1800, 210, 330, 9, ('#a9a468', '#86823f', None), ('#3c5450', '#2a403f', None), 9.4)]
def sunk(t, end): return 1900 * (1 - left(t, 1.6, end, 1.1))
def land(t):
    """The sky of that day, and the mountains."""
    k = 1 - go(t, .6, 7.4); o = '' if k <= 0 else f'<rect x="-50" y="-760" width="1300" height="3000" fill="url(#day)" opacity="{k:.3f}"/>'
    for i, *_, end in LAND:
        y = sunk(t, end)
        if y < 1890: o += use(i + 'Storm', 0, y) + (use(i + 'Day', 0, y, o=k) if k > 0 else '')
    return o
SPRINGS = [(66, 1.35, 1.72, .9), (1136, 1.35, 1.66, 1.5), (300, 1.2, .5, 2.2), (980, 1.1, .42, .5), (1010, 1.1, 1.9, 2.6), (190, 1.1, 1.85, 3)]
def springs(t):
    z = shown(t); o = ''
    for x, w, h, s in SPRINGS:
        k = go(t, s, s + 3.2); y = sunk(t, 11.5)
        if k > 0 and y < 1880: o += f'<g transform="translate({x} {1880+y:.1f}) scale({w} {h*(k**.7)*(1+.05*math.sin(z*2.2+x)):.3f})"><use href="#Spring"/></g>'
    return o


# ---- the heavens
CLOUDS = ((330, -610, 1.6), (960, -620, 1.6), (60, -480, 1.5), (620, -450, 1.7), (1190, -470, 1.5), (300, -300, 1.4), (900, -290, 1.5)); COME = ((-900, -9, 6), (950, -8, 7), (-800, -4, 9), (1300, -2, 11), (760, -5, 8.4), (-1000, 1, 12.6), (1020, .4, 12.2))
def clouds(t):
    o = ''; a = max(0, t - T0)
    for i, ((x, y, _), (far, s, e)) in enumerate(zip(CLOUDS, COME)):
        w = left(t, s, e, 1.1)
        if w < 1: o += f'<use href="#c{i}" transform="translate({far*w - far*.05*a + 14*wave(t, 1, i*.17)*(a > 0):.2f} {-60*w:.2f})"/>'
    return o
COLUMNS = ((60, 1.4), (420, 2.4), (800, 1.9), (1180, 1))
def pours(t):
    """The windows of the heavens: four columns of water, and what comes down in them."""
    z = shown(t); o = ''
    for x, s in COLUMNS:
        h = 2700 * go(t, s, s + 4.6)
        if h <= 0: continue
        flow = f'<use href="#f{x}" stroke-dashoffset="{-205*z:.0f}" opacity="{.9*(left(t, 10.4, 13, 1) if t <= T0 else .55*min(1, (t-T0)*4)):.3f}"/>' if abs(t - T0) > .001 else ''
        o += f'<svg x="-300" y="-760" width="1900" height="{h+20:.0f}" viewBox="-300 -760 1900 {h+20:.0f}"><use href="#w{x}"/>{flow}</svg>'
    return o
H, W, LEAN = 2340, 1360, .22
def falling(gid, dy, o=1):
    """Rain that fills the picture, dy farther down than where it is drawn."""
    dy %= H; dx = -LEAN * dy % W; return ''.join(use(gid, dx - W * i, dy - H * j, o=o) for i in (0, 1) for j in (0, 1)) if dy > .01 else use(gid)
def rain(t):
    z = shown(t); k = go(t, .8, 3); o = '' if k <= 0 else falling('Rain', (172 if t < T0 else 130) * (z - 13), k)
    k = go(t, 1.6, 4) * left(t, 10.2, 13, .9) if t < T0 else .5 * min(1, (t - T0) * 3)
    return o + (''.join(falling(f'Heavy{i}', v * (z - 13) + 500 * i + 7, k) for i, v in ((0, 290), (1, 355))) if k > 0 else '')


# ---- the waters, and the ark
def sea(t, i, dx, up):
    """A row of the sea: it comes up from below, and heaves."""
    z = shown(t); a = max(0, t - T0); w = left(t, 2.2, 9 + i, 1); on = min(1, left(t, 7, 12.9, 1) * 2)
    return use(f's{i}', dx * math.sin(z * .62 + i * 2) * on + 60 * wave(t, 1, .1 + i * .3) * (a > 0) * .6, 560 * w - up * math.sin(max(0, z - 3) * .68 + i * 1.5) * on * (1 - w) + 15 * wave(t, 2, i * .31) * (a > 0))
def great(t):
    w = left(t, 3.4, 12.8, 1.15); a = max(0, t - T0); return '' if w >= 1 else f'<g transform="translate({330 - 900*w + 46*wave(t,1,.05)*(a>0):.2f} {1980 + 260*w*w - 120*math.sin(math.pi*w) + 16*wave(t,2,.2)*(a>0):.2f}) rotate({-14*w + 2*wave(t,1,.3)*(a>0):.2f}) scale({1.22 - .35*w:.4f})"><use href="#Great"/></g>'
SHUT = -5; PAIRS = (('sheep', .62), ('lion', .56), ('ox', .5), ('camel', .44), ('elephant', .5), ('giraffe', .34)); DOOR = 804
def beasts(t):
    """Two of each, on their way to the door."""
    z = shown(t); o = ''
    for i, (n, k) in enumerate(PAIRS):
        for j in (0, 1):
            x = DOOR - 40 + 42 * (z + 31.5 - i * 3.6 - j * 1.5); u = min(1, max(0, (x - 730) / 74))
            if -80 < x < DOOR: o += use('B' + n, x, 1896 - 26 * u - 5 * abs(math.sin(z * .9 + i + j * 1.4)), 0, k * (1 - .42 * u))
    return o
def birds(t):
    z = shown(t); o = ''
    for i in range(7):
        u = (z + 36 - (i // 2) * 4.4 - i % 2 * .9) / 17
        if 0 < u < 1: o += use('Bird', -90 + 850 * u ** 1.25, -560 + 120 * (i // 2) + (2330 - 120 * (i // 2)) * u ** 1.6 + 16 * math.sin(z * .8 + i), 24 + 30 * u, 1.15 * (1 - .68 * u), -1)
    return o
def ark(t):
    z = shown(t); a = max(0, t - T0); x = along(z, (3.4, 744), (6, 690), (8.6, 770), (10.8, 700), (12.8, 720)); y = along(z, (3.4, 1850), (6, 1652), (8.6, 1838), (10.8, 1740), (12.8, 1840)); r = along(z, (3.4, 1), (6, 13), (8.6, -19), (10.8, 6), (12.8, -7))
    return f'<g transform="translate({x + 20*wave(t,1,.2)*(a>0):.2f} {y + 20*wave(t,2,.05)*(a>0):.2f}) rotate({r + 4*wave(t,2,.3)*(a>0):.2f}) scale(1.5)"><use href="#{"Ark" if z > SHUT else "Open"}"/></g>' + (beasts(t) if z <= SHUT else '')
def ground(t):
    """The ground it stands on."""
    y = sunk(t, 8.4); k = 1 - go(t, .6, 7.4); return '' if y > 700 else use('GroundStorm', 0, y) + (use('GroundDay', 0, y, o=k) if k > 0 else '')


def moving(t):
    return {'land': land(t), 'pours': pours(t), 'rain': rain(t), 'springs': springs(t) + birds(t), 'clouds': clouds(t), 'sea1': sea(t, 0, 80, 120), 'great': great(t), 'ground': ground(t), 'ark': ark(t), 'sea2': sea(t, 1, 85, 130) + sea(t, 2, 80, 110)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.ark()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    pour = [d.pour(x, -560, 150, 2400) for x, _ in COLUMNS]; rained = d.rain(1, 420, -640, 1700, x0=-60, x1=1300, w=3); cs = [d.cloud(x, y, k, i) for i, (x, y, k) in enumerate(CLOUDS, 1)]
    one, two, three = d.swell(1700, 40, 3, d.MID, 2200, -100, 1300), d.swell(1880, 40, 5, d.BLUE, 2200, -100, 1300, wave=420), d.swell(2010, 32, 9, d.DEEP, 2200, -100, 1300, wave=360)
    sky = re.search(r'</defs>(<rect [^>]*fill="url\(#sk\)"/>)', b)[1]; swap(sky, sky + g('land')); swap(''.join(pour), g('pours')); swap(rained, g('rain') + g('springs')); swap(''.join(cs), g('clouds'))
    swap(one, g('sea1')); swap(f'<g transform="translate(330 1980) scale(1.22)">{d.great()}</g>', g('great')); swap(f'<g transform="translate(720 1840) rotate(-7) scale(1.5)">{d.ark()}</g>', g('ground') + g('ark')); swap(two + three, g('sea2'))
    heavy = lambda seed: d.L(''.join(f'M{r.uniform(-60,1300):.0f} {r.uniform(-640,1700):.0f}l{-z*LEAN:.0f} {z:.0f}' for r in [random.Random(seed)] for z in [r.uniform(120, 300) for _ in range(85)]), d.FOAM, 6, 'opacity=".62"')
    low = lambda s: re.sub(r'V2200H', 'V3000H', s); lines = lambda p: re.search(r'<path fill="none"[^>]* d="([^"]+)"', p)[1]; floor = lambda c, e: f'<path fill="{c}" stroke="{d.INK}" stroke-width="5" d="M-60 1872L160 1852L420 1866L700 1850L960 1868L1260 1846V3200H-60Z"/>' + d.L('M60 1900L220 1892M330 1912L520 1898M640 1894L820 1906M930 1902L1120 1890', e, 6)
    return '<defs><linearGradient id="day" x2="0" y2="1"><stop stop-color="#7fb4c9"/><stop offset=".45" stop-color="#cfe0d6"/><stop offset=".8" stop-color="#f3e4bd"/></linearGradient></defs>' + defs(
        **{i + n: d.peaks(y, s, c[0], c[1], h, 3600, -260, 1460, c[2], w) for i, y, h, w, s, day, storm, _ in LAND for n, c in (('Day', day), ('Storm', storm))}, GroundDay=floor('#c2b06b', '#93843f'), GroundStorm=floor('#4b5a4c', '#33423c'),
        Spring=d.spring(1000), Rain=rained, Heavy0=heavy(3), Heavy1=heavy(4), Great=d.great(), Ark=d.ark(), Open=d.ark(True), Bird=d.bird(d.FOAM, d.INK), **{'B' + n: q for n, q in d.beasts(d.INK).items()}, s0=low(one), s1=low(two), s2=low(three), **{f'c{i}': c for i, c in enumerate(cs)}, **{f'w{x}': p for (x, _), p in zip(COLUMNS, pour)},
        ) + '<defs>' + ''.join(f'<path id="f{x}" fill="none" stroke="{d.FOAM}" stroke-width="6" stroke-linecap="round" stroke-dasharray="230 390" d="{lines(p)}"/>' for (x, _), p in zip(COLUMNS, pour)) + '</defs>' + b
