"""The drawings of the tract design "The plagues of Egypt" (tools/tracts.py, and its QR code in tools/tract_codes.py), painted like the walls of an Egyptian tomb,
all ten in the order of Exodus 7-12: the river turned to blood, frogs, lice and flies, the livestock dead with the ash from the furnace over them, hail with fire,
locusts, three days' darkness, and the firstborn at midnight. Our own drawings; none of the gods of Egypt is drawn."""
from tract_kit import *
PLASTER, OCHRE, RED, DEEP, BLUE, GREEN, WHITE, BLACK, SKIN, NIGHT, GOLD = '#ecd6a0', '#d5962a', '#a8321c', '#6f170e', '#22708f', '#4a8a58', '#fbf2dc', '#1d1511', '#9c4a29', '#12294a', '#e9b43c'
E_ = '#3a1a10'
def wall(y0=0, h=342, c=PLASTER, seed=1, x0=-900, x1=1800, n=60):
    """Painted plaster, a little flaked."""
    r = random.Random(seed); b = R(x0, y0, x1 - x0, h, c)
    for _ in range(n): x, y, a = r.uniform(x0, x1), r.uniform(y0, y0 + h), r.uniform(4, 15); b += P(r.choice(('#fff8e6', '#c9a66a', '#fff8e6')), poly([(x + a * r.uniform(.5, 1.2) * math.cos(t), y + a * .6 * r.uniform(.5, 1.2) * math.sin(t)) for t in (0, .9, 1.9, 2.8, 3.9, 5.1)])).replace('<path', f'<path opacity="{r.uniform(.25,.6):.2f}"')
    return b
def blocks(y, h=16, x0=-900, x1=1800):
    """The band of colored blocks that frames Egyptian wall paintings."""
    b, x, i = R(x0, y - 3, x1 - x0, h + 6, BLACK) + R(x0, y, x1 - x0, h, WHITE), x0, 0
    while x < x1: b += R(x + 3, y, 26, h, (BLUE, RED, GREEN, OCHRE)[i % 4]) + R(x + 32, y, 2.5, h, BLACK); x += 36; i += 1
    return b
