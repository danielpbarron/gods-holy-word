"""Quoted Scripture stands in bold inside our own sentences, as in Darwin's articles.

Daniel, 2026-12-30: "Darwin often likes to use bold on quoted Scripture even when it's not in a quote block. He doesn't
always do it, but he does it more than he doesn't. should we be doing the same?" After a sample in one article: "yeah i
like it, makes it obvious what's God's word. i think even single words should be made bold, like how Darwin does it".

tools/cachebust.py runs apply_all() over docs/claude/ each time (the references of a page are made into links only
after common.write, so the bold is put in afterwards, on the finished page), and

    python3 tools/scripture_bold.py        does the same by itself (run again: no change)

What becomes bold, inside its quotation marks, "<b>words</b>" (ref):
  1. words in quotation marks that are followed by a Scripture reference in parentheses, or by "(quoted at the top)",
     unless the page lists them under "plain" in scripture_bold.json;
  2. words in quotation marks with no reference of their own that the page lists under "bold" in scripture_bold.json
     (a phrase taken up again from a verse quoted nearby; a single word of a verse).
An entry of those lists is the quoted words exactly as they stand between the marks, and it holds for every place on
the page where they stand; {"q": words, "after": " too"} holds only where that text follows the closing mark, and
{"q": words, "before": "the heavens have "} only where that text stands before the opening mark.
What stays plain: everything inside a link (the words of the people we answer are links to where they said them),
block quotes (a verse there is bold already), headings, a word given only to explain the Hebrew or Greek ("is Hebrew
for ..."), which Darwin's articles mostly leave plain, and the notes on verses that come from the translation. Our own
stress inside a verse stays in italics, inside the bold, with "italics added".

Only <b> and </b> are added: no word of any page changes. survey() lists every quotation for review
(/mnt/project-files/website-changes/scripture-bold/ has the review of 2026-12-30). When a sentence of an article is
changed, look at its entries here.
"""
import glob, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, '..', 'docs')
_DATA = None


def data():
    global _DATA
    if _DATA is None:
        p = os.path.join(HERE, 'scripture_bold.json')
        _DATA = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        for k in ('bold', 'plain'): _DATA.setdefault(k, {})
    return _DATA


T0 = 0xF0000                                  # one private character stands for one tag or protected stretch
TOK = '[\U000F0000-\U000FFFFD]'
PROT = re.compile(r'<blockquote\b.*?</blockquote>|<h[1-6]\b.*?</h[1-6]>|<figure\b.*?</figure>|<script\b.*?</script>|'
                  r'<style\b.*?</style>|<svg\b.*?</svg>|<sup\b.*?</sup>|<a\b.*?</a>|<[^>]+>', re.S)
BLOCK = re.compile(r'</?(p|li|td|th|div|ul|ol|table|tr|blockquote|h[1-6]|figure|section|aside|dd|dt)\b')
REF = re.compile(r'<a class="ref" href="([^"]*)"[^>]*>(.*?)</a>', re.S)
TOP = re.compile(r'<a href="#top-quote">')          # "(quoted at the top)" stands where a reference would
SOFT = re.compile(r'</?(i|em|b|u)>|<sup\b', re.S)   # what may stand inside quotation marks without making them a link


def tokens(s):
    """The text with every tag (or protected stretch) as one character, and the list of what each stands for."""
    toks = []
    def one(m):
        toks.append(m.group(0)); return chr(T0 + len(toks) - 1)
    return PROT.sub(one, s), toks


def clean(s):
    return html.unescape(re.sub(TOK, '', s))


