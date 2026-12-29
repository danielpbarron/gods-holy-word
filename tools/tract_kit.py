"""Drawing tools shared by the tract designs of events in Scripture (sections 60 and on in tools/tracts.py, their codes in tools/tract_codes.py), on top of
tract_creatures.py. Nobody's face is drawn with them: people are seen from behind, bowed down or lying still."""
import math, random
from tract_creatures import P, f, put, limb, along, smooth
_s = lambda w, e: f' stroke="{e}" stroke-width="{f(w)}" stroke-linejoin="round" stroke-linecap="round"' if w else ''
B = lambda c, d, w=0, e='#000', x='': f'<path fill="{c}"{_s(w, e)} {x} d="{d}"/>'
L = lambda d, c, w=3, x='': f'<path fill="none" stroke="{c}" stroke-width="{f(w)}" stroke-linecap="round" stroke-linejoin="round" {x} d="{d}"/>'
C = lambda x, y, r, c, w=0, e='#000', x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"{_s(w, e)} {x_}/>'
R = lambda x, y, w, h, c, k=0, e='#000', x_='': f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"{_s(k, e)} {x_}/>'
poly = lambda q: 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in q) + 'Z'
turn = lambda s, x=0, y=0, a=0, k=1, g=1: f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({k*g:.3f} {k:.3f})">{s}</g>'
dim = lambda s, o: f'<g opacity="{o}">{s}</g>'
_stop = lambda q: ''.join(f'<stop offset="{o}" stop-color="{c[0] if isinstance(c, tuple) else c}"' + (f' stop-opacity="{c[1]}"' if isinstance(c, tuple) else '') + '/>' for o, c in q)
lin = lambda i, q, x1=0, y1=0, x2=0, y2=340: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{_stop(q)}</linearGradient>'
box = lambda i, q, x2=0, y2=1: f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{_stop(q)}</linearGradient>'
rad = lambda i, x, y, r, q: f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}">{_stop(q)}</radialGradient>'
def glow(i, x, y, r, c, o=.9): return rad(i, x, y, r, ((0, (c, o)), (.45, (c, o * .42)), (1, (c, 0)))) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>'
def clip(i, d, s): return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def pane(y0, y1, s, x0=-60, x1=1260): return f'<svg x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" viewBox="{x0} {y0} {x1-x0} {y1-y0}">{s}</svg>'
def rays(x, y, r, n, c, o=.5, a0=0, a1=math.tau, fat=.5, r0=0):
    k = (a1 - a0) / n; pt = lambda q, a: f'{f(x+q*math.cos(a))} {f(y+q*math.sin(a))}'
    return f'<path fill="{c}" opacity="{o}" d="' + ''.join(f'M{pt(r0, a0+k*i)}L{pt(r, a0+k*i)}L{pt(r, a0+k*(i+fat))}L{pt(r0, a0+k*(i+fat))}Z' for i in range(n)) + '"/>'
def person(robe='#f2e6cf', skin='#8a5a38', cloth='#c9b48e', sash=None, arms=(14, 14), staff=None, fold=None, w=0, e='#000', wood='#6b4424', hair='#2a1a12'):
    """A robed man seen from behind, 100 high, standing on 0,0. arms: how far each is raised, 0 hanging to 180 straight up; staff: 'held' out along the right arm, or 'stood' on the ground."""
    b = C(-8, -1, 5, skin) + C(8, -1, 5, skin) + B(robe, 'M-10 -81C-17 -78 -18 -64 -17 -46C-18 -28 -21 -12 -22 -3Q0 4 22 -3C21 -12 18 -28 17 -46C18 -64 17 -78 10 -81Q0 -84 -10 -81Z', w, e)
    if fold: b += L('M-7 -44Q-9 -22 -10 -6M7 -44Q9 -22 10 -6M0 -42V-8', fold, 1.6)
    if sash: b += L('M-16 -50Q0 -45 16 -50', sash, 5)
    for k, a in zip((-1, 1), arms):
        t = math.radians(a); u, v = k * math.sin(t), math.cos(t); h = (k * 12 + u * 36, -73 + v * 36)
        if k > 0 and staff == 'held': b += L(f'M{f(h[0]-u*26)} {f(h[1]-v*26-3)}L{f(h[0]+u*62)} {f(h[1]+v*62)}', wood, 3.6)
        if k > 0 and staff == 'stood': b += L(f'M{f(h[0]+3)} {f(h[1]-46)}V0', wood, 3.6)
        b += C(h[0] + u * 2, h[1] + v * 2, 4, skin) + B(robe, limb([(k * 11, -74, 6.8), (k * 12 + u * 18 + k * 2, -73 + v * 18, 6.4), (*h, 6)]), w, e)
    b += C(0, -90, 9, skin)
    return b + (B(cloth, 'M-10 -89C-11 -104 11 -104 10 -89C10 -80 13 -75 13 -69Q0 -63 -13 -69C-13 -75 -10 -80 -10 -89Z', w, e) + L('M-10 -93Q0 -89 10 -93', sash or fold or hair, 2.4) if cloth else B(hair, 'M-9.500 -88C-10 -102 10 -102 9.500 -88C9 -80 6 -77 0 -77C-6 -77 -9 -80 -9.500 -88Z'))
