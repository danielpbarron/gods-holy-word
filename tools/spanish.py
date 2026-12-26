# The Spanish pages, https://holygods.org/espanol/ (Daniel 2026-12-25: Genesis and John, to work like the English pages and,
# for now, to be linked from nowhere):
#
#   docs/espanol/                         the list of books
#   docs/espanol/<book>/                  a book: its chapters, and a note on how it was translated
#   docs/espanol/<book>/<chapter>/        a chapter, https://holygods.org/espanol/juan/3/ (a verse is .../juan/3/#16)
#
# The addresses are in Spanish (Daniel 2026-12-26: "the spanish pages urls are in english"): espanol/, and each book under
# its Spanish name without accents (slug() below: juan, genesis, 1-samuel). They were spanish/john/3/ for a day: the Worker
# (worker/index.js) forwards everything under /spanish/ to its page here, so links already posted keep working. Everything
# else keeps the English name: the data files (docs/data/spanish/john.json), and data-page ("spanish/john-3"), which is what
# the scripts and a reader's saved notes know a page by.
#   docs/refs.js                          only its SPANISH line (the home page's "Continue at")
#   docs/es.js                            only its GHW_HAVE line (the books that are in Spanish and their addresses, for the word box)
#   docs/mine.js                          only its MOVED line (where the pages of the notes saved as "#spanish/john-3" are)
#
# The pages are written by tools/pages.py, the same functions as the English ones, with the Spanish words below (class
# Spanish). The text is docs/data/spanish/<book>.json, in the form of docs/data/<book>.json, with two things more: "lang",
# and in a chapter "tnotes", the translator's own notes, which have letters where Darwin Fish's have numbers
# (<sup class="fn tn"><a data-t="a">a</a></sup> in the text). Those files are made from the translation's working files
# (the project's spanish/full/ folder: tools/site.py there writes them), so change the Spanish there, not here.
#
# The Spanish is Claude's translation. The numbered notes are Darwin Fish's, translated; nothing here changes his English.
#
# While the pages are linked from nowhere they are kept out of the sitemap (tools/link_previews.py gives them a link
# preview all the same, as UNLINKED, because Daniel shares their addresses by hand), the search data and the files for AI (both read docs/data/books.json), and every page says
# noindex. What the page's buttons say in Spanish is docs/es.js and tools/page_buttons.py.
#
# Run through tools/cachebust.py, or on its own: python3 tools/spanish.py
import html, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addresses, heb_shift, pages

D = pages.D
EMAIL = 'feedback@atruechurch.info'
# (the book's folder, its English name, its Spanish name, Old or New Testament, the language it was translated from)
BOOKS = [('genesis', 'Genesis', 'Génesis', 'ot', 'hebreo'), ('john', 'John', 'Juan', 'nt', 'griego')]
OURS = {s for s, *_ in BOOKS}
FOLDER, KEY = 'espanol/', 'spanish/'      # where the pages are; what stands before a book in data-page


def slug(name):
    """A book's folder in the address: its Spanish name in small letters without accents (Génesis -> genesis, 1 Samuel -> 1-samuel)."""
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', name).encode('ascii', 'ignore').decode().lower()).strip('-')


SLUG = {s: slug(es) for s, _, es, *_ in BOOKS}
esc = pages.esc

LABEL = ('<div class="claude-label">Traducción al español hecha por Claude, que sigue la traducción al inglés de Darwin Fish, '
         '<i>God\'s Holy Word</i>. No es una traducción de Darwin Fish. Las notas numeradas son las suyas, traducidas; '
         'las notas con letra son de esta traducción.</div>')
# Darwin's notice stands as he has it, with what it says in Spanish after it
FOOTER = ('<footer class="site">God\'s Holy Word, una traducción con notas, por Darwin Fish · P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE · '
          '<a href="https://www.atruechurch.info">atruechurch.info</a> · <a href="https://www.800howtrue.com">800howtrue.com</a><br>'
          '<span lang="en">Copyright © 2026 by Darwin Fish. This book or parts thereof may be reproduced in any form so long as it is faithful to the text, '
          'and author and his contact information are included in accordance with United States of America copyright law.</span><br>'
          '(Este libro o partes de él pueden reproducirse en cualquier forma siempre que se sea fiel al texto y se incluyan el autor y '
          'sus datos de contacto, conforme a la ley de derechos de autor de los Estados Unidos de América.)<br>'
          'Esta traducción al español es de Claude, no de Darwin Fish.</footer>')


