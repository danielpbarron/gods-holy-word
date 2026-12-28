"""The drawings of the tract design "Clock tower" (tools/tracts.py, and its QR code in tools/tract_codes.py): lightning striking a clock tower, two tracks
of fire down a road at night, a panel of time displays, clocks of all kinds, and things of the 1980s. Our own drawings, with nothing taken from any film.
The displays show no date and no hour, only dashes: no one knows the day (Mark 13:32)."""
import math, random
from tract_creatures import P, f, put
INK, NIGHT, BLUE, STEEL, MIST, SILVER, WHITE = '#070a18', '#101736', '#26357a', '#5b6fae', '#a9b8dc', '#dfe6f2', '#ffffff'
RED, GREEN, AMBER, FIRE, YOLK, STONE, SHADE, BRICK = '#ff3b30', '#3dff7a', '#ffb52e', '#ff6a1a', '#ffd95a', '#c9bfae', '#8b8296', '#8f3f34'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda i, st, x='x2="0" y2="1"': f'<linearGradient id="{i}" {x}>' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</linearGradient>'
R = lambda i, st: f'<radialGradient id="{i}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in st) + '</radialGradient>'
DEFS = (G('dm', ((0, '#ffffff'), (.2, '#b9c4d6'), (.45, '#eef2f8'), (.55, '#6e7a92'), (1, '#c4cede'))) + G('sb', ((0, '#4a5170'), (.5, '#2a3048'), (1, '#171b2e'))) + G('du', ((0, '#1a2350'), (.5, '#6a3f86'), (.8, '#f0764a'), (1, '#ffd27a')))
        + R('fl', ((0, '#ffffff', .95), (.2, '#bcd8ff', .5), (1, '#6a9cff', 0))) + R('fg', ((0, '#ffd95a', .8), (.4, '#ff6a1a', .35), (1, '#ff6a1a', 0))))
def bolt(seed, x0, y0, x1, y1, w=9, forks=4, jag=.16):
    """Lightning from one point to another, with forks."""
    r = random.Random(seed); d = math.hypot(x1 - x0, y1 - y0); q = [(x0, y0, x1, y1)]
    for s in (jag, jag * .7, jag * .5, jag * .34):
        n = []
        for a, b, c, e in q: k = r.uniform(-s, s) * math.hypot(c - a, e - b) * 1.5; m = ((a + c) / 2 + (e - b) / math.hypot(c - a, e - b) * k, (b + e) / 2 - (c - a) / math.hypot(c - a, e - b) * k); n += [(a, b, *m), (*m, c, e)]
        q = n
    p = 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b, _, _ in q) + f'L{f(x1)} {f(y1)}'; o = L(p, '#6a9cff', w * 4, 'opacity=".2"') + L(p, '#a9ccff', w * 2, 'opacity=".55"') + L(p, WHITE, w)
    for i in range(forks):
        a, b, _, _ = q[int(len(q) * (.12 + .7 * i / max(1, forks)))]; g = r.choice((-1, 1)); o = bolt(seed * 7 + i, a, b, a + g * d * r.uniform(.16, .34), b + d * r.uniform(.1, .28), w * .42, 0, jag * 1.2) + o
    return o
def face(r=40, h=11, m=57, c='#fff6dc', rim=STONE):
    """A clock's face with its hands."""
    q = lambda a, k: f'{f(k*r*math.sin(a))} {f(-k*r*math.cos(a))}'; ha, ma = math.radians((h + m / 60) * 30), math.radians(m * 6)
    return C(0, 0, r * 1.14, rim, f'stroke="{INK}" stroke-width="{f(r*.06)}"') + C(0, 0, r, c, f'stroke="{INK}" stroke-width="{f(r*.05)}"') + L(''.join(f'M{q(math.radians(i*30),.8)}L{q(math.radians(i*30),.92)}' for i in range(12)), INK, r * .07) + L(f'M0 0L{q(ha,.5)}', INK, r * .11) + L(f'M0 0L{q(ma,.76)}', INK, r * .075) + C(0, 0, r * .09, INK)
