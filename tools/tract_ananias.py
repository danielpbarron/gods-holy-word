"""The drawings of the tract design "Ananias and Sapphira" (tools/tracts.py, and its QR code in tools/tract_codes.py), engraved like an old bank note, Acts 5: the
field sold (5:1), the two agreeing on what to keep back (5:2, 9), the part laid at the feet of the apostles and the man fallen dead (5:2-5), the feet of the ones who
buried him at the door (5:9), and the woman buried by her man (5:10). Our own drawings; no words or marks of money are added to them."""
from tract_kit import *
import itertools
_n = itertools.count()
PAPER, TINT, ROSE, BLUE, INK, RUST, PALE = '#eef0dc', '#d3e2c6', '#f3dcc6', '#cddfdc', '#1d3b32', '#8a3420', '#fbfaee'
def pats():
    """The engraver's lines."""
    h = lambda i, s, w, a, c=INK, x='': f'<pattern id="{i}" width="{s}" height="{s}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><path d="M0 {s/2}H{s}{x}" stroke="{c}" stroke-width="{w}"/></pattern>'
    return '<defs>' + h('aA', 4.4, .9, -45) + h('aB', 3.6, 1.35, -45) + h('aC', 3.2, 1.9, 40) + h('aS', 5, .7, 0) + h('aT', 3.8, 1.1, 0) + h('aR', 4, 1.1, -45, RUST) + h('aX', 4, 1.2, 28, INK, 'M2 0V4') + '</defs>'
def E(d, tone='', base=PALE, w=1.8, k=INK, x=''): return f'<path fill="{base}" d="{d}"/>' + ''.join(f'<path fill="url(#a{t})" d="{d}"/>' for t in tone) + f'<path fill="none" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
ln = lambda d, w=1.2, c=INK, o=1: L(d, c, w, f'opacity="{o}"' if o != 1 else '')
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def rose(r, k=12, b=.3, n=8, c=INK, w=.8, a=1):
    """Lathe work: one waving ring, turned on itself n times; middle at 0,0."""
    i = f'ar{next(_n)}'; m = k * 6; pt = lambda t: (r * (a - b + b * math.cos(k * t)) * math.cos(t), r * (a - b + b * math.cos(k * t)) * math.sin(t)); p = [pt(j * math.tau / m) for j in range(m)]
    mid = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); s = mid(p[-1], p[0]); d = f'M{f(s[0])} {f(s[1])}' + ''.join(f'Q{f(q[0])} {f(q[1])} {f(z[0])} {f(z[1])}' for q, z in ((p[j], mid(p[j], p[(j + 1) % m])) for j in range(m)))
    return f'<defs><path id="{i}" d="{d}Z"/></defs><g fill="none" stroke="{c}" stroke-width="{w}">' + ''.join(f'<use href="#{i}" transform="rotate({360/k/n*j:.2f})"/>' for j in range(n)) + '</g>'
