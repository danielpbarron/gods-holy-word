"""The drawings of the tract design "Daniel 2" (tools/tracts.py, and its QR code in tools/tract_codes.py), in shining metal: the great image of the dream, its head
of gold, its chest and arms of silver, its belly and thighs of bronze, its legs of iron and its feet partly of iron and partly of clay (Daniel 2:31-33), the stone
cut out without hands that struck it upon its feet (2:34), the pieces carried off like chaff, and the great mountain that filled the whole earth (2:35). The page
goes down the image from head to feet. Our own drawings; nothing says which kingdoms come after the head of gold."""
import math, random
from tract_creatures import P, f, put
INK, NIGHT, DEEP = '#141416', '#12202b', '#0b141b'
B = lambda c, d, w=3, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
L = lambda d, c=INK, w=3, x='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x}/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
R = lambda x, y, w, h, c: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"/>'
# each metal: deep, dark, middle, light, shine
METAL = {'gold': ('#6b4308', '#a8700f', '#e0a526', '#f9d868', '#fff7cf'), 'silver': ('#3d4751', '#7c8894', '#b4bec8', '#e2e8ed', '#ffffff'), 'bronze': ('#3c1c0a', '#7a3f18', '#b36a2c', '#dd9a55', '#ffdcab'),
         'iron': ('#14181c', '#2f373e', '#434d56', '#66727d', '#a3afb9'), 'clay': ('#5a2612', '#94482a', '#bb6a44', '#d89068', '#f0bd9a'), 'rock': ('#33302f', '#57524f', '#827b75', '#aba49c', '#dcd6cc')}
def grad(n, i, x0, x1):
    d, k, m, l, s = METAL[n]; return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x1}" y2="0">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in ((0, d), (.14, k), (.3, l), (.37, s), (.46, l), (.62, m), (.8, k), (.92, m), (1, k))) + '</linearGradient>'
DEFS = '<defs>' + ''.join(grad(n, 'd2' + n, -170, 170) + grad(n, 'd2' + n + 'n', -62, 62) for n in METAL) + '</defs>'
U = lambda n: f'url(#d2{n})'
both = lambda s: s + f'<g transform="scale(-1 1)">{s}</g>'
sym = lambda half: half      # paths below are written whole
def head():
    """The head of good gold: a king's, with a tall crown and a squared beard; from y=8 to 300."""
    g, n = U('gold'), U('goldn'); d, k, m, l, s = METAL['gold']
    b = both(B('#c98a1a', 'M-58 118C-96 124 -100 196 -84 246C-78 262 -62 258 -58 244Z')) + ''.join(both(L(f'M{-88 if y < 230 else -84} {y}q12 10 26 2', d, 3)) for y in range(140, 250, 15))
    b += B(n, 'M-62 104C-66 150 -62 190 -52 212C-30 236 30 236 52 212C62 190 66 150 62 104Z')
    b += B(n, 'M-60 184C-66 230 -62 276 -54 300H54C62 276 66 230 60 184C44 196 30 190 20 184C10 176 -10 176 -20 184C-30 190 -44 196 -60 184Z')
    for j, y in enumerate(range(208, 300, 17)): b += ''.join(L(f'M{f(x)} {y}a6.500 6.500 0 1 0 11 -3', d, 2.6) for x in [-51 + (j % 2) * 7 + i * 14.3 for i in range(7)])
    b += B(n, 'M-62 118C-60 60 -44 18 0 8C44 18 60 60 62 118Q0 96 -62 118Z') + B(n, 'M-66 122Q0 98 66 122V98Q0 74 -66 98Z') + ''.join(C(x, 98 + abs(x) ** 1.6 * .012, 7, l, 2.6, d) + C(x, 98 + abs(x) ** 1.6 * .012, 2.4, d) for x in (-52, -35, -17.5, 0, 17.5, 35, 52)) + L('M-55 76Q0 54 55 76M-47 52Q0 32 47 52M-33 30Q0 14 33 30', d, 3) + C(0, 8, 7, l, 3)
    e = B(l, 'M-46 146C-38 132 -20 132 -12 146C-22 156 -38 156 -46 146Z', 3, d) + C(-28, 145, 6.5, d) + L('M-52 136Q-32 116 -8 132', d, 7) + L('M-46 160Q-32 168 -16 160', k, 2.6) + L('M-44 176Q-36 188 -24 186', k, 2.6)
    return b + both(e) + B(l, 'M-7 132L-14 168C-16 178 16 178 14 168L7 132', 3, d) + L('M-1 136V164', s, 4) + L('M-20 192Q0 184 20 192', d, 5) + L('M-12 201Q0 206 12 201', d, 3)
