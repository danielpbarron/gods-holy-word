"""The drawings of the tract design "Flower garlands" (tools/tracts.py, and its QR code in tools/tract_codes.py): a meadow at noon, wreaths of wild flowers, painted
borders on white boards, and a yellow wooden house that burns at the end: worship that looks lovely and is not God's (Deuteronomy 12:31). Our own drawings and
our own patterns, with no real letters or signs of that worship, and nothing taken from any film."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, SKY, WHITE, YEL, BLUE, RED, PINK, GREEN, LEAF, BOARD = '#24384f', '#a9dcf5', '#fffdf5', '#ffcf2e', '#3f6fd0', '#d63a34', '#f29cb7', '#3f8f4a', '#6fb554', '#f3efe2'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, w=0: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
DEFS = G('gs', ((0, '#7cc6ee', 1), (1, '#e6f6fb', 1))) + G('gf', ((0, '#ffe14a', 1), (.5, '#ff9a1f', 1), (1, '#e23a1c', 1))) + G('gy', ((0, '#ffd84a', 1), (1, '#f5b61e', 1)))
def flower(k=0, c=None):
    """One wild flower's head, about 30 across, middle at 0,0."""
    pet = lambda n, a, b, col, o=0: ''.join(f'<ellipse cx="0" cy="{-b}" rx="{a}" ry="{b}" fill="{col}" transform="rotate({f(i*360/n+o)})"/>' for i in range(n))
    if k == 0: return pet(12, 3.200, 8.500, c or '#ffffff') + C(0, 0, 6, YEL)                       # daisy
    if k == 1: return pet(9, 4, 8.500, c or BLUE) + pet(9, 2, 5, '#1f46a0', 20) + C(0, 0, 3, '#1f2f70')      # cornflower
    if k == 2: return pet(5, 7.500, 8, c or RED) + C(0, 0, 5, '#3a1620')                               # poppy
    if k == 3: return pet(5, 6, 7.500, c or YEL) + C(0, 0, 4, '#e08a10')                               # buttercup
    if k == 4: return pet(10, 3.500, 8, c or PINK) + pet(8, 2.500, 5, '#d95f8b', 14) + C(0, 0, 3, '#fff0a0')   # clover
    return ''.join(C(math.cos(a) * r, math.sin(a) * r, 3.600, c or '#ffffff') for r, n in ((11, 9), (5, 5)) for a in (i * math.tau / n for i in range(n))) + C(0, 0, 3, '#e9f2c8')
leaf = lambda c=GREEN: P(c, 'M0 0C8 -10 8 -24 0 -34C-8 -24 -8 -10 0 0Z') + L('M0 -4V-26', '#2a6b36', 1.500)
def along(pts, seed=1, s=1):
    """Leaves and flowers thick along a line of points (x, y, angle)."""
    q = random.Random(seed); b = ''
    for x, y, a in pts:
        for d in (-1, 1): b += f'<g transform="translate({f(x)} {f(y)}) rotate({f(a+d*q.randint(38,80))}) scale({f(s*q.uniform(.8,1.15))})">{leaf(q.choice((GREEN, LEAF, "#2f7a45")))}</g>'
    last = -1
    for i, (x, y, a) in enumerate(pts):
        k = q.choice([z for z in range(6) if z != last]); last = k; b += f'<g transform="translate({f(x+q.uniform(-6,6)*s)} {f(y+q.uniform(-6,6)*s)}) scale({f(s*(1.25 if i%2==0 else .85))})">{flower(k)}</g>'
    return b
def wreath(r=200, seed=2, s=1):
    n = int(math.tau * r / (17 * s)); return along([(r * math.cos(a), r * math.sin(a), math.degrees(a)) for a in (i * math.tau / n for i in range(n))], seed, s)
def swag(x0, x1, y, d, seed=1, s=1):
    n = int(abs(x1 - x0) * 1.12 / (17 * s)); return along([(x0 + (x1 - x0) * t, y + d * 4 * t * (1 - t), 180 - math.degrees(math.atan2(d * 4 * (1 - 2 * t), x1 - x0))) for t in (i / n for i in range(n + 1))], seed, s)