class Spanish(pages.Lang):
    code = 'es'
    folder, key = FOLDER, KEY
    head = '<meta name="robots" content="noindex, nofollow">\n'
    first = ('es.js',)
    numbers = True
    footer = FOOTER
    books = (FOLDER, 'Español')
    back, title, text = 'volver a', 'título', 'texto'
    footnotes, all_chapters, chapters = 'Notas', 'Todos los capítulos', 'Capítulos'
    # "ver la nota de <Génesis 1:1>": the word "nota" links to that verse's notes
    footnote_word = re.compile(r'\b(notas?)((?:\s+(?:de|en|del versículo|de los versículos|del v\.))?\s+(?:<b>\s*)?(?:(?:[1-3] )?[A-ZÁÉÍÓÚ][a-záéíóúñ]+ )?'
                               r'<a class="ref" href="#([a-z0-9-]+-\d+-\d+)")', re.I)

    def near(self, short, here):
        """A verse of Genesis or John is the Spanish one; any other book is the English page."""
        if re.fullmatch(r'fn-\d+', short): return '#' + short      # a note of this page (numbered() below)
        p = addresses.parts(short.split('~')[0])
        if p and p[0] in OURS:      # in another book of ours the folder has the Spanish name
            to = addresses.near(short, here)
            return to if p[0] == here[0] else re.sub(rf'^((?:\.\./)*){p[0]}/', lambda m: m.group(1) + SLUG[p[0]] + '/', to)
        if not p: raise ValueError(f'not a Scripture address: #{short}')
        return '../' * (len(here) + 1) + addresses.page(short)

    def slug(self, s): return SLUG[s]
    def label(self, b, d, n=None): return LABEL
    def notes_title(self, b, n): return f'Notas de {esc(b["n"])} {n} (de Darwin Fish, traducidas)'
    def lettered_title(self, b, n): return 'Notas de la traducción al español (de Claude)'

    def correction(self, root, verse, b):
        return (f'<aside class="correction"><p><b>Amamos la corrección</b> '
                f'(<a class="ref" href="{verse}">Proverbios 12:1</a>; véase nuestra '
                f'<a class="nw" href="{root}atc/statement/#:~:text=If%20it%20can%20be%20shown%20from%20the%20Bible">Declaración de fe</a>, en inglés). '
                f'Si&nbsp;algo en esta traducción está mal, <span class="nw">por favor, díganoslo:</span> <a class="nw" href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside>\n')

    def about_chapter(self, b, words):
        return f'Traducción de Claude al español, que sigue la de Darwin Fish, con sus notas: {words}'

    def about_book(self, b):
        return (f'{b["n"]} en español: traducción de Claude que sigue la traducción al inglés de Darwin Fish, con sus notas traducidas. '
                f'{b["c"]} capítulos. No es una traducción de Darwin Fish.')

    def how(self, b, d): return how(b)
    def verses(self, n): return f'{n} v.'


ES = Spanish()


