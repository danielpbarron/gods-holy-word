"""What the live designs beside this file share.

What an iPhone's lock screen plays of a Live Photo is only the last 13 frames before the still, slower and slower, and the first two or three of those come
while the screen is still lighting up (lockimate.com/guides/how-long-live-wallpaper-plays-iphone/ measured it; Apple doesn't say). Photos plays all of it.
So everything that is to be seen on a lock screen happens in those 13 frames, go() counts in them, and the clips run at 30 frames a second to give them
0.43 of a second. Daniel, January 1, 2027, of the first two made without this: "as a lock screen it's not as good"."""
import math, re
T0, D, TOP = 1.5, 3.0, -671       # seconds: where the still stands, and how long the clip is; and where the picture begins on an iPhone's lock screen (measured on Daniel's, 2026-12-26)


def wave(t, n, ph):
    """n full waves in a clip, and nothing at T0."""
    return math.sin(math.tau * (n * t / D + ph)) - math.sin(math.tau * (n * T0 / D + ph))
def one_shape(svg):
    """The code's rows of squares as one shape, so that no hairlines show between them."""
    row = r'<rect x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)" height="10\.2"/>'
    svg, n = re.subn('(?:' + row.replace('(', '(?:') + ')+', lambda m: '<path d="' + re.sub(row, r'M\1 \2h\3v10.2h-\3z', m[0]) + '"/>', svg); assert n == 1; return svg
def swap(svg, old, gid):
    """An empty group in the place of something that will move."""
    assert svg.count(old) == 1, (gid, svg.count(old)); return svg.replace(old, f'<g id="{gid}"></g>')


FPS, LOCK = 30, 13
def shown(t): return (t - T0) * FPS + LOCK         # where t is among the 13: 0 is where a lock screen begins, 13 the still
def go(t, a, b):
    """How far something has come that goes from the a-th of them to the b-th: 0 before, 1 after."""
    return min(1, max(0, (shown(t) - a) / (b - a)))
soft = lambda k: k * k * (3 - 2 * k)
def burst(x, y, r, n, turn=0, dip=.74, inner=None):
    """Light breaking out from x, y, as a path: n points of it reach r, and between them it is back at dip of that. With inner, only the rim outside inner * r.
    The points lie on the n rays of tract_jerusalem.rays() over a full turn."""
    k = math.tau / n; star = lambda r: 'M' + 'L'.join(f'{x+q*math.cos(a+turn):.1f} {y+q*math.sin(a+turn):.1f}' for i in range(n) for a, q in ((k * (i + .2), r * dip), (k * (i + .45), r), (k * (i + .7), r * dip))) + 'Z'
    return star(r) + (star(r * inner) if inner else '')
