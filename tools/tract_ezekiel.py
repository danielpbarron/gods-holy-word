"""The drawings of the tract design "Ezekiel 10" (tools/tracts.py, and its QR code in tools/tract_codes.py), in the manner of 1930s metalwork. The cherubs
are drawn as Ezekiel 1 and 10 tell of them, and as docs/atc/pearls/ (IX, A) asks: each with four faces, the cherub's (an ox's), a man's, a lion's and an
eagle's (1:10, 10:14), and four wings, two spread to each other and two covering the body (1:11), the hands of a man under them (10:8), straight feet
like a calf's, of burnished bronze (1:7), like burning coals (1:13), and full of eyes, they and their wheels (10:12); a wheel beside each, like beryl, a
wheel in the midst of a wheel (10:9-10). The coals scattered over the city (10:2); the hand of the cherub in the fire (10:7); the house filled with the
cloud and the court with the brightness (10:4); the glory over the cherubs at the east gate (10:18-19). The one on the throne isn't drawn, only
brightness and the throne like sapphire (10:1). The faces are set round one head side by side so that all four can be seen."""
import math, random
from tract_creatures import P, f, limb, put
INK, GOLD, LIT, OLD, EMBER, COAL, FIRE, IVORY, BERYL, SEA, DEEP, SAPPHIRE, BRONZE = '#100e13', '#d9a63c', '#fbe3a0', '#8a5f1c', '#c93a16', '#7c1d10', '#ff9a2e', '#f4ead4', '#3fb39a', '#a5ead4', '#0f4d4a', '#2a4fb0', '#b9722a'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
S = lambda c, e, d, w=2: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" d="{d}"/>'
DEFS = ('<linearGradient id="em" x2="0" y2="1"><stop stop-color="#ffc65a"/><stop offset=".45" stop-color="#ee6a1f"/><stop offset="1" stop-color="#a3240f"/></linearGradient><linearGradient id="gm" x2="1" y2="1"><stop stop-color="#fbe3a0"/><stop offset=".5" stop-color="#d9a63c"/><stop offset="1" stop-color="#94651d"/></linearGradient>'
        '<radialGradient id="gl"><stop stop-color="#fffbe6"/><stop offset=".3" stop-color="#ffe9a6" stop-opacity=".9"/><stop offset="1" stop-color="#ffc65a" stop-opacity="0"/></radialGradient><g id="ey"><path fill="#fff8e4" stroke="#100e13" stroke-width="1.6" d="M-9 0Q0 -8.500 9 0Q0 8.500 -9 0Z"/><circle r="3.6" fill="#0f4d4a"/><circle r="1.5" fill="#100e13"/></g>').replace('8.500', '8.5')
eye = lambda x, y, s=1., a=0: f'<use href="#ey" transform="translate({f(x)} {f(y)}) rotate({f(a)}) scale({s:.2f})"/>'


def feather(x, y, a, n, w, c, e=INK, eyes=(.8,)):
    """A long feather from x, y toward the angle a (degrees, 0 to the right, 90 up)."""
    t = math.radians(a); q = lambda u, v: f'{f(x+u*math.cos(t)+v*math.sin(t))} {f(y-u*math.sin(t)+v*math.cos(t))}'
    return S(c, e, f'M{q(0,-w*.25)}L{q(n*.82,-w*.5)}Q{q(n,-w*.5)} {q(n,0)}Q{q(n,w*.5)} {q(n*.82,w*.5)}L{q(0,w*.25)}Z', 1.8) + L(f'M{q(n*.12,0)}L{q(n*(min(eyes)-.1 if eyes else .9),0)}', e, 1.2) + ''.join(eye(x + n * u * math.cos(t), y - n * u * math.sin(t), w / 24, -a) for u in eyes)
