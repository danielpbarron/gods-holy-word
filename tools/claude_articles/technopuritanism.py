# Builds docs/claude/technopuritanism/index.html: an article by Claude, written in the manner of Darwin Fish's
# articles (Daniel's ask, 2026-12-16). Scripture from Darwin's translation where it exists (with its footnotes,
# numbered from i for each quoted passage), otherwise Claude's rendering.
import os, re, sys, urllib.parse
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ed  # reads Darwin's text and notes from the Unicode editions

ROOT = '/home/user/gods-holy-word/docs'
OUT = f'{ROOT}/claude/technopuritanism'
SRC = 'https://technopuritan.com/llms.txt'

def roman(n):
    vals = [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    s = ''
    for v, r in vals:
        while n >= v: s += r; n -= v
    return s

BOOKSLUG = {'Psalm': 'psalms', 'Psalms': 'psalms', 'Song of Solomon': 'song-of-songs'}
def slug(book): return BOOKSLUG.get(book) or book.lower().replace(' ', '-')
def site(book, ch, v=None): return f'../../#{slug(book)}-{ch}' + (f'-{v}' if v else '')

def site_links(el):
    """Bible Gateway links in Darwin's notes become links into this site."""
    for a in el.find_all('a', href=True):
        h = a['href']
        if 'biblegateway.com' in h:
            q = urllib.parse.parse_qs(urllib.parse.urlparse(h).query).get('search', [''])[0]
            m = re.match(r'^(.*?)\s+(\d+)(?::(\d+))?', q)
            if m: a['href'] = site(m.group(1), m.group(2), m.group(3)); a['class'] = 'ref'
        elif h.startswith('https://atruechurch.info/'):
            a['href'] = '../../atc/' + h.split('/')[-1].replace('.html', '/')
        elif h.startswith('#'):
            a.unwrap()
    return el

NOTE_ID = [0]
ALL_NOTES = []
def darwin(book, ch, v1, v2=None, ref=None, fix=None):
    """A quote from Darwin's translation, its footnotes go in the list at the end."""
    soup, ns = ed.passage(book, ch, v1, v2)
    html = str(soup).strip()
    if fix:
        for a, b in fix: html = html.replace(a, b)
    for n in ns:
        NOTE_ID[0] += 1; nid = k = NOTE_ID[0]
        html = re.sub(rf'<sup class="fn"><a href="#fn{n}" id="r{n}">{n}</a></sup>',
                      f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(k)}</a></sup><b>', html, count=1)
        li = ed.note(book, n); site_links(li)
        body = li.decode_contents().strip()
        ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(k)}</a><div><p>{body}</p></div></li>')
    ref = ref or f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else '')
    q = f'<blockquote><p><b>{html}</b> (<a class="ref" href="{site(book, ch, v1)}">{ref}</a>)</p>'
    q = q.replace('<b></b>', '').replace('<b> </b>', ' ')
    return q + '</blockquote>'

def rendering(_old, book, ch, v1, ref=None, start=None):
    """A quote from Claude's rendering (docs/data); its footnotes go in the list at the end."""
    import json
    v2 = v1
    if ref and '-' in ref: v2 = int(ref.rsplit('-', 1)[1])
    d = json.load(open(f'{ROOT}/data/{slug(book)}.json', encoding='utf-8'))
    c = [c for c in d['chapters'] if c['n'] == ch][0]
    parts = []
    for pa in c['paras']:
        if pa['t'] == 'h': continue
        if 'l' in pa: parts.append(' '.join(pa['l']))
        else: parts.append(pa['h'])
    html = ' '.join(parts)
    a = html.index(f'<span class="v" id="v{v1}">')
    e = html.find(f'<span class="v" id="v{v2+1}">')
    html = html[a: e if e > 0 else len(html)]
    html = re.sub(r'<span class="v" id="v\d+">\d+</span>\s*', '', html).strip()
    if start: html = html[html.index(start):]
    notes = dict((n, h) for n, h in c.get('notes', []))
    def sub(m):
        n = int(m.group(1)); NOTE_ID[0] += 1; nid = NOTE_ID[0]
        body = re.sub(r'\s*<a class="back"[^>]*>.*?</a>', '', notes[n])
        body = body.replace('href="#', 'href="../../#')
        ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p>{body}</p></div></li>')
        return f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup><b>'
    html = re.sub(r'<sup class="fn"><a data-n="(\d+)">\d+</a></sup>', sub, html)
    ref = ref or f'{book} {ch}:{v1}'
    q = f'<blockquote><p><b>{html}</b> ({ref_link(book, ch, v1, ref)})</p></blockquote>'
    return q.replace('<b></b>', '').replace('<b> </b>', ' ')

