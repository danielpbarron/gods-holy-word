"""The drawings of the tract design "Space camper" (tools/tracts.py, and its QR code in tools/tract_codes.py): a camper van with wings among the stars, a spaceship so
long that it goes on down the whole page, streaks of plaid, a wall of oversized switches, and far below them the heavens that Yehvah made (Psalm 8:3). The
pictures are funny; the words are not touched. Our own drawings, with nothing taken from any film; nobody in them."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, SPACE, DEEP, WHITE, CREAM, STEEL, GREY, DARK, RED, YEL, ORG, BLUE, TEAL, GLOW = '#10112b', '#181a45', '#0d0e28', '#ffffff', '#fff2d6', '#b9c1d3', '#8b94ad', '#525b78', '#e2362f', '#ffcb2d', '#f58a1f', '#3c7be0', '#2fb5a8', '#8ff0ff'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('sp', ((0, '#0d0e28', 1), (1, '#2b2a72', 1))) + G('hu', ((0, '#d5dbe8', 1), (1, '#7c86a2', 1)))
tile = lambda s: ''.join(f'<g transform="translate({o} 0)">{s}</g>' for o in (0, -900, 900))
def stars(seed, n, x0=-900, x1=1800, y0=0, y1=340): q = random.Random(seed); return ''.join(C(q.randint(x0, x1), q.randint(y0, y1), q.choice((1.300, 1.800, 2.600)), q.choice((WHITE, CREAM, '#c5d6ff'))) for _ in range(n)) + ''.join(P(WHITE, f'M{x} {y-10}Q{x} {y} {x+10} {y}Q{x} {y} {x} {y+10}Q{x} {y} {x-10} {y}Q{x} {y} {x} {y-10}Z') for x, y in ((q.randint(x0, x1), q.randint(y0 + 10, y1 - 10)) for _ in range(n // 14)))
def camper():
    """The camper van with its wings and jets, nose to the right; middle at 0,0, 400 wide."""
    b = B('#ff7a1f', 'M-196 34C-250 26 -280 44 -318 40C-290 54 -300 62 -330 72C-280 80 -240 78 -196 68Z', 0) + B(YEL, 'M-196 40C-226 38 -244 50 -274 52C-250 60 -236 68 -196 62Z', 0) + Q(-204, 28, 40, 46, DARK, 6, 5)
    b += B(STEEL, 'M-60 -6L-168 -108H-120L52 -6Z', 5) + B(CREAM, 'M-170 72V-58Q-170 -78 -150 -78H92Q112 -78 118 -62L134 -18L172 -6Q184 -2 184 12V72Z', 6) + f'<path fill="{ORG}" d="M-167 20H181V34H-167Z"/><path fill="{RED}" d="M-167 38H181V46H-167Z"/><path fill="{YEL}" d="M-167 8H181V16H-167Z"/>'
    b += B(GLOW, 'M72 -58H92Q100 -58 103 -50L116 -14H72Z', 4) + ''.join(Q(x, -58, 58, 42, GLOW, 7, 4) + P(RED, f'M{x+2} -56h54v8q-7 9 -13.500 0t-13.500 0t-13.500 0t-13.500 0Z') + L(f'M{x+10} -24L{x+26} -40', WHITE, 4) for x in (-150, -82)) + Q(-10, -60, 46, 128, CREAM, 6, 4) + Q(-2, -52, 30, 34, GLOW, 5, 3) + C(28, 8, 4, DARK)
    b += Q(-120, -98, 80, 20, STEEL, 5, 4) + L('M30 -78V-116', INK, 5) + B(STEEL, 'M4 -122Q30 -96 56 -122Z', 4) + C(30, -124, 5, RED, 2) + Q(-152, 72, 330, 12, DARK, 5, 4) + ''.join(C(x, 80, 26, INK) + C(x, 80, 13, STEEL, 3) for x in (-106, 116)) + C(176, 30, 9, YEL, 3)
    return b + B('url(#hu)', 'M-20 32L-150 120H-84L92 32Z', 6) + L('M-6 44L-104 112', RED, 7) + Q(-160, 108, 84, 24, RED, 11, 5) + B(YEL, 'M-160 112L-192 120L-160 128Z', 3)
def greeble(x0, x1, y0, y1, seed):
    """Boxes, pipes and lamps on the side of the long ship."""
    q = random.Random(seed); b = ''; x = x0
    while x < x1:
        w = q.randint(34, 92); y = y0 + q.randint(0, 8)
        while y < y1 - 20:
            h = q.randint(18, 44); h = min(h, y1 - y - 6); k = q.randint(0, 6)
            b += Q(x, y, w - 6, h, q.choice((STEEL, GREY, GREY, DARK)), 3, 3)
            if k == 0: b += ''.join(R(x + 7 + i * 10, y + h / 2 - 3, 6, 6, q.choice((YEL, GLOW, YEL))) for i in range(int((w - 14) // 10)))
            elif k == 1: b += L(f'M{x+7} {f(y+h*.35)}H{x+w-14}M{x+7} {f(y+h*.65)}H{x+w-14}', INK, 2.500)
            elif k == 2 and h > 24: b += C(x + w / 2 - 3, y + h / 2, h * .3, INK) + C(x + w / 2 - 3, y + h / 2, h * .18, q.choice((RED, TEAL, YEL)))
            y += h + 5
        x += w
    return b
def hull(part, seed):
    """One stretch of the long ship; part: 'nose', 'mid' or 'tail'. It flies to the right, so the page shows its nose first. 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#sp)') + stars(seed, 150)
    end = {'nose': 760, 'mid': 1810, 'tail': 1810}[part]; st = 210 if part == 'tail' else -910
    if part == 'nose': body = B('url(#hu)', f'M-910 84H470L{end} 178Q{end+20} 190 {end} 202L470 268H-910Z', 7)
    elif part == 'tail': body = ''.join(B('#ff7a1f', f'M216 {y}C130 {y-6} 90 {y+14} 0 {y+14}C-70 {y+16} -120 {y+22} -260 {y+22}C-120 {y+34} 90 {y+48} 216 {y+42}Z', 0) + B(YEL, f'M216 {y+8}C160 {y+6} 130 {y+18} 60 {y+20}C130 {y+28} 160 {y+36} 216 {y+34}Z', 0) for y in (96, 156, 216)) + ''.join(B(DARK, f'M262 {y-4}H214Q196 {y+20} 214 {y+46}H262Z', 5) for y in (96, 156, 216)) + B('url(#hu)', 'M250 84H1810V268H250Z', 7)
    else: body = B('url(#hu)', 'M-910 84H1810V268H-910Z', 7)
    a, z = (-900, 470) if part == 'nose' else (262, 1800) if part == 'tail' else (-900, 1800)
    body += greeble(a, z, 96, 158, seed) + greeble(a, z, 196, 258, seed + 1) + Q(a - 6, 163, z - a + 12, 27, DARK, 0, 4) + ''.join(R(x, 171, 13, 11, YEL if (x // 26) % 4 else GLOW) for x in range(a + 8, z - 14, 26)) + ''.join(Q(x, 44, 88, 42, GREY, 4, 5) + Q(x + 16, 22, 50, 24, STEEL, 4, 4) + L(f'M{x+40} 22V4', INK, 4) + C(x + 40, 6, 5, RED) + ''.join(R(x + 12 + i * 14, 58, 8, 10, YEL) for i in range(5)) for x in range(a + 90, z - 90, 330)) + ''.join(B(DARK, f'M{x} 268H{x+120}L{x+96} 306H{x+24}Z', 5) + C(x + 60, 288, 8, RED, 3) for x in range(a + 200, z - 130, 370))
    if part == 'nose': body += C(610, 184, 30, GLOW, 6) + C(610, 184, 14, WHITE) + L('M480 112L700 170M480 244L700 206', INK, 5)
    return b + (f'<g transform="translate(240 0)">{body}</g>' if part == 'tail' else body)
def plaid(h=180, a=RED, x0=-900, x1=1800):
    """The streaks of plaid."""
    b = R(x0, 0, x1 - x0, h + 2, a) + ''.join(R(x, 0, 46, h + 2, '#0f5a3c').replace('/>', ' opacity=".7"/>') + R(x + 70, 0, 5, h + 2, YEL) + R(x + 18, 0, 4, h + 2, WHITE).replace('/>', ' opacity=".7"/>') for x in range(x0, x1, 116))
    return b + ''.join(R(x0, y, x1 - x0, 38, '#0f5a3c').replace('/>', ' opacity=".7"/>') + R(x0, y + 58, x1 - x0, 5, YEL) + R(x0, y + 16, x1 - x0, 4, WHITE).replace('/>', ' opacity=".7"/>') for y in range(8, int(h), 92))
def fly():
    """The camper going so fast that the stars turn to plaid; 180 high."""
    b = plaid(); q = random.Random(4); return b + ''.join(L(f'M{x} {y}h{w}', WHITE, 3, 'opacity=".75"') for x, y, w in ((q.randint(-900, 1700), q.randint(6, 176), q.randint(60, 200)) for _ in range(60))) + ''.join(put(camper(), x, 92, .62) for x in (470, -330, 1290))
def switches():
    """Switches much too large; 180 high."""
    b = R(-900, 0, 2700, 182, DARK) + Q(-910, 8, 2720, 164, GREY, 0, 5) + ''.join(C(x, y, 4, INK) for x in range(-880, 1800, 60) for y in (20, 160))
    for i, x in enumerate(range(-870, 1800, 132)):
        k = i % 5
        b += (Q(x - 34, 34, 68, 112, INK, 9) + Q(x - 24, 44, 48, 48, RED, 7, 4) + L(f'M{x-12} 56H{x+12}', '#ff8a80', 6)) if k == 0 else (C(x, 92, 44, INK) + C(x, 92, 37, YEL, 4) + L(f'M{x} 92L{x+20} 66', INK, 9)) if k == 1 else (Q(x - 14, 34, 28, 112, INK, 13) + Q(x - 38, 56, 76, 30, TEAL, 9, 5)) if k == 2 else (C(x, 92, 46, STEEL, 5) + C(x, 86, 36, RED, 5) + P('#ff9a8f', f'M{x-24} 78Q{x-10} 58 {x+10} 60Q{x-10} 66 {x-18} 84Z')) if k == 3 else (C(x, 112, 26, STEEL, 5) + L(f'M{x} 110L{x+16} 46', INK, 19) + L(f'M{x} 110L{x+16} 46', STEEL, 10) + C(x + 17, 42, 16, BLUE, 5))
    return b
def planet(r, c, k, ring=0): return (f'<ellipse rx="{f(r*1.9)}" ry="{f(r*.42)}" fill="none" stroke="{k}" stroke-width="{f(r*.17)}" transform="rotate(-16)"/>' if ring else '') + C(0, 0, r, c, 5) + ''.join(L(f'M{f(-r*w)} {f(r*y)}Q0 {f(r*(y+.18))} {f(r*w)} {f(r*y)}', k, r * .09) for y, w in ((-.5, .78), (-.05, .92), (.42, .82))) + (f'<path fill="none" stroke="{INK}" stroke-width="{f(r*.2+4)}" transform="rotate(-16)" d="M{f(-r*1.9)} 0A{f(r*1.9)} {f(r*.42)} 0 0 0 {f(r*1.9)} 0"/><path fill="none" stroke="{k}" stroke-width="{f(r*.17)}" transform="rotate(-16)" d="M{f(-r*1.9)} 0A{f(r*1.9)} {f(r*.42)} 0 0 0 {f(r*1.9)} 0"/>' if ring else '')
nose = lambda: hull('nose', 3)
mid = lambda: hull('mid', 8)
mid2 = lambda: hull('mid', 21)
tail = lambda: hull('tail', 14)
