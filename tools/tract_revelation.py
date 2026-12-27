"""The drawings of the tract design "Horses of Revelation" (tools/tracts.py, and its QR code in tools/tract_codes.py), as in an old
engraving: black ink on parchment. The white horse of Revelation 19:11 with the armies of heaven behind (19:14), and the four horses of
Revelation 6:2-8 with the bow and crown, the great sword, the scales, and Hades following. No rider is drawn: He who sits on the white
horse is a blaze of light, and each of the four horses has its rider's sign over it. The horses themselves are in tract_horses.py."""
import math, random
from tract_creatures import P, f, limb, put
from tract_horses import horse
INK, BLOOD, GOLD, PAPER = '#17120e', '#9c1414', '#d9a531', '#f6efdf'
SNOW = ('#ffffff', '#8f8a86', '#ffffff', '#e4ded4', '#cfc8bd')
CRIMSON = ('#c4261c', '#5e0d0d', '#f0664e', '#2a0606', '#7a1212')
JET = ('#2c2a2c', '#000000', '#8a8480', '#0c0b0c', '#161415')
PALE = ('#c9d19a', '#6d7a4a', '#eef3c4', '#8f9a68', '#97a26c')
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
# a black line around whatever is drawn, as an engraver would cut it
DEFS = ''.join(f'<filter id="{n}" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="{r}" result="a"/><feFlood flood-color="{c}"/><feComposite in2="a" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>' for n, r, c in (('cut', 2, INK), ('cutw', 2, '#e9e0cf')))
DEFS += '<radialGradient id="blaze"><stop stop-color="#fff"/><stop offset=".45" stop-color="#fffbe8"/><stop offset=".75" stop-color="#ffeeb0" stop-opacity=".75"/><stop offset="1" stop-color="#ffe28a" stop-opacity="0"/></radialGradient>'
cut = lambda g, w='': f'<g filter="url(#cut{w})">{g}</g>'


def lines(y0, y1, c, step=9, x0=-900, x1=1800, seed=1, o=.5):
    """Sky cut in long level lines, broken here and there."""
    r = random.Random(seed); d = ''; y = y0
    while y < y1:
        x = x0 + r.uniform(0, 80)
        while x < x1: w = r.uniform(90, 420); d += f'M{x:.0f} {y:.0f}q{w/4:.0f} {r.uniform(-3,3):.1f} {w/2:.0f} 0t{w/2:.0f} 0'; x += w + r.uniform(8, 60)
        y += step * r.uniform(.8, 1.2)
    return L(d, c, 1.6, f'opacity="{o}"')
def glory(x, y, r0, r1, c, n=120, w=2.2, seed=2, o=.75):
    """Rays, long and short by turns."""
    r = random.Random(seed); d = ''
    for i in range(n):
        a = math.tau * i / n; k = r0 * r.uniform(.96, 1.1); e = r1 * (1 if i % 2 else .62) * r.uniform(.9, 1); s = .0042 * (2.2 if i % 4 == 1 else 1)
        d += f'M{x+k*math.cos(a):.0f} {y+k*math.sin(a):.0f}L{x+e*math.cos(a-s):.1f} {y+e*math.sin(a-s):.1f}L{x+e*math.cos(a+s):.1f} {y+e*math.sin(a+s):.1f}Z'
    return f'<path fill="{c}" stroke="{c}" stroke-width="{w*.4:.1f}" opacity="{o}" d="{d}"/>'
def cloud(x, y, s, seed, c='#fffaf0', ink=INK):
    r = random.Random(seed); q = [(-120, 6, 34), (-78, -18, 44), (-26, -36, 54), (34, -30, 50), (84, -10, 42), (124, 10, 30)]; q = [(a, b + r.uniform(-8, 8), k * r.uniform(.9, 1.12)) for a, b, k in q]
    circ = ''.join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(k)}"/>' for a, b, k in q); base = '<rect x="-140" y="6" width="280" height="34" rx="17"/>'; arcs = ''
    for a, b, k in q:
        for j in (.8, .62, .44): arcs += f'M{f(a+k*j*math.cos(.2))} {f(b+k*j*math.sin(.2))}A{f(k*j)} {f(k*j)} 0 0 1 {f(a+k*j*math.cos(1.75))} {f(b+k*j*math.sin(1.75))}'
    return f'<g transform="translate({x} {y}) scale({s})"><g fill="{ink}" stroke="{ink}" stroke-width="5">{circ}{base}</g><g fill="{c}">{circ}{base}</g>{L(arcs, ink, 1.7, chr(111)+"pacity=" + chr(34) + ".7" + chr(34))}</g>'
