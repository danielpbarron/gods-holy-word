"""The drawings of the tract design "Stripes" (tools/tracts.py, and its QR code in tools/tract_codes.py): crooked black and white stripes, a leaning house
on a hill, striped serpents in the sand, a waiting room with a ticket machine, and graves under a green light. Our own drawings, with nothing taken from
any film. No ghosts: it is appointed for men to die once, but after this the judgment (Hebrews 9:27)."""
import math, random
from tract_creatures import P, f, limb, put
INK, PAPER, GREEN, SLIME, MOSS, PLUM, VIOLET, LILAC, SAND, DUNE, RED, BONE = '#0b080f', '#f3f0e2', '#9be22d', '#5fb81e', '#2c5a1c', '#2a1240', '#5b2a86', '#a57bd0', '#e0b46a', '#b87f3c', '#c8342c', '#d9d3bd'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3.5, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda i, st: f'<linearGradient id="{i}" x2="0" y2="1">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in st) + '</linearGradient>'
DEFS = (G('sk', ((0, '#1a0b2a', 1), (.5, '#4a2170', 1), (1, '#8fd32a', 1))) + G('sa', ((0, '#e8c27c', 1), (1, '#a86c30', 1))) + G('du', ((0, '#3a1a5a', 1), (.7, '#b0487a', 1), (1, '#f0a04a', 1)))
        + '<radialGradient id="gg"><stop stop-color="#e6ff8a" stop-opacity=".95"/><stop offset=".3" stop-color="#9be22d" stop-opacity=".45"/><stop offset="1" stop-color="#9be22d" stop-opacity="0"/></radialGradient>')
def warp(seed, w, h, n, a=INK, b=PAPER, sway=16):
    """Hand-cut upright stripes that do not stand straight; from 0,0."""
    r = random.Random(seed); e = []; k = w / n
    for i in range(n + 1): e.append([(i * k + (r.uniform(-sway, sway) if 0 < i < n else 0), h * j / 4) for j in range(5)])
    side = lambda p: ''.join(f'Q{f((p[j-1][0]+p[j][0])/2+(6 if j%2 else -6))} {f((p[j-1][1]+p[j][1])/2)} {f(p[j][0])} {f(p[j][1])}' for j in range(1, 5))
    d = ''.join(f'M{f(p[0][0])} 0{side(p)}L{f(q[4][0])} {h}{side(q[::-1])}Z' for p, q in zip(e[::2], e[1::2])); return f'<path fill="{b}" d="M0 0H{w}V{h}H0Z"/>' + P(a, d)
def swirl(r, turns=3, c=INK, w=10, k=1):
    return L('M0 0' + ''.join(f'L{f(r*t/(turns*24)*math.cos(k*t/24*2*math.pi))} {f(r*t/(turns*24)*math.sin(k*t/24*2*math.pi))}' for t in range(1, turns * 24 + 1)), c, w)
def tube(pts, w0, w1, a=INK, b=PAPER, band=26, edge=INK, belly=None):
    """A long body along points, striped across, as a serpent's; pts from tail to head."""
    q = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for t in [j / 16 for j in range(16)]: q.append(tuple(.5 * (2 * p1[z] + (p2[z] - p0[z]) * t + (2 * p0[z] - 5 * p1[z] + 4 * p2[z] - p3[z]) * t * t + (3 * p1[z] - p0[z] - 3 * p2[z] + p3[z]) * t ** 3) for z in (0, 1)))
    q.append(pts[-1]); s = [0]
    for u, v in zip(q, q[1:]): s.append(s[-1] + math.dist(u, v))
    n = []
    for i in range(len(q)): u, v = q[max(0, i - 1)], q[min(len(q) - 1, i + 1)]; m = math.dist(u, v) or 1; w = w0 + (w1 - w0) * (s[i] / s[-1]) ** .7; n.append((q[i][0], q[i][1], -(v[1] - u[1]) / m * w, (v[0] - u[0]) / m * w))
    out = 'M' + 'L'.join(f'{f(x+dx)} {f(y+dy)}' for x, y, dx, dy in n) + 'L' + 'L'.join(f'{f(x-dx)} {f(y-dy)}' for x, y, dx, dy in n[::-1]) + 'Z'; d = ''; i = 0
    while i < len(n) - 1:
        j = i
        while j < len(n) - 1 and s[j] - s[i] < band: j += 1
        if int(s[i] / band) % 2 == 0: d += 'M' + 'L'.join(f'{f(x+dx)} {f(y+dy)}' for x, y, dx, dy in n[i:j+1]) + 'L' + 'L'.join(f'{f(x-dx)} {f(y-dy)}' for x, y, dx, dy in n[i:j+1][::-1]) + 'Z'
        i = max(j, i + 1)
    return B(b, out, 5, edge) + P(a, d) + L('M' + 'L'.join(f'{f(x-dx*.45)} {f(y-dy*.45)}' for x, y, dx, dy in n), '#ffffff', w1 * .12, 'opacity=".45"') + L(out, edge, 3)