def man_face():
    b = S('url(#gm)', INK, 'M-25 -40Q0 -60 25 -40L24 -6Q18 24 0 32Q-18 24 -24 -6Z') + L('M-25 -40Q0 -26 25 -40', INK, 2.4) + L('M-17 -17Q-10 -23 -4 -17M17 -17Q10 -23 4 -17', INK, 2.6) + L('M-3 -14L-5 4H5L3 -14', INK, 1.8) + L('M-8 14Q0 18 8 14', INK, 2.4)
    return b + ''.join(P(INK, f'M{k*4} -10Q{k*10} -16 {k*17} -10Q{k*10} -6 {k*4} -10Z') + C(k * 10.5, -10.5, 1.8, LIT) for k in (-1, 1))
def lion_face():
    """Turned to the left."""
    b = ''.join(feather(6, -6, a, 46, 13, (OLD, BRONZE)[i % 2], INK, ()) for i, a in enumerate(range(-84, 128, 21)))
    return b + S('url(#gm)', INK, 'M8 -34L-16 -36L-28 -22L-54 -14L-58 0L-50 6L-54 18L-34 24L-10 22L12 8Z') + P(INK, 'M-54 -14L-59 -2L-46 -6Z') + L('M-50 6L-32 6L-24 -2M-28 -22L-14 -26M-36 14h.1M-42 11h.1M-30 13h.1', INK, 2.6) + P(INK, 'M-26 -17Q-18 -23 -10 -17Q-18 -12 -26 -17Z') + C(-18, -17.5, 1.8, LIT) + S(OLD, INK, 'M-2 -34L-6 -48L10 -44L12 -30Z')
def ox_face():
    """The cherub's face, an ox's, turned to the right."""
    return S(IVORY, INK, 'M-8 -30C-14 -52 2 -68 24 -66C10 -58 6 -48 10 -32Z') + S('url(#gm)', INK, 'M-16 -30L14 -34L28 -18L50 0L56 14L48 24L30 24L12 16L-12 22L-22 0Z') + S(OLD, INK, 'M-14 -22L-36 -28L-26 -10Z') + L('M54 14L40 16M46 6h.1M30 24L34 12', INK, 2.6) + P(INK, 'M12 -17Q20 -23 27 -15Q19 -11 12 -17Z') + C(20, -16.5, 1.8, LIT) + L('M0 -26V10M-8 -22V8', INK, 1.4)
def eagle_face():
    """Turned to the right, set over the rest."""
    return ''.join(feather(-2, 8, a, 40, 11, (OLD, BRONZE)[i % 2], INK, ()) for i, a in enumerate(range(118, 262, 18))) + S('url(#gm)', INK, 'M-20 22L-24 -8Q-20 -34 4 -34Q22 -32 26 -16L20 22Z') + S(LIT, INK, 'M20 -26Q44 -28 48 -2Q49 8 43 12Q40 0 22 -4Z') + L('M22 -14L38 -12', INK, 1.8) + P(INK, 'M2 -18Q10 -24 18 -17Q10 -12 2 -18Z') + C(10.5, -17.5, 1.8, LIT)
