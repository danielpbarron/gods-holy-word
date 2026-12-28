"""The drawings of the tract design "City of bats" (tools/tracts.py, and its QR code in tools/tract_codes.py): a dark city of pointed towers in the rain,
gargoyles, a searchlight on the clouds, an alley, a train on a high bridge, and bats as they really are, flying, hanging and coming out of a cave. Our own
drawings, with nothing taken from any film or comic, and no emblem."""
import math, random
from tract_creatures import P, f, limb, put
INK, NIGHT, DUSK, SLATE, STONE, FOG, PALE, LAMP, WINDOW, RUST = '#05070b', '#0c1219', '#17222e', '#2a3a49', '#51626f', '#8fa1a8', '#e6eee4', '#f3efc9', '#d8a94a', '#8a3324'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda i, st, x='x2="0" y2="1"': f'<linearGradient id="{i}" {x}>' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in st) + '</linearGradient>'
R = lambda i, st: f'<radialGradient id="{i}">' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in st) + '</radialGradient>'
DEFS = (G('ni', ((0, '#0a0f16', 1), (.6, '#24384a', 1), (1, '#4b6472', 1))) + G('mi', ((0, '#8fa1a8', 0), (1, '#8fa1a8', .5))) + G('st', ((0, '#5d6f7c', 1), (1, '#222f3b', 1))) + G('bm', ((0, '#f3f6dc', .55), (1, '#f3f6dc', .9)))
        + R('gl', ((0, '#f3efc9', .85), (.25, '#e6d99a', .35), (1, '#e6d99a', 0))) + R('mo', ((0, '#f6f8ea', 1), (.8, '#e3ebd9', 1), (1, '#c3d0c6', 1))))
def bat(k=0, c='#0b0e13', skin='#2b2326', fur='#4a3a34'):
    """A bat on the wing from in front, about 220 across; k is how far through its stroke, -1 to 1. The long finger bones show in the skin."""
    tip = (110, -46 * k - 6); w = [(12, -10), (44, -34 - 22 * k), tip]; toes = [(96, 26 - 20 * k), (66, 34 - 8 * k), (38, 40), (16, 34)]; s = ''
    d = f'M8 -12Q26 {f(-20-16*k)} {w[1][0]} {f(w[1][1])}Q80 {f(w[1][1]-10-8*k)} {tip[0]} {f(tip[1])}'; q = tip
    for t in toes: d += f'Q{f((q[0]+t[0])/2-5)} {f((q[1]+t[1])/2-9)} {f(t[0])} {f(t[1])}'; q = t
    d += 'Q8 28 4 26Z'; wing = f'<path fill="{skin}" stroke="{c}" stroke-width="2.5" stroke-linejoin="round" d="{d}"/>' + L(''.join(f'M{w[1][0]} {f(w[1][1])}L{f(x)} {f(y)}' for x, y in toes[:3]) + f'M8 -10L{w[1][0]} {f(w[1][1])}L{tip[0]} {f(tip[1])}M{w[1][0]} {f(w[1][1])}l-3 -10', c, 2.4)
    body = B(fur, 'M0 -24C12 -22 14 -4 10 14C8 28 3 34 0 38C-3 34 -8 28 -10 14C-14 -4 -12 -22 0 -24Z', 2.2, c) + B(fur, 'M-11 -26L-15 -46L-3 -36Q0 -38 3 -36L15 -46L11 -26Q8 -14 0 -13Q-8 -14 -11 -26Z', 2.2, c) + P('#8d6a60', 'M-11 -30L-13 -41L-6 -35ZM11 -30L13 -41L6 -35ZM-3 -20Q0 -24 3 -20L0 -16Z') + C(-4.5, -27, 1.8, INK) + C(4.5, -27, 1.8, INK) + L('M-5 -4l3 5M4 0l-3 5M-3 10l3 5M4 14l-2 4', c, 1.6)
    return wing + f'<g transform="scale(-1 1)">{wing}</g>' + body