def tower(lit=True):
    """A courthouse with a clock tower; foot at y 0, about 460 high and 480 wide."""
    b = B(SHADE, 'M-240 0V-150H240V0Z') + B(STONE, 'M-252 -150H252V-166H-252Z') + ''.join(B(YOLK if lit and i % 3 == 0 else '#3a3f63', f'M{x} -122h26v46h-26ZM{x} -56h26v40h-26Z', 2.5) for i, x in enumerate((-222, -184, -146, 120, 158, 196)))
    b += B(STONE, 'M-104 0V-168H104V0Z') + B('#dcd3c2', 'M-120 -168L0 -222L120 -168Z') + B(SHADE, 'M-76 -174L0 -208L76 -174Z', 2) + ''.join(B('#efe7d8', f'M{x} -8V-160h18V-8Z', 2.5) + B('#dcd3c2', f'M{x-4} -164h26v8h-26ZM{x-4} -12h26v8h-26Z', 2) for x in (-94, -56, 38, 76))
    b += B('#3a2a34', 'M-24 0V-96A24 24 0 0 1 24 -96V0Z') + L('M0 0V-118', INK, 2.5) + ''.join(B(c, f'M{-130-i*9} 0h{260+i*18}v{-9+i*0}h{-260-i*18}Z', 2) for i, c in ((0, '#dcd3c2'),))
    b += B(SHADE, 'M-66 -200V-372H66V-200Z') + B(STONE, 'M-52 -204V-372H52V-204Z', 2.5) + B('#dcd3c2', 'M-78 -372H78V-388H-78ZM-72 -236H72V-246H-72Z') + put(face(39), 0, -310)
    b += B('#4a5a8a', 'M-70 -388L-20 -440H20L70 -388Z') + B(STONE, 'M-18 -440V-462H18V-440Z', 2.5) + B('#4a5a8a', 'M-24 -462L0 -492L24 -462Z', 2.5)
    return b + L('M0 -492V-526', MIST, 4) + C(0, -528, 4, WHITE)
def tongues(seed, x0, y0, x1, y1, w0, w1, n=34, h=1.):
    """Fire along the ground from a near point to a far one."""
    r = random.Random(seed); o = {FIRE: '', AMBER: '', YOLK: ''}
    for i in range(n):
        t = (i / (n - 1)) ** .62; x, y, w = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w0 + (w1 - w0) * t
        for c, k, z in ((FIRE, 1, 1.9), (AMBER, .7, 1.3), (YOLK, .42, .8)):
            a, u, v = x + r.uniform(-.2, .2) * w, w * k * .55, w * z * r.uniform(.7, 1.25) * h; o[c] += f'M{f(a-u)} {f(y)}Q{f(a-u*1.3)} {f(y-v*.5)} {f(a-u*.2)} {f(y-v)}Q{f(a)} {f(y-v*.62)} {f(a+u*.5)} {f(y-v*.7)}Q{f(a+u*1.3)} {f(y-v*.3)} {f(a+u)} {f(y)}Q{f(a)} {f(y+u*.7)} {f(a-u)} {f(y)}Z'
    return ''.join(P(c, d) for c, d in o.items())