def maw(s=1.):
    """A serpent's head from the side, mouth open to the left, at the end of a body coming from the right."""
    t = lambda x, y, k: f'M{x} {y}l5 {16*k}l6 {-15*k}Z'
    return f'<g transform="scale({s})">' + B(RED, 'M30 -20C0 -22 -40 -18 -66 -6L-66 30C-40 34 0 32 30 26Z') + B(PAPER, 'M52 -40C20 -62 -40 -66 -92 -40C-104 -34 -102 -20 -90 -18C-60 -24 -20 -24 24 -8Z') + B(PAPER, 'M52 40C20 56 -30 62 -76 46C-86 42 -86 32 -76 30C-46 34 -10 30 24 10Z') + P(INK, 'M-60 -52C-50 -56 -40 -58 -30 -58L-36 -26C-44 -26 -52 -24 -58 -23ZM-6 -57C6 -55 16 -52 26 -48L4 -16C-4 -20 -12 -22 -20 -24ZM-50 52C-42 54 -34 55 -24 55L-32 33H-46ZM2 52C12 49 20 46 28 42L8 20C2 24 -6 28 -14 30Z') + P('#ffffff', ''.join(t(x, y, 1) for x, y in ((-84, -20), (-66, -22), (-46, -24), (-26, -22))) + ''.join(t(x, y, -1) for x, y in ((-72, 32), (-54, 33), (-34, 32), (-14, 28)))) + L('M20 4C-10 0 -40 6 -60 0M-60 0L-78 -6M-60 0L-76 8', INK, 5) + B(GREEN, 'M-6 -58C-4 -78 22 -80 26 -62C24 -48 0 -44 -6 -58Z') + L('M10 -72V-50', INK, 5) + C(-88, -34, 3, INK) + '</g>'
def house(lit=GREEN):
    """A tall old house that leans; its door at 0,0; about 300 wide and 400 high."""
    W, D = '#3a2a4a', '#1b1024'; win = lambda x, y, w, h, c=lit: B(c, f'M{x} {y}l{w} {-w*.12:.0f}l{w*.06:.0f} {-h}l{-w} {w*.14:.0f}Z', 4, INK) + L(f'M{x+w*.5:.0f} {y-w*.06:.0f}l{w*.03:.0f} {-h}M{x+w*.03:.0f} {y-h*.5:.0f}l{w} {-w*.12:.0f}', INK, 3)
    b = B(W, 'M-130 0L-118 -150L108 -170L122 0Z') + L(''.join(f'M{-129+i*1.1:.0f} {-14*i-10}L{120-i*1.1:.0f} {-15.500*i-10}' for i in range(10)), '#2a1c38', 2.5) + B(D, 'M-150 -140L-104 -214L96 -236L136 -166Z') + B(W, 'M-58 -190L-46 -316L52 -326L48 -200Z') + L(''.join(f'M{-57+i*1.2:.0f} {-196-14*i}L{49} {-206-14*i}' for i in range(8)), '#2a1c38', 2.5)
    b += B(D, 'M-74 -308L14 -424L70 -326Z') + L('M14 -424L22 -452', INK, 5) + C(23, -458, 6, INK) + B(D, 'M72 -230L68 -292L96 -296L98 -234Z') + win(-20, -240, 38, 48) + win(-104, -52, 38, 58) + win(62, -58, 40, 60, '#d6b24a') + win(-96, -156 + 24, 0, 0) + C(4, -346, 14, lit, f'stroke="{INK}" stroke-width="4"')
    b += B(D, 'M-54 -98L6 -128L58 -102Z') + L('M-44 -96L-40 0M50 -100L48 0', PAPER, 7) + L(''.join(f'M{-44+i*.4:.0f} {-86+i*14}l8 3' for i in range(6)) + ''.join(f'M{45} {-90+i*14}l8 3' for i in range(6)), INK, 4) + B(RED, 'M-20 0L-18 -78Q4 -98 26 -80L28 0Z') + C(18, -38, 4, '#e8c04a') + B(D, 'M-64 0H70L82 16H-76Z')
    return b