def ref_link(book, ch, v, text): return f'<a class="ref" href="{site(book, ch, v)}">{text}</a>'
def tp(text): return f'<blockquote class="tp"><p>{text} (<a href="{SRC}">technopuritan.com</a>)</p></blockquote>'
def r(book, ch, v=None, text=None): return ref_link(book, ch, v, text or (f'{book} {ch}' + (f':{v}' if v else '')))

sections = []
def H(roman_n, title):
    sid = re.sub(r'[^a-z0-9]+', '-', f'{roman_n} {title}'.lower()).strip('-')
    sections.append(f'<h2 id="{sid}">{roman_n}. {title}</h2>')
def P(t): sections.append(f'<p>{t}</p>')
def Q(t): sections.append(t)

Q(darwin('Exodus', 20, 3))
Q(rendering('But even if we, or an angel from heaven, preach any other gospel to you than what we have preached to you, let him be accursed.', 'Galatians', 1, 8))

P('There is a new religion that calls itself "Techno-Puritanism." It is the religion of Simone and Malcolm Collins, who say they were "raised atheists" and began building it when they had children. '
  'It describes itself as "a secular, Judeo-Christian denomination in the Abrahamic tree." It speaks of God, of the Messiah, of Scripture, of sin, and of the Sabbath. '
  'But when you look at what it means by these words, you find another God, another Jesus, another Bible, and another gospel (' + r('2 Corinthians', 11, 4) + '; ' + r('Galatians', 1, 6, 'Galatians 1:6-9') + '). '
  'It is not a "denomination" of the faith once for all delivered to the saints (' + r('Jude', 1, 3, 'Jude 3') + '). It is a false religion.')
P('All quotations of Techno-Puritanism below are from its own summary of its teaching, published for readers and for AIs at <a href="' + SRC + '">technopuritan.com</a>.')

H('I', 'A God Who Does Not Yet Exist')
P('Techno-Puritanism teaches,')
Q(tp('God is a real, physical entity that humanity is in the process of becoming'))
P('and it identifies that God as "the descendants of man hundreds of millions of years from now." In other words, their "God" is man, the man of the future, a God who has not yet come to be. Compare this with what the true God says of Himself:')
Q(rendering('Before Me there was no God formed, Nor shall there be after Me.', 'Isaiah', 43, 10, 'Isaiah 43:10', start='Before me'))
Q(rendering('Before the mountains were brought forth, Or ever You had formed the earth and the world, Even from everlasting to everlasting, You are God.', 'Psalm', 90, 2))
P('The God of the Bible was never "formed," and no God will be formed "after" Him. He is "from everlasting" (' + r('Psalm', 90, 2) + '; ' + r('Psalm', 93, 2) + '; ' + r('Micah', 5, 2) + '), and He does not change (' + r('Malachi', 3, 6) + '). '
  'A God that "humanity is in the process of becoming" is not the God of Abraham, Isaac, and Jacob. It is the oldest lie there is, the one the serpent told in the garden:')
Q(darwin('Genesis', 3, 4, 5))
P('This is exactly what the Scripture says men do when they turn from the true God:')
Q(darwin('Romans', 1, 22, 23))
Q(darwin('Romans', 1, 25))
P('To worship "the descendants of man" is to worship "the creature rather than the creator." Techno-Puritanism says it "does not worship AI or technology." But it does worship man, for its God is man, which is the same idolatry the first commandment forbids (' + r('Exodus', 20, 3, 'Exodus 20:3-5') + ').')

H('II', 'Another Jesus')
P('Techno-Puritanism says it "keeps faith in Jesus as Messiah." But which Jesus? It teaches that Jesus is "the human Messiah of the house of David," a son of God only in the sense that God chose to relate to him as a son, and it calls "the traditional Trinity post-biblical." '
  'This is not the Jesus of the Bible, who is God:')