def chest():
    """The chest and arms of silver, the hands folded before it; from y=262 to 566."""
    c, d = U('silver'), METAL['silver']; k = d[0]
    b = B(c, 'M-34 262C-40 288 -70 296 -112 302C-150 308 -164 340 -166 380L-160 470C-158 500 -140 520 -120 524L-96 566H96L120 524C140 520 158 500 160 470L166 380C164 340 150 308 112 302C70 296 40 288 34 262Z')
    b += L('M0 316V470', k, 3) + both(L('M-4 398C-40 420 -86 414 -104 380', k, 4) + L('M-108 330C-124 350 -122 400 -116 440', k, 4) + L('M-90 478L-84 560M-50 520Q-46 545 -48 562', k, 3))
    b += B(c, 'M-84 296C-70 336 70 336 84 296L70 292C50 318 -50 318 -70 292Z', 3, k) + ''.join(C(x, 322 - abs(x) ** 1.7 * .0125, 5, d[4], 2, k) for x in range(-66, 67, 12))
    b += both(B(c, 'M-166 392C-172 450 -166 496 -140 506C-100 512 -50 498 -14 480L-22 446C-56 458 -92 462 -112 456L-108 400Z') + ''.join(L(f'M{x} {y}l{q} 36', k, 3) for x, y, q in ((-66, 458, 6), (-54, 454, 6), (-60, 456, 6))) + L('M-164 420Q-138 428 -110 420M-164 430Q-138 438 -110 430', k, 3))
    return b + B(c, 'M-30 446C-16 436 18 436 30 446C38 460 36 484 26 492C10 500 -14 500 -28 490C-38 480 -38 460 -30 446Z') + ''.join(L(f'M-22 {y}Q4 {y-8} 27 {y+1}', k, 3) for y in (460, 472, 483)) + L('M-26 448Q-12 454 -6 446', k, 3)
def belly():
    """The belly and thighs of bronze; from y=560 to 862."""
    c, k, d = U('bronze'), METAL['bronze'][0], METAL['bronze']
    b = B(c, 'M-96 560C-92 590 -96 606 -104 630H104C96 606 92 590 96 560Z') + L('M0 566V610M-52 572Q-46 596 -54 616M52 572Q46 596 54 616', k, 3) + C(0, 604, 5, k)
    b += B(c, 'M-104 652C-124 720 -128 790 -124 862H-8L0 820L8 862H124C128 790 124 720 104 652Z') + ''.join(both(L(f'M{-x} 660Q{f(-x*1.16-3)} 740 {f(-x*1.2-2)} 826', k, 3)) for x in (16, 34, 52, 70, 88)) + L('M0 660V816', k, 3)
    b += both(''.join(B(d[3], f'M{f(-x*1.19-9)} 826h16v24l-8 9l-8 -9Z', 2.4, k) for x in (14, 32, 50, 68, 86))) + both(L('M-124 822Q-60 834 -4 822M-122 790Q-60 802 -2 790', k, 3) + ''.join(L(f'M{x} 797l8 16l8 -16', k, 2.4) for x in range(-118, -10, 18)))
    return b + B(c, 'M-108 626H108V658H-108Z') + ''.join(C(x, 642, 9, d[3], 2.6, k) + C(x, 642, 3.4, k) for x in range(-90, 91, 30))
