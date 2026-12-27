"""The drawings of the tract design "The open window" (tools/tracts.py, and its QR code in tools/tract_codes.py): a hospital's locked ward in the 1960s, white and
pale green: wired glass, a wall clock, playing cards, a chart, a ring of keys, and a window broken open on the morning, with wild geese going over the hills
("if the son makes you free", John 8:36). Our own drawings, with nothing taken from any film; no patients are drawn and none are mocked."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, MINT, PALE, WHITE, STEEL, GREEN, RED, DAWN, GOLD, NAVY = '#22373a', '#a9d0bd', '#dcece2', '#fafcf8', '#9fb2b5', '#4f8a76', '#d8432f', '#ffb27a', '#ffd98a', '#2d4d66'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('wa', ((0, '#5a9cc8', 1), (.4, '#f3b7a4', 1), (.65, '#ffbd86', 1), (1, '#ffe3a6', 1))) + G('wg', ((0, '#cfe4e2', 1), (1, '#e9f3ec', 1)))
def goose(c=INK, up=1):
    """A wild goose flying to the right."""
    return B(c, 'M-40 4C-20 -8 6 -8 24 -2L52 -10C58 -14 68 -12 72 -6L60 -3L28 8C8 16 -18 14 -40 4Z', 0) + B(c, f'M-8 2C{-30} {-20*up} {-34} {-48*up} {-24} {-66*up}C{-8} {-50*up} {14} {-30*up} 18 2Z', 0) + B(c, f'M4 0C{2} {-20*up} {18} {-44*up} {34} {-54*up}C{34} {-34*up} {28} {-14*up} 18 2Z', 0).replace('/>', ' opacity=".7"/>')
def geese(n=9, c=INK, s=.6, dx=30, dy=17): return ''.join(put(goose(c, 1 if i % 2 else -.7), -abs(i - n // 2) * dx * s * 1.4, (i - n // 2) * dy * s * 1.8, s * .72) for i in range(n))
def hills(x0, x1, y, h): w = x1 - x0; return P('#6f8fa0', f'M{x0} {y}Q{x0+w*.2} {y-h*.9} {x0+w*.42} {y-h*.4}T{x0+w*.8} {y-h*.6}T{x1} {y-h*.3}V{y+h}H{x0}Z') + P('#3f6a5a', f'M{x0} {y+h*.35}Q{x0+w*.3} {y-h*.3} {x0+w*.6} {y+h*.2}T{x1} {y}V{y+h}H{x0}Z')
def mesh(x, y, w, h, c='#7f999b', st=22):
    b = ''
    for k in range(-int(h // st) - 1, int(w // st) + 2):
        for d in (1, -1):
            x0 = k * st if d == 1 else k * st + h; t0, t1 = 0, h
            if d == 1: a = max(0, -x0); e = min(h, w - x0)
            else: a = max(0, x0 - w); e = min(h, x0)
            if e > a: b += f'M{f(x+x0+d*a)} {f(y+a)}L{f(x+x0+d*e)} {f(y+e)}'
    return L(b, c, 1.800)
def window(w=300, h=330, broken=1, n=9):
    """The ward's window of wired glass; top left at 0,0. broken: a hole in it with the morning behind."""
    b = Q(-14, -14, w + 28, h + 28, WHITE, 0, 5) + f'<rect width="{w}" height="{h}" fill="{"url(#wa)" if broken else "url(#wg)"}"/>'
    if broken:
        b += C(w * .5, h * .62, w * .13, '#fff3cc') + hills(0, w, h * .74, h * .26) + (f'<g transform="translate({f(w*.62)} {f(h*.36)}) rotate(-8) scale({f(w/360)})">{geese(n)}</g>' if n else '')
        q = random.Random(5); m = 26; hole = [(w * .5 + w * (.42 if i % 2 else .33) * math.cos(a) * q.uniform(.92, 1.06), h * .5 + h * (.43 if i % 2 else .34) * math.sin(a) * q.uniform(.92, 1.06)) for i, a in enumerate(i * math.tau / m for i in range(m))]
        d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in hole) + 'Z'; k = f'wh{int(w)}{int(h)}'
        b += f'<clipPath id="{k}"><path clip-rule="evenodd" d="M0 0H{w}V{h}H0Z{d}"/></clipPath><g clip-path="url(#{k})"><rect width="{w}" height="{h}" fill="#dcebe6"/>{mesh(0, 0, w, h)}</g>' + L(d, WHITE, 7) + L(d, INK, 2.500)
    else: b += mesh(0, 0, w, h) + L(f'M{w/2} 0V{h}M0 {h/2}H{w}', INK, 13) + L(f'M{w/2} 0V{h}M0 {h/2}H{w}', WHITE, 6)
    return b + f'<rect width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="5"/>' + Q(-26, h + 12, w + 52, 16, WHITE, 0, 5)
