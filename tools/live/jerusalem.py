"""The QR code picture of holygods.org/tract/jerusalem/ in motion. Above the code it is night over Zion, and light breaks out of her ("Out of Zion, the
perfection of beauty, Gods has shone forth", Psalm 50:2) and goes down over the blue tiles behind the title and the code. Below it the clouds open and New
Jerusalem comes down out of the heaven, having the glory of God, her light going out around her (Revelation 21:2, 10-11), and a gleam runs along her twelve
foundations (21:19-20). The title, the code, the address and the words never move, nor do the joints between the tiles, which lie over everything.
The holy city is drawn a little smaller and higher than in the published picture, or a phone cuts off her foundations."""
import math, random
import tract_codes as tc, tract_jerusalem as jm
from tract_creatures import P, f, put
from common import D, FPS, T0, TOP, burst, go, one_shape, shown, soft, swap
NAME, FILE = 'jerusalem', 'IMG_2110'        # Revelation 21:10
FOOT, SUN = 1836, 1690                     # where the holy city stands, and the middle of the rays behind her
star = lambda x, y, r, c='#fffdf0': '' if r < .8 else f'<path fill="{c}" stroke="{jm.GOLD}" stroke-width="{min(3, r*.12):.1f}" stroke-linejoin="round" d="M{x} {y-r:.1f}Q{x} {y} {x+r*.72:.1f} {y}Q{x} {y} {x} {y+r:.1f}Q{x} {y} {x-r*.72:.1f} {y}Q{x} {y} {x} {y-r:.1f}Z"/>'
bump = lambda t, at, w: math.exp(-((t - at) / w) ** 2)
turned = lambda t, step: step * (t - T0) * FPS         # degrees; the rays stand as published at the still


# ---- above the code: Zion
Z = (600, -300)
def sun(t): return f'<g transform="rotate({turned(t, .5):.3f} {Z[0]} {Z[1]})">' + jm.rays(*Z, 1500, 96, jm.GOLD, .5, 0, math.tau) + '</g>'
def gate_light(t, w=66, h=86):
    """The light in Zion's open gate: jm.gate()'s own strokes, longer and shorter."""
    return jm.L(''.join(f'M0 -6L{f(w*.42*math.cos(a)*k)} {f(-6-(h-20)*math.sin(a)*k)}' for a, k in ((a, .86 + .14 * math.sin(math.tau * (n * t / D + i * .29))) for i, (a, n) in enumerate(zip((.5, 1, 1.57, 2.14, 2.64), (4, 5, 3, 4, 5))))), jm.WHITE, 4)
ZION = ((-28, -268, 14, 2.05), (28, -268, 14, 2.3), (-40, -322, 24, 1.78), (-66, -287, 18, 2.62))      # glints on the corners of the gold of the house: x, y, size, when; none at the still
def glints(t): return ''.join(star(x, y, r * bump(t, at, .13)) for x, y, r, at in ZION)
STARS = [(x, y, r.uniform(6, 17), r.randint(2, 5), r.random()) for r in [random.Random(9)] for x, y in [(r.uniform(10, 1190), r.uniform(-664, -270)) for _ in range(74)] if y < -560 or abs(x - 600) > 210 + (y + 560) * .9]
def reach(t): return 1010 * go(t, 1.4, 10.6)      # how far the light has come out of Zion
def rim(t, r): n = (96, math.radians(turned(t, .5))); return f'<path fill="#ffe27a" opacity=".8" fill-rule="evenodd" d="{burst(*Z, r, *n, inner=.72)}"/><path fill="#fffdf0" opacity=".95" fill-rule="evenodd" d="{burst(*Z, r, *n, inner=.87)}"/>'
def dark(t, r): return 'M-70 -770H1270V-50H-70Z' + (burst(*Z, r, 96, math.radians(turned(t, .5))) if r > 1 else '')
def night(t):
    """The night sky behind the city, with the hole that the light breaks into it."""
    r = reach(t); return '' if r > 1000 else f'<path fill="#2b3c8c" fill-rule="evenodd" d="{dark(t, r)}"/>'