def legs(cracked=False):
    """The legs of iron, and the feet partly of iron and partly of clay; from y=850 to 1200, the ground."""
    c, k, d, cl = U('iron'), '#0c0f12', METAL['iron'], U('clay'); q = METAL['clay'][0]
    l = B(c, 'M-116 850C-122 900 -112 930 -106 960C-118 1010 -104 1070 -96 1130H-34C-26 1070 -14 1010 -28 960C-20 930 -14 900 -14 850Z') + B(c, 'M-104 906C-100 890 -40 890 -34 906C-28 930 -40 948 -68 950C-98 948 -110 930 -104 906Z', 3, d[3]) + L('M-68 962V1122', d[4], 3.5) + L('M-90 968C-100 1020 -88 1070 -82 1122M-46 968C-32 1020 -46 1070 -48 1122', k, 3) + ''.join(L(f'M-98 {y}Q-68 {y+9} -36 {y}', d[3], 3) for y in (1092, 1104))
    ft = 'M-102 1124C-108 1150 -138 1166 -146 1184Q-148 1200 -134 1200H-30C-20 1170 -26 1140 -30 1124Z'
    l += B(c, ft) + f'<g>' + B(cl, 'M-104 1130L-84 1126L-74 1146L-92 1160L-112 1152Z', 3, q) + B(cl, 'M-58 1138L-34 1128L-24 1160L-46 1172L-66 1158Z', 3, q) + B(cl, 'M-138 1176L-112 1166L-104 1200H-134Q-148 1200 -138 1176Z', 3, q) + B(cl, 'M-82 1174L-60 1180L-58 1200H-88Z', 3, q) + '</g>' + ''.join(L(f'M{x} 1186v13', k, 3) for x in (-120, -102, -84, -66, -48))
    b = both(l)
    if cracked: b += ''.join(L(z, '#ffe9b0', 5) + L(z, k, 2.6) for z in ('M150 1170L118 1150L104 1112L82 1084L88 1040L66 1006', 'M118 1150L84 1160L58 1132L40 1090', 'M84 1160L62 1190', 'M-30 1150L-58 1120L-60 1074L-86 1040', 'M-58 1120L-92 1140L-110 1130'))
    return b
def image(cracked=False): return legs(cracked) + belly() + chest() + head()
def stone(s=1):
    """The stone cut out without hands; about 120 across, centred on 0,0."""
    d, k, m, l, h = METAL['rock']
    return f'<g transform="scale({s})">' + B(m, 'M-58 -10L-40 -46L2 -60L42 -44L62 -4L48 38L8 56L-36 46Z', 4) + ''.join(P(c, z) for c, z in ((l, 'M-40 -46L2 -60L-8 -22L-34 -8Z'), (h, 'M2 -60L42 -44L18 -14L-8 -22Z'), (m, 'M42 -44L62 -4L30 8L18 -14Z'), (k, 'M62 -4L48 38L16 30L30 8Z'), (d, 'M48 38L8 56L-10 34L16 30Z'), (k, 'M8 56L-36 46L-34 20L-10 34Z'), (l, 'M-58 -10L-34 -8L-34 20L-36 46Z'), (m, 'M-34 -8L-8 -22L18 -14L30 8L16 30L-10 34L-34 20Z'))) + L('M-40 -46L2 -60L42 -44', '#fff', 2.5) + '</g>'
def rays(cx, cy, c, o=.5, n=36, r=1900, y1=None):
    return f'<path fill="{c}" opacity="{o}" d="' + ''.join(f'M{cx} {cy}L{f(cx+r*math.cos(a))} {f(cy+r*math.sin(a))}L{f(cx+r*math.cos(a+math.pi/n))} {f(cy+r*math.sin(a+math.pi/n))}Z' for a in (i * math.tau / n for i in range(n))) + '"/>'