def road(h=340, y=120, seed=3):
    """A road at night with two tracks of fire going off to a flash of light."""
    b = f'<path fill="url(#sb)" d="M-900 {y}H1800V{h+2}H-900Z"/>' + P('#0d1022', f'M440 {y}H460L980 {h+2}H-80Z') + L(f'M441 {y}L-80 {h+2}M459 {y}L980 {h+2}', MIST, 3) + P(YOLK, ''.join(f'M{f(450-w)} {f(a)}H{f(450+w)}L{f(450+w*1.35)} {f(c)}H{f(450-w*1.35)}Z' for a, c, w in ((y + 8, y + 16, 1), (y + 28, y + 44, 2), (y + 66, y + 94, 3.6), (y + 128, y + 172, 6))))
    b += P('#0a0e22', ''.join(f'M{x} {y+2}V{y-t}h{w}V{y+2}Z' for x, t, w in ((x, 12 + (x * 7) % 46, 24 + (x * 3) % 30) for x in range(-900, 1800, 37)) if abs(x - 440) > 40))
    b += ''.join(L(f'M{f(450+k*(26+t*t*620))} {f(y+4+t*t*190)}v{f(-20-t*t*330)}h{f(-k*(6+t*t*90))}', '#3a4674', 1.5 + t * 6) + C(450 + k * (20 + t * t * 530), y - 16 - t * t * 140, 3 + t * 12, '#fff2c0') + C(450 + k * (20 + t * t * 530), y - 16 - t * t * 140, 10 + t * 60, 'url(#fg)', 'opacity=".6"') for t in (.2, .34, .52, .74) for k in (-1, 1))
    return b + C(450, y, 190, 'url(#fl)') + tongues(seed, 250, h - 4, 445, y + 3, 46, 2.4) + tongues(seed + 1, 650, h - 4, 455, y + 3, 46, 2.4) + C(450, y - 2, 20, WHITE)
def readout(c, w=520, n=(2, 2, 4, 2, 2)):
    """One time display with nothing set on it: a dash for every figure."""
    u = w / (sum(n) + len(n) * .5 + .3); x = u * .4; b = f'<rect width="{w}" height="{f(u*1.75)}" rx="6" fill="#05070f" stroke="#2a3048" stroke-width="3"/>'; g = ''
    for i, k in enumerate(n):
        for j in range(k):
            p = lambda s: ''.join(f'M{f(x+u*a)} {f(u*1.75*e)}L{f(x+u*o)} {f(u*1.75*v)}' for a, e, o, v in s); b += L(p(((.16, .16, .68, .16), (.14, .22, .14, .44), (.7, .22, .7, .44), (.14, .56, .14, .78), (.7, .56, .7, .78), (.16, .84, .68, .84))), c, u * .13, 'opacity=".13"'); g += p(((.18, .5, .66, .5),)); x += u
        if i == 3: b += C(x + u * .16, u * .62, u * .08, c) + C(x + u * .16, u * 1.12, u * .08, c)
        x += u * .5
    return b + L(g, c, u * .34, 'opacity=".25"') + L(g, c, u * .15)
def panel():
    """A dashboard with three time displays, lamps, switches and a lever; 340 high."""
    screw = lambda x, y: C(x, y, 7, 'url(#dm)', f'stroke="{INK}" stroke-width="1.5"') + L(f'M{x-4} {y-2}L{x+4} {y+2}', INK, 2)
    b = '<path fill="url(#sb)" d="M-900 0H1800V342H-900Z"/>' + L('M-900 6H1800M-900 336H1800', MIST, 2, 'opacity=".5"')
    b += '<g transform="translate(450 171) scale(.82) translate(-450 -171)">' + f'<rect x="222" y="22" width="456" height="298" rx="12" fill="url(#dm)" stroke="{INK}" stroke-width="4"/>' + ''.join(screw(x, y) for x in (240, 660) for y in (40, 302)) + ''.join(f'<rect x="250" y="{y-9}" width="400" height="84" rx="7" fill="#1a1f33" stroke="{INK}" stroke-width="3"/>' + put(readout(c, 376), 262, y + 6) for y, c in ((44, RED), (134, GREEN), (224, AMBER))) + '</g>'
    side = ''
    for j, k in enumerate((RED, AMBER, GREEN, AMBER, RED, GREEN, GREEN, AMBER, RED, AMBER, GREEN, RED)): x, y = 40 + j % 4 * 38, 40 + j // 4 * 36; side += C(x, y, 20, k, 'opacity=".22"') + C(x, y, 9, k, f'stroke="{INK}" stroke-width="3"')
    side += ''.join(f'<rect x="{x}" y="156" width="26" height="46" rx="4" fill="#0b0e1c" stroke="{MIST}" stroke-width="2.5"/>' + B('url(#dm)', f'M{x+7} {164+k}h12v16h-12Z', 2) for x, k in ((28, 0), (68, 14), (108, 0), (148, 14)))
    side += ''.join(put(f'<g transform="scale(.9)">' + C(0, 0, 38, '#0b0e1c', f'stroke="{MIST}" stroke-width="4"') + L(''.join(f'M{f(30*math.cos(a))} {f(30*math.sin(a))}L{f(24*math.cos(a))} {f(24*math.sin(a))}' for a in [math.radians(150 + i * 30) for i in range(9)]), WHITE, 3) + L(f'M0 0L{f(24*math.cos(z))} {f(24*math.sin(z))}', RED, 4) + C(0, 0, 5, MIST) + '</g>', x, 268) for x, z in ((58, -2.2), (142, -.6)))
    return b + ''.join(put(side, x, 0) for x in (-840, -620, -400, -180, 0, 700, 920, 1140, 1360, 1580))
