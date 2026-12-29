"""The drawings of the tract design "Jonah and Nineveh" (tools/tracts.py, and its QR code in tools/tract_codes.py), as an old sea chart in ink and wash: the ship
going away toward Tarshish (Jonah 1:3), the great wind and the storm (1:4), what they hurled into the sea (1:5), the man hurled in after it and the great fish
(1:15-17), the deep and its weeds (2:3-6), Nineveh, man and beast, in sackcloth, and its king on the ashes (3:5-8), the forty days (3:4), and the plant, the worm
and the east wind (4:5-8). Our own drawings."""
from tract_kit import *
import itertools
_n = itertools.count()
PAPER, TAN, INK, SEA, DEEP, RED, OCHRE, GREEN, SACK, ASH = '#efdfb8', '#dcc48e', '#3f2817', '#a9c4b0', '#6d9c93', '#a83a22', '#cf9a35', '#6f8748', '#8a6d49', '#a79f92'
I = lambda d, c, w=2.4: B(c, d, w, INK)
hair = lambda d, o=.7, w=1.1, c=INK: L(d, c, w, f'opacity="{o}"')
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def chart(x0=-900, x1=1800, y0=0, y1=342, seed=1, c=PAPER):
    """The skin it is drawn on, spotted and worn."""
    r = random.Random(seed); return R(x0, y0, x1 - x0, y1 - y0, c) + ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(30,210):.0f}" ry="{r.uniform(12,70):.0f}" fill="{r.choice((TAN,TAN,"#fbf1d6","#c9a86c"))}" opacity="{r.uniform(.08,.28):.2f}"/>' for _ in range(int((x1 - x0) * (y1 - y0) / 9000)))