def hand(): return S('url(#gm)', INK, 'M-8 -8L-10 12L-16 26L-10 28L-4 18L-6 36L0 37L3 20L5 35L11 33L9 16L15 26L19 22L12 4L10 -8Z', 1.6)
def cherub():
    """A cherub from in front, about 400 high to the eagle's head and 440 from wing to wing; soles at y 0."""
    b = ''
    for k in (-1, 1):
        for i in range(9): a = 80 - i * 10.5; b += feather(k * 26, -238, a if k > 0 else 180 - a, 186 + 26 * math.sin(i / 8 * math.pi * .62), 27, ('url(#em)', EMBER)[i % 2], INK, (.86, .62))
    b += S('url(#em)', INK, 'M-36 -244Q0 -262 36 -244L30 -120L34 -36H-34L-30 -120Z')
    for k in (-1, 1): b += S('url(#gm)', INK, f'M{k*5} -92H{k*31}L{k*27} -26H{k*8}Z') + S(BRONZE, INK, f'M{k*7} -26H{k*28}L{k*34} 0H{k*20}L{k*19} -10L{k*17} 0H{k*4}Z') + L(f'M{k*13} -84V-34M{k*20} -84V-34', INK, 1.4) 
    for k in (-1, 1): b += S('url(#gm)', INK, limb([(k * 34, -226, 13), (k * 84, -188, 11), (k * 112, -150, 9)]), 2) + f'<g transform="translate({k*114} -148) rotate({-k*22}) scale({-k*1.25:.2f} 1.25)">{hand()}</g>'
    for i in range(5):
        for k in (1, -1): a = -(58 + i * 11.5); b += feather(k * 30, -240, a if k > 0 else 180 - a, 196 - 5 * abs(i - 2), 25, (EMBER, 'url(#em)')[i % 2], INK, (.86, .6))
    b += S('url(#gm)', INK, 'M-44 -250Q0 -276 44 -250L32 -232Q0 -248 -32 -232Z') + ''.join(eye(x, y, .8, a) for x, y, a in ((-26, -246, -14), (0, -254, 0), (26, -246, 14)))
    return b + put(eagle_face(), -4, -376, 1.12) + put(lion_face(), -32, -304, 1.16) + put(ox_face(), 32, -304, 1.16) + put(man_face(), 0, -296, 1.18)
def wheel(r=100, c=BERYL, lit=SEA, dark=DEEP, n=16):
    """A wheel in the midst of a wheel, like beryl, their rims full of eyes; middle at 0,0."""
    b = f'<circle r="{r}" fill="{c}" stroke="{INK}" stroke-width="2.4"/><circle r="{f(r*.76)}" fill="{dark}" stroke="{INK}" stroke-width="2.4"/><circle r="{f(r*.95)}" fill="none" stroke="{lit}" stroke-width="2"/><circle r="{f(r*.8)}" fill="none" stroke="{lit}" stroke-width="1.6"/>'
    b += ''.join(S(c, INK, f'M{f(r*.14*math.cos(a-.5))} {f(r*.14*math.sin(a-.5))}L{f(r*.76*math.cos(a-.05))} {f(r*.76*math.sin(a-.05))}L{f(r*.76*math.cos(a+.05))} {f(r*.76*math.sin(a+.05))}L{f(r*.14*math.cos(a+.5))} {f(r*.14*math.sin(a+.5))}Z', 1.4) for a in [math.tau * i / 12 for i in range(12)])
    b += ''.join(eye(r * .875 * math.cos(a), r * .875 * math.sin(a), r / 118, math.degrees(a) + 90) for a in [math.tau * (i + .5) / n for i in range(n)])
    X = r * .4; w = r * .13; e = lambda x, y: f'M{f(-x)} 0A{f(x)} {f(y)} 0 1 0 {f(x)} 0A{f(x)} {f(y)} 0 1 0 {f(-x)} 0Z'  # the other wheel, set across it
    b += f'<path fill="{lit}" fill-rule="evenodd" stroke="{INK}" stroke-width="2.4" d="{e(X, r*1.05)}{e(X-w, r*.86)}"/>' + ''.join(eye((X - w / 2) * math.cos(a), r * .955 * math.sin(a), r / 165, math.degrees(math.atan2(r * .955 * math.cos(a), -(X - w / 2) * math.sin(a)))) for a in [math.tau * (i + .5) / 12 for i in range(12)])
    return b + f'<circle r="{f(r*.17)}" fill="url(#gm)" stroke="{INK}" stroke-width="2.4"/>' + eye(0, 0, r / 85)


