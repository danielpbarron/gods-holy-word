"""The drawings of the tract design "The coin" (tools/tracts.py, and its QR code in tools/tract_codes.py): west Texas in 1980: an empty plain, a wire fence, a
windmill, a storm a long way off, a motel's sign at dusk, a gas station's counter, and a coin that falls as Yehvah decides (Proverbs 16:33). Our own drawings,
with nothing taken from any film; nobody in them, and nothing bloody."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, DUST, TAN, RUST, SKY, PALE, SIL, SHAD, DUSK, GLOW = '#1d1512', '#c98f52', '#e3bd84', '#a8431c', '#e8a35a', '#f6e2bd', '#d9d3c4', '#7a4a26', '#33283a', '#ffc65c'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=0, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
DEFS = G('cs', ((0, '#d9642a', 1), (.55, '#f0a24e', 1), (1, '#fbdc9c', 1))) + G('cd', ((0, '#2a2038', 1), (.7, '#8c3c34', 1), (1, '#e07a34', 1))) + G('cc', ((0, '#f4efe2', 1), (1, '#aaa292', 1))) + G('cw', ((0, '#6d6a72', 1), (1, '#d8a868', 1)))
def coin(r=200):
    """A silver coin with our own star on it; middle at 0,0."""
    k = r / 200; b = C(0, 0, 200, INK) + C(0, 0, 193, 'url(#cc)') + ''.join(L(f'M{f(184*math.cos(a))} {f(184*math.sin(a))}L{f(191*math.cos(a))} {f(191*math.sin(a))}', '#6b6456', 3) for a in (i * math.tau / 90 for i in range(90))) + C(0, 0, 178, '#c9c2b2', 4, '#6b6456') + C(0, 0, 168, '#dcd6c8')
    pts = lambda R1, R2, o=0: 'M' + 'L'.join(f'{f((R1 if i%2==0 else R2)*math.sin(i*math.pi/5+o))} {f(-(R1 if i%2==0 else R2)*math.cos(i*math.pi/5+o))}' for i in range(10)) + 'Z'
    b += B('#8a8272', pts(116, 46), 5, '#6b6456') + ''.join(B('#f7f3e8' if i % 2 else '#b9b1a0', f'M0 0L{f(116*math.sin(i//2*math.tau/5))} {f(-116*math.cos(i//2*math.tau/5))}L{f(46*math.sin(i//2*math.tau/5+(math.pi/5 if i%2 else -math.pi/5)))} {f(-46*math.cos(i//2*math.tau/5+(math.pi/5 if i%2 else -math.pi/5)))}Z') for i in range(10))
    b += ''.join(C(146 * math.cos(a), 146 * math.sin(a), 6, '#8a8272') for a in (i * math.tau / 30 for i in range(30)))
    return f'<g transform="scale({f(k)})">{b}</g>'
def mill(c=INK, h=230):
    """A wind pump; stands on 0,0."""
    b = L(f'M-34 0L-7 {-h}M34 0L7 {-h}' + ''.join(f'M{f(-34+27*t)} {f(-h*t)}H{f(34-27*t)}L{f(-34+27*(t+.2))} {f(-h*(t+.2))}M{f(-34+27*t)} {f(-h*t)}L{f(34-27*(t+.2))} {f(-h*(t+.2))}' for t in (.02, .22, .42, .62)), c, 4)
    b += f'<g transform="translate(0 {-h-4})">' + ''.join(f'<path fill="{c}" d="M-4 -12L-10 -52H8L3 -12Z" transform="rotate({i*30})"/>' for i in range(12)) + f'<circle r="34" fill="none" stroke="{c}" stroke-width="3"/>' + C(0, 0, 7, c) + L('M0 0H56', c, 4) + B(c, 'M54 -2L92 -20V18Z') + '</g>'
    return b + B(c, 'M44 -26H112V0H44Z')
def fence(y=300, h=62, x0=-900, x1=1800, c=INK, step=150):
    b = ''.join(L(f'M{x} {y+4}V{y-h}', c, 8) for x in range(x0 + 30, x1, step))
    for k in (.16, .5, .84): b += ''.join(L(f'M{x} {f(y-h*k)}q{step/2} 7 {step} 0', c, 2) + ''.join(L(f'M{f(x+step*t-4)} {f(y-h*k+6*4*t*(1-t)*.6-4)}l8 8m-8 0l8 -8', c, 2) for t in (.2, .4, .6, .8)) for x in range(x0 + 30 - step, x1, step))
    return b
def brush(seed, n, y, h=40, x0=-900, x1=1800, c=SHAD):
    q = random.Random(seed); b = ''
    for _ in range(n): x, t, s = q.randint(x0, x1), q.randint(0, h), 0; s = 5 + t * .34; b += L(''.join(f'M{x} {y+t}l{f(s*dx)} {f(-s*1.3)}' for dx in (-1, -.5, 0, .5, 1)), c, 2.500)
    return b
def yucca(c=INK): return ''.join(B(c, f'M-5 0L{f(62*math.sin(a))} {f(-62*math.cos(a))}L5 0Z') for a in (math.radians(d) for d in range(-80, 81, 16))) + L('M0 -20V-132', c, 5) + ''.join(C(x, y, 6, c) for x, y in ((-7, -110), (8, -118), (-6, -126), (6, -134), (0, -144), (-9, -96), (9, -102)))
def mesa(): return B('#b4602c', 'M-900 214L-760 210L-730 176H-560L-530 206L-200 214L60 208L84 182H190L214 206L560 212L700 206L730 168H930L960 204L1300 212L1330 180H1500L1530 206L1800 212V260H-900Z')
def plain():
    """The plain with the windmill and the fence; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#cs)') + C(260, 128, 44, '#fff0c4') + mesa() + B(DUST, 'M-900 226Q0 210 900 224T1800 222V342H-900Z') + brush(3, 160, 238, 90) + ''.join(put(mill(), x, 268, .86) for x in (470, -520, 1420))
    return b + fence(332, 66) + put(yucca(), 330, 336, .8) + put(yucca(), 690, 338, .9) + put(yucca(), -200, 336, .9) + put(yucca(), 1130, 336, .9)
