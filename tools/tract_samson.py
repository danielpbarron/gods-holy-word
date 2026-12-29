"""The drawings of the tract design "Samson and Dagon's house" (tools/tracts.py, and its QR code in tools/tract_codes.py), black figures on red clay with the lines
scratched in, as on old jars: Samson grinding in the house of prisoners, bound in bronze (Judges 16:21), his hair growing again (16:22), the people on the roof
(16:27), Samson between the two middle pillars (16:29), and the house falling (16:30). Dagon is not drawn. Our own drawings."""
from tract_kit import *
CLAY, DEEP, PALE, INK, CREAM, WINE = '#d8742f', '#b9561f', '#e99252', '#190e0a', '#f4e2c4', '#7e1c14'
S = lambda d, w=2.4, c=CLAY: L(d, c, w)
def slip(x0=-900, x1=1800, y0=0, y1=342, seed=1, c=CLAY, n=70):
    """Red clay, a little uneven from the wheel."""
    r = random.Random(seed); return R(x0, y0, x1 - x0, y1 - y0, c) + ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(80,340):.0f}" ry="{r.uniform(3,13):.0f}" fill="{r.choice((DEEP,PALE))}" opacity="{r.uniform(.08,.2):.2f}"/>' for _ in range(n))
def key(y, h=44, x0=-900, x1=1800, c=INK, line=True):
    """The running key pattern."""
    u = h / 7; w = 8 * u; d = ''.join(f'M{f(x)} {f(y+h-u*1.0)}V{f(y+u)}H{f(x+6*u)}V{f(y+5*u)}H{f(x+3*u)}V{f(y+3*u)}H{f(x+4.2*u)}M{f(x)} {f(y+h-u)}H{f(x-2*u)}' if False else f'M{f(x)} {f(y+6*u)}V{f(y+u)}H{f(x+6*u)}V{f(y+5*u)}H{f(x+2.4*u)}V{f(y+3*u)}H{f(x+4.2*u)}' for x in (x0 + i * w for i in range(int((x1 - x0) / w) + 2)))
    return (R(x0, y - 7, x1 - x0, 4, c) + R(x0, y + h + 3, x1 - x0, 4, c) if line else '') + L(d + f'M{x0} {f(y+6*u)}H{x1}', c, u * 1.05, 'stroke-linejoin="miter"').replace('stroke-linecap="round"', 'stroke-linecap="butt"')
def tongues(y, h=30, x0=-900, x1=1800, st=20): return ''.join(P((INK, WINE)[i % 2], f'M{x+2} {y}H{x+st-2}V{y+h-9}Q{x+st/2} {y+h+4} {x+2} {y+h-9}Z') for i, x in enumerate(range(x0, x1, st))) + R(x0, y - 4, x1 - x0, 4, INK)
def rosette(x, y, r, c=INK): return f'<g transform="translate({x} {y})">' + ''.join(f'<path transform="rotate({a})" fill="{c}" d="M0 {-r*.24:.1f}C{r*.3:.1f} {-r*.5:.1f} {r*.2:.1f} {-r} 0 {-r}S{-r*.3:.1f} {-r*.5:.1f} 0 {-r*.24:.1f}Z"/>' for a in range(0, 360, 45)) + C(0, 0, r * .16, WINE) + '</g>'
def pillar(h=330, w=58, seed=1, crack=False):
    """A pillar of the house, standing on 0,0."""
    b = P(INK, f'M{-w*.74:.0f} 0V-16H{w*.74:.0f}V0ZM{-w/2} -16L{-w*.42:.1f} {-h+44}H{w*.42:.1f}L{w/2} -16ZM{-w*.42:.1f} {-h+44}C{-w*.5:.1f} {-h+26} {-w*.9:.1f} {-h+24} {-w*.92:.1f} {-h+14}H{w*.92:.1f}C{w*.9:.1f} {-h+24} {w*.5:.1f} {-h+26} {w*.42:.1f} {-h+44}ZM{-w} {-h+14}V{-h}H{w}V{-h+14}Z') + ''.join(S(f'M{f(w*u)} -20L{f(w*u*.84)} {-h+46}', 2.2) for u in (-.3, -.1, .1, .3)) + S(f'M{-w*.42:.1f} {-h+44}H{w*.42:.1f}M{-w*.9:.1f} {-h+14}H{w*.9:.1f}M{-w*.5} -16H{w*.5}', 3)
    if crack: r = random.Random(seed); y = -h * .8; x = -w * .4; d = f'M{f(x)} {f(y)}' + ''.join(f'l{r.randint(9,17)} {r.randint(-4,26)}' for _ in range(4)); b += S(d, 5, CLAY) + S(f'M{f(w*.4)} {f(-h*.38)}' + ''.join(f'l{-r.randint(8,16)} {r.randint(-3,24)}' for _ in range(4)), 4)
    return b