def clocks():
    """Clocks of many kinds, each about 200 high, foot at y 0."""
    w = '#8a4f2a'; d = '#5a2f18'; F = lambda r, h, m, y, x=0: put(face(r, h, m), x, y)
    mantel = B(w, 'M-70 0V-14H-60V-84C-58 -132 -30 -146 0 -146S58 -132 60 -84V-14H70V0Z') + F(40, 4, 20, -88) + L('M-50 -30H50M-50 -22H50', d, 3)
    alarm = L('M-34 -4L-24 -20M34 -4L24 -20', INK, 9) + C(-28, -118, 19, 'url(#dm)', f'stroke="{INK}" stroke-width="3"') + C(28, -118, 19, 'url(#dm)', f'stroke="{INK}" stroke-width="3"') + L('M0 -112V-138M-8 -138H8', INK, 5) + F(50, 7, 5, -62).replace(STONE, '#d0402e')
    tall = B(w, 'M-40 0V-16H-32V-150H-42V-206Q0 -244 42 -206V-150H32V-16H40V0Z') + F(29, 9, 40, -184) + B('#2a160c', 'M-20 -26V-140H20V-26Z', 2.5) + L('M0 -138V-62', YOLK, 3) + C(0, -54, 12, YOLK, f'stroke="{d}" stroke-width="2"')
    cuckoo = B(d, 'M-54 -80V-150L0 -196L54 -150V-80Z') + B(w, 'M-72 -142L0 -206L72 -142L60 -132L0 -186L-60 -132Z') + F(28, 2, 50, -112) + B('#2a160c', 'M-11 -150V-164Q0 -176 11 -164V-150Z', 2) + L('M-20 -80V-16M20 -80V-34', YOLK, 2.5) + ''.join(B(w, f'M{x-7} {y}h14l-3 26h-8Z', 2) for x, y in ((-20, -26), (20, -44)))
    glass = B(w, 'M-46 0H46V-12H-46ZM-46 -146H46V-134H-46Z') + L('M-36 -14V-134M36 -14V-134', d, 6) + B('#e8f1ff', 'M-28 -134H28C28 -96 6 -88 6 -74S28 -50 28 -12H-28C-28 -50 -6 -60 -6 -74S-28 -96 -28 -134Z', 3) + P('#e0a03a', 'M-17 -104H17C12 -92 4 -86 3 -76H-3C-4 -86 -12 -92 -17 -104ZM-25 -14C-22 -30 -10 -40 0 -44C10 -40 22 -30 25 -14Z') + L('M0 -76V-40', '#e0a03a', 2.5)
    pocket = L('M0 -122C-20 -168 30 -170 40 -206', YOLK, 4, 'stroke-dasharray="6 5"') + C(0, -122, 11, 'none', f'stroke="{YOLK}" stroke-width="5"') + F(48, 11, 58, -58).replace(STONE, YOLK)
    return mantel, alarm, tall, cuckoo, glass, pocket
