"""The drawings of the tract design "Soap" (tools/tracts.py, and its QR code in tools/tract_codes.py): bars of pink soap and suds, a basement of concrete
under one bare bulb, two taped fists, furniture as in a catalog, photocopied sheets on a wall, a lit match and an old house. Our own drawings, with
nothing taken from any film."""
import math, random
from tract_creatures import P, f, put
INK, GRIME, WALL, FLOOR, PALE, SICK, PAPER = '#12110d', '#2b2a22', '#6f6c60', '#3d3b32', '#a8a493', '#e6dc7e', '#e9e6da'
PINK, ROSE, DEEP, SHINE = '#f19ab4', '#d9708f', '#a8405f', '#ffd3df'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = ('<radialGradient id="bu"><stop stop-color="#fff6b8" stop-opacity=".95"/><stop offset=".12" stop-color="#f3e88c" stop-opacity=".62"/><stop offset=".5" stop-color="#d9cf6a" stop-opacity=".2"/><stop offset="1" stop-color="#d9cf6a" stop-opacity="0"/></radialGradient>'
        f'<linearGradient id="so" x2="0" y2="1"><stop stop-color="{SHINE}"/><stop offset=".2" stop-color="{PINK}"/><stop offset="1" stop-color="{ROSE}"/></linearGradient>'
        '<linearGradient id="pi" x2="0" y2="1"><stop stop-color="#2a2820"/><stop offset=".3" stop-color="#8d8975"/><stop offset="1" stop-color="#1c1b15"/></linearGradient>'
        '<linearGradient id="dk" x2="0" y2="1"><stop stop-color="#12110d" stop-opacity=".85"/><stop offset=".5" stop-color="#12110d" stop-opacity="0"/></linearGradient>')
def bar(w=200, h=104, d=30, r=30):
    """A bar of soap from a little above, middle of its face at 0,0; an oval ring is pressed in it."""
    x, y = -w / 2, -h / 2; g = lambda q, c, k='': f'<rect x="{f(x+q)}" y="{f(y+q)}" width="{f(w-2*q)}" height="{f(h-2*q)}" rx="{f(max(4,r-q))}" {k or f"fill={chr(34)}{c}{chr(34)}"}/>'
    ring = lambda c, k, o: f'<rect x="{f(x+w*.12)}" y="{f(y+h*.2+k)}" width="{f(w*.76)}" height="{f(h*.6)}" rx="{f(h*.3)}" fill="none" stroke="{c}" stroke-width="4" opacity="{o}"/>'
    return f'<rect x="{f(x)}" y="{f(y+d*.5)}" width="{w}" height="{f(h+d*.5)}" rx="{r}" fill="{DEEP}"/>' + g(0, 'url(#so)') + g(5, '', f'fill="none" stroke="{SHINE}" stroke-width="3" opacity=".7"') + ring(SHINE, 3, .8) + ring(DEEP, 0, .55)
def suds(seed, w, h, n=34, lo=6, hi=24):
    """Foam heaped on y 0."""
    r = random.Random(seed); b = ''
    for q in sorted(((r.uniform(-w / 2, w / 2), r.random(), r.uniform(lo, hi)) for _ in range(n)), key=lambda q: -q[1]):
        x, t, s = q; y = -t * h * (1 - (2 * x / w) ** 2); b += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(s)}" fill="#fff" fill-opacity=".86" stroke="#d99bb0" stroke-width="1.4"/><path fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" d="M{f(x-s*.55)} {f(y-s*.2)}A{f(s*.6)} {f(s*.6)} 0 0 1 {f(x-s*.1)} {f(y-s*.58)}"/><circle cx="{f(x+s*.35)}" cy="{f(y+s*.3)}" r="{f(s*.16)}" fill="#f3b9ca"/>'
    return b
def bubbles(seed, n, x0, x1, y0, y1, hi=20):
    r = random.Random(seed); o = ''
    for _ in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(4, hi); o += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(s)}" fill="#ffd3df" fill-opacity=".14" stroke="#ffd3df" stroke-opacity=".75" stroke-width="1.6"/><path fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" d="M{f(x-s*.6)} {f(y-s*.15)}A{f(s*.62)} {f(s*.62)} 0 0 1 {f(x-s*.1)} {f(y-s*.62)}"/>'
    return o
