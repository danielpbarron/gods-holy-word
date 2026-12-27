"""The drawings of the tract design "Bowling alley" (tools/tracts.py, and its QR code in tools/tract_codes.py): an old bowling alley with starbursts on the
wall, polished lanes, balls and pins, score sheets, hired shoes and a patterned rug. Our own drawings, with nothing taken from any film."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G, seg
INK, TEAL, SEA, CREAM, ORANGE, RUST, GOLD, WOOD, PINE, RED, WINE = '#1d1512', '#14535a', '#2f8f8c', '#fbeccb', '#ee7d2b', '#b5421f', '#f4b63c', '#d99a50', '#edbd78', '#d5342a', '#6e1f24'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3.5, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
R = lambda x, y, w, h, c, x_='': f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" {x_}/>'
DEFS = (G('wa', ((0, '#0d3a40', 1), (1, '#1f6e70', 1))) + G('la', ((0, '#8a5526', 1), (.4, '#d99a50', 1), (1, '#f0c684', 1))) + G('sh', ((0, '#fff', .75), (1, '#fff', 0)))
        + '<radialGradient id="ba" cx=".36" cy=".3" r=".8"><stop stop-color="#fff" stop-opacity=".75"/><stop offset=".25" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>')
def star(r, n=16, c=GOLD, hub=ORANGE, dots=1):
    """A starburst: long and short rays, a ball on the end of every long one."""
    b = ''
    for i in range(n):
        a = 2 * math.pi * i / n; k = r if i % 2 == 0 else r * .58; w = r * .045; x, y = k * math.cos(a), k * math.sin(a); u, v = -math.sin(a) * w, math.cos(a) * w
        b += P(c, f'M{f(u)} {f(v)}L{f(x)} {f(y)}L{f(-u)} {f(-v)}Z')
        if dots and i % 2 == 0: b += C(x, y, r * .065, (hub, CREAM)[i // 2 % 2])
    return b + C(0, 0, r * .15, hub) + C(0, 0, r * .07, CREAM)
def pin(tilt=0):
    """A bowling pin 100 high, standing at 0,0."""
    return f'<g transform="rotate({tilt} 0 -50)">' + B('#fffaf0', 'M-9 0C-19 -18 -20 -38 -12 -56C-7 -68 -10 -76 -10.500 -88A10.500 11 0 0 1 10.500 -88C10 -76 7 -68 12 -56C20 -38 19 -18 9 0Z', 3) + P('#000000', 'M9 -2C19 -18 20 -38 12 -56C9 -62 8 -66 8 -70C6 -44 10 -24 3 -2Z').replace('/>', ' opacity=".13"/>') + P(RED, 'M-9.500 -74C-9 -71 -8.500 -68 -9.500 -64H9.500C8.500 -68 9 -71 9.500 -74ZM-10.500 -62L-12 -57H12L10.500 -62Z') + '</g>'
def ball(r, c=TEAL, seed=1):
    q = random.Random(seed); m = ''.join(f'M{f(q.uniform(-.8,.5)*r)} {f(q.uniform(-.8,.8)*r)}q{f(q.uniform(.1,.4)*r)} {f(q.uniform(-.4,.4)*r)} {f(q.uniform(.2,.6)*r)} {f(q.uniform(-.2,.2)*r)}' for _ in range(7))
    m = L(m, CREAM, r * .05, 'opacity=".22"')
    return C(0, 0, r, c) + f'<g clip-path="circle({f(r)}px at 0 0)">{m}</g>' + C(0, 0, r, 'url(#ba)', f'stroke="{INK}" stroke-width="{f(max(3, r*.05))}"') + C(r * .1, -r * .42, r * .1, INK) + C(r * .36, -r * .34, r * .1, INK) + C(r * .18, -r * .1, r * .12, INK)
def floor(y0, y1, w0, w1, n=6, cx=450):
    """Lanes running away: y0 the far end, y1 the near; w0 and w1 a lane's width at each."""
    b = ''; q = lambda a, c, col: P(col, f'M{f(cx+a*w0)} {y0}H{f(cx+c*w0)}L{f(cx+c*w1)} {y1}H{f(cx+a*w1)}Z')
    for k in range(-n, n + 1):
        b += q(k - .5, k + .5, '#4a2a16') + q(k - .4, k + .4, 'url(#la)') + L(''.join(f'M{f(cx+(k-.4+.08*i)*w0)} {y0}L{f(cx+(k-.4+.08*i)*w1)} {y1}' for i in range(1, 10)), '#a86a30', 1.6, 'opacity=".55"') + q(k - .455, k - .415, INK) + q(k + .415, k + .455, INK)
        t = .56
        for i in range(-3, 4):
            u = t - abs(i) * .035; x = cx + (k + i * .1) * (w0 + (w1 - w0) * u); y = y0 + (y1 - y0) * u; s = (w1 * .018) * (.5 + u); b += P(RUST, f'M{f(x)} {f(y-s*3)}L{f(x+s)} {f(y+s)}H{f(x-s)}Z')
    return b