def clock(r=60): k = r / 60; return f'<g transform="scale({f(k)})">' + C(0, 0, 60, STEEL, 5) + C(0, 0, 50, WHITE, 3) + ''.join(L(f'M{f(44*math.cos(a))} {f(44*math.sin(a))}L{f((34 if i%3==0 else 39)*math.cos(a))} {f((34 if i%3==0 else 39)*math.sin(a))}', INK, 5 if i % 3 == 0 else 3) for i, a in enumerate(i * math.tau / 12 for i in range(12))) + L('M0 0L-17 -20', INK, 6) + L('M0 0L6 -36', INK, 4) + L('M-4 10L10 -30', RED, 2) + C(0, 0, 4, RED) + '</g>'
SUIT = {'h': 'M0 14C-26 -4 -16 -22 -7 -20C-2 -19 0 -14 0 -12C0 -14 2 -19 7 -20C16 -22 26 -4 0 14Z', 'd': 'M0 -20L14 -2L0 16L-14 -2Z', 's': 'M0 -20C26 2 14 12 6 9L3 8L6 16H-6L-3 8L-6 9C-14 12 -26 2 0 -20Z', 'c': 'M-3 4L-6 16H6L3 4C8 14 22 6 16 -3C14 -7 9 -7 7 -5C12 -14 6 -20 0 -20S-12 -14 -7 -5C-9 -7 -14 -7 -16 -3C-22 6 -8 14 -3 4Z'}
def card(s='h', n=5, back=0):
    c = RED if s in 'hd' else INK; b = Q(-46, -66, 92, 132, WHITE, 9, 4)
    if back: return b + f'<rect x="-37" y="-57" width="74" height="114" rx="4" fill="{GREEN}"/>' + L(''.join(f'M{x} -57L{x+37} -20M{x+37} -57L{x} -20M{x} -20L{x+37} 18M{x+37} -20L{x} 18M{x} 18L{x+37} 57M{x+37} 18L{x} 57' for x in (-37, 0)), PALE, 2.500)
    pts = {1: [(0, 0)], 3: [(0, -36), (0, 0), (0, 36)], 4: [(-19, -30), (19, -30), (-19, 30), (19, 30)], 5: [(-19, -34), (19, -34), (0, 0), (-19, 34), (19, 34)], 7: [(-19, -36), (19, -36), (0, -18), (-19, 0), (19, 0), (-19, 36), (19, 36)]}[n]
    return b + ''.join(f'<path fill="{c}" transform="translate({x} {y+2}) scale({1.9 if n==1 else .78})" d="{SUIT[s]}"/>' for x, y in pts)
