"""The drawings of the tract design "Korah's rebellion" (tools/tracts.py, and its QR code in tools/tract_codes.py): the earth cut open to be seen from the side,
deeper with every picture. The tents of Korah, Dathan and Abiram going down (Numbers 16:27-32), all their property, the fire-pans of the 250 men and the fire that
went out from Yehvah (16:35), the plates hammered out of them for the altar (16:38-39), the way down to Sheol, and the earth covering them (16:33). Our own
drawings; nobody's face is seen."""
from tract_kit import *
import re
INK, SAND, CREAM, BRONZE = '#2a120c', '#efc57d', '#fdf0d6', '#c98a3a'
BEDS = [('#dfa253', 'dot'), ('#c97a3c', 'pebble'), ('#b0592f', 'brick'), ('#91422a', 'dash'), ('#6f3126', 'wave'), ('#4c2220', 'vee'), ('#2d1417', 'dot'), ('#180a0d', 'none')]
PIT = '#120608'
def bed(i, y0, y1, seed=1, x0=-900, x1=1800):
    """One layer of the earth with its own marks, as in a drawing of what lies under the ground."""
    c, kind = BEDS[i]; r = random.Random(seed * 31 + i); top = lambda x: y0 + 9 * math.sin(x * .011 + seed + i) + 5 * math.sin(x * .027 + i * 2)
    b = P(c, poly([(x, round(top(x), 1)) for x in range(x0, x1 + 1, 45)] + [(x1, y1 + 20), (x0, y1 + 20)])) + L('M' + 'L'.join(f'{x} {top(x):.1f}' for x in range(x0, x1 + 1, 45)), INK, 4); lite, dark, d, e = '', '', '', ''
    n = int((x1 - x0) * (y1 - y0) / {'dot': 900, 'pebble': 2300, 'brick': 1, 'dash': 1700, 'wave': 1, 'vee': 2300, 'none': 1e9}[kind])
    at = lambda: (r.uniform(x0, x1), r.uniform(y0 + 22, y1))
    if kind == 'dot': d = ''.join(f'M{x:.0f} {y:.0f}h.1' for x, y in (at() for _ in range(n))); return b + f'<path d="{d}" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".38"/>'
    if kind == 'pebble': return b + '<g opacity=".95">' + ''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(9,21):.0f}" ry="{r.uniform(6,13):.0f}" fill="{r.choice(("#e2a565","#a85c2c","#d89250"))}" stroke="{INK}" stroke-width="2.4"/>' for x, y in (at() for _ in range(n))) + '</g>'
    if kind == 'brick': d = ''.join(f'M{x0} {y}H{x1}' + ''.join(f'M{x} {y}v26' for x in range(x0 + (j % 2) * 34 + r.randint(-6, 6), x1, 68)) for j, y in enumerate(range(int(y0) + 26, int(y1) + 10, 26)))
    if kind == 'dash': d = ''.join(f'M{x:.0f} {y:.0f}h{r.randint(16,40)}' for x, y in (at() for _ in range(n)))
    if kind == 'wave': d = ''.join(f'M{x0 + (j % 2) * 24} {y}' + 'q12 -9 24 0t24 0' * int((x1 - x0) / 48 + 1) for j, y in enumerate(range(int(y0) + 24, int(y1) + 10, 24)))
    if kind == 'vee': d = ''.join(f'M{x:.0f} {y:.0f}l9 12l9 -12' for x, y in (at() for _ in range(n)))
    return b + L(d, INK, 3, 'opacity=".5"')
