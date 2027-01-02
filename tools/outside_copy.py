#!/usr/bin/env python3
"""Put an exact copy of someone else's page or file on the site, under docs/mirror/ (see OUTSIDE in tools/exact.py).

    python3 tools/outside_copy.py <saved page.html, or any file> <its own address> [--wayback <address>] [--note <words>] [--sound <page.html> [--players]]
    python3 tools/outside_copy.py --links        only the last step, over every copy

A page is one self-contained file made with SingleFile (single-file-cli), pictures and fonts inside, scripts taken out.
It is served as it is at /mirror/<host>/<path>/, so the address itself says where the page is from, and its own
<link rel=canonical> still names the original. Any other file (a PDF, a picture) is copied byte for byte to /mirror/<host>/<path>.
The untouched saved file is kept with our other copies, in the project folder article-copies/.

What is changed in a page, and nothing else:
- Boxes that stay fixed over the text and can't be closed once the scripts are gone are taken out (WordPress.com's cookie
  notice and its Comment / Reblog / Subscribe bar).
- --wayback: the page came from the Wayback Machine (the site is gone, or refuses us). The address of the Wayback Machine's
  copy goes into a comment at the top, which a reader doesn't see; --note adds words to it (a picture taken from another
  address, because the archive has none at the address the page names).
- --note without --wayback: the words alone are that comment. It says where a page came from when that is neither the live
  site as our machine was given it nor the Wayback Machine (a page that a person saved in a browser, because the site shows
  the whole of it only to a reader who has passed its "verify" step, which is a person's to take and never the machine's).
- A token that a site hands each visitor's browser for its own forms and searches is blanked (XenForo's data-csrf, CARM's
  X-CSRF-Token and csrfToken). It belongs to the visit the page was saved in, and does nothing in a copy without scripts.
- --sound: SingleFile keeps no sound, and leaves each player on the page without its address. The addresses are read from
  the page's own HTML (the file given) and put back in the same order, as https, so the players play from where they always
  played: on the <audio> itself, or on the <source> inside it, wherever the page had it. The line in the page that says what
  it may load is widened for those hosts.
- --players (with --sound): on some sites a player is not the browser's own but a bar that the site's scripts draw and drive
  (a page made with Articulation: www.dontperish2.com). A copy keeps none of a site's scripts, so the bar would look right and
  do nothing. The few lines of tools/outside_players.js, ours, go at the end of the page, in a <script> whose first words say
  that the copy added them; they make each bar play, pause, show the time, jump, mute and set the volume, as the site's did.
- Last step, every time: in every copy, a link to a page or file that is also copied here goes to our copy, so that the copies
  of a site that is gone still lead to each other.
Pages under docs/mirror/ are left out of search engines by docs/_headers."""
import argparse, os, re, shutil, urllib.parse

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs')
M = os.path.join(D, 'mirror')
STUCK = ('eu-cookie-law', 'actionbar')
PAGE = ('.htm', '.html')
TOKENS = (      # what a site handed one visitor's browser for that visit (see the first lines): the value goes, the rest stays
    (r'(\sdata-csrf=)(?:"[^"]*"|\'[^\']*\'|[^\s>]+)', r'\1""'),
    (r'(X-CSRF-Token(?:\'|&#39;|&quot;)\s*:\s*(?:\'|&#39;|&quot;))[\w.+/=-]+', r'\1'),
    (r'((?:&quot;|")csrfToken(?:&quot;|")\s*:\s*(?:&quot;|"))[\w.+/=-]+', r'\1'),
)


def cut_div(t, ident):
    m = re.search(r'<div[^>]+\bid="?%s"?[ >]' % ident, t)
    if not m: return t
    depth = 0
    for x in re.finditer(r'<(/?)div\b[^>]*>', t[m.start():]):
        depth += -1 if x[1] else 1
        if depth == 0: return t[:m.start()] + t[m.start() + x.end():]
    return t


def tokens(t):
    for pat, to in TOKENS: t = re.sub(pat, to, t)
    return t


def place(address, page):
    """The file under docs/ that holds the copy of this address."""
    u = urllib.parse.urlsplit(address)
    parts = [urllib.parse.unquote(p) for p in u.path.split('/') if p]
    rel = os.path.join('mirror', u.netloc.lower(), *parts)
    if page and not rel.endswith(PAGE): rel = os.path.join(rel, 'index.html')      # a page at a folder's address
    return rel


SRC = r'\ssrc\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))'