def samson():
    """Samson from behind, an arm on each pillar, his feet set apart; about 300 high, on 0,0."""
    leg = lambda s: P(INK, limb([(s * 20, -140, 27), (s * 52, -84, 21), (s * 66, -44, 15), (s * 78, -8, 11)]), f'M{s*66} -12C{s*74} -18 {s*88} -14 {s*106} -3L{s*106} 2H{s*66}Z') + S(f'M{s*44} -92Q{s*54} -74 {s*58} -52M{s*66} -40Q{s*72} -30 {s*74} -20', 2.6)
    arm = lambda s: P(INK, limb([(s * 46, -236, 21), (s * 92, -238, 18), (s * 118, -250, 14), (s * 146, -264, 11)]), limb([(s * 142, -254, 9), (s * 150, -272, 12), (s * 152, -290, 9)])) + S(f'M{s*62} -248Q{s*82} -256 {s*98} -248M{s*66} -226Q{s*84} -220 {s*100} -230M{s*120} -260Q{s*130} -264 {s*138} -268', 2.6) + L(f'M{s*126} -266L{s*136} -246', CREAM, 7) + ''.join(f'<ellipse cx="{s*(133-i*3)}" cy="{-236+i*15}" rx="5" ry="8" fill="none" stroke="{CREAM}" stroke-width="3"/>' for i in range(3))
    b = leg(-1) + leg(1) + arm(-1) + arm(1) + P(WINE, 'M-58 -250C-36 -264 36 -264 58 -250L98 -262C106 -250 106 -230 98 -218L60 -212C54 -190 44 -170 42 -152H-42C-44 -170 -54 -190 -60 -212L-98 -218C-106 -230 -106 -250 -98 -262Z') + S('M-92 -258Q-84 -240 -92 -222M92 -258Q84 -240 92 -222', 3, CREAM) + S('M0 -248V-172M-22 -250Q-18 -210 -20 -172M22 -250Q18 -210 20 -172M-58 -212Q-44 -226 -42 -244M58 -212Q44 -226 42 -244', 2.2)
    b += P(WINE, 'M-42 -166H42L62 -92Q0 -74 -62 -92Z') + S('M-50 -110Q0 -92 50 -110', 3, CREAM) + ''.join(C(x, -99 + abs(x) * -.12, 3, CREAM) for x in range(-42, 43, 12)) + S('M-24 -158L-32 -108M0 -158V-104M24 -158L32 -108', 2.2) + P(CREAM, 'M-43 -172H43V-160H-43Z') + ''.join(C(x, -166, 2.4, INK) for x in range(-36, 37, 9))
    b += P(INK, 'M-17 -250C-18 -264 18 -264 17 -250Z', 'M-25 -278C-30 -314 30 -314 25 -278C22 -256 -22 -256 -25 -278Z') + ''.join(P(INK, limb([(x, -300 + abs(x) * .3, 6), (x * 1.18, -278, 5.4), (x * 1.24, -262 + abs(x) * .1, 3)])) for x in (-24, -16, -8, 0, 8, 16, 24)) + S('M-20 -300Q-24 -282 -26 -268M-12 -304Q-15 -284 -16 -262M-4 -306Q-5 -286 -5 -260M4 -306Q5 -286 5 -260M12 -304Q15 -284 16 -262M20 -300Q24 -282 26 -268', 2)
    return b