def far(x, y, s, k, c=INK): return f'<path fill="{c}" transform="translate({f(x)} {f(y)}) scale({f(s)})" d="M0 -5L4 -10L5 -4Q16 {-14-k*10} 34 {-10-k*14}Q26 {-2-k*4} 26 4Q18 -1 14 6Q8 2 0 10Q-8 2 -14 6Q-18 -1 -26 4Q-26 {-2-k*4} -34 {-10-k*14}Q-16 {-14-k*10} -5 -4L-4 -10Z"/>'
def flock(seed, n, x0, x1, y0, y1, lo=.4, hi=1.1, c=INK): r = random.Random(seed); return ''.join(far(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(lo, hi), r.uniform(-1, 1), c) for _ in range(n))
def hung(c='#0b0e13'):
    """A bat asleep, hanging by its feet from y 0, wings folded; about 120 long."""
    return L('M-7 0V12M7 0V12M-11 0h8M3 0h8', c, 3.5) + B('#4a3a34', 'M0 10C16 10 18 40 14 70C10 92 4 98 0 98C-4 98 -10 92 -14 70C-18 40 -16 10 0 10Z', 2.2, c) + ''.join(f'<g transform="scale({k} 1)">' + B('#2b2326', 'M2 14C22 8 30 34 26 66C24 84 12 96 3 88C12 66 8 34 2 14Z', 2.4, c) + L('M20 20C22 44 20 66 8 86M12 18C16 40 15 62 6 80', c, 1.8) + '</g>' for k in (1, -1)) + B('#4a3a34', 'M-11 92Q-12 112 0 114Q12 112 11 92Q0 86 -11 92Z', 2.2, c) + B('#6d5248', 'M-11 104L-17 124L-4 113ZM11 104L17 124L4 113Z', 2, c) + C(-4.5, 102, 1.8, INK) + C(4.5, 102, 1.8, INK)
def rain(seed, n, x0, x1, y0, y1, c='#b9c9cd', o=.5, l=46):
    r = random.Random(seed); d = ''
    for _ in range(n): x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.5, 1.2) * l; d += f'M{f(x)} {f(y)}l{f(-k*.2)} {f(k)}'
    return L(d, c, 1.6, f'opacity="{o}"')