def crack(y0, y1, w0, w1, seed=1, cx=450, glow_=None, step=24):
    """The mouth of the earth, from y0 down to y1."""
    r = random.Random(seed); n = max(2, int((y1 - y0) / step)); L_, R_ = [], []
    for i in range(n + 1): t = i / n; y = y0 + (y1 - y0) * t; w = w0 + (w1 - w0) * t; L_.append((cx - w / 2 + r.uniform(-15, 15), y)); R_.append((cx + w / 2 + r.uniform(-15, 15), y))
    p = poly(L_ + R_[::-1]); i = f'kr{seed}{int(y0)}{cx}'; b = lin(i, ((0, PIT), (1, glow_ or PIT)), 0, y0, 0, y1) + P(f'url(#{i})', p)
    side = lambda q, s: P('#00000055', poly(q + [(x + s * r.uniform(9, 20), y) for x, y in q[::-1]])); return b + side(L_, 1) + side(R_, -1) + L('M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in L_), INK, 6) + L('M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in R_), INK, 6)
def tent(c='#8a2f1f', s='#e9d3a4', k=1):
    """A tent of the camp, 130 high, on 0,0."""
    return B(c, 'M-118 0L-70 -92Q-34 -104 0 -132Q34 -104 70 -92L118 0Z', 4, INK) + ''.join(P(s, f'M{a} {b}L{c_} {d}L{e} 0H{g}Z') for a, b, c_, d, e, g in ((-58, -95, -42, -101, -62, -88), (42, -101, 58, -95, 88, 62))) + B(PIT, 'M-22 0L-3 -92H3L24 0Z', 3, INK) + L('M-3 -92L-34 0', s, 4) + L('M0 -132V-150M-70 -92L-136 4M70 -92L136 4', INK, 3.4) + L('M-118 0L-70 -92Q-34 -104 0 -132Q34 -104 70 -92L118 0Z', INK, 4)
ROBE = (('#e8d6b0', '#a8321c'), ('#3f6f86', '#f0c060'), ('#a8451f', '#f3dfb4'), ('#6d7a3c', '#f3dfb4'), ('#7a4a74', '#f0c060'))
def man(i=0, arms=(140, 150), staff=None): c, s = ROBE[i % 5]; return person(c, '#9a6038', s, s, arms, staff, w=2.6, e=INK)
def runner(i=0):
    """One of those who fled at the sound of them."""
    c, s = ROBE[i % 5]; return B('#9a6038', limb([(-6, -40, 6), (-26, -22, 5), (-44, -24, 4)]), 2.6, INK) + B('#9a6038', limb([(6, -40, 6), (22, -22, 5), (22, 0, 4)]), 2.6, INK) + B('#9a6038', limb([(-4, -76, 5), (-24, -62, 4.4), (-36, -74, 3.8)]), 2.6, INK) + B(c, 'M-2 -86C-14 -74 -22 -46 -26 -26L26 -30C24 -50 20 -74 14 -86Z', 2.6, INK) + B(s, 'M-6 -84C-8 -104 2 -112 12 -110C22 -108 24 -98 20 -84Q8 -76 -6 -84Z', 2.6, INK) + B('#9a6038', limb([(12, -76, 5), (30, -66, 4.4), (44, -80, 3.8)]), 2.6, INK)