def soul(kind=0, c=INK):
    """One of the people, 100 high, on 0,0: 0 a man, 1 a woman, 2 a lord."""
    robe = WINE if kind == 2 else c; b = P(c, limb([(-9, -72, 5), (-27, -88, 4.4), (-23, -112, 3.4)]), limb([(9, -72, 5), (30, -80, 4.4), (42, -98, 3.4)])) + P(robe, 'M-12 -80C-17 -60 -13 -48 -15 -36L-20 -4H20L15 -36C13 -48 17 -60 12 -80Q0 -88 -12 -80Z') + P(c, 'M-14 -4H-2V0H-18ZM4 -4H18L22 0H4Z')
    b += S('M-13 -46H13M-8 -42L-12 -8M0 -42V-8M8 -42L12 -8', 1.9, CREAM if kind == 2 else CLAY) + (S('M-17 -14H17', 2.6, CREAM) if kind else '')
    b += P(c, 'M-6 -80V-88C-14 -98 -8 -112 3 -111C10 -110 12 -104 12 -100L16 -94L12 -92V-88C10 -84 6 -85 5 -85V-80Z') + S('M5 -100h5', 1.8) + (P(CREAM, 'M-11 -103C-9 -112 6 -115 12 -105L9 -109C2 -111 -5 -109 -11 -103Z') if kind == 2 else '') + (P(c, 'M-10 -100C-18 -96 -17 -84 -12 -80L-6 -86Z') if kind == 1 else P(c, 'M12 -92C13 -84 9 -78 4 -80L5 -87Z'))
    return b
def cast(i): return '<defs>' + ''.join(f'<g id="{i}{k}">{soul(k)}</g>' for k in range(3)) + '</defs>'
def crowd(i, y, k, x0, x1, step, seed, skip=None):
    r = random.Random(seed); b = ''
    for x in range(x0, x1, step):
        if not skip or not skip[0] < x < skip[1]: g = r.choice((1, -1)) * k; b += f'<use href="#{i}{r.choice((0,0,1,1,2))}" transform="translate({x+r.randint(-4,4)} {y}) scale({g:.2f} {k})"/>'
    return b
def falling(i, spots, seed): r = random.Random(seed); return ''.join(f'<use href="#{i}{r.randrange(3)}" transform="translate({x} {y}) rotate({r.randint(-160,160)}) scale({k})"/>' for x, y, k in spots)
def block(x, y, w, h, a): return turn(P(INK, f'M{-w/2} {-h/2}H{w/2-4}L{w/2} {h/2-3}H{-w/2+3}Z') + S(f'M{-w/2+6} {-h/2+6}H{w/2-9}', 2), x, y, a, 1)
def cover(x0=-1300, x1=2300, y0=-900):
    b = slip(x0, x1, y0, 700, 2, n=200) + cast('sma') + key(-70, 44, x0, x1) + tongues(-14, 30, x0, x1)
    b += crowd('sma', 122, .9, x0, x1, 52, 3, (240, 660)) + falling('sma', ((270, 100, .9), (352, 128, .9), (548, 120, .9), (630, 96, .9), (450, 86, .8)), 5)
    for a, e in ((x0, 262), (638, x1)): b += R(a, 122, e - a, 34, INK) + R(a, 162, e - a, 12, WINE) + S(f'M{a} 139H{e}', 3) + ''.join(R(x, 128, 9, 9, CLAY) for x in range(a, e, 26))
    b += turn(R(-96, -17, 192, 34, INK) + S('M-90 0H90', 3) + R(-96, 22, 192, 11, WINE), 356, 176, 13, 1) + turn(R(-90, -17, 180, 34, INK) + S('M-84 0H84', 3) + R(-90, 22, 180, 11, WINE), 552, 172, -15, 1)
    b += turn(pillar(392, 62, 3, True), 262, 600, -5, 1) + turn(pillar(392, 62, 7, True), 638, 600, 5, 1) + ''.join(put(pillar(420, 56), x, 600, 1) for x in (-60, 960, -340, 1240, -620, 1520, -900, 1800, -1180, 2080))
    b += put(samson(), 450, 600, 1.12) + ''.join(block(*q) for q in ((420, 226, 56, 26, 24), (500, 206, 44, 24, -36), (346, 258, 34, 20, 50), (566, 262, 36, 20, -18), (300, 300, 26, 16, 30), (604, 320, 24, 16, 60), (450, 176, 38, 20, 8)))
    b += crowd('sma', 600, 1.24, x0, x1, 92, 9, (150, 760)) + f'<use href="#sma2" transform="translate(160 600) scale(1.24)"/><use href="#sma2" transform="translate(744 600) scale(-1.24 1.24)"/>'
    return b + R(x0, 600, x1 - x0, 7, INK) + key(616, 36, x0, x1, line=False) + R(x0, 656, x1 - x0, 60, INK)