def tree(h=230, seed=1, c=INK):
    """A bare tree with curling boughs; foot at y 0."""
    r = random.Random(seed); b = limb([(0, 4, 15), (-8, -h * .3, 11), (6, -h * .6, 8), (-4, -h * .86, 4), (4, -h, 1)])
    for i in range(7):
        k = (-1) ** i; y = -h * (.34 + i * .09); u = h * r.uniform(.28, .44) * (1 - i * .06); b += limb([(0, y, 6), (k * u * .5, y - u * .3, 4.5), (k * u, y - u * .34, 3), (k * u * 1.14, y - u * .62, 2.2), (k * u * .9, y - u * .74, 1.6), (k * u * .84, y - u * .52, 1)])
    return P(c, b)
def hill():
    """The house on its hill, with graves; 340 high."""
    b = '<path fill="url(#sk)" d="M-900 0H1800V342H-900Z"/>' + C(640, 76, 120, 'url(#gg)') + C(640, 76, 38, '#e9f7b0') + P('#24103a', 'M-900 342V250Q-700 170 -480 236T-60 230T260 250T700 236T1200 226T1800 240V342Z') + P(MOSS, 'M-900 342V300Q-300 280 120 292C250 288 270 210 360 196C430 186 520 196 560 220C620 262 700 292 860 296T1800 296V342Z') + L('M380 340C480 322 330 288 420 268S430 226 452 204', BONE, 9)
    b += put(house(), 462, 204, .46) + put(tree(210, 4), 292, 306, 1) + put(tree(190, 7), 640, 304, 1, -1) + ''.join(put(tree(200 + i * 13 % 50, i), x, 312, 1.1, (-1) ** i) for i, x in enumerate((-820, -560, -250, -20, 900, 1160, 1420, 1690)))
    st = lambda i: B(('#8d8a9a', '#76738a', '#9a98a6')[i % 3], ('M-18 0V-34Q0 -58 18 -34V0Z', 'M-20 0L-14 -46L20 -42L18 0Z', 'M-15 0V-40H15V0Z')[i % 3], 3.5) + L('M-8 -28H9M-8 -20H7', INK, 2.5)
    return b + ''.join(f'<g transform="translate({x} 330) rotate({(i*37)%22-11})">{st(i)}</g>' for i, x in enumerate((236, 344, 556, 604, 700, 160, 60, -120, -330, -460, -680, 800, 1010, 1080, 1290, 1540, 1620)))
