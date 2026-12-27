"""The drawings of the tract design "The watchman" (tools/tracts.py, and its QR code in tools/tract_codes.py): a city in the rain in 1985 told in rows of even
panels, purple and a sick yellow: ink blots, a clock with no hands (no one knows the day or the hour, Mark 13:32), and the watchman's tower and trumpet of
Ezekiel 33:1-9. Our own drawings, with nothing taken from any comic or film; nobody in them, no badge, no blood."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, PUR, DPUR, YEL, MUS, TEAL, ORG, PINK, PALE, BLUE, RED = '#15101f', '#5b3a86', '#33215a', '#f2d72e', '#b99a1c', '#2f8f8a', '#e0702a', '#c8508a', '#f5f0dc', '#33507f', '#b8252c'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = ''
def rain(seed, n, w=150, h=150, c='#d9d0f0', l=20): q = random.Random(seed); return L(''.join(f'M{x} {y}l{-l*.3:.0f} {l}' for x, y in ((q.randint(0, w + 10), q.randint(-l, h)) for _ in range(n))), c, 1.800, 'opacity=".75"')
def houses(y, seed, w=150, c=DPUR, lit=YEL, h0=40, h1=96):
    q = random.Random(seed); x = -10; b = ''
    while x < w:
        a = q.randint(26, 48); h = q.randint(h0, h1); b += B(c, f'M{x} {y}V{y-h}H{x+a}V{y}Z', 3) + ''.join(R(x + 6 + i * 10, y - h + 8 + j * 15, 5, 8, lit if q.random() < .45 else INK) for i in range((a - 6) // 10) for j in range((h - 6) // 15)); x += a
    return b
# The panels, each 150 by 150.
def p_street(): return R(0, 0, 150, 150, PUR) + C(112, 34, 17, YEL) + houses(118, 3) + R(0, 116, 150, 40, INK) + ''.join(R(x, 128, 18, 4, MUS) for x in range(4, 150, 34)) + rain(2, 34)
def p_lamp(): return R(0, 0, 150, 150, DPUR) + P(YEL, 'M75 38L132 150H18Z').replace('/>', ' opacity=".55"/>') + L('M75 150V44', INK, 9) + B(TEAL, 'M56 40L64 14H86L94 40Z') + B(YEL, 'M60 40H90L84 54H66Z', 3) + rain(5, 30)
def p_clock(k=1): return R(0, 0, 150, 150, MUS) + f'<g transform="translate(75 75) scale({k})">' + C(0, 0, 60, PALE, 6) + ''.join(L(f'M{f(50*math.cos(a))} {f(50*math.sin(a))}L{f((36 if i%3==0 else 43)*math.cos(a))} {f((36 if i%3==0 else 43)*math.sin(a))}', INK, 7 if i % 3 == 0 else 3) for i, a in enumerate(i * math.tau / 12 for i in range(12))) + C(0, 0, 7, RED, 3) + '</g>'
def blot(seed, r=1, c=INK):
    """An ink blot, the same on both sides; middle at 0,0, about 110 across."""
    q = random.Random(seed); half = ''
    for _ in range(4): cx, cy, z, n = q.randint(2, 30), q.randint(-36, 36), q.randint(13, 24), 9; pts = [(cx + z * q.uniform(.6, 1.5) * math.cos(a), cy + z * q.uniform(.6, 1.4) * math.sin(a)) for a in (i * math.tau / n for i in range(n))]; half += 'M' + f'{f((pts[-1][0]+pts[0][0])/2)} {f((pts[-1][1]+pts[0][1])/2)}' + ''.join(f'Q{f(x)} {f(y)} {f((x+pts[(i+1)%n][0])/2)} {f((y+pts[(i+1)%n][1])/2)}' for i, (x, y) in enumerate(pts)) + 'Z'
    half += f'M-1 -44Q9 -10 5 0T6 46H-1Z' + ''.join(f'M{x-z} {y}a{z} {z} 0 1 1 {2*z} 0a{z} {z} 0 1 1 {-2*z} 0Z' for x, y, z in ((q.randint(34, 56), q.randint(-52, 52), q.choice((2, 3, 4, 5))) for _ in range(7)))
    return f'<g transform="scale({r})"><path fill="{c}" d="{half}"/><path fill="{c}" transform="scale(-1 1)" d="{half}"/></g>'
def p_blot(s=1, bg=PALE): return R(0, 0, 150, 150, bg) + put(blot(s, 1.12), 75, 75)
def trumpet(c=YEL): return B(c, 'M-64 -5H20C44 -6 58 -20 66 -34C74 -20 74 24 66 38C58 22 44 10 20 9H-64Z', 5) + Q(-74, -9, 13, 22, c, 3, 4) + L('M-30 -5V9M-18 -5V9M6 -5V9', INK, 4) + L('M-54 0H16', PALE, 3)
def p_trump(): return R(0, 0, 150, 150, RED) + ''.join(P(ORG, f'M75 75L{f(75+150*math.cos(a))} {f(75+150*math.sin(a))}L{f(75+150*math.cos(a+.2))} {f(75+150*math.sin(a+.2))}Z') for a in (i * math.tau / 16 for i in range(16))) + f'<g transform="translate(72 76) rotate(-24) scale(.9)">{trumpet()}</g>'
def tower(): return B(MUS, 'M-34 0L-26 -100H26L34 0Z', 5) + ''.join(L(f'M{-30+(j%2)*10} {-12-j*17}H{26-(j%2)*6}', '#8a7010', 2.500, 'stroke-dasharray="13 6"') for j in range(6)) + B(MUS, 'M-36 -100V-124H-22V-114H-8V-124H8V-114H22V-124H36V-100Z', 5) + B(INK, 'M-8 -60V-74Q0 -84 8 -74V-60ZM-10 0V-22Q0 -34 10 -22V0Z', 0) + L('M0 -124V-156', INK, 4) + B(ORG, 'M0 -156Q14 -162 26 -154Q14 -148 0 -142Z', 3)
def p_tower(): return R(0, 0, 150, 150, ORG) + C(36, 40, 20, YEL) + houses(150, 9, c=RED, lit=YEL, h0=20, h1=44) + put(tower(), 84, 152, .86)
def p_window(): return R(0, 0, 150, 150, BLUE) + Q(34, 22, 82, 104, YEL, 0, 6) + L('M75 22V126M34 72H116', INK, 6) + B(PINK, 'M34 22H62Q58 80 34 110ZM116 22H88Q92 80 116 110Z', 3) + Q(26, 126, 98, 10, PALE, 0, 4) + rain(8, 32)
def p_puddle(): return R(0, 0, 150, 150, INK) + ''.join(L(f'M0 {y}H150', '#2b2140', 3) for y in range(12, 150, 22)) + f'<ellipse cx="75" cy="86" rx="62" ry="38" fill="{PUR}" stroke="{PINK}" stroke-width="3"/>' + B(YEL, 'M66 108L71 66H79L84 108Z', 0) + f'<ellipse cx="75" cy="66" rx="12" ry="6" fill="{YEL}"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{f(r*.45)}" fill="none" stroke="{PALE}" stroke-width="2"/>' for x, y, r in ((44, 92, 10), (106, 80, 13), (92, 108, 8))) + rain(3, 22)
def p_sword(): return R(0, 0, 150, 150, TEAL) + f'<g transform="translate(75 78) rotate(38)">' + B(PALE, 'M-9 -64L0 -82L9 -64V28H-9Z', 5) + L('M0 -66V26', '#a7a0b8', 3) + Q(-30, 28, 60, 11, YEL, 3, 5) + Q(-6, 39, 12, 28, RED, 2, 4) + C(0, 72, 8, YEL, 4) + '</g>'
def p_umbrella(): return R(0, 0, 150, 150, PINK) + L('M75 74V126Q75 138 64 136', INK, 6) + B(INK, 'M16 80C22 30 128 30 134 80Q124 70 114 80Q104 70 94 80Q84 70 75 80Q66 70 56 80Q46 70 36 80Q26 70 16 80Z', 0) + L('M75 40V30', INK, 5) + L('M40 72Q48 50 70 44', PUR, 4) + rain(12, 36, c=PALE)
def p_fire(): return R(0, 0, 150, 150, YEL) + houses(150, 5, c=INK, lit=RED, h0=30, h1=66) + ''.join(B(c, f'M{x-w} 152C{x-w} 110 {x-w*.2:.0f} 104 {x} {y}C{x+w*.2:.0f} 104 {x+w} 110 {x+w} 152Z', 0) for x, y, w, c in ((36, 40, 26, ORG), (84, 14, 30, RED), (124, 52, 22, ORG), (84, 62, 16, YEL)))
PAN = dict(street=p_street, lamp=p_lamp, clock=p_clock, window=p_window, puddle=p_puddle, trump=p_trump, tower=p_tower, sword=p_sword, umb=p_umbrella, fire=p_fire, b1=lambda: p_blot(1), b2=lambda: p_blot(4), b3=lambda: p_blot(23, YEL), b4=lambda: p_blot(12), b5=lambda: p_blot(15, PINK), c2=lambda: p_clock(1.7), c3=lambda: p_clock(3), c4=lambda: p_clock(6))
def panel(k, x, y, w=150, h=150): return f'<svg x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" viewBox="0 0 150 150" preserveAspectRatio="xMidYMid slice">{PAN[k]()}</svg>' + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="{INK}" stroke-width="4"/>'
def grid(rows, x0, y0, w=150, h=150, g=10): return ''.join(panel(k, x0 + i * (w + g), y0 + j * (h + g), w, h) for j, r in enumerate(rows) for i, k in enumerate(r))
def row(ks, h, w, g=12):
    """One row of even panels; ks[0] stands in the middle of the picture."""
    n = len(ks); return R(-900, 0, 2700, h + 2, PALE) + ''.join(panel(ks[i % n], 450 - w / 2 + i * (w + g), g, w, h - 2 * g) for i in range(-6, 7) if -900 - w < 450 + i * (w + g) < 1800 + w)
def wet(): return row(('street', 'umb', 'window', 'puddle', 'lamp'), 340, 214)
def blots(): return row(('b1', 'b3', 'b2', 'b5', 'b4'), 340, 214)
def clocks(): return row(('clock', 'c2', 'c3', 'c4', 'window'), 340, 214)
def watch(): return row(('tower', 'trump', 'fire', 'street', 'sword'), 340, 214)
def small(): return row(('b2', 'b3', 'b4', 'b5', 'b1'), 180, 132) + ''.join(panel(('b3', 'b4', 'b1', 'b2')[i % 4], x, 12, 132, 156) for i, x in enumerate([*range(1392, 1900, 144), *range(-624, -1100, -144)]))
def drops(): return R(-900, 0, 2700, 182, DPUR) + f'<svg x="-900" y="0" width="2700" height="182" viewBox="0 0 2700 182">{houses(150, 21, 2700, "#241640", YEL, 50, 120)}{R(0, 148, 2700, 40, INK)}{rain(6, 520, 2700, 182)}</svg>'