def keys(): return C(0, 0, 40, 'none', 13) + C(0, 0, 40, 'none', 6, STEEL) + ''.join(f'<g transform="rotate({a}) translate(0 40)">' + C(0, 14, 15, c, 4) + C(0, 12, 5, INK) + B(c, 'M-5 28V88H5V78H14V68H5V60H11V50H5V28Z', 4) + '</g>' for a, c in ((-38, STEEL), (-12, GOLD), (14, STEEL), (40, GOLD)))
def chart(): return Q(-62, -84, 124, 172, '#a8743c', 6, 5) + Q(-52, -66, 104, 146, WHITE, 0, 3) + Q(-26, -94, 52, 24, STEEL, 5, 4) + L('M-42 -44H42M-42 -30H20', STEEL, 4) + L(''.join(f'M{x} -12V44' for x in range(-42, 43, 14)) + ''.join(f'M-42 {y}H42' for y in range(-12, 45, 14)), MINT, 2) + L('M-42 26L-28 12L-14 30L0 2L14 18L28 -6L42 10', RED, 4) + L('M-42 60H42', STEEL, 4)
def bed(): return L('M-128 0V-104H-120M128 0V-78H120M-128 -104V-60M-104 -60V-98M-80 -60V-98M-128 -98H-72V-60M104 -44V-72M128 -72H84V-44', INK, 13) + L('M-128 0V-104H-120M128 0V-78H120M-104 -60V-98M-80 -60V-98M-128 -98H-72V-60M104 -44V-72M128 -72H84V-44', WHITE, 6) + Q(-122, -56, 244, 24, WHITE, 5, 4) + B(MINT, 'M-60 -60C-20 -70 60 -70 122 -58V-26H-60Z', 4) + B(WHITE, 'M-118 -56C-122 -80 -64 -82 -66 -56Z', 4)
def wall(h, y=214): return R(-900, 0, 2700, h + 2, PALE) + R(-900, y, 2700, h - y + 2, MINT) + L(f'M-900 {y}H1800', INK, 4) + R(-900, y + 6, 2700, 5, WHITE)
def tiles(y, h): return R(-900, y, 2700, h, '#c9d8d0') + ''.join(R(x + (j % 2) * 34, y + j * 17, 34, 17, '#b3c7bd') for j in range(int(h // 17) + 1) for x in range(-900, 1800, 68)) + L(f'M-900 {y}H1800', INK, 4)
def ward():
    """The ward at night: beds, windows shut; 340 high."""
    b = wall(342, 200) + tiles(296, 48)
    for x in (450, 90, 810, -270, -630, 1170, 1530): b += put(window(120, 130, 0), x - 60, 34) + put(bed(), x, 312, 1.08)
    return b + ''.join(put(clock(34), x, 70) for x in (270, 630, -450, 1350))
def office():
    """The office behind the glass: clock, charts, keys; 340 high."""
    b = wall(342, 260) + Q(-910, 24, 2720, 196, '#eef6f1', 0, 6) + mesh(-900, 27, 2700, 190, '#c3d6cf', 26) + ''.join(Q(x - 6, 20, 12, 204, WHITE, 0, 4) for x in (335, 755, -565, -145, 1235, 1655)) + Q(-910, 218, 2720, 22, STEEL, 0, 5)
    for o in (0, -900, 900): b += f'<g transform="translate({o} 0)">' + put(clock(82), 450, 118) + put(chart(), 246, 134, .9) + put(keys(), 652, 74, 1) + put(chart(), 830, 134, .9) + put(keys(), 60, 74, 1) + Q(300, 240, 300, 42, WHITE, 0, 5) + '</g>'
    return b
def table():
    """Playing cards on the day room's table; 340 high."""
    b = R(-900, 0, 2700, 342, GREEN) + ''.join(C(x + (j % 2) * 30, 14 + j * 30, 2.500, '#447a68') for j in range(12) for x in range(-890, 1800, 60))
    q = random.Random(8); o = [('h', 5), ('s', 4), ('d', 1), ('c', 7), ('h', 3), ('s', 1), ('d', 4), ('c', 5), ('h', 7), ('s', 3)]
    for i, x in enumerate(range(-870, 1800, 118)): k = o[i % 10]; b += f'<g transform="translate({x} {(108, 220)[i%2]+q.randint(-14,14)}) rotate({q.randint(-28,28)}) scale(1.24)">{card(k[0], k[1], i % 5 == 3)}</g>'
    return b
def morning():
    """The window broken open on the morning; 340 high."""
    b = wall(342, 300)
    for x in (450, -450, 1350): b += put(window(420, 270, 1), x - 210, 22) + ''.join(put(window(150, 210, 0), x + d, 50) for d in (-425, 275)) + ''.join(B(WHITE, f'M{x+a} 336l{e} -20l12 24Z', 2.500) for a, e in ((-150, 10), (-90, -8), (-20, 14), (60, 4), (130, 12)))
    return b
def cards(): return R(-900, 0, 2700, 182, RED) + ''.join(put(card(*(('s', 1), ('h', 5), ('c', 4), ('d', 7), ('s', 3), ('h', 1), ('c', 1), ('d', 3))[i % 8]), x, 91, 1.12) for i, x in enumerate(range(-870, 1800, 120)))
def flight(): return R(-900, 0, 2700, 182, 'url(#wa)') + ''.join(put(geese(9), x, 74, 1) for x in (500, 130, 870, -240, -610, -980, 1240, 1610)) + hills(-900, 1800, 166, 40)
