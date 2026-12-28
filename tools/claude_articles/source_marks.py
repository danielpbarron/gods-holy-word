"""Says after a quote that its bold, italics or underlining is the source's own.

Daniel, 2026-12-28: "if a quote has bold italics or underline, let the reader know it's from the source, like in the
parenthesis after the quote. to distinguish from when we add these things to a quote to make a point". The words are the
ones Darwin uses in his articles: "bold in original", "italics in original", "bold and italics in original".

common.write runs it on every article. It marks what is quoted from a source on the web: block quotes (class "tp") and
quotes in a sentence whose words are the link. If the emphasis is ours, write "bold added" (or italics, underlining) in
the parentheses after the quote, as Darwin does, and it leaves that quote alone.

    python3 tools/claude_articles/source_marks.py        marks the pages already in docs/claude/ (run again: no change)
"""
import glob, os, re, sys

NAMES = (('b', 'bold'), ('i', 'italics'), ('u', 'underlining'))
SAID = re.compile(r'\b(in original|added)\b')


def label(html):
    """'bold and italics in original', or '' when the quote is plain."""
    has = [name for tag, name in NAMES if re.search(rf'<{tag}>', html)]
    return (', '.join(has[:-1]) + ' and ' if has[1:] else '') + has[-1] + ' in original' if has else ''


def block(m):
    """<p>quote (credit)</p>: the label goes at the end of the credit."""
    html = m.group(2)
    k = max(html.rfind(' (<a '), html.rfind(' (<i>'))
    if k < 0 or not html.endswith(')</p>'): k = html.rfind(' (')
    quote, credit = html[:k], html[k:]
    said = label(quote)
    if k < 0 or not said or SAID.search(re.sub(r'<[^>]+>', '', credit)): return m.group(0)
    assert credit.endswith(')</p>'), 'no credit at the end: ' + html[-200:]
    return m.group(1) + quote + credit[:-5] + ', ' + said + ')</p>' + m.group(3)


def inline(m):
    """"<a>quote</a>" or "<a>quote</a>" (credit), in a sentence."""
    said = label(m.group('quote'))
    if not said or SAID.search(re.sub(r'<[^>]+>', '', m.group('credit') or '')): return m.group(0)
    if m.group('credit'): return m.group(0)[:-1] + ', ' + said + ')'
    ends = re.sub(r'<[^>]+>', '', m.group('quote'))[-1:]   # a quote that ends its sentence: the period goes after the label
    stop = m.group('stop') or ('.' if ends in '.!?' and re.match(r' +(<[^>]+>)*[A-Z"]', m.string[m.end():]) else '')
    quote = re.sub(r'\.((?:</[a-z]+>)*)$', r'\1', m.group('quote')) if stop == '.' else m.group('quote')
    return f'"{m.group("open")}{quote}</a>" ({said}){stop}'


def mark(html):
    html = re.sub(r'(<blockquote class="tp">)(.*?)(</blockquote>)', block, html, flags=re.S)
    return re.sub(r'"(?P<open><a href="https?://[^"]*"[^>]*>)(?P<quote>(?:(?!</?a\b).)*?)</a>(?P<stop>[.,]?)"'
                  r'(?P<credit> \((?!<a class="ref")(?:[^()]|\([^()]*\))*\))?', inline, html, flags=re.S)


if __name__ == '__main__':
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'claude')
    n = 0
    for p in sorted(glob.glob(root + '/**/index.html', recursive=True)):
        old = open(p, encoding='utf-8').read(); new = mark(old)
        if new != old:
            open(p, 'w', encoding='utf-8').write(new); n += 1
            print(os.path.relpath(p, root), new.count(' in original') - old.count(' in original'))
    print('pages changed:', n)