def fan(x, y, r0, r1, c, n, a0=0, a1=180, k=.5): return P(c, *[f'M{f(x+r0*math.cos(t-w))} {f(y-r0*math.sin(t-w))}L{f(x+r1*math.cos(t-w))} {f(y-r1*math.sin(t-w))}L{f(x+r1*math.cos(t+w))} {f(y-r1*math.sin(t+w))}L{f(x+r0*math.cos(t+w))} {f(y-r0*math.sin(t+w))}Z' for t, w in [(math.radians(a0 + (a1 - a0) * (i + .5) / n), math.radians((a1 - a0) / n) * k / 2) for i in range(n)]])
def fire(h, w, seed=1, cs=(EMBER, FIRE, LIT)):
    """Fire in tall even tongues, foot at y 0."""
    r = random.Random(seed); m = max(3, round(w / 22)); hs = [(.62 + .38 * r.random()) * (1 - .45 * abs(2 * i / (m - 1) - 1)) for i in range(m)]
    return ''.join(P(c, *[f'M{f(-w/2*k+w*k*(i+.5)/m-w*k/m*.8)} 0Q{f(-w/2*k+w*k*(i+.5)/m-w*k/m*.9)} {f(-h*q*k*.45)} {f(-w/2*k+w*k*(i+.5)/m)} {f(-h*q*k)}Q{f(-w/2*k+w*k*(i+.5)/m+w*k/m*.9)} {f(-h*q*k*.45)} {f(-w/2*k+w*k*(i+.5)/m+w*k/m*.8)} 0Z' for i, q in enumerate(hs)]) for c, k in zip(cs, (1, .74, .46)))
def coal(r, seed=1):
    q = random.Random(seed); p = [(r * q.uniform(.82, 1.1) * math.cos(a), r * q.uniform(.82, 1.1) * math.sin(a)) for a in [math.tau * i / 7 for i in range(7)]]; s = lambda k: 'M' + 'L'.join(f'{f(x*k)} {f(y*k)}' for x, y in p) + 'Z'
    return S(COAL, INK, s(1), 1.6) + P(EMBER, s(.76)) + P(FIRE, s(.48)) + P(LIT, s(.22))
def falling(seed, n, x0, x1, y0, y1, r=(7, 15), lean=.18):
    """Coals of fire coming down, each with its trail."""
    q = random.Random(seed); b = ''
    for i in range(n): x, y, z = x0 + (x1 - x0) * (i + q.random()) / n, q.uniform(y0, y1), q.uniform(*r); m = z * q.uniform(6, 11); b += P(FIRE, f'M{f(x-z*.7)} {f(y)}L{f(x+m*lean)} {f(y-m)}L{f(x+z*.7)} {f(y)}Z') + P(LIT, f'M{f(x-z*.3)} {f(y)}L{f(x+m*lean*.7)} {f(y-m*.7)}L{f(x+z*.3)} {f(y)}Z') + put(coal(z, i + 1), x, y)
    return b
def city(seed, y, c, edge, low, x0=-900, x1=1800, k=1., lit=None):
    """The city in steps, with towers."""
    r = random.Random(seed); b = ''; x = x0
    while x < x1:
        w, h, s = round(r.uniform(50, 96) * k), r.uniform(60, 150) * k, r.randrange(3); X = round(x); T = round(y - h); d = f'M{X} {low}V{T}' + (f'h{w}' if s == 0 else f'h{w*.2:.0f}v{-14*k:.0f}h{w*.2:.0f}v{-14*k:.0f}h{w*.2:.0f}v{14*k:.0f}h{w*.2:.0f}v{14*k:.0f}h{w*.2:.0f}' if s == 1 else f'h{w*.14:.0f}v{-9*k:.0f}h{w*.14:.0f}v{9*k:.0f}h{w*.14:.0f}v{-9*k:.0f}h{w*.16:.0f}v{9*k:.0f}h{w*.14:.0f}v{-9*k:.0f}h{w*.14:.0f}v{9*k:.0f}h{w*.14:.0f}') + f'V{low}Z'
        b += S(c, edge, d, 2.4) + L(f'M{X+w*.2:.0f} {T+16*k:.0f}V{low}M{X+w*.8:.0f} {T+16*k:.0f}V{low}', edge, 1.6) + (P(lit, f'M{X+w*.4:.0f} {T+44*k:.0f}v{-20*k:.0f}h{w*.2:.0f}v{20*k:.0f}Z') if lit else ''); x += w * r.uniform(.96, 1.3)
    return b