def bowed(robe='#f2e6cf', cloth='#c9b48e', skin='#8a5a38', w=0, e='#000', fold=None):
    """A man fallen on his face, facing right; about 90 long and 34 high, on 0,0."""
    return B(robe, 'M-32 0C-38 -16 -31 -33 -12 -34C3 -34 17 -25 27 -13L35 -3Q36 0 32 0Z', w, e) + (L('M-22 -4Q-24 -18 -12 -26M-8 -3Q-6 -14 4 -22', fold, 1.6) if fold else '') + C(56, -3, 3.4, skin) + B(robe, limb([(22, -13, 5), (38, -4, 4.4), (53, -3, 3.6)]), w, e) + B(cloth, 'M26 -8C26 -20 42 -20 44 -9C45 -2 40 0 34 0C28 0 26 -3 26 -8Z', w, e)
def fallen(robe='#f2e6cf', cloth='#c9b48e', skin='#8a5a38', w=0, e='#000'):
    """A man lying still on the ground, his head to the right; about 100 long."""
    return C(-46, -4, 4, skin) + B(robe, 'M-44 0C-49 -7 -40 -14 -24 -14C-6 -19 16 -20 31 -14C36 -10 35 -3 33 0Z', w, e) + C(45, -8, 8, skin) + B(cloth, 'M38 -8C38 -18 53 -18 54 -8C54 -3 50 0 45 0C40 0 38 -3 38 -8Z', w, e) + C(55, -2, 3.2, skin) + B(robe, limb([(18, -13, 5), (34, -5, 4.4), (52, -2, 3.4)]), w, e)
def horse(c, m, w=0, e='#000', eye=None):
    """A galloping horse, facing right; about 160 long and 100 high, its hooves at 0."""
    far = B(m, limb([(18, -46, 8), (30, -27, 4.6), (18, -12, 3), (26, -2, 3.4)]), w, e) + B(m, limb([(-34, -46, 10), (-34, -28, 5), (-48, -16, 3), (-46, -3, 3.4)]), w, e)
    return far + B(m, limb([(-48, -58, 4), (-70, -64, 6), (-92, -46, 2.500)]), w, e) + B(c, limb([(-42, -50, 13), (-10, -52, 13.5), (24, -56, 15), (42, -82, 9), (50, -97, 6.5)]), w, e) + B(c, limb([(28, -48, 8), (47, -36, 4.8), (46, -18, 3), (60, -8, 3.6)]), w, e) + B(c, limb([(-42, -50, 11), (-58, -34, 6), (-56, -16, 3.2), (-70, -5, 3.6)]), w, e) + B(m, 'M46 -110C32 -104 18 -84 12 -66C24 -72 36 -84 46 -96Z', w * .7, e) + B(c, 'M44 -102L46 -116L53 -106L74 -88Q78 -80 71 -78L58 -83L47 -88Z', w, e) + (C(58, -96, 2, eye) if eye else '')
def chariot(c, rim, k, wheel=True):
    """A light war chariot behind its horse, facing right; the wheel stands on 0. The pole ends at 78,-44."""
    b = L('M4 -26Q50 -24 78 -46', k, 4) + B(c, 'M-34 -26C-38 -44 -36 -56 -30 -60L-24 -56C-14 -40 8 -60 24 -66L28 -62C24 -48 26 -36 22 -26Z', 3, rim)
    return b + (roller(rim, k) if wheel else '')