def eighties():
    """A tape, a skateboard, headphones, a guitar, a can and a sneaker; foot at y 0."""
    tape = B('#2b3152', 'M-66 0V-84H66V0Z') + B(YOLK, 'M-56 -30V-76H56V-30Z', 2) + P(RED, 'M-56 -42H56V-36H-56ZM-56 -34H56V-30H-56Z') + B('#0b0e1c', 'M-34 -46V-66H34V-46Z', 2) + C(-20, -56, 8, WHITE) + C(20, -56, 8, WHITE) + C(-20, -56, 3, INK) + C(20, -56, 3, INK) + B('#5b6fae', 'M-42 0L-34 -18H34L42 0Z', 2)
    board = B('#e23d6b', 'M-104 -44C-92 -26 -80 -26 -66 -26H66C80 -26 92 -26 104 -44L110 -38C98 -16 84 -16 66 -16H-66C-84 -16 -98 -16 -110 -38Z') + ''.join(L(f'M{x} -16V-10', INK, 8) + C(x, -9, 10, YOLK, f'stroke="{INK}" stroke-width="3"') + C(x, -9, 3, INK) for x in (-58, 58))
    phones = L('M-46 -40C-52 -124 52 -124 46 -40', INK, 13) + L('M-46 -40C-52 -124 52 -124 46 -40', 'url(#dm)', 7) + L('M-46 -40C-52 -124 52 -124 46 -40', MIST, 5) + ''.join(B('#ff8a2e', f'M{x-15} -48Q{x} -60 {x+15} -48V-14Q{x} -2 {x-15} -14Z') for x in (-46, 46)) + L('M46 -6C50 14 10 -4 -14 2', INK, 3)
    guitar = '<g transform="rotate(-14)">' + B('#6d3a1c', 'M-6 -76L-5 -196H5L6 -76Z') + B('#6d3a1c', 'M-7 -196L-12 -232L8 -240L7 -196Z') + B(RED, 'M-4 -84C-26 -104 -44 -92 -34 -70C-30 -56 -44 -50 -46 -26C-46 4 44 4 46 -26C44 -48 30 -54 36 -74C44 -98 24 -104 6 -84Z') + B(WHITE, 'M-22 -58C-8 -70 18 -62 20 -44C20 -28 26 -16 10 -14C-4 -30 -18 -30 -22 -58Z', 2) + L('M-10 -40H12M-10 -26H14', INK, 5) + L('M-2.500 -16V-226M2.500 -16V-226', MIST, 1.2) + '</g>'
    can = B('url(#dm)', 'M-26 -4L-22 0H22L26 -4V-82L20 -90H-20L-26 -82Z') + P('#2f6bd6', 'M-25 -20V-70L25 -50V-6H-25Z') + P(WHITE, 'M-25 -62L25 -42V-34L-25 -54Z') + L('M8 -90L24 -126L36 -130', '#e23d6b', 5)
    shoe = B(WHITE, 'M-70 -10V-62Q-66 -72 -50 -68L-20 -72C-6 -52 20 -44 50 -38Q74 -34 74 -10Z') + P(RED, 'M-44 -12C-24 -20 -6 -34 4 -50L16 -44C8 -28 -4 -18 -18 -12Z') + L('M-16 -64l14 8M-6 -56l14 8M6 -48l14 8', INK, 3.5) + B('#2b3152', 'M-74 -12H78V-2Q76 2 70 2H-68Q-74 2 -74 -4Z') + B(MIST, 'M-72 -46Q-70 -70 -50 -68L-44 -46Z', 2)
    return tape, board, phones, guitar, can, shoe