def one():
    """They bound him in the bronze, and he was a grinder in the house of prisoners; and the hair of his head began to grow."""
    b = slip(seed=11) + tongues(6, 24) + R(-900, 300, 2700, 6, INK) + key(308, 28, line=False)
    mill = P(INK, 'M-96 0V-40H96V0Z', 'M-82 -46C-86 -84 86 -84 82 -46Z') + S('M-90 -20H90M-70 -56Q0 -70 70 -56', 3) + ''.join(S(f'M{x} -36V-4', 2.2) for x in range(-80, 90, 20)) + L('M-60 -62L-152 -152', INK, 13) + S('M-66 -68L-146 -146', 2.4)
    body = P(INK, limb([(-4, -112, 21), (-34, -62, 16), (-62, -6, 9)]), 'M-74 -8L-46 -10L-40 0H-76Z', limb([(4, -112, 21), (26, -62, 16), (20, -6, 9)]), 'M10 -8L30 -10L46 0H10Z') + P(WINE, limb([(0, -116, 26), (16, -158, 30), (42, -194, 27)])) + S('M-14 -140Q6 -176 26 -206M6 -128Q24 -160 48 -184', 2.2) + P(WINE, 'M-30 -132L30 -120L34 -74L-46 -78Z') + S('M-40 -90L32 -86', 3, CREAM) + P(CREAM, 'M-28 -138L32 -126L31 -116L-30 -128Z')
    body += P(INK, limb([(44, -196, 15), (76, -164, 12), (108, -152, 9)]), limb([(30, -186, 15), (64, -148, 12), (98, -136, 9)])) + P(WINE, limb([(40, -198, 19), (58, -180, 18), (70, -168, 16)]), limb([(30, -190, 19), (46, -168, 18), (58, -154, 16)])) + S('M50 -144L82 -174', 3, CREAM) + ''.join(L(f'M{x} {y}l5 16', CREAM, 6) for x, y in ((92, -166), (82, -150))) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4.500" fill="none" stroke="{CREAM}" stroke-width="3" transform="rotate({a} {x} {y})"/>' for x, y, a in ((92, -130, 60), (90, -116, 90), (82, -102, 120), (70, -90, 140), (54, -80, 160), (36, -74, 170)))
    body += turn(P(INK, 'M-20 4C-30 -22 -14 -42 8 -38C24 -34 26 -22 24 -14L30 -4L22 0L18 14C8 20 -8 18 -12 10Z') + ''.join(P(INK, limb([(x, y, 5), (x - 11, y + 13, 4.4), (x - 14, y + 27, 2)])) for x, y in ((-20, -20), (-16, -30), (-8, -36), (-22, -10))) + S('M6 -16l11 3M-14 -30Q-24 -16 -28 -2M-6 -34Q-18 -20 -22 -6', 2.4), 66, -222, 26, 1)
    for x in (560, -260, 1380): b += put(mill, x, 300, 1.06) + put(body, x - 262, 300, 1.04)
    return b + ''.join(put(pillar(262, 40), x, 300, 1) for x in (180, 780, -640, 1000, -40, 1620, -460, 1200)) + ''.join(rosette(x, y, 15) for x, y in ((470, 80), (640, 90), (420, 130), (-350, 80), (-180, 90), (1290, 80), (1460, 90)))
