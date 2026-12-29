# Marks the quotes in Claude's articles that have a saved clip (data-clip="audio/<name>.mp3" on the quote's link) and adds
# docs/play.js to those pages, which turns them into play buttons (Daniel 2026-12-24). Two kinds of links are marked:
#   - links to the clip itself (href="audio/..."), as in the GodLogic and Charlie Kirk articles;
#   - links to the place in the show it was said, listed in claude_articles/play_clips.json: for each article, the link's
#     address, the quote as the page has it, and the clip. The link stays as it is.
# A quote that isn't in the list, or was changed since, keeps its plain link and is printed.
# A clip with the talk around a quote (Daniel 2026-12-28: "the context to understand what the speaker means") also has "len", its
# seconds, and "at", where the quote is in it (from and to, in seconds). Other quotes of the page heard in the same clip have no
# button of their own ("the other quotes shouldn't get a play button because their clip is covered by another"): "in" names that
# clip in place of "clip". They become data-len, data-at and data-in on the links; docs/play.js uses them.
# docs/play.js still gives such a quote a button for that same clip when the clip's own button is not right above it (Daniel 2026-12-29).
# Run by tools/cachebust.py, so a rebuilt article gets its buttons back. Safe to run again.
import glob, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
LIST = os.path.join(HERE, 'claude_articles', 'play_clips.json')
SHARE = re.compile(r'<script src="((?:\.\./)*)share\.js(?:\?v=[0-9a-f]*)?"></script>')
SHOW = re.compile(r'buzzsprout\.com/6238/episodes/[^"]*\?t=\d|AudioPodcast/[^"#]*#t=\d|basedcamppodcast\.substack\.com/p/[^"]*#:~:text=')


def clean(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<sup.*?</sup>|<[^>]+>', '', x, flags=re.S))).strip()


def quote(s, m):
    """The words a link belongs to: the block quotation it closes (or, in one with several links, what stands after the
    last of them), the quoted words before a link like "(at 28:09)", or its own words."""
    label = clean(m[2])
    b, e = s.rfind('<blockquote', 0, m.start()), s.rfind('</blockquote>', 0, m.start())
    if b > e and re.search(r'^(.*, )?(Based Camp|The Fallen State)(, [\d:]+)?$|^(Rob McCoy, .*|[^"]*, \w+ \d+, \d{4}), at [\d:]+$|^TikTok, "', label):
        return clean(s[b:m.start()].split('</a>)')[-1]).rstrip('( ').strip()
    if re.match(r'at [\d:]+$', label):
        return re.search(r'"([^"]*)"\W*$', clean(s[max(0, m.start() - 2000):m.start()]))[1]
    return label


def mark(s, clips, page='', plain=None):
    s = re.sub(r'<a\b[^>]*>', lambda m: re.sub(r' data-(clip|len|at|in)="[^"]*"', '', m[0]), s)
    known = {(c['href'], c['quote']): c for c in clips}

    def one(m):
        href = re.search(r'href="([^"]*)"', m[1])[1]
        c = known.get((html.unescape(href), quote(s, m))) or {}
        clip = href if re.match(r'audio/[^"/]+\.mp3$', href) else c.get('clip') or c.get('in')
        if clip and os.path.isfile(os.path.join(D, page, clip)):
            more = ''.join(f' data-{k}="{c[k]}"' for k in ('len', 'at') if k in c)
            return f'<a{m[1]} data-{"in" if "in" in c else "clip"}="{clip}"{more}>{m[2]}</a>'
        if plain is not None and (clip or SHOW.search(href)): plain.append((page, quote(s, m)))
        return m[0]
    s = re.sub(r'<a\b([^>]*\bhref="[^"]*"[^>]*)>(.*?)</a>', one, s, flags=re.S)
    s = re.sub(r'<script src="[^"]*play\.js[^"]*"></script>\n?', '', s)
    if 'data-clip="' in s:
        s = SHARE.sub(lambda m: f'<script src="{m[1]}play.js"></script>\n{m[0]}', s, count=1)
    return s


def apply_all():
    lists = json.load(open(LIST, encoding='utf-8'))
    n, plain = 0, []
    for f in sorted(glob.glob(f'{D}/claude/**/index.html', recursive=True)):
        page = os.path.relpath(os.path.dirname(f), D) + '/'
        s = open(f, encoding='utf-8').read()
        t = mark(s, lists.get(page, []), page, plain)
        n += t.count(' data-clip="')
        # compared without the ?v= stamp, which cachebust adds after this
        if re.sub(r'(play\.js)\?v=[0-9a-f]*', r'\1', s) != t:
            open(f, 'w', encoding='utf-8').write(t)
    for page, q in plain: print('  no clip:', page, q[:90])
    return n


if __name__ == '__main__':
    print('quotes with a play button:', apply_all())