def star(x, y, r, c=GOLD): return P(c, poly([(x + (r if i % 2 == 0 else r * .3) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .3) * math.cos(i * math.pi / 5)) for i in range(10)]))
def heaven(y0, y1, x0=-1300, x1=2300, gap=64, r=15, c=GOLD): return R(x0, y0, x1 - x0, y1 - y0, NIGHT) + ''.join(star(x + (j % 2) * gap / 2, y, r, c) for j, y in enumerate(range(int(y0) + 30, int(y1) - 14, int(gap * .72))) for x in range(x0, x1, gap))
def man(arms='up', robe=None, skin=SKIN, wig=BLACK, crown=False, beard=False):
    """A man as the Egyptians painted one: head and legs from the side, shoulders from the front; 170 high, on 0,0."""
    A = {'up': ([(-24, -124, 8), (-44, -146, 6.5), (-34, -184, 4.6)], [(24, -124, 8), (46, -142, 6.5), (48, -182, 4.6)]), 'grief': ([(-24, -124, 8), (-42, -148, 6.5), (-8, -186, 4.6)], [(24, -124, 8), (48, -140, 6.5), (26, -180, 4.6)]),
         'out': ([(-24, -124, 8), (-34, -98, 6.5), (-28, -70, 4.6)], [(24, -124, 8), (56, -122, 6.5), (92, -128, 4.6)]), 'down': ([(-24, -124, 8), (-34, -98, 6.5), (-30, -70, 4.6)], [(24, -124, 8), (36, -100, 6.5), (56, -84, 4.6)])}[arms]
    b = B(skin, limb(A[0]), 2, E_) + B(skin, limb([(-8, -62, 9), (-14, -34, 7), (-18, -7, 5)]), 2, E_) + B(skin, 'M-23 -8C-16 -12 -10 -6 2 -3V1H-24Z', 2, E_) + B(skin, limb([(8, -62, 9), (18, -34, 7), (22, -7, 5)]), 2, E_) + B(skin, 'M17 -8C24 -12 30 -6 42 -3V1H16Z', 2, E_)
    b += B(skin if robe else WHITE, 'M-28 -130Q0 -136 28 -130L17 -86H-17Z', 2, E_) + ('' if robe else L('M-15 -112L-9 -92M15 -112L9 -92M0 -108V-92', '#c9b48e', 1.8))
    if robe: b += B(robe[0], 'M-27 -131Q0 -137 27 -131L25 -90L32 -18H-24L-20 -90Z', 2, E_) + ''.join(B(c, f'M{x0} {y}L{x1} {y-2}V{y+9}L{x0-.5} {y+11}Z', 1.4, E_) for x0, x1, y, c in ((-23, 26, -112, robe[1]), (-20, 26, -84, robe[2]), (-21, 28, -56, robe[1]), (-23, 31, -30, robe[2])))
    else: b += B(WHITE, 'M-18 -90H18L33 -44H-20Z', 2, E_) + L('M-8 -86L-10 -48M4 -86L10 -48M12 -86L22 -47', '#c9b48e', 1.8) + P(GOLD, 'M-19 -94H19V-87H-19Z') + B(BLUE, 'M-24 -131Q0 -108 24 -131L14 -134Q0 -124 -14 -134Z', 1.6, E_) + L('M-19 -130Q0 -113 19 -130', GOLD, 2.4)
    b += B(skin, 'M-8 -130L-7 -146C-14 -164 0 -176 10 -170C15 -167 16 -162 16 -159L21 -152L16 -150L16 -144C15 -139 9 -138 5 -138L6 -130Z', 2, E_) + L('M8 -160Q12 -163 16 -160M8 -159Q12 -157 16 -159', BLACK, 1.6) + C(12, -159.5, 1.6, BLACK)
    if beard: b += P(BLACK, 'M16 -145C17 -132 12 -124 6 -126C3 -132 4 -140 8 -144Z')
    b += (B(BLUE, 'M-12 -152C-22 -176 -20 -196 -4 -202C10 -204 20 -190 15 -168C6 -172 -2 -168 -4 -152Z', 2, E_) + L('M-11 -154Q-7 -168 14 -170', GOLD, 4) + ''.join(C(x, y, 1.7, GOLD) for x, y in ((-10, -176), (-4, -188), (4, -180), (8, -192), (-12, -186), (12, -178)))) if crown else B(wig, 'M12 -167C2 -164 0 -156 2 -146L0 -130H-17C-20 -150 -22 -170 -6 -177C4 -180 13 -174 12 -167Z', 2, E_) if wig == BLACK else B(wig, 'M13 -166C0 -163 -4 -156 -4 -146L-7 -122H-17C-19 -146 -21 -168 -6 -176C4 -179 13 -174 13 -166Z', 2, E_)
    return b + B(skin, limb(A[1]), 2, E_)
AARON = lambda: man('out', (WHITE, RED, BLUE), '#a9633a', '#e8dcc0', beard=True)
def fish(c='#9fb4a6'): return B(c, 'M-52 -4C-30 -26 20 -26 46 -2L68 -18L62 2L68 20L46 4C20 26 -30 22 -52 -4Z', 2.4, E_) + B('#d8c79a', 'M-46 -7C-26 -22 14 -22 36 -6C14 0 -26 0 -46 -7Z', 0) + L('M-34 -12Q-28 -2 -34 8', E_, 2) + L('M-45 4l8 8M-37 4l-8 8', E_, 2.6) + ''.join(L(f'M{x} -16q6 7 0 15', E_, 1.3) for x in (-20, -8, 4, 16)) + B(c, 'M-12 18L4 34L14 17Z', 2, E_)
def ripple(y0, y1, x0, x1, c, step=17, a=7, w=3.4):
    """Water, as Egyptians drew it: rows of zigzags."""
    return ''.join(L(f'M{x0} {y}' + ''.join(f'l{a} {-a}l{a} {a}' for _ in range(int((x1 - x0) / (2 * a)) + 1)), c, w) for y in range(int(y0), int(y1), step))