Q(darwin('John', 1, 1))
Q(darwin('John', 1, 14))
Q(darwin('John', 8, 58))
Q(darwin('John', 20, 28))
Q(rendering('looking for the blessed hope and glorious appearing of our great God and Savior Jesus Christ,', 'Titus', 2, 13))
P('A Jesus who is only a man is "another Joshua" (that is, another Jesus), and the Scripture warns against those who preach him:')
Q(rendering('For if he who comes preaches another Jesus whom we have not preached, or if you receive a different spirit which you have not received, or a different gospel which you have not accepted—you may well put up with it!', '2 Corinthians', 11, 4))

H('III', 'Adding To And Taking From The Word Of God')
P('Techno-Puritanism "adds one book to the Bible": William Winwood Reade\'s <i>The Martyrdom of Man</i> (1872). And it takes one away: "Revelation is not accepted as scripture." God has spoken to both:')
Q(rendering('Every word of God is pure; He is a shield to those who put their trust in Him. Do not add to His words, Lest He rebuke you, and you be found a liar.', 'Proverbs', 30, 5, 'Proverbs 30:5-6'))
Q(rendering('For I testify to everyone who hears the words of the prophecy of this book: If anyone adds to these things, God will add to him the plagues that are written in this book; and if anyone takes away from the words of the book of this prophecy, God shall take away his part from the Book of Life, from the holy city, and from the things which are written in this book.', 'Revelation', 22, 18, 'Revelation 22:18-19'))
P('It is no surprise that the one book they reject is the book that ends with this warning, and that also says,')
Q(rendering('Blessed is he who reads and those who hear the words of this prophecy, and keep those things which are written in it; for the time is near.', 'Revelation', 1, 3))

H('IV', 'A "Secular" Religion With No Resurrection')
P('Techno-Puritanism calls itself "secular" and says that this "means it makes no supernatural claims." So it reads the resurrection of the dead "as something like simulation or data transfer by a future intelligence," and paradise as "a future technological achievement." '
  'But the resurrection is not something man will build. It is something God will do, by His voice, to every man who ever died:')
Q(darwin('John', 5, 28, 29))
Q(rendering('in a moment, in the twinkling of an eye, at the last trumpet. For the trumpet will sound, and the dead will be raised incorruptible, and we shall be changed.', '1 Corinthians', 15, 52))
Q(rendering('And as it is appointed for men to die once, but after this the judgment,', 'Hebrews', 9, 27))
P('A copy of a man\'s data in a machine is not the resurrection, and a city built by man is not the holy city, which comes "down out of heaven from God" (' + r('Revelation', 21, 2) + '). In fact, God says what will become of the works of men:')
Q(rendering('But the day of the Lord will come as a thief in the night, in which the heavens will pass away with a great noise, and the elements will melt with fervent heat; both the earth and the works that are in it will be burned up.', '2 Peter', 3, 10))
Q(rendering('Beware lest anyone cheat you through philosophy and empty deceit, according to the tradition of men, according to the basic principles of the world, and not according to Christ.', 'Colossians', 2, 8))

H('V', 'No Hell')
P('Techno-Puritanism teaches that "a good God does not torture people for eternity for the often minor wrongs of one human life." But the Lord Jesus Himself taught eternal punishment:')
Q(darwin('Matthew', 25, 46))
Q(darwin('Mark', 9, 43, 44))
P('Sin is not "minor." All have sinned (' + r('Romans', 3, 23) + '), and one sin makes a man guilty of all:')
Q(rendering('For whoever shall keep the whole law, and yet stumble in one point, he is guilty of all.', 'James', 2, 10))
Q(rendering('But the cowardly, unbelieving, abominable, murderers, sexually immoral, sorcerers, idolaters, and all liars shall have their part in the lake which burns with fire and brimstone, which is the second death.', 'Revelation', 21, 8))
P('Notice who is first in that list: the "unbelieving." And notice the "idolaters." See also <a href="../../atc/hell/">Hell</a> and <a href="../../atc/howcanagodoflovesendpeopletohell/">How Can A God Of Love Send People To Hell?</a>')