def spire(w, h, c='url(#st)', e=INK, lit=(), seed=0):
    """A pointed tower, foot at y 0: buttresses, tall pointed windows, pinnacles and a steep roof."""
    r = random.Random(seed); a = w / 2; t = h * .62; arch = lambda x, y, q, p: f'M{f(x-q)} {f(y)}V{f(y-p*.62)}Q{f(x-q)} {f(y-p*.86)} {f(x)} {f(y-p)}Q{f(x+q)} {f(y-p*.86)} {f(x+q)} {f(y-p*.62)}V{f(y)}Z'
    b = B(c, f'M{f(-a*.78)} {f(-t)}L0 {f(-h)}L{f(a*.78)} {f(-t)}Z', 2.4, e) + L(f'M0 {f(-h)}v-14', e, 2.4) + C(0, -h - 5, 3, e) + B(c, f'M{f(-a)} 0V{f(-t)}H{f(a)}V0Z', 2.4, e)
    b += ''.join(B(c, f'M{f(x-a*.16)} {f(-t+8)}V{f(-t-h*.05)}L{f(x)} {f(-t-h*.17)}L{f(x+a*.16)} {f(-t-h*.05)}V{f(-t+8)}Z', 2, e) for x in (-a, a)) + B(c, f'M{f(-a*1.16)} {f(-t+10)}H{f(a*1.16)}V{f(-t)}H{f(-a*1.16)}Z', 2, e) + L(f'M{f(-a*.7)} 0V{f(-t+10)}M{f(a*.7)} 0V{f(-t+10)}', e, 1.6, 'opacity=".6"')
    n = max(1, int(t // (w * .8))); g = {INK: '', WINDOW: ''}
    for j in range(n):
        for x in (-a * .33, a * .33): g[WINDOW if r.random() < .32 and lit != 0 else INK] += arch(x, -t + 24 + (j + 1) * (t - 24) / n - (t / n) * .16, a * .17, (t / n) * .66)
    return b + P(INK, g[INK]) + P(WINDOW, g[WINDOW])
def skyline(seed, low, c, lo=90, hi=220, x0=-900, x1=1800, lit=1, e=INK):
    r = random.Random(seed); x = x0; b = ''
    while x < x1: w = r.uniform(44, 92); b += put(spire(w, r.uniform(lo, hi), c, e, lit, r.random()), x + w / 2, low); x += w * r.uniform(.96, 1.22)
    return b
def gargoyle():
    """A beast of stone crouching on a ledge, facing left, water running from its mouth; ledge at y 0, about 200 high."""
    b = B('#33434f', 'M34 -92C60 -150 108 -186 150 -176C132 -160 128 -146 134 -126C116 -128 106 -118 106 -98C90 -100 80 -88 78 -66C60 -66 44 -72 34 -92Z', 3.5) + L('M40 -92C70 -130 104 -160 144 -174M52 -88C80 -114 104 -126 132 -128M62 -78C78 -92 92 -98 104 -98', INK, 2.5)
    b += B('url(#st)', 'M-34 -112C-6 -126 40 -118 66 -84C92 -50 96 -20 92 0H-58C-56 -10 -46 -14 -34 -14C-30 -40 -38 -58 -46 -74C-52 -90 -48 -104 -34 -112Z', 3.5) + B('url(#st)', 'M40 -58C70 -62 92 -40 90 -16L92 0H26C28 -10 38 -14 48 -14C34 -26 30 -48 40 -58Z', 3.5) + L('M34 0v-7M46 0v-7M58 0v-7M-44 0v-7M-34 0v-7M-24 0v-7', INK, 3)
    b += L('M92 -14C120 -10 128 -34 116 -46C110 -52 102 -46 106 -40', INK, 11) + L('M92 -14C120 -10 128 -34 116 -46C110 -52 102 -46 106 -40', STONE, 6)
    b += B('url(#st)', 'M-18 -152C0 -140 -2 -112 -22 -102C-42 -94 -66 -96 -82 -92L-104 -96C-108 -104 -100 -108 -92 -108L-68 -116L-100 -124C-106 -132 -100 -138 -90 -138L-66 -142C-58 -156 -36 -162 -18 -152Z', 3.5) + P(INK, 'M-68 -116L-94 -122L-96 -110Z') + B('#6d7f8a', 'M-30 -154C-30 -176 -18 -190 2 -194C-8 -182 -8 -168 -12 -152Z', 3) + B('#6d7f8a', 'M-52 -152C-56 -172 -48 -186 -32 -192C-38 -178 -36 -166 -34 -154Z', 3) + B('#3a4a56', 'M-8 -140L16 -150L4 -124Z', 3)
    b += B(INK, 'M-66 -136L-48 -140L-50 -128Z', 1) + C(-55, -133, 2.6, PALE) + P(PALE, 'M-90 -122l5 9l4 -8ZM-78 -120l4 7l4 -6Z') + L('M-20 -96C-6 -84 0 -66 -4 -48M8 -108C30 -100 48 -88 58 -72', INK, 2.5, 'opacity=".7"')
    return b + L('M-100 -108C-128 -106 -140 -80 -144 10', '#b9d0d6', 6, 'opacity=".85"') + L('M-102 -106C-122 -100 -134 -76 -137 6', '#ffffff', 2, 'opacity=".8"')
def ledge(y, h=60):
    n = ''.join(f'M{x} {y+16}v{h-34}q0 12 14 12t14 -12v{34-h}Z' for x in range(-890, 1800, 48)); return f'<path fill="#33434f" d="M-900 {y+14}H1800V{y+h+300}H-900Z"/>' + P(NIGHT, n) + B('url(#st)', f'M-910 {y}H1810V{y+16}H-910Z', 3)
def heights():
    """Gargoyles on a ledge over the city, in the rain; 340 high."""
    b = '<path fill="url(#ni)" d="M-900 0H1800V342H-900Z"/>' + C(600, 84, 46, 'url(#mo)') + skyline(3, 330, '#33495a', 100, 250, lit=0, e='#22323f') + skyline(8, 344, '#1b2a37', 80, 190) + '<path fill="url(#mi)" d="M-900 160H1800V342H-900Z"/>' + flock(4, 26, -880, 1780, 20, 150, .4, .9)
    return b + ledge(276) + ''.join(put(gargoyle(), x, 278, 1.12, k) for x, k in ((470, 1), (-160, 1), (-620, -1), (980, -1), (1500, 1))) + rain(5, 260, -900, 1800, -20, 330)
def alley():
    """An alley between high walls at night, one lamp, rain; 340 high."""
    b = '<path fill="url(#ni)" d="M-900 0H1800V342H-900Z"/>' + skyline(12, 262, '#1b2a37', 120, 240, 240, 660) + P('#111a23', 'M-900 0H300V290L-900 342ZM1800 0H600V290L1800 342Z')
    r = random.Random(3); b += L(''.join(f'M{x} {y}h{r.choice((26,34))}' for y in range(12, 300, 17) for x in range(-890, 290, 74) if r.random() < .34) + ''.join(f'M{x} {y}h{r.choice((26,34))}' for y in range(12, 300, 17) for x in range(612, 1780, 74) if r.random() < .34), '#25333f', 4)
    win = lambda x, y, lit: B(WINDOW if lit else '#070b10', f'M{x} {y}v-34q0 -20 18 -28q18 8 18 28v34Z', 4, STONE) + L(f'M{x+18} {y}v-58M{x} {y-24}h36', STONE, 3); b += ''.join(win(x, y, (x * 7 + y) % 5 == 0) for x in (-840, -720, -600, -480, -360, -240, -120, 0, 110, 206, 652, 760, 880, 1000, 1120, 1240, 1360, 1480, 1600, 1720) for y in (90, 196))
    esc = ''.join(L(f'M{x} {y}h{w}M{x} {y-26}h{w}' + ''.join(f'M{x+i*12} {y}v-26' for i in range(w // 12 + 1)), INK, 4) for x, w in ((190, 110), (600, 110)) for y in (112, 214)) + L('M200 214L286 112M612 214L700 112M208 214L294 112M604 214L692 112', INK, 4)
    b += esc + P('#0a0f15', 'M300 262H600L820 342H80Z') + L(''.join(f'M{f(450+(i-6)*24*(1+j*.55))} {270+j*17}h{f(16*(1+j*.5))}' for j in range(5) for i in range(13)), '#33434f', 3) + '<ellipse cx="450" cy="312" rx="150" ry="16" fill="#f3efc9" opacity=".2"/>'
    b += C(450, 118, 190, 'url(#gl)') + L('M450 306V150', INK, 9) + B(LAMP, 'M436 146L430 112H470L464 146Z', 4) + B(INK, 'M424 112L450 88L476 112ZM434 148h32v7h-32Z', 2) + B(INK, 'M434 310L442 288H458L466 310Z', 2)
    cat = P(INK, 'M0 0C-4 -22 4 -38 14 -42L12 -58L20 -52L28 -53L34 -60L36 -44C38 -36 32 -32 30 -26C36 -14 34 -4 34 0ZM2 -2C-18 2 -26 -14 -18 -26C-22 -14 -12 -8 2 -8Z') + C(20, -46, 1.8, WINDOW) + C(29, -47, 1.8, WINDOW)
    return b + put(cat, 338, 316, 1.1) + ''.join(B('#33434f', f'M{x} {y}l4 -44h34l4 44Z', 3) + B('#51626f', f'M{x-2} {y-44}q23 -16 46 0Z', 3) for x, y in ((566, 312), (612, 322))) + rain(6, 240, -900, 1800, -20, 330)
def bridge():
    """An iron bridge between towers of stone, with a lit train on it, over black water; 340 high."""
    b = '<path fill="url(#ni)" d="M-900 0H1800V342H-900Z"/>' + skyline(21, 250, '#2a3f50', 80, 200, lit=0, e='#1c2b38') + skyline(25, 262, '#17242f', 50, 130) + '<path fill="url(#mi)" d="M-900 120H1800V262H-900Z"/><path fill="#0a1118" d="M-900 258H1800V342H-900Z"/>'
    for x in (-600, 110, 790, 1480): b += B('#33434f', f'M{x-34} 342V40H{x+34}V342Z', 3) + P('url(#ni)', f'M{x-16} 180V92Q{x-16} 70 {x} 58Q{x+16} 70 {x+16} 92V180ZM{x-16} 330V260Q{x-16} 244 {x} 234Q{x+16} 244 {x+16} 260V330Z') + B('#33434f', f'M{x-40} 40H{x+40}V28H{x-40}ZM{x-36} 28L{x-26} 2L{x-16} 28ZM{x+16} 28L{x+26} 2L{x+36} 28Z', 3)
    for a, c in ((-1300, -600), (-600, 110), (110, 790), (790, 1480), (1480, 2170)):
        m = (a + c) / 2; q = lambda x: 34 + 134 * (1 - ((x - m) / ((c - a) / 2)) ** 2); b += L(f'M{a} 34Q{m} 302 {c} 34', INK, 7) + L(''.join(f'M{x} {f(q(x))}V196' for x in range(a + 34, c, 34)), INK, 2.5)
    b += f'<path fill="{INK}" d="M-900 194H1800V204H-900ZM-900 224H1800V230H-900Z"/>' + L(''.join(f'M{x} 228L{x+17} 200L{x+34} 228' for x in range(-900, 1800, 34)), INK, 3.5)
    car = B('#51626f', 'M0 0V-38Q0 -46 8 -46H122Q130 -46 130 -38V0Z', 3) + P(LAMP, ''.join(f'M{12+i*19} -36h13v16h-13Z' for i in range(6))) + L('M0 -10H130', RUST, 4)
    return b + ''.join(put(car, 188 + i * 134, 193) for i in range(4)) + P('#f3efc9', 'M722 176L900 158V200Z').replace('/>', ' opacity=".3"/>') + L(''.join(f'M{x} {276+(x*7)%54}h{18+(x*3)%40}' for x in range(-880, 1780, 41)), '#4b6472', 2.4) + P(LAMP, ''.join(f'M{206+i*19} {268+(i*13)%40}h{9+(i*5)%9}v3h-{9+(i*5)%9}Z' for i in range(28))).replace('/>', ' opacity=".6"/>') + rain(9, 240, -900, 1800, -20, 330)
def cave():
    """Bats coming out of a cave at dusk; 340 high."""
    r = random.Random(5); b = '<path fill="#0a0e13" d="M-900 0H1800V342H-900Z"/>' + '<path fill="url(#ni)" d="M232 300C190 210 220 96 330 58C420 30 560 34 630 84C712 148 706 240 664 300Z"/>' + C(520, 132, 50, 'url(#mo)') + P('#17242f', 'M232 300C260 262 330 250 400 262T560 252T664 300Z')
    b += L('M232 300C190 210 220 96 330 58C420 30 560 34 630 84C712 148 706 240 664 300', '#33434f', 10) + P('#17212b', ''.join(f'M{x} -4H{x+w}L{f(x+w*.5)} {f(h)}Z' for x, w, h in ((x, r.uniform(24, 60), r.uniform(40, 170)) for x in range(-900, 1800, 38)) if not 250 < x < 610 or h < 60) + ''.join(f'M{x} 344H{x+w}L{f(x+w*.5)} {f(344-h)}Z' for x, w, h in ((x, r.uniform(30, 70), r.uniform(20, 110)) for x in range(-900, 1800, 46)) if not 230 < x < 640))
    b += P('#0f161d', 'M-900 342V312Q-200 296 220 304T680 304T1800 310V342Z') + flock(11, 60, 260, 640, 90, 250, .2, .5) + flock(13, 60, -800, 1700, 30, 280, .5, 1.3, '#05070b').replace('#05070b', '#2a3946')
    return b + ''.join(put(bat(k), x, y, s) for x, y, s, k in ((400, 214, 1.05, .6), (300, 118, .6, -.5), (604, 196, .72, .2), (80, 190, 1.05, -.7), (830, 200, 1.1, .8), (-260, 130, .9, .3), (1130, 120, .85, -.4), (-560, 210, 1.1, .7), (1440, 210, 1, .1)))
def searchlight():
    """A great lamp on its stand, pointing up; foot at y 0."""
    return B('#33434f', 'M-46 0L-34 -18H34L46 0Z') + L('M-40 -60V-18M40 -60V-18', INK, 13) + L('M-40 -60V-18M40 -60V-18', STONE, 7) + B('#51626f', 'M-44 -100H44L34 -40Q0 -22 -34 -40Z') + '<ellipse cx="0" cy="-100" rx="46" ry="12" fill="#f8f9e6" stroke="#05070b" stroke-width="4"/>' + L('M-38 -78H38M-36 -62H36', INK, 3) + C(-40, -62, 7, FOG, f'stroke="{INK}" stroke-width="3"') + C(40, -62, 7, FOG, f'stroke="{INK}" stroke-width="3"')