def papyrus(h, c=GREEN, a=0): return turn(L(f'M0 0V{-h}', E_, 7) + L(f'M0 0V{-h}', c, 4) + B(c, f'M0 {-h+8}C-10 {-h-6} -28 {-h-26} -40 {-h-34}Q0 {-h-54} 40 {-h-34}C28 {-h-26} 10 {-h-6} 0 {-h+8}Z', 2, E_) + ''.join(L(f'M0 {-h+4}L{x} {-h-36+abs(x)*.12:.0f}', '#cfe0a8', 1.8) for x in (-26, -13, 0, 13, 26)), 0, 0, a, 1)
def palm(h=190, c=GREEN, bare=False):
    b = B('#8a5a2c', f'M-13 0L-7 {-h}H7L13 0Z', 2.4, E_) + ''.join(L(f'M{-12+i*.55:.1f} {-16-i*17}L0 {-9-i*17}L{12-i*.55:.1f} {-16-i*17}', E_, 2) for i in range(int(h / 17) - 1))
    for a in (-104, -72, -38, 0, 38, 72, 104):
        s = L(f'M0 0Q8 -50 0 -92', E_, 6) + L('M0 0Q8 -50 0 -92', '#8a5a2c' if bare else c, 3.4)
        if not bare: s = B(c, 'M0 0C24 -30 24 -74 0 -100C-14 -74 -10 -30 0 0Z', 2, E_) + ''.join(L(f'M{4-i*.3:.1f} {-18-i*15}l13 -9M{3-i*.3:.1f} {-18-i*15}l-10 -8', '#dbe6b0', 1.7) for i in range(5))
        b += turn(s, 0, -h, a, 1)
    return b + ('' if bare else C(-12, -h + 10, 6, RED, 1.6, E_) + C(0, -h + 14, 6, RED, 1.6, E_) + C(12, -h + 10, 6, RED, 1.6, E_))
def cover(x0=-1300, x1=2300, y0=-900):
    b = heaven(y0, 30, x0, x1, c='#ad8733') + wall(30, 420, PLASTER, 3, x0, x1, 110) + blocks(20, 18, x0, x1) + R(x0, 416, x1 - x0, 330, RED) + ripple(440, 700, x0, x1, DEEP, 20, 9, 4) + ripple(450, 700, x0, x1, '#d2614a', 40, 9, 2) + P('#d9a24a', f'M{x0} 402H{x1}V424H{x0}Z') + L(f'M{x0} 402H{x1}M{x0} 424H{x1}', E_, 3)
    for x, h, a in ((206, 118, -7), (232, 150, 2), (700, 146, 4), (724, 112, 10), (-60, 130, -5), (-90, 100, 4), (960, 134, 5), (990, 104, -4), (1400, 130, 4), (-500, 130, 3)): b += put(papyrus(h, GREEN, a), x, 408, 1)
    b += ''.join(put(palm(208), x, 408, 1) for x in (60, 840, -300, 1190, -640, 1540)) + put(AARON(), 312, 408, 1.42) + L('M446 224L486 548', E_, 13) + L('M446 224L486 548', '#8a5a2c', 8) + put(C(0, 0, 9, '#a9633a', 2, E_), 447, 232, 1)
    b += put(man('up', crown=True), 606, 408, 1.36, -1) + put(man('grief'), 770, 408, 1.2, -1) + ''.join(put(man(a), x, 408, 1.2, g) for x, a, g in ((-20, 'grief', 1), (-180, 'up', 1), (930, 'up', -1), (1080, 'grief', -1), (1330, 'up', -1), (-420, 'grief', 1)))
    b += ''.join(L(f'M{486+u} 552q{v} {-w} {v*2.2:.0f} {-w*.3:.0f}', '#d2614a', 5) for u, v, w in ((-8, -16, 40), (8, 16, 40), (-4, -8, 62), (5, 9, 62)))
    r = random.Random(5); return b + ''.join(turn(fish(c), x, y, a, k, g) for x, y, a, k, g, c in [(264, 500, 172, 1, 1, '#9fb4a6'), (404, 596, 186, 1.16, -1, '#c9a35a'), (596, 520, 168, 1.05, 1, '#c9a35a'), (668, 604, 190, .92, -1, '#9fb4a6'), (214, 610, 178, .9, 1, '#c9a35a'), (520, 630, 174, .8, 1, '#9fb4a6')] + [(x + r.uniform(-20, 20), r.choice((500, 560, 610)), 180 + r.uniform(-14, 14), r.uniform(.8, 1.1), r.choice((1, -1)), r.choice(('#9fb4a6', '#c9a35a'))) for x in list(range(-1200, 130, 150)) + list(range(800, 2300, 150))])