def rhumbs(x, y, n=16, r=2600, a0=0, o=.3): return hair(''.join(f'M{x} {y}L{f(x+r*math.cos(a0+i*math.tau/n))} {f(y+r*math.sin(a0+i*math.tau/n))}' for i in range(n)), o, 1)
def rose(x, y, r, n=16):
    """The rose of the winds, all its points alike."""
    pt = lambda q, a: f'{f(x+q*math.cos(a))} {f(y+q*math.sin(a))}'; b = C(x, y, r * 1.12, PAPER, 2, INK) + C(x, y, r * 1.03, 'none', 1, INK) + C(x, y, r * .62, SEA, 1.4, INK)
    for i in range(n): a = i * math.tau / n + math.pi / n; k = r if i % 2 == 0 else r * .82; b += B((RED, DEEP)[i // 2 % 2] if i % 2 == 0 else OCHRE, f'M{pt(k, a)}L{pt(r*.26, a-math.pi/n)}L{x} {y}Z', 1.1, INK) + B(PAPER, f'M{pt(k, a)}L{pt(r*.26, a+math.pi/n)}L{x} {y}Z', 1.1, INK)
    return b + C(x, y, r * .13, OCHRE, 1.4, INK)
def rippled(x0, x1, y0, y1, seed=1, step=78, o=.55): r = random.Random(seed); return hair(''.join(f'M{f(x+r.uniform(-24,24))} {f(y+r.uniform(-5,5))}q7 -7 14 0t14 0t14 0' for j, y in enumerate(range(int(y0), int(y1), 24)) for x in range(int(x0) + (j % 2) * 38, int(x1), step)), o, 1.5)
def wave(k=1, c=SEA, seed=1):
    """One breaking wave, engraved; about 190 wide and 90 high, on 0,0."""
    b = P(c, 'M-20 34C16 20 34 -46 84 -76C116 -94 152 -84 158 -56C162 -36 146 -22 130 -28C118 -34 122 -50 134 -48C122 -64 98 -50 96 -22C96 6 128 26 190 30V60H-20Z') + L('M-20 34C16 20 34 -46 84 -76C116 -94 152 -84 158 -56C162 -36 146 -22 130 -28C118 -34 122 -50 134 -48C122 -64 98 -50 96 -22C96 6 128 26 190 30', INK, 2.4) + hair('M4 34C34 18 48 -40 90 -66M26 38C52 18 58 -30 92 -56M50 42C68 22 70 -14 90 -40M74 44C82 26 80 6 90 -16M102 46C98 32 96 20 98 10M130 48C118 40 112 32 110 24M158 50C146 46 138 42 132 36', .75, 1.4) + L('M86 -74C116 -90 146 -82 152 -58', '#fbf4e0', 5) + L('M90 -66C114 -80 140 -74 146 -56', '#fbf4e0', 2)
    return turn(b, 0, 0, 0, k)
def storm(i, y, k, c, x0=-900, x1=1800, seed=1, st=150, low=700):
    r = random.Random(seed); d, W = used(i, wave(1, c)); return d + R(x0, y + 26 * k, x1 - x0, low - y, c) + ''.join(W(x + r.uniform(-14, 14), y + r.uniform(-9, 9), round(k * r.uniform(.86, 1.14), 2)) for x in range(int(x0) - 60, int(x1), int(st * k)))
def sailor(a=(150, 150), robe=TAN, cloth=RED): return person(robe=robe, skin='#a8764a', cloth=cloth, arms=a, fold=INK, w=2, e=INK)
def ship(crew=True, oars=True):
    """A merchant ship of Japho, 350 long, its waterline at 0."""
    b = L('M0 -60V-226', INK, 11) + L('M0 -60V-226', '#9b6a3c', 6.5) + hair('M0 -222L-150 -112M0 -222L152 -118M-96 -206L-128 -72M96 -222L132 -78', .85, 1.8)
    b += I('M-104 -210C-36 -232 40 -238 106 -230C96 -186 102 -138 120 -96C44 -124 -34 -116 -112 -78C-98 -124 -92 -168 -104 -210Z', '#f8efd4', 2.6) + ''.join(P(RED, d) for d in ('M-66 -219L-32 -224C-24 -180 -24 -146 -34 -106L-72 -94C-60 -140 -58 -178 -66 -219Z', 'M18 -231L50 -233C48 -190 52 -150 62 -112L24 -113C16 -150 16 -190 18 -231Z')) + hair('M-90 -180Q0 -204 98 -196M-92 -146Q0 -170 100 -160M-100 -112Q-20 -142 108 -124', .5) + L('M-112 -207C-40 -232 40 -240 114 -231', INK, 9) + L('M-112 -207C-40 -232 40 -240 114 -231', '#9b6a3c', 4.6)

    if crew: b += ''.join(turn(sailor(a, ro, cl), x, -46, 0, .62) for x, a, ro, cl in ((-104, (165, 120), TAN, RED), (-58, (30, 150), '#c98f5a', DEEP), (60, (150, 40), '#d9b06a', RED), (104, (120, 165), TAN, OCHRE)))
    b += I('M-150 -34C-162 -84 -188 -104 -178 -132C-154 -134 -138 -98 -124 -62C-60 -42 60 -42 124 -64C136 -98 146 -138 176 -146C186 -118 164 -84 152 -34C130 14 66 34 0 34S-130 14 -150 -34Z', '#b9793e', 2.8) + L('M-150 -34C-90 -14 90 -14 152 -34', INK, 7) + L('M-150 -34C-90 -14 90 -14 152 -34', RED, 3.6) + hair('M-146 -18C-90 4 90 4 148 -18M-136 -2C-80 18 80 18 138 -2M-118 12C-70 28 70 28 118 12M-60 -26V20M4 -22V32M66 -26V20M-104 -30V8M108 -30V6', .7, 1.4) + C(-152, -92, 5, OCHRE, 1.6, INK)
    if oars: b += ''.join(L(f'M{x} -18L{x-34} 52', INK, 6) + L(f'M{x} -18L{x-34} 52', '#d9a566', 3) + I(f'M{x-30} 44L{x-42} 74L{x-48} 70L{x-38} 42Z', '#d9a566', 1.8) for x in (-86, -44, 0, 44, 88))
    return b
def dove(robe='#f6ecd2'):
    """The man, hurled; about 100 long, centred on 0,0."""
    s = '#a8764a'; return turn(C(-52, -32, 5, s, 1.8, INK) + C(-60, 12, 5, s, 1.8, INK) + B(robe, limb([(-6, 2, 11), (-30, -14, 8), (-48, -30, 6)]), 2, INK) + B(robe, limb([(-6, 6, 11), (-34, 10, 8), (-56, 12, 6)]), 2, INK) + C(64, -34, 4.4, s, 1.8, INK) + C(58, 36, 4.4, s, 1.8, INK) + B(robe, limb([(22, -4, 7), (42, -20, 6), (61, -32, 5)]), 2, INK) + B(robe, limb([(22, 4, 7), (42, 20, 6), (55, 34, 5)]), 2, INK) + B(robe, 'M-14 -12C2 -18 20 -16 28 -10L30 10C20 18 0 18 -14 14Z', 2, INK) + L('M2 -15Q-2 0 2 16', RED, 5) + C(42, 0, 11, s, 2, INK) + B('#6b4a2c', 'M36 -10C46 -16 57 -8 55 2C54 10 46 14 38 11C44 4 44 -4 36 -10Z', 1.6, INK) + hair('M-10 -6L-28 -16M-10 6L-34 9', .8), 0, 0, 0, 1)
def great_fish():
    """The great fish, facing right with its mouth open, 480 long, centred on 0,0."""
    body = 'M206 -58C166 -118 44 -142 -62 -104C-124 -80 -160 -42 -196 -24L-262 -86C-246 -44 -248 -8 -270 40C-236 26 -210 22 -190 18C-150 52 -90 92 -16 98C76 104 150 78 196 36L122 12C106 2 106 -20 122 -28Z'
    b = I('M74 -118C54 -176 -20 -182 -92 -154L-70 -138L-96 -120L-66 -112L-72 -92Z', RED, 2.4) + hair('M56 -128L30 -166M30 -130L-4 -170M4 -128L-40 -166M-22 -122L-70 -156M-46 -112L-84 -132', .8, 1.6) + I('M-30 92C-44 128 -84 136 -112 130L-96 118L-116 108L-90 96L-84 76Z', RED, 2.4) + I(body, DEEP, 3)
    b += clip(f'jf{next(_n)}', body, P('#ecd9a2', 'M196 36L122 12C96 34 20 44 -70 30C-130 18 -170 6 -200 0V110H200Z') + hair(''.join(f'M{x} {y}q9 12 0 24' for j, x in enumerate(range(-190, 74, 15)) for y in range(-130 + (j % 2) * 12, 44, 24)), .55, 1.4) + hair(''.join(f'M{x} {f(44-abs(x+20)*.05)}q-8 24 -4 60' for x in range(-150, 150, 18)), .6, 1.3) + L('M122 12C96 34 20 44 -70 30C-130 18 -170 6 -200 0', INK, 1.8))
    b += B('#7e2417', 'M206 -58L122 -28C106 -20 106 2 122 12L196 36C186 14 172 -8 176 -20Z', 2.4, INK) + ''.join(I(f'M{x} {y}l{u} {v}l{-u*.2+7} {-v*.9}Z', '#fbf4e0', 1.3) for x, y, u, v in ((190, -51, 0, 17), (172, -45, 0, 17), (154, -39, 0, 16), (136, -33, 0, 15), (184, 32, -3, -17), (166, 26, -3, -16), (148, 20, -3, -15), (130, 14, -2, -13)))
    b += I('M104 -84C110 -104 140 -102 144 -84C146 -68 128 -60 114 -66C104 -70 102 -76 104 -84Z', '#fbf4e0', 2.4) + C(125, -83, 13, OCHRE, 1.8, INK) + C(125, -83, 7, INK) + hair('M104 -84C100 -62 136 -56 148 -76', .8, 1.6) + hair('M84 -108C62 -70 62 20 92 62M68 -110C46 -70 46 20 74 66', .85, 2) + I('M58 6C36 20 6 50 -10 40L-2 26L-24 22L-6 10L-22 -4C10 -12 40 -14 58 6Z', RED, 2.4) + hair('M46 6L-2 32M44 4L-14 14M42 0L-10 0', .8, 1.5) + hair('M-206 -20L-250 -66M-206 -8L-252 -28M-206 2L-256 18', .8, 1.6)
    return b
def land(d, seed=1, c='#ead3a0', wash=GREEN):
    """Land on the chart: its edge washed with color and hatched on the side of the sea."""
    i = f'jl{next(_n)}'; return f'<defs><path id="{i}" d="{d}"/></defs>' + ''.join(f'<use href="#{i}" fill="none" stroke="{q}" stroke-width="{w}" stroke-opacity="{o}" stroke-linejoin="round"/>' for q, w, o in ((INK, 34, .1), (PAPER, 30, .5), (INK, 22, .16), (PAPER, 18, .5), (INK, 11, .28), (PAPER, 7, .6))) + f'<use href="#{i}" fill="{c}" stroke="{INK}" stroke-width="2.600" stroke-linejoin="round"/><clipPath id="{i}c"><use href="#{i}"/></clipPath><use href="#{i}" clip-path="url(#{i}c)" fill="none" stroke="{wash}" stroke-width="20" stroke-opacity=".5"/>'
def coast(y, up, seed, x0=-960, x1=1860):
    """A jagged coast along y; up: whether the land lies above it."""
    r = random.Random(seed); x = x0; d = f'M{x0} {-80 if up else 430}V{y}'; v = y
    while x < x1: x += r.uniform(14, 44); v = max(y - 30, min(y + 30, v + r.uniform(-20, 20))); d += f'L{f(x)} {f(v)}' if r.random() < .6 else f'q{f(r.uniform(4,16))} {f(r.uniform(-18,18))} {f(r.uniform(12,26))} {f(r.uniform(-8,8))}'
    return d + f'L{x1} {-80 if up else 430}Z'
def tower(x, y, w, h, c='#e6c991', roof=None): return I(f'M{x-w/2} {y}V{y-h}h{w}V{y}Z', c, 1.9) + (I(f'M{x-w/2-3} {y-h}L{x} {y-h-w*.8}L{x+w/2+3} {y-h}Z', roof, 1.9) if roof else L(f'M{x-w/2} {y-h-3}h{w}', INK, 6).replace('stroke-linecap="round"', f'stroke-linecap="butt" stroke-dasharray="{w/5:.1f} {w/5:.1f}"')) + L(f'M{x} {y-h+9}v7', INK, 3.4) + hair(f'M{x+w/2-4} {y-2}V{y-h+2}M{x+w/2-8} {y-2}V{y-h+8}', .6)
def town(k=1, c=RED): return turn(tower(-22, 0, 16, 30, roof=c) + tower(22, 0, 16, 26, roof=c) + tower(0, 0, 22, 42) + I('M-34 0V-15H34V0Z', '#e6c991', 1.9) + I('M-6 0V-8Q0 -14 6 -8V0Z', INK, 1), 0, 0, 0, k)
def city():
    """Nineveh, that great city; 640 wide, on 0,0."""
    r = random.Random(8); b = ''.join(I(f'M{-w} {y}V{y-26}H{w}V{y}Z', c, 2) + hair(f'M{w-10} {y-2}V{y-24}M{w-18} {y-2}V{y-24}M{w-26} {y-2}V{y-24}', .6) for w, y, c in ((112, -96, '#d9b06a'), (86, -122, '#e6c991'), (60, -148, '#d9b06a'), (34, -174, '#e6c991'))) + I('M-14 -200V-222H14V-200Z', RED, 2)
    b += ''.join(tower(x, -70, w, h, c, q) for x, w, h, c, q in ((-286, 36, 74, '#e6c991', None), (-238, 30, 100, '#f1dcae', RED), (-196, 40, 66, '#d9b06a', None), (-152, 30, 112, '#e6c991', None), (152, 32, 108, '#f1dcae', None), (196, 38, 72, '#e6c991', RED), (240, 30, 104, '#d9b06a', None), (284, 38, 70, '#f1dcae', None)))
    b += I('M-320 0V-84H320V0Z', '#e9d09b', 2.6) + hair(''.join(f'M-320 {y}H320' for y in range(-70, 0, 14)) + ''.join(f'M{x+(j%2)*13} {-14*j}v-14' for j in range(0, 6) for x in range(-316, 316, 27)), .45) + L('M-320 -87H320', INK, 9).replace('stroke-linecap="round"', 'stroke-linecap="butt" stroke-dasharray="10 8"')
    for x in (-320, -160, -56, 56, 160, 320): b += tower(x, 4, 38, 118, '#f1dcae')
    return b + I('M-30 4V-50A30 30 0 0 1 30 -50V4Z', '#5b3a20', 2.6) + hair('M-15 2V-70M0 2V-78M15 2V-70', .8, 1.4)
sack = lambda a=(14, 14): person(robe=SACK, skin='#a8764a', cloth='#77593a', arms=a, fold=INK, w=2, e=INK) + hair('M-14 -60L10 -34M-15 -48L6 -26M-16 -34L4 -14M14 -60L-10 -34M15 -48L-6 -26M16 -34L-4 -14', .5, 1)
def beast(kind=0):
    """An ox or a sheep covered with sackcloth."""
    if kind == 0:
        leg = lambda x: I(f'M{x-6} -46L{x-4} 0H{x+5}L{x+7} -46Z', '#b9793e', 2); b = L('M-56 -76Q-74 -58 -68 -26', INK, 3) + leg(-40) + leg(32) + leg(-26) + leg(46) + I('M-56 -80C-24 -90 20 -86 50 -92C64 -92 66 -76 58 -62C44 -42 -40 -38 -54 -50Z', '#b9793e', 2.4) + I('M48 -92C58 -106 72 -110 84 -106L104 -86C108 -78 100 -72 92 -76L78 -82C72 -74 64 -68 56 -68Z', '#b9793e', 2.4) + L('M78 -106C74 -128 86 -140 98 -138M82 -106C90 -120 104 -124 112 -116', INK, 5) + L('M78 -106C74 -128 86 -140 98 -138M82 -106C90 -120 104 -124 112 -116', '#fbf4e0', 2.4) + L('M82 -97l6 4', INK, 2)
        return b + I('M-48 -88C-20 -96 14 -94 38 -96L42 -34Q24 -40 8 -33Q-10 -40 -26 -33Q-40 -38 -50 -34Z', SACK, 2.4) + hair('M-40 -80L-20 -46M-24 -84L0 -44M-4 -86L20 -46M16 -86L34 -56M-20 -84L-42 -50M0 -86L-22 -46M20 -88L-2 -44M34 -82L18 -46', .6)
    return ''.join(I(f'M{x} -22V0H{x+7}V-22Z', '#4a3626', 1.8) for x in (-24, -10, 12, 26)) + I('M-34 -18C-46 -30 -40 -48 -24 -48C-18 -58 0 -60 8 -52C20 -58 34 -52 34 -44C46 -40 46 -24 34 -18C22 -8 -20 -8 -34 -18Z', '#f8efd4', 2.2) + I('M34 -44C42 -56 56 -54 62 -42L68 -30C66 -22 58 -22 52 -26C44 -26 36 -32 34 -44Z', '#4a3626', 2) + I('M-28 -50C-8 -62 14 -60 26 -54L28 -14Q14 -20 2 -13Q-14 -20 -30 -14Z', SACK, 2.2) + hair('M-22 -48L-4 -22M-6 -54L14 -22M-4 -54L-24 -24M14 -54L-4 -22', .6)
def border(y, h=16, x0=-900, x1=1800, st=45): return R(x0, y, x1 - x0, h, PAPER, 2, INK) + P(INK, ''.join(f'M{x} {y+h*.22:.1f}h{st}v{h*.56:.1f}h{-st}Z' for x in range(x0, x1, st * 2)))
def cloud(k=1): return turn(I('M-96 22C-126 12 -120 -24 -90 -24C-88 -54 -44 -62 -26 -40C-10 -64 34 -60 38 -32C64 -44 96 -24 84 4C104 22 80 42 58 34C40 48 6 46 -6 32C-24 48 -62 44 -70 30C-80 34 -90 30 -96 22Z', '#dfe2d2', 2.4) + hair('M-70 14C-76 -6 -60 -18 -46 -12M-12 14C-18 -14 6 -30 24 -18M40 18C44 2 60 -4 70 6M-40 30C-34 18 -20 16 -12 22', .8, 1.6), 0, 0, 0, k)
blast = lambda x, y, n, g=1, seed=1: (lambda r: L(''.join(f'M{f(x+r.uniform(0,40)*g)} {f(y+i*15)}q{f(n*.3*g)} {f(r.uniform(-16,16))} {f(n*.55*g)} 0t{f(n*r.uniform(.3,.5)*g)} {f(r.uniform(-8,8))}' for i in range(6)), INK, 1.8, 'opacity=".75"'))(random.Random(seed))
def cover(x0=-1300, x1=2300, y0=-900):
    b = chart(x0, x1, y0, 720, 3) + rhumbs(450, -40, 32, 2700, .05, .26) + rhumbs(-620, 60, 16, 1200, .1, .22) + rhumbs(1520, 60, 16, 1200, .1, .22) + rose(-620, 60, 100) + rose(1520, 60, 100)
    b += put(cloud(1.15), 262, 24, 1) + put(cloud(1), 676, 14, 1) + put(cloud(1.3), -160, 40, 1) + put(cloud(1.2), 1060, 40, 1) + blast(320, 0, 210, 1, 3) + blast(-60, 10, 230, 1, 5) + blast(1160, 20, 240, 1, 7) + blast(-420, 60, 200, 1, 8)
    b += storm('jw1', 226, .9, '#c4d5bd', x0, x1, 4) + turn(ship(), 438, 246, -13, .98) + storm('jw2', 300, 1.02, SEA, x0, x1, 5)
    b += turn(dove(), 652, 232, 68, 1.05) + R(x0, 455, x1 - x0, 285, '#8fb5a6') + storm('jw3', 420, 1.1, '#8fb5a6', x0, x1, 6, low=420) + rippled(x0, x1, 446, 640, 7, 84, .5)
    b += turn(great_fish(), 452, 494, -19, 1.02) + hair('M250 420q-20 8 -34 30M664 462q24 10 34 34M300 610q40 24 90 20M560 600q46 -6 74 -34', .7, 2)
    return b + storm('jw4', 640, 1.1, SEA, x0, x1, 9, low=730) + border(690, 20, x0, x1)
def one():
    """He found a ship going to Tarshish."""
    b = chart(seed=11) + R(-900, 0, 2700, 342, SEA, x_='opacity=".45"') + rhumbs(450, 176, 32, 1900, .05, .3) + rhumbs(-420, 170, 16, 900, .1, .22) + rhumbs(1300, 170, 16, 900, .1, .22)
    b += land(coast(52, True, 12)) + land(coast(306, False, 13), wash=OCHRE) + rose(-420, 170, 72) + rose(1310, 170, 72) + ''.join(put(town(.9, (RED, OCHRE)[i % 2]), x, y, 1) for i, (x, y) in enumerate(((330, 38), (560, 40), (90, 34), (820, 38), (-160, 40), (1060, 36), (-420, 34), (1330, 40), (-700, 40), (1600, 36), (280, 336), (470, 340), (620, 336), (40, 340), (880, 338), (-300, 336), (1150, 340), (-600, 338), (1460, 336))))
    b += rippled(-900, 1800, 96, 280, 14, 92, .5) + L('M1000 214C860 250 740 250 620 214S420 170 300 190S20 250 -300 190', RED, 3, 'stroke-dasharray="2 11"') + turn(ship(crew=False, oars=False), 440, 210, 0, .58, -1) + turn(ship(crew=False, oars=False), -100, 190, 0, .4) + turn(ship(crew=False, oars=False), 1080, 160, 0, .4, -1)
    return b
def cargo():
    """They hurled the vessels that were in the ship into the sea."""
    b = chart(y1=182, seed=21) + R(-900, 0, 2700, 182, SEA, x_='opacity=".8"') + rippled(-900, 1800, 20, 60, 22, 70, .6); r = random.Random(23)
    jar = I('M-10 -52H10L8 -40C26 -30 28 4 10 34L0 48L-10 34C-28 4 -26 -30 -8 -40Z', '#c9793e', 2.4) + L('M-9 -46C-26 -44 -26 -24 -20 -16M9 -46C26 -44 26 -24 20 -16', INK, 2.4) + hair('M-20 -10Q0 -4 20 -10M-20 2Q0 8 20 2M12 14L4 34', .8, 1.5); bale = I('M-36 -22C-20 -30 24 -30 38 -20L40 20C22 30 -22 30 -38 20Z', '#e6c991', 2.4) + L('M-12 -27V27M16 -27V27M-38 0H40', INK, 1.8); chest = I('M-34 -16H34V24H-34Z', '#a9703a', 2.4) + I('M-34 -16C-30 -34 30 -34 34 -16Z', '#b9793e', 2.4) + L('M-34 2H34M-20 -26V24M20 -26V24', INK, 1.6); basket = I('M-30 -18H30L22 26H-22Z', '#d9b06a', 2.4) + hair('M-28 -8H28M-26 4H26M-24 15H24M-14 -18L-10 26M0 -18V26M14 -18L10 26', .8, 1.5)
    d = ''; fs = []
    for k, s in enumerate((jar, bale, jar, chest, basket)): e, F = used(f'jc{k}', s); d += e; fs.append(F)
    return b + d + ''.join(fs[i % 5](x, 84 + (i % 2) * 20, 1.05, 1, r.randint(-46, 46)) for i, x in enumerate(range(-868, 1840, 104))) + storm('jw5', 150, .62, '#8fb5a6', seed=25, low=300)
def two():
    """In the belly of the fish three days and three nights; the weeds were wrapped around my head."""
    b = chart(seed=31) + R(-900, 0, 2700, 342, DEEP, x_='opacity=".72"') + rippled(-900, 1800, 14, 60, 32, 80, .5); r = random.Random(33)
    b += ''.join(I(f'M{x} 350L{x+60} {f(230+r.uniform(-20,20))}L{x+96} {f(262+r.uniform(-14,14))}L{x+150} {f(188+r.uniform(-20,24))}L{x+206} {f(268+r.uniform(-14,14))}L{x+250} 350Z', '#8d8a68', 2.4) + hair(f'M{x+150} 200L{x+130} 262L{x+146} 300M{x+150} 200L{x+176} 270L{x+168} 320M{x+60} 244L{x+50} 300', .7, 1.5) for x in range(-960, 1800, 232))
    weed = lambda x, h, g: L(f'M{x} 346C{x+22*g} {346-h*.3:.0f} {x-22*g} {346-h*.6:.0f} {x+6*g} {346-h}', INK, 7) + L(f'M{x} 346C{x+22*g} {346-h*.3:.0f} {x-22*g} {346-h*.6:.0f} {x+6*g} {346-h}', '#4f7048', 4) + ''.join(I(f'M{f(x+10*g*math.sin(t*5))} {f(346-h*t)}q{16*s} -4 {24*s} -20q{-20*s} 0 {-24*s} 20Z', '#6f8748', 1.4) for t in (.2, .36, .52, .68, .84) for s in (-1, 1))
    b += ''.join(weed(x + r.randint(-10, 10), r.randint(120, 250), r.choice((1, -1))) for x in range(-880, 1800, 94) if not 240 < x < 660)
    man = I('M-46 0C-54 -18 -46 -46 -20 -52C4 -56 20 -44 26 -26L52 -10C56 -4 54 0 46 0Z', '#f6ecd2', 2) + hair('M-38 -4C-42 -24 -34 -40 -18 -46M-24 -2C-28 -20 -20 -36 -4 -42M-8 -2C-8 -16 -4 -26 8 -34M-44 -12Q-20 -6 10 -10', .7, 1.3) + L('M-46 -20Q-24 -14 -6 -50', RED, 4) + C(36, -36, 13, '#a8764a', 2, INK) + I('M22 -34C20 -50 34 -56 46 -48C50 -44 50 -40 48 -38C40 -44 34 -38 34 -28C28 -24 22 -28 22 -34Z', '#6b4a2c', 1.8) + I('M10 -40C18 -30 32 -22 50 -24L56 -30C60 -26 58 -18 52 -14C36 -8 14 -16 2 -28Z', '#f6ecd2', 2) + C(55, -26, 4.5, '#a8764a', 1.6, INK)
    man += ''.join(L(d, INK, 5) + L(d, '#6f8748', 2.8) for d in ('M20 -40C30 -56 46 -54 50 -42C40 -36 28 -36 20 -40C8 -44 -4 -58 -26 -56C-44 -54 -56 -40 -66 -44', 'M22 -46C32 -58 46 -58 49 -46M24 -34C6 -40 -14 -70 -40 -66')) + ''.join(turn(I('M0 0C5 -7 13 -8 18 -4C14 3 6 4 0 0Z', '#6f8748', 1.2), x, y, a) for x, y, a in ((-10, -54, -80), (-26, -56, 200), (-46, -50, -110), (-58, -42, 150), (-24, -66, -60), (-40, -66, 170), (6, -47, -60)))
    b += turn(great_fish(), 436, 172, 4, .92) + f'<ellipse cx="388" cy="172" rx="92" ry="50" fill="#2b1a10" stroke="{INK}" stroke-width="3"/>' + f'<ellipse cx="388" cy="172" rx="84" ry="43" fill="none" stroke="{OCHRE}" stroke-width="1.600" stroke-dasharray="3 6"/>' + put(man, 384, 204, .98) + turn(great_fish(), -190, 190, -6, .7) + turn(great_fish(), 1080, 170, 6, .7, -1)
    return b + ''.join(weed(x, h, g) for x, h, g in ((262, 120, 1), (296, 80, -1), (560, 90, 1), (604, 150, -1), (640, 110, 1)))
def three():
    """Let man and beast be covered with sackcloth."""
    b = chart(seed=41) + rhumbs(450, -30, 32, 1900, .05, .2) + I('M-910 232C-500 214 0 236 450 226S1400 236 1810 224V350H-910Z', '#ead3a0', 2.4) + ''.join(put(city(), x, 232, 1) for x in (450, -250, 1150)) + ''.join(put(town(1.2), x, 236, 1) for x in (100, 800, -600, 1500, -820, 1700))
    s, S_ = used('js0', sack((160, 160))); t, S2 = used('js1', sack((14, 14))); q, S3 = used('js2', sack((168, 30))); w, S4 = used('js3', bowed(robe=SACK, cloth='#77593a', skin='#a8764a', w=2, e=INK, fold=INK)); o, O_ = used('js4', beast(0)); h, H_ = used('js5', beast(1)); b += s + t + q + w + o + h
    for i, x in enumerate(range(-870, 1800, 84)): b += (S_, S2, S3)[i % 3](x + (i % 2) * 8, 286, .62) if not 380 < x < 600 else ''
    b += I('M386 330C402 296 440 282 474 288C512 284 548 304 560 332Z', ASH, 2.4) + hair('M412 320q14 -12 30 -8M450 306q20 -8 40 2M480 322q18 -10 40 -4M430 334q30 -8 60 0', .7, 1.4)
    b += turn(I('M-32 0C-40 -18 -32 -46 -20 -58H20C32 -46 40 -18 32 0Z', SACK, 2.2) + hair('M-20 -44L10 -12M-26 -26L-4 -6M20 -44L-10 -12M26 -26L4 -6', .6) + C(0, -68, 12, '#a8764a', 2, INK) + I('M-12 -66C-14 -84 14 -84 12 -66C8 -58 -8 -58 -12 -66Z', '#3a2415', 1.8) + I('M-12 -76L-15 -94L-6 -86L0 -98L6 -86L15 -94L12 -76Z', OCHRE, 1.8), 474, 306, 0, 1.06)
    return b + ''.join(O_(x, 336, .82, g) for x, g in ((318, 1), (-60, 1), (-420, -1), (930, -1), (1320, 1), (1660, -1), (-760, 1))) + ''.join(H_(x, 338, .9, g) for x, g in ((612, -1), (672, -1), (216, 1), (130, 1), (780, 1), (-190, -1), (-280, 1), (1080, -1), (1180, 1), (-560, 1), (-640, -1), (1480, 1), (1560, -1)))
def days():
    """Yet forty days."""
    b = chart(y1=182, seed=51) + border(8, 14) + border(160, 14); s = ''.join(B((RED, OCHRE)[i % 2], f'M0 -34L6 -17H-6Z', 1.2, INK, f'transform="rotate({i*30})"') for i in range(12)) + C(0, 0, 18, '#f0c860', 2.2, INK) + C(0, 0, 11, 'none', 1.2, INK); d, S_ = used('jd', s)
    return b + d + ''.join(S_(x, 91, 1) for x in range(-895, 1830, 78)) + hair(''.join(f'M{x+39} 40V142' for x in range(-895, 1830, 78)), .5, 1.2)
def four():
    """And it struck the plant, and it dried up."""
    b = chart(seed=61) + rhumbs(610, 70, 32, 1900, .05, .3) + ''.join(B((RED, OCHRE)[i % 2], 'M0 -84L11 -46H-11Z', 1.4, INK, f'transform="translate(610 74) rotate({i*22.5})"') for i in range(16)) + C(610, 74, 46, '#f0c860', 2.6, INK) + C(610, 74, 34, 'none', 1.4, INK)
    b += put(city(), -260, 262, .8) + put(town(1.3), 60, 262, 1) + put(town(1.3), -640, 262, 1) + put(town(1.3), 1060, 262, 1) + put(town(1.1), 1400, 262, 1) + I('M-910 262C-500 246 100 268 450 256S1400 270 1810 254V350H-910Z', '#ead3a0', 2.6) + hair(''.join(f'M{x} {y}h26' for x, y in ((x + (j * 37) % 60, 280 + j * 18) for j in range(4) for x in range(-880, 1800, 120))), .5, 1.4)
    b += blast(1000, 130, 210, -1, 5) + blast(760, 150, 180, -1, 6)
    b += L('M300 296V150M470 296V160M286 158L486 152', INK, 9) + L('M300 296V150M470 296V160M286 158L486 152', '#9b6a3c', 5) + I('M272 158L300 128H470L500 154L486 164L462 156L440 168L412 156L384 168L356 156L330 168L302 156Z', '#cdb06c', 2.4) + hair('M306 134L298 150M330 132L326 154M356 132V150M384 132V156M412 132V150M440 132L444 156M464 134L474 150', .7, 1.5)
    leaf = lambda x, y, a, k=1: turn(I('M0 0C10 -20 34 -26 52 -14C44 8 20 14 0 0Z', '#a58a4c', 1.8) + hair('M2 0Q24 -10 48 -13', .8), x, y, a, k)
    b += L('M522 300C530 250 496 214 508 170C516 136 470 118 420 122', INK, 9) + L('M522 300C530 250 496 214 508 170C516 136 470 118 420 122', '#8c7440', 5) + ''.join(leaf(x, y, a, k) for x, y, a, k in ((520, 262, 66, .9), (508, 226, 118, .9), (504, 190, 40, .9), (508, 158, 96, 1), (490, 134, 70, .9), (456, 122, 100, 1), (424, 122, 124, .9))) + L('M528 292q12 -10 22 0t22 0t18 -6', INK, 12) + L('M528 292q12 -10 22 0t22 0t18 -6', '#d8e09a', 8) + C(590, 286, 1.8, INK)
    return b + turn(I('M-32 0C-40 -18 -32 -46 -20 -58H20C32 -46 40 -18 32 0Z', '#f6ecd2', 2.2) + L('M-34 -14Q0 -4 34 -14', RED, 5) + hair('M-14 -50Q-20 -26 -18 -4M14 -50Q20 -26 18 -4', .7) + C(0, -66, 12, '#a8764a', 2, INK) + I('M-13 -64C-14 -82 14 -82 13 -64C14 -56 16 -50 16 -46Q0 -40 -16 -46C-16 -50 -14 -56 -13 -64Z', '#d9b06a', 1.8), 386, 306, 0, 1.24)
