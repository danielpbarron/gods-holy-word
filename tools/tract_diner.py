"""The drawings of the tract design "The diner" (tools/tracts.py, and its QR code in tools/tract_codes.py): New York in the 1990s: a corner diner with its neon, a red
booth, a brick wall with a microphone, a door with its locks and a buzzer, and the loud shapes of those years. All of it is vanity (Ecclesiastes 1:2). Our own
drawings, with nothing taken from any show; nobody in them."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, RED, CREAM, BLUE, YEL, TEAL, PINK, BRICK, MORT, STEEL, PURP, SKY = '#1c1a2e', '#d9252a', '#fff4dc', '#2447a8', '#ffc928', '#1fa39a', '#ff6fa3', '#a8432c', '#d58f6c', '#c4ced8', '#6b3fa0', '#9ad4ee'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('dn', ((0, '#1a1f5c', 1), (.7, '#5a3a9c', 1), (1, '#e06a8c', 1)))
tile = lambda s: ''.join(f'<g transform="translate({o} 0)">{s}</g>' for o in (0, -900, 900))
def neon(d, c, w=7): return L(d, c, w * 2.600, 'opacity=".28"') + L(d, c, w) + L(d, '#ffffff', w * .34)
def cup(c=PINK, s=1): return f'<g transform="scale({s})">' + neon('M-34 -14H34L28 28Q26 36 16 36H-16Q-26 36 -28 28ZM33 -4C58 -8 56 24 30 18', c) + neon('M-46 48H46', TEAL) + neon('M-16 -28q-10 -12 0 -22t0 -22M6 -28q-10 -12 0 -22t0 -22', YEL, 5) + '</g>'
def mug(): return B(CREAM, 'M-30 -40H30V-4Q30 4 20 4H-20Q-30 4 -30 -4Z') + L('M31 -32C54 -34 52 -6 30 -10', INK, 12) + L('M31 -32C54 -34 52 -6 30 -10', CREAM, 5) + f'<path fill="{RED}" d="M-28 -26H28V-20H-28ZM-28 -14H28V-11H-28Z"/><ellipse cx="0" cy="-40" rx="30" ry="6" fill="#5a2e18" stroke="{INK}" stroke-width="3"/>' + L('M-9 -54q-7 -8 0 -16t0 -16M9 -54q-7 -8 0 -16t0 -16', '#fff', 4)
def diner():
    """The diner on its corner at dusk; stands on 0,0, 560 wide, 270 tall."""
    b = Q(-250, -262, 500, 90, BRICK, 0, 5) + ''.join(L(f'M{-248+(j%2)*16} {-252+j*14}H246', MORT, 2, 'stroke-dasharray="26 6"') for j in range(6)) + ''.join(Q(x - 26, -250, 52, 60, YEL if i % 2 else BLUE, 0, 4) + L(f'M{x} -250V-190M{x-26} -220H{x+26}', INK, 3) for i, x in enumerate((-196, -98, 0, 98, 196)))
    b += Q(-280, -172, 560, 172, CREAM, 0, 5) + Q(-290, -182, 580, 40, RED, 6, 5) + neon('M-270 -162H270', YEL, 4) + ''.join(Q(x, -134, 118, 84, YEL, 0, 5) + P('#fff0a8', f'M{x+14} -132H{x+50}L{x+14} -72Z') + L(f'M{x+59} -134V-50', INK, 4) + B(RED, f'M{x+6} -50V-80Q{x+6} -88 {x+16} -88H{x+26}Q{x+34} -88 {x+34} -80V-50ZM{x+84} -50V-80Q{x+84} -88 {x+94} -88H{x+104}Q{x+112} -88 {x+112} -80V-50Z', 3) + Q(x + 40, -72, 38, 6, STEEL, 0, 3) + L(f'M{x+59} -66V-50', INK, 4) for x in (-266, -140, 22, 148))
    b += Q(-16, -134, 32, 134, TEAL, 0, 5).replace('x="-16"', 'x="-17"') + C(9, -62, 4, YEL, 2) + ''.join(Q(x, -50, 244, 50, RED, 0, 5) + L(f'M{x+6} -34H{x+238}M{x+6} -20H{x+238}', CREAM, 4) for x in (-270, 22))
    return b
def cab(): return B(YEL, 'M-104 -12V-44L-70 -50L-46 -80H34L62 -50L104 -44V-12Z', 5) + B(SKY, 'M-58 -50L-40 -72H-10V-50ZM0 -50V-72H28L46 -50Z', 3) + ''.join(P(INK if i % 2 else CREAM, f'M{x} -38h10v8h-10Z') for i, x in enumerate(range(-90, 90, 10))) + Q(-18, -94, 26, 14, CREAM, 3, 3) + ''.join(C(x, -10, 17, INK) + C(x, -10, 7, STEEL) for x in (-62, 62)) + C(100, -34, 5, CREAM, 2)
def skyline(y, x0=-900, x1=1800, k=1, c=('#232a78', '#2d2f8a', '#1d2264')):
    q = random.Random(11); x = x0; b = ''
    while x < x1:
        w = q.choice((60, 80, 104)); h = q.randint(80, 210) * k; m = q.choice(c); b += R(x, y - h, w, h, m) + ''.join(R(x + 9 + i * 17, y - h + 12 + j * 24, 8, 12, YEL if q.random() < .5 else '#171a4c') for i in range(int((w - 8) // 17)) for j in range(int(h // 24)))
        if q.random() < .5: b += L(f'M{x+14} {f(y-h)}v-26M{x+38} {f(y-h)}v-26', INK, 4) + B('#5a3a2c', f'M{x+8} {f(y-h-22)}h36v-28h-36Z', 3) + B('#3c2620', f'M{x+4} {f(y-h-50)}h44l-22 -20Z', 3)
        x += w
    return b
def corner(): return R(-900, 0, 2700, 342, 'url(#dn)') + skyline(300) + R(-900, 296, 2700, 46, '#3a3658') + L('M-900 296H1800', INK, 5) + ''.join(R(x, 318, 56, 7, CREAM) for x in range(-890, 1800, 112)) + ''.join(put(diner(), x, 296, 1) + put(cab(), x + 440, 324, .92) for x in (450, -430, 1330))
def booth():
    """The red booth with its table; 340 high."""
    b = R(-900, 0, 2700, 342, CREAM) + ''.join(R(x, 206 + j * 34, 34, 34, TEAL if (i + j) % 2 else CREAM) for j in range(4) for i, x in enumerate(range(-900, 1800, 34))) + L('M-900 206H1800', INK, 4)
    return b + tile(Q(270, 14, 360, 120, 'url(#dn)', 0, 6) + f'<svg x="273" y="17" width="354" height="114" viewBox="273 17 354 114">{skyline(131, 260, 640, .5)}</svg>' + put(cup(PINK, .62), 450, 82) + Q(276, 14, 348, 114, 'none', 0, 5) + ''.join(B(RED, f'M{450+d*340} 330V104Q{450+d*340} 82 {450+d*318} 82H{450+d*264}Q{450+d*242} 82 {450+d*240} 104L{450+d*226} 226H{450+d*130}Q{450+d*116} 228 {450+d*116} 246V330Z', 6) + L(f'M{450+d*312} 104V220M{450+d*284} 104V220M{450+d*258} 104L{450+d*250} 220M{450+d*130} 262H{450+d*326}', '#8c1218', 5) for d in (1, -1)) + Q(430, 204, 40, 130, STEEL, 0, 5) + Q(262, 190, 376, 18, STEEL, 7, 5) + put(mug(), 366, 186, .9) + put(mug(), 534, 186, .9, -1) + B(RED, 'M438 190V150Q438 142 444 140V130H452V140Q458 142 458 150V190Z', 3) + B(CREAM, 'M466 190L470 158H486L490 190Z', 3) + Q(468, 150, 20, 9, STEEL, 2, 3))
def brick(h, x0=-900, x1=1800):
    q = random.Random(6); return R(x0, 0, x1 - x0, h + 2, MORT) + ''.join(R(x + (j % 2) * 30 + 2, j * 24 + 2, 56, 20, q.choice((BRICK, BRICK, '#94361f', '#b85038'))) for j in range(int(h // 24) + 1) for x in range(x0 - 30, x1, 60))
def micro(h=230): return L(f'M0 0V{-h+30}', INK, 11) + L(f'M0 0V{-h+30}', STEEL, 5) + f'<ellipse cx="0" cy="0" rx="50" ry="10" fill="{INK}"/>' + f'<g transform="translate(0 {-h+26}) rotate(24)">' + B(INK, 'M-10 6L-7 62H7L10 6Z', 3) + C(0, -8, 23, STEEL, 5) + L('M-19 -16H19M-22 -6H22M-19 4H19M-10 -28V12M0 -30V14M10 -28V12', INK, 2) + Q(-15, 6, 30, 9, YEL, 3, 3) + '</g>'
def stool(): return L('M-30 0L-18 -116M30 0L18 -116M-26 -36H26M-22 -74H22', INK, 9) + Q(-34, -128, 68, 16, RED, 8, 5)
def stage(): return brick(342) + tile(P('#ffe9a8', 'M400 0H500L640 312H260Z').replace('/>', ' opacity=".45"/>') + f'<ellipse cx="450" cy="308" rx="200" ry="22" fill="#ffe9a8" opacity=".6"/>') + Q(-910, 300, 2720, 60, '#3a2418', 0, 5) + tile(put(micro(236), 410, 308) + put(stool(), 530, 308, 1.05) + B('#d9f0f7', 'M516 172L520 136H544L548 172Z', 3).replace('/>', ' fill-opacity=".7"/>'))
def door():
    """An apartment's door with its locks and the buzzer; 340 high."""
    b = R(-900, 0, 2700, 342, '#b9c6cf') + ''.join(R(x, 0, 12, 342, '#aebcc6') for x in range(-900, 1800, 48)) + R(-900, 300, 2700, 42, '#7a4a2a') + Q(-910, 286, 2720, 16, CREAM, 0, 4)
    return b + tile(Q(330, 10, 240, 300, CREAM, 0, 6) + Q(348, 26, 204, 284, BLUE, 0, 6) + ''.join(Q(x, y, 74, h, '#1c3a8c', 0, 4) for x in (366, 460) for y, h in ((44, 96), (196, 92))) + C(450, 88, 9, YEL, 4) + C(532, 178, 13, YEL, 4) + ''.join(Q(516, y, 32, 14, STEEL, 3, 3) for y in (136, 154)) + L('M500 122Q524 134 548 116', YEL, 5, 'stroke-dasharray="3 8"') + Q(630, 100, 78, 124, STEEL, 5, 5) + ''.join(L(f'M646 {y}H692', INK, 4) for y in (118, 128, 138, 148)) + C(652, 182, 10, RED, 3) + C(686, 182, 10, CREAM, 3) + Q(170, 62, 104, 130, YEL, 0, 6) + B(PINK, 'M184 178L222 84L260 178Z', 3) + C(202, 98, 13, TEAL, 3) + L('M190 126q8 -12 16 0t16 0t16 0t16 0', BLUE, 5))
