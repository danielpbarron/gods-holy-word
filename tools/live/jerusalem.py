"""The QR code picture of holygods.org/tract/jerusalem/ in motion: below the code New Jerusalem comes down out of the heaven onto the clouds (Revelation
21:2, 10) and stands there from the still on, a gleam runs along her twelve foundations (21:19-20), and the rays of light turn behind her; above it the
rays turn behind Zion and her gold glints (Psalm 48:12-14). The title, the code, the address and the words never move, nor do the joints between the
tiles, which lie over everything. The holy city is drawn a little smaller and higher than in the published picture, or a phone cuts off her foundations."""
import math
import tract_codes as tc, tract_jerusalem as jm
from tract_creatures import P, f, put
from common import D, T0, TOP, one_shape, swap
NAME, FILE = 'jerusalem', 'IMG_2102'        # Revelation 21:2
FOOT, SIZE, SUN = 1836, 1.0, 1690          # where the holy city stands, how large she is, and the middle of the rays behind her
star = lambda x, y, r, c='#fffdf0': '' if r < .8 else f'<path fill="{c}" stroke="{jm.GOLD}" stroke-width="{min(3, r*.12):.1f}" stroke-linejoin="round" d="M{x} {y-r:.1f}Q{x} {y} {x+r*.72:.1f} {y}Q{x} {y} {x} {y+r:.1f}Q{x} {y} {x-r*.72:.1f} {y}Q{x} {y} {x} {y-r:.1f}Z"/>'
bump = lambda t, at, w: math.exp(-((t - at) / w) ** 2)


def gate_light(t, w=66, h=86):
    """The light in Zion's open gate: jm.gate()'s own strokes, longer and shorter."""
    return jm.L(''.join(f'M0 -6L{f(w*.42*math.cos(a)*k)} {f(-6-(h-20)*math.sin(a)*k)}' for a, k in ((a, .86 + .14 * math.sin(math.tau * (n * t / D + i * .29))) for i, (a, n) in enumerate(zip((.5, 1, 1.57, 2.14, 2.64), (4, 5, 3, 4, 5))))), jm.WHITE, 4)
ZION = ((40, -322, 24, .55), (-66, -287, 18, 1.02), (66, -287, 18, 1.22), (-28, -268, 14, 2.05), (28, -268, 14, 2.3), (-40, -322, 24, 1.78), (-66, -287, 18, 2.62), (66, -287, 18, .2))      # glints on the corners of the gold of the house: x, y, size, when; none at the still
def glints(t): return ''.join(star(x, y, r * bump(t, at, .13)) for x, y, r, at in ZION)


def height(t):
    """How far above her place the holy city still is."""
    return 0 if t >= T0 else 336 * ((T0 - t) / T0) ** 1.4
RUNS = (.62, 1.98)                         # when the gleam starts along the twelve foundations
def city(t):
    """New Jerusalem on her way down, and the gleam on her foundations, from the first to the twelfth."""
    b = jm.holy(); e = 438; w = e / 6; F = 76.8
    for i in range(12):
        k = max(bump(t, s + i * .062, .085) for s in RUNS)
        if k > .02: b += f'<path fill="#fff" opacity="{.62*k:.3f}" d="M{f(-e+i*w+2)} {f(-F+2)}h{f(w-4)}v{f(F-4)}h{f(4-w)}Z"/>' + star(round(-e + (i + .5) * w, 1), -F / 2, 34 * k)
    for x, y, r, at in ((-438, -221, 20, .9), (438, -221, 20, 1.25), (-12, -267, 22, 1.1), (153, -252, 18, 1.85), (-163, -269, 18, 2.3), (-438, -221, 20, 2.72), (438, -221, 20, 2.5)): b += star(x, y, r * bump(t, at, .13))
    return f'<g transform="translate(600 {FOOT-height(t):.2f}) scale({SIZE})">{b}</g>'


BACK = ((-190, 1864), (50, 1858), (262, 1878), (480, 1870), (722, 1874), (940, 1864), (1160, 1858), (1390, 1864)); FRONT = ((-250, 1926), (-60, 1938), (150, 1930), (392, 1944), (640, 1938), (880, 1946), (1110, 1932), (1330, 1940))
def clouds(t):
    """Two banks of cloud, drifting past each other; they sink a little as the city comes to rest on them."""
    a = t - T0; sink = 0 if a < 0 else 9 * math.exp(-a / .45) * math.sin(a * 7.5)
    return ''.join(put(jm.cloud(), f(x + v * a), f(y + k * sink), 1.5) for row, v, k in ((BACK, 26, 1), (FRONT, -38, .6)) for x, y in row)


def moving(t):
    """What moves, by the id of its group."""
    turn = lambda g, x, y, a: f'<g transform="rotate({a:.4f} {x} {y})">{g}</g>'; u = (t - T0) / D
    return {'sun': turn(jm.rays(600, -300, 1500, 96, jm.GOLD, .5, 0, math.tau), 600, -300, 6 * 3.75 * u), 'light': gate_light(t), 'glints': glints(t),
            'dawn': turn(jm.rays(600, SUN, 1500, 72, jm.GOLD, .55, 0, math.tau), 600, SUN, -5 * 5 * u), 'city': city(t), 'clouds': clouds(t)}


def still_parts():
    """The published picture with empty groups where something moves, and its lower scene laid out anew."""
    tc.load(tc.address(NAME)); b = one_shape(tc.jerusalem()); e = b.index(f'<rect x="-60" y="1510" width="1320" height="760" fill="{jm.PALE}"/>')
    w, h = 66, 86; b = b[:e]; b = swap(b, jm.rays(600, -300, 1500, 48, jm.GOLD, .5), 'sun').replace('<g id="sun"></g>', '<clipPath id="up"><rect x="-60" y="-760" width="1320" height="460"/></clipPath><g clip-path="url(#up)"><g id="sun"></g></g>')
    b = swap(b, jm.L(''.join(f'M0 -6L{f(w*.42*math.cos(a))} {f(-6-(h-20)*math.sin(a))}' for a in (.5, 1, 1.57, 2.14, 2.64)), jm.WHITE, 4), 'light')
    grass = '<rect x="-60" y="-72" width="1320" height="60" fill="#5aa66a"/>'; assert b.count(grass) == 1; b = b.replace(grass, '<g id="glints" transform="translate(600 -72) scale(1.34)"></g>' + grass)
    box = 'x="-60" y="1510" width="1320" height="760"'
    return b + f'<rect {box} fill="{jm.PALE}"/><clipPath id="low"><rect {box}/></clipPath><g clip-path="url(#low)"><g id="dawn"></g><circle cx="600" cy="{SUN}" r="52" fill="#fffbe2"/><g id="city"></g></g><g id="clouds"></g><rect x="-60" y="1504" width="1320" height="12" fill="{jm.GOLD}"/>' + jm.joints(-60, 1516, 1260, 2240, 110)