def how(b):
    """The note at the bottom of a book's page (the English ones are tools/how_translated.py)."""
    he = b['s'] == 'genesis'
    source = ('<li><b>Texto hebreo.</b> El hebreo es el texto de Leningrado, el mismo que se ve junto al español con el botón '
              '<span class="he" lang="he" dir="rtl">א</span>. Darwin Fish tradujo de la Biblia Hebraica Stuttgartensia (BHS), el texto de '
              'Leningrado (WTT) y la edición de Ginsburg del texto masorético de Bomberg/Ben Chayyim; donde su traducción o una nota suya '
              'sigue otra lectura, el español sigue la que él siguió.</li>' if he else
              '<li><b>Texto griego.</b> El griego es el Texto Mayoritario: la edición de Hodges y Farstad (2.ª edición), de la que tradujo '
              'Darwin Fish, y la de Robinson y Pierpont, que es la que se ve junto al español con el botón '
              '<span class="gr" lang="grc">α</span>. Donde las dos difieren, el español sigue la que sigue su inglés.</li>')
    gods = ('<li><b>Los nombres de Dios.</b> <span class="he" lang="he" dir="rtl">אֱלֹהִים</span> (\'elohiym) es un nombre plural y se traduce '
            '«Dioses», con el verbo en singular como en el hebreo: «Dioses, él creó» (<a class="ref" href="#genesis-1-1~fn">1:1</a>). '
            'El nombre personal de Dios, <span class="he" lang="he" dir="rtl">יְהוָה</span>, es «Yehvah» (<a class="ref" href="#genesis-2-4~fn">2:4</a>). '
            'Los pronombres que se refieren a Dios no llevan mayúscula, como en su traducción.</li>' if he else
            '<li><b>«Josué» y «Judá».</b> El nombre del Salvador es «Josué», como “Joshua” en la traducción de Darwin Fish, porque es el mismo '
            'nombre que el del Josué del Antiguo Testamento; y el que lo entregó es «Judá». Los pronombres que se refieren a Dios no llevan '
            'mayúscula, como en su traducción.</li>')
    orig = 'hebreo' if he else 'griego'
    return (f'<h2>Cómo se hizo esta traducción</h2>\n'
            f'<p><b>Esta nota es de Claude, no de Darwin Fish.</b></p>\n<ul>\n'
            f'<li><b>Qué es.</b> Claude tradujo {esc(b["n"])} al español del {orig}, tomando en cada lugar las decisiones que Darwin Fish tomó en su '
            f'traducción al inglés: el sentido que da a cada palabra, dónde es más literal que las Biblias conocidas, sus párrafos, sus '
            f'cursivas y el lugar de cada nota. Donde el inglés y el {orig} no dicen lo mismo y ninguna nota suya lo explica, el español '
            f'sigue el {orig}; esos lugares están anotados para preguntárselos a él. Darwin Fish no ha revisado esta traducción.</li>\n'
            f'{source}\n{gods}\n'
            '<li><b>Tú y vosotros.</b> El español distingue lo que el inglés no puede: «tú» y «vosotros», masculino y femenino. '
            f'Cada uno sigue al {orig}.</li>\n'
            '<li><b>Nombres.</b> Van en la forma de la Reina-Valera de 1960 (Abraham, Raquel, Faraón), salvo los que Darwin Fish traduce por '
            'su significado, que se traducen también aquí, y los que él escribe a su manera, que quedan como él los tiene.</li>\n'
            '<li><b>Notas.</b> Las notas numeradas son las de Darwin Fish, traducidas enteras, sin añadirles nada. Donde él cita su propia '
            'traducción, la nota pone este texto español entre « ». Donde cita otra Biblia inglesa, se cita una española que diga lo '
            'mismo cuando la hay: la Reina-Valera de 1960 (RV1960), la de 1909 (RV1909) o La Biblia de las Américas (LBLA). Cuando no la hay, '
            'quedan sus palabras inglesas entre “ ” con su sentido en español entre corchetes. Las notas con letra (a, b, c) son de esta '
            'traducción y dicen solo lo que hace falta en español.</li>\n</ul>')