def rack10(s, x, y):
    """Ten pins set up, seen down the lane."""
    return ''.join(put(pin(), x + (i - r / 2) * 40 * s, y - (3 - r) * -0 - (r * 7 * s) + 0, s * (1 - r * .03)) for r in (3, 2, 1, 0) for i in range(r + 1))
def alley():
    """Lanes with the pins set; 340 high."""
    b = '<path fill="url(#wa)" d="M-900 0H1800V120H-900Z"/>' + ''.join(put(star(r, 16, c, h), x, y) for x, y, r, c, h in ((450, 50, 40, GOLD, ORANGE), (300, 40, 28, SEA, CREAM), (604, 44, 30, ORANGE, GOLD), (150, 52, 40, GOLD, RED), (760, 50, 40, SEA, ORANGE), (0, 40, 30, ORANGE, GOLD), (-160, 52, 42, GOLD, ORANGE), (-330, 44, 30, SEA, CREAM), (-520, 50, 42, ORANGE, GOLD), (-720, 46, 34, GOLD, RED), (920, 42, 30, GOLD, RED), (1080, 50, 42, ORANGE, GOLD), (1260, 46, 32, SEA, CREAM), (1440, 52, 42, GOLD, ORANGE), (1640, 46, 34, ORANGE, GOLD)))
    b += R(-900, 100, 2700, 70, '#120c0a') + R(-900, 92, 2700, 10, GOLD) + floor(166, 342, 150, 330, 9)
    b += ''.join(rack10(.62, 450 + k * 150, 184) for k in range(-9, 10)) + ''.join(P(TEAL, f'M{450+(k-.5)*150-9} 100h18v70h-18Z') for k in range(-9, 11))
    return b + '<ellipse cx="506" cy="318" rx="42" ry="8" opacity=".35"/>' + put(ball(44, TEAL, 3), 500, 276) + put(ball(26, RUST, 5), -40, 262) + put(ball(26, WINE, 7), 980, 262)
def ret():
    """The rack the balls come back on; 340 high."""
    b = R(-900, 0, 2700, 342, RUST) + P(ORANGE, ''.join(f'M{x} 0h45v232h-45Z' for x in range(-900, 1800, 90))) + R(-900, 226, 2700, 14, INK) + R(-900, 240, 2700, 102, '#b9793a') + L(''.join(f'M-900 {y}H1800' for y in (266, 292, 318)), '#8a5526', 3)
    b += ''.join(put(star(46, 16, CREAM, RED), x, 62) for x in (450, 90, -270, -630, 810, 1170, 1530))
    cs = [TEAL, RED, '#22201f', GOLD, SEA, WINE, '#3c5a9a', ORANGE]
    b += B(CREAM, 'M-840 214H1740Q1766 214 1766 240V262H-866V240Q-866 214 -840 214Z', 5) + R(-862, 232, 2624, 9, TEAL) + ''.join(B(CREAM, f'M{x-26} 262H{x+26}L{x+16} 322H{x-16}Z', 5) + R(x - 34, 318, 68, 12, INK) for x in range(-780, 1700, 246))
    return b + ''.join(put(ball(41, cs[(i * 3) % 8], i), -800 + i * 89, 176) for i in range(29))
def rug():
    """A patterned rug; 340 high, repeats every 300."""
    b = R(-900, 0, 2700, 342, WINE); d = lambda x, y, w, h: f'M{x} {y-h}L{x+w} {y}L{x} {y+h}L{x-w} {y}Z'
    st = lambda x, y, r, c: P(c, 'M' + 'L'.join(f'{f(x+(r if i%2==0 else r*.55)*math.cos(math.pi*i/8))} {f(y+(r if i%2==0 else r*.55)*math.sin(math.pi*i/8))}' for i in range(16)) + 'Z')
    for x in range(-900, 1801, 300):
        b += P(TEAL, d(x, 171, 150, 118)) + P(GOLD, d(x, 171, 128, 101)) + P(RUST, d(x, 171, 118, 93)) + P(CREAM, d(x, 171, 88, 69)) + P(TEAL, d(x, 171, 79, 62)) + st(x, 171, 46, GOLD) + st(x, 171, 33, WINE) + st(x, 171, 18, CREAM)
        for y, m in ((78, 1), (264, -1)): b += P(TEAL, d(x + 150, y, 58, 45)) + P(GOLD, d(x + 150, y, 42, 33)) + P(RUST, d(x + 150, y, 34, 26)) + st(x + 150, y, 16, CREAM)
        b += L(''.join(f'M{x+s*(104-i*21)} {171+m*(20+i*16.5)}l{s*10} {m*8}' for s in (1, -1) for m in (1, -1) for i in range(4)), CREAM, 5)
    for y in (0, 298): b += R(-900, y, 2700, 44, INK) + R(-900, y + 4, 2700, 36, RUST) + ''.join(P((GOLD, CREAM, SEA)[i % 3], d(-885 + i * 30, y + 22, 13, 14)) + P(WINE, d(-885 + i * 30, y + 22, 6, 6.5)) for i in range(91))
    return b