def roller(rim, k, r=23, n=6): return ''.join(L(f'M0 {-r}L{f(r*math.cos(i*math.tau/n))} {f(-r+r*math.sin(i*math.tau/n))}', k, 2.6) for i in range(n)) + C(0, -r, r - 1.5, 'none', 4.2, rim) + C(0, -r, 4, rim)
def fish(c, e=None): return B(c, 'M30 0C18 -13 -8 -13 -24 0L-40 -11Q-34 0 -40 11L-24 0C-8 13 18 13 30 0Z') + (C(18, -2.500, 2, e) if e else '')
def tongue(h, c, w=1, seed=1):
    """One tongue of flame, h high, on 0,0."""
    r = random.Random(seed); a, b, g = r.uniform(-.1, .1) * h, r.uniform(.1, .22) * h, r.choice((1, -1)) * w
    return P(c, f'M0 0C{f(-g*h*.34)} {f(-h*.06)} {f(-g*h*.3)} {f(-h*.4)} {f(-g*h*.12)} {f(-h*.54)}C{f(-g*h*.1)} {f(-h*.4)} {f(-g*h*.02)} {f(-h*.42)} {f(-g*h*.04)} {f(-h*.6)}C{f(-g*h*.06)} {f(-h*.8)} {f(g*h*.05)+""} {f(-h*.88)} {f(a)} {f(-h)}C{f(g*b)} {f(-h*.78)} {f(g*h*.14)} {f(-h*.64)} {f(g*h*.2)} {f(-h*.5)}C{f(g*h*.36)} {f(-h*.3)} {f(g*h*.3)} {f(-h*.05)} 0 0Z')
def blaze(y, h, cs, x0=-900, x1=1800, step=46, seed=1):
    """A line of fire along y, in the colors cs from the back to the front."""
    r = random.Random(seed); return ''.join(''.join(put(tongue(h * (1 - i * .22) * r.uniform(.7, 1.15), c, 1, r.random()), x + r.uniform(-14, 14), y, 1) for x in range(x0 + i * 17, x1 + step, step)) for i, c in enumerate(cs))
def stars(seed, n, y0, y1, c='#fff', x0=-900, x1=1800, s=(.8, 2.2), o=.85): r = random.Random(seed); return f'<g fill="{c}" opacity="{o}">' + ''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" r="{r.uniform(*s):.1f}"/>' for _ in range(n)) + '</g>'
def hills(y, c, up, step, seed, x0=-900, x1=1800, low=700, w=0, e='#000'):
    """A line of hills across the page, their feet at y."""
    r = random.Random(seed); d = f'M{x0} {low}V{y}'; x = x0
    while x < x1: s = r.uniform(.75, 1.25) * step; h = r.uniform(.5, 1) * up; d += f'C{f(x+s*.3)} {f(y-h*.2)} {f(x+s*.34)} {f(y-h)} {f(x+s*.5)} {f(y-h)}S{f(x+s*.72)} {f(y-h*.1)} {f(x+s)} {y}'; x += s
    return B(c, d + f'V{low}Z', w, e)
def crags(y, c, up, step, seed, x0=-900, x1=1800, low=700, w=0, e='#000'):
    """A line of broken peaks."""
    r = random.Random(seed); d = f'M{x0} {low}V{y}'; x = x0
    while x < x1:
        s = r.uniform(.7, 1.3) * step; h = r.uniform(.5, 1) * up; d += ''.join(f'L{f(x+s*a)} {f(y-h*b)}' for a, b in ((.18, .3), (.3, .42), (.42, .86), (.5, 1), (.6, .8), (.68, .5), (.82, .34), (1, 0))); x += s
    return B(c, d + f'V{low}Z', w, e)
def rock(r, seed, c, lit, dark, w=0, e='#000', flat=.8):
    """A broken stone about 2r across, centred on 0,0."""
    q = random.Random(seed); n = q.randint(7, 9); v = [(r * q.uniform(.78, 1.08) * math.cos(a), r * flat * q.uniform(.78, 1.08) * math.sin(a)) for a in (i * math.tau / n + q.uniform(-.15, .15) for i in range(n))]; m = (q.uniform(-.2, .1) * r, q.uniform(-.25, 0) * r)
    return B(c, poly(v), w, e) + ''.join(P(lit if (v[i][1] + v[(i+1) % n][1]) < -r * .5 else dark if (v[i][1] + v[(i+1) % n][1]) > r * .4 else c, poly((v[i], v[(i+1) % n], m))) for i in range(n))
