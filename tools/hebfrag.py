# find Unicode-font Hebrew fragments via pdfium; output per page list of [x0,top,x1,bottom]
import pypdfium2 as pdfium, pypdfium2.raw as raw, ctypes, json, sys, re
path, out = sys.argv[1], sys.argv[2]
pdf = pdfium.PdfDocument(path)
res = {}
HEB = re.compile(r'[֐-׿יִ-ﭏ]')
for pi in range(len(pdf)):
    pg = pdf[pi]; H = pg.get_height(); tp = pg.get_textpage()
    boxes = []
    for i in range(tp.count_chars()):
        u = raw.FPDFText_GetUnicode(tp.raw, i)
        if not HEB.match(chr(u)): continue
        buf = ctypes.create_string_buffer(128); fl = ctypes.c_int()
        raw.FPDFText_GetFontInfo(tp.raw, i, buf, 128, ctypes.byref(fl))
        fn = buf.value.decode(errors='ignore')
        if 'Hebraica' in fn: continue
        l, b, r, t = tp.get_charbox(i)
        fs = raw.FPDFText_GetFontSize(tp.raw, i)
        boxes.append([l, H - t, r, H - b, fs])
    # cluster into fragments: same line (overlapping vertical), horizontal gap < 6
    boxes.sort(key=lambda b: (round(b[3] / 4), b[0]))
    frags = []
    for b in boxes:
        for f in frags:
            if abs(f[3] - b[3]) < 6 and b[0] < f[2] + 8 and b[2] > f[0] - 8:
                f[0] = min(f[0], b[0]); f[1] = min(f[1], b[1]); f[2] = max(f[2], b[2]); f[3] = max(f[3], b[3]); break
        else:
            frags.append(b[:4])
    # merge again
    changed = True
    while changed:
        changed = False
        for i in range(len(frags)):
            for j in range(i + 1, len(frags)):
                a, c = frags[i], frags[j]
                if abs(a[3] - c[3]) < 6 and c[0] < a[2] + 8 and c[2] > a[0] - 8:
                    a[:] = [min(a[0], c[0]), min(a[1], c[1]), max(a[2], c[2]), max(a[3], c[3])]
                    frags.pop(j); changed = True; break
            if changed: break
    if frags: res[pi] = frags
json.dump(res, open(out, 'w'))
print(sum(len(v) for v in res.values()), 'fragments on', len(res), 'pages')
