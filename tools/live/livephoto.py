"""Joins a still and an HEVC clip into a Live Photo: both carry one id (Apple's MakerNote in the still, a QuickTime key in the
movie), and the movie gets the two timed tracks an iPhone writes, one naming the moment of the still and one with a record for every
frame, which the lock screen (iOS 17 and later) looks for before it will move. Apple documents the first two only. The layout of the
tracks, the setup record and the frame record follow two open programs, both under the MIT license:
  Glitter Live, https://github.com/BuddhaNag12/glitter-live          LivePaper by Yuyang Zeng, https://github.com/Yuyang16Z/LivePaper
Needs: pip install pillow pillow-heif"""
import datetime, io, struct, time, zipfile
be = lambda fmt, *v: struct.pack('>' + fmt, *v)
def atom(kind, *parts): b = b''.join(parts); return be('I', 8 + len(b)) + kind.encode('latin1') + b
SETUP = bytes.fromhex(
    '62706c6973743030d301020304050c5f10214c69766550686f746f4d6574616461746153657475704461746156657273696f6e5d53797374656d56657273696f'
    '6e5f10114672616d65776f726b56657273696f6e731001d3060708090a0b5f101350726f647563744275696c6456657273696f6e5b50726f647563744e616d65'
    '5e50726f6475637456657273696f6e583231413532373768596950686f6e65204f535431372e30d40d0e0f10111213145a436f72654d6f74696f6e5d434d4361'
    '7074757265436f72655e483130495350536572766963657359436f72654d6564696158323836382e302e32573434362e352e335432302e325e333034352e3639'
    '2e322e31312e340008000f0033004100550057005e00740080008f009800a200a700b000bb00c900d800e200eb00f300f8000000000000020100000000000000'
    '1500000000000000000000000000000107')
RECORD = bytes.fromhex(
    '03000000bdc36d3ce3b5eb6d800000007b80ad425a2d64410a08cb3e7feea6bd79e9f63f000080400400ff000000000000000000000000000000000000000000'
    '07000000525e873ee66e52bf1b2a6ac4d37862bf761ed23dde3f8ec313f52f39b2f04439ff309dbf1a17f1ed1b070000206796ed1b0700000000000000000000'
    '0000000000000000')
assert len(SETUP) == 337 and len(RECORD) == 136
QT = 'com.apple.quicktime.'


def atoms(b, a=0, z=None):
    z = len(b) if z is None else z
    while a + 8 <= z:
        n, k = struct.unpack('>I4s', b[a:a + 8]); h = 8
        if n == 1: n = struct.unpack('>Q', b[a + 8:a + 16])[0]; h = 16
        if n == 0: n = z - a
        yield k.decode('latin1'), a + h, a + n; a += n
def find(b, path, a=0, z=None):
    for k in path.split('/'):
        a, z = next((x, y) for n, x, y in atoms(b, a, z) if n == k)
    return a, z


def clip(path):
    """The samples of a one-track movie made by ffmpeg, which of them are key frames, and its decoder record (hvcC)."""
    b = open(path, 'rb').read(); a, z = find(b, 'moov/trak/mdia/minf/stbl'); t = {k: (x, y) for k, x, y in atoms(b, a, z)}
    u = lambda k, o, n=1: struct.unpack(f'>{n}I', b[t[k][0] + o:t[k][0] + o + 4 * n])
    size, n = u('stsz', 4, 2); sizes = [size] * n if size else list(u('stsz', 12, n))
    chunks = list(u('stco', 8, u('stco', 4)[0])); m = u('stsc', 4)[0]; runs = [u('stsc', 8 + 12 * i, 3) for i in range(m)] + [(len(chunks) + 1, 0, 0)]
    out = []
    for (c0, per, _), (c1, _, _) in zip(runs, runs[1:]):
        for c in range(c0, c1):
            o = chunks[c - 1]
            for _ in range(per): out.append(b[o:o + sizes[len(out)]]); o += len(out[-1])
    assert len(out) == n
    keys = list(u('stss', 8, u('stss', 4)[0])) if 'stss' in t else list(range(1, n + 1))
    e = t['stsd'][0] + 8; assert b[e + 4:e + 8] == b'hvc1', b[e + 4:e + 8]
    x, y = next((x, y) for k, x, y in atoms(b, e + 86, e + struct.unpack('>I', b[e:e + 4])[0]) if k == 'hvcC')
    return out, keys, b[x:y], struct.unpack('>HH', b[e + 32:e + 36])


