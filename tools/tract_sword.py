"""The drawings of the tract design "The sword" (tools/tracts.py, and its QR code in tools/tract_codes.py): bright yellow with black stripes, a drawn sword,
paper screens lit blue from behind, bamboo, a rack of swords, and a garden in the snow at night. Our own drawings, with nothing taken from any film. Nobody is
in them and there is no blood: the sword is the Lord's (Revelation 19:15)."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, YELLOW, GOLD, RED, BLUE, PALE, SNOW, NIGHT, STEEL, WOOD, PAPER = '#0b0b0d', '#ffd400', '#e5a900', '#d0161c', '#2456c4', '#bcd6ff', '#f4f8ff', '#0c1738', '#cfd8e2', '#3a1f12', '#fff3c0'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = (G('nt', ((0, '#070d22', 1), (1, '#2a4a8c', 1))) + G('bl', ((0, '#ffffff', 1), (.5, '#e4ecf4', 1), (.52, '#9fb0c2', 1), (1, '#dfe7ef', 1))) + G('sc', ((0, '#1f56d8', 1), (.6, '#4f8cf5', 1), (1, '#a9ccff', 1))) + G('su', ((0, '#ffd400', 1), (1, '#f08a1c', 1))))
def sword(e=INK, w=5):
    """A drawn sword lying flat, point to the right; the guard at 0,0, the blade 470 long, the handle 150."""
    b = B('url(#bl)', 'M6 -13C160 -22 320 -34 452 -66C456 -52 448 -40 436 -30C320 -2 160 12 6 13Z', w, e) + L('M20 -1C160 -5 310 -19 430 -47', '#7c8ea2', 3) + L('M18 7'+''.join(f'q{7} {-7} 14 {f(-(.6+i*.17))}t14 {f(-(.6+i*.17)-.4)}' for i in range(14)), '#8fa1b5', 2.500)
    b += B(INK, 'M-6 -15H-138C-146 -15 -148 17 -138 17H-6Z', w, e) + ''.join(B(YELLOW, f'M{x} 1L{x+9} -11L{x+18} 1L{x+9} 13Z', 0, 'none') for x in range(-132, -18, 23)) + B(GOLD, 'M-146 -17H-132V19H-146C-154 14 -154 -12 -146 -17Z', w * .8, e)
    return b + B(GOLD, 'M-8 -34H6V34H-8Z', w, e) + B(RED, 'M6 -15H18V15H6Z', w * .8, e)
def sheath(e=INK): return B(RED, 'M0 -13C160 -22 320 -34 452 -66C462 -50 452 -36 436 -28C320 -2 160 12 0 13Z', 5, e) + B(GOLD, 'M0 -16H16V16H0ZM428 -62L452 -68C464 -50 452 -34 434 -26Z', 4, e) + L('M70 -18L86 12M92 -20L108 10', GOLD, 6) + L('M30 -9C160 -14 310 -28 420 -52', '#f2646a', 4)
def bamboo(h=360, c='#0f2350', s=1, k=0):
    """One stalk of bamboo; stands on 0,0."""
    b = L(f'M0 0V{-h}', c, 17); n = 6
    for i in range(1, n): y = -h * i / n; b += L(f'M-11 {f(y)}H11', c, 6)
    q = random.Random(k)
    for i in range(2, n): y = -h * i / n; d = 1 if (i + k) % 2 else -1; b += L(f'M0 {f(y)}Q{30*d} {f(y-26)} {62*d} {f(y-22)}', c, 4) + ''.join(P(c, f'M{f((26+j*13)*d)} {f(y-20)}Q{f((40+j*13)*d)} {f(y-4+j*4)} {f((62+j*15)*d)} {f(y+16+j*5)}Q{f((34+j*13)*d)} {f(y+8)} {f((26+j*13)*d)} {f(y-20)}Z') for j in range(3))
    return b
def screens():
    """Sliding paper screens with blue light behind them and bamboo's shadow on them; 340 high."""
    b = R(-900, 0, 2700, 342, INK)
    for i, x in enumerate(range(-890, 1800, 178)):
        b += R(x, 26, 168, 246, 'url(#sc)')
    b += '<g opacity=".8">' + ''.join(put(bamboo(300, '#143a94', k=i), x, 286, .95) for i, x in enumerate((210, 262, 640, 1000, 1056, 1420, -80, -140, -520, 1650, -790))) + '</g>'
    for x in range(-890, 1800, 178): b += L(''.join(f'M{x+k} 26V272' for k in (56, 112)) + ''.join(f'M{x} {y}H{x+168}' for y in (75, 124, 173, 222)), INK, 4) + R(x - 10, 0, 10, 290, WOOD)
    b += R(-900, 0, 2700, 24, WOOD) + R(-900, 268, 2700, 16, WOOD) + R(-900, 284, 2700, 58, '#16306e') + ''.join(P('#4f8cf5', f'M{x} 284H{x+168}L{x+210+(x-366)*.12:.0f} 342H{x-40+(x-366)*.12:.0f}Z').replace('/>', ' opacity=".55"/>') for x in range(-890, 1800, 178))
    return b