def two():
    """And upon the roof about three thousand men and women, looking at the laughing of Samson."""
    b = slip(seed=21) + cast('smb') + tongues(300, 26)
    for y, k, st in ((104, .8, 34), (192, .9, 38), (286, 1.02, 44)): b += crowd('smb', y, k, -900, 1820, st, y) + R(-900, y, 2700, 5, INK)
    return b
def ring(): return slip(y1=182, seed=31) + key(16, 38) + key(128, 38) + ''.join(rosette(x, 91, 24, INK) + P(WINE, f'M{x+44} 72Q{x+60} 91 {x+44} 110Q{x+28} 91 {x+44} 72Z') for x in range(-880, 1800, 88))
def three():
    """And he pushed in strength, and the house fell upon the lords and upon all the people who were in it."""
    b = slip(seed=41, c='#c9622a') + cast('smc') + R(-900, 306, 2700, 5, INK) + key(314, 24, line=False); r = random.Random(43)
    for i, x in enumerate(range(-840, 1800, 190)): b += turn(pillar(300, 48, i, True), x, 306, (-34, 28, 58, -52, 40, -24)[i % 6], .96)
    b += ''.join(block(x + r.uniform(-20, 20), r.uniform(10, 280), r.randint(28, 78), r.randint(18, 34), r.randint(-80, 80)) for x in range(-880, 1800, 46))
    return b + falling('smc', [(int(x + r.uniform(-20, 20)), int(r.uniform(70, 280)), round(r.uniform(.8, 1.06), 2)) for x in range(-860, 1800, 74)], 47)
def locks():
    """The hair of his head, growing again."""
    b = R(-900, 0, 2700, 182, INK); d = ''
    for i, x in enumerate(range(-910, 1820, 26)): d += f'M{x} -8' + 'q13 12 0 24t0 24' * 4
    return b + L(d, CLAY, 3.2) + L(''.join(f'M{x+13} -8' + 'q13 12 0 24t0 24' * 4 for x in range(-910, 1820, 26)), CREAM, 1.8, 'opacity=".75"') + tongues(158, 24).replace(INK, CLAY) + ''
def four():
    """More died in his death than died in his life: the jar itself in pieces."""
    r = random.Random(61); b = R(-900, 0, 2700, 342, INK); pts = [(x + r.uniform(-34, 34), y + r.uniform(-30, 30)) for x in range(-940, 1860, 128) for y in (20, 130, 240, 340)]
    art = slip(seed=62) + tongues(8, 28) + key(44, 40) + cast('smd') + crowd('smd', 236, 1.16, -900, 1820, 78, 63) + ''.join(put(pillar(142, 34), x, 236, 1) for x in range(-820, 1800, 312)) + R(-900, 236, 2700, 6, INK) + key(256, 40) + R(-900, 312, 2700, 30, INK)
    b = f'<defs><g id="smart">{art}</g></defs>' + b
    from tract_bush import cells
    for i, (px, py, q) in enumerate(cells(-900, 1800, 0, 342, 116, 65)):
        cx, cy = sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q); k = [(cx + (x - cx) * .93, cy + (y - cy) * .93) for x, y in q]; dx, dy, a = r.uniform(-7, 7), r.uniform(-7, 9), r.uniform(-7, 7)
        b += f'<clipPath id="smk{i}"><path d="{poly(k)}"/></clipPath><g transform="rotate({a:.1f} {cx:.0f} {cy:.0f}) translate({dx:.0f} {dy:.0f})"><path d="{poly(k)}" fill="{DEEP}" transform="translate(2.500 4)"/><g clip-path="url(#smk{i})"><use href="#smart"/></g></g>'
    return b