def dusk(t):
    """The same over the city, which stands out from the sky; her light shows first from the house."""
    r = reach(t); g = (.8 + .12 * math.sin(math.tau * 3 * t / D)) * (1 - go(t, 2, 5))
    if r > 1000: return ''
    glow = '<radialGradient id="gl"><stop stop-color="#fff3b8"/><stop offset=".35" stop-color="#ffd84f" stop-opacity=".75"/><stop offset="1" stop-color="#ffd84f" stop-opacity="0"/></radialGradient>' + f'<circle cx="600" cy="-352" r="190" fill="url(#gl)" opacity="{g:.3f}"/><circle cx="600" cy="-120" r="92" fill="url(#gl)" opacity="{g:.3f}"/>'
    far = lambda x, y: math.hypot(x - Z[0], y - Z[1]) > r * 1.04 + 20; stars = ''.join(star(round(x), round(y), s * (.75 + .5 * math.sin(math.tau * (k * t / D + p)))) for x, y, s, k, p in STARS if far(x, y))
    return f'<path style="mix-blend-mode:multiply" fill="#5f78c9" fill-rule="evenodd" d="{dark(t, r)}"/>' + stars + glow + (rim(t, r) if r > 20 else '')
def beams(t):
    """The same light on its way down over the blue tiles."""
    r = 250 + 2050 * go(t, 2.8, 12.4)
    if not 250 < r < 2300: return ''
    stop = lambda o, c, a: f'<stop offset="{max(0, o):.3f}" stop-color="{c}" stop-opacity="{a}"/>'; ring = f'M{600-r:.1f} -300a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z'
    return f'<radialGradient id="be" gradientUnits="userSpaceOnUse" cx="600" cy="-300" r="{r:.1f}">{stop(1-900/r, "#4f84f0", 0)}{stop(1-330/r, "#5d90f6", .75)}{stop(1-90/r, "#a5c4ff", .95)}{stop(1, "#c4d9ff", .95)}</radialGradient><radialGradient id="bf" gradientUnits="userSpaceOnUse" cx="600" cy="-300" r="{r:.1f}">{stop(1-620/r, "#4f84f0", 0)}{stop(1-60/r, "#5d90f6", .5)}{stop(1, "#8fb4ff", .55)}</radialGradient>' \
        + f'<path fill="url(#bf)" d="{ring}"/><g transform="rotate({turned(t, .5):.3f} 600 -300)">' + jm.rays(*Z, r, 48, 'url(#be)', 1, 0, math.tau) + '</g>'


# ---- below it: the holy city
def height(t):
    """How far above her place the holy city still is."""
    return 340 * (1 - go(t, 1.4, 12.2)) ** 1.3
def city(t):
    """New Jerusalem on her way down, and the gleam on her foundations, from the first to the twelfth."""
    b = jm.holy(); e = 438; w = e / 6; F = 76.8; z = shown(t)
    for i in range(12):
        k = max(bump(z, at + i * .62, 1.9) for at in (3, 29))
        if k > .03: b += f'<path fill="#fff" opacity="{.7*k:.3f}" d="M{f(-e+i*w+2)} {f(-F+2)}h{f(w-4)}v{f(F-4)}h{f(4-w)}Z"/>' + star(round(-e + (i + .5) * w, 1), -F / 2, 38 * k)
    for x, y, r, at in ((153, -252, 18, 1.85), (-163, -269, 18, 2.3), (-438, -221, 20, 2.72), (438, -221, 20, 2.5)): b += star(x, y, r * bump(t, at, .13))
    return f'<g transform="translate(600 {FOOT-height(t):.2f})">{b}</g>'
