"""The QR code picture of holygods.org/tract/letter/ in motion: "Write the vision, and make it plain on tablets, that he who reads it may run" (Habakkuk 2:2). A red marker writes the title, a blue one the
words below, and a yellow one goes over them; then they leave the page. The code and the address are there from the beginning, and nothing that is written moves."""
import math
import tract_codes as tc
from common import D, FPS, T0, TOP, defs, go, left, shown, soft, use, wave
NAME, FILE = 'letter', 'IMG_0202'         # Habakkuk 2:2
RED, NAVY, YEL, TAU = '#d4121e', '#14256e', '#fff04a', math.tau


def marker(c, dark, light):
    """A marker, its tip at 0,0 and the rest of it above, about 1,000 long."""
    return (f'<path fill="#000" opacity=".13" d="M14 34L60 -60L150 -120V-980H-10V-120Z" transform="translate(56 30)"/><path fill="{dark}" d="M-13 -4Q0 8 13 -4L22 -52H-22Z"/><path fill="#d9d6cf" d="M-24 -50H24L40 -116H-40Z"/><path fill="#b9b5ab" d="M8 -50H24L40 -116H18Z"/>'
            f'<path fill="#2b2b30" d="M-46 -112H46L62 -210H-62Z"/><path fill="#45454d" d="M-30 -112H-12L-22 -210H-46Z"/><rect x="-66" y="-860" width="132" height="654" rx="10" fill="{c}"/><rect x="-46" y="-850" width="22" height="636" rx="11" fill="{light}"/><rect x="38" y="-856" width="28" height="646" fill="{dark}"/>'
            f'<path fill="#fffdf6" d="M-66 -640H66V-420H-66Z"/><path fill="{c}" d="M-66 -604H66V-582H-66ZM-66 -478H66V-456H-66Z"/><rect x="-58" y="-1010" width="116" height="160" rx="18" fill="#2b2b30"/><rect x="-40" y="-1000" width="18" height="140" rx="9" fill="#50505a"/>')
def highlighter():
    """A yellow highlighter, its edge at 0,0 and the rest above, about 760 long."""
    return ('<path fill="#000" opacity=".13" d="M-20 30L70 -60L170 -130V-740H-20V-130Z" transform="translate(56 30)"/><path fill="#f2d90c" d="M-34 6L34 -10L30 -66H-30Z"/><path fill="#3a3a40" d="M-38 -62H38L62 -140H-62Z"/><path fill="#56565f" d="M-26 -62H-8L-18 -140H-46Z"/>'
            '<path fill="#ffe81f" d="M-74 -134H74V-640Q74 -676 40 -676H-40Q-74 -676 -74 -640Z"/><path fill="#fff79a" d="M-50 -150H-24V-650H-50Z"/><path fill="#e0c400" d="M44 -134H74V-640Q74 -660 62 -670H44Z"/><path fill="#3a3a40" d="M-74 -420H74V-330H-74Z"/><path fill="#3a3a40" d="M-44 -672H44V-740Q44 -756 28 -756H-28Q-44 -756 -44 -740Z"/>')
def line(t, a, b, x0, x1, y, h, n, turn=-2):
    """A line being written from frame a to frame b: how far along it is, and where the tip of the marker is. n strokes up and down."""
    k = go(t, a, b); x = x0 + (x1 - x0) * k; up = .5 + .5 * math.cos(TAU * n * k) if 0 < k < 1 else .5; r = math.radians(turn); return k, x + 8 * math.sin(TAU * n * k * 2), y + math.tan(r) * (x - x0) - h * up
TITLE, ONE, TWO = (-1, 10.2, 104, 1118, 176, 118, 11), (-1, 4, 112, 992, 1332, 78, 13), (4.5, 9.3, 112, 960, 1456, 78, 13)
def wrote(t, l, svg, i):
    """What stands of a line so far."""
    k, x, _ = line(t, *l); y, h = l[4], l[5]
    return svg if k >= 1 else '' if k <= 0 else f'<clipPath id="w{i}"><path d="M0 {y-h*2}H{x+h*.32:.1f}L{x-h*.14:.1f} {y+h*.7}H0Z"/></clipPath><g clip-path="url(#w{i})">{svg}</g>'