def glow(i, cx, cy, r, c, o=.9): return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i})"/>'
def peak(x, y, w, h, seed=1, c=('#57524f', '#827b75', '#aba49c', '#dcd6cc', '#33302f')):
    """A mountain in cut faces, light from the left; its foot at y."""
    r = random.Random(seed); d, m, l, s, k = c; X = lambda t, q: f(x + t * w / 2 + q * w * .02); b = B(m, f'M{f(x-w/2)} {y}L{f(x-w*.3)} {f(y-h*.36)}L{f(x-w*.2)} {f(y-h*.5)}L{f(x-w*.07)} {f(y-h*.86)}L{f(x)} {f(y-h)}L{f(x+w*.08)} {f(y-h*.8)}L{f(x+w*.18)} {f(y-h*.56)}L{f(x+w*.32)} {f(y-h*.32)}L{f(x+w/2)} {y}Z', 4)
    T = lambda *p: 'M' + 'L'.join(f'{f(x+a*w)} {f(y-e*h)}' for a, e in p) + 'Z'
    return b + P(s, T((0, 1), (-.07, .86), (-.2, .5), (-.1, .56), (-.03, .7))) + P(l, T((-.2, .5), (-.3, .36), (-.5, 0), (-.26, .16), (-.16, .34))) + P(l, T((-.1, .56), (-.2, .5), (-.16, .34), (-.04, .3))) + P(d, T((0, 1), (.08, .8), (.18, .56), (.1, .4), (.02, .62))) + P(k, T((.18, .56), (.32, .32), (.5, 0), (.24, 0), (.1, .4))) + P(d, T((.02, .62), (.1, .4), (.06, .12), (-.04, .3))) + P(l, T((-.26, .16), (-.16, .34), (-.04, .3), (-.12, 0), (-.34, 0))) + P(d, T((.06, .12), (.1, .4), (.24, 0), (.08, 0)))
def bits(n, box, seed=2, s=(5, 15), kinds=('gold', 'silver', 'bronze', 'iron', 'clay')):
    r = random.Random(seed); o = ''; x0, y0, x1, y1 = box
    for i in range(n):
        d, k, m, l, h = METAL[kinds[i % len(kinds)]]; q = r.uniform(*s); o += f'<g transform="translate({f(r.uniform(x0,x1))} {f(r.uniform(y0,y1))}) rotate({r.randint(0,360)}) scale({f(q/10)})">' + B(m, 'M-10 4L-6 -9L5 -10L11 2L3 10Z', 2) + P(h, 'M-6 -9L5 -10L0 -1Z') + P(k, 'M11 2L3 10L0 -1Z') + '</g>'
    return o
sky = lambda c, h=342: R(-900, 0, 2700, h, c)
edge = lambda n, h=342: R(-900, 0, 2700, 7, METAL[n][3]) + R(-900, 7, 2700, 3, INK) + R(-900, h - 7, 2700, 7, METAL[n][3]) + R(-900, h - 10, 2700, 3, INK)
def part(n, y, cy, back, extra='', front=''):
    """A strip 340 high on the part of the image that begins at y, in the light of its metal."""
    return DEFS + sky(back) + rays(450, cy, METAL[n][2], .5) + glow('d2g' + n, 450, cy, 420, METAL[n][3], .85) + extra + f'<svg x="-900" y="0" width="2700" height="342" viewBox="-900 0 2700 342"><g transform="translate(450 {f(-y*1.15)}) scale(1.15)">{image(n == "iron")}</g></svg>' + front + edge(n)