def dawn(t):
    """Her light: it comes with her, and goes out around her until the whole sky has it."""
    y = SUN - height(t); n = (72, math.radians(turned(t, -.8))); r = 40 + 1080 * go(t, 1.8, 9.6)
    b = f'<rect x="-60" y="1510" width="1320" height="760" fill="{jm.PALE}"/><g transform="rotate({turned(t, -.8):.3f} 600 {y:.1f})">' + jm.rays(600, round(y, 1), 1700, 72, jm.GOLD, .55, 0, math.tau) + f'</g><circle cx="600" cy="{y:.1f}" r="52" fill="#fffbe2"/>'
    if r > 1100: return b
    return f'<clipPath id="lit"><path d="{burst(600, y, r, *n)}"/></clipPath><g clip-path="url(#lit)">{b}</g><path fill="#ffe27a" opacity=".85" fill-rule="evenodd" d="{burst(600, y, r, *n, inner=.74)}"/><path fill="#fffdf0" fill-rule="evenodd" d="{burst(600, y, r, *n, inner=.88)}"/>'


BACK = ((-190, 1864), (50, 1858), (262, 1878), (480, 1870), (722, 1874), (940, 1864), (1160, 1858), (1390, 1864)); FRONT = ((-250, 1926), (-60, 1938), (150, 1930), (392, 1944), (640, 1938), (880, 1946), (1110, 1932), (1330, 1940))
def clouds(t):
    """Two banks of cloud. They stand closed before the heaven, and open to both sides and sink as she comes; then she rests on them."""
    a = t - T0; sink = 0 if a < 0 else 9 * math.exp(-a / .45) * math.sin(a * 7.5); k = (1 - go(t, 1.2, 12)) ** 1.25; o = ''
    for row, v, s, up, close in ((BACK, 26, 1, 205, .42), (FRONT, -38, .6, 110, .2)):
        for i, (x, y) in enumerate(row): o += put(jm.cloud(), f(x + v * a - (x - 600) * close * k), f(y + s * sink - (up + 46 * (i % 2)) * k), 1.5 + .35 * k)
    return o


def moving(t):
    """What moves, by the id of its group."""
    return {'sun': sun(t), 'light': gate_light(t), 'glints': glints(t), 'night': night(t), 'dusk': dusk(t), 'beams': beams(t), 'dawn': dawn(t), 'city': city(t), 'clouds': clouds(t)}


def still_parts():
    """The published picture with empty groups where something moves, and its lower scene laid out anew."""
    tc.load(tc.address(NAME)); b = one_shape(tc.jerusalem()); e = b.index(f'<rect x="-60" y="1510" width="1320" height="760" fill="{jm.PALE}"/>')
    w, h = 66, 86; b = b[:e]; b = swap(b, jm.rays(600, -300, 1500, 48, jm.GOLD, .5), 'sun').replace('<g id="sun"></g>', '<clipPath id="up"><rect x="-60" y="-760" width="1320" height="460"/></clipPath><g clip-path="url(#up)"><g id="sun"></g></g>')
    b = swap(b, jm.L(''.join(f'M0 -6L{f(w*.42*math.cos(a))} {f(-6-(h-20)*math.sin(a))}' for a in (.5, 1, 1.57, 2.14, 2.64)), jm.WHITE, 4), 'light')
    grass = '<rect x="-60" y="-72" width="1320" height="60" fill="#5aa66a"/>'; assert b.count(grass) == 1; b = b.replace(grass, '<g id="glints" transform="translate(600 -72) scale(1.34)"></g>' + grass + '<g id="dusk"></g>'); hills = '<g transform="translate(0 -560)">'; assert b.count(hills) == 1; b = b.replace(hills, '<g id="night"></g>' + hills)
    line = jm.R(-60, -52, 1320, 12, jm.GOLD); assert b.count(line) == 1; b = b.replace(line, '<clipPath id="pa"><rect x="-60" y="-40" width="1320" height="1560"/></clipPath><g clip-path="url(#pa)"><g id="beams"></g></g>' + line)
    box = 'x="-60" y="1510" width="1320" height="760"'
    return b + f'<rect {box} fill="{jm.SKYB}"/><clipPath id="low"><rect {box}/></clipPath><g clip-path="url(#low)"><g id="dawn"></g><g id="city"></g><g id="clouds"></g></g><rect x="-60" y="1504" width="1320" height="12" fill="{jm.GOLD}"/>' + jm.joints(-60, 1516, 1260, 2240, 110)
