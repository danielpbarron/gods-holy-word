"""What the live designs beside this file share."""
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
