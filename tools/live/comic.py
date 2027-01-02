"""The QR code picture of holygods.org/tract/comic/ in motion: "And he sent his arrows and scattered them, and lightnings he multiplied and troubled them" (Psalm 18:14). Bolts shoot down past the code on
either side and strike the city, the rays turn, and the bursts behind the words leap out and settle. The title, the code, the address and the words never move. The fine dots of the print are left
out: Daniel's iPhone refused the Tower of Babel for a fine pattern like that behind so much movement."""
import math, random, re
import tract_codes as tc
from common import D, FPS, T0, TOP, defs, go, left, shown, soft, use, wave
NAME, FILE = 'comic', 'IMG_1814'          # Psalm 18:14
TAU, INK, YEL, RED = math.tau, 'stroke="#111" stroke-width="13" stroke-linejoin="miter"', '#ffd91a', '#e5141d'
R4 = random.Random(4)
def points(cx, cy, rx, ry, n, inn): return [(cx, cy, rx * k * math.cos(math.pi * i / n), ry * k * math.sin(math.pi * i / n)) for i in range(2 * n) for k in [(inn if i % 2 else 1) * R4.uniform(.93, 1.05)]]
BURST = [points(600, 70, 640, 285, 20, .8), points(600, 1396, 600, 262, 18, .86)]        # the two bursts of tract_codes.comic(), in its order
HIT = (4.2, 5.7, 8.3, 9.6)                # when a bolt strikes the city
WHERE = ((72, 1716), (1130, 1640), (64, 1716), (1138, 1640))
BOLT = ((-10, 0), (-52, 330), (-8, 312), (-56, 650), (-14, 634), (-40, 980), (56, 545), (12, 562), (58, 235), (14, 252), (50, 0))
def path(pts, x=0, y=0, k=1): return 'M' + 'L'.join(f'{x+a*k:.1f} {y+b*k:.1f}' for a, b in pts) + 'Z'


def rays(t, cy, g):
    a = g * (100 * left(t, -.2, 12.95, 1.3) + (24 * (t - T0) / (D - T0) * -1 if t > T0 else 0)); return f'<path fill="#1741b0" transform="rotate({a:.2f} 600 {cy})" d="' + ' '.join(f'M600,{cy} L{600+3000*math.cos(TAU*(i-.25)/15):.0f},{cy+3000*math.sin(TAU*(i-.25)/15):.0f} L{600+3000*math.cos(TAU*(i+.25)/15):.0f},{cy+3000*math.sin(TAU*(i+.25)/15):.0f}Z' for i in range(15)) + '"/>'
def leap(t, j):
    """A burst: small, and then out, with its points shooting."""
    s = (.3, HIT[0])[j]; z = shown(t); u = z - s; rest = min(1, max(0, (12.95 - z) / 2.5)) if t < T0 else 0
    k = .62 if u <= 0 else 1 + rest * (.34 * math.exp(-.28 * u) * math.sin(1.05 * u) - .38 * math.exp(-2.2 * u)) + .03 * wave(t, 2, .2 * j) * (t > T0); q = .3 * rest * math.exp(-.22 * u) if u > 0 else 0
    return f'<polygon points="{" ".join(f"{cx+x*w:.0f},{cy+y*w:.0f}" for i, (cx, cy, x, y) in enumerate(BURST[j]) for w in [k * (1 + q * math.sin(1.25 * u + i * 2.4) * (i % 2 == 0))])}" fill="{YEL}" {INK}/>'
SKY = ('M150,-720 L50,-420 L130,-440 L30,-150 L240,-500 L160,-480 L280,-720Z', 'M920,-720 L1040,-480 L970,-490 L1170,-180 L1090,-450 L1160,-440 L1060,-720Z')
def bolts(t):
    """In the sky above: the two of the picture, and more that flash between them."""
    z = shown(t); o = ''
    for x, s, k, c in ((400, .2, 1.0, '#fff'), (800, 1.6, 1.1, YEL), (590, 3.1, 1.15, '#fff'), (330, 4.7, 1.05, YEL), (880, 6.1, 1.05, '#fff'), (500, 7.6, .95, YEL), (720, 9, .95, '#fff')):
        u = (z - s) / 3.2
        if 0 < u < 1: o += f'<path fill="{c}" {INK} d="{path(BOLT, x, -1750 + 1500 * u, k)}"/>'
    for i, (p, s) in enumerate(zip(SKY, (.6, 2))):
        y = -760 * left(t, s, s + 2.2, 1) if z > 0 else -900; shake = (1 - go(t, s + 2.2, 12.5)) * (z > s + 2.2); o += f'<path fill="#fff" {INK} d="{p}" transform="translate({12*math.sin(z*2.6+i)*shake:.1f} {y + 26*math.sin(z*1.9+i)*shake:.1f})"/>' if y > -740 else ''
    return o
def strikes(t):
    """The bolts that come down past the code, and what they do where they strike."""
    z = shown(t); o = ''
    for i, (h, (x, y)) in enumerate(zip(HIT, WHERE)):
        u = z - h; top = y - 980 + 560 * (u + .0) * (.9 if i > 1 else 1)
        if top < y and top > -2400 and z > -1: o += f'<svg x="{x-90}" y="-760" width="180" height="{y+760}" viewBox="{x-90} -760 180 {y+760}"><path fill="{YEL}" {INK} d="{path(BOLT, x, top)}"/></svg>'
        e = u / 4.6
        if 0 < e < 1 and z < 12.95:
            r = 190 * math.sin(math.pi * e ** .6) * min(1, (12.95 - z) / 2); n = 9; s = lambda k, a=0: 'M' + 'L'.join(f'{x+(k if m%2 else k*.52)*math.cos(math.pi*m/n+a):.1f} {y-20+(k if m%2 else k*.52)*math.sin(math.pi*m/n+a):.1f}' for m in range(2 * n)) + 'Z'; o += f'<path fill="#fff" {INK} d="{s(r, .5*e)}"/><path fill="{YEL}" d="{s(r*.6, -.6*e)}"/>'
    return o
