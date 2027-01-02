"""The QR code picture of holygods.org/tract/code/ in motion. The letters come down the dark screen, and large ones race ahead of them behind the title and the code; a red pill and a blue one fall
past the code on either side and land on the glass table, and two more stop in the air, with rings about them. The title, the code, the address and the words never move.
The passage in its name: "And you shall know the truth, and the truth shall set you free" (John 8:32)."""
import math, random
import tract_codes as tc, tract_falling as d
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE, CRF = 'code', 'IMG_0832', 20         # John 8:32
TAU = math.tau


# ---- the letters
def columns(seed=12, x0=14, x1=1200, y0=-700, y1=2110, s=40, gap=1.12, dim=1, full=.85):
    """The streams of tract_falling.rain(), a list for each column; here with what was past the picture's edges, and with more above."""
    r, q = random.Random(seed), random.Random(seed * 7); x = x0; o = []
    while x < x1:
        y = y0 + r.uniform(0, 1) * (y1 - y0) * .6; k = []; first = None
        while y < y1 + s * 16:
            n = r.randrange(7, 22)
            if r.random() < full: k += d.column(r, x, y, n, s, dim); first = first if first is not None else y - n * s
            y += s * (n + r.uniform(2, 14))
        y = min(first if first is not None else y0, y0) - s * q.uniform(2, 9)
        while y > y0 - 900: n = q.randrange(7, 22); k += d.column(q, x, y, n, s, dim); y -= s * (n + q.uniform(2, 14))
        o.append(k); x += s * gap
    return o
COLS = columns(); Q = random.Random(832); SPEED = [Q.uniform(11.5, 17) for _ in COLS]
def rain(t): z = shown(t) - 13; return ''.join(f'<use href="#K{i}" y="{v*(z if z < 0 else .55*z):.1f}"/>' for i, v in enumerate(SPEED))
BIG = [(x, y + Q.uniform(-120, 120), Q.randrange(6, 10), Q.uniform(66, 100), s) for x, y, s in ((34, 900, 88), (104, 150, 78), (1098, 620, 78), (1166, -100, 88), (205, -350, 104), (330, 1750, 92), (470, -100, 110), (590, 1500, 96), (720, -450, 106), (850, 1650, 92), (985, 0, 108))]        # where a column of large letters is, and its first at the beginning; how many; how fast; how large
LARGE = [[(min(7, i), d.pick(Q, i), i) for i in range(n)] for _, _, n, _, _ in BIG]
def large(t):
    """Large bright letters, one stream after another, gone by the still."""
    z = shown(t); o = ''
    if not -1.5 < z < 12.9: return o
    for (x, y, n, v, s), q in zip(BIG, LARGE):
        for again in range(4):
            Y = y - again * (n * s + 620) + v * (z + 1.5) * (1.15 - .018 * z)
            for c, i, j in q:
                a = Y - j * s * 1.02
                if -760 < a < 1960: o += f'<use href="#c{i}" transform="translate({x} {a:.1f}) scale({s*.0102:.3f})" fill="{d.SHADES[c]}"/>'
    return f'<g opacity="{left(t, 7.5, 12.9, .8):.3f}">{o}</g>'


# ---- the pills
def drop(t, side):
    """One of the pair that falls past the code onto the table: where, how it is turned, and whether it is behind the words yet."""
    z = shown(t); s = .2 + .8 * (side > 0); land = 8.4 + .8 * (side > 0); x0, x1 = 600 + side * 530, 600 + side * 210; z = z if z > -8 else 99
    if z > land:
        u = min(1, (z - land) / (12.9 - land)); up = 0 if z > 13 else 150 * abs(math.sin(TAU * .5 * 2 * u ** .8)) * (1 - u) ** 1.4; a = 10 * side + (0 if z > 13 else side * 26 * math.sin(TAU * 1.5 * u) * (1 - u) ** 1.3) + (1.4 * wave(t, 2, .25) if t > T0 else 0); return x1, 1790 - up, a, False
    u = (z - s) / (land - s); k = max(0, u); y = -900 + 2690 * (.62 * k + .38 * k * k); w = soft(min(1, max(0, (u - .7) / .3))); return x0 + (x1 - x0) * w, y if u > 0 else -1200, 90 * side * (1 - w) + 10 * side * w + 14 * math.sin(z * 1.4) * (1 - w), y < 1690
