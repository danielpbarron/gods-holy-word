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


# ---- for the designs that tract_codes.card() lays out
def card_with(draw, back):
    """The design's own title, code, address and words over another background."""
    import tract_codes as tc; real = tc.card; tc.card = lambda name, old, *a, **k: real(name, back, *a, **k)
    try: return one_shape(draw())
    finally: tc.card = real
def use(gid, x=0, y=0, a=0, k=1, g=1, o=1):
    """A part that stands once in the picture's defs, moved, turned and scaled."""
    return f'<use href="#{gid}" transform="translate({x:.2f} {y:.2f})' + (f' rotate({a:.2f})' if a else '') + (f' scale({k*g:.3f} {k:.3f})' if k != 1 or g != 1 else '') + '"' + (f' opacity="{o:.3f}"' if o < 1 else '') + '/>'
defs = lambda **q: '<defs>' + ''.join(f'<g id="{k}">{v}</g>' for k, v in q.items()) + '</defs>'
left = lambda t, a, b, p=1.25: (1 - go(t, a, b)) ** p      # how much of a way is still to go: 1 at the a-th frame, 0 from the b-th; quick at first
def halo(svg, color, w=16):
    """An edge in the background's color around all that is read, so that what passes behind it doesn't run into the letters."""
    return re.sub(r'<text (?![^>]*stroke=)', f'<text stroke="{color}" stroke-width="{w}" paint-order="stroke" stroke-linejoin="round" ', svg)
