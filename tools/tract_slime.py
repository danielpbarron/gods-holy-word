"""The drawings of the tract design "Slime" (tools/tracts.py, and its QR code in tools/tract_codes.py): an old New York fire station at night, green slime
dripping, two beams crossing, a library's card drawers, a river of slime under the street, and a storm turning over a tall building. Our own drawings, with
nothing taken from any film. No ghosts, no logo, and no men with gadgets: it is Christ who casts out demons."""
import math, random
from tract_creatures import P, f, put, limb
from tract_stripes import G
from tract_lanes import R
INK, NIGHT, BLUE, BRICK, RED, GREEN, LIME, DEEP, GLOW, PAPER, STONE, ORANGE, SKY, PINK, WOOD, BRASS = '#0c0d16', '#161a34', '#2a3566', '#8c3a2c', '#c8281e', '#6fe02a', '#c8ff6a', '#2f8a12', '#ffdf7a', '#f3ead2', '#a9a08c', '#ff8a1e', '#5fd0ff', '#d85cc0', '#7a4a26', '#d0a24a'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = (G('ng', ((0, '#0c0d16', 1), (1, '#3a3f86', 1))) + G('st', ((0, '#1a0a2a', 1), (.6, '#6a2a8a', 1), (1, '#e0607a', 1))) + G('sl', ((0, '#6fe02a', 1), (1, '#2f8a12', 1))) + G('lt', ((0, '#ffdf7a', .5), (1, '#ffdf7a', 0))))
def slime(x0, x1, y, seed=1, lo=20, hi=110, w=30, top=-60):
    """A curtain of slime running down from y, with its shine and a few bubbles."""
    q = random.Random(seed); n = max(2, round((x1 - x0) / w)); u = (x1 - x0) / n; d = f'M{f(x0)} {top}V{y}'; sh = ''; bb = ''
    for i in range(n):
        x = x0 + i * u; h = q.randint(lo, hi) if i % 2 == 0 else -q.randint(0, 10); r = u / 2
        if i % 2 == 0: d += f'V{f(y+h)}A{f(r)} {f(r*1.2)} 0 0 0 {f(x+u)} {f(y+h)}'; sh += f'M{f(x+u*.3)} {f(y-6)}V{f(y+h-4)}'
        else: d += f'V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+u)} {f(y+r)}'
        if q.random() < .5: bb += C(x + u * q.random(), y - min(q.randint(4, 24), max(0, y - top - 9)), q.uniform(2.5, 6), LIME, 'opacity=".8"')
    d += f'V{top}Z'; return B(GREEN, d, 5) + L(sh, '#f2ffd8', u * .13, 'opacity=".8"') + bb
def pool(d, w=5): return B('url(#sl)', d, w)
def tower(w, h, seed, c='#232a54'):
    q = random.Random(seed); b = P(c, f'M0 0V{-h}H{w*.2:.0f}V{-h-14}H{w*.8:.0f}V{-h}H{w}V0Z') + (P(c, f'M{w*.3:.0f} {-h-14}v-26h{w*.4:.0f}v26Z') + L(f'M{w*.34:.0f} {-h-14}v14M{w*.66:.0f} {-h-14}v14', c, 3) if seed % 3 == 0 else '')
    return b + P(GLOW, ''.join(f'M{x} {-y}h7v10h-7Z' for x in range(9, w - 12, 15) for y in range(20, h - 4, 21) if q.random() < .42))
def city(y=300, x0=-900, x1=1800, lo=90, hi=230, seed=2, c='#232a54'):
    q = random.Random(seed); b = ''; x = x0
    while x < x1: w = q.randint(54, 104); b += f'<g transform="translate({x} {y})">{tower(w, q.randint(lo, hi), q.randint(1, 99), c)}</g>'; x += w + q.randint(0, 6)
    return b
