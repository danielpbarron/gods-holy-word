"""The QR code picture of holygods.org/tract/neon/ in motion: "And the light shines in the darkness, and the darkness did not comprehend it" (John 1:5). The wall is dark and the signs are out. Then light
comes racing over the bricks in ribbons, behind the title and the code, and runs into one sign after another, and each comes on. The code is lit the whole time, and no sign moves.
The wall shows its bricks only here and there (PATCHES), in the still as well, and not all over as the published picture does: see babel.py for what Daniel's iPhone refused."""
import math
import tract_codes as tc
from common import D, FPS, T0, TOP, go, left, shown, soft, wave
NAME, FILE, CRF = 'neon', 'IMG_0105', 20         # John 1:5
PINK, CYAN, ORANGE, GREEN, VIOLET, TAU = '#ff2f6d', '#19d3ff', '#ffa51f', '#39e06a', '#b05cff', math.tau
SIGNS = [(352, 128, 172, PINK, 'JESUS', 5.2), (858, 128, 172, CYAN, 'KILLS!', 6.6), (600, 1190, 58, ORANGE, tc.addr(NAME), 7.6), (600, 1355, 104, GREEN, 'REPENT BEFORE', 8.6), (600, 1471, 104, GREEN, "IT'S TOO LATE!", 9.7)]      # and the frame in which the light comes to each


PATCHES = [(210, -520, 330, 150), (1010, -400, 300, 190), (620, -250, 260, 110), (120, -60, 240, 130), (1130, 560, 150, 260), (60, 800, 150, 240), (250, 1290, 300, 130), (1040, 1400, 290, 170), (420, 1690, 340, 140), (980, 1800, 320, 130), (90, 1860, 220, 130)]      # where the wall shows its bricks; elsewhere it is plain


# ---- the ribbons
def smooth(p, n=14):
    """Points on a smooth line through these."""
    q = [p[0]] + list(p) + [p[-1]]; o = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]): o += [tuple(.5 * (2 * y + (z - x) * u + (2 * x - 5 * y + 4 * z - w) * u * u + (3 * y - x - 3 * z + w) * u ** 3) for x, y, z, w in zip(a, b, c, d)) for u in (i / n for i in range(n))]
    return o + [p[-1]]
def frame():
    """The tube around the code, from the middle of its lower side and all the way round."""
    x0, y0, x1, y1, r = 96, 190, 1104, 1095, 66; c = lambda x, y, a: [(x + r * math.cos(math.radians(a + i * 7.5)), y + r * math.sin(math.radians(a + i * 7.5))) for i in range(13)]
    return [(600, y1)] + [(x, y1) for x in (480, 360, 240)] + c(x0 + r, y1 - r, 90) + [(x0, y) for y in (900, 740, 580, 420)] + c(x0 + r, y0 + r, 180) + [(x, y0) for x in (300, 460, 620, 780, 940)] + c(x1 - r, y0 + r, 270) + [(x1, y) for y in (380, 540, 700, 860)] + c(x1 - r, y1 - r, 0) + [(x, y1) for x in (960, 840, 720, 600)]
RUNS = [  # its color and points, from which frame to which, how long its tail is, how thick
    (PINK, smooth([(-120, -120), (60, -330), (330, -590), (700, -640), (1010, -520), (1060, -300), (820, -190), (480, -260), (250, -170), (230, -20), (352, 70)]), -.6, 5.4, 900, 17),
    (CYAN, smooth([(1330, -620), (1000, -430), (640, -430), (330, -520), (140, -400), (230, -210), (560, -130), (900, -180), (1090, -80), (1010, 30), (858, 70)]), .4, 6.8, 900, 17),
    (ORANGE, smooth([(-140, 1990), (40, 1760), (330, 1660), (420, 1790), (230, 1860), (70, 1650), (44, 1420), (52, 1220), (170, 1150), (420, 1170), (600, 1172)]), 1.2, 7.8, 760, 14),
    (GREEN, smooth([(1340, 1500), (1130, 1600), (800, 1580), (430, 1620), (180, 1740), (360, 1860), (760, 1800), (1060, 1700), (1120, 1540), (1000, 1400), (760, 1320), (600, 1320)]), 1.8, 9, 900, 16),
    (VIOLET, smooth([(50, 2100), (46, 1700), (48, 1200), (44, 700), (50, 250), (80, -60), (240, -330), (600, -470), (900, -640), (1000, -900)]), 3.2, 11.4, 1000, 15),
    (PINK, smooth([(1150, -900), (1130, -560), (1152, -200), (1154, 300), (1150, 800), (1154, 1250), (1120, 1560), (860, 1720), (520, 1700), (260, 1830), (200, 2150)]), 4.6, 12.7, 1000, 15),
    (GREEN, smooth([(-120, 1560), (160, 1690), (520, 1830), (860, 1650), (1000, 1540), (820, 1490), (600, 1440)]), 5.2, 9.8, 760, 16)]