def storm():
    """A storm a long way off across the plain, with the road going to it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#cw)')
    b += B('#3c3a44', 'M-900 0H1800V60Q1500 92 1200 70T800 96T360 104T-60 78T-500 84T-900 60Z') + ''.join(B('#3c3a44', f'M{x} 80H{x+w}L{x+w-70} 214H{x-74}Z').replace('/>', ' opacity=".55"/>') for x, w in ((380, 210), (-420, 180), (1240, 220))) + L('M470 100L452 138L474 142L444 212M560 100L574 150L556 154L570 212M-330 88L-350 140L-330 144L-352 212M1360 80L1340 140L1362 146L1338 212', '#ffe9b0', 4)
    b += B('#9a6234', 'M-900 214Q0 206 900 212T1800 210V342H-900Z') + brush(9, 130, 230, 100, c='#5c3a20') + B('#4a3c38', 'M446 212H454L640 342H260Z') + ''.join(B(GLOW, f'M{f(450-w)} {y}H{f(450+w)}L{f(450+w*1.3)} {y+h}H{f(450-w*1.3)}Z') for y, h, w in ((222, 7, .7), (238, 11, 1.4), (260, 17, 2.600), (290, 26, 4.500), (330, 30, 7)))
    for i in range(16):
        t = (i / 15) ** 1.8; b += ''.join(L(f'M{f(450+d*(12+t*500))} {f(213+t*40)}V{f(206-t*150)}M{f(450+d*(12+t*500)-2-t*32)} {f(207-t*147)}h{f(4+t*64)}m{f(-2-t*54)} {f(1+t*17)}h{f(2+t*44)}', INK, 1 + t * 6) for d in (1, -1))
    return b
def motel():
    """A motel's sign at dusk, with no words on it; 340 high."""
    q = random.Random(4); b = R(-900, 0, 2700, 342, 'url(#cd)') + ''.join(C(q.randint(-890, 1790), q.randint(4, 150), q.choice((1.500, 2, 2.500)), PALE) for _ in range(90)) + B('#241a22', 'M-900 270H1800V342H-900Z')
    for o in (0, -900, 900):
        b += f'<g transform="translate({o} 0)">' + B('#4a2c2c', 'M500 190H880V286H500Z', 4) + B('#6e3a30', 'M486 178H894V194H486Z', 4) + ''.join(B('#2a1c22', f'M{x} 214H{x+30}V286H{x}Z', 3) + B(GLOW if x in (516, 706) else '#3a2a34', f'M{x+40} 218H{x+82}V250H{x+40}Z', 3) + C(x + 36, 206, 4, GLOW) for x in (516, 611, 706, 801))
        b += L('M330 290V60M420 290V150', INK, 12) + B(RUST, 'M262 50H470V130H262Z', 5) + B('#7e2c14', 'M276 62H456V118H276Z', 3) + B(GLOW, 'M366 66l7 15l17 2l-13 11l4 17l-15 -9l-15 9l4 -17l-13 -11l17 -2Z') + ''.join(C(x, 90, 6, GLOW) for x in (296, 316, 416, 436)) + B(PALE, 'M300 140H440V172H300Z', 4) + B(GLOW, 'M470 50L500 40V120L540 120L486 186L432 150L470 142Z', 5) + ''.join(C(x, y, 4, RUST) for x, y in ((486, 60), (486, 82), (486, 104), (486, 126), (486, 148), (486, 166)))
        b += B('#9a8878', 'M96 288V262L120 256L140 232H214L238 256L270 262V288Z', 4) + B('#33283a', 'M132 256L146 238H174V256ZM182 256V238H210L226 256Z', 3) + C(130, 290, 15, INK) + C(130, 290, 6, SIL) + C(236, 290, 15, INK) + C(236, 290, 6, SIL) + B(GLOW, 'M268 268h6v10h-6Z') + '</g>'
    return b