def stem(k, h, c=GREEN, b=0): return L(f'M0 0Q{b} {-h*.5:.0f} {b*.6:.0f} {-h}', c, 3.500) + ''.join(f'<g transform="translate({f(b*.5)} {f(-h*t)}) rotate({a}) scale(.7)">{leaf(c)}</g>' for t, a in ((.3, -48), (.48, 48))) + f'<g transform="translate({b*.6:.0f} {-h}) scale(1.35)">{flower(k)}</g>'
def grass(x0, x1, y, h, seed, c): q = random.Random(seed); return P(c, f'M{x0} {y+90}V{y}' + ''.join(f'L{x+q.randint(3,9)} {y-q.randint(h//2,h)}L{x+13} {y-q.randint(0,6)}' for x in range(x0, x1, 13)) + f'V{y+90}Z')
def meadow(x0, x1, y, seed, n, lo=50, hi=130):
    q = random.Random(seed); return grass(x0, x1, y - 6, 60, seed, '#5da649') + ''.join(put(stem(q.randint(0, 5), q.randint(lo, hi), q.choice((GREEN, '#2f7a45')), q.randint(-22, 22)), x0 + (i + q.random() * .7) * (x1 - x0) / n, y + q.randint(0, 16)) for i in range(n)) + grass(x0, x1, y + 18, 34, seed + 1, GREEN)
def fire(w, h, seed=1):
    """Flames standing on 0,0, w wide."""
    q = random.Random(seed); b = ''
    for k, c, z in ((1, '#e23a1c', 0), (.76, '#ff9a1f', 1), (.46, '#ffe14a', 2)):
        n = 9; x = -w / 2 * (1 - z * .06); st = -2 * x / n; d = f'M{f(x)} 0'
        for i in range(n): t = 1 - abs((i + .5) / n - .5) * 1.1; g = h * k * t * q.uniform(.75, 1.08); d += f'C{f(x-st*.2)} {f(-g*.5)} {f(x+st*.7)} {f(-g*.6)} {f(x+st*.45)} {f(-g)}C{f(x+st*1.1)} {f(-g*.7)} {f(x+st*1.15)} {f(-g*.45)} {f(x+st)} {f(-h*k*.24)}'; x += st
        b += P(c, d + 'V0Z')
    return b
def house(burn=0):
    """The yellow wooden house, all roof like a tent; stands on 0,0, 270 wide, 260 tall."""
    b = B('url(#gy)', 'M-138 0L0 -262L138 0Z', 6) + ''.join(L(f'M{x} -3V{f(-262*(1-abs(x)/138)+8)}', '#d99a12', 3) for x in range(-120, 130, 15)) + L('M-146 6L0 -272L146 6', INK, 13) + L('M-146 6L0 -272L146 6', WHITE, 5)
    b += B('#4a2c1a' if not burn else '#fff0a0', 'M-30 0V-74L0 -104L30 -74V0Z', 5) + ('' if burn else L('M0 0V-96M-30 -40H30', INK, 3)) + ''.join(P(c, f'M{x} -124l9 -13l9 13l-9 13Z') for x, c in ((-33, RED), (-9, BLUE), (15, RED))) + C(0, -176, 15, WHITE, 5) + put(flower(3), 0, -176, .8)
    return b + (put(fire(330, 215, 4), 0, 6) if burn else '')