def cloud(x, y, r, c, e=INK, n=3): return ''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r*(1-i/n))}" fill="{c if i%2==0 else e}" stroke="{e}" stroke-width="2.4"/>' for i in range(n))
def clouds(seed, y, x0=-900, x1=1800, c=IVORY, e='#d9bf86', r=42, step=58):
    """A cloud in rounds, laid like scales."""
    q = random.Random(seed); return ''.join(cloud(x, y + q.uniform(-12, 12), r * q.uniform(.8, 1.15), c, e, 4) for x in range(x0, x1, step))
def house():
    """The front of the house with its two pillars, brightness in its door; 360 wide, 290 high."""
    b = S('url(#gm)', INK, 'M-180 0V-210H-150V-236H-110V-262H110V-236H150V-210H180V0Z', 2.6) + L('M-172 -200H172M-142 -226H142M-104 -250H104', INK, 2) + S(LIT, INK, 'M-62 0V-160H-46V-176H46V-160H62V0Z', 2.4) + P('#fffbe6', 'M-40 0V-150H40V0Z')
    for k in (-1, 1): b += S(BRONZE, INK, f'M{k*78} 0V-156H{k*108}V0Z', 2.4) + L(f'M{k*86} -4V-150M{k*93} -4V-150M{k*100} -4V-150', INK, 1.6) + S(GOLD, INK, f'M{k*70} -156H{k*116}L{k*108} -192H{k*78}Z', 2.4) + S(OLD, INK, f'M{k*70} 0H{k*116}V-12H{k*70}Z', 2) + L(f'M{k*130} -180V-10M{k*142} -180V-10M{k*154} -180V-10M{k*166} -180V-10', INK, 1.6)
    return b
def gate():
    """The east gate of Yehvah's house, 420 wide, 230 high."""
    return S('url(#gm)', INK, 'M-210 0V-170H-190V-190H-120V-170H-100V-150H100V-170H120V-190H190V-170H210V0Z', 2.6) + S(INK, INK, 'M-56 0V-96H-42V-112H42V-96H56V0Z') + P(LIT, 'M-44 0V-88H44V0Z') + L('M-176 -160V-8M-160 -160V-8M-144 -160V-8M-128 -160V-8M176 -160V-8M160 -160V-8M144 -160V-8M128 -160V-8M-92 -132H92M-92 -124H92', INK, 1.8)
def reaching():
    """The hand of the cherub from under his wing, taking of the fire; the hand at 0,0, the wing toward the upper left, about 330 long."""
    b = S('url(#gm)', INK, 'M-250 -118L-60 -44L-40 -10L-66 10L-262 -66Z', 2.4) + ''.join(feather(-330, -20, a, 236 - 7 * i, 34, ('url(#em)', EMBER)[i % 2], INK, (.84, .56)) for i, a in enumerate((34, 24, 14, 4)))
    return b + S('url(#gm)', INK, 'M-70 -48L-26 -50L14 -40L46 -20L42 -10L16 -20L44 4L36 13L8 -6L30 24L20 30L-4 6L8 34L-3 37L-22 12L-60 12L-78 -6Z', 2.4) + L('M-26 -50L-8 -30L16 -20M-8 -30L8 -6M-14 -22L-4 6', INK, 1.8)
def throne():
    """What was over the extended surface: something like a sapphire stone, like a throne, and brightness; middle of its foot at 0,0."""
    return C(0, -40, 230, 'url(#gl)') + fan(0, 0, 60, 330, LIT, 25, 0, 180, .34).replace('/>', ' opacity=".55"/>') + S(SAPPHIRE, LIT, 'M-58 0V-16H-46V-60H-34V-104H34V-60H46V-16H58V0Z', 2.6) + S('#5f86e6', LIT, 'M-24 -16V-92H24V-16Z', 2) + L('M-300 6H300M-270 13H270M-230 20H230', '#cfeef0', 3)
