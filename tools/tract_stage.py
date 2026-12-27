"""The things in the tract design "Stage lights" (tools/tracts.py, and its QR code in tools/tract_codes.py): our own drawings, as SVG.
It has the look of a pop concert at night (Daniel 2026-12-27 asked for a "kpop demon hunters themed tract"): nothing of the film's
characters, logo or songs is in it, and no singers beat demons, because it is Christ who has power over them. No people are drawn
but the dark heads of the crowd."""
import math, random
from tract_creatures import P, f, limb, put
from tract_spy import C, L, R, light
PINK, VIOLET, GOLD, CYAN, DARK = '#ff4fa8', '#9a5cff', '#ffd35c', '#6fe7ff', '#0d0620'
DEFS = (f'<linearGradient id="bl" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".45" stop-color="#ffd9f0"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
        f'<linearGradient id="gd" x2="1" y2="1"><stop stop-color="#fff3bd"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="#d98a1f"/></linearGradient>'
        '<filter id="gw" x="-150%" y="-20%" width="400%" height="140%"><feGaussianBlur stdDeviation="11"/></filter>'
        f'<radialGradient id="ball"><stop stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')


def sword(glow=PINK, tassel=None):
    """A shining sword, its point up at 0,-420 and the end of its grip at 0,60."""
    blade = 'M0 -420Q13 -396 13 -366L11 -34H-11L-13 -366Q-13 -396 0 -420Z'
    curl = lambda s: P('url(#gd)', limb([(0, -26, 9), (30 * s, -28, 8), (54 * s, -36, 7), (66 * s, -52, 6), (58 * s, -66, 5), (46 * s, -60, 4), (50 * s, -50, 2)]))
    knot = L('M0 62Q20 76 14 96', '#ffd35c', 3) + ''.join(L(d, tassel, 4) for d in ('M14 96C-4 104 -4 122 14 124C32 122 32 104 14 96', 'M14 104C2 90 -10 104 4 112C18 120 28 112 24 104')) + R(6, 124, 16, 9, '#ffd35c', 2) + P(tassel, 'M6 132H22L30 196Q14 204 -2 196Z') + ''.join(L(f'M{10+i*4} 136L{4+i*8} 194', '#fff', 1, 'opacity=".45"') for i in range(3))
    return f'<path d="{blade}" fill="{glow}" filter="url(#gw)" stroke="{glow}" stroke-width="16"/>' + P('url(#bl)', blade) + L('M0 -392V-40', '#fff', 3) + curl(1) + curl(-1) + R(-7, -22, 14, 74, '#3a1658', 5) + ''.join(L(f'M-7 {y}L7 {y+9}', GOLD, 3) for y in range(-14, 46, 13)) + C(0, 56, 10, 'url(#gd)') + C(0, -28, 10, '#fff') + C(0, -28, 7, glow) + (knot if tassel else '')
def beams(seed, y, n, length, x0=-900, x1=1800, o=.26, down=True):
    r = random.Random(seed); return '<g style="mix-blend-mode:screen">' + ''.join(light(round(x0 + (x1 - x0) * (i + .5) / n), y, (1 if down else -1) * (math.pi / 2 + r.uniform(-.5, .5)), r.uniform(.05, .1), length, r.choice((PINK, VIOLET, GOLD, CYAN, '#ff7ad0')), o) for i in range(n)) + '</g>'
def crowd(seed, y, c=DARK, lights=True, x0=-900, x1=1800, k=1., low=420):
    """The heads and raised hands of the crowd, with glowing light sticks."""
    r = random.Random(seed); o = ''; g = ''; x = x0
    while x < x1:
        yy = y + r.uniform(-9, 9) * k; o += limb([(x, yy + 60 * k, 34 * k), (x, yy + 34 * k, 22 * k), (x, yy + 17 * k, 10 * k)], 3) + limb([(x, yy + 2 * k, 15 * k), (x, yy - 5 * k, 15 * k)], 2)
        if lights and r.random() < .55:
            s = r.choice((-1, 1)); hx, hy = x + s * 27 * k, yy - r.uniform(38, 66) * k; a = r.uniform(-.35, .35); tx, ty = hx + math.sin(a) * 42 * k, hy - math.cos(a) * 42 * k; col = r.choice((PINK, PINK, GOLD, VIOLET, CYAN))
            o += limb([(x + s * 21 * k, yy + 40 * k, 8 * k), (x + s * 29 * k, yy + 4 * k, 6.5 * k), (hx, hy, 6 * k)], 3)
            g += f'<circle cx="{f(tx)}" cy="{f(ty)}" r="{f(30*k)}" fill="{col}" opacity=".3"/>' + L(f'M{f(hx)} {f(hy)}L{f(tx)} {f(ty)}', '#e9dcff', 5 * k) + C(tx, ty, 11 * k, col) + C(tx - 2 * k, ty - 3 * k, 5 * k, '#fff', 'opacity=".85"')
        x += r.uniform(38, 54) * k
    return g + P(c, o) + f'<path fill="{c}" d="M{x0} {y+40*k:.0f}H{x1}V{low}H{x0}Z"/>'
