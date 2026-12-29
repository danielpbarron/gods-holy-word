"""The drawings of the tract design "185,000 dead in one night" (tools/tracts.py, and its QR code in tools/tract_codes.py), carved in pale stone like the wall
panels of the kings of Assyria: their army on the march, Hezekiahu's letter spread out before Yehvah (2 Kings 19:14), the arrows and shields that never came near
the city (19:32), the camp at night with only light passing over it, early morning (19:35), and Sennacherib going home (19:36). Yehvah's messenger is not drawn.
Our own drawings."""
from tract_kit import *
import re, itertools
_n = itertools.count()
DAY, NIGHT, DAWN = ('#cdbfa9', '#f3eadb', '#7b6d59', '#8b7d68'), ('#76809a', '#a4b0cb', '#363d50', '#475067'), ('#e3bf9f', '#fde8d3', '#92694f', '#a57b60')
bare = lambda s: re.sub(r' (fill|stroke|stroke-width|stroke-linejoin|stroke-linecap|opacity)="[^"]*"', '', s)
def cut(d, p, w=2.2): return f'<path fill="none" stroke="{p[1]}" stroke-width="{w}" stroke-linecap="round" transform="translate(1.300 1.500)" d="{d}"/><path fill="none" stroke="{p[3]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
def relief(sil, p, lines='', deep=1, w=2.2):
    """A shape standing out of the stone: its shadow, its lit edge, itself, and the lines cut into it."""
    i = f'as{next(_n)}'; sil = sil if sil.startswith('<') else f'<path d="{sil}"/>'
    return f'<defs><g id="{i}">{bare(sil)}</g></defs><use href="#{i}" x="{4*deep}" y="{5*deep}" fill="{p[2]}" opacity=".75"/><use href="#{i}" x="{-1.8*deep}" y="{-2.2*deep}" fill="{p[1]}"/><use href="#{i}" fill="{p[0]}"/>' + (cut(lines, p, w) if lines else '')
def stone(p, x0=-900, x1=1800, y0=0, y1=342, seed=1, scale=None):
    """The slab, with its veins; scale: from what height down the signs for hill country are cut."""
    r = random.Random(seed); b = R(x0, y0, x1 - x0, y1 - y0, p[0]) + ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(60,240):.0f}" ry="{r.uniform(16,60):.0f}" fill="{r.choice((p[1],p[2]))}" opacity="{r.uniform(.05,.14):.2f}"/>' for _ in range(int((x1 - x0) * (y1 - y0) / 15000)))
    d = ''
    for _ in range(int((x1 - x0) / 420)):
        x, y = r.uniform(x0, x1), y0; d += f'M{x:.0f} {y}'
        while y < y1: x += r.uniform(-34, 34); y += r.uniform(18, 60); d += f'L{x:.0f} {y:.0f}'
    b += cut(d, p, 1.6).replace('<path', '<path opacity=".6"')
    if scale is not None: b += cut(''.join(f'M{x} {y}a21 19 0 0 1 42 0' for j, y in enumerate(range(scale + 20, y1 + 24, 17)) for x in range(x0 - (j % 2) * 21, x1, 42)), p, 1.8).replace('<path', '<path opacity=".55"')
    return b