def frog(c=GREEN, up=False):
    leg = B(c, limb([(-28, -22, 11), (-58, -34, 7), (-84, -12, 4), (-104, -16, 3)]), 2.4, E_) if up else B(c, 'M-46 -4C-56 -36 -16 -44 -4 -18C2 -6 -4 -2 -12 -2L4 0V4H-52C-58 2 -52 -4 -46 -4Z', 2.4, E_)
    b = B(c, 'M-48 -10C-50 -36 -22 -58 6 -60C14 -74 36 -73 40 -61C56 -57 60 -47 52 -41C42 -35 34 -34 28 -26C22 -10 4 -4 -18 -4H-44Z', 2.4, E_) + P('#e6e2a4', 'M50 -42C40 -36 32 -34 27 -25C21 -11 8 -6 -8 -5C6 -14 16 -28 24 -38Z') + leg
    b += B(c, limb([(18, -28, 7), (28, -14, 5), (26, -2, 4), (42, 0, 3)] if not up else [(18, -26, 7), (40, -22, 5), (60, -34, 3.4)]), 2.2, E_) + C(28, -62, 8, WHITE, 2, E_) + C(30, -62, 3.6, BLACK) + L('M56 -46Q44 -42 34 -44', E_, 2)
    return b + ''.join(C(x, y, r, '#2f6b42') for x, y, r in ((-30, -36, 4), (-14, -46, 4.4), (0, -34, 3.6), (-22, -22, 3), (6, -50, 3)))
def one():
    """Frogs came up and covered the land."""
    b = wall(0, 342, '#e6c983', 5) + blocks(6) + ''.join(put(palm(150), x, 318, .9) for x in (118, 800, -420, 1360)) + ''.join(put(papyrus(h), x, 318, 1) for x, h in ((20, 120), (900, 130), (-250, 110), (1180, 124)))
    b += B('#b9793a', 'M340 318V196Q450 150 560 196V318Z', 3, E_) + B(BLACK, 'M396 318V246Q450 214 504 246V318Z', 2.4, E_) + L('M340 222H560M346 200Q450 160 554 200', E_, 2.4)
    for x, y, k, c, u, g in ((450, 170, .96, GREEN, 0, 1), (300, 318, 1.02, GREEN, 0, 1), (604, 318, 1.02, '#7f9a3c', 0, -1), (452, 318, .8, '#7f9a3c', 0, 1), (346, 118, .8, '#7f9a3c', 1, 1), (566, 104, .8, GREEN, 1, -1), (190, 318, 1, '#7f9a3c', 0, 1), (700, 318, 1, GREEN, 0, 1), (70, 316, .9, GREEN, 0, -1), (200, 110, .8, GREEN, 1, 1), (700, 120, .8, '#7f9a3c', 1, 1), (860, 318, 1, '#7f9a3c', 0, -1), (990, 318, 1, GREEN, 0, 1), (1090, 200, .8, GREEN, 1, -1), (-60, 318, 1, '#7f9a3c', 0, 1), (-180, 200, .8, '#7f9a3c', 1, 1), (-330, 318, 1, GREEN, 0, 1), (1280, 318, 1, GREEN, 0, -1), (-540, 318, 1, '#7f9a3c', 0, 1), (1480, 318, 1, '#7f9a3c', 0, 1), (-680, 318, 1, GREEN, 0, -1), (1620, 318, 1, GREEN, 0, 1)): b += turn(frog(c, u), x, y, -14 * g if u else 0, k, g)
    return b + blocks(322)
