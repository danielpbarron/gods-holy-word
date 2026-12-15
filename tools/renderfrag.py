import pypdfium2 as pdfium, json, sys
from PIL import Image, ImageOps
path, fj, tag = sys.argv[1], sys.argv[2], sys.argv[3]
S = 4
pdf = pdfium.PdfDocument(path); fr = json.load(open(fj))
for pi, frags in fr.items():
    pg = pdf[int(pi)]
    img = pg.render(scale=S, grayscale=True).to_pil().convert('L')
    for i, (x0, t, x1, b) in enumerate(frags):
        box = (int((x0 - 1.5) * S), int((t - 1) * S), int((x1 + 1.5) * S) + 1, int((b + 1.5) * S) + 1)
        c = img.crop(box)
        a = ImageOps.invert(c)
        rgba = Image.new('LA', c.size, 0); rgba.putalpha(a)
        rgba.save(f'frag/{tag}_{pi}_{i}.png')
print('ok')