def part(p, a, b):
    """The piece of a line between these two lengths, and its whole length."""
    o = []; s = 0
    for (x, y), (z, w) in zip(p, p[1:]):
        g = math.hypot(z - x, w - y); u, v = max(0, (a - s) / g), min(1, (b - s) / g)
        if u < v: o += ([] if o else [(x + (z - x) * u, y + (w - y) * u)]) + [(x + (z - x) * v, y + (w - y) * v)]
        s += g
    return o, s
LONG = [part(p, 0, 0)[1] for _, p, *_ in RUNS]
def glowing(pts, c, w, k=1, tail=True):
    """A piece of light, thin at its tail."""
    if len(pts) < 2: return ''
    line = lambda q: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in q); d = line(pts); near = line(pts[len(pts) // 3:] if tail else pts); head = line(pts[len(pts) * 2 // 3:] if tail else pts)
    return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{k:.3f}"><path d="{near}" stroke="{c}" stroke-width="{w*3.4:.1f}" filter="url(#h2)" opacity=".75"/><path d="{d}" stroke="{c}" stroke-width="{w*.7:.1f}" filter="url(#h1)"/><path d="{near}" stroke="{c}" stroke-width="{w*1.3:.1f}" filter="url(#h1)"/>'
            f'<path d="{d}" stroke="{c}" stroke-width="{w*.42:.1f}"/><path d="{near}" stroke="{c}" stroke-width="{w*.75:.1f}"/><path d="{head}" stroke="{c}" stroke-width="{w}"/><path d="{near}" stroke="#fff" stroke-width="{w*.24:.1f}" opacity=".9"/><path d="{head}" stroke="#fff" stroke-width="{w*.42:.1f}"/></g>')
def ribbons(t):
    z = shown(t); o = ''; lamp = ''
    for (c, p, a, b, tail, w), n in zip(RUNS, LONG):
        u = (z - a) / (b - a)
        if u <= 0: continue
        h = n * u ** .92 if u < 1 else n; back = h - tail if u < 1 else n - tail + tail * (z - b) / 1.1
        if back >= n or z >= 12.9: continue
        pts, _ = part(p, max(0, back), h); o += glowing(pts, c, w)
        if u < 1: x, y = pts[-1]; lamp += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="520" fill="url(#L{c[1:]})"/>'
    for x, y, size, c, _, at in SIGNS:        # and the wall lights up around each sign as it comes on
        u = (z - at) / 3.2; lamp += f'<circle cx="{x}" cy="{y-size*.35:.0f}" r="{320+280*u:.0f}" fill="url(#L{c[1:]})" opacity="{1-u:.3f}"/>' if 0 < u < 1 and z < 12.95 else ''
    return f'<g style="mix-blend-mode:screen">{lamp}</g>{o}' if o or lamp else ''


# ---- the signs
def lit(z, at):
    """How bright a sign is: out, then a flicker, then on."""
    u = z - at; return 0 if u < 0 else (1, .35, .9, .5, 1)[min(4, int(u / .55))] if u < 2.2 else 1
def signs(t):
    z = shown(t); o = {}
    for i, (*_, at) in enumerate(SIGNS): k = lit(z, at) if t <= T0 else 1 - .3 * soft(min(1, (t - T0) / .3)) * max(0, math.sin(TAU * (3 * (t - T0) / (D - T0) - i * .2))) ** 8; o[f's{i}'] = f'<use href="#S{i}"' + (f' opacity="{k:.3f}"' if k < 1 else '') + '/>' if k else ''
    return o
FRAME = frame(); ROUND = part(FRAME, 0, 0)[1]
def ring(t):
    """The light runs round the tube about the code, and then a bright place in it goes on round."""
    z = shown(t); k = go(t, .5, 7.5)
    if z < .5: return ''
    if k < 1: return glowing(part(FRAME, 0, ROUND * k)[0], CYAN, 15, 1, False)
    u = (z - 7.5) / 5.4 if z < 12.9 else (t - T0) / (D - T0); a = ROUND * (u % 1); p = part(FRAME, a, min(ROUND, a + 420))[0] if 0 < u < 1 else []; e = math.sin(math.pi * min(1, max(0, u))) ** .5
    return '<use href="#Ring"/>' + (f'<g opacity="{e:.3f}"><path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in p)}" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" filter="url(#h1)"/><path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in p)}" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/></g>' if len(p) > 1 and e > .02 else '')
def dark(t):
    z = shown(t); k = (1 - .92 * soft(go(t, 5, 12.9))) * .8 if z < 12.9 else 0; return f'<rect {tc.ALL} fill="#050308" opacity="{k:.3f}"/>' if k else ''
def moving(t): return {'dark': dark(t), 'ribbons': ribbons(t), 'ring': ring(t)} | signs(t)


def still_parts():
    tc.load(tc.address(NAME)); b = tc.neon(); g = lambda i: f'<g id="{i}"></g>'; keep = ''
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    def glow(x, y, size, col, s): u = lambda f, e='': tc.text(x, y, size, 'Tilt Neon', 400, f, s, 'text-anchor="middle" ' + e); return u(col, 'filter="url(#g2)"') + u(col, f'filter="url(#g1)" stroke="{col}" stroke-width="6"') + u('#fff', f'stroke="{col}" stroke-width="5" paint-order="stroke"')
    for i, (x, y, size, c, s, _) in enumerate(SIGNS):
        on = glow(x, y, size, c, s); out = tc.text(x, y, size, 'Tilt Neon', 400, '#8d7a88', s, 'text-anchor="middle" stroke="#3a2836" stroke-width="5" paint-order="stroke"'); keep += f'<g id="S{i}">{on}</g>'; swap(on, out + g(f's{i}'))
    i = b.index('<g fill="none" stroke-linejoin="round" stroke-linecap="round"><g stroke="#19d3ff"'); j = b.index('</g></g>', i) + 8; tube = b[i:j]; keep += f'<g id="Ring">{tube}</g>'; swap(tube, '<rect x="96" y="190" width="1008" height="905" rx="66" fill="none" stroke="#3a2836" stroke-width="15"/><rect x="96" y="190" width="1008" height="905" rx="66" fill="none" stroke="#8d7a88" stroke-width="5"/>' + g('ring'))
    wall = f'<rect {tc.ALL} fill="url(#br)"/>'; swap(wall, f'<rect {tc.ALL} fill="#20171f"/>' + wall.replace('/>', ' mask="url(#Here)"/>')); keep += '<radialGradient id="patch"><stop offset=".45" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="Here" maskUnits="userSpaceOnUse" x="-10" y="-1000" width="1220" height="3300">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{h}" fill="url(#patch)"/>' for x, y, a, h in PATCHES) + '</mask>'
    wash = f'<rect {tc.ALL} fill="url(#wash)"/>'; swap(wash, wash + g('dark') + g('ribbons')); lamps = ''.join(f'<radialGradient id="L{c[1:]}"><stop stop-color="{c}" stop-opacity=".5"/><stop offset=".35" stop-color="{c}" stop-opacity=".22"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for c in sorted({r[0] for r in RUNS})) + ''.join(f'<filter id="h{i}" filterUnits="userSpaceOnUse" x="-260" y="-1000" width="1720" height="3300"><feGaussianBlur stdDeviation="{v}"/></filter>' for i, v in ((1, 9), (2, 34)))
    return b.replace('</defs>', lamps + keep + '</defs>', 1)
