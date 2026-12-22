"""Keep the Hebrew in Darwin's footnotes (docs/data) tidy, per Darwin (2026-12-20/22):
- "Keep all vowel points, but remove any accent marks or other marks"
- no vowel point without a letter (shown as a dotted circle): a letter never carries the
  same vowel twice, and the words below, garbled by the old HebraicaII conversion, are fixed
- a space between a Hebrew word and the "(" of its transliteration.
Safe to run again; cachebust.py runs it."""
import glob, json, os, re, unicodedata
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data')
MARKS = re.compile('[\u0591-\u05af\u05bd\u05bf\u05c0\u05c3-\u05c6\u034f]')
V = '\u05b0\u05b1\u05b2\u05b3\u05b4\u05b5\u05b6\u05b7\u05b8\u05b9\u05ba\u05bb\u05c7'
# two different vowels on one letter in the old conversion -> the Masoretic spelling
WORDS = {
    'כָּל־אִישׁ־רֲָע': 'כָּל־אִישׁ־רָע', 'בְִּקִיר': 'בְּקִיר', 'שֶׁן־ְבָהֵמוֹת': 'שֶׁן־בְּהֵמוֹת',
    'אַאֲִרִיךְ': 'אַאֲרִיךְ', 'עֲִנָבִים': 'עֲנָבִים', 'קִרְיָתָמְָה': 'קִרְיָתָמָה',
    'שְִׁגָגָה': 'שְׁגָגָה', 'וּמַשְִׁגֶה': 'וּמַשְׁגֶה',
}
WORDS = {unicodedata.normalize('NFC', k): unicodedata.normalize('NFC', v) for k, v in WORDS.items()}
SPAN = re.compile(r'(<span class="he"[^>]*>)([^<]*)(</span>)')
def dedupe(t):
    t = unicodedata.normalize('NFD', t)
    def one(m):
        seen, out = set(), m.group(1)
        for ch in m.group(2):
            if ch in V:
                if ch in seen: continue
                seen.add(ch)
            out += ch
        return out
    return unicodedata.normalize('NFC', re.sub(r'([\u05d0-\u05ea])([\u05b0-\u05c7]+)', one, t))
def heb(t):
    t = unicodedata.normalize('NFC', MARKS.sub('', t))
    for k, v in WORDS.items(): t = t.replace(k, v)
    return dedupe(t)
def tidy(h):
    h = SPAN.sub(lambda m: m.group(1) + heb(m.group(2)) + m.group(3), h)
    return re.sub(r'(<span class="he"[^>]*>[^<]*[\u05d0-\u05ea\u05b0-\u05c7]</span>)\(', r'\1 (', h)
def apply_all():
    n = 0
    for f in sorted(glob.glob(os.path.join(D, '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        if not isinstance(d, dict) or d.get('src') != 'darwin': continue
        ch = False
        for c in d['chapters']:
            for note in c['notes']:
                new = tidy(note[1])
                if new != note[1]: note[1] = new; ch = True; n += 1
        if ch: open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False))
    return n
if __name__ == '__main__':
    print('notes tidied:', apply_all())