def counter():
    """A gas station's counter with the coin on it; 340 high."""
    b = R(-900, 0, 2700, 342, '#b98a55') + ''.join(R(x, 0, 3, 230, '#a87a47') for x in range(-900, 1800, 44)) + ''.join(B('#f0a24e', f'M{x} 26H{x+230}V176H{x}Z', 8) + B(DUST, f'M{x+4} 136H{x+226}V172H{x+4}Z') + L(f'M{x+115} 26V176', INK, 7) + put(mill(INK, 90), x + 60, 140, .8) for x in (-60, -760, 740, 1440))
    b += L('M-900 66H-790M-500 66H-90M200 66H700M1000 66H1400', INK, 7) + ''.join(B(c, f'M{x-13} 62V34C{x-13} 26 {x-6} 24 {x-6} 14H{x+6}C{x+6} 24 {x+13} 26 {x+13} 34V62Z', 3) for i, x in enumerate([*range(220, 700, 34), *range(-480, -100, 34), *range(1020, 1400, 34)]) for c in ((RUST, PALE, '#7a8c78', GLOW)[i % 4],))
    b += B('#6b3a1c', 'M-910 236H1810V350H-910Z', 6) + B('#8a5028', 'M-910 224H1810V250H-910Z', 6)
    for o in (0, -900, 900): b += f'<g transform="translate({o} 0)">' + B('#8c8478', 'M560 224V150L584 120H676L700 150V224Z', 5) + B('#4a443c', 'M588 128H672V148H588Z', 3) + ''.join(C(x, y, 7, PALE, 2) for y in (168, 188, 208) for x in (586, 608, 630, 652, 674)) + B('#f3e8d0', 'M196 224L204 136H276L284 224Z', 4).replace('/>', ' fill-opacity=".6"/>') + B(RUST, 'M196 122H284V138H196Z', 4) + ''.join(C(x, y, 11, c, 2) for x, y, c in ((216, 210, RUST), (240, 212, GLOW), (264, 210, RUST), (226, 190, GLOW), (252, 190, RUST), (238, 170, GLOW))) + f'<ellipse cx="420" cy="238" rx="66" ry="9" fill="#5c2f14"/>' + put(coin(76), 420, 162) + '</g>'
    return b
def tosses():
    """The coin turning over as it falls; 180 high."""
    b = R(-900, 0, 2700, 182, RUST) + R(-900, 0, 2700, 8, INK) + R(-900, 174, 2700, 8, INK)
    for i, x in enumerate(range(-870, 1800, 132)): s = (1, .72, .3, .06, .3, .72)[i % 6]; b += f'<g transform="translate({x} 91) rotate(-12)">' + f'<g transform="scale({s} 1)">{coin(60)}</g>' + '</g>'
    return b
def wire(): return R(-900, 0, 2700, 182, TAN) + B(DUST, 'M-900 134Q0 122 900 132T1800 130V182H-900Z') + brush(12, 90, 142, 40) + fence(176, 132, step=180)