def jar(c='#b5602c'): return B(c, 'M-15 -5C-44 -26 -40 -70 -12 -82L-17 -98H17L12 -82C40 -70 44 -26 15 -5Z', 3.4, INK) + L('M-32 -56Q0 -46 32 -56M-34 -44Q0 -34 34 -44', INK, 3) + L('M-15 -90C-34 -92 -38 -72 -28 -66M15 -90C34 -92 38 -72 28 -66', INK, 4)
def chest(): return B('#7a4422', 'M-52 0V-46H52V0Z', 3.4, INK) + B('#93562c', 'M-56 -46C-54 -72 54 -72 56 -46Z', 3.4, INK) + L('M-28 0V-64M28 0V-64', BRONZE, 7) + B(BRONZE, 'M-9 -54H9V-34H-9Z', 2.6, INK) + C(0, -45, 3, INK)
def rug(): return B('#a8321c', 'M-70 -10L58 -26L70 14L-58 30Z', 3.4, INK) + L('M-58 0L52 -14M-54 18L62 4', '#f0c060', 4) + L('M-64 4l12 -2M-60 14l12 -2M-56 24l12 -2M58 -16l10 -2M62 -4l10 -2M64 6l10 -2', CREAM, 3)
def bowl(c='#c98a3a'): return B(c, 'M-34 -26H34C32 -6 18 0 0 0S-32 -6 -34 -26Z', 3.2, INK) + f'<ellipse cx="0" cy="-26" rx="34" ry="7" fill="{INK}"/>'
def stool(): return B('#93562c', 'M-32 -40H32V-28H-32Z', 3.2, INK) + L('M-24 -28L-32 0M24 -28L32 0M-28 -13H28', INK, 8) + L('M-24 -28L-32 0M24 -28L32 0M-28 -13H28', '#93562c', 3.4)
def pan():
    """A fire-pan of bronze: a flat tray with a long handle, burning coals in it."""
    return L('M30 -14L112 -30', INK, 14) + L('M30 -14L112 -30', BRONZE, 7) + f'<circle cx="118" cy="-31" r="7" fill="none" stroke="{INK}" stroke-width="10"/><circle cx="118" cy="-31" r="7" fill="none" stroke="{BRONZE}" stroke-width="4"/>' + ''.join(turn(B(c, 'M-9 6L-11 -5L-1 -10L10 -5L9 6Z', 2.6, INK), x, y, a, 1) for x, y, c, a in ((-32, -30, '#ff7a1e', 10), (-14, -34, '#ffd257', -20), (4, -35, '#ff9a2e', 30), (20, -30, '#e2461c', 0), (-22, -27, '#ffb347', 40), (0, -26, '#ff7a1e', 12))) \
        + B(BRONZE, 'M-50 -28L36 -28L30 0H-42Z', 3.6, INK) + L('M-43 -18H33', '#f0c878', 3) + ''.join(C(x, -8, 2.6, INK) for x in (-32, -14, 4, 22))
def stones(x0, x1, y0, y1, n, seed, c=('#91422a', '#c97a3c', '#6f3126', '#dfa253')): r = random.Random(seed); return ''.join(put(rock(r.uniform(6, 17), seed * 50 + i, r.choice(c), None, None, 2.8, INK), r.uniform(x0, x1), r.uniform(y0, y1), 1) for i in range(n))
def cover(x0=-1300, x1=2300, y0=-900):
    sky = lin('krs', ((0, '#5b2418'), (.5, '#c4532a'), (.8, '#f0a04b'), (1, '#f7cf86')), 0, y0, 0, 300); b = sky + R(x0, y0, x1 - x0, 1240, 'url(#krs)') + '<g transform="translate(0 -118)">' + hills(262, '#b0592f', 60, 170, 4, x0, x1, 700, 4, INK) + hills(290, '#d08a4a', 34, 130, 9, x0, x1, 700, 4, INK)
    b += ''.join(put(tent(c, '#f3dfb4'), x, 318, .42) for x, c in ((-560, '#3f6f86'), (-420, '#7a4a74'), (-300, '#8a2f1f'), (1180, '#3f6f86'), (1310, '#8a2f1f'), (1440, '#6d7a3c'), (-700, '#6d7a3c'), (1580, '#7a4a74'), (60, '#6d7a3c'), (850, '#3f6f86')))
    b += bed(0, 330, 430, 1, x0, x1) + bed(1, 420, 520, 2, x0, x1) + bed(2, 512, 640, 3, x0, x1) + bed(3, 632, 860, 4, x0, x1) + crack(322, 840, 330, 214, 5, 450, '#7a1a10')
    b += P(SAND, f'M{x0} 316H276L300 326L286 344H{x0}ZM{x1} 316H626L604 326L618 344H{x1}Z') + L(f'M{x0} 316H276L300 326L286 344H{x0}M{x1} 316H626L604 326L618 344H{x1}', INK, 4)
    b += turn(tent('#8a2f1f'), 330, 380, 27, 1.02) + turn(tent('#3f6f86', '#f3dfb4'), 590, 350, -33, .92) + turn(tent('#7a4a74', '#f0c060'), 462, 560, 14, .66)
    b += turn(man(0, (150, 140)), 470, 402, -14, 1.02) + turn(man(3, (120, 165)), 392, 498, 32, .86) + turn(man(1, (160, 130)), 536, 470, -40, .86) + turn(man(2), 430, 646, 160, .7) + turn(man(4), 500, 656, -150, .66) + turn(man(0, (150, 150)), 462, 742, 24, .56) + stones(340, 570, 330, 760, 28, 7)
    return b + ''.join(put(runner(i), x, y, k, g) for i, (x, y, k, g) in enumerate(((208, 318, .9, -1), (140, 322, 1, -1), (688, 318, .9, 1), (756, 322, 1, 1), (40, 318, .94, -1), (-50, 324, 1, -1), (860, 324, .94, 1), (950, 320, 1, 1), (-170, 320, 1, -1), (1070, 322, 1, 1), (-290, 324, .94, -1), (1190, 320, .94, 1), (-460, 322, 1, -1), (1350, 322, 1, 1), (-620, 320, 1, -1), (1520, 322, 1, 1)))) + '</g>'