def flyer(): return P('#ffffff', 'M-3 -3C-26 -30 -40 -16 -30 -6C-22 2 -10 2 -3 -3ZM3 -3C26 -30 40 -16 30 -6C22 2 10 2 3 -3Z').replace('<path', f'<path stroke="{E_}" stroke-width="1.6" opacity=".9"') + L('M-26 -14L-8 -5M26 -14L8 -5', E_, 1.1) + '<ellipse cx="0" cy="4" rx="7" ry="13" fill="#1d1511"/>' + L('M-6 2L-15 8M6 2L15 8M-6 8L-13 16M6 8L13 16', BLACK, 1.8) + C(-4, -10, 4, RED) + C(4, -10, 4, RED)
louse = lambda: '<ellipse cx="0" cy="0" rx="3.4" ry="5" fill="#1d1511"/>' + L('M-3 -2L-7 -4M3 -2L7 -4M-3 1L-7 2M3 1L7 2', BLACK, 1.1)
def two():
    """All the dust of the earth became lice, and heavy swarms of flies came into Pharaoh's house."""
    b = wall(0, 342, PLASTER, 8) + blocks(6)
    for x in (-810, -550, -290, -30, 230, 670, 930, 1190, 1450, 1710): b += B(OCHRE, f'M{x-17} 318V92H{x+17}V318Z', 2.6, E_) + ''.join(R(x - 17, y, 34, 9, c) for y, c in ((112, BLUE), (124, RED), (136, GREEN), (292, BLUE), (304, RED))) + B(GREEN, f'M{x-17} 92C{x-20} 66 {x-42} 56 {x-46} 38H{x+46}C{x+42} 56 {x+20} 66 {x+17} 92Z', 2.6, E_) + ''.join(L(f'M{x+u*.36:.0f} 90L{x+u} 40', '#d9e4b0', 2) for u in (-30, -15, 0, 15, 30))
    b += put(man('grief'), 370, 318, 1.16) + put(man('up', crown=True), 540, 318, 1.16, -1) + ''.join(put(man(a), x, 318, 1.1, g) for x, a, g in ((110, 'up', 1), (800, 'grief', -1), (1060, 'up', -1), (-160, 'grief', 1), (-420, 'up', 1), (1320, 'grief', -1)))
    r = random.Random(9); b += ''.join(turn(flyer(), r.uniform(-900, 1800), r.uniform(36, 270), r.uniform(-70, 70), r.uniform(.5, .95)) for _ in range(150)) + ''.join(turn(flyer(), x, y, a, .95) for x, y, a in ((300, 92, 30), (450, 70, -20), (610, 96, 40), (452, 190, 10), (296, 226, -40), (624, 220, 24)))
    return b + ''.join(turn(louse(), r.uniform(-900, 1800), 318 - abs(r.gauss(0, 26)), r.uniform(0, 360), r.uniform(.8, 1.3)) for _ in range(520)) + blocks(322)