def soldier(p, shield=True, spear=True):
    """A soldier of Assyria from the side, 172 high, on 0,0."""
    body = P('', limb([(-5, -56, 11), (-15, -30, 9), (-19, -7, 6)]), 'M-26 -9L-13 -10L-2 -4V1H-26Z', limb([(7, -56, 11), (17, -30, 9), (19, -7, 6)]), 'M12 -9L25 -10L38 -4V1H12Z', 'M-19 -120C-23 -92 -20 -64 -27 -40H27C21 -64 23 -94 18 -120Q0 -128 -19 -120Z', 'M-12 -134C-13 -150 -2 -158 2 -174C6 -158 16 -150 15 -134Z', 'M-11 -136H14L20 -127L15 -124L15 -116H-11Z', 'M-3 -122H15C18 -106 12 -98 4 -96C-3 -102 -5 -112 -3 -122Z')
    b = (relief(P('', 'M40 -186H45V0H40Z', 'M42.500 -212L50 -188L42.500 -178L35 -188Z'), p) if spear else '') + relief(body, p, 'M-12 -134H15M2 -172V-138M-24 -52H25M-22 -46l-2 6M-14 -46l-1 6M-6 -46v6M2 -46v6M10 -46l1 6M18 -46l2 6M7 -130h5M0 -116H15M-1 -110H14M1 -104H12M-19 -98Q0 -92 19 -98M-15 -30l8 2M16 -30l8 0M-20 -16l9 0M14 -16l10 0')
    b += relief(P('', limb([(12, -112, 8), (30, -96, 7), (42, -106, 6)])), p) if spear else ''
    return b + (relief('M-28 -82A28 28 0 1 1 28 -82A28 28 0 1 1 -28 -82Z', p, 'M-21 -82A21 21 0 1 1 21 -82A21 21 0 1 1 -21 -82ZM-12 -82A12 12 0 1 1 12 -82A12 12 0 1 1 -12 -82ZM-4 -82A4 4 0 1 1 4 -82A4 4 0 1 1 -4 -82Z') if shield else '')
def fallen(p):
    """One of them lying dead on his back, one knee up, an arm thrown out; 190 long, on 0,0."""
    b = relief(P('', limb([(-14, -14, 9), (-52, -10, 7.5), (-86, -7, 5)]), 'M-92 -28C-86 -30 -82 -26 -82 -18L-80 -2H-92Z'), p, 'M-60 -14V-4M-70 -13V-3')
    b += relief(P('', limb([(-12, -16, 10), (-38, -46, 8), (-56, -8, 5)]), 'M-74 -6L-62 -14L-50 -10L-51 1H-74Z', 'M-26 -28C-8 -34 24 -36 44 -30C52 -26 52 -6 46 0H-22C-30 -4 -32 -20 -26 -28Z', limb([(38, -26, 7), (62, -40, 6), (88, -36, 5)]), 'M84 -42L100 -40L98 -32L84 -31Z'), p, 'M-16 -30L-18 -1M-9 -31L-11 -1M4 -32Q8 -16 2 -1M44 -30Q36 -16 44 -1M-22 -8H-14M-23 -15H-14M-24 -22H-14M-36 -42l-6 8')
    b += relief(P('', 'M46 -27C50 -34 60 -34 64 -31L68 -37L73 -30C80 -28 82 -22 82 -12C80 -4 70 -2 62 -4C52 -4 46 -10 46 -27Z', 'M74 -31C88 -32 94 -22 116 -16C94 -10 88 -2 74 -3Z'), p, 'M74 -31V-3M80 -31V-3M48 -14Q58 -20 68 -28M50 -9Q60 -14 70 -22M70 -24l3 -1')
    return b + relief(P('', limb([(34, -22, 8), (16, -4, 7), (28, 14, 5)]), 'M22 10L36 9L42 20L26 21Z'), p, 'M24 -14l8 8')
def tent(p): return relief('M-104 0L-66 -66Q-24 -84 -5 -108V-126H5V-108Q24 -84 66 -66L104 0Z', p, 'M-5 -108L-22 0M5 -108L22 0M-104 0L-66 -66Q-24 -84 -5 -108M-66 -66L-72 0M66 -66L72 0M-44 -74L-48 0M44 -74L48 0')
def wall(p, n=5, w=78, h=120, hi=170):
    """The wall of a city: towers and between them wall, stepped teeth on top."""
    d, g = '', ''; x = -n * w / 2; teeth = lambda a, b, y: ''.join(f'M{u} {y}v-8h6v-8h8v8h6v8z' for u in range(int(a) + 2, int(b) - 18, 24))
    for i in range(n): t = hi if i % 2 == 0 else h; u = x + i * w; e = 6 if i % 2 == 0 else 0; d += f'M{u-e} 0V{-t}H{u+w+e}V0Z' + teeth(u - e, u + w + e, -t + 1); g += ''.join(f'M{u-e} {-t+q}H{u+w+e}' for q in range(16, t, 20)) + (f'M{u+w/2-13} {-t+52}V{-t+34}Q{u+w/2} {-t+18} {u+w/2+13} {-t+34}V{-t+52}Z' if i % 2 == 0 else '')
    return relief(P('', d), p, g)