def strike():
    """Every pin going down before the ball; 340 high."""
    r = random.Random(9); b = R(-900, 0, 2700, 342, '#120c0a') + put(star(400, 32, '#3a1a12', '#120c0a', 0), 450, 190) + put(star(260, 24, RUST, ORANGE, 0), 450, 190) + floor(262, 342, 300, 420, 5)
    b += ''.join(put(pin(r.uniform(-160, 160)), x + r.uniform(-16, 16), r.uniform(120, 300), r.uniform(.9, 1.25)) for x in range(-860, 1800, 96) if not 230 < x < 670)
    return b + ''.join(put(pin(t), x, y, s) for x, y, s, t in ((296, 190, 1.1, -70), (352, 128, 1, -28), (430, 108, .9, 12), (520, 114, .95, 40), (590, 176, 1.1, 74), (312, 300, 1.1, -100), (606, 300, 1.15, 104), (390, 214, 1.05, -46), (512, 212, 1.05, 34))) + '<ellipse cx="450" cy="322" rx="70" ry="11" opacity=".45"/>' + put(ball(68, TEAL, 3), 450, 258)
def score():
    """Score sheets, pencil marks in the frames; 190 high."""
    b = R(-900, 0, 2700, 192, '#e8cf9a'); r = random.Random(4); w = 118
    for j in range(2):
        y = 20 + j * 80; b += R(-900, y, 2700, 70, '#fffaea') + L(f'M-900 {y}H1800M-900 {y+70}H1800', TEAL, 4); t = 0
        for i in range(23):
            x = -900 + i * w; b += L(f'M{x} {y}V{y+70}M{x+w-62} {y}V{y+28}M{x+w-31} {y}V{y+28}M{x+w-62} {y+28}H{x+w}', TEAL, 2.5); k = r.random(); m = '#3a3a44'; t += r.randint(8, 24)
            if k < .4: b += L(f'M{x+w-24} {y+6}l16 17M{x+w-8} {y+6}l-16 17', m, 4)
            elif k < .75: b += L(f'M{x+w-8} {y+5}l-16 19', m, 4) + seg(str(r.randint(5, 9)), x + w - 46, y + 14, 16, m)
            else: b += seg(str(r.randint(1, 4)), x + w - 46, y + 14, 16, m) + seg(str(r.randint(2, 5)), x + w - 15, y + 14, 16, m)
            if t > 290: t = 9
            b += seg(str(t), x + 44, y + 50, 22, m)
    return b + f'<g transform="translate(420 150) rotate(-14)">' + B(GOLD, 'M0 -8H210V8H0Z', 3) + B(PINE, 'M0 -8L-26 0L0 8Z', 3) + P(INK, 'M-26 0L-17 -3V3Z') + R(210, -8, 14, 16, '#b9b9b9') + B('#e88a8a', 'M224 -8H240V8H224Z', 3) + '</g>'
def shoe(a=RED, b_=TEAL):
    """A hired shoe, toe to the left, heel at the right; 150 wide."""
    return B('#6b3f1f', 'M-76 0V-10H74V0Z', 3) + B(a, 'M-76 -10C-80 -34 -50 -38 -26 -46L-6 -72L36 -72L40 -10Z') + B(b_, 'M36 -76C52 -70 66 -72 72 -78C70 -50 76 -30 74 -10H30Z') + B(b_, 'M-76 -10C-79 -32 -54 -37 -40 -40C-36 -28 -38 -18 -40 -10Z') + B(CREAM, 'M-26 -46L-6 -72L12 -72L-6 -40Z', 3) + L('M-20 -46l16 7M-13 -54l16 7M-7 -62l16 7', INK, 3.5) + L('M16 -58L20 -20M26 -58L30 -20', CREAM, 3, 'stroke-dasharray="1 6"')
def shoes():
    """Shoes in their pigeonholes; 190 high."""
    b = R(-900, 0, 2700, 192, '#5a3418') + ''.join(R(x + 7, 12, 176, 168, '#2c180c') + put(shoe(*((RED, TEAL), (GOLD, WINE), (SEA, CREAM), (ORANGE, TEAL))[i % 4]), x + 88, 164, 1, 1) + put(shoe(*((RED, TEAL), (GOLD, WINE), (SEA, CREAM), (ORANGE, TEAL))[i % 4]), x + 102, 90, .001) for i, x in enumerate(range(-880, 1800, 190)))
    return b + R(-900, 0, 2700, 12, PINE) + R(-900, 178, 2700, 14, PINE)