def cow(c='#b5642f', c2=WHITE):
    leg = lambda x, s=0: B(c, limb([(x, -52, 9), (x + s, -26, 5.5), (x + s * .6, -3, 4.6)]), 2.2, E_) + P(BLACK, f'M{f(x+s*.6-6)} -5h12v6h-12Z')
    b = leg(-46, -6) + leg(38, 6) + L('M-62 -84Q-84 -66 -80 -28', E_, 5) + L('M-62 -84Q-84 -66 -80 -28', c, 2.4) + P(BLACK, 'M-84 -34L-74 -32L-78 -12Z') + B(c, 'M-62 -88C-30 -96 20 -92 52 -98C66 -100 70 -84 62 -70C54 -50 30 -44 0 -42C-30 -40 -56 -44 -62 -56Z', 2.4, E_) + P(c2, 'M-34 -90C-10 -94 0 -80 -8 -66C-20 -56 -40 -66 -34 -90ZM22 -92C38 -96 46 -84 38 -74C26 -68 14 -80 22 -92Z') + leg(-34, 4) + leg(48, 4)
    return b + B(c, 'M50 -98C60 -112 74 -116 86 -112L106 -90C110 -82 102 -76 94 -80L80 -86C74 -78 66 -72 58 -72Z', 2.4, E_) + L('M80 -112C78 -136 92 -150 106 -148M84 -112C92 -128 108 -132 118 -124', E_, 6) + L('M80 -112C78 -136 92 -150 106 -148M84 -112C92 -128 108 -132 118 -124', WHITE, 3) + L('M84 -103l6 5M90 -103l-6 5', BLACK, 2) + B(c, 'M74 -110L60 -118L66 -104Z', 1.8, E_)
def fallen_cow(c='#b5642f', c2=WHITE):
    """One of the livestock, lying dead on 0,0."""
    leg = lambda p: B(c, limb(p), 2.2, E_) + P(BLACK, turn_box(*p[-1][:2], p[-1][0] - p[-2][0], p[-1][1] - p[-2][1]))
    b = leg([(-44, -16, 9), (-74, -14, 6), (-104, -22, 4.4)]) + leg([(44, -14, 8), (78, -22, 5.5), (104, -34, 4.4)]) + L('M-62 -40Q-88 -30 -98 -4', E_, 5) + L('M-62 -40Q-88 -30 -98 -4', c, 2.4) + P(BLACK, 'M-94 -10L-104 -4L-116 0H-92Z')
    b += B(c, 'M-64 -46C-34 -62 22 -62 56 -54C72 -50 72 -26 62 -10C40 2 -40 2 -60 -4C-70 -14 -72 -34 -64 -46Z', 2.4, E_) + P(c2, 'M-34 -54C-10 -56 0 -44 -8 -30C-20 -20 -40 -30 -34 -54ZM18 -54C36 -56 44 -44 36 -34C24 -28 10 -42 18 -54Z') + leg([(-40, -8, 9), (-72, -3, 6), (-102, -5, 4.4)]) + leg([(46, -6, 8), (76, -4, 5.5), (100, -10, 4.4)])
    return b + B(c, 'M52 -54C66 -60 84 -54 98 -44L128 -14C132 -6 124 0 116 0L98 -4C84 -8 66 -18 56 -28Z', 2.4, E_) + L('M88 -52C98 -74 118 -78 128 -68M94 -48C108 -62 126 -62 136 -52', E_, 6) + L('M88 -52C98 -74 118 -78 128 -68M94 -48C108 -62 126 -62 136 -52', WHITE, 3) + L('M96 -33Q101 -28 107 -29', BLACK, 2.2) + B(c, 'M82 -50L68 -62L70 -44Z', 1.8, E_)
