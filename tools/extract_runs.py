# extract all chars from both pdfs into a compact per-page json: list of lines, each line list of runs (font, size, text, x0, top, x1)
import pdfplumber, sys, json
path, out = sys.argv[1], sys.argv[2]
pdf = pdfplumber.open(path)
pages = []
for pg in pdf.pages:
    chars = pg.chars
    rows = []
    for c in chars:
        rows.append([c['text'], c['fontname'].split('+')[-1], round(c['size'],1), round(c['x0'],1), round(c['top'],1), round(c['x1'],1), round(c['bottom'],1)])
    pages.append({'w': float(pg.width), 'h': float(pg.height), 'c': rows})
json.dump(pages, open(out,'w'), ensure_ascii=False)