def bank(y, seed, s=1., c='#fffaf0', ink=INK, x0=-950, x1=1850): r = random.Random(seed); return ''.join(cloud(x, round(y + r.uniform(-10, 14) * s), s, seed + x, c, ink) for x in range(x0, x1, round(190 * s)))
def ground(y, c, ink, seed, low=360):
    r = random.Random(seed); d = ''.join(f'M{x+r.uniform(-20,20):.0f} {y+k*13+r.uniform(-4,4):.0f}q{r.uniform(20,50):.0f} {r.uniform(-6,4):.0f} {r.uniform(60,150):.0f} 0' for k in range(1, 6) for x in range(-900, 1800, 110))
    return P(c, f'M-900 {low}V{y}' + ''.join(f'q45 {r.uniform(-14,8):.0f} 90 0' for _ in range(30)) + f'V{low}Z') + L(f'M-900 {y}' + 'q45 -4 90 0' * 30, ink, 2.5) + L(d, ink, 1.6, 'opacity=".6"')
def dust(x, y, s, c, ink): return ''.join(cloud(x + a * s, y + b * s, k * s, i, c, ink) for i, (a, b, k) in enumerate(((-190, 6, .3), (-250, -8, .42), (-320, 2, .36))))


def crown(): return P(GOLD, 'M-60 30L-74 -34L-38 -8L-22 -52L0 -12L22 -52L38 -8L74 -34L60 30Z') + P('#b07a16', 'M-60 14H60V32H-60Z') + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{BLOOD}"/>' for x, y in ((-74, -38), (-22, -56), (22, -56), (74, -38))) + ''.join(f'<circle cx="{x}" cy="23" r="5" fill="#fff"/>' for x in (-40, -13, 13, 40))
def bow(): return P('#7a4a22', limb([(-8, -112, 2), (6, -92, 5), (40, -52, 7), (52, 0, 9), (40, 52, 7), (6, 92, 5), (-8, 112, 2)])) + L('M-4 -106V106', '#fff', 2) + P(BLOOD, 'M44 -16H60V16H44Z')
def blade(c='#e9e4da'): return P(c, 'M0 -190L15 -160L13 26H-13L-15 -160Z') + L('M0 -166V14', '#7d766c', 2.5) + P(GOLD, limb([(-58, 34, 8), (-30, 26, 7), (0, 28, 9), (30, 26, 7), (58, 34, 8)])) + P('#5a2a16', 'M-7 32H7V84H-7Z') + f'<circle cx="0" cy="92" r="12" fill="{GOLD}"/>'
def scales(c=GOLD):
    pan = lambda x, y: L(f'M{x} {y}L{x-34} {y+78}M{x} {y}L{x+34} {y+78}', c, 2.5) + P(c, f'M{x-42} {y+76}H{x+42}Q{x+30} {y+104} {x} {y+104}Q{x-30} {y+104} {x-42} {y+76}Z')
    return P(c, limb([(-96, -54, 4), (-40, -74, 5), (0, -72, 6), (40, -66, 5), (96, -34, 4)])) + pan(-94, -52) + pan(94, -32) + f'<circle cx="0" cy="-84" r="11" fill="{c}"/>' + P(c, 'M-4 -74H4V112H-4ZM-30 112H30V122H-30Z')
def hades(x0, x1, y):
    """The dark that follows the pale horse."""
    from tract_stage import flames
    return flames(3, y, 210, '#1d2416', x0, x1, 44) + flames(6, y + 4, 130, '#46552f', x0, x1 - 30, 40) + flames(9, y + 8, 62, '#1d2416', x0, x1 + 10, 36)
steed = lambda k, x, y, s, w='', seed=1: cut(f'<g transform="translate({x} {y}) scale({-s*.96:.3f} {s*1.12:.3f})">{horse(k, "run", seed)}</g>', w)
def skull(c='#eef0d6'): return P(c, 'M-26 -4C-32 -40 32 -40 26 -4C26 6 18 8 16 14V26H-16V14C-18 8 -26 6 -26 -4Z') + P('#1d2416', 'M-17 -6a8 8 0 1 0 14 4a8 7 0 0 0 -14 -4ZM17 -6a8 8 0 1 1 -14 4a8 7 0 0 1 14 -4ZM0 4L5 13H-5Z') + L('M-8 17V26M0 17V26M8 17V26', '#1d2416', 2)
def star(x, y, s, c, tail): return L(f'M{x} {y}L{x+tail*s:.0f} {y-tail*1.5*s:.0f}M{x+6*s:.0f} {y+2*s:.0f}L{x+(tail*.8+6)*s:.0f} {y-tail*1.15*s:.0f}', c, 2 * s, 'opacity=".7"') + f'<path fill="{c}" transform="translate({x} {y}) scale({s})" d="M0 -20L5 -6L20 -6L8 3L12 18L0 9L-12 18L-8 3L-20 -6L-5 -6Z"/>'