def turn_box(x, y, u, v): n = math.hypot(u, v); u, v = u / n, v / n; return poly([(x - v * 5, y + u * 5), (x + v * 5, y - u * 5), (x + v * 5 + u * 9, y - u * 5 + v * 9), (x - v * 5 + u * 9, y + u * 5 + v * 9)])
def dead():
    """The livestock of Egypt dead, and over it the ash thrown toward the heavens."""
    b = wall(0, 182, '#d9b56c', 11) + blocks(4, 12); r = random.Random(12)
    b += ''.join(put(fallen_cow(c), x, y, .94, g) for x, y, g, c in ((342, 158, 1, '#b5642f'), (586, 150, -1, '#6d4326'), (820, 158, 1, '#b5642f'), (110, 150, -1, '#6d4326'), (1060, 150, -1, '#6d4326'), (-130, 158, 1, '#b5642f'), (1300, 158, 1, '#b5642f'), (-370, 150, -1, '#6d4326'), (1540, 150, -1, '#6d4326'), (-610, 158, 1, '#b5642f'), (-840, 150, -1, '#6d4326')))
    return b + ''.join(f'<circle cx="{r.uniform(-900,1800):.0f}" cy="{20+110*r.random()**1.6:.0f}" r="{r.uniform(1,3.6):.1f}" fill="{r.choice((BLACK,"#5b4a40"))}" opacity="{r.uniform(.45,.9):.2f}"/>' for _ in range(620)) + blocks(166, 12)
def three():
    """Hail, and fire taking hold of itself in the midst of the hail; it broke every tree of the field."""
    b = heaven(0, 342, -900, 1800, 200, 1, NIGHT) + blocks(6); r = random.Random(14)
    b += ''.join(P(c, f'M-900 24H1800V{58+u}' + ''.join(f'q-34 {40+r.randint(-6,10)} -68 0' for _ in range(40)) + 'Z') for c, u in (('#0b1a30', 26), ('#2c4a72', 8), ('#4c6a90', -10)))
    for x, s in ((330, 3), (586, 5), (80, 7), (850, 4), (-180, 9), (1110, 8), (-460, 6), (1390, 2), (-720, 12), (1640, 13)):
        q = random.Random(s); p, y = [(x, 60)], 60
        while y < 300: y += q.uniform(26, 44); p.append((p[-1][0] + q.uniform(-34, 34), y))
        d = 'M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in p); b += L(d, RED, 20) + L(d, '#ee7a1e', 12) + L(d, '#ffe08a', 4.6) + ''.join(put(tongue(h, c, 1, s + i), p[-1][0] + u, 318, 1) for i, (h, c, u) in enumerate(((74, RED, -16), (90, '#ee7a1e', 4), (60, '#ffe08a', 0))))
    b += P('#3b2616', 'M-900 306H1800V342H-900Z') + ''.join(turn(B('#8a5a2c', 'M-13 0L-9 -96L-2 -84L3 -104L9 -90L13 0Z', 2.4, E_), x, 312, a, 1) + turn(palm(60), x + 70, 306, 82, .8) for x, a in ((440, 3), (190, -4), (700, 4), (-60, 3), (960, -4), (-330, 4), (1240, 3)))
    b += ''.join(C(r.uniform(-900, 1800), r.uniform(60, 316), a, WHITE, 2, '#7fa3c4') + '' for a in [r.uniform(4, 13) for _ in range(330)])
    return b + blocks(322)
def locust(c='#c8922e'): return B(c, limb([(-46, -12, 3), (-20, -17, 8), (14, -19, 9), (34, -20, 9), (46, -18, 6)]), 2, E_) + ''.join(L(f'M{x} -25V-9', E_, 1.3) for x in (-30, -20, -10)) + B('#f0dca0', 'M-64 -20C-30 -42 6 -40 28 -27C6 -14 -30 -10 -64 -20Z', 1.8, E_) + L('M-54 -21Q-14 -30 24 -27M-46 -27Q-12 -36 12 -33', E_, 1.2) + L('M-2 -14L-36 -48L-50 0', E_, 7) + L('M-2 -14L-36 -48L-50 0', RED, 3.6) + L('M16 -11L10 0M28 -12L34 0', E_, 3) + L('M46 -23Q58 -42 74 -40M48 -21Q62 -32 76 -28', E_, 2) + C(43, -20, 3, BLACK)
def swarm(): 
    r = random.Random(17); return R(-900, 0, 2700, 182, '#c0452a') + blocks(4, 12) + ''.join(turn(locust(('#c8922e', '#8f8a34')[(i + j) % 2]), x + (j % 2) * 62, y, -10, .82) for j, y in enumerate((66, 112, 158)) for i, x in enumerate(range(-900, 1860, 124))) + blocks(166, 12)
