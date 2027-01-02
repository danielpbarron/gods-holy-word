"""The QR code picture of holygods.org/tract/chat/ in motion. The conversation runs up behind the title and the code: the tract's own statements in blue, in its order, and the places in Scripture that answer
them in gray. It stops where the picture has it, with "Jesus (God) is to be feared" (Luke 12:5) below the code. The title, the code, the address and the words never move."""
import math, re
import tract_codes as tc
from common import D, FPS, T0, TOP, defs, left, shown
NAME, FILE = 'chat', 'IMG_1205'           # Luke 12:5
BLUE, GRAY, FAR = '#0a6cff', '#e9e9eb', 2450        # FAR: how much of it runs past
PAST = [(1, 'JESUS|IS ANGRY', 500), (0, 'Psalm 7:11', 420), (1, 'HELL|IS ETERNAL', 540), (0, 'Revelation 14:10-11', 690), (1, 'MOST PEOPLE|GO TO HELL', 590), (0, 'Matthew 7:13-14', 590), (1, 'ALL WILL BE|JUDGED BY WORKS', 740), (0, 'Romans 2:6-8', 500), (1, 'LOVE THE TRUTH|TO BE SAVED', 690), (0, '2 Thessalonians 2:10', 720),
        (1, 'THE LORD|IS A MAN', 500), (0, 'Exodus 15:3', 460), (1, 'THERE IS|ONLY ONE GOD', 640), (0, 'Isaiah 43:10-11', 560), (1, 'JESUS|IS GOD', 440), (0, 'John 1:1', 380), (1, 'JESUS DIED|FOR ALL MEN', 590), (0, '1 Timothy 2:6', 520)]      # they have all gone out above at the still
BEHIND = ['Revelation 2:23', '1 Samuel 2:6', 'Deuteronomy 32:39', 'Proverbs 1:28', 'Isaiah 55:6-7']       # what answers "Jesus kills!" and "Repent": at the still these are behind the code
LAST = [(1, 1446, 190, 64, ['JESUS (GOD) IS', 'TO BE FEARED'], 690), (1, 1660, 190, 64, ['JESUS HATES', 'PEOPLE'], 590), (1, 1874, 190, 64, ['JESUS LOVES', 'PEOPLE'], 590)]


def bubble(right, y, h, size, lines, wide, tail=True):
    """A bubble as tract_codes.chat() draws it, and its words."""
    x = 1152 - wide if right else 48; col = BLUE if right else GRAY; e = y + h
    tip = '' if not tail else f'<path fill="{col}" d="M1122,{e-60} C1122,{e-20} 1138,{e} 1166,{e+4} C1132,{e+12} 1100,{e+2} 1082,{e-16}Z"/>' if right else f'<path fill="{col}" d="M78,{e-60} C78,{e-20} 62,{e} 34,{e+4} C68,{e+12} 100,{e+2} 118,{e-16}Z"/>'
    return f'<rect x="{x}" y="{y}" width="{wide}" height="{h}" rx="{min(h/2, 62)}" fill="{col}"/>' + tip, ''.join(tc.text(x + wide/2, y + h/2 + size*.36 + (i - (len(lines)-1)/2) * size*1.2, size, 'Inter', 800 if right else 600, '#fff' if right else '#111', s, 'text-anchor="middle" letter-spacing="-1"') for i, s in enumerate(lines))
def stream():
    """Every bubble that runs, with its place at the still."""
    o = [(y, ''.join(bubble(r, 0, h, z, w, wide))) for r, y, h, z, w, wide in LAST]; y = 196
    for s in BEHIND: o.append((y, ''.join(bubble(0, 0, 126, 64, [s], round(150 + 36 * len(s)), False)))); y += 150
    y = TOP - 30
    for right, s, wide in reversed(PAST): h = 190 if right else 116; y -= h + 24; o.append((y, ''.join(bubble(right, 0, h, 64 if right else 60, s.split('|'), wide))))
    return o
STREAM = stream()
def moving(t):
    z = shown(t); s = FAR * left(t, 0, 12.95, 1.25) + 5 * max(0, -z) - (16 * math.sin(math.pi * (t - T0) / (D - T0)) ** 2 if t > T0 else 0); return {'stream': ''.join(f'<use href="#m{i}" y="{y+s:.2f}"/>' for i, (y, _) in enumerate(STREAM) if -900 < y + s < 1960)}


def still_parts():
    tc.load(tc.address(NAME)); b = tc.chat(); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    for x in LAST: swap(''.join(bubble(*x)))
    edge = ''.join(bubble(*x)[0] for x in ((1, 0, 140, 104, [], 820), (1, 1096, 112, 52, [], 830), (1, 1232, 190, 64, [], 690))); assert all(s in b for s in re.findall(r'<(?:rect|path)[^>]*/>', edge))      # the bubbles that stay, drawn once more in white below, as an edge round them
    gray = re.search(r'<rect x="48" y="168" width="1010" height="900" rx="70" fill="#e9e9eb"/><path [^>]*/>', b)[0]; edge = re.sub(r'fill="[^"]*"', 'fill="#fff"', edge + gray); ground = f'<rect {tc.ALL} fill="#fff"/>'
    swap(ground, ground + g('stream') + f'<g stroke="#fff" stroke-width="22" stroke-linejoin="round">{edge}</g>'); return defs(**{f'm{i}': s for i, (_, s) in enumerate(STREAM)}) + b