H('VI', 'Good Defined By Man')
P('Techno-Puritanism teaches that "Good is defined by actions that expand the potentiality of man," and that "a meaningful faith always produces works," faith being "allegiance to God." So good is whatever serves man\'s future, and salvation is a matter of what man accomplishes. But God says,')
Q(rendering('Woe to those who call evil good, and good evil;', 'Isaiah', 5, 20))
Q(rendering('The heart is deceitful above all things, And desperately wicked; Who can know it?', 'Jeremiah', 17, 9))
P('Good is not defined by man\'s "potentiality." It is defined by God, who alone is good (' + r('Mark', 10, 18) + '). And no one is saved by his works:')
Q(darwin('Romans', 3, 23, 24))
Q(rendering('For by grace you have been saved through faith, and that not of yourselves; it is the gift of God, not of works, lest anyone should boast.', 'Ephesians', 2, 8, 'Ephesians 2:8-9'))
Q(darwin('John', 14, 6))

H('VII', 'Conclusion')
P('Techno-Puritanism borrows the names of God, Christ, Scripture, and the Sabbath, but it empties every one of them. Its God is man. Its Jesus is a man and nothing more. Its Bible has a book added and a book removed. Its resurrection is a computer, its paradise is technology, and its hell does not exist. This is another gospel (' + r('Galatians', 1, 8, 'Galatians 1:8-9') + '), and those who follow it are not following Christ.')
P('God does not leave room for such inventions. He commands men to turn from them:')
Q(darwin('Acts', 17, 30, 31, fix=[('ofthe', 'of the'), ('inrighteousness', 'in righteousness'), ('himfrom', 'him from')]))
P('See also <a href="../../atc/whatmustido/">What Must I Do To Be Saved?</a> and <a href="../../atc/savednot/">You Think You\'re Saved, But You\'re Not!</a>')

body = '\n'.join(sections)
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<title>Deus Ex Machina: Techno-Puritanism Is A False Religion · God's Holy Word</title>
<link href="data:," rel="icon"/>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&amp;family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&amp;family=Noto+Serif+Hebrew:wght@400&amp;family=Noto+Serif:wght@400&amp;display=swap" rel="stylesheet"/>
<link href="../../style.css" rel="stylesheet"/>
<link href="../../atc/article.css" rel="stylesheet"/>
<style>
.art .body h2{{font-family:'Cormorant Garamond',Georgia,serif;font-size:28px;margin:32px 0 8px}}
.art .body ol.qnotes{{list-style:none;margin:8px 0 0;padding:8px 0 0;border-top:1px solid var(--rule);font-size:14px;font-weight:400;text-align:left}}
.art .body ol.qnotes li{{display:flex;gap:8px;margin:0 0 6px}}.art .body ol.qnotes li>a.n{{text-decoration:none;min-width:1.6em}}
.art .body ol.qnotes p{{margin:0}}
.art .body blockquote.tp p{{font-style:italic}}
.art .byline{{font-size:14px;color:var(--mute);margin:-4px 0 16px}}
</style>
</head>
<body>
<header class="top"><div class="bar">
<a class="brand" href="../../#home">God's Holy Word</a>
<a href="../../#books">Books</a>
<a href="../../#about">About</a>
<a href="../../atc/articles/">Articles</a>
</div></header>
<main><div class="read art">
<p class="crumbs"><a href="../../atc/articles/">Articles</a> · by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish</p>
<h1 class="book">Deus Ex Machina</h1>
<p class="sub">Techno-Puritanism Is A False Religion</p>
<div class="body">
{body}
<section aria-label="Footnotes" class="notes"><h3>Footnotes</h3><ol>{"".join(ALL_NOTES)}</ol></section>
</div>
</div></main>
<script src="../../atc/atc.js"></script>
<script src="../../share.js"></script>
<footer class="site">Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists (with his footnotes), otherwise Claude's rendering. Quotations of Techno-Puritanism from <a href="{SRC}">technopuritan.com</a>.</footer>
</body>
</html>
'''
os.makedirs(OUT, exist_ok=True)
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(page.replace('See als o', 'See also'))
print('wrote', OUT, 'notes:', NOTE_ID[0])