PILL = {-1: 'pr', 1: 'pb'}
def pair(t, behind):
    o = ''
    for g in (-1, 1):
        x, y, a, b = drop(t, g); z = shown(t)
        if z < -5: k = soft(go(t, -14, -6)); x, y, a, b = 600 + g * 210, 1790 - 2900 * k, 10 * g + 200 * g * k, y < 1690 and k > .05      # before that they lay on the table, and were taken up
        if b == behind and y > -900: o += f'<g transform="translate({x:.1f} {y:.1f}) scale(1.75)">{d.pill(PILL[g], round(a, 2))}</g>'
    return o
def high(t):
    """The other pair, which comes down turning and stops in the air."""
    o = ''; z = shown(t)
    for g, x, y, a, s in ((-1, 330, -440, -24, .4), (1, 860, -400, 20, 1.4)):
        w = left(t, s, 9.5 + s, 1.5) if z > 0 else soft(go(t, -14, -6)); r = 9 + s; u = (z - r) / (12.9 - r)
        for j in range(4):
            e = (z - r + 1.2 - .75 * j) / 3.6
            if 0 < e < 1 and z < 12.9: o += f'<ellipse cx="{x}" cy="{y}" rx="{150+330*e:.1f}" ry="{105+230*e:.1f}" transform="rotate({a} {x} {y})" fill="none" stroke="{d.GREEN}" stroke-width="{7*(1-e)+1.5:.1f}" opacity="{(1-e)*.95*min(1, (12.9-z)/1.5):.3f}"/>'
        o += f'<g transform="translate({x - g*60*w:.1f} {y - 760*w + 7*wave(t,1,.3*g)*(t>T0):.1f}) scale({2.1*(1+.5*w):.3f})">{d.pill(PILL[g], round(a + g*430*w + 2.5*wave(t,1,.1*g)*(t>T0), 2))}</g>' if w < 1 else ''
    return o
def rings(t):
    """Rings on the glass where they land."""
    z = shown(t); o = ''
    for g, land in ((-1, 8.4), (1, 9.2)):
        for j in range(3):
            e = (z - land - .6 * j) / 3
            if 0 < e < 1 and z < 12.9: o += f'<ellipse cx="{600+210*g}" cy="1836" rx="{70+250*e:.1f}" ry="{18+62*e:.1f}" fill="none" stroke="{d.PALE}" stroke-width="{6*(1-e)+1.5:.1f}" opacity="{(1-e)*min(1, (12.9-z)/1.2):.3f}"/>'
    return o
def moving(t): return {'rain': rain(t), 'large': large(t), 'behind': pair(t, True), 'rings': rings(t), 'pair': pair(t, False), 'high': high(t)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.code()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    swap(d.rain(12, 14, 1200, -700, 2110, 40, 1.12, 1, .85), g('rain')); light = '<circle cx="600" cy="80" r="620" fill="url(#lo)" opacity=".3"/>'; swap(light, light + g('large') + g('behind'))
    swap(d.put(d.pill('pr', -10), 390, 1790, 1.75) + d.put(d.pill('pb', 10), 810, 1790, 1.75) + d.put(d.pill('pr', -24), 330, -440, 2.1) + d.put(d.pill('pb', 20), 860, -400, 2.1), g('rings') + g('pair') + f'<svg x="-60" y="-760" width="1320" height="734" viewBox="-60 -760 1320 734">{g("high")}</svg>')
    return b.replace('</defs>', ''.join(f'<g id="K{i}">{d.draw(k, 40)}</g>' for i, k in enumerate(COLS)) + '</defs>', 1)