q = random.Random(1814); BITS = [(i, q.uniform(-34, 34), q.uniform(-205, -95), q.uniform(-26, 26), q.choice(('#e5141d', '#e5141d', YEL, '#fff')), [(q.uniform(.7, 1.15) * 44 * math.cos(TAU * m / 5), q.uniform(.7, 1.15) * 44 * math.sin(TAU * m / 5)) for m in range(5)], q.uniform(.55, 1.15)) for i in range(4) for _ in range(11)]
def bits(t, strip):
    """Pieces of the roofs, thrown up. Beside the code they stay on the edge of the picture."""
    z = shown(t); o = ''
    for i, vx, vy, a, c, p, k in BITS:
        u = z - HIT[i]; x, y = WHERE[i]
        if u <= 0 or z >= 12.9: continue
        X, Y = x + vx * u * (1 if not strip else .22), y - 40 + vy * u + 15.5 * u * u; k *= min(1, (12.9 - z) / 2.6)
        if Y < 2100: o += f'<g transform="translate({X:.1f} {Y:.1f}) rotate({a*u:.1f})"><path fill="{c}" stroke="#111" stroke-width="9" stroke-linejoin="round" d="{path(p, k=k)}"/></g>'
    return o
def city(t):
    """The roofs jump when they are struck, and the lights go out and on."""
    z = shown(t); y = sum(46 * math.exp(-.55 * (z - h)) * abs(math.sin(1.5 * (z - h))) for h in HIT if z > h) * min(1, max(0, (12.9 - z) / 2)); x = sum(13 * math.exp(-.5 * (z - h)) * math.sin(2.7 * (z - h)) for h in HIT if z > h) * min(1, max(0, (12.9 - z) / 2)) if z < 13 else 0
    lit = ''.join(f'<rect x="{a}" y="{b}" width="26" height="36" fill="{YEL if z >= 12.5 or not HIT[0] < z or (int(z * 1.3) * 7 + i * 5) % 4 else "#5a0a10"}" stroke="#111" stroke-width="5"/>' for i, (a, b) in enumerate(LIT)); return f'<g transform="translate({x:.1f} {-y:.1f})"><path fill="{RED}" {INK} d="{ROOFS}"/>{lit}</g>'
ROOFS = 'M-200,2100 V1720 H-90 V1640 H40 V1780 H90 V1880 H210 V1760 H350 V1900 H820 V1740 H960 V1840 H1050 V1650 H1190 V1760 H1290 V1690 H1400 V2130 H-200Z'
LIT = ((-60, 1680), (-10, 1680), (-60, 1750), (245, 1800), (295, 1800), (245, 1860), (860, 1780), (910, 1780), (1080, 1690), (1130, 1690), (1130, 1760), (1310, 1730))
def flash(t, y, h): z = shown(t); k = max([0] + [1 - (z - a) / 1.6 for a in HIT if 0 <= z - a < 1.6]); return f'<rect x="-60" y="{y}" width="1320" height="{h}" fill="#fff" opacity="{.5*k:.3f}"/>' if k else ''
def moving(t):
    b = bits(t, True); return {'rays1': rays(t, 60, 1) + flash(t, -760, 1000), 'bolts': bolts(t), 'burst1': leap(t, 0), 'rays2': rays(t, 1390, -1) + flash(t, 1180, 900) + bits(t, False), 'city': city(t), 'burst2': leap(t, 1), 'mid': (f'<svg x="-60" y="190" width="186" height="1030" viewBox="-60 190 186 1030">{b}</svg><svg x="1074" y="190" width="186" height="1030" viewBox="1074 190 186 1030">{b}</svg>' if b else '') + strikes(t)}


def still_parts():
    tc.load(tc.address(NAME)); b = tc.comic(); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new='', n=1):
        nonlocal b; assert b.count(old) == n, (b.count(old), old[:70]); b = b.replace(old, new)
    swap(f'<rect {tc.ALL} fill="url(#dt)"/>', '', 2); ray = re.findall(r'<path fill="#1741b0" d="[^"]*"/>', b); assert len(ray) == 2; swap(ray[0], g('rays1')); swap(ray[1], g('rays2'))
    swap(f'<path fill="#fff" {INK} d="{SKY[0]} {SKY[1]}"/>', g('bolts')); swap(re.findall(r'<path fill="#e5141d" stroke="#111"[^>]*/>(?:<rect [^>]*/>)+', b)[0], g('city'))
    p = re.findall(r'<polygon points="[^"]*" fill="#ffd91a" [^>]*/>', b); assert len(p) == 2 and all(f'points="{" ".join(f"{cx+x:.0f},{cy+y:.0f}" for cx, cy, x, y in BURST[j])}"' in p[j] for j in (0, 1)); swap(p[0], g('burst1')); swap(p[1] + '</g>', g('burst2') + '</g>' + g('mid'))
    return b