def roof(w, c, edge):
    """An old tiled roof with its corners turned up."""
    return P(c, f'M{-w} -16Q{-w*.72:.0f} -20 {-w*.42:.0f} -62H{w*.42:.0f}Q{w*.72:.0f} -20 {w} -16L{w*.94:.0f} -4Q0 8 {-w*.94:.0f} -4Z') + R(-w * .72, -4, w * 1.44, 56, c) + L(f'M{-w} -16Q{-w*.72:.0f} -20 {-w*.42:.0f} -62H{w*.42:.0f}Q{w*.72:.0f} -20 {w} -16', edge, 3) + ''.join(R(-w * .62 + i * w * .31 + 3, 8, w * .31 - 8, 26, edge, 2, 'opacity=".75"') for i in range(4))
def tower(c, lit): return P(c, 'M-9 0L-6 -150H6L9 0Z') + R(-20, -172, 40, 24, c, 5) + R(-26, -166, 52, 9, lit, 3) + P(c, 'M-11 -172H11L4 -214H-4Z') + L('M0 -212V-276', c, 4) + C(0, -278, 3.5, PINK)
def lantern(c): return L('M0 -140V-46', GOLD, 2.5) + f'<circle r="62" cy="0" fill="{c}" opacity=".22"/>' + R(-17, -48, 34, 9, '#d98a1f', 2) + P(c, 'M-17 -40C-52 -30 -52 30 -17 40H17C52 30 52 -30 17 -40Z') + L('M-9 -40C-26 -22 -26 22 -9 40M9 -40C26 -22 26 22 9 40', '#fff', 2, 'opacity=".5"') + R(-17, 39, 34, 9, '#d98a1f', 2) + L('M0 48V64', GOLD, 2.5) + P(PINK, 'M-6 62H6L10 104H-10Z')
def speaker(): return R(-62, -210, 124, 210, '#1a0d33', 8, f'stroke="#6b3fb0" stroke-width="3"') + ''.join(C(0, y, q, '#0a0418', 'stroke="#6b3fb0" stroke-width="5"') + C(0, y, q * .62, '#2a1650') + C(0, y, q * .28, PINK) for y, q in ((-62, 48), (-160, 32)))
def bars(seed, y, h, x0=-890, x1=1790):
    r = random.Random(seed); return ''.join(R(x, y - q, 13, q, 'url(#eq)', 4) for x in range(x0, x1, 20) for q in [h * (.18 + .8 * abs(math.sin(x / 83) * math.sin(x / 29 + 1)) * r.uniform(.6, 1))])
def flames(seed, y, h, c, x0=-900, x1=1800, step=46):
    r = random.Random(seed); return P(c, ''.join(limb([(x, y + 14, 30), (x - 16, y - h * .3, 21), (x + 8, y - h * .62 * k, 11), (x - 8, y - h * k, .8)], 3) for x in range(x0, x1, step) for k in [r.uniform(.55, 1.1)]))
def confetti(seed, n, w0, w1, h0, h1):
    r = random.Random(seed); return ''.join(f'<rect x="-5" y="-3" width="{r.choice((8,10,12))}" height="6" fill="{r.choice((PINK,GOLD,GOLD,CYAN,VIOLET,"#fff"))}" transform="translate({r.randint(w0,w1)} {r.randint(h0,h1)}) rotate({r.randint(0,180)})"/>' for _ in range(n))
def burst(x, y, s, c, n=18): return f'<g transform="translate({x} {y})">' + ''.join(L(f'M{f(s*.3*math.cos(a))} {f(s*.3*math.sin(a))}L{f(s*k*math.cos(a))} {f(s*k*math.sin(a))}', c, 3.5) + C(s * (k + .1) * math.cos(a), s * (k + .1) * math.sin(a), 3.5, '#fff') for i in range(n) for a, k in [(math.tau * i / n, .92 if i % 2 else .66)]) + '</g>'
