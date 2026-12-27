# The preview card of a shared group of notes: a closed Bible with a crooked sticky note on its cover, the group's name written
# on the note by hand (Daniel 2026-12-27). The name is different for every group, so worker/card.js writes it when a chat app
# asks for the picture. This makes what it needs, in docs/img/note-card/; run it only when the look changes:
#   python3 tools/note_card.py
#   base.bin   the picture without a name: 256 colors (3 bytes each); then for each color what it becomes under 0 to 15
#              parts of ink (16 bytes each); then the rows, as a PNG has them (a 0, then a color number for each pixel)
#   font.bin   the letters, two pixels to a byte (0 to 15 parts of ink); font.json says where each one is
# The drawing is tools/note_card.html. If the note moves there, change its middle and angle in worker/card.js too.
import json, os, subprocess, tempfile
import numpy as np
from PIL import Image

T = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(T, '..', 'docs', 'img', 'note-card'))
INK = np.array([32, 42, 78])
NOTE = ['#f4dc62', '#f8e26e', '#fbe87a', '#fcea80', '#fdec86']      # the note's own shades, from its top down

with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['node', os.path.join(T, 'note_card.js'), tmp], check=True)
    art = Image.open(os.path.join(tmp, 'art.png')).convert('RGB')
    gray = np.frombuffer(open(os.path.join(tmp, 'font.gray'), 'rb').read(), np.uint8)
    font = json.load(open(os.path.join(tmp, 'font.json'), encoding='utf-8'))

few = art.quantize(216, method=Image.Quantize.MEDIANCUT, kmeans=3)
colors = np.array(few.getpalette()[:216 * 3]).reshape(-1, 3)
note = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in NOTE])
mixed = np.array([n + (INK - n) * k / 8 for n in note for k in range(1, 9)])      # those shades with more and more ink
colors = np.vstack([colors, mixed]).round().astype(int)
colors = np.vstack([colors, np.zeros((256 - len(colors), 3), int)])
pal = Image.new('P', (1, 1)); pal.putpalette(colors.astype(np.uint8).tobytes())
# (no dithering: it makes the picture three times as big and as slow to pack, and the Worker has little time)
base = np.asarray(art.quantize(palette=pal, dither=Image.Dither.NONE))
under = np.zeros((256, 16), np.uint8)
for k in range(16):
    want = colors + (INK - colors) * k / 15
    under[:, k] = ((want[:, None] - colors[None]) ** 2).sum(2).argmin(1)
under[:, 0] = np.arange(256)
rows = np.hstack([np.zeros((630, 1), np.uint8), base])
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'base.bin'), 'wb').write(colors.astype(np.uint8).tobytes() + under.tobytes() + rows.tobytes())
four = (gray.astype(int) * 15 + 127) // 255
open(os.path.join(OUT, 'font.bin'), 'wb').write((four[0::2] * 16 + four[1::2]).astype(np.uint8).tobytes())
json.dump(font, open(os.path.join(OUT, 'font.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('letters:', len(font['glyphs']), {f: os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)})