def star(r, c=INK, c2=RUST, k=16, w=.9): return C(0, 0, r, PALE) + rose(r, k, .16, 7, c, w) + rose(r * .74, k, .2, 7, c2, w) + rose(r * .46, k // 2, .24, 7, c, w)
def braid(y, h=30, x0=-900, x1=1800, c=INK, c2=RUST, step=60, n=5, w=.9):
    """A running band of the same work."""
    i = f'ab{next(_n)}'; k = int((x1 - x0) / step) + 3; d = f'M{x0-step*2} {y}q{step/4} {-h} {step/2} 0' + f't{step/2} 0' * (2 * k)
    return f'<defs><path id="{i}" d="{d}"/></defs>' + ''.join(f'<use href="#{i}" x="{f(step*j/n/2 + (step/2 if q else 0))}" fill="none" stroke="{c2 if q else c}" stroke-width="{w}"/>' for q in (0, 1) for j in range(n))
def paper(x0=-900, x1=1800, y0=0, y1=342, a=PAPER, b=TINT, c=ROSE):
    i = f'ap{next(_n)}'; return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" x2="{x0+900}" y1="0" y2="0" spreadMethod="reflect"><stop stop-color="{b}"/><stop offset=".5" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></linearGradient>' + R(x0, y0, x1 - x0, y1 - y0, f'url(#{i})')
def coin(r=40, kind=0, dark=False):
    """A coin: a palm tree, an ear of wheat, or grapes."""
    b = C(3, 4, r, INK, x_='opacity=".35"') + E(f'M{-r} 0A{r} {r} 0 1 1 {r} 0A{r} {r} 0 1 1 {-r} 0Z', 'X' if dark else 'A', '#b9c4a8' if dark else PALE, 2) + f'<circle r="{f(r-3.5)}" fill="none" stroke="{INK}" stroke-width="3.500" stroke-dasharray="1.500 2.500"/><circle r="{f(r-8)}" fill="{"#a9b699" if dark else PALE}" stroke="{INK}" stroke-width="1.300"/>'
    if kind == 0: s = ln('M0 26C-3 10 3 -2 0 -10', 4) + ''.join(ln(f'M0 -10Q{f(u*.6)} {f(v-12)} {u} {v}', 3) for u, v in ((-22, 2), (-20, -12), (-10, -22), (10, -22), (20, -12), (22, 2))) + ln('M-14 26H14', 2.4) + C(-4, -5, 3, RUST) + C(4, -5, 3, RUST)
    elif kind == 1: s = ln('M0 28V-6', 2.4) + ''.join(P(INK, f'M0 {y}C{g*5} {y-12} {g*13} {y-12} {g*12} {y-15}C{g*12} {y-4} {g*6} {y+2} 0 {y}Z') for y in (18, 9, 0, -9) for g in (-1, 1)) + P(INK, 'M0 -10C-5 -18 -3 -24 0 -28C3 -24 5 -18 0 -10Z')
    else: s = ''.join(C(x, y, 5, RUST, 1, INK) for x, y in ((-12, -4), (-1, -4), (10, -4), (-7, 5), (4, 5), (-1, 14))) + ln('M-1 -9C-1 -18 6 -20 10 -26', 2.4) + E('M-2 -12C-18 -10 -22 -20 -16 -26C-8 -26 0 -22 -2 -12Z', 'B', PALE, 1.2)
    return b + f'<g transform="scale({r/42:.2f})">{s}</g>'
def lying(r=15, a=0, tone='A'): return turn(E(f'M{-r} 0V{r*.26:.1f}A{r} {r*.42:.1f} 0 0 0 {r} {r*.26:.1f}V0', 'C', PALE, 1.2) + E(f'M{-r} 0A{r} {r*.42:.1f} 0 1 1 {r} 0A{r} {r*.42:.1f} 0 1 1 {-r} 0Z', tone, PALE, 1.3) + f'<ellipse rx="{r*.66:.1f}" ry="{r*.26:.1f}" fill="none" stroke="{INK}" stroke-width=".900"/>', 0, 0, a)
def pile(w, h, seed=1, r=15):
    """Coins poured out in a heap, on 0,0."""
    q = random.Random(seed); b = ''; y = -h
    while y <= 0: t = (y + h) / h; k = w * (.16 + .84 * t); b += ''.join(put(lying(r, q.uniform(-14, 14), q.choice(('A', '', 'A'))), x + q.uniform(-4, 4), y + q.uniform(-3, 3), 1) for x in [(-k / 2 + k * (j + .5) / max(1, int(k / (r * 1.5)))) for j in range(max(1, int(k / (r * 1.5))))]); y += r * .62
    return b
def purse(k=1, tone='B', c='#c9a77c', open_=False):
    b = E('M-12 -44C-34 -34 -44 -8 -34 8C-24 20 24 20 34 8C44 -8 34 -34 12 -44Z', tone, c, 2) + ln('M-22 -24C-28 -8 -26 4 -18 12M-6 -34C-10 -10 -8 4 -4 14M10 -36C18 -14 18 2 12 14', 1.4) + E('M-14 -48C-24 -62 -14 -66 0 -62C14 -66 24 -62 14 -48Z', tone, c, 2) + ln('M-14 -46H14', 4, RUST) + ln('M12 -46C24 -44 24 -34 32 -32', 2, RUST)
    return turn(b, 0, 0, 0, k)
def foot(g=1):
    """A foot in a sandal, seen from in front; its heel at 0,0."""
    return turn(E('M-15 -30C-17 -12 -25 4 -29 16C-31 26 -20 31 -4 31C12 31 21 27 19 17C15 4 13 -12 13 -30Z', 'A', '#f0dcc0', 1.8) + ln('M-22 27V20M-14 29V21M-5 30V22M5 30V22M13 28V21', 1.3) + ln('M-29 22C-20 34 14 36 20 22', 3.4) + ln('M-22 8C-12 0 4 0 16 8M-4 4V20M-17 -14H13', 4.4, RUST), 0, 0, 0, 1, g)
def hem(h=380, w=62, tone='A', c=PALE, band=RUST, seed=1):
    """The lower part of a long robe and the feet under it, on 0,0."""
    r = random.Random(seed); b = put(foot(1), -22, -34, 1) + put(foot(-1), 24, -34, 1) + E(f'M{-w*.72:.0f} {-h}C{-w*.86:.0f} {-h*.6:.0f} {-w} {-h*.3:.0f} {-w*1.08:.0f} -46Q{-w*.5:.0f} -30 0 -38T{w*1.08:.0f} -46C{w} {-h*.3:.0f} {w*.86:.0f} {-h*.6:.0f} {w*.72:.0f} {-h}Z', tone, c, 2)
    b += ''.join(ln(f'M{f(w*u*.7)} {-h}C{f(w*u*.8)} {-h*.6:.0f} {f(w*u+r.uniform(-6,6))} {-h*.3:.0f} {f(w*u*1.04)} {f(-48-r.uniform(0,20))}', q) for u, q in ((-.76, 1.2), (-.5, 2.2), (-.24, 1.2), (.04, 2.4), (.3, 1.2), (.54, 2.2), (.8, 1.2))) + ln(f'M{-w*1.05:.0f} -66Q{-w*.5:.0f} -50 0 -58T{w*1.05:.0f} -66', 6, band) + ln(f'M{-w*1.05:.0f} -66Q{-w*.5:.0f} -50 0 -58T{w*1.05:.0f} -66', 1, PALE)
    return b
def dead():
    """Ananias, fallen; the part he kept back is still in his hand behind him. 400 long, on 0,0."""
    b = ln('M-206 6H214', 5, INK, .4) + put(turn(foot(), 0, 0, 84, .82), 196, -26, 1) + put(turn(foot(), 0, 0, 98, .82), 190, -6, 1)
    b += E('M-150 2C-172 -20 -156 -58 -112 -66C-56 -82 8 -84 62 -70C108 -62 150 -50 176 -36L184 -4C176 4 160 4 148 4H-128C-140 4 -146 4 -150 2Z', 'A', '#dfe7cf', 2.2) + ln('M-118 -62C-96 -44 -96 -18 -108 2M-84 -70C-60 -48 -58 -18 -70 2M-44 -76C-18 -50 -14 -20 -26 2M0 -78C28 -52 32 -22 20 2M46 -72C76 -50 80 -22 68 2M92 -62C118 -46 124 -20 114 2M134 -50C152 -36 156 -16 150 2', 1.5) + E('M-20 -78C10 -84 40 -76 62 -70C76 -52 78 -24 70 2H24C34 -24 10 -58 -20 -78Z', 'B', '#dfe7cf', 1.4)
    b += E('M-150 -44C-168 -60 -200 -58 -206 -36C-212 -14 -196 4 -174 4C-158 4 -146 -4 -142 -14Z', 'R', '#f3dcc6', 2) + ln('M-196 -46C-184 -32 -182 -12 -190 0M-176 -56C-166 -36 -164 -14 -170 2', 1.6, RUST) + ln('M-200 -28C-186 -34 -160 -36 -146 -30', 5, RUST)
    return b + E(limb([(-118, -26, 12), (-154, 4, 10), (-204, 18, 7)]), 'A', '#dfe7cf', 1.8) + E('M-200 10C-212 8 -224 10 -232 16L-230 22L-218 21L-226 27L-214 27L-200 26Z', '', '#f0dcc0', 1.5) + put(turn(purse(.74, 'C', '#a9896a'), 0, 0, 74), 42, -54, 1) + E(limb([(-52, -70, 12), (-14, -92, 9), (12, -72, 7)]), 'A', '#dfe7cf', 1.8) + E('M6 -80C18 -84 30 -76 32 -66C26 -58 14 -60 8 -66Z', '', '#f0dcc0', 1.5)
def frame(x, y, w, h, t=26):
    """The frame of a vignette."""
    q = lambda e, c, s=2: f'<rect x="{x-e}" y="{y-e}" width="{w+2*e}" height="{h+2*e}" rx="{16+e*.6:.0f}" fill="none" stroke="{c}" stroke-width="{s}"/>'; i = f'af{next(_n)}'
    b = f'<rect x="{x-t/2}" y="{y-t/2}" width="{w+t}" height="{h+t}" rx="24" fill="none" stroke="{PALE}" stroke-width="{t}"/><rect x="{x-t/2}" y="{y-t/2}" width="{w+t}" height="{h+t}" rx="24" fill="none" stroke="{INK}" stroke-width="{t*.72}"/>'
    return b + ''.join(f'<rect x="{x-t/2+o}" y="{y-t/2+o}" width="{w+t-2*o}" height="{h+t-2*o}" rx="{24-o}" fill="none" stroke="{PALE}" stroke-width="1.500" stroke-dasharray="{s}" stroke-dashoffset="{z}"/>' for o, s, z in ((-5, '9 5', 0), (0, '14 6', 5), (5, '9 5', 7))) + q(0, INK, 2.4) + q(t, INK, 2.4) + q(t + 5, RUST, 1.4)
def cover(x0=-1300, x1=2300, y0=-900):
    b = pats() + paper(x0, x1, y0, 720) + ''.join(braid(y, 46, x0, x1, '#9db39a', '#dcb79c', 120, 6, 1) for y in range(-840, 720, 92))
    for x, y, r in ((-90, 330, 200), (990, 330, 200), (-560, 330, 220), (1460, 330, 220), (-1040, 330, 200), (1950, 330, 200)): b += put(star(r, INK, RUST, 24, 1), x, y, 1) + C(x, y, r * .3, PALE, 2, INK) + put(coin(r * .27, int(x) % 3), x, y, 1)
    s = R(222, 22, 456, 640, PALE) + R(222, 22, 456, 302, 'url(#aT)', x_='opacity=".75"') + R(222, 22, 456, 302, 'url(#aS)') + E('M200 322H700V700H200Z', 'S', '#e4ead2', 2.4) + ln(''.join(f'M{450+(x-450)*.55:.0f} 324L{x} 632' for x in range(-300, 1250, 86)), 1, INK, .6) + ln('M200 390H700M200 484H700', 1, INK, .6)
    s += put(hem(400, 56, 'A', '#dfe7cf', RUST, 3), 300, 356, 1) + put(hem(400, 56, 'R', '#f3dcc6', INK, 4), 600, 356, 1) + put(hem(400, 60, 'S', PALE, RUST, 5), 450, 348, 1)
    s += ln('M330 444H590', 6, INK, .35) + put(pile(190, 52, 5), 470, 436, 1) + put(turn(purse(1.05), 0, 0, -72), 372, 426, 1) + put(dead(), 458, 566, 1.06)
    return b + clip('acv', 'M238 22H662A16 16 0 0 1 678 38V584A16 16 0 0 1 662 600H238A16 16 0 0 1 222 584V38A16 16 0 0 1 238 22Z', s) + frame(222, 22, 456, 578)
def field_man(tone, c, arms, sash=RUST): return person(c, '#e6c9a5', c, sash=sash, arms=arms, fold=INK, w=1.6, e=INK) + person(f'url(#a{tone})', 'none', f'url(#a{tone})', None, arms=arms)
def olive(h=120, seed=1):
    r = random.Random(seed); b = E(limb([(0, 0, 9), (-5, -h * .3, 6), (6, -h * .55, 4)]), 'B', '#e4ead2', 1.6) + ln(f'M-3 -{h*.3:.0f}L-22 -{h*.56:.0f}', 4)
    q = [(h * .5 * math.cos(a) * r.uniform(.86, 1.08), -h * .72 + h * .3 * math.sin(a) * r.uniform(.86, 1.08)) for a in (j * math.tau / 15 for j in range(15))]
    return b + E(smooth(q), 'A', '#dfe7cf', 1.6) + ln(''.join(f'M{f(x)} {f(y)}q4 -7 10 -3' for x, y in ((h * .42 * u * math.cos(a), -h * .72 + h * .25 * u * math.sin(a)) for a, u in ((r.uniform(0, math.tau), r.random() ** .5) for _ in range(46)))), 1.4)
def one():
    """A certain man named Ananias, with Sapphira his woman, sold a possession."""
    b = paper() + R(-900, 0, 2700, 176, 'url(#aS)', x_='opacity=".8"') + put(rose(120, 36, .05, 6, RUST, .8), 580, 120, 1) + C(580, 120, 40, PALE, 1.8, INK) + E('M-910 176C-700 120 -520 150 -300 132S100 96 320 138S700 112 900 140S1400 108 1810 150V200H-910Z', 'A', '#dfe7cf', 1.8)
    b += E('M-910 178H1810V350H-910Z', '', '#eef0dc', 2) + ln(''.join(f'M{450+(x-450)*.16:.0f} 178L{x} 346' for x in range(-6200, 7100, 92)), 1.3) + ''.join(E(f'M{450+(x-450)*.16:.0f} 178L{x} 346H{x+42}L{450+(x+42-450)*.16:.0f} 178Z', 'B', '#dfe7cf', .8) for x in range(-6200, 7100, 184))
    b += ''.join(put(olive(h, s), x, y, 1) for x, y, h, s in ((236, 196, 116, 3), (690, 200, 124, 4), (60, 206, 140, 5), (880, 206, 140, 6), (-160, 198, 116, 3), (1080, 198, 120, 5), (-400, 206, 140, 4), (1320, 206, 140, 6), (-660, 200, 124, 5), (1560, 200, 124, 3)))
    b += put(field_man('A', '#dfe7cf', (30, 86)), 380, 326, 1.66) + turn(field_man('R', '#f3dcc6', (30, 86), INK), 548, 326, 0, 1.66, -1) + put(purse(.62), 465, 214, 1) + put(field_man('B', '#cddfdc', (16, 16), RUST), 306, 322, 1.48)
    return b + ''.join(E(f'M{x-20} 330L{x-15} 286Q{x} 276 {x+14} 288L{x+20} 330Z', 'B', '#e4ead2', 1.8) for x in (640, 120, -330, 1010, 1500, -760))
def coins():
    """They kept back from the price."""
    b = paper(y1=182) + braid(16, 22, step=44, n=4) + braid(166, 22, step=44, n=4) + ln('M-900 32H1800M-900 150H1800', 2) + ln('M-900 36H1800M-900 146H1800', 1, RUST); d = ''; fs = []
    for k, s in enumerate((coin(50, 0), coin(50, 1), coin(50, 2), coin(50, 1, True))): e, F = used(f'ac{k}', s); d += e; fs.append(F)
    return b + d + ''.join(fs[i % 4](x, 91) for i, x in enumerate(range(-884, 1840, 115)))
def two():
    """You agreed together."""
    b = paper(a='#dfe7cf', b='#c4d3bd', c='#e6d2bb') + R(-900, 0, 2700, 342, 'url(#aB)', x_='opacity=".6"') + rad('a2g', 450, 120, 300, ((0, PALE), (.4, (PALE, .92)), (1, (PALE, 0)))) + C(450, 120, 300, 'url(#a2g)') + put(rose(150, 40, .07, 6, RUST, .9), 450, 104, 1)
    lamp = E('M432 112H468C474 122 462 130 450 130S426 122 432 112Z', 'B', '#c9a77c', 1.8) + ln('M450 130V196M430 198H470', 3.4) + P(RUST, 'M464 112C456 98 466 88 466 74C478 88 480 104 472 112Z') + P(PALE, 'M466 110C462 102 468 96 468 90C473 98 474 106 470 110Z')
    b += E('M-40 192H940L980 222H-80Z', 'A', '#e6d2b0', 2.2) + put(lamp, 44, 4, 1) + E('M-80 222H980V240H-80Z', 'C', '#c9a77c', 2) + E('M-30 240H10V350H-30ZM890 240H930V350H890Z', 'B', '#c9a77c', 2) + put(pile(150, 48, 5, 14), 412, 208, 1) + put(pile(62, 24, 6, 14), 566, 208, 1)
    b += put(field_man('B', '#dfe7cf', (74, 60)), 312, 352, 2.1) + turn(field_man('R', '#f3dcc6', (60, 78), INK), 612, 352, 0, 2, -1)
    for x in (-250, 1160, -640, 1540): b += E(f'M{x-90} 120H{x+90}V300H{x-90}Z', 'C', '#b9c4a8', 2) + E(f'M{x-76} 134H{x+76}V286H{x-76}Z', 'S', PALE, 1.6) + ln(f'M{x-76} 210H{x+76}', 3) + put(purse(1), x - 34, 196, 1) + put(purse(.9, 'A', '#dfe7cf'), x + 34, 198, 1) + put(pile(110, 30, 7, 13), x, 278, 1)
    return b
def three():
    """Behold, the feet of the ones who buried your man are at the door."""
    b = paper(a='#dfe7cf', b='#c9d6bf', c='#e6d2bb') + ln(''.join(f'M-900 {y}H1800' for y in range(30, 280, 50)) + ''.join(f'M{x+(j%2)*50} {30+j*50}v50' for j in range(-1, 5) for x in range(-900, 1800, 100)), 1.2, INK, .7) + R(-900, 0, 2700, 280, 'url(#aA)', x_='opacity=".7"')
    b += E('M-910 280H1810V350H-910Z', 'S', '#e4ead2', 2.4) + ln(''.join(f'M{450+(x-450)*.8:.0f} 280L{x} 346' for x in range(-900, 1800, 90)), 1.2)
    for x in (450, -430, 1330):
        s = R(x - 164, -10, 328, 292, PALE) + put(rose(230, 48, .05, 5, '#d9a98c', .8), x, 60, 1); s += ''.join(put(hem(330, 40, t, c, k, q), x + u, 300, .98) for u, t, c, k, q in ((-112, 'A', '#dfe7cf', RUST, 3), (-38, 'R', '#f3dcc6', INK, 4), (38, 'B', '#cddfdc', RUST, 5), (112, 'S', '#efe3c4', INK, 6)))
        b += P('#fbfaee', f'M{x-164} 280H{x+164}L{x+214} 346H{x-214}Z') + clip(f'a4{x}'.replace('-', 'm'), f'M{x-164} -10H{x+164}V310H{x-164}Z', s) + E(f'M{x-196} -10H{x-164}V282H{x-196}ZM{x+164} -10H{x+196}V282H{x+164}Z', 'C', '#c9a77c', 2.4)
        b += ln(f'M{x+148} 316L{x+96} 60', 7) + ln(f'M{x+148} 316L{x+96} 60', 4, '#c9a77c') + E(f'M{x+134} 262L{x+160} 256L{x+172} 312Q{x+160} 334 {x+146} 318Z', 'B', '#b9c4a8', 2) + ''.join(C(x + u, v, q, '#b08a63', 1, INK) for u, v, q in ((-130, 322, 4), (-96, 328, 5), (-20, 324, 4), (30, 330, 5), (76, 322, 4), (110, 332, 5), (-60, 334, 4)))
    return b
def lathe():
    b = paper(y1=182) + braid(91, 74, step=150, n=9, w=1) + ''.join(put(star(66, INK, RUST, 20, .9), x, 91, 1) for x in (450,)) ; d, S_ = used('a5s', star(66, INK, RUST, 20, .9)); return b + d + ''.join(S_(x, 91) for x in range(-900, 1801, 150) if x != 450) + ln('M-900 6H1800M-900 176H1800', 3) + ln('M-900 12H1800M-900 170H1800', 1, RUST)
def four():
    """And carrying her out, they buried her by her man."""
    b = paper(a='#dbe4cd', b='#c4d3c4', c='#e6d2bb') + R(-900, 0, 2700, 200, 'url(#aT)', x_='opacity=".8"') + put(rose(170, 44, .05, 6, PALE, 1.1), 450, 84, 1) + C(450, 84, 46, PALE, 1.8, INK) + clip('a6m', 'M404 84A46 46 0 0 1 496 84A46 46 0 0 1 404 84Z', C(474, 76, 44, 'url(#aA)'))
    b += E('M-910 200C-600 170 -300 196 0 180S500 170 760 188S1400 168 1810 190V350H-910Z', 'A', '#dfe7cf', 2) + ln(''.join(f'M{x} {y}q3 -12 0 -16M{x+6} {y}q4 -9 7 -12' for x, y in ((random.Random(j).randint(-890, 1790), random.Random(j + 900).randint(222, 336)) for j in range(230))), 1.3)
    b += ''.join(put(olive(h, s), x, y, 1) for x, y, h, s in ((206, 236, 170, 3), (716, 230, 150, 4), (-60, 232, 150, 5), (960, 236, 170, 6), (-330, 236, 170, 4), (1220, 232, 150, 3), (-620, 234, 160, 6), (1500, 236, 170, 5)))
    for x, w in ((352, 1), (552, 1)): b += E(f'M{x-86} 310C{x-80} 262 {x-40} 240 {x} 238S{x+80} 262 {x+86} 310Q{x} 326 {x-86} 310Z', 'B', '#d9c29c', 2) + ''.join(put(rock(q, k, '#e4ead2', PALE, '#b9c4a8', 1.4, INK), x + u, v, 1) for u, v, q, k in ((-66, 304, 17, 1), (-36, 312, 16, 2), (-4, 314, 18, 3), (30, 312, 16, 4), (62, 304, 17, 5), (-44, 284, 15, 6), (-14, 290, 16, 7), (18, 290, 15, 8), (44, 282, 15, 9), (-22, 266, 14, 10), (10, 264, 14, 11), (-2, 246, 12, 12)))
    return b + ln('M452 316L436 176', 7) + ln('M452 316L436 176', 4, '#c9a77c') + ln('M424 178L448 175', 6) + E('M440 270L464 266L472 312Q462 332 448 316Z', 'B', '#b9c4a8', 2)
