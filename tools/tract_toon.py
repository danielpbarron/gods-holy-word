"""The drawings of the tract design "Cartoon town" (tools/tracts.py, and its QR code in tools/tract_codes.py): Hollywood in 1947: a tunnel of grey brick that opens
on a loud cartoon town, a studio's lot, pots of ink and paint, pianos and safes that fall from the sky, and a barrel of green stuff that dissolves whatever goes
in, which stands for the lake of fire (Revelation 20:15). Our own drawings, with nothing taken from any film, and no cartoon characters."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, SKY, SUN, GRASS, PINK, RED, BLUE, PURP, CREAM, GREY, DGREY, LGREY, BROWN, GREEN, LIME = '#1a1426', '#5fd0ff', '#ffd52e', '#5fd048', '#ff7ab8', '#ee3338', '#2f6df0', '#9a4fe0', '#fff6dc', '#77747c', '#45424c', '#a5a2a8', '#8a5226', '#35b83a', '#b4f53c'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=5, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=5: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('ts', ((0, '#38b8f8', 1), (1, '#c4f0ff', 1))) + G('tn', ((0, '#2c2a34', 1), (1, '#6c6972', 1)))
tile = lambda s: ''.join(f'<g transform="translate({o} 0)">{s}</g>' for o in (0, -900, 900))
def house(c, k, h=150, w=96, a=0):
    """A cartoon house that leans and swells; stands on 0,0."""
    b = B(c, f'M{-w*.5:.0f} 0C{-w*.72:.0f} {-h*.4:.0f} {-w*.4:.0f} {-h*.6:.0f} {-w*.56:.0f} {-h}H{w*.56:.0f}C{w*.4:.0f} {-h*.6:.0f} {w*.72:.0f} {-h*.4:.0f} {w*.5:.0f} 0Z') + B(k, f'M{-w*.72:.0f} {-h+4}Q{-w*.2:.0f} {-h-20} {w*.06:.0f} {-h-w*.86:.0f}Q{w*.3:.0f} {-h-24} {w*.72:.0f} {-h+4}Q0 {-h+18} {-w*.72:.0f} {-h+4}Z')
    b += ''.join(Q(x - 11, y, 22, 28, SUN, 10, 4) + L(f'M{x} {y+2}v24M{x-10} {y+14}h20', INK, 2.500) for x in (-w * .22, w * .22) for y in ((-h * .86, -h * .54) if h > 120 else (-h * .8,))) + B(INK, f'M-13 0V-24Q-13 -40 0 -40T13 -24V0Z', 0) + C(7, -18, 2.500, SUN)
    return f'<g transform="rotate({a})">{b}</g>'
def tree(c=GRASS): return L('M0 0Q-8 -24 2 -50', INK, 17) + L('M0 0Q-8 -24 2 -50', BROWN, 9) + B(c, 'M0 -44C-30 -34 -56 -56 -42 -78C-56 -104 -26 -126 -6 -114C12 -134 46 -118 42 -92C62 -72 38 -36 0 -44Z') + L('M-26 -88Q-22 -102 -8 -102', CREAM, 5)
def flower(c=PINK): return L('M0 0Q6 -16 0 -34', GREEN, 6) + ''.join(C(9 * math.cos(a), -40 + 9 * math.sin(a), 7, c, 2.500) for a in (i * math.tau / 5 for i in range(5))) + C(0, -40, 5, SUN, 2)
def sun(r=44): return ''.join(B(SUN, f'M{f(r*1.12*math.cos(a-.12))} {f(r*1.12*math.sin(a-.12))}L{f(r*1.6*math.cos(a))} {f(r*1.6*math.sin(a))}L{f(r*1.12*math.cos(a+.12))} {f(r*1.12*math.sin(a+.12))}Z', 4) for a in (i * math.tau / 12 for i in range(12))) + C(0, 0, r, SUN, 5)
cloud = lambda: B(CREAM, 'M-50 14C-76 12 -72 -18 -46 -16C-44 -42 -6 -44 2 -24C22 -42 54 -26 48 -8C70 -4 66 16 46 14Z', 4)
def town(x0=-900, x1=1800, y=300, seed=1, k=1):
    """The cartoon town: hills, houses, trees; stands on y."""
    q = random.Random(seed); b = ''.join(B(c, f'M{x-200} {y+4}Q{x} {y-h} {x+200} {y+4}Z') for c, st, h, o in (('#8be06a', 260, 190, 0), (GRASS, 230, 110, 90)) for x in range(x0 + o - 200, x1 + 260, st)); C_ = ((PINK, PURP), (SUN, RED), (BLUE, SUN), (RED, BLUE), (PURP, LIME), (CREAM, RED), (LIME, PINK)); i = seed
    for x in range(x0 + 20, x1 + 60, int(112 * k)): b += put(house(*C_[i % 7], q.choice((104, 140, 176)), 88, q.randint(-7, 7)), x, y, k) if i % 4 != 3 else put(tree('#38a83a'), x, y, 1.15 * k); i += 1
    return b + R(x0 - 400, y - 3, x1 - x0 + 800, 5, INK) + R(x0 - 400, y, x1 - x0 + 800, 400, GRASS) + ''.join(put(flower((PINK, CREAM, RED)[j % 3]), x, y + 26, .8) for j, x in enumerate(range(x0 + 60, x1, 74)))
def brick(x0, y0, w, h, c=GREY, k=DGREY, bw=54, bh=22):
    q = random.Random(int(w + h)); return R(x0, y0, w, h, k) + ''.join(R(max(x0, x + (j % 2) * bw / 2 + 2), y0 + j * bh + 2, bw - 4, bh - 4, q.choice((c, c, '#6a6770', '#837f88') if c == GREY else (c, c, c, '#474454'))) for j in range(int(h // bh) + 1) for x in range(int(x0 - bw / 2), int(x0 + w), bw))
def piano():
    """An upright piano, 190 wide; middle at 0,0."""
    return Q(-95, -84, 190, 158, '#a5521f', 5, 6) + Q(-82, -70, 74, 62, '#8a3f14', 4, 4) + Q(8, -70, 74, 62, '#8a3f14', 4, 4) + Q(-106, 2, 212, 26, CREAM, 3, 5) + ''.join(L(f'M{x} 4V26', INK, 2) for x in range(-94, 104, 12)) + ''.join(R(x, 4, 7, 14, INK) for i, x in enumerate(range(-86, 96, 12)) if i % 7 not in (2, 6)) + Q(-100, 28, 200, 12, '#8a3f14', 2, 4) + ''.join(Q(x, 40, 16, 42, '#a5521f', 2, 4) for x in (-94, 78)) + Q(-18, 62, 36, 8, SUN, 3, 3) + Q(-104, -94, 208, 14, '#c46a30', 4, 5)
def safe(): return Q(-62, -62, 124, 118, '#5a6a82', 8, 6) + Q(-46, -46, 92, 86, '#7488a4', 5, 5) + C(-8, -4, 20, CREAM, 5) + ''.join(L(f'M{f(-8+13*math.cos(a))} {f(-4+13*math.sin(a))}L{f(-8+17*math.cos(a))} {f(-4+17*math.sin(a))}', INK, 2.500) for a in (i * math.tau / 8 for i in range(8))) + L('M-8 -4L-2 -14', RED, 4) + L('M24 -18V12M16 -3H32', INK, 9) + L('M24 -18V12M16 -3H32', SUN, 4) + ''.join(Q(x, 56, 20, 12, DGREY, 2, 4) for x in (-52, 32))
def anvil(): return B('#4a4d5c', 'M-64 -34H46V-14Q30 -6 18 -6V14H40V34H-40V14H-18V-6Q-50 -6 -64 -34Z', 6) + L('M-44 -24H34', '#8d92a6', 5)
def pot(c, w=1): return Q(-34, -46, 68, 60, CREAM, 7, 5) + B(c, 'M-38 -54H38V-30Q30 -16 24 -30Q18 -4 8 -26Q0 -14 -8 -30Q-20 -10 -26 -30H-38Z', 4) + f'<ellipse cx="0" cy="-54" rx="38" ry="9" fill="{c}" stroke="{INK}" stroke-width="5"/>'
def brush(c): return L('M0 0L62 -100', INK, 17) + L('M0 0L62 -100', SUN, 8) + B('#c9ced8', 'M-10 2L10 14L0 34L-20 22Z', 4) + B(c, 'M-22 20L2 34C-6 56 -26 62 -44 70C-42 50 -38 34 -22 20Z', 4)
def barrel():
    """The barrel of green stuff, open and boiling; stands on 0,0."""
    b = B('#6d6a76', 'M-78 -128C-90 -80 -90 -44 -78 0H78C90 -44 90 -80 78 -128Z', 6) + ''.join(L(f'M{-84+a} {y}Q0 {y+15} {84-a} {y}', INK, 15) + L(f'M{-84+a} {y}Q0 {y+15} {84-a} {y}', '#a5a2b0', 6) for y, a in ((-98, 0), (-34, 0))) + ''.join(L(f'M{x} -124C{x*1.1:.0f} -80 {x*1.1:.0f} -44 {x} 0', '#55525e', 3) for x in (-44, 0, 44))
    b += f'<ellipse cx="0" cy="-128" rx="80" ry="20" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>' + B(LIME, 'M-60 -130C-70 -160 -40 -170 -30 -152C-26 -186 10 -186 14 -156C30 -176 62 -164 54 -132Q0 -112 -60 -130Z') + ''.join(C(x, y, r, LIME, 4) for x, y, r in ((-44, -192, 9), (4, -212, 12), (44, -196, 7), (24, -240, 7), (-22, -232, 6)))
    return b + B(LIME, 'M-74 -118C-70 -96 -72 -70 -62 -70C-52 -72 -56 -92 -48 -92C-40 -92 -44 -52 -32 -52C-20 -54 -28 -94 -18 -110Q-50 -108 -74 -118Z', 4)
def tunnel():
    """The grey tunnel, open on the cartoon town; 340 high."""
    b = R(-900, 0, 2700, 342, DGREY) + brick(-900, 0, 2700, 342)
    for i, x in enumerate((450, -450, 1350)): b += f'<clipPath id="tu{i}"><path d="M{x-232} 344V186A232 172 0 0 1 {x+232} 186V344Z"/></clipPath><g clip-path="url(#tu{i})"><rect x="{x-240}" y="0" width="480" height="344" fill="url(#ts)"/>{put(sun(30), x+126, 88)}{put(cloud(), x-110, 90, .9)}<g transform="translate({x-450} 0)">{town(150, 720, 280, 2, .9)}</g>{B(CREAM, f"M{x-26} 280H{x+26}L{x+130} 350H{x-130}Z")}</g>' + ''.join(B(LGREY if k % 2 else '#8c8992', f'M{f(x-232*math.cos(k*math.pi/15))} {f(186-172*math.sin(k*math.pi/15))}L{f(x-262*math.cos(k*math.pi/15))} {f(186-200*math.sin(k*math.pi/15))}L{f(x-262*math.cos((k+1)*math.pi/15))} {f(186-200*math.sin((k+1)*math.pi/15))}L{f(x-232*math.cos((k+1)*math.pi/15))} {f(186-172*math.sin((k+1)*math.pi/15))}Z', 4) for k in range(15)) + ''.join(Q(x + d, y, 30, 40, LGREY if (y // 40) % 2 else '#8c8992', 0, 4) for d in (-262, 232) for y in range(186, 340, 40))
    return b
def lot():
    """The studio's lot in grey 1947; 340 high."""
    b = R(-900, 0, 2700, 342, '#c9c0ae') + ''.join(B('#a89f90', f'M{x} 210Q{x+160} {y} {x+330} 210Z', 0) for x, y in ((-900, 110), (-660, 60), (-380, 110), (-80, 70), (220, 116), (500, 64), (800, 110), (1100, 70), (1400, 110), (1650, 70))) + R(-900, 296, 2700, 46, '#8d8578') + L('M-900 296H1800', INK, 5)
    return b + tile(''.join(B(c, f'M{x} 296V150Q{x+110} 74 {x+220} 150V296Z') + Q(x + 60, 184, 100, 112, k, 0, 5) + L(f'M{x+110} 184V296M{x+68} 200H{x+152}', INK, 3) + Q(x + 90, 122, 40, 34, CREAM, 0, 4) + C(x + 110, 139, 9, RED, 3) for x, c, k in ((20, '#8f8a86', '#6b6664'), (340, '#a49a8c', '#77706a'), (660, '#8f8a86', '#6b6664'))) + put(anvil(), 292, 262, .9) + put(L('M0 0L-34 92M0 0L34 92M0 0V84', INK, 7) + Q(-40, -46, 66, 44, DGREY, 6, 5) + B(DGREY, 'M26 -34L50 -44V-2L26 -12Z') + C(-24, -60, 18, LGREY, 5) + C(14, -60, 18, LGREY, 5) + C(-24, -60, 4, INK) + C(14, -60, 4, INK), 602, 224, .92))