def bulb(drop=90, glow=300):
    """A bare bulb on its wire; the wire's top at 0,0."""
    return C(0, drop + 42, glow, 'url(#bu)') + L(f'M0 0V{drop}', INK, 5) + B('#4a4637', f'M-11 {drop}H11V{drop+22}H-11Z', 2.5) + L(f'M-11 {drop+8}H11M-11 {drop+15}H11', INK, 2) + f'<path fill="#fffbe0" stroke="#fff1a0" stroke-width="3" d="M-10 {drop+22}C-10 {drop+34} -26 {drop+38} -26 {drop+58}A26 26 0 0 0 26 {drop+58}C26 {drop+38} 10 {drop+34} 10 {drop+22}Z"/>' + L(f'M-7 {drop+26}L-9 {drop+54}L-3 {drop+46}L3 {drop+54}L9 {drop+46}L7 {drop+26}', '#d98a1e', 2)
def pipe(y, x0=-900, x1=1800, w=20, joints=(), drips=()):
    b = f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{w}" fill="url(#pi)"/>'
    b += ''.join(f'<rect x="{x-9}" y="{y-4}" width="18" height="{w+8}" rx="3" fill="url(#pi)" stroke="{INK}" stroke-width="1.5"/>' for x in joints)
    return b + ''.join(L(f'M{x} {y+w}v5', PALE, 2) + f'<path fill="{PALE}" d="M{x} {y+w+18}q-5 9 0 13q5 -4 0 -13Z"/>' for x in drips)
def shoes(): return ''.join(B(c, f'M{x} 0V-18Q{x+8} -14 {x+14} -20Q{x+22} -8 {x+36} -8Q{x+42} -5 {x+41} 0Z', 2) + L(f'M{x+14} -17l6 4M{x+18} -13l6 3', PALE, 1.4) for x, c in ((-26, '#23211a'), (-6, '#38352a')))
def basement():
    """Concrete, pipes, one bulb, a ring of light on the floor; 340 high."""
    r = random.Random(4); b = f'<path fill="{WALL}" d="M-900 0H1800V236H-900Z"/>'
    b += L(''.join(f'M-900 {y}H1800' for y in (62, 120, 178)) + ''.join(f'M{x+(y//58%2)*60} {y}v58' for y in (4, 62, 120, 178) for x in range(-900, 1800, 120)), '#4f4c42', 3, 'opacity=".75"')
    b += ''.join(L(f'M{f(x)} {f(y)}v{f(r.uniform(20,90))}', '#3a382d', r.uniform(3, 12), 'opacity=".28"') for x, y in ((r.uniform(-900, 1800), r.uniform(50, 130)) for _ in range(46)))
    b += f'<path fill="{FLOOR}" d="M-900 236H1800V342H-900Z"/>' + L('M-900 237H1800', INK, 5) + '<ellipse cx="450" cy="290" rx="270" ry="42" fill="#d9cf6a" opacity=".34"/><ellipse cx="450" cy="290" rx="190" ry="28" fill="#f3e88c" opacity=".4"/>'
    b += ''.join(f'<path fill="{c}" d="M{x} 0H{x+w}V262H{x}Z"/>' + L(f'M{x} 0V262H{x+w}V0', INK, 4) for x, w, c in ((-420, 54, '#58554a'), (64, 54, '#5d5a4e'), (782, 54, '#5d5a4e'), (1240, 54, '#58554a')))
    b += ''.join(put(shoes(), x, y, 1, k) for x, y, k in ((214, 254, 1), (286, 250, 1), (356, 252, -1), (548, 251, 1), (616, 252, -1), (690, 254, 1), (-120, 256, 1), (-260, 258, -1), (930, 256, 1), (1080, 258, -1)))
    b += L('M424 300H476M424 306H476M424 312H476M428 294H472M428 318H472', INK, 3)
    b += '<path fill="url(#dk)" d="M-900 0H1800V340H-900Z"/>' + pipe(18, joints=(-600, -210, 180, 300, 640, 990, 1420), drips=(330, 700)) + pipe(46, w=12, joints=(-500, 100, 560, 1130)) + put(bulb(74, 330), 450, 0)
    return b + L('M560 58V96M546 96H574', '#1c1b15', 6) + C(560, 100, 14, '#8f2a20', f'stroke="{INK}" stroke-width="3"') + C(560, 100, 4, INK)
def fist(c='#d8a27c', d='#9a6446', wrap=PAPER):
    """A fist struck out to the right, taped at the wrist; knuckles at x 0, middle of it at y 0."""
    b = B(c, 'M-420 -30C-330 -52 -240 -52 -170 -36L-150 44C-230 58 -330 52 -420 40Z', 4)
    b += B(wrap, 'M-196 -46C-180 -52 -150 -54 -128 -52L-120 52C-150 58 -176 56 -192 52C-204 20 -206 -16 -196 -46Z', 4) + L('M-184 -47L-168 53M-164 -51L-146 54M-142 -52L-128 40M-194 -10L-126 -30M-196 22L-122 8', '#8d8975', 3)
    b += B(c, 'M-128 -52C-100 -66 -50 -68 -20 -60C-4 -56 4 -44 2 -30L4 34C4 50 -8 60 -26 60L-90 62C-108 60 -118 56 -120 52Z', 4)
    b += B(c, 'M-62 -34C-40 -44 -8 -44 0 -32C8 -18 4 -4 -6 0L-60 4C-74 0 -76 -26 -62 -34Z', 3.5) + L('M-4 0C8 6 8 22 -2 27M-4 27C6 32 6 46 -6 52M-52 28L-4 27M-50 50L-8 52', INK, 3.5)
    b += B(c, 'M-116 -14C-96 -30 -78 -22 -62 -4L-28 8C-14 14 -14 32 -30 34C-50 36 -78 30 -96 20C-108 14 -116 4 -116 -14Z', 4) + L('M-38 14Q-24 18 -26 28', d, 3)
    return b + L('M-104 -46C-80 -54 -56 -54 -34 -50M-24 -52q10 2 14 10M-300 -20C-260 -26 -230 -26 -206 -20M-360 26C-300 36 -250 38 -210 34', d, 4, 'opacity=".8"')
def burst(n=14, a=60, b_=120):
    return L(''.join(f'M{f(math.cos(t)*a)} {f(math.sin(t)*a)}L{f(math.cos(t)*k)} {f(math.sin(t)*k)}' for t, k in ((2 * math.pi * i / n, b_ * (1 if i % 2 else .8)) for i in range(n))), SICK, 7)
def sheet(kind, w=170, h=220):
    """A photocopied sheet, taped up; its writing is only strokes."""
    r = random.Random(kind); b = f'<path fill="{INK}" opacity=".45" d="M{-w/2+6} 8h{w}v{h}h{-w}Z"/>' + f'<path fill="{PAPER}" d="M{-w/2} 0h{w}v{h-16}l-16 16h{16-w}Z"/><path fill="#b8b4a4" d="M{w/2} {h-16}h-16v16Z"/>'
    b += C(0, 78, 54, INK) + (put(bar(200, 104, 26), 0, 74, .42) if kind == 1 else put(fist(PAPER, '#8d8975'), 40, 78, .3) if kind == 2 else put(match(), 0, 118, .6) if kind == 3 else put(bulb(20, 10), 0, 34, .8))
    b += ''.join(f'<path d="M{f(-w*.38)} {y}h{f(w*.76*r.uniform(.6,1))}" stroke="{INK}" stroke-width="{k}"/>' for y, k in ((150, 9), (166, 9), (182, 3), (191, 3), (200, 3)))
    b += ''.join(C(r.uniform(-w / 2 + 4, w / 2 - 4), r.uniform(6, h - 20), r.uniform(.5, 1.8), INK) for _ in range(40))
    return b + ''.join(f'<path fill="#d8cf9a" fill-opacity=".85" transform="translate({x} 2) rotate({a})" d="M-22 -8H22V8H-22Z"/>' for x, a in ((-w / 2 + 8, -38), (w / 2 - 8, 36)))
def match():
    """A lit match, standing; the flame's foot at 0,0."""
    return P('#d9571a', 'M0 10C-30 4 -30 -26 -14 -50C-10 -36 -4 -40 -2 -56C-2 -76 8 -88 6 -104C30 -80 38 -44 26 -14C20 2 12 8 0 10Z') + P('#ffd75a', 'M2 6C-14 0 -14 -20 -4 -34C0 -26 4 -34 6 -48C20 -30 22 -8 12 2C8 6 4 6 2 6Z') + B('#5a1a12', 'M-6 -8Q2 -16 10 -8L9 14H-5Z', 1.5) + P('#d9b678', 'M-4 14H8L7 120H-3Z')
def catalog():
    """Furniture as a catalog shows it, in plain lines; floor at y 0."""
    c, d = '#f7f4ea', '#c9c3ae'; b = L('M-900 2H1800', INK, 3)
    sofa = B(c, 'M-110 -14V-56Q-110 -70 -96 -70Q-82 -70 -82 -56V-40H82V-56Q82 -70 96 -70Q110 -70 110 -56V-14Z') + B(d, 'M-82 -40V-92Q-82 -100 -74 -100H74Q82 -100 82 -92V-40Z') + L('M0 -100V-40M-82 -40H82M-94 -14L-98 0M94 -14L98 0', INK, 3)
    lamp = B(d, 'M-28 -190H28L40 -140H-40Z') + L('M0 -140V-6M-24 0Q0 -12 24 0M14 -140v14', INK, 4)
    chair = B(d, 'M-34 -52L-44 -124Q-20 -134 6 -126L10 -52Z') + B(c, 'M-36 -52H34L38 -42H-34Z') + L('M-30 -42L-38 0M32 -42L40 0M-10 -42L-12 0', INK, 4)
    table_ = B(c, 'M-70 -56H70V-46H-70Z') + L('M-58 -46L-66 0M58 -46L66 0', INK, 4) + B(d, 'M-14 -56C-22 -70 -12 -78 -8 -88H8C12 -78 22 -70 14 -56Z', 2.5) + L('M0 -88Q-4 -110 -20 -118M0 -88Q6 -112 20 -122M0 -88V-128', INK, 2.5)
    shelf = B(c, 'M-60 0V-170H60V0Z') + L('M-60 -128H60M-60 -86H60M-60 -44H60', INK, 3) + ''.join(B(k, f'M{x} {y}v{-h}h{w}v{h}Z', 2) for x, y, w, h, k in ((-50, -130, 10, 30, d), (-40, -130, 8, 34, c), (-32, -130, 12, 26, INK), (20, -88, 24, 22, d), (-48, -46, 12, 30, INK), (-36, -46, 10, 26, d), (6, -46, 34, 14, d), (-44, -2, 60, 26, d)))
    for g, x, h in ((shelf, -620, 170), (sofa, -380, 100), (lamp, -200, 190), (chair, -90, 130), (table_, 90, 128), (sofa, 372, 100), (lamp, 536, 190), (chair, 622, 130), (table_, 780, 128), (shelf, 940, 170), (sofa, 1150, 100), (lamp, 1330, 190), (chair, 1440, 130), (shelf, 1620, 170)):
        b += put(g, x, 0) + L(f'M{x+16} {-h-4}L{x+34} {-h-26}H{x+92}', DEEP, 2.5) + f'<path stroke="{INK}" stroke-width="3" d="M{x+40} {-h-34}h46"/>'
    return b
def house():
    """An old house, half boarded up; its door at 0,0."""
    W, D = '#3a382e', '#23221b'; b = B(W, 'M-190 0V-150H150V0Z', 3) + B(W, 'M-120 -150V-250H-20V-150Z', 3) + B(D, 'M-136 -248L-70 -330L-4 -248Z', 3) + B(D, 'M-206 -148L-160 -216H-120V-150ZM-20 -216H126L170 -148H-20Z', 3) + B(D, 'M70 -216V-268H96V-216Z', 3)
    b += L(''.join(f'M-188 {y}H148' for y in range(-138, -4, 13)) + ''.join(f'M-118 {y}H-22' for y in range(-238, -152, 13)), '#2a2820', 2)
    win = lambda x, y, lit=0, bd=1: B('#f3e88c' if lit else INK, f'M{x} {y}h38v54h-38Z', 4, '#8d8975') + (L(f'M{x+19} {y}v54M{x} {y+27}h38', '#8d8975', 3) if not bd else L(f'M{x-6} {y+10}l50 10M{x-5} {y+40}l48 -14', '#7a6d50', 9))
    b += (C(-70, -204, 90, 'url(#bu)') + win(-89, -228, 1, 0)) + win(-160, -112) + win(-100, -112, 0, 0) + win(84, -112) + win(20, -206 + 8, 0, 0).replace('M20 -198h38v54h-38Z', 'M20 -200h38v44h-38Z').replace('v54', 'v44')
    b += B(D, 'M-44 -128H64L78 -112H-58Z', 3) + L('M-48 -112V0M68 -112V0', '#8d8975', 7) + B('#4a2a22', 'M-14 0V-92H34V0Z', 3, '#8d8975') + C(26, -44, 3, SICK) + B(D, 'M-62 0H82V10H-62ZM-74 10H94V22H-74Z', 2.5)
    return b
