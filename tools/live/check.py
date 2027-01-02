"""Reads a finished Live Photo back, from the zip itself:   python3 check.py NAME.pvt.zip ADDRESS
Takes the two files out of the zip, compares their ids, walks the movie's tracks down to every sample, compares the still with the
movie's own frame at that moment, and scans the code in the still and along the movie. Stops at the first thing that is wrong.
Needs: pip install pillow pillow-heif numpy zxing-cpp opencv-python-headless; ffmpeg."""
import io, os, struct, subprocess, sys, tempfile, zipfile
import cv2, numpy as np, pillow_heif, zxingcpp; from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livephoto import atoms, find
pillow_heif.register_heif_opener()
zf, url = sys.argv[1:3]; z = zipfile.ZipFile(zf); assert z.testzip() is None
names = z.namelist(); print(*names, sep='\n'); heic = z.read(next(n for n in names if n.endswith('.HEIC'))); b = z.read(next(n for n in names if n.endswith('.MOV')))

im = Image.open(io.BytesIO(heic)); ex = im.getexif().get_ifd(0x8769); mn = ex[0x927C]; assert mn[:14] == b'Apple iOS\0\0\1MM'
t = heic.index(b'Exif\0\0MM\0*') + 6; i0 = t + struct.unpack('>I', heic[t + 4:t + 8])[0]; rows = lambda a: {r[0]: r[1:] for r in (struct.unpack('>HHII', heic[a + 2 + 12 * i:a + 14 + 12 * i]) for i in range(struct.unpack('>H', heic[a:a + 2])[0]))}
assert rows(t + rows(i0)[0x8769][2])[0x927C][0] == 7, 'Apple passes over the note that holds the id: its type must be 7'
tag, kind, n, off = struct.unpack('>HHII', mn[16:28]); assert (tag, kind) == (0x11, 2); uid = mn[off:off + n].rstrip(b'\0').decode(); print('still', im.size, im.format, ex[0x9003], uid)

u = lambda a, n=1, f='I': struct.unpack(f'>{n}{f}', b[a:a + struct.calcsize(f'>{n}{f}')])
a, e = find(b, 'moov/meta/keys'); keys = []; p = a + 8
for _ in range(u(a + 4)[0]): n = u(p)[0]; keys.append(b[p + 8:p + n].decode()); p += n
vals = {}
for k, x, y in atoms(b, *find(b, 'moov/meta/ilst')): d, q = find(b, 'data', x, y); vals[keys[struct.unpack('>I', k.encode('latin1'))[0] - 1]] = (u(d)[0], b[d + 8:q])
for k, v in vals.items(): print('  ', k, v)
assert vals['com.apple.quicktime.content.identifier'] == (1, uid.encode()), 'the ids differ'

scale, length = u(find(b, 'moov/mvhd')[0] + 12, 2); tracks = {}; used = []
for k, x, y in atoms(b, *find(b, 'moov')):
    if k != 'trak': continue
    t = {}; h = find(b, 'mdia/hdlr', x, y)[0]; t['kind'] = b[h + 8:h + 12].decode(); tid, _, dur = u(find(b, 'tkhd', x, y)[0] + 12, 3)
    s, ms = u(find(b, 'mdia/mdhd', x, y)[0] + 12, 2); a = find(b, 'edts/elst', x, y)[0]; t['edits'] = [struct.unpack('>Ii', b[a + 8 + 12 * i:a + 16 + 12 * i]) for i in range(u(a + 4)[0])]
    S = dict((q, v) for q, v, _ in atoms(b, *find(b, 'mdia/minf/stbl', x, y))); t['entry'] = b[S['stsd'] + 12:S['stsd'] + 16].decode()
    t['times'] = [u(S['stts'] + 8 + 8 * i, 2) for i in range(u(S['stts'] + 4)[0])]; z0, n = u(S['stsz'] + 4, 2); sizes = [z0] * n if z0 else u(S['stsz'] + 12, n)
    chunks = u(S['stco'] + 8, u(S['stco'] + 4)[0]); m = u(S['stsc'] + 4)[0]; runs = [u(S['stsc'] + 8 + 12 * i, 3) for i in range(m)] + [(len(chunks) + 1, 0, 0)]; at = []
    for (c0, per, _), (c1, _, _) in zip(runs, runs[1:]):
        for c in range(c0, c1):
            o = chunks[c - 1]
            for _ in range(per): at.append((o, sizes[len(at)])); o += sizes[len(at) - 1]
    assert len(at) == n == sum(c for c, _ in t['times']) and ms == sum(c * d for c, d in t['times']); used += at; t['at'] = at
    if 'tref' in [q for q, _, _ in atoms(b, x, y)]: t['describes'] = u(find(b, 'tref/cdsc', x, y)[0])[0]
    if t['entry'] == 'mebx':
        q = S['stsd'] + 8; t['keys'] = []
        for _, v, w in atoms(b, *find(b, 'keys', q + 16, q + u(q)[0])): d, f = find(b, 'keyd', v, w); t['keys'].append(b[d + 4:f].decode())
    if 'stss' in S: t['key frames'] = u(S['stss'] + 8, u(S['stss'] + 4)[0])
    tracks[tid] = t; print(f'track {tid}', {q: v for q, v in t.items() if q != 'at'}, f'{n} samples, {dur/scale:.3f} s')