def four():
    """Three days of thick darkness, but light in the dwellings of all the sons of Israel."""
    b = R(-900, 0, 2700, 342, '#0b0a10') + blocks(6) + ''.join(P(c, f'M-900 {y}' + ''.join(f'q45 {-a} 90 0t90 0' for _ in range(15)) + 'V342H-900Z') for y, a, c in ((90, 16, '#11101a'), (150, 20, '#16131f'), (220, 18, '#1b1622')))
    b += ''.join(put(edge(man(a, None, '#2a2230', '#15111c').replace(WHITE, '#2f2838').replace(BLUE, '#241d2c').replace(GOLD, '#33293a'), '#3d3348', 2), x, 318, 1.05, g) for x, a, g in ((-20, 'down', 1), (-150, 'out', 1), (-420, 'down', -1), (-560, 'out', 1), (900, 'out', -1), (1030, 'down', 1), (1300, 'out', -1), (1430, 'down', 1)))
    for x, k in ((450, 1), (196, .84), (704, .84), (-290, .84), (1165, .84), (-740, .84), (1620, .84)): b += glow(f'pgh{x}', x, 250, 210 * k, '#ffc65a', .75) + put(B('#c98f4a', 'M-86 0V-124H86V0Z', 3, E_) + B('#a86f34', 'M-96 -124H96V-140H-96Z', 3, E_) + P('#fff1b8', 'M-26 0V-88H26V0Z') + P('#ffd66a', 'M-26 0V-88H26V0H18V-80H-18V0Z') + P('#fff1b8', 'M-68 -62V-92H-42V-62ZM42 -62V-92H68V-62Z') + L('M-26 0V-88H26V0M-68 -62V-92H-42V-62ZM42 -62V-92H68V-62Z', E_, 2.6), x, 318, k)
    return b + blocks(322)
edge = lambda s, c, w: f'<g stroke="{c}" stroke-width="{w}">{s}</g>'
def five():
    """At midnight: a great outcry in Egypt, for there was not a house without one dead."""
    b = heaven(0, 342, -900, 1800, 58, 11, '#c9d2dc') + blocks(6) + R(-900, 196, 2700, 130, '#1c1420')
    for i, x in enumerate(range(-810, 1800, 210)):
        if x == 450: continue
        b += B('#5a4636', f'M{x-88} 318V188H{x+88}V318Z', 3, BLACK) + B('#6f5743', f'M{x-98} 188H{x+98}V172H{x-98}Z', 3, BLACK) + B('#e9b43c', f'M{x-36} 318V212H{x+36}V318Z', 2.6, BLACK) + put(man(('grief', 'up')[i % 2]), x, 318, .56, (1, -1)[i % 2])
    b += B('#8a6a44', 'M300 318V150H600V318Z', 3, BLACK) + B('#a88353', 'M288 150H612V130H288Z', 3, BLACK) + ''.join(R(x, 133, 20, 14, (BLUE, RED, GREEN, OCHRE)[i % 4]) for i, x in enumerate(range(294, 606, 27))) + B('#ffd66a', 'M334 318V176H566V318Z', 3, BLACK)
    b += B('#7a4a22', 'M470 318V262H548V318H538V276H480V318ZM540 262V204H552V262Z', 2.4, BLACK) + B(RED, 'M466 262H546V252H466Z', 2, BLACK) + turn(P(BLUE, 'M-12 0C-22 -24 -20 -44 -4 -50C10 -52 20 -38 15 -16C6 -20 -2 -16 -4 0Z').replace('<path', f'<path stroke="{E_}" stroke-width="2"') + L('M-11 -2Q-7 -16 14 -18', GOLD, 4), 500, 318, 78, .92)
    return b + put(man('grief', crown=False), 398, 318, .78) + blocks(322)