def desert():
    """Striped serpents rising out of yellow sand; 340 high."""
    b = '<path fill="url(#du)" d="M-900 0H1800V342H-900Z"/>' + C(300, 80, 34, '#f7e39a') + ''.join(put(swirl(r, 3, '#d98ab0', 5, k), x, y).replace('stroke-linecap', 'opacity=".55" stroke-linecap') for x, y, r, k in ((560, 70, 34, 1), (-300, 90, 40, -1), (1050, 80, 38, 1))) + P(DUNE, 'M-900 342V240Q-600 180 -380 226T40 214T420 236T820 208T1240 232T1800 214V342Z')
    s = put(tube([(320, 240), (250, 150), (170, 90), (90, 110), (40, 190), (-20, 250)], 26, 30, INK, PAPER, 24), 0, 0); w = lambda x, y, k, m: put(tube([(150, 250), (150, 130), (110, 30), (30, -10), (-50, 20)], 34, 34, INK, PAPER, 25) + put(maw(1), -96, 34), x, y, k, m)
    b += put(tube([(-150, 130), (-120, 20), (-50, -40), (30, -10), (70, 80), (80, 140)], 22, 24, INK, PAPER, 20), 620, 196, .8) + w(452, 116, .84, 1) + w(-330, 116, .84, -1) + w(1200, 126, .84, 1) + put(tube([(-150, 130), (-120, 20), (-50, -40), (30, -10), (70, 80), (80, 140)], 22, 24, INK, PAPER, 20), 60, 190, .8, -1) + put(tube([(-150, 130), (-120, 20), (-50, -40), (30, -10), (70, 80), (80, 140)], 22, 24, INK, PAPER, 20), 900, 200, .8)
    return b + '<path fill="url(#sa)" d="M-900 342V286Q-640 252 -420 280T0 270T300 282T640 268T960 284T1340 268T1800 280V342Z"/>' + L(''.join(f'M{x} {304+(x*7)%28}q22 -9 44 0t44 0' for x in range(-880, 1760, 118)), DUNE, 3)
def waiting():
    """A waiting room: chairs along a wall, a clock, a ticket machine, a window with its blind down; 340 high."""
    b = f'<path fill="#b7cc5a" d="M-900 0H1800V200H-900Z"/>' + P('#9db244', ''.join(f'M{x} 0h30v200h-30Z' for x in range(-900, 1800, 60))) + f'<path fill="{VIOLET}" d="M-900 196H1800V268H-900Z"/><path fill="{INK}" d="M-900 192H1800V200H-900Z"/>' + '<path fill="#1b1024" d="M-900 268H1800V342H-900Z"/>' + P(PAPER, ''.join(f'M{450+(i*2+j%2)*46*(1+j*.35)-46:.0f} {268+j*25}H{450+(i*2+j%2+1)*46*(1+j*.35)-46:.0f}L{450+(i*2+j%2+1)*46*(1.35+j*.35)-46:.0f} {293+j*25}H{450+(i*2+j%2)*46*(1.35+j*.35)-46:.0f}Z' for j in range(3) for i in range(-16, 17)))
    b += ''.join(C(x, 46, 26, PAPER, f'stroke="{INK}" stroke-width="5"') + L(f'M{x} 46V28M{x} 46L{x+12} 54', INK, 4) for x in (450, -420, 1330)) + ''.join(B(PAPER, f'M{x} 26L{x+118} 20L{x+124} 140L{x+4} 144Z', 5) + L(''.join(f'M{x+4} {38+i*12}l116 -5' for i in range(9)), INK, 3) + B('#1b1024', f'M{x-12} 146L{x+136} 140V152L{x-12} 158Z', 4) for x in (556, -240, 1010))
    ch = lambda c: B(c, 'M-32 -46L-36 -112L30 -116L34 -48Z') + B(c, 'M-38 -46H40L44 -32H-42Z') + L('M-34 -32L-42 0M36 -32L44 0M-18 -32L-22 -4M20 -32L24 -4', INK, 6)
    b += ''.join(put(ch((RED, SLIME, '#e0b43a', LILAC)[i % 4]), x, 314, 1) for i, x in enumerate((-830, -730, -630, -530, -350, -80, 20, 120, 290, 520, 620, 720, 820, 940, 1180, 1290, 1420, 1520, 1620, 1720)))
    m = L('M0 0V-92', INK, 12) + L('M0 0V-92', '#8d8a9a', 6) + B('#8d8a9a', 'M-28 0Q0 -18 28 0Z') + B(RED, 'M-34 -92C-40 -140 -20 -156 0 -156S40 -140 34 -92Z') + C(0, -126, 15, PAPER, f'stroke="{INK}" stroke-width="4"') + B(PAPER, 'M-14 -94L-12 -58Q-2 -50 8 -60L16 -56V-94Z', 3) + L('M-6 -82H8M-6 -74H8', INK, 3)
    return b + ''.join(put(m, x, 326, 1.12) for x in (406, -480, 1100))