def side(b, x, k=1): return b
def one():
    """The earth opened her mouth and swallowed them, and their houses."""
    b = bed(1, -20, 170, 11) + bed(2, 160, 342, 12) + crack(-10, 352, 330, 300, 13)
    b += turn(tent('#6d7a3c', '#f3dfb4'), 366, 176, -24, .8) + turn(tent(), 556, 292, 32, .72) + turn(man(0), 508, 118, 24, .92) + turn(man(1, (165, 120)), 404, 300, -30, .92) + turn(man(3), 396, 60, 20, .8)
    return b + stones(320, 580, 0, 340, 20, 14) + stones(-900, 250, 20, 330, 26, 15, ('#a85c2c', '#8b4a28')) + stones(650, 1800, 20, 330, 26, 16, ('#a85c2c', '#8b4a28'))
def two():
    """And all the property."""
    b = bed(2, -20, 60, 21) + bed(3, 50, 342, 22) + crack(-10, 352, 300, 280, 23)
    b += turn(jar(), 380, 130, 34, .92) + turn(chest(), 508, 118, -18, .96) + turn(rug(), 440, 196, 12, .92) + turn(bowl(), 560, 208, 40, .9) + turn(jar('#8a3a1c'), 516, 306, 158, .8) + turn(stool(), 372, 290, -28, .9) + turn(bowl('#d8a04e'), 440, 290, -160, .8) + turn(pan(), 440, 62, 20, .7)
    return b + stones(330, 570, 0, 340, 18, 24)
def three():
    """And they went down alive to Sheol."""
    b = bed(3, -20, 50, 31) + bed(4, 40, 220, 32) + bed(5, 210, 342, 33) + crack(-10, 352, 270, 230, 34, glow_='#6d1610')
    b += ''.join(turn(man(i, (150, 150)), x, y, a, k) for i, x, y, a, k in ((0, 402, 84, 20, .7), (2, 498, 120, -36, .66), (4, 430, 190, 150, .6), (1, 512, 224, 24, .56), (3, 396, 262, -28, .5), (0, 470, 296, 170, .46)))
    return b + stones(350, 550, 0, 340, 18, 35, ('#4c2220', '#6f3126'))
def four():
    """Deeper still."""
    b = R(-900, 0, 2700, 342, '#180a0d') + bed(6, -20, 130, 41) + bed(7, 120, 342, 42) + crack(-10, 352, 220, 420, 43, glow_='#a8281a') + rad('krd', 450, 360, 520, ((0, ('#ff7a2e', .85)), (.3, ('#c4321c', .6)), (1, ('#3a0c0c', 0)))) + R(-900, 0, 2700, 342, 'url(#krd)')
    b += ''.join(turn(dark(man(i, (150, 150))), x, y, a, k) for i, x, y, a, k in ((1, 414, 66, 24, .5), (0, 486, 104, -40, .44), (3, 428, 158, 160, .38), (2, 498, 190, 30, .34), (4, 452, 226, -24, .28), (1, 420, 262, 150, .22), (3, 478, 284, 20, .18)))
    return b + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{q:.1f}" fill="{c}"/>' for x, y, q, c in ((random.Random(i).uniform(250, 650), random.Random(i + 50).uniform(20, 330), random.Random(i + 99).uniform(1.4, 3.6), ('#ffb35a', '#ff7a2e', '#ffd98a')[i % 3]) for i in range(70)))
