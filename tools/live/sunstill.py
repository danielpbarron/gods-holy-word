"""The QR code picture of holygods.org/tract/sunstill/ in motion. The sun goes over the sky as on any day, and the moon with it; then it comes up again, night goes before its
rings of light, its rays turn behind the title and the code, and "the Sun was still, and the moon stood" (Joshua 10:12-13): both stop in the middle of their sky, and stay
there. Circles, squares, triangles and straight lines, like the tract. The title, the code, the address and the words never move."""
import math
import tract_codes as tc, tract_sunstill as d
from common import D, FPS, T0, TOP, card_with, go, halo, left, shown
NAME, FILE = 'sunstill', 'IMG_1013'        # Joshua 10:13
RINGS = ((900, '#1a4da6'), (720, '#2360c4'), (560, d.BLUE), (420, '#4f93e6'), (330, d.PALE)); STARS = ((80, 1600), (260, 1700), (420, 1590), (900, 1640), (1080, 1580), (1130, 1760), (180, 1840), (980, 1820))
HILLS = d.T(d.BLUE, (-60, 2260), (-60, 1840), (600, 2130), (1260, 1840), (1260, 2260)) + d.T('#0c1a3a', (-60, 2260), (-60, 2010), (600, 2240), (1260, 2010), (1260, 2260))


def day(t):
    """Where the sun is on its way, from -1 in the east over 0 in the middle to 1 in the west; a whole day first, and then the day that it stood still."""
    return -1.25 + 2.5 * t / .92 if t < .92 else -left(t, -1, 12.3, 1.2)
def sun(t):
    k = day(t); x, y = 600 + 1480 * k, -320 + 520 * abs(k) ** 1.7; a = max(0, t - T0); beat = math.sin(math.tau * 2 * a / (D - T0))
    rays = ''.join(f'<path fill="{d.ORANGE if i % 2 else d.RED}" transform="rotate({i*18+150*k:.2f} {x:.1f} {y:.1f})" d="M{x-15:.1f} {y-224:.1f}h30v{-200*(.5 if i % 2 else .32)*(1+(.28 if i % 2 else -.28)*beat):.1f}h-30z"/>' for i in range(20))
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q}" fill="{c}"/>' for q, c in RINGS) + rays + d.C(x, y, 200, d.YEL), x, y, k
def light(t, x, y, k):
    """The sun's rays over the black behind the title and the code, turning as on a dial, and gone when it stands."""
    o = (1 - abs(k)) ** .5 * (left(t, 5, 12.8, 1) if t > .92 else 1) if abs(k) < 1 else 0
    if o <= 0 or t >= T0: return ''
    return f'<path fill="{d.BLUE}" opacity="{min(1, 1.5*o):.3f}" d="' + ''.join(f'M{x:.1f} {y:.1f}L{x+2900*math.cos(u):.1f} {y+2900*math.sin(u):.1f}L{x+2900*math.cos(u+.13):.1f} {y+2900*math.sin(u+.13):.1f}Z' for u in (math.tau * i / 24 - 2.1 * k for i in range(24))) + '"/>'
def moon(t):
    k = day(t); x, y = 600 + 1120 * k, 1780 + 300 * k if k < 0 else 1780 + 200 * k; s = 1180 * k
    stars = ''.join(d.R(u + s + v, w + s * .27, 9, 9, d.WHITE) for v in (-1240, 0, 1240) for u, w in STARS) + ''.join(d.R(u + s, w + s * .27, 9, 9, d.WHITE) for u, w in ((-90, 1560), (-300, 1660), (-520, 1900), (-700, 2010), (-180, 1930), (-420, 2040), (-60, 1780), (-640, 1700)))
    return stars + HILLS + d.C(x, y, 300 * min(1, abs(k) * 3), '#1d3f86', x_='opacity=".55"') * (abs(k) > .01) + d.moon(round(x, 1), round(y, 1), 170)
def moving(t):
    s, x, y, k = sun(t); return {'sun': s, 'light': light(t, x, y, k), 'moon': moon(t)}


def still_parts():
    tc.load(tc.address(NAME)); g = lambda i: f'<g id="{i}"></g>'
    return halo(card_with(tc.sunstill, d.R(-60, -760, 1320, 3000, d.NAVY) + d.pane(-760, 20, g('sun')) + d.R(-60, 14, 1320, 1492, d.INK) + d.pane(14, 1506, g('light')) + d.pane(1506, 2240, d.R(-60, 1500, 1320, 760, d.NAVY) + g('moon'))), d.INK, 12)