def tickets(n=20):
    """Paper tickets off a roll, a number on each."""
    b = ''
    for i in range(n):
        x = -880 + i * 136; a = (i * 53) % 24 - 12; b += f'<g transform="translate({x} {92+(i*29)%22}) rotate({a})">' + B((PAPER, '#f0b8c0', '#cfe88a')[i % 3], 'M-46 -34H46V-10A10 10 0 0 0 46 10V34H-46V10A10 10 0 0 0 -46 -10Z', 3.5) + L('M-30 -22H30M-30 24H30', INK, 2.5, 'stroke-dasharray="3 7"') + seg(str(9999 - i * 137 % 700), 0, 0, 20) + '</g>'
    return b
def seg(s, x, y, h, c=INK):
    """Figures made of seven strokes."""
    q = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd'}; w = h * .5; p = {'a': (0, 0, w, 0), 'b': (w, 0, w, h / 2), 'c': (w, h / 2, w, h), 'd': (0, h, w, h), 'e': (0, h / 2, 0, h), 'f': (0, 0, 0, h / 2), 'g': (0, h / 2, w, h / 2)}; k = h * .82; x -= (len(s) * k - (k - w)) / 2
    return L(''.join(f'M{f(x+i*k+p[g][0])} {f(y-h/2+p[g][1])}L{f(x+i*k+p[g][2])} {f(y-h/2+p[g][3])}' for i, c_ in enumerate(s) for g in q[c_]), c, h * .17)
def graves():
    """A long burial ground under a green sky, its gate standing open; 340 high."""
    b = '<path fill="url(#sk)" d="M-900 0H1800V342H-900Z"/>' + C(450, 210, 260, 'url(#gg)') + P('#1a0b2a', 'M-900 342V236Q-500 200 -100 226T520 222T1100 216T1800 226V342Z') + ''.join(put(tree(180 + i * 17 % 60, i + 2, '#1a0b2a'), x, 240, .9, (-1) ** i) for i, x in enumerate((-780, -480, -200, 130, 760, 1030, 1350, 1640)))
    st = lambda i, c: B(c, ('M-22 0V-44Q0 -74 22 -44V0Z', 'M-24 0L-20 -58L22 -54L24 0Z', 'M-18 0V-70L0 -86L18 -70V0Z')[i % 3], 3.5) + L('M-10 -38H11M-10 -28H9M-10 -18H11', INK, 2.5)
    for y, k, st_, c in ((252, .5, 58, '#4a3a62'), (282, .76, 92, '#6a5a86'), (326, 1.2, 150, '#9a90b4')): b += ''.join(f'<g transform="translate({450+(j+.5)*st_:.0f} {y}) rotate({(j*41+y)%16-8}) scale({k})">{st(j+y, c)}</g>' for j in range(-int(1350 / st_), int(1350 / st_)) if abs((j + .5) * st_) > 70 * k)
    gate = lambda k: f'<g transform="translate({450-k*150} 330) scale({k} 1)">' + B('#5a4a72', 'M-22 0V-190H22V0ZM-28 -190H28V-204H-28Z', 4) + C(0, -218, 13, '#5a4a72', f'stroke="{INK}" stroke-width="4"') + L('M22 -10L84 6M22 -170L84 -134M22 -90L84 -64' + ''.join(f'M{x} {f(-10+(x-22)*.26)}L{x} {f(-184+(x-22)*.6)}' for x in (34, 47, 60, 73, 84)), INK, 5) + '</g>'
    return b + P(SLIME, 'M430 222H470L560 342H340Z').replace('/>', ' opacity=".35"/>') + gate(1) + gate(-1)