def star(p, x, y, r): return put(relief(poly([(math.cos(i * math.pi / 8) * (r if i % 2 == 0 else r * .42), math.sin(i * math.pi / 8) * (r if i % 2 == 0 else r * .42)) for i in range(16)]), p, '', .6), x, y, 1)
def used(i, s): return f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({x} {y})' + (f' rotate({a})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>'
def light(i, x, y0, y1, w0, w1, o=.7, m=.1):
    """Only light, from above, with soft edges."""
    return lin(i, ((0, ('#ffffff', o * m)), (.5, ('#fff8e4', o * .19)), (.7, ('#fff8e4', o * .3)), (.85, ('#fff6dc', o * .22)), (1, ('#fff6dc', 0))), 0, y0, 0, y1) + ''.join(P(f'url(#{i})', f'M{x-w0*k:.0f} {y0}H{x+w0*k:.0f}L{x+w1*k:.0f} {y1}H{x-w1*k:.0f}Z') for k in (1.12, 1, .88, .76, .6))
def cover(x0=-1300, x1=2300, y0=-900):
    p = NIGHT; b = stone(p, x0, x1, y0, 700, 3) + ''.join(star(p, x, y, q) for x, y, q in ((250, -4, 15), (690, 24, 17), (610, -52, 12), (330, -60, 13), (60, 20, 18), (-120, -40, 14), (-300, 40, 18), (860, -30, 15), (1040, 50, 18), (1240, -20, 14), (-520, -10, 16), (1450, 30, 17), (-760, 40, 15), (1700, -20, 16)))
    b += relief(f'M{x0} 330C-500 300 -100 300 120 262C260 236 330 222 450 220C570 222 640 236 780 262C1000 300 1400 300 {x1} 330V720H{x0}Z', p, ''.join(f'M{x} {y}a19 17 0 0 1 38 0' for j, y in enumerate(range(262, 330, 15)) for x in range(int(200 - (y - 262) * 6), int(700 + (y - 262) * 6), 38)))
    b += put(wall(p, 5, 70, 96, 138), 450, 226, 1); d, T = used('asct', tent(p)); e, F = used('ascf', fallen(p)); s, S_ = used('ascs', soldier(p, True, True)); b += d + e + s
    b += ''.join(T(x, 408, .84) for x in range(-1200, 2300, 212) if True) + ''.join(T(x, 462, 1) for x in range(-1090, 2300, 236))
    b += light('ascl', 450, -300, 640, 60, 330, .62) + glow('ascg', 450, 470, 330, '#fff6dc', .42)
    r = random.Random(5); return b + ''.join(F(x + r.randint(-8, 8), y, k, r.choice((1, -1))) for y, k, st, o in ((512, .84, 178, 0), (566, .98, 206, 90), (626, 1.12, 236, 24)) for x in range(x0 + o, x1, st))
def one():
    """The army of the king of Assyria."""
    p = DAY; b = stone(p, seed=11) + relief('M-910 306H1810V350H-910Z', p) + cut('M-900 26H1800M-900 34H1800', p); d, S_ = used('as1s', soldier(p))
    return b + d + ''.join(S_(x, 308 - (i % 2) * 7, 1.22) for i, x in enumerate(range(-870, 1800, 82)))