def gold():   return part('gold', -6, 170, '#5a3506')
def silver(): return part('silver', 268, 150, '#2c363f')
def bronze(): return part('bronze', 562, 170, '#33170a')
def iron():
    g = R(-900, 318, 2700, 30, '#2a1c14') + bits(60, (-880, 316, 1780, 336), 5, (6, 14), ('clay', 'iron'))
    return part('iron', 912, 250, '#12171b', peak(1330, 330, 900, 300, c=('#3b4249', '#525b64', '#707b86', '#98a4af', '#1e2328')) + peak(-460, 330, 800, 230, c=('#3b4249', '#525b64', '#707b86', '#98a4af', '#1e2328')), g + ''.join(L(f'M{x} {y}L{x+q} {y-q*.42:.0f}', '#ffe9b0', 4, 'opacity=".8"') for x, y, q in ((650, 200, 130), (664, 236, 190), (668, 268, 150))) + bits(26, (470, 150, 660, 310), 9, (6, 15), ('clay', 'iron')) + put(stone(), 618, 280, .92))
def cut():
    """The stone cut out of the mountain without hands (2:34, 45); 180 high."""
    b = DEFS + sky(NIGHT, 182) + rays(450, 90, '#e0a526', .28) + glow('d2c', 450, 84, 260, '#f9d868', .8) + ''.join(peak(x, 186, w, h, c=('#3f4a55', '#5b6875', '#8794a1', '#c2ccd5', '#222a32')) for x, w, h in ((-560, 640, 150), (-120, 560, 130), (1020, 580, 140), (1480, 660, 156)))
    return b + peak(290, 186, 520, 176) + P(INK, 'M330 62L352 40L372 48L388 84L366 104L338 94Z') + put(stone(), 486, 84, .7) + ''.join(L(z, '#ffe9b0', 4) for z in ('M404 66L430 72', 'M402 84L430 86', 'M396 102L432 100')) + edge('gold', 182)
def chaff():
    """All of it broken together, "like chaff from the summer threshing floors; and the wind carried them away" (2:35); 180 high."""
    b = DEFS + sky(NIGHT, 182) + glow('d2w', 450, 90, 520, '#3f5d74', .9)
    for i, (y, a) in enumerate(((36, 16), (66, -14), (98, 18), (130, -16), (156, 12))): b += L(f'M-900 {y}' + ''.join(f'q75 {(-1)**j*a} 150 0' for j in range(18)), ('#6f93ad', '#9fc0d6')[i % 2], 4, 'opacity=".75"')
    return b + bits(230, (-890, 18, 1790, 166), 3, (4, 11)) + edge('silver', 182)
def earth():
    """"And the stone that struck the image became a great mountain and filled the whole earth"; 340 high."""
    c = ('#6a6f5c', '#8d9478', '#b9bd9a', '#fff0c0', '#454b3f')
    b = DEFS + sky('#e9b04a') + rays(450, 60, '#fff0b8', .55) + glow('d2e', 450, 40, 560, '#fffbe6', 1)
    return b + peak(-330, 344, 1500, 214, 1, c) + peak(1240, 344, 1500, 220, 1, c) + peak(450, 346, 1500, 322, 1, c) + edge('gold')
def cover(x0=-1300, x1=2300):
    """The whole image on the plain, and the stone on its way from the mountain; about 640 high."""
    c = ('#22303b', '#2f414f', '#436072', '#6f93a8', '#15212b')
    b = DEFS + rays(410, 170, '#e0a526', .22, 40, 2200) + glow('d2k', 410, 180, 420, '#f9d868', .75) + ''.join(peak(x, 606, w, h, 1, c) for x, w, h in ((-1000, 900, 260), (-330, 860, 220), (1360, 900, 250), (1990, 940, 280))) + peak(820, 606, 760, 400, 1, ('#3a4650', '#566673', '#8297a5', '#cfdde6', '#1d262e'))
    b += R(x0, 600, x1 - x0, 60, '#3a2a1a') + R(x0, 598, x1 - x0, 5, '#e0a526') + f'<g transform="translate(410 26) scale(.485)">{image()}</g>'
    return b + ''.join(L(z, '#ffe9b0', 5, 'opacity=".85"') for z in ('M640 470Q690 400 742 372', 'M662 492Q706 430 764 402', 'M676 520Q730 460 776 440')) + put(stone(), 610, 520, .82)