MATRIX = be('9I', 0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000)
def track(n, now, dur, edits, kind, head, name, entry, stts, sizes, chunks, per, scale, extra=b'', w=0, h=0, keys=None, mdur=None, tref=b''):
    """One trak. edits: (length, start) pairs, start -1 for a wait; per: samples in each chunk; chunks: where each begins."""
    runs = [(i + 1, c, 1) for i, c in enumerate(per) if i == 0 or per[i - 1] != c]
    same = len(set(sizes)) == 1
    stbl = atom('stbl', atom('stsd', be('2I', 0, 1), entry), atom('stts', be('2I', 0, len(stts)), *(be('2I', *x) for x in stts)),
                atom('stss', be('2I', 0, len(keys)), be(f'{len(keys)}I', *keys)) if keys else b'',
                atom('stsc', be('2I', 0, len(runs)), *(be('3I', *x) for x in runs)),
                atom('stsz', be('3I', 0, sizes[0] if same else 0, len(sizes)), b'' if same else be(f'{len(sizes)}I', *sizes)),
                atom('stco', be('2I', 0, len(chunks)), be(f'{len(chunks)}I', *chunks)))
    pas = lambda s: bytes([len(s)]) + s.encode()
    minf = atom('minf', head, atom('hdlr', be('I', 0), b'dhlr', b'url ', b'appl', be('2I', 0, 0), pas('Core Media Data Handler')),
                atom('dinf', atom('dref', be('2I', 0, 1), atom('url ', be('I', 1)))), stbl)
    mdia = atom('mdia', atom('mdhd', be('5I2H', 0, now, now, scale, mdur or dur, 0x55C4, 0)),
                atom('hdlr', be('I', 0), b'mhlr', kind, b'appl', be('2I', 0, 0), pas(name)), minf)
    return atom('trak', atom('tkhd', be('I', 0xF), be('5I', now, now, n, 0, dur), be('2I4H', 0, 0, 0, 0, 0, 0), MATRIX, be('2I', w << 16, h << 16)),
                atom('edts', atom('elst', be('2I', 0, len(edits)), *(be('Ii2H', d, s, 1, 0) for d, s in edits))), tref, extra, mdia)


def mebx(*keys):
    """The description of a timed metadata track; keys: (name, data type, more)."""
    return atom('mebx', bytes(6), be('H', 1), atom('keys', *(be('2I', 8 + len(body), i + 1) + body for i, body in enumerate(
        atom('keyd', b'mdta', (QT + k).encode()) + atom('dtyp', *t) + more for k, t, more in keys))))


