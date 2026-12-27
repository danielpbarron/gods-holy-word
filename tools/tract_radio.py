"""The drawings of the tract design "Old radio" (tools/tracts.py, and its QR code in tools/tract_codes.py): Mississippi in the 1930s in sepia and gold: a radio
tower, a microphone, a record, a handcar on the rails, fields of cotton, and at the end the valley under water (Luke 17:26-27). Our own drawings, with nothing
taken from any film; nobody in them, and no baptism (the water is judgment here)."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, GOLD, HAY, CREAM, BROWN, RUST, OLIVE, SEPIA, DARK, WATER = '#2a1a0c', '#d99a24', '#e9c166', '#f8ebc8', '#8a5a26', '#a23c1c', '#80803a', '#c79a56', '#4a2f16', '#8d8a5c'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('os', ((0, '#e2a640', 1), (.6, '#f3d08a', 1), (1, '#fbeccb', 1))) + G('ow', ((0, '#5a4a30', 1), (1, '#b09a62', 1))) + G('wd', ((0, '#9a6428', 1), (1, '#6b3f16', 1)))
def tower(h=300, w=2):
    """A radio tower with its waves; stands on 0,0."""
    b = ''.join(f'<path fill="none" stroke="{RUST}" stroke-width="7" stroke-linecap="round" d="M{f(d*r*.72)} {f(-h-r*.6)}Q{f(d*r*1.12)} {-h} {f(d*r*.72)} {f(-h+r*.6)}"/>' for d in (1, -1) for r in (34, 62, 90)[:w + 1])
    n = 8; X = lambda t: 42 * (1 - t) + 4
    return b + L(f'M{-X(0)} 0L{-X(1)} {-h}M{X(0)} 0L{X(1)} {-h}' + ''.join(f'M{f(-X(i/n))} {f(-h*i/n)}H{f(X(i/n))}M{f(-X(i/n))} {f(-h*i/n)}L{f(X((i+1)/n))} {f(-h*(i+1)/n)}M{f(X(i/n))} {f(-h*i/n)}L{f(-X((i+1)/n))} {f(-h*(i+1)/n)}' for i in range(n)), INK, 4) + L(f'M0 {-h}V{-h-26}', INK, 5) + C(0, -h - 30, 9, RUST, 4)
def mike():
    """A microphone of the time, hung by springs in its ring; middle at 0,0, 220 across."""
    b = L('M0 108V230', INK, 22) + L('M0 108V230', GOLD, 12) + C(0, 0, 108, INK) + C(0, 0, 102, GOLD) + C(0, 0, 84, INK) + C(0, 0, 79, CREAM)
    b += ''.join(L(f'M{f(80*math.cos(a))} {f(80*math.sin(a))}' + ''.join(f'L{f((80-i*4)*math.cos(a)-(7 if i%2 else -7)*math.sin(a))} {f((80-i*4)*math.sin(a)+(7 if i%2 else -7)*math.cos(a))}' for i in range(1, 7)) + f'L{f(54*math.cos(a))} {f(54*math.sin(a))}', INK, 4) for a in (math.radians(d) for d in range(45, 360, 90)))
    return b + C(0, 0, 57, INK) + C(0, 0, 51, '#b5761c') + ''.join(L(f'M{f(-math.sqrt(46*46-y*y))} {y}H{f(math.sqrt(46*46-y*y))}', INK, 4) for y in range(-36, 45, 12)) + L('M0 -48V48', INK, 4) + ''.join(C(95 * math.cos(a), 95 * math.sin(a), 5, INK) for a in (i * math.tau / 12 for i in range(12)))
def record(r=100, c=RUST):
    """A record of shellac with our own picture on its label."""
    k = r / 100; return f'<g transform="scale({f(k)})">' + C(0, 0, 100, INK) + ''.join(f'<circle r="{q}" fill="none" stroke="#5a4028" stroke-width="1.500"/>' for q in range(46, 97, 6)) + B('#5a4028', 'M0 0L94 -28A98 98 0 0 0 80 -56Z', 0).replace('/>', ' opacity=".6"/>') + B('#5a4028', 'M0 0L-94 28A98 98 0 0 0 -80 56Z', 0).replace('/>', ' opacity=".6"/>') + C(0, 0, 41, c) + C(0, 0, 36, 'none', 2, CREAM) + ''.join(f'<path fill="{CREAM}" d="M0 -31L3 -17L0 -13L-3 -17Z" transform="rotate({a})"/>' for a in range(0, 360, 30)) + C(0, 0, 9, HAY) + C(0, 0, 4, INK) + '</g>'
def handcar():
    """A handcar on the rails; stands on 0,0, 220 wide."""
    b = ''.join(C(x, -24, 24, INK) + C(x, -24, 16, SEPIA) + L(f'M{x-14} -24H{x+14}M{x} -38V-10M{x-10} -34L{x+10} -14M{x+10} -34L{x-10} -14', INK, 3) + C(x, -24, 5, INK) for x in (-66, 66))
    return b + B('url(#wd)', 'M-112 -62H112V-42H-112Z', 5) + B(BROWN, 'M-22 -62L-8 -128H8L22 -62Z', 5) + L('M-92 -152L92 -106', INK, 13) + L('M-92 -152L92 -106', GOLD, 5) + L('M-92 -164V-138M92 -118V-92', INK, 9) + C(0, -129, 8, INK) + Q(-104, -86, 40, 24, RUST, 2, 4)
def rails(y=306, c=DARK): return ''.join(B(BROWN, f'M{x} {y+6}h30l6 16h-42Z', 3) for x in range(-900, 1800, 54)) + R(-900, y, 2700, 7, c) + R(-900, y + 18, 2700, 9, c)
def cotton(s=1): return L('M0 0C-4 -30 4 -50 0 -78M0 -24C-18 -32 -26 -44 -28 -56M0 -34C16 -40 26 -52 28 -66M0 -52C-10 -58 -14 -68 -14 -80', '#5b3a18', 4) + ''.join(B(OLIVE, f'M{x} {y}q{14*d} -12 {24*d} 2q{-10*d} 10 {-24*d} -2Z', 0) for x, y, d in ((-4, -20, -1), (4, -28, 1), (0, -46, 1))) + ''.join(''.join(C(x + a, y + e, 8, '#fffaf0', 1.500, '#cbb88a') for a, e in ((-6, 2), (6, 2), (0, -6), (0, 4))) + B(DARK, f'M{x-7} {y+9}Q{x} {y+16} {x+7} {y+9}L{x} {y+5}Z', 0) for x, y in ((-28, -62), (28, -72), (0, -84), (-14, -90)))
def clouds(y=60): return ''.join(B(CREAM, f'M{x} {y+a}h{w}c30 -4 26 -40 -4 -38c-4 -34 -52 -38 -62 -10c-20 -20 -56 -2 -50 22c-36 -8 -62 20 -40 26Z', 0).replace('/>', ' opacity=".85"/>') for x, a, w in ((60, 10, 140), (660, 30, 120), (-260, 24, 130), (-640, 0, 120), (1080, 6, 130), (1500, 26, 120)))
def field():
    """Fields of cotton with the handcar going by; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#os)') + C(330, 78, 42, CREAM) + clouds(80) + B('#b99a4a', 'M-900 190Q-500 160 -100 186T700 176T1800 186V342H-900Z', 0) + ''.join(put(L('M0 0V-40', DARK, 8) + B('#8a7a34', 'M0 -30C-50 -26 -50 -74 -24 -82C-22 -116 30 -116 32 -82C54 -72 46 -28 0 -30Z', 0), x, 194, s) for x, s in ((90, .9), (150, .7), (580, .8), (-200, 1), (-500, .8), (930, .9), (1250, .8), (1600, 1)))
    b += ''.join(put(cotton(), x + (r % 2) * 22, y, s) for r, (y, s, st) in enumerate(((216, .42, 26), (238, .6, 38))) for x in range(-900, 1800, st))
    b += rails(296) + ''.join(put(handcar(), x, 298, 1) for x in (450, -460, 1360))
    return b + ''.join(put(cotton(), x, 352, .8) for x in range(-880, 1800, 58) if min(abs(x - k) for k in (450, -460, 1360)) > 130)