def falling():
    """Pianos, safes and anvils coming down on the town; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ts)') + ''.join(put(cloud(), x, y, 1) for x, y in ((90, 60), (700, 40), (-300, 60), (-640, 40), (1080, 60), (1500, 50))) + town(-900, 1800, 326, 3, .62)
    q = ((450, 122, -12, piano), (170, 104, 14, safe), (736, 112, -16, safe), (300, 60, 20, anvil), (610, 54, -18, anvil), (30, 170, -10, anvil), (870, 180, 10, anvil))
    return b + tile(''.join(L(f'M{x-30} {y-92}v-44M{x} {y-100}v-56M{x+30} {y-92}v-44', CREAM, 6) + f'<g transform="translate({x} {y}) rotate({a}) scale(.86)">{g()}</g>' for x, y, a, g in q))
def dip():
    """The barrel of green stuff, and what it does; 340 high."""
    b = brick(-900, 0, 2700, 342, '#3a3745', '#25222f') + tile(f'<ellipse cx="450" cy="320" rx="420" ry="34" fill="{GREEN}" stroke="{INK}" stroke-width="6"/><ellipse cx="450" cy="316" rx="370" ry="22" fill="{LIME}"/>' + ''.join(C(x, y, r, GREEN, 4) for x, y, r in ((120, 314, 10), (330, 330, 7), (600, 328, 9), (780, 316, 7))) + put(barrel(), 450, 314, 1.12) + ''.join(L(f'M{x} {y}q-14 -16 0 -32t0 -32t0 -28', LIME, 7, 'opacity=".55"') for x, y in ((150, 280), (236, 270), (690, 270), (770, 284))) + f'<svg x="60" y="180" width="780" height="138" viewBox="60 180 780 138"><g transform="translate(226 292) rotate(20) scale(.62)">{piano()}</g><g transform="translate(690 288) rotate(-18) scale(.8)">{safe()}</g></svg>' + L('M150 318H306M636 318H748', INK, 5) + L('M160 325H296M646 325H738', CREAM, 3))
    return b
def paints(): return R(-900, 0, 2700, 182, '#e9d2a2') + Q(-910, 152, 2720, 40, BROWN, 0, 6) + ''.join(put(pot((RED, BLUE, SUN, GREEN, PINK, PURP)[i % 6]), x, 136, 1.18) + (f'<g transform="translate({x+74} 82) scale(.86)">{brush((BLUE, SUN, GREEN, PINK, PURP, RED)[i%6])}</g>' if i % 2 else '') for i, x in enumerate(range(-880, 1850, 130)))
def street(): return R(-900, 0, 2700, 182, 'url(#ts)') + ''.join(put(cloud(), x, 40, .8) for x in range(-800, 1800, 330)) + town(-900, 1800, 158, 5, .66)