def sound(t, own):
    """Give each <audio> its address back (see --sound above)."""
    o = open(own, encoding='utf-8', errors='replace').read()
    want = []                                   # for each player, in the page's order: where its address stood, and the address
    for m in re.finditer(r'<audio\b([^>]*)>', o):
        a, where = re.search(SRC, m[1]), 'audio'
        if not a:                               # not on the player itself: on the first <source> inside it
            end = o.find('</audio', m.end())
            a, where = re.search(r'<source\b[^>]*?' + SRC, o[m.end():end if end > 0 else len(o)]), 'source'
        if not a: raise SystemExit('sound: a player of the page has no address')
        s = (a[1] or a[2] or a[3]).replace('&amp;', '&')
        want.append((where, re.sub(r'^(http:)?//', 'https://', s)))
    tags = list(re.finditer(r'<audio\b[^>]*>', t))
    if len(want) != len(tags) or any('src=' in x[0] for x in tags): raise SystemExit('sound: %d addresses for %d players' % (len(want), len(tags)))
    out, pos = [], 0
    for tag, (where, s) in zip(tags, want):
        s = s.replace('&', '&amp;').replace('"', '%22')
        if where == 'audio':
            out.append(t[pos:tag.end() - 1] + ' src="%s">' % s); pos = tag.end()
        else:
            end = t.find('</audio', tag.end())
            m = re.search(r'<source\b([^>]*)>', t[tag.end():end if end > 0 else len(t)])
            if not m or 'src=' in m[0]: raise SystemExit('sound: a player of the copy has no empty <source> for its address')
            out.append(t[pos:tag.end() + m.start()] + '<source%s src="%s">' % (m[1], s)); pos = tag.end() + m.end()
    t = ''.join(out) + t[pos:]
    hosts = ' '.join(sorted({'https://' + urllib.parse.urlsplit(s).netloc for _, s in want}))
    t, n = re.subn(r"(media-src 'self' data:)", r'\1 ' + hosts, t, count=1)
    if n != 1: raise SystemExit('sound: the page has no media-src line to widen')
    return t


def players(t):
    """Our lines that drive the players a site's scripts drew (see --players above), at the end of the page."""
    js = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outside_players.js'), encoding='utf-8').read().strip()
    if '</script' in js.lower() or '<!--' in js: raise SystemExit('players: outside_players.js cannot stand inside a <script>')
    if 'x-ref=audio' not in t and 'x-ref="audio"' not in t: raise SystemExit('players: the page has no player of the kind outside_players.js drives')
    if not re.search(r"script-src [^;]*'unsafe-inline'", t): raise SystemExit("players: the page's own line on what it may load does not let a <script> in it run")
    return t.rstrip('\n') + '\n<script>\n' + js + '\n</script>\n'


def key(address):
    """One spelling for an address: no http/https, no www., no fragment, no closing slash, no index.html."""
    u = urllib.parse.urlsplit(address.strip())
    if u.scheme not in ('http', 'https'): return None
    path = re.sub(r'/(index\.html?)?$', '', urllib.parse.unquote(u.path))
    return re.sub(r'^www\.', '', u.netloc.lower()).replace(':80', '') + path + ('?' + u.query if u.query else '')


def links():
    """In every copy, point links to pages and files that are copied here at our copies."""
    have = {}
    for root, _, files in os.walk(M):
        for f in files:
            rel = os.path.relpath(os.path.join(root, f), D).replace(os.sep, '/')
            site = '/' + re.sub(r'(^|/)index\.html$', r'\1', urllib.parse.quote(rel))
            have[key('http://' + rel[len('mirror/'):])] = site
    changed = 0
    for root, _, files in os.walk(M):
        for f in files:
            if not f.endswith(PAGE): continue
            p = os.path.join(root, f); t = open(p, encoding='utf-8').read()

            def tag(m):
                def href(h):
                    q = h[1][0] if h[1][0] in '"\'' else ''
                    v = h[1].strip('"\'') if q else h[1]
                    a = v.replace('&amp;', '&')
                    frag = ''
                    if '#' in a: a, frag = a.split('#', 1)[0], '#' + a.split('#', 1)[1]
                    to = have.get(key(a)) if a.startswith(('http://', 'https://')) else None
                    return ' href="%s"' % (to + frag).replace('&', '&amp;') if to else h[0]
                return re.sub(r'\shref\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)', href, m[0], count=1)
            new = re.sub(r'<(?:a|area)\b[^>]*>', tag, t)
            if new != t: open(p, 'w', encoding='utf-8').write(new); changed += 1
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('saved', nargs='?'); ap.add_argument('address', nargs='?')
    ap.add_argument('--wayback'); ap.add_argument('--note'); ap.add_argument('--sound'); ap.add_argument('--players', action='store_true'); ap.add_argument('--links', action='store_true')
    a = ap.parse_args()
    if a.saved:
        page = b'<html' in open(a.saved, 'rb').read(2000).lower()
        rel = place(a.address, page); out = os.path.join(D, rel); os.makedirs(os.path.dirname(out), exist_ok=True)
        if page:
            t = open(a.saved, encoding='utf-8').read()
            for ident in STUCK: t = cut_div(t, ident)
            t = tokens(t)
            if a.sound: t = sound(t, a.sound)
            if a.players: t = players(t)
            words = '\n'.join(w for w in ('Copied from the Wayback Machine: %s' % a.wayback if a.wayback else '', a.note or '') if w)
            if words: t = t.replace('<html', '<!-- %s -->\n<html' % words.replace('--', '%2D%2D'), 1)
            open(out, 'w', encoding='utf-8').write(t)
        else:
            shutil.copyfile(a.saved, out)
        print('https://holygods.org/' + re.sub(r'(^|/)index\.html$', r'\1', urllib.parse.quote(rel)))
    n = links()
    if n: print(n, 'pages had links turned to our copies')


if __name__ == '__main__':
    main()