def shapes(h=180, x0=-900, x1=1800, seed=3, bg=YEL, st=106):
    """The loud shapes of the 1990s."""
    q = random.Random(seed); b = R(x0, 0, x1 - x0, h + 2, bg); i = 0
    for r in range(max(1, round(h / 100))):
        for x in range(x0 + 20, x1, st):
            c = [k for k in (RED, BLUE, TEAL, PINK, PURP, YEL, CREAM) if k != bg][i % 6]; X, Y, a = x + q.randint(-12, 12), 50 + r * 96 + q.randint(-12, 12), q.randint(-40, 40)
            g = (L('M-40 0l16 -20l16 20l16 -20l16 20l16 -20', INK, 16) + L('M-40 0l16 -20l16 20l16 -20l16 20l16 -20', c, 8), B(c, 'M0 -30L30 24H-30Z', 4), C(0, 0, 24, c, 4) + C(0, 0, 9, INK), L('M-38 0q10 -22 20 0t20 0t20 0t20 0', INK, 16) + L('M-38 0q10 -22 20 0t20 0t20 0t20 0', c, 8), Q(-24, -24, 48, 48, c, 0, 4) + L('M-24 -8H24M-24 8H24', INK, 3), ''.join(C(dx * 15, dy * 15, 5, INK) for dx in (-1, 0, 1) for dy in (-1, 0, 1)))[(i * 5 + r) % 6]; b += f'<g transform="translate({X} {Y}) rotate({a})">{g}</g>'; i += 1
    return b
def cups(): return R(-900, 0, 2700, 182, INK) + ''.join(put(cup((PINK, SKY, RED)[i % 3], .92), x, 104) for i, x in enumerate(range(-900, 1900, 150)))