def pen(t, gid, lines, turn, away, come):
    """A marker at the end of what it writes; it comes at the frame come, and goes off as soon as its last line is done."""
    z = shown(t); k = 0
    for l in lines:
        k, x, y = line(t, *l)
        if k < 1: break
    if z < lines[0][0]: w = 1 - soft(go(t, come, lines[0][0])); w = -w
    else:
        w = go(t, lines[-1][1], 12.9) ** 1.5
        for l, m in zip(lines, lines[1:]):       # from the end of one line to the beginning of the next
            if l[1] <= z < m[0]: u = soft(go(t, l[1], m[0])); _, xa, ya = line(t, *l); x, y = xa + (m[2] - xa) * u, ya + (m[4] - m[5] * .5 - ya) * u - 40 * math.sin(math.pi * u) * (1 if turn < 90 else -1)
    if abs(w) >= 1: return ''
    return f'<use href="#{gid}" transform="translate({x + away[0]*abs(w):.1f} {y + away[1]*abs(w):.1f}) rotate({turn + 5*math.sin(z*1.3) + 14*w:.2f})"/>'
MARK = [(5, 8.3, 96, 1008, 1290, 40, 1.5), (8.7, 11.3, 96, 1056, 1410, 40, 1.5)]
def swept(t):
    """How far the yellow has come."""
    o = ''
    for i, (l, p) in enumerate(zip(MARK, YELLOW)):
        k, x, _ = line(t, *l); o += f'<path fill="{YEL}" d="{p}"/>' if k >= 1 else '' if k <= 0 else f'<clipPath id="y{i}"><path d="M0 {l[4]-160}H{x+30:.1f}L{x-6:.1f} {l[4]+170}H0Z"/></clipPath><path fill="{YEL}" d="{p}" clip-path="url(#y{i})"/>'
    return o
YELLOW = ('M96,1530 L1006,1500 L1012,1612 L98,1640Z', 'M96,1650 L1060,1620 L1052,1738 L104,1764Z'); YELLOW = tuple(' '.join(s if ',' not in s else s.split(',')[0] + ',' + (str(int(s.split(',')[1].rstrip('Z')) - 290) + ('Z' if s.endswith('Z') else '')) for s in p.split()) for p in YELLOW)
say = lambda x, y, size, c, s: tc.text(x, y, size, 'Permanent Marker', 400, c, s, f'transform="rotate(-2 {x} {y})"')
WORDS = (say(104, 176, 152, RED, 'JESUS KILLS!'), say(112, 1332, 104, NAVY, 'REPENT BEFORE'), say(112, 1456, 104, NAVY, "IT'S TOO LATE!"))
def under(t):
    """After the still, in Photos, the red marker comes back and draws a line below the title."""
    if t <= T0 + .25: return '', ''
    u = soft(min(1, max(0, (t - T0 - .55) / .6))); x = 130 + 950 * u; y = lambda a: 224 - .035 * (a - 130) + 5 * math.sin(a * .012); come = soft(min(1, (t - T0 - .25) / .3)); gone = soft(min(1, max(0, (t - T0 - 1.15) / .33)))
    line_ = 'M' + 'L'.join(f'{a:.0f} {y(a):.1f}' for a in [130 + 950 * u * i / 40 for i in range(41)]) if u > 0 else ''; w = 1 - come + gone
    return (f'<path fill="none" stroke="{RED}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" d="{line_}"/>' if line_ else ''), (f'<use href="#Red" transform="translate({x+900*w:.1f} {y(x)-1100*w:.1f}) rotate({35+10*w:.2f})"/>' if w < 1 else '')
def moving(t):
    a, b = under(t); return {'title': wrote(t, TITLE, WORDS[0], 0) + a, 'yellow': swept(t), 'words': wrote(t, ONE, WORDS[1], 1) + wrote(t, TWO, WORDS[2], 2), 'pens': pen(t, 'Navy', (ONE, TWO), 146, (760, 1000), -14) + pen(t, 'High', MARK, 212, (-700, 1000), -6) + pen(t, 'Red', (TITLE,), 35, (-560, -1330) if shown(t) > 0 else (900, -1100), -14) + b}


def still_parts():
    tc.load(tc.address(NAME)); b = tc.letter(); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    swap(WORDS[0], f'<g id="title">{WORDS[0]}</g>'); old = lambda y, s: say(112, y, 104, NAVY, s)
    swap('<g transform="translate(0 -290)"><path fill="#fff04a" d="M96,1530 L1006,1500 L1012,1612 L98,1640Z M96,1650 L1060,1620 L1052,1738 L104,1764Z"/>' + old(1622, 'REPENT BEFORE') + old(1746, "IT'S TOO LATE!") + '</g>', g('yellow') + g('words'))        # the title stands there when the page is opened, or the browser doesn't fetch its font
    return defs(Red=marker(RED, '#96060f', '#ff6a6a'), Navy=marker('#2347b0', '#122a78', '#7c9bea'), High=highlighter()) + b + g('pens')