dark = lambda s: re.sub('|'.join(q for p in ROBE for q in p) + '|#9a6038|#2a1a12', '#1c0707', s).replace(INK, '#e2461c')
def pans():
    """The fire-pans of the 250 men, and the fire that went out from Yehvah."""
    b = lin('krf', ((0, '#ffe9a0'), (.4, '#ffb035'), (1, '#c4321c')), 0, 0, 0, 182) + R(-900, 0, 2700, 182, 'url(#krf)'); r = random.Random(51)
    b += ''.join(put(tongue(r.uniform(90, 170), c, 1.1, r.random()), x + r.uniform(-10, 10), 190, 1) for c, st in (('#e2461c', 44), ('#ff8a2a', 52), ('#ffcf55', 66)) for x in range(-900, 1830, st))
    return b + ''.join(turn(pan(), x, y, a, .92, g) for x, y, a, g in ((x + r.uniform(-8, 8), (112, 150)[i % 2], r.uniform(-24, 24), (1, -1)[i % 3 == 0]) for i, x in enumerate(range(-870, 1820, 116))))
def plates():
    """The pans hammered out into plates for the altar, for a sign."""
    r = random.Random(61); b = R(-900, 0, 2700, 182, '#8a5a20')
    for x in range(-900, 1800, 150):
        b += lin(f'krp{x}', ((0, '#e9b45c'), (.5, '#c98a3a'), (1, '#96621f')), x, 0, x + 60, 182) + f'<rect x="{x+5}" y="12" width="140" height="158" rx="7" fill="url(#krp{x})" stroke="{INK}" stroke-width="4"/>'
        b += ''.join(f'<ellipse cx="{x+u+r.uniform(-4,4):.0f}" cy="{v+r.uniform(-4,4):.0f}" rx="{r.uniform(7,11):.0f}" ry="{r.uniform(6,9):.0f}" fill="{r.choice(("#f3cd80","#a86f28","#dba650"))}" opacity=".5"/>' for u in range(26, 134, 20) for v in range(34, 160, 20)) + ''.join(C(x + u, v, 4.4, '#f6dca0', 2.4, INK) for u in (18, 132) for v in (26, 156))
    return b
def closed():
    """And the earth covered them, and they perished from among the assembly."""
    b = lin('krc', ((0, '#f0a04b'), (1, '#f9dda4')), 0, 0, 0, 160) + R(-900, 0, 2700, 200, 'url(#krc)') + hills(150, '#d08a4a', 50, 170, 6, w=4, e=INK) + bed(0, 200, 270, 71) + bed(1, 262, 342, 72) + P(SAND, 'M-900 176H1800V206H-900Z') + L('M-900 176H1800M-900 206H1800', INK, 4)
    b += L('M450 178l-14 24l22 20l-18 30l20 26l-14 34l16 34', INK, 5) + L('M330 190l40 4M560 192l38 -4M410 184l-20 8M492 184l24 7', INK, 3) + ''.join(turn(L('M0 0V-26', INK, 8) + L('M0 0V-26', '#93562c', 4), x, 182, a, 1) for x, a in ((352, -24), (556, 28), (300, 12))) + L('M352 176q-30 20 -60 4', INK, 3)
    return b + ''.join(put(man(i, (14, 14)), x, 200 - (i % 2) * 5, .92) for i, x in enumerate((90, 40, -14, -70, 810, 862, 918, 972, -130, -186, 1030, 1086, -250, 1150, -310, 1210, -380, 1280)))