def rack():
    """Swords in their sheaths on a rack; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#su)') + R(-900, 306, 2700, 36, INK)
    for x in (180, -520, 880, 1580): b += ''.join(B(WOOD, f'M{x+k-13} 312V34H{x+k+13}V312Z') for k in (60, 470)) + B(WOOD, f'M{x-4} 312H{x+534}V296H{x-4}Z') + ''.join(put(o, x + 36, y, 1.02) for o, y in ((sheath(), 112), (sword(), 186), (sheath(), 260))) + ''.join(B(WOOD, f'M{x+k-22} {y+4}V{y+18}H{x+k+24}V{y+2}', 4) for k, z in ((60, 0), (470, -24)) for y in (112 + z + 6, 186 + z + 6, 260 + z + 6))
    return b
def tree(c=INK, s=SNOW):
    """A bent pine with snow on it; stands on 0,0."""
    b = L('M0 6C-12 -50 34 -80 14 -130C4 -160 30 -190 46 -212M16 -118C-20 -136 -50 -134 -74 -150M22 -90C54 -104 84 -100 108 -116', c, 13)
    for x, y, w in ((-86, -152, 62), (46, -218, 66), (116, -120, 60), (-10, -172, 46)): b += P(c, f'M{x-w} {y}C{x-w} {y-26} {x-w*.4:.0f} {y-34} {x} {y-32}C{x+w*.4:.0f} {y-34} {x+w} {y-26} {x+w} {y}C{x+w*.6:.0f} {y+12} {x-w*.6:.0f} {y+12} {x-w} {y}Z') + P(s, f'M{x-w*.94:.0f} {y-8}C{x-w} {y-34} {x-w*.4:.0f} {y-44} {x} {y-41}C{x+w*.4:.0f} {y-44} {x+w} {y-34} {x+w*.94:.0f} {y-8}Q{x+w*.7:.0f} {y-20} {x+w*.44:.0f} {y-12}T{x} {y-14}T{x-w*.5:.0f} {y-12}T{x-w*.94:.0f} {y-8}Z')
    return b
def flakes(seed, n, h=340, c=SNOW):
    q = random.Random(seed); return ''.join(C(q.randint(-890, 1790), q.randint(4, h), q.choice((2, 3, 3, 4.5)), c) for _ in range(n))
def garden(sw=True):
    """A garden in the snow at night, with a small bridge, and the sword standing in the snow; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#nt)') + C(690, 84, 46, '#fff6d0') + P('#1a326e', 'M-900 250C-600 170 -300 240 0 200S600 230 900 180S1500 240 1800 190V342H-900Z') + P('#c9dafc', 'M-900 270Q-300 236 200 262T1000 250T1800 262V342H-900Z')
    b += ''.join(put(tree(), x, 286, s, d) for x, s, d in ((180, 1, 1), (-300, 1, -1), (1180, 1, 1), (-720, .9, 1), (1600, 1, -1)))
    b += ''.join(put(L('M-110 0Q0 -74 110 0', INK, 26) + L('M-110 -4Q0 -78 110 -4', RED, 16) + L('M-104 -38Q0 -112 104 -38M-100 0V-42M-52 -26V-74M0 -36V-88M52 -26V-74M100 0V-42', INK, 12) + L('M-104 -38Q0 -112 104 -38M-100 0V-42M-52 -26V-74M0 -36V-88M52 -26V-74M100 0V-42', RED, 6) + P(SNOW, 'M-104 -42Q0 -118 104 -42Q0 -106 -104 -42Z'), x, 292, 1) for x in (640, -60 - 480, 1400)) + P(SNOW, 'M-900 306Q-500 276 -100 300T700 292T1800 300V342H-900Z')
    return b + (f'<g transform="translate(430 158) rotate(94) scale(.5)">{sword(INK, 7)}</g>' + P(SNOW, 'M330 342Q420 270 510 342Z') if sw else '') + flakes(4, 210)
def grove():
    """A bamboo grove against yellow; 340 high."""
    b = R(-900, 0, 2700, 342, YELLOW) + C(450, 150, 96, '#fff0a0')
    return b + ''.join(put(bamboo(420, '#d9a400', k=i), x, 350, 1) for i, x in enumerate(range(-860, 1800, 118))) + ''.join(put(bamboo(420, INK, k=i + 3), x, 352, 1.15) for i, x in enumerate((-800, -610, -390, -180, 60, 190, 700, 850, 1090, 1280, 1500, 1720)))
def stripes(h=180): return R(-900, 0, 2700, h, YELLOW) + R(-900, 14, 2700, 26, INK) + R(-900, h - 40, 2700, 26, INK) + ''.join(put(sword(), x, 104, .72) for x in (300, -260, 860, 1420, -820))
def tiles():
    """A roof's edge under snow, at night; 180 high."""
    b = R(-900, 0, 2700, 182, 'url(#nt)') + flakes(9, 120, 100)
    for x in range(-900, 1800, 46): b += B('#1c2c5c', f'M{x} 60L{x-6} 150H{x+40}L{x+46} 60Z', 3) + C(x + 17, 152, 17, '#2c4486', f'stroke="{INK}" stroke-width="4"') + C(x + 17, 152, 6, INK)
    return b + P(SNOW, 'M-900 66' + ''.join(f'q23 {-26 if i%2 else -34} 46 0' for i in range(59)) + 'V104' + ''.join(f'q-23 {20 if i%3 else 34} -46 0' for i in range(59)) + 'Z')