def two():
    """Hezekiahu went up to Yehvah's house and spread out the letters before Yehvah."""
    p = DAY; b = stone(p, seed=21) + relief('M-910 286H1810V350H-910Z', p, ''.join(f'M{x} 286L{450+(x-450)*1.5:.0f} 350' for x in range(-900, 1800, 74)))
    col = relief('M-26 0V-14H-18V-226H-30C-40 -236 -40 -250 -34 -262H34C40 -250 40 -236 30 -226H18V-14H26V0Z', p, 'M-8 -20V-222M8 -20V-222M-30 -226H30M-34 -250H34M-26 -14H26'); b += ''.join(put(col, x, 288, 1) for x in (130, 770, -190, 1090, -510, 1410, -830, 1730))
    b += light('as2l', 540, 0, 300, 110, 170, .8, .3) + put(relief('M-108 -8L96 -30L132 10L-92 38Z', p, 'M-78 2L84 -16M-72 10L92 -7M-68 18L98 1M-62 26L104 10'), 526, 292, 1) + put(relief('M-120 -14C-108 -20 -100 -14 -98 -6L-84 38C-84 46 -98 48 -102 42L-120 0Z', p, 'M-112 -10L-94 40'), 526, 292, 1) + put(relief('M88 -36C98 -42 108 -38 110 -30L140 8C142 16 130 20 124 14L92 -24Z', p, 'M98 -32L132 12'), 526, 292, 1)
    man = P('', 'M-84 0C-92 -26 -78 -56 -50 -66C-24 -74 -2 -66 10 -46L28 -8L24 0Z', limb([(0, -46, 13), (34, -30, 10), (74, -16, 7)]), 'M70 -24L92 -14L90 -6L68 -8Z', 'M8 -50C6 -70 22 -82 38 -76C50 -72 54 -60 50 -50L52 -42L42 -34C32 -30 16 -34 8 -50Z', 'M12 -66C16 -84 38 -88 48 -74L44 -62L16 -54Z')
    return b + put(relief(man, p, 'M-74 -6Q-70 -44 -40 -58M-54 -4Q-54 -34 -26 -52M-32 -4Q-34 -26 -12 -40M-10 -4L-6 -24M14 -62L48 -72M12 -56L46 -65M40 -52l5 -1M22 -38Q32 -36 40 -40M-78 -10H22'), 340, 296, 1.16)
def arrows():
    p = DAY; b = stone(p, y1=182, seed=31); a = relief('M-60 -2.500H44V-10L66 0L44 10V2.500H-60L-70 10H-82L-72 0L-82 -10H-70Z', p, 'M-78 -7L-68 0L-78 7'); q = relief('M-38 0A38 38 0 1 1 38 0A38 38 0 1 1 -38 0Z', p, 'M-29 0A29 29 0 1 1 29 0A29 29 0 1 1 -29 0ZM-18 0A18 18 0 1 1 18 0A18 18 0 1 1 -18 0ZM-6 0A6 6 0 1 1 6 0A6 6 0 1 1 -6 0Z'); d, A_ = used('as3a', a); e, Q = used('as3q', q)
    return b + d + e + ''.join(A_(x, y) for x in range(-770, 1800, 260) for y in (46, 91, 136)) + ''.join(Q(x, 91, 1.4) for x in range(-900, 1830, 260))
def three():
    """On that night Yehvah's messenger went out and struck in the camp of Assyria."""
    p = NIGHT; b = stone(p, seed=41) + ''.join(star(p, x, y, q) for x, y, q in ((280, 40, 13), (620, 54, 15), (180, 66, 11), (740, 34, 12), (30, 40, 14), (-140, 60, 12), (900, 60, 14), (1060, 36, 12), (-330, 38, 14), (1250, 56, 14), (-560, 60, 13), (1460, 40, 13), (-780, 40, 14), (1680, 60, 12)))
    d, T = used('as4t', tent(p)); e, F = used('as4f', fallen(p)); b += relief('M-910 220H1810V350H-910Z', p) + d + e + ''.join(T(x, 226, .92) for x in range(-880, 1800, 222)) + ''.join(T(x, 262, 1.06) for x in range(-769, 1800, 222))
    return b + light('as4l', 450, 0, 335, 70, 300, .85, .2) + glow('as4g', 450, 210, 260, '#fff6dc', .5) + ''.join(F(x, 318, 1.08, 1 if i % 2 else -1) for i, x in enumerate(range(-860, 1800, 218)))