def town():
    """The main street of a small town at evening: a diner, a theater, a filling station, a line of shops; 340 high."""
    b = '<path fill="url(#du)" d="M-900 0H1800V300H-900Z"/>' + C(450, 266, 210, 'url(#fg)') + C(450, 262, 54, '#fff0b8') + P('#54407e', 'M-900 300V214Q-700 150 -520 206T-160 196T170 212T450 232T760 206T1110 190T1460 208T1800 180V300Z')
    glow = lambda d, c, w=5: L(d, c, w * 3, 'opacity=".25"') + L(d, c, w) + L(d, WHITE, w * .3); win = lambda x, y, w, h: B(YOLK, f'M{x} {y}h{w}v{h}h{-w}Z', 2.5)
    diner = B('url(#dm)', 'M-120 0V-84Q-120 -104 -100 -104H100Q120 -104 120 -84V0Z') + P(RED, 'M-120 -30H120V-20H-120ZM-120 -92H120V-86H-120Z') + ''.join(win(x, -78, 34, 40) for x in (-108, -68, 34, 74)) + B(BRICK, 'M-20 0V-76H20V0Z', 2.5) + win(-12, -68, 24, 34) + glow('M-24 -146H16C16 -126 6 -114 -4 -114S-24 -126 -24 -146ZM16 -138q16 0 11 12t-17 7M-12 -156q-6 -6 0 -12M4 -156q-6 -6 0 -12', AMBER, 4)
    show = B(BRICK, 'M-84 0V-150H84V0Z') + ''.join(B('#3a2a44', f'M{x} -136h22v30h-22Z', 2) for x in (-68, -30, 8, 46)) + B(SILVER, 'M-96 -58L-84 -88H84L96 -58Z') + L('M-92 -54H92', YOLK, 6, 'stroke-dasharray="1 10"') + L('M-88 -90H88', YOLK, 6, 'stroke-dasharray="1 10"') + B('#2b3152', 'M-12 -90V-214L0 -230L12 -214V-90Z') + glow('M0 -210V-104', RED, 5) + ''.join(win(x, -46, 22, 46) for x in (-70, -34, 12, 48))
    gas = B(SILVER, 'M-130 -96H70V-80H-130Z') + L('M-112 -80V0', '#5b6fae', 8) + B(WHITE, 'M10 0V-80H70V0Z') + win(20, -64, 40, 30) + L('M-130 -88H70', RED, 5) + ''.join(B(RED, f'M{x} 0V-52h24V0Z', 2.5) + C(x + 12, -62, 11, WHITE, f'stroke="{INK}" stroke-width="2.500"') + B(WHITE, f'M{x+5} -44h14v12h-14Z', 1.5) for x in (-84, -36))
    shop = lambda c, k: B(c, f'M-62 0V{-k}H62V0Z') + B(STONE, f'M-68 {-k}H68V{-k-10}H-68Z', 2.5) + ''.join(win(x, -k + 18, 22, 32) for x in (-46, -11, 24)) + ''.join(P(RED if i % 2 else WHITE, f'M{-60+i*20} -56h20l3 20h-26Z') for i in range(6)) + win(-50, -32, 58, 32) + B('#3a2a34', 'M20 0V-32H46V0Z', 2)
    for g, x in ((shop('#4a6a9a', 120), -830), (gas, -640), (show, -440), (shop(BRICK, 140), -270), (diner, -70), (shop('#4a6a9a', 118), 132), (show, 300), (diner, 636), (shop(BRICK, 132), 840), (gas, 1040), (shop('#5a7a5a', 124), 1190), (show, 1360), (diner, 1590)): b += put(g, x, 292)
    return b + P('#1b1c30', 'M-900 290H1800V342H-900Z') + L('M-900 292H1800', MIST, 3) + L('M-900 318H1800', YOLK, 4, 'stroke-dasharray="34 26"')