def movie(src, dst, uid, still, fps=60, when=None):
    """Writes dst from the ffmpeg movie src. still: the frame at which the still stands."""
    when = when or datetime.datetime.now().astimezone(); now = int(when.timestamp()) + 2082844800; S = 600; step = S // fps
    video, keys, hvcc, (w, h) = clip(src); n = len(video); dur = n * step
    info = be('2I', 8 + len(RECORD), 1) + RECORD
    at = be('2I', 9, 1) + b'\xff' + be('2I', 80, 2) + be('9d', 1, 0, 0, 0, 1, 0, 0, 0, 1)
    body, base = b'', 20 + 8 + 8       # ftyp, wide, the head of mdat
    vc, ic, sc, per = [], [], [], []; half = fps // 2
    for i in range(0, n, half):        # half a second of each, turn about
        vc.append(base + len(body)); body += b''.join(video[i:i + half]); per.append(len(video[i:i + half]))
        ic.append(base + len(body)); body += info * per[-1]
        if i <= still < i + half: sc.append(base + len(body)); body += at
    gmhd = atom('gmhd', atom('gmin', be('I', 0), be('H', 0x40), be('3H', *[0x8000] * 3), be('2H', 0, 0))); tref = atom('tref', atom('cdsc', be('I', 1)))
    entry = atom('hvc1', bytes(6), be('H', 1), be('2H', 0, 0), b'appl', be('2I', 0, 512), be('2H', w, h), be('2I', 72 << 16, 72 << 16), be('I', 0), be('H', 1), bytes([4]) + b'HEVC' + bytes(27), be('Hh', 24, -1),
                 atom('hvcC', hvcc), atom('colr', b'nclc', be('3H', 1, 1, 1)), atom('pasp', be('2I', 1, 1)))
    t1 = track(1, now, dur, [(dur, 0)], b'vide', atom('vmhd', be('I', 1), be('4H', 0x40, 0x8000, 0x8000, 0x8000)), 'Core Media Video', entry, [(n, step)], [len(x) for x in video], vc, per, S, w=w, h=h, keys=keys)
    t2 = track(2, now, dur, [(dur, 0)], b'meta', gmhd, 'Core Media Metadata', mebx(('live-photo-info', (be('I', 1), (QT + QT + 'live-photo-info').encode()), atom('setu', atom('cfgv', SETUP), atom('dims', be('2I', 1920, 1440))) + atom('ctps', atom('dtyp', be('2I', 0, 0))))),
               [(n, step)], [len(info)] * n, ic, per, S, tref=tref)
    t3 = track(3, now, still * step + 1, [(still * step, -1), (1, 0)], b'meta', gmhd, 'Core Media Metadata', mebx(('still-image-time', (be('2I', 0, 0x41),), b''), ('live-photo-still-image-transform', (be('2I', 0, 0x53),), b'')),
               [(1, 1)], [len(at)], sc, [1], S, mdur=1, tref=tref)
    notes = [('content.identifier', 1, uid.encode()), ('creationdate', 1, when.strftime('%Y-%m-%dT%H:%M:%S%z').encode()), ('live-photo.auto', 75, b'\1'), ('live-photo.vitality-score', 23, be('f', 1)), ('live-photo.vitality-scoring-version', 74, be('q', 4))]
    meta = atom('meta', atom('hdlr', be('2I', 0, 0), b'mdta', bytes(14)), atom('keys', be('2I', 0, len(notes)), *(atom('mdta', (QT + k).encode()) for k, _, _ in notes)),
                atom('ilst', *(be('2I', 8 + 16 + len(v), i + 1) + atom('data', be('2I', t, 0), v) for i, (_, t, v) in enumerate(notes))))
    mvhd = atom('mvhd', be('5I', 0, now, now, S, dur), be('IH', 0x10000, 0x100), bytes(10), MATRIX, bytes(24), be('I', 4))
    top = atom('ftyp', b'qt  ', be('I', 0), b'qt  ') + atom('wide') + be('I', 8 + len(body)) + b'mdat'; assert len(top) == base
    open(dst, 'wb').write(top + body + atom('moov', mvhd, t1, t2, t3, meta))


def maker_note(uid):
    """Apple's note with one entry, the id (tag 17)."""
    v = uid.encode() + b'\0'; return b'Apple iOS\0' + b'\0\1MM' + be('H', 1) + be('HHII', 0x11, 2, len(v), 14 + 2 + 12 + 4) + be('I', 0) + v
def still(im, dst, uid, when=None, quality=92):
    import pillow_heif; from PIL import Image
    when = when or datetime.datetime.now().astimezone(); z = when.strftime('%z'); z = z[:3] + ':' + z[3:]; d = when.strftime('%Y:%m:%d %H:%M:%S')
    ex = Image.Exif(); ex[0x0112] = 1; ex[0x0132] = d; i = ex.get_ifd(0x8769); i.update({0x9003: d, 0x9004: d, 0x9010: z, 0x9011: z, 0x9012: z, 0x927C: maker_note(uid), 0xA002: im.width, 0xA003: im.height})
    raw = ex.tobytes(); note = b'\x92\x7c\0\1'; assert raw.count(note) == 1; raw = raw.replace(note, b'\x92\x7c\0\7')      # Pillow marks the note as plain bytes; Apple skips it, id and all, unless it is marked "undefined" (7)
    hf = pillow_heif.from_pillow(im.convert('RGB')); hf.save(dst, quality=quality, exif=raw, chroma=420)


def package(name, heic, mov, dst, when=None):
    """NAME.pvt, the way an iPhone hands on a Live Photo, in one zip file; nothing is packed tighter, since neither part would shrink."""
    when = when or datetime.datetime.now().astimezone(); d = when.timetuple()[:6]
    plist = b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict>\n\t<key>PFVideoComplementMetadataVersionKey</key>\n\t<string>1</string>\n</dict>\n</plist>\n'
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_STORED) as z:
        for f, b in ((f'{name}.pvt/', b''), (f'{name}.pvt/{name}.HEIC', open(heic, 'rb').read()), (f'{name}.pvt/{name}.MOV', open(mov, 'rb').read()), (f'{name}.pvt/metadata.plist', plist)):
            i = zipfile.ZipInfo(f, d); i.create_system = 3; i.external_attr = (0o40755 << 16 | 16) if f.endswith('/') else 0o100644 << 16; z.writestr(i, b)