ABBR = [('AF', 'años después del diluvio (“After the Flood”)'),
        ('A&amp;G', '<i>A Greek-English Lexicon of the New Testament</i>, Arndt &amp; Gingrich'),
        ('BCL', 'años antes de Cristo (“Before Christ”), es decir, años lunares (“Lunar”). Las fechas dadas se han calculado '
                'matemáticamente. Como el texto no da detalles sobre la época del año de que se trata, estos números pueden no ser exactos. '
                'Además, los años de la Escritura son años lunares, que son 5 días más cortos (6 en los años bisiestos) que los 365 días '
                'del calendario solar.'),
        ('BDB', '<i>Brown, Driver, and Briggs Hebrew-English Lexicon of the Old Testament</i>'),
        ('BSB', 'Berean Study Bible'), ('BLB', 'Berean Literal Bible'), ('CT', 'Texto Crítico'), ('DRB', 'Douay-Rheims Bible'),
        ('ESV', 'English Standard Version'), ('HCSB', 'Holman Christian Standard Bible'), ('JB2000', 'Jubilee Bible 2000'),
        ('Louw-Nida', '<i>Greek-English Lexicon of the New Testament Based on Semantic Domains</i>, Nida &amp; Louw'),
        ('LXX', 'Septuaginta, traducción griega del Antiguo Testamento'), ('MT', 'Texto Mayoritario'),
        ('SC', 'desde la creación (“Since Creation”)'), ('TR o RT', 'Textus Receptus o Texto Recibido'),
        ('YLT', 'Young\'s Literal Translation'),
        ('H', 'Hebreo. A veces el capítulo y los versículos no son los mismos en el texto hebreo que en el texto inglés. Por eso se usa H '
              'para indicar el versículo hebreo correspondiente.'),
        ('TT', 'esta traducción (“This translation”)')]
OURS_ABBR = [('RV1960', 'Reina-Valera, revisión de 1960'), ('RV1909', 'Reina-Valera de 1909'), ('LBLA', 'La Biblia de las Américas'),
             ('NKJV', 'New King James Version'), ('KJV', 'King James Version'), ('NAS', 'New American Standard Bible'),
             ('NIV', 'New International Version'), ('NVI', 'Nueva Versión Internacional')]


def book_list(books):
    row = lambda b: (f'<a class="bk c" href="{SLUG[b["s"]]}/"><span class="n">{esc(b["n"])}</span><em>{esc(b["sub"])}</em><i></i>'
                     f'<small>Claude · {b["c"]} cap.</small></a>')
    part = lambda t: ''.join(row(b) for b in books if b['t'] == t)
    dl = lambda rows: '<dl>' + ''.join(f'<dt>{a}</dt><dd>{t}</dd>' for a, t in rows) + '</dl>'
    main = ('\n<div class="read books"><h1 class="book">Español</h1>' + LABEL
            + '<p class="legend"><span>Por ahora, dos libros: Génesis y Juan</span><a href="#notes">Abreviaturas de las notas</a></p></div>\n'
            f'<h2 class="t" id="ot">Antiguo Testamento</h2><div class="blist">{part("ot")}</div>'
            f'<h2 class="t" id="nt">Nuevo Testamento</h2><div class="blist">{part("nt")}</div>\n'
            '<div class="read about"><h2 class="t" id="notes">Abreviaturas de las notas</h2>\n'
            '<p>Las de Darwin Fish, de sus notas de traducción:</p>\n' + dl(ABBR)
            + '\n<p>Las que añade esta traducción al español:</p>\n' + dl(OURS_ABBR) + '</div>\n')
    return pages.page(FOLDER.rstrip('/'), 'Español', 'Génesis y Juan en español: traducción de Claude que sigue la traducción al inglés de Darwin Fish, '
                      'con sus notas traducidas. No es una traducción de Darwin Fish.', main, ('share.js', 'mine.js'), L=ES)


SHARED = re.compile(r'The Hebrew text numbers ([\d:]+) through ([\d:]+) differently: ([\d:]+) is ([\d:]+), and (<span[^>]*>[\d:-]+</span>) are '
                    r'(<span[^>]*>[\d:-]+</span>)\. The numbers agree again at ([\d:]+)\.' + re.escape(heb_shift.WHO))