m0, m1 = find(b, 'mdat'); used.sort(); assert used[0][0] == m0 and sum(s for _, s in used) == m1 - m0 and all(o + s == q for (o, s), (q, _) in zip(used, used[1:])), 'the samples do not fill the movie exactly'
v, info, mark = tracks[1], next(t for t in tracks.values() if t.get('keys') == ['com.apple.quicktime.live-photo-info']), next(t for t in tracks.values() if 'com.apple.quicktime.still-image-time' in t.get('keys', []))
assert len(info['at']) == len(v['at']) and info['describes'] == mark['describes'] == 1
for o, s in v['at']:            # every picture is a run of whole HEVC units
    p = o
    while p < o + s: p += 4 + u(p)[0]
    assert p == o + s
o, s = mark['at'][0]; assert b[o:o + s] == struct.pack('>2I', 9, 1) + b'\xff' + struct.pack('>2I', 80, 2) + struct.pack('>9d', 1, 0, 0, 0, 1, 0, 0, 0, 1)
still = mark['edits'][0][0] / scale; print(f'movie {length/scale} s, still at {still} s, {len(b)*8/1e6/(length/scale):.1f} Mbit a second, largest picture {max(s for _, s in v["at"])//1024} KB')

with tempfile.TemporaryDirectory() as d:
    open(d + '/m.mov', 'wb').write(b); r = subprocess.run(['ffmpeg', '-v', 'warning', '-i', d + '/m.mov', '-map', '0:v', '-vf', 'scale=in_color_matrix=bt709:in_range=tv,format=rgb24', '-f', 'rawvideo', '-'], capture_output=True); w, h = struct.unpack('>HH', b[find(b, 'moov/trak/mdia/minf/stbl/stsd')[0] + 40:][:4])
    print('ffmpeg says:', r.stderr.decode().strip() or 'nothing wrong'); fr = np.frombuffer(r.stdout, 'uint8').reshape(-1, h, w, 3); assert len(fr) == len(v['at'])
V = np.arange(256) / 255; L = V ** 1.961; back = np.round(255 * np.where(L <= .0031308, L * 12.92, 1.055 * L ** (1 / 2.4) - .055)).astype('uint8')      # as Apple shows a BT.709 movie
i = round(still * len(fr) / (length / scale)); s = np.asarray(im.convert('RGB').resize((w, h), Image.LANCZOS)).astype(int); diff = [np.abs(back[fr[k]].astype(int) - s).mean() for k in (i - 2, i - 1, i, i + 1, i + 2)]
print('still against frames', i - 2, 'to', i + 2, [round(x, 2) for x in diff]); assert min(diff) == diff[2]
def lost(a, b):
    """How much of the picture, in percent, can't be made out of the frame before by following what moves. The slow motion of a lock screen is made in that way. Daniel's iPhone
    refused two Babels ("Motion Not Available", January 1, 2027) in which a stream of small bricks, all alike, ran too fast to be followed from the first frame on: about 5 percent
    was lost in the time before the last 13 frames, and 0 to 2 in those that it plays. In the last 13 the refused ones lose no more than the others. Apple's own maker of frames in
    between, asked on his Mac, tells them apart in the same way. Apple doesn't say what the phone measures, so this is the likely reason, not a known one."""
    g = cv2.remap(b, *(at + flow.calc(a, b, None)).transpose(2, 0, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return (np.abs(g.astype(int) - a) > 25).mean() * 100
small = [cv2.resize(cv2.cvtColor(x, cv2.COLOR_RGB2GRAY), (443, 960), interpolation=cv2.INTER_AREA) for x in fr[:i + 1]]; at = np.stack(np.meshgrid(np.arange(443), np.arange(960)), 2).astype('float32'); flow = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gone = [lost(a, b) for a, b in zip(small, small[1:])]; print(f'lost from one frame to the next: {np.mean(gone[:-13]):.1f} percent before the last 13 frames, {np.mean(gone[-13:]):.1f} in them'); assert np.mean(gone[:-13]) < 3, 'too much that an iPhone can\'t follow'
read = lambda x: [c.text for c in zxingcpp.read_barcodes(x)]
assert read(np.asarray(im.convert('RGB'))) == [url], read(np.asarray(im.convert('RGB')))
miss = [k for k in range(0, len(fr), 6) if read(np.ascontiguousarray(fr[k])) != [url]]; small = [k for k in range(0, len(fr), 15) if read(np.asarray(Image.fromarray(fr[k]).resize((300, 650), Image.LANCZOS))) != [url]]
assert not miss and not small, (miss, small); print(f'the code reads in the still and in all {len(range(0, len(fr), 6))} frames tried, and in {len(range(0, len(fr), 15))} of them at 300 wide:', url)