def boards(h, x0=-900, x1=1800): return R(x0, 0, x1 - x0, h + 2, BOARD) + ''.join(R(x0, y, x1 - x0, 2.500, '#d5cfbc') for y in range(34, h, 34))
def vine(d=1):
    """A painted scroll of leaves, our own pattern; from 0,0 to the right, about 210 long."""
    b = L('M0 0C30 -50 80 -50 104 -14C120 14 92 40 74 22C62 8 78 -8 90 2M104 -14C130 -56 176 -50 206 0', BLUE, 7)
    b += ''.join(f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{P(c, "M0 0C16 -10 18 -34 0 -52C-18 -34 -16 -10 0 0Z")}{L("M0 -10V-36", WHITE, 3)}</g>' for x, y, a, s, c in ((28, -34, -40, .9, RED), (56, -40, 10, 1, BLUE), (84, -34, 60, .8, RED), (132, -40, -30, .9, BLUE), (160, -42, 20, 1, RED), (188, -26, 70, .8, BLUE), (40, -30, 160, .8, GREEN), (150, -34, 190, .8, GREEN)))
    return b
def tulip(): return L('M0 60V0M0 40C-20 34 -28 20 -28 4M0 40C20 34 28 20 28 4', GREEN, 6) + P(RED, 'M0 6C-30 0 -32 -34 -24 -58L-10 -40L0 -66L10 -40L24 -58C32 -34 30 0 0 6Z') + P(YEL, 'M0 -4C-12 -8 -12 -26 0 -40C12 -26 12 -8 0 -4Z') + ''.join(C(x, 0, 6, BLUE) for x in (-28, 28))
def painted():
    """The painted wall; 340 high."""
    b = boards(340) + ''.join(R(-900, y, 2700, 14, BLUE) + R(-900, y + 18, 2700, 5, YEL) for y in (0, 312))
    for x in range(-900, 1800, 450): b += put(C(0, 0, 88, YEL) + C(0, 0, 76, WHITE) + ''.join(f'<g transform="rotate({a}) translate(0 -8) scale(.86)">{P(RED if a%90 else BLUE, "M0 0C16 -10 18 -34 0 -66C-18 -34 -16 -10 0 0Z")}{L("M0 -14V-44", WHITE, 3)}</g>' for a in range(0, 360, 45)) + C(0, 0, 15, YEL), x + 225 - 225, 170, 1.15) + put(vine(), x + 118, 150, 1) + f'<g transform="translate({x+118} 190) scale(1 -1)">{vine()}</g>'
    return b
def table():
    """A long table laid under the garlands, with nobody at it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#gs)') + P('#8cc46a', 'M-900 214Q-300 180 300 210T1800 196V342H-900Z') + meadow(-900, 1800, 262, 5, 60, 30, 70)
    b += ''.join(L(f'M{x} 14V330', INK, 15) + L(f'M{x} 14V330', WHITE, 8) for x in range(-950, 1800, 400)) + ''.join(swag(x, x + 400, 24, 92, 3 + x, 1.1) for x in range(-950, 1800, 400))
    b += B(WHITE, 'M-920 212H1820V272' + 'q-15 14 -30 0' * 91 + 'Z') + L('M-900 262H1800', BLUE, 4, 'stroke-dasharray="10 12"')
    for i, x in enumerate(range(-860, 1800, 130)): b += (B(BLUE, f'M{x-13} 210V188C{x-22} 176 {x-10} 166 {x-10} 158H{x+10}C{x+10} 166 {x+22} 176 {x+13} 188V210Z') + ''.join(put(stem(k, 40, GREEN, d), x, 160, .8) for k, d in ((0, -34), (2, 0), (1, 34)))) if i % 2 else (f'<ellipse cx="{x}" cy="212" rx="36" ry="8" fill="#fff" stroke="{INK}" stroke-width="4"/>' + B('#d9923e', f'M{x-24} 208C{x-24} 184 {x+24} 184 {x+24} 208Z') + L(f'M{x-10} 194l6 8M{x+2} 191l6 9', INK, 3))
    return b
def fieldhouse():
    b = R(-900, 0, 2700, 342, 'url(#gs)') + C(200, 62, 34, '#fff6b0') + P('#b5dc92', 'M-900 220Q-500 150 -100 206T600 196T1300 190T1800 206V342H-900Z') + ''.join(put(house(), x, 292, 1.02) for x in (450, -520, 1400)) + ''.join(L(f'M{x} 300V210', '#fff', 13) + P(LEAF, f'M{x} 236C{x-60} 236 {x-54} 190 {x-34} 180C{x-40} 140 {x+40} 140 {x+34} 180C{x+54} 190 {x+60} 236 {x} 236Z') for x in (120, 760, -180, 1080, -800))
    return b + meadow(-900, 1800, 306, 8, 74, 26, 78)
def burning():
    b = R(-900, 0, 2700, 342, '#ff9d4a') + R(-900, 0, 2700, 110, '#f27a3c')+ P('#f27a3c','M-900 108'+'q75 40 150 0t150 0'*9+'Z') + ''.join(P('#5a2f3a', f'M{x} 60C{x-50} 40 {x-20} -30 {x+20} -20C{x+40} -60 {x+120} -40 {x+110} 0C{x+160} 10 {x+130} 66 {x+80} 54C{x+60} 90 {x+10} 84 {x} 60Z').replace('/>', ' opacity=".6"/>') for x in (400, 460, -560, 1360)) + P('#9a4a1c', 'M-900 230Q-300 200 300 226T1800 216V342H-900Z')
    b += ''.join(put(house(1), x, 322, .98) for x in (450, -520, 1400)) + ''.join(put(fire(130, 60 + (i * 37) % 50, i), x, 330) for i, x in enumerate(range(-880, 1800, 104))) + R(-900, 322, 2700, 22, '#5a2a12')
    q = random.Random(3); return b + ''.join(C(q.randint(-890, 1790), q.randint(10, 250), q.choice((2, 3, 4)), q.choice(('#ffe14a', '#ff7a1f'))) for _ in range(90))
def rope(): return boards(182) + ''.join(swag(x, x + 300, 30, 74, x, 1.2) for x in range(-1050, 1800, 300)) + ''.join(put(flower(2), x, 30, 2.200) for x in range(-750, 1800, 300))
def border(): return boards(182) + R(-900, 0, 2700, 12, RED) + R(-900, 170, 2700, 12, RED) + ''.join(put(tulip(), x, 106, 1) + (put(C(0, 0, 22, YEL) + put(flower(1), 0, 0, 1.6), x + 75, 92, 1)) for x in range(-900, 1800, 150))