def bricks(x, y, w, h, c=BRICK, m='#6b281e'):
    return R(x, y, w, h, c) + L(''.join(f'M{x} {y+j*11}H{x+w}' for j in range(1, int(h // 11) + 1)) + ''.join(f'M{x+i*24+(j%2)*12} {y+j*11}v11' for j in range(int(h // 11)) for i in range(int(w // 24) + 1) if i * 24 + (j % 2) * 12 < w), m, 1.6)
def station():
    """An old fire station, its great red doors shut; stands on 0,0, 270 wide, 330 high."""
    w = lambda x, y, k=GLOW: B(k, f'M{x-19} {y}V{y-46}A19 19 0 0 1 {x+19} {y-46}V{y}Z') + L(f'M{x} {y}V{y-64}M{x-19} {y-34}H{x+19}', INK, 3.5) + R(x - 24, y, 48, 7, STONE, f'stroke="{INK}" stroke-width="3"')
    b = bricks(-135, -300, 270, 300) + L('M-135 0V-300M135 0V-300', INK, 5) + B(STONE, 'M-146 -300H146V-318H-146ZM-138 -318H138L128 -334H-128Z') + ''.join(B(STONE, f'M{x} -300h12v14h-12Z', 3) for x in range(-134, 130, 24)) + B(STONE, 'M-140 -166H140V-180H-140Z')
    b += ''.join(w(x, -196) for x in (-88, 0, 88)) + B(STONE, 'M-98 0V-120Q0 -176 98 -120V0H82V-112Q0 -158 -82 -112V0Z') + B(RED, 'M-82 0V-112Q0 -158 82 -112V0Z') + L('M0 0V-134M-41 0V-128M41 0V-128', INK, 4) + L('M-82 -44H82', INK, 4) + ''.join(B(GLOW, f'M{x} -56v-34h26v34Z', 3.5) for x in (-74, -33, 7, 48)) + ''.join(L(f'M{x} -10v-24M{x+22} -10v-24', '#8a1510', 4) for x in (-72, -31, 9, 50)) + C(-8, -30, 3.5, BRASS) + C(8, -30, 3.5, BRASS)
    return b + ''.join(B(BRASS, f'M{x-12} -100L{x-8} -124H{x+8}L{x+12} -100Z', 3) + L(f'M{x} -124v-12', INK, 4) + C(x, -96, 8, '#fff6d0', f'stroke="{INK}" stroke-width="2.5"') for x in (-116, 116)) + B(BRASS, 'M-22 -148Q0 -160 22 -148L16 -134Q0 -142 -16 -134Z', 3)
def house(w=120, h=250, c='#6a4436', k=0):
    """A brown house in the row, with its fire escape; stands on 0,0."""
    b = bricks(0, -h, w, h, c, '#4a2c22') + L(f'M0 0V{-h}M{w} 0V{-h}', INK, 4) + B(STONE, f'M-6 {-h}H{w+6}V{-h-14}H-6Z', 3.5)
    b += ''.join(B(GLOW if (x + y * 3 + k) % 4 else '#1b2145', f'M{x} {-y}h24v34h-24Z', 3.5) + L(f'M{x+12} {-y}v34', INK, 2.5) for x in range(16, w - 30, 36) for y in range(110, h, 58)) + L(''.join(f'M10 {-y}H{w-10}M10 {-y-14}H{w-10}' + ''.join(f'M{x} {-y}v-14' for x in range(10, w - 8, 12)) for y in range(72, h - 30, 58)) + ''.join(f'M{20 if i%2 else w-20} {-y}L{w-20 if i%2 else 20} {-y-58}' for i, y in enumerate(range(72, h - 90, 58))), INK, 3)
    return b + B('#3a2018', f'M{w*.5-20:.0f} 0v-52h40v52Z', 3.5) + L(f'M{w*.5-30:.0f} 0h60M{w*.5-26:.0f} -8h52', STONE, 7)
def lamp(h=150): return L(f'M0 0V{-h}q0 -20 26 -20', INK, 8) + P(GLOW, f'M14 {-h-22}h26l7 14h-40Z') + P('url(#lt)', f'M10 {-h-8}h34L96 0H-42Z')
def street():
    """The fire station in its row of houses, slime coming down over it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ng)') + C(660, 60, 26, PAPER) + city(280, lo=140, hi=230) + ''.join(put(house(w, h, c, i), x, 318) for i, (x, w, h, c) in enumerate(((178, 132, 226, '#6a4436'), (590, 120, 250, '#7a4a3a'), (712, 130, 210, '#5a3a40'), (844, 116, 256, '#6a4436'), (962, 140, 222, '#7a4a3a'), (1104, 120, 248, '#5a3a40'), (1226, 140, 216, '#6a4436'), (1368, 130, 250, '#7a4a3a'), (1500, 140, 222, '#5a3a40'), (1642, 160, 246, '#6a4436'), (50, 126, 252, '#7a4a3a'), (-88, 136, 214, '#5a3a40'), (-226, 136, 250, '#6a4436'), (-366, 138, 220, '#7a4a3a'), (-500, 132, 250, '#5a3a40'), (-640, 138, 218, '#6a4436'), (-780, 138, 246, '#7a4a3a'), (-920, 138, 220, '#5a3a40'))))
    return b + put(station(), 450, 318, .92) + R(-900, 316, 2700, 26, '#23253a') + L('M-900 316H1800', INK, 4) + ''.join(put(lamp(), x, 330) for x in (262, 640, -140, -560, 1060, 1480)) + f'<g transform="translate(450 {318-.92*334:.0f}) scale(.92)">{slime(-150, 150, 4, 5, 20, 96, 25, -8)}</g>'
def drawers():
    """A library's card drawers, some thrown open, cards in the air; 340 high."""
    b = R(-900, 0, 2700, 342, '#4a2a14'); q = random.Random(6); ca = lambda x, y, a, s=1: f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + B(PAPER, 'M-24 -16H24V16H-24Z', 2.5) + L('M-18 -8H8M-18 0H16M-18 8H4', STONE, 2.2) + L('M-24 -12H24', RED, 1.6) + '</g>'
    for i, x in enumerate(range(-900, 1800, 90)):
        for j in range(6): y = 4 + j * 56; b += B(WOOD, f'M{x+4} {y}H{x+86}V{y+50}H{x+4}Z', 3.5) + B(PAPER, f'M{x+27} {y+9}h36v13h-36Z', 2.5) + C(x + 45, y + 36, 6, BRASS, f'stroke="{INK}" stroke-width="3"')
    for x, y in ((270, 116), (450, 228), (630, 60), (90, 172), (810, 228), (-90, 116), (-270, 228), (-540, 60), (990, 116), (1260, 172), (1530, 60), (-810, 172), (1710, 228)):
        b += P(INK, f'M{x+2} {y-2}H{x+88}V{y+54}H{x+2}Z') + B('#5a3418', f'M{x+4} {y}L{x-14} {y+30}V{y+84}H{x+104}V{y+30}L{x+86} {y}Z') + ''.join(B(PAPER, f'M{x-2+k*2} {y+26-k*7}h{94-k*4}v10h-{94-k*4}Z', 2) for k in (3, 2, 1, 0)) + B(WOOD, f'M{x-14} {y+30}H{x+104}V{y+84}H{x-14}Z') + B(PAPER, f'M{x+22} {y+40}h46v15h-46Z', 2.5) + C(x + 45, y + 69, 7, BRASS, f'stroke="{INK}" stroke-width="3"') + ''.join(ca(x + 45 + q.randint(-90, 90), y - q.randint(-10, 80), q.randint(-70, 70), q.uniform(.7, 1)) for _ in range(5))
    return b + slime(-920, 1820, 26, 11, 14, 120, 34, -20)
def under():
    """A river of slime in a brick tunnel; 340 high."""
    b = R(-900, 0, 2700, 342, '#1a1418')
    for x in range(-900, 1801, 450):
        b += ''.join(B(('#3a2a30', '#5a3a36', '#7a4a3c')[k % 3], f'M{x+225-r} 342V{y}A{r} {r*.86:.0f} 0 0 1 {x+225+r} {y}V342Z', 4) for k, (r, y) in enumerate(((222, 210), (186, 212), (150, 214)))) + ''.join(L(f'M{f(x+225+150*math.cos(a))} {f(214+129*math.sin(a))}L{f(x+225+222*math.cos(a))} {f(210+191*math.sin(a))}', INK, 2.5) for a in [math.pi + i * math.pi / 14 for i in range(15)]) + P(INK, f'M{x+75} 342V214A150 129 0 0 1 {x+375} 214V342Z') + C(x + 225, 214, 100, 'url(#gl)')
        b += L(f'M{x} 342V0', INK, 16) + L(f'M{x} 342V0', BRASS, 8) + ''.join(B(BRASS, f'M{x-11} {y}h22v14h-22Z', 3) for y in (60, 170))
    w = lambda y, a, s: 'M-900 342V' + str(y) + ''.join(f'q{s/4:.1f} {-a} {s/2:.1f} 0t{s/2:.1f} 0' for _ in range(int(2700 / s))) + 'V342Z'
    return b + slime(-920, 1820, 12, 21, 8, 74, 30, -20) + pool(w(244, 16, 90)) + L(''.join(f'M{x} {282+(x*7)%40}q18 -9 40 0' for x in range(-880, 1780, 74)), LIME, 5) + ''.join(C(x, 262 + (x * 5) % 64, 5 + (x * 3) % 8, LIME, f'stroke="{DEEP}" stroke-width="3"') for x in range(-870, 1790, 97))
def beams():
    """Two crackling beams, orange and blue, crossing; 190 high."""
    q = random.Random(3); b = R(-900, 0, 2700, 192, '#140a22')
    def z(x0, y0, x1, y1, n, a): return 'M' + 'L'.join(f'{f(x0+(x1-x0)*i/n+(q.uniform(-a,a) if 0<i<n else 0))} {f(y0+(y1-y0)*i/n+(q.uniform(-a,a) if 0<i<n else 0))}' for i in range(n + 1))
    for x in (-1350, -450, 450, 1350):
        b += C(x, 96, 150, 'url(#bl)')
        for y0, y1, c, e in ((10, 182, ORANGE, '#ffe6a8'), (182, 10, SKY, '#e6faff')):
            m = lambda n, a: z(x - 450, y0, x, 96, n, a) + z(x, 96, x + 450, y1, n, a)[0:]
            b += L(m(9, 9), c, 20, 'opacity=".35"') + L(m(11, 9), c, 9) + L(m(26, 15), c, 3) + L(m(9, 4), e, 4)
        b += ''.join(P('#ffffff', f'M{f(x+7*math.cos(a+1.57))} {f(96+7*math.sin(a+1.57))}L{f(x+r*math.cos(a))} {f(96+r*math.sin(a))}L{f(x-7*math.cos(a+1.57))} {f(96-7*math.sin(a+1.57))}Z') for a, r in [(i * math.pi / 8 + .2, 82 if i % 2 else 46) for i in range(16)]) + C(x, 96, 22, '#ffffff')
    return b
def taxi(c='#f6b81a'):
    w = lambda x: C(x, -16, 18, INK) + C(x, -16, 9, STONE)
    return B(c, 'M-112 -20V-46Q-108 -56 -66 -58L-44 -90H42L66 -58Q108 -56 112 -44V-20Z') + B('#cfe6f4', 'M-54 -58L-38 -82H-4V-58ZM6 -58V-82H38L54 -58Z', 3) + R(-16, -102, 32, 12, PAPER, f'stroke="{INK}" stroke-width="3"') + P(INK, ''.join(f'M{x} {-44+(i%2)*7}h10v7h-10Z' for i, x in enumerate(range(-100, 100, 10)))) + C(-106, -38, 6, '#fff6d0', f'stroke="{INK}" stroke-width="2.5"') + R(102, -42, 9, 12, RED) + L('M0 -58V-22', INK, 3) + w(-68) + w(66)
def cabs():
    """Taxis at night, steam coming up out of the street; 190 high."""
    b = R(-900, 0, 2700, 192, 'url(#ng)') + city(150, lo=50, hi=150, seed=9) + R(-900, 146, 2700, 48, '#23253a') + P(PAPER, ''.join(f'M{x} 166h60v6h-60Z' for x in range(-890, 1800, 130)))
    st = lambda x: ''.join(C(x + dx, y, r, '#dfe6f4', f'opacity="{o}"') for dx, y, r, o in ((0, 140, 15, .5), (10, 116, 21, .4), (-6, 88, 27, .3), (12, 54, 34, .2), (-4, 20, 42, .13))) + f'<ellipse cx="{x}" cy="160" rx="34" ry="8" fill="{INK}" stroke="{STONE}" stroke-width="3"/>'
    return b + ''.join(st(x) for x in (500, 60, -420, 960, 1420)) + ''.join(put(taxi(), x, 178, .96) for x in (346, 690, -140, -620, 1160, 1650))
def storm():
    """A storm turning over a tall building; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#st)'); q = random.Random(4); e = lambda r, k, c, o: f'<ellipse cx="450" cy="66" rx="{r}" ry="{f(r*k)}" fill="{c}" opacity="{o}"/>'
    b += ''.join(e(r, .24, c, 1) for r, c in ((1300, '#2a1440'), (1000, '#3c1c56'), (760, '#54286e'), (560, '#6e3688'), (400, '#8e4aa0'), (270, '#b86ab4'), (160, '#e69ac4'), (80, '#fff0e0'))) + L(''.join(f'M{f(450+r*math.cos(a))} {f(66+r*.24*math.sin(a))}A{r} {r*.24:.0f} 0 0 1 {f(450+r*math.cos(a+w))} {f(66+r*.24*math.sin(a+w))}' for r in (120, 215, 330, 470, 650, 870, 1140) for a, w in ((q.uniform(0, 2), .9), (q.uniform(2, 4), 1.1), (q.uniform(4, 6), .8))), '#f0c0e0', 5, 'opacity=".55"')
    z = lambda x0, y0, x1, y1: 'M' + 'L'.join(f'{f(x0+(x1-x0)*i/7+(q.uniform(-16,16) if 0<i<7 else 0))} {f(y0+(y1-y0)*i/7)}' for i in range(8)); bolt = lambda *p: (lambda d: L(d, PINK, 13, 'opacity=".5"') + L(d, '#ffffff', 5))(z(*p))
    b += city(342, lo=60, hi=150, seed=12, c='#2a1440')
    T = '#1c1030'; b += B(T, 'M330 342V214H350V172H372V136H396V104H420V82H440V58H460V82H480V104H504V136H528V172H550V214H570V342Z', 5, '#e69ac4') + P(GLOW, ''.join(f'M{x} {y}h8v14h-8Z' for y in range(150, 330, 26) for x in range(344, 560, 19) if 450 - (y - 60) * .72 < x < 442 + (y - 60) * .72 and (x * 3 + y) % 7)) + L('M396 136H504M372 172H528M350 214H550', '#e69ac4', 4) + B(T, 'M436 82V66H464V82Z', 3, '#e69ac4')
    return b + bolt(450, 66, 450, 58) + bolt(380, 74, 300, 230) + bolt(530, 74, 612, 240) + bolt(200, 80, 90, 250) + bolt(730, 80, 830, 240) + bolt(-200, 90, -290, 260) + bolt(1150, 90, 1240, 250) + bolt(-600, 100, -560, 260) + bolt(1540, 100, 1500, 250) + L('M450 60V0', '#ffffff', 8) + L('M450 60V0', PINK, 22, 'opacity=".45"')
DEFS += '<radialGradient id="gl"><stop stop-color="#c8ff6a" stop-opacity=".9"/><stop offset="1" stop-color="#6fe02a" stop-opacity="0"/></radialGradient><radialGradient id="bl"><stop stop-color="#fff" stop-opacity=".9"/><stop offset=".4" stop-color="#d85cc0" stop-opacity=".45"/><stop offset="1" stop-color="#d85cc0" stop-opacity="0"/></radialGradient>'