def helms():
    """Their arms lying where they fell."""
    p = NIGHT; h = relief('M-34 0C-36 -32 -10 -48 0 -84C10 -48 36 -32 34 0Q0 10 -34 0Z', p, 'M-34 -8Q0 2 34 -8M-32 -18Q0 -8 32 -18M0 -80V-14'); d, H = used('as5h', h)
    e, Q = used('as5q', relief('M-38 0A38 38 0 1 1 38 0A38 38 0 1 1 -38 0Z', p, 'M-29 0A29 29 0 1 1 29 0A29 29 0 1 1 -29 0ZM-18 0A18 18 0 1 1 18 0A18 18 0 1 1 -18 0ZM-6 0A6 6 0 1 1 6 0A6 6 0 1 1 -6 0Z')); g, W = used('as5w', relief('M-120 -3H96V3H-120ZM92 0C100 -14 112 -12 136 0C112 12 100 14 92 0Z', p, 'M96 0H130'))
    b = stone(p, y1=182, seed=51) + d + e + g; r = random.Random(53)
    for x in range(-900, 1830, 270): b += W(x + 40, 132, 1, 1, -9) + W(x + 150, 60, 1, -1, 12) + Q(x + 70, 78, 1.25) + H(x + 190, 158, 1.1, 1, 14) + H(x - 8, 118, 1.1, 1, -72) + Q(x + 262, 124, .95)
    return b
def four():
    """And in the early morning they arose, and behold, all of them, dead corpses."""
    p = DAWN; b = stone(p, seed=61) + rays(450, 128, 1500, 46, '#fff3dc', .4, math.pi, math.tau, .5) + relief('M390 130A60 60 0 0 1 510 130Z', p, 'M402 130A48 48 0 0 1 498 130M420 130A30 30 0 0 1 480 130') + relief('M-910 130C-500 116 -100 138 450 128S1400 116 1810 130V350H-910Z', p)
    d, F = used('as6f', fallen(p)); r = random.Random(63); b += d
    return b + ''.join(F(x + r.randint(-7, 7), y, k, r.choice((1, -1))) for y, k, st, o in ((166, .56, 118, 0), (206, .74, 152, 60), (256, .94, 192, 20), (318, 1.18, 240, 100)) for x in range(-930 + o, 1830, st))
def home():
    """And Sennacherib set out, and went, and returned, and dwelt in Nineveh."""
    p = DAY; b = stone(p, seed=71, scale=None) + relief('M-910 292H1810V350H-910Z', p, ''.join(f'M{x} 312h34M{x+50} 330h26' for x in range(-900, 1800, 92)))
    b += put(wall(p, 11, 84, 130, 190), 1028, 294, 1); ch = relief(P('', 'M-60 -84H0C8 -84 10 -60 14 -36H-54Z', 'M0 -46H120V-39H0Z', 'M-52 0A30 30 0 1 1 8 0A30 30 0 1 1 -52 0Z'), p, 'M-44 0A22 22 0 1 1 0 0A22 22 0 1 1 -44 0ZM-22 -22V22M-44 0H0M-38 -16L-6 16M-38 16L-6 -16M-54 -72H4M-56 -48H10')
    return b + put(ch, 306, 264, 1.06) + put(soldier(p, False, False), 281, 223, .72) + put(steed(p), 450, 292, 1.02) + ''.join(cut(f'M{x} 318q14 -10 28 0', p, 2) for x in range(-880, 250, 64))
def steed(p):
    """A horse going slowly, its head low; 130 high, on 0,0."""
    return relief(P('', limb([(-50, -60, 12), (-58, -32, 6.5), (-56, -4, 5)]), 'M-62 -6H-50L-46 1H-62Z', limb([(-38, -58, 12), (-32, -30, 6.5), (-38, -4, 5)]), 'M-44 -6H-32L-28 1H-44Z', limb([(34, -58, 11), (38, -30, 6), (34, -4, 5)]), 'M28 -6H40L44 1H28Z', limb([(46, -60, 11), (58, -34, 6), (52, -5, 5)]), 'M46 -7H58L62 0H46Z', 'M-62 -72C-64 -96 -44 -100 -20 -96C6 -94 28 -100 44 -96C58 -92 62 -72 54 -58C40 -44 -40 -42 -54 -52C-60 -58 -62 -64 -62 -72Z', limb([(40, -84, 19), (66, -96, 14), (84, -90, 11)]), 'M76 -106C90 -108 100 -94 104 -72C104 -64 94 -62 90 -70L76 -86Z', limb([(-58, -86, 6), (-74, -66, 6), (-76, -34, 3)])), p, 'M44 -104Q60 -112 78 -106M50 -98l4 -9M60 -102l3 -9M70 -104l3 -8M92 -92l3 4M78 -100L96 -70M-46 -88Q-52 -70 -44 -56M28 -92Q38 -74 32 -56M36 -96L46 -48')