def quotations(s):
    """Every pair of straight quotation marks in one stretch of HTML (the article's body, or a note of our own).
    Yields dicts: i, j (places of the two marks in the tokenised text), text, inner, soft, bold, refs, block."""
    t, toks = tokens(s)
    kind = lambda ch: toks[ord(ch) - T0]
    # blocks: from one block tag to the next
    cuts = [0] + [m.start() for m in re.finditer(TOK, t) if BLOCK.match(kind(m.group(0)))] + [len(t)]
    out = []
    for a, b in zip(cuts, cuts[1:]):
        blk = t[a:b]
        marks = [a + m.start() for m in re.finditer('"', blk)]
        block_refs = [REF.match(kind(ch)).groups() for ch in re.findall(TOK, blk) if REF.match(kind(ch))]
        for i, j in zip(marks[0::2], marks[1::2]):
            inner = t[i + 1:j]
            inside = [kind(ch) for ch in re.findall(TOK, inner)]
            soft = all(SOFT.match(x) for x in inside)
            core = [x for x in inside if not x.startswith('<sup')]
            bold = '<b>' in core            # wholly bold already, or a word in it is: either way it is left as it stands
            after = t[j + 1:j + 400]
            refs = []
            m = re.match(r'[^"\U000F0000-\U000FFFFD(]{0,3}\((?:see also |see |compare |cf\. )?(?=' + TOK + ')', after)
            if m and REF.match(kind(after[m.end()])):
                par = after[m.end():].split(')')[0]
                refs = [REF.match(kind(ch)).groups() for ch in re.findall(TOK, par) if REF.match(kind(ch))]
            elif m and TOP.match(kind(after[m.end()])):
                refs = [('#top-quote', 'quoted at the top')]
            out.append(dict(i=i, j=j, text=clean(inner), inner=inner, soft=soft, bold=bold, refs=refs, block_refs=block_refs,
                            before=clean(t[max(a, i - 90):i]), after=clean(after[:60].split('"')[0]), odd=len(marks) % 2))
    return t, toks, out


def untoken(t, toks):
    return re.sub(TOK, lambda m: toks[ord(m.group(0)) - T0], t)


def listed(q, entries):
    for e in entries:
        if isinstance(e, str):
            if e == q['text']: return True
        elif e['q'] == q['text'] and q['after'].startswith(e.get('after', '')) and q['before'].endswith(e.get('before', '')):
            return True
    return False


def mark_stretch(s, slug):
    """Bold for the quotations of one stretch that the rule and the page's lists call for."""
    d = data(); want = d['bold'].get(slug, ()); plain = d['plain'].get(slug, ())
    t, toks, qs = quotations(s)
    for q in reversed(qs):
        if q['bold'] or not q['soft'] or not q['text'].strip(): continue
        if (q['refs'] and not listed(q, plain)) or (not q['refs'] and listed(q, want)):
            toks.append('<b>'); o = chr(T0 + len(toks) - 1); toks.append('</b>'); c = chr(T0 + len(toks) - 1)
            t = t[:q['i'] + 1] + o + t[q['i'] + 1:q['j']] + c + t[q['j']:]
    return untoken(t, toks)


def stretches(page):
    """(start, end) of the article's body and of each note of our own."""
    a = page.find('<div class="body">')
    if a < 0: return []
    ends = [page.find(x, a) for x in ('<aside class="correction"', '<section aria-label="Footnotes"', '<section class="trackbacks"', '</main>')]
    b = min(x for x in ends if x > 0)
    out = [(a, b)]
    n = page.find('<section aria-label="Footnotes"')
    if n > 0:
        out += [(m.start(1), m.end(1)) for m in re.finditer(r'<p data-own="1">(.*?)</p>', page[n:], re.S)]
        out = [out[0]] + [(x + n, y + n) for x, y in out[1:]]
    return out


def mark(page, slug):
    for a, b in reversed(stretches(page)):
        page = page[:a] + mark_stretch(page[a:b], slug) + page[b:]
    return page


def slug_of(path):
    return os.path.relpath(os.path.dirname(path), os.path.join(DOCS, 'claude')).replace(os.sep, '/')


def apply_all(say=False):
    n = 0
    for p in sorted(glob.glob(os.path.join(DOCS, 'claude', '**', 'index.html'), recursive=True)):
        old = open(p, encoding='utf-8').read(); new = mark(old, slug_of(p))
        if new != old:
            assert new.replace('<b>', '').replace('</b>', '') == old.replace('<b>', '').replace('</b>', ''), p
            open(p, 'w', encoding='utf-8').write(new); n += 1
            if say: print('  bold added:', slug_of(p), new.count('"<b>') - old.count('"<b>'))
    return n


if __name__ == '__main__':
    print(apply_all(say=True), 'pages changed')