def station():
    """The radio station by the road; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#os)') + clouds(96) + B('#b99a4a', 'M-900 236Q0 214 900 232T1800 228V342H-900Z', 0) + B(SEPIA, 'M-900 296H1800V342H-900Z', 0) + L('M-900 296H1800', INK, 4)
    for o in (0, -900, 900):
        b += f'<g transform="translate({o} 0)">' + put(tower(214, 1), 610, 296, 1) + Q(296, 206, 230, 92, CREAM, 0, 5) + ''.join(L(f'M298 {y}H524', '#cdb88a', 2) for y in range(220, 296, 13)) + B(RUST, 'M280 208L320 160H502L542 208Z', 5) + Q(392, 232, 40, 66, BROWN, 0, 4) + ''.join(Q(x, 232, 42, 34, HAY, 0, 4) + L(f'M{x+21} 232v34M{x} 249h42', INK, 3) for x in (324, 460)) + L('M520 170L610 90', INK, 2.500)
        b += L('M140 306V150', INK, 13) + L('M140 306V150', BROWN, 7) + B(SEPIA, 'M76 158H196L216 174L196 190H76Z', 4) + B(HAY, 'M204 200H84L64 216L84 232H204Z', 4) + ''.join(L(d, BROWN, 2.500) for d in ('M90 168H180M96 180H188', 'M96 210H190M90 222H184')) + put(cotton(), 230, 312, .8) + put(cotton(), 730, 314, .9) + put(cotton(), 60, 316, .9) + put(cotton(), 800, 312, .7) + '</g>'
    return b
def radioset(): return B('url(#wd)', 'M-84 100V-34C-84 -124 84 -124 84 -34V100Z', 6) + B(HAY, 'M-56 10V-34C-56 -88 56 -88 56 -34V10Z', 5) + L('M-28 8V-66M0 8V-76M28 8V-66M-54 -28H54', INK, 7) + L('M-28 8V-66M0 8V-76M28 8V-66M-54 -28H54', BROWN, 2) + Q(-44, 24, 88, 24, CREAM, 11, 4) + L('M-32 36H32', INK, 2, 'stroke-dasharray="2 6"') + L('M8 27V45', RUST, 4) + ''.join(C(x, 72, 12, GOLD, 4) + L(f'M{x} 72V63', INK, 3) for x in (-46, 0, 46)) + Q(-92, 98, 184, 14, DARK, 3, 4)
def guitar(): return B('#b86a20', 'M-150 0C-150 -44 -108 -58 -76 -46C-52 -36 -44 -36 -24 -42C10 -50 34 -30 34 0S10 50 -24 42C-44 36 -52 36 -76 46C-108 58 -150 44 -150 0Z', 5) + C(-20, 0, 19, INK) + C(-20, 0, 24, 'none', 3, HAY) + Q(0, -8, 160, 16, DARK, 2, 4) + B(DARK, 'M158 -10L204 -16V16L158 10Z', 4) + ''.join(C(x, y, 4, CREAM, 2) for x in (172, 186, 198) for y in (-20, 20)) + Q(-104, -20, 10, 40, DARK, 2, 2) + ''.join(L(f'M-98 {y}H162', CREAM, 1.200) for y in (-5, -2, 1, 4)) + ''.join(L(f'M{x} -8V8', HAY, 2) for x in range(44, 158, 16))
def parlor():
    """A front room with the radio, a guitar and records; 340 high."""
    b = R(-900, 0, 2700, 342, '#b9803a') + ''.join(R(x, 0, 24, 342, '#ad7530') + ''.join(B('#cf9a4c', f'M{x+36} {y}q8 -12 0 -22q-8 10 0 22Z', 0) for y in range(40, 260, 52)) for x in range(-900, 1800, 48)) + Q(-910, 270, 2720, 90, DARK, 0, 5) + Q(-910, 256, 2720, 22, BROWN, 0, 5)
    for o in (0, -900, 900): b += f'<g transform="translate({o} 0)">' + put(radioset(), 450, 146, 1.02) + ''.join(L(f'M{450+d*(108+r*24)} {f(110-r*18)}Q{450+d*(128+r*30)} 140 {450+d*(108+r*24)} {f(170+r*18)}', CREAM, 6) for d in (1, -1) for r in (0, 1)) + f'<g transform="translate(152 150) rotate(-64) scale(.94)">{guitar()}</g>' + put(record(74, RUST), 720, 178) + put(record(74, OLIVE), 806, 182) + '</g>'
    return b
def flood():
    """The valley under water; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ow)') + ''.join(B('#463a26', f'M{x} 0H{x+230}C{x+240} 40 {x+180} 60 {x+150} 40C{x+120} 74 {x+60} 66 {x+48} 40C{x+20} 54 {x-10} 40 {x} 0Z', 0) for x in range(-900, 1800, 200)) + B('#8a7a4a', 'M-900 170Q-600 110 -300 160T300 140T900 156T1800 140V260H-900Z', 0)
    for o in (0, -900, 900):
        b += f'<g transform="translate({o} 0)">' + put(tower(150, 0), 696, 250, 1) + Q(392, 152, 170, 90, CREAM, 0, 5) + Q(452, 172, 50, 40, DARK, 0, 4) + B(RUST, 'M368 158L420 96H534L586 158Z', 5) + Q(520, 84, 22, 40, '#8a4a2a', 0, 4) + L('M200 260L200 150', INK, 12) + L('M200 260L200 150', BROWN, 6) + B(SEPIA, 'M142 156H244L262 170L244 184H142Z', 4) + '</g>'
    b += B(WATER, 'M-900 214' + 'q28 -18 56 0t56 0' * 25 + 'V342H-900Z', 5) + ''.join(L(f'M{-900 - i*20} {y}' + 'q28 -14 56 0t56 0' * 25, '#c2bb86', 4) for i, y in enumerate((246, 280, 314)))
    for o in (0, -900, 900): b += f'<g transform="translate({o} 0)"><g transform="translate(320 246) rotate(-14) scale(.5)">{radioset()}</g><g transform="translate(620 270) rotate(10) scale(.62)">{guitar()}</g>' + put(record(30, RUST), 460, 292) + put(record(26, OLIVE), 92, 266) + B(HAY, 'M790 262L796 224H838L844 262Q816 272 790 262Z', 4) + '</g>' + ''
    b += L(f'M-900 330' + 'q28 -14 56 0t56 0' * 25, '#c2bb86', 4)
    q = random.Random(4); return b + L(''.join(f'M{x} {y}l-9 24' for x, y in ((q.randint(-890, 1790), q.randint(4, 300)) for _ in range(150))), '#f1e6c0', 2)
def records(): return R(-900, 0, 2700, 182, HAY) + R(-900, 0, 2700, 10, RUST) + R(-900, 172, 2700, 10, RUST) + ''.join(put(record(72, (RUST, OLIVE, '#b5761c')[i % 3]), x, 91) for i, x in enumerate(range(-900, 1800, 150)))
def rows(): return R(-900, 0, 2700, 182, '#f3d08a') + B('#a8803a', 'M-900 60Q0 40 900 58T1800 54V182H-900Z', 0) + ''.join(put(cotton(), x + (r % 2) * st / 2, y, s) for r, (y, s, st) in enumerate(((84, .5, 30), (120, .8, 50), (178, 1.15, 76))) for x in range(-900, 1800, st))