def shift(d, slug):
    """The one note on the verses that the Hebrew numbers differently (tools/heb_shift.py), as the English page of the
    chapter has it, in Spanish. The Spanish data keeps a note for each verse, like the English data."""
    en = heb_shift.shared(json.load(open(f'{D}/data/{slug}.json', encoding='utf-8')), True)
    for ch, e in zip(d['chapters'], en['chapters']):
        if not e.get('shift'): continue
        first, here = e['shift']
        ids = [n for n, _ in ch['notes'] if heb_shift.FIRST < n < heb_shift.LAST]
        m = SHARED.fullmatch(dict(map(tuple, e['notes']))[first])
        if not m or ids[0] != first or any(not re.fullmatch(r'This is [\d:]+', t) for t in here.values()):
            sys.exit(f'{slug} {ch["n"]}: tools/spanish.py does not know how to say this note on the Hebrew verse numbers in Spanish')
        note = (f'El texto hebreo numera de otro modo desde {m[1]} hasta {m[2]}: {m[3]} es {m[4]}, y {m[5]} son {m[6]}. '
                f'Los números vuelven a coincidir en {m[7]}. (Nota de Claude, según los números hebreos impresos en el libro de Darwin Fish.)')
        def one(k):
            return f'{k.group(2)}{first}{k.group(4)}{first}{k.group(5)}' if k.group(3) and int(k.group(3)) in ids else k.group(0)
        for p in ch['paras']: p['h'] = heb_shift.VERSE_OR_MARK.sub(one, p['h'])
        ch['notes'] = [[n, note if n == first else h] for n, h in ch['notes'] if n not in ids[1:]]
        ch['shift'] = first, {v: t.replace('This is', 'Este es') for v, t in here.items()}
    return d


def numbered(d, slug):
    """The translator's notes name a note of Darwin Fish by his number ("la nota 1324 de Darwin Fish"). The page numbers
    the notes of a chapter from i, so there the note is named by that number, which leads to it."""
    for ch in d['chapters']:
        if not ch.get('tnotes'): continue
        same, shown = pages.once(ch['notes'])
        num = {k: pages.roman(i + 1) for i, (k, _) in enumerate(shown)}
        def one(m):
            k = same.get(int(m[2]), int(m[2]))
            if k not in num: sys.exit(f'{slug} {ch["n"]}: a lettered note names note {m[2]}, which is not in the chapter')
            return f'{m[1]} <a href="#fn-{k}">{num[k]}</a>'
        ch['tnotes'] = [[k, re.sub(r'\b(notas?) (\d+)\b', one, h)] for k, h in ch['tnotes']]
    return d


def build():
    """Returns the number of pages written."""
    books, data = [], {}
    for s, en, es, t, _ in BOOKS:
        d = numbered(shift(json.load(open(f'{D}/data/spanish/{s}.json', encoding='utf-8')), s), s)
        assert d['name'] == es and [c['n'] for c in d['chapters']] == list(range(1, addresses.CHAPTERS[s] + 1)), s
        books.append({'s': s, 'n': es, 't': t, 'd': False, 'c': len(d['chapters']), 'sub': d['sub'][0]}); data[s] = d
    order = [(b, n) for b in books for n in range(1, b['c'] + 1)]
    k = i = 0
    for b in books:
        d = data[b['s']]
        k += pages.write(f'{FOLDER}{SLUG[b["s"]]}', pages.book(b, d, ES))
        for ch in d['chapters']:
            k += pages.write(f'{FOLDER}{SLUG[b["s"]]}/{ch["n"]}', pages.chapter(b, d, ch, order[i - 1] if i else None,
                                                                          order[i + 1] if i + 1 < len(order) else None, ES))
            i += 1
    k += pages.write(FOLDER.rstrip('/'), book_list(books))
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
    at = {b['s']: FOLDER + SLUG[b['s']] for b in books}      # john -> espanol/juan
    names = dump({b['s']: [b['n'], at[b['s']]] for b in books})
    k += pages.fill('refs.js', r'const SPANISH = \{.*?\};', f'const SPANISH = {names};')
    k += pages.fill('es.js', r'window\.GHW_HAVE = \{.*?\};', f'window.GHW_HAVE = {dump(at)};')      # the word box links these books' verses to the Spanish pages
    k += pages.fill('mine.js', r'const MOVED = \{.*?\};', f'const MOVED = {dump({KEY + s: a for s, a in at.items()})};')
    return k


if __name__ == '__main__':
    print('Spanish pages written:', build())
