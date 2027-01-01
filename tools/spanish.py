# The Spanish pages, https://holygods.org/espanol/ (Daniel 2026-12-25: Genesis and John, to work like the English pages and,
# for now, to be linked from nowhere; 2026-12-27: all the other books too, as each is finished):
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
# (the project's spanish/full/ folder: tools/site.py there writes them), so change the Spanish there, not here. A book is on
# the Spanish pages as soon as its file is there: nothing else has to be told about it.
#
# The Spanish is Claude's translation, "translated from the hebrew and greek with consideration of how darwin translated the
# hebrew and greek to english" (Daniel 2026-12-29). The labels, the descriptions and the notes on the book pages say it that
# way: never that it "follows" the English. In Darwin Fish's 18 books the numbered notes are his, translated; nothing here
# changes his English. In the 48 books that he has not translated, Claude's own English was considered too, and the notes are
# Claude's; "his" in the data lists the verses that Darwin Fish has translated in them himself, and "intro" is "How this
# rendering was made" in Spanish.
#
# While the pages are linked from nowhere they are kept out of the sitemap (tools/link_previews.py gives them a link
# preview all the same, as UNLINKED, because Daniel shares their addresses by hand), the search data and the files for AI (both read docs/data/books.json), and every page says
# noindex. What the page's buttons say in Spanish is docs/es.js and tools/page_buttons.py.
#
# Run through tools/cachebust.py, or on its own: python3 tools/spanish.py
import html, json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addresses, heb_shift, how_translated, pages

D = pages.D
EMAIL = 'feedback@atruechurch.info'
# the books' Spanish names, as the Reina-Valera has them
NAMES = {
    'genesis': 'Génesis', 'exodus': 'Éxodo', 'leviticus': 'Levítico', 'numbers': 'Números', 'deuteronomy': 'Deuteronomio',
    'joshua': 'Josué', 'judges': 'Jueces', 'ruth': 'Rut', '1-samuel': '1 Samuel', '2-samuel': '2 Samuel', '1-kings': '1 Reyes',
    '2-kings': '2 Reyes', '1-chronicles': '1 Crónicas', '2-chronicles': '2 Crónicas', 'ezra': 'Esdras', 'nehemiah': 'Nehemías',
    'esther': 'Ester', 'job': 'Job', 'psalms': 'Salmos', 'proverbs': 'Proverbios', 'ecclesiastes': 'Eclesiastés',
    'song-of-songs': 'Cantar de los Cantares', 'isaiah': 'Isaías', 'jeremiah': 'Jeremías', 'lamentations': 'Lamentaciones', 'ezekiel': 'Ezequiel',
    'daniel': 'Daniel', 'hosea': 'Oseas', 'joel': 'Joel', 'amos': 'Amós', 'obadiah': 'Abdías', 'jonah': 'Jonás', 'micah': 'Miqueas',
    'nahum': 'Nahúm', 'habakkuk': 'Habacuc', 'zephaniah': 'Sofonías', 'haggai': 'Hageo', 'zechariah': 'Zacarías',
    'malachi': 'Malaquías', 'matthew': 'Mateo', 'mark': 'Marcos', 'luke': 'Lucas', 'john': 'Juan', 'acts': 'Hechos',
    'romans': 'Romanos', '1-corinthians': '1 Corintios', '2-corinthians': '2 Corintios', 'galatians': 'Gálatas',
    'ephesians': 'Efesios', 'philippians': 'Filipenses', 'colossians': 'Colosenses', '1-thessalonians': '1 Tesalonicenses',
    '2-thessalonians': '2 Tesalonicenses', '1-timothy': '1 Timoteo', '2-timothy': '2 Timoteo', 'titus': 'Tito',
    'philemon': 'Filemón', 'hebrews': 'Hebreos', 'james': 'Santiago', '1-peter': '1 Pedro', '2-peter': '2 Pedro', '1-john': '1 Juan',
    '2-john': '2 Juan', '3-john': '3 Juan', 'jude': 'Judas', 'revelation': 'Apocalipsis'}
# (the book's folder, its Spanish name, Old or New Testament, whether it is Darwin Fish's own book, its chapters), in the Bible's
# order: every book that has a file in docs/data/spanish/
BOOKS = [(b['s'], NAMES[b['s']], b['t'], b['d'], b['c']) for b in json.load(open(f'{D}/data/books.json', encoding='utf-8'))
         if os.path.isfile(f'{D}/data/spanish/{b["s"]}.json')]
OURS = {s for s, *_ in BOOKS}
# What the list of books says under a book without a subtitle of its own, as LIST_SUB of tools/pages.py does on the English list
LIST_SUB = {
    'judges': 'Los que juzgaron', 'ruth': 'En los días del juzgar de los jueces', '1-samuel': 'Reinos, primero', '2-samuel': 'Reinos, segundo',
    '1-kings': 'Reinos, tercero', '2-kings': 'Reinos, cuarto', '1-chronicles': 'Asuntos de los días', '2-chronicles': 'Asuntos de los días',
    'ezra': 'En el primer año de Ciro', 'nehemiah': 'Palabras de Nehemías', 'esther': 'En los días de Asuero',
    'job': 'Había un hombre en la tierra de Uz', 'psalms': 'Alabanzas', 'proverbs': 'Proverbios de Salomón',
    'ecclesiastes': 'Palabras del Predicador', 'song-of-songs': 'Que es de Salomón', 'isaiah': 'La visión de Isaías',
    'jeremiah': 'Palabras de Jeremías', 'lamentations': 'Cómo', 'ezekiel': 'Visiones de Dioses', 'daniel': 'En Babel',
    'hosea': 'Toma una mujer de fornicaciones', 'joel': 'Oíd esto, ancianos', 'amos': 'Entre los criadores de ovejas de Tecoa',
    'obadiah': 'La visión de Abdías', 'jonah': 'Levántate, ve a Nínive', 'micah': 'Oíd, pueblos todos', 'nahum': 'La carga de Nínive',
    'habakkuk': 'La carga que vio Habacuc', 'zephaniah': 'El día de Yehvah está cerca', 'haggai': 'Edificad la casa',
    'zechariah': 'Volveos a mí', 'malachi': 'Mi mensajero', 'romans': 'A Romanos', '1-corinthians': 'A Corintios, primera',
    '2-corinthians': 'A Corintios, segunda', 'galatians': 'A Gálatas', 'ephesians': 'A Efesios', 'philippians': 'A Filipenses',
    'colossians': 'A Colosenses', '1-thessalonians': 'A Tesalonicenses, primera', '2-thessalonians': 'A Tesalonicenses, segunda',
    '1-timothy': 'A Timoteo, primera', '2-timothy': 'A Timoteo, segunda', 'titus': 'A Tito', 'philemon': 'A Filemón', 'hebrews': 'A Hebreos',
    'james': 'Carta de Santiago', '1-peter': 'Carta de Pedro, primera', '2-peter': 'Carta de Pedro, segunda',
    '1-john': 'Carta de Juan, primera', '2-john': 'Carta de Juan, segunda', '3-john': 'Carta de Juan, tercera', 'jude': 'Carta de Judas',
    'revelation': 'Revelación de Josué Cristo'}
FOLDER, KEY = 'espanol/', 'spanish/'      # where the pages are; what stands before a book in data-page


def slug(name):
    """A book's folder in the address: its Spanish name in small letters without accents (Génesis -> genesis, 1 Samuel -> 1-samuel)."""
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', name).encode('ascii', 'ignore').decode().lower()).strip('-')


SLUG = {s: slug(es) for s, es in NAMES.items()} | {'song-of-songs': 'cantares'}      # cited as «Cantares 5:2»
esc = pages.esc

def tongue(b):
    """What a book was translated from, after "del"."""
    return 'griego' if b['t'] == 'nt' else 'hebreo y del arameo' if b['s'] in ('ezra', 'daniel') else 'hebreo'


NOTES = ('No es una traducción de Darwin Fish. Las notas numeradas son las suyas, traducidas; las notas con letra son de esta traducción.')
LABEL = ('<div class="claude-label">Traducción al español hecha por Claude a partir del %s, teniendo en cuenta cómo lo tradujo Darwin Fish '
         f'al inglés en <i>God\'s Holy Word</i>. {NOTES}</div>')
# On Claude's 48 books. The verses that Darwin Fish has translated in them himself are named (pages.label() on the English pages)
CLAUDES = ('<div class="claude-label">Traducción al español hecha por Claude a partir del %s, teniendo en cuenta cómo traduce Darwin Fish en '
           '<i>God\'s Holy Word</i> y la versión en inglés de Claude, hecha al mismo estilo. No es una traducción de Darwin Fish%s. '
           'Las notas también son de Claude.</div>')
# On the list, once it has some of those books
MIXED = ('<div class="claude-label">Traducción al español hecha por Claude a partir del hebreo, del arameo y del griego, teniendo en cuenta '
         f'cómo los tradujo Darwin Fish al inglés en <i>God\'s Holy Word</i>. {NOTES} En los libros que él no ha traducido (de 1 Crónicas a '
         'Malaquías y de 1 Corintios a Apocalipsis), Claude tuvo en cuenta además su propia versión en inglés, hecha al mismo estilo, y las notas '
         'son de Claude.</div>')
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
    book_heading = r'Libro \w+'
    # "ver la nota de <Génesis 1:1>": the word "nota" links to that verse's notes
    footnote_word = re.compile(r'\b(notas?)((?:\s+(?:de|en|del versículo|de los versículos|del v\.))?\s+(?:<b>\s*)?(?:(?:[1-3] )?[A-ZÁÉÍÓÚ][a-záéíóúñ]+ )?'
                               r'<a class="ref" href="#([a-z0-9-]+-\d+-\d+)")', re.I)

    def near(self, short, here):
        """A verse of a book that is in Spanish is the Spanish one; any other book is the English page."""
        if re.fullmatch(r'fn-\d+', short): return '#' + short      # a note of this page (numbered() below)
        p = addresses.parts(short.split('~')[0])
        if p and p[0] in OURS:      # in another book of ours the folder has the Spanish name
            to = addresses.near(short, here)
            return to if p[0] == here[0] else re.sub(rf'^((?:\.\./)*){p[0]}/', lambda m: m.group(1) + SLUG[p[0]] + '/', to)
        if not p: raise ValueError(f'not a Scripture address: #{short}')
        return '../' * (len(here) + 1) + addresses.page(short)

    def slug(self, s): return SLUG[s]
    def label(self, b, d, n=None):
        if b['d']: return LABEL % tongue(b)
        his = [v if n is None else f'el versículo {v.split(":")[1]}' for v in d.get('his', []) if n is None or v.split(':')[0] == str(n)]
        return CLAUDES % (tongue(b), f', aunque {pages.listed(his, "y")} sí {"lo" if len(his) == 1 else "los"} tradujo él al inglés' if his else '')
    def notes_title(self, b, n): return f'Notas de {esc(b["n"])} {n} ' + ('(de Darwin Fish, traducidas)' if b['d'] else '(de Claude)')
    def lettered_title(self, b, n): return 'Notas de la traducción al español (de Claude)'

    def correction(self, root, verse, b):
        return (f'<aside class="correction"><p><b>Amamos la corrección</b> '
                f'(<a class="ref" href="{verse}">Proverbios 12:1</a>; véase nuestra '
                f'<a class="nw" href="{root}atc/statement/#:~:text=If%20it%20can%20be%20shown%20from%20the%20Bible">Declaración de fe</a>, en inglés). '
                f'Si&nbsp;algo en esta traducción está mal, <span class="nw">por favor, díganoslo:</span> <a class="nw" href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside>\n')

    def about_chapter(self, b, words):
        what = f'Traducción de Claude del {tongue(b)} al español, que tiene en cuenta '
        if not b['d']: return f'{what}su versión en inglés al estilo de la de Darwin Fish, con notas: {words}'
        return f'{what}la de Darwin Fish al inglés, con sus notas: {words}'

    def about_book(self, b):
        whose = ('la de Darwin Fish al inglés, con sus notas traducidas' if b['d'] else
                 'la versión en inglés de Claude, al estilo de la de Darwin Fish, con notas')
        return (f'{b["n"]} en español: traducción de Claude del {tongue(b)}, que tiene en cuenta {whose}. '
                f'{b["c"]} capítulo{"" if b["c"] == 1 else "s"}. No es una traducción de Darwin Fish.')

    def how(self, b, d): return how(b) if b['d'] else how_claudes(b, d)
    def verses(self, n): return f'{n} v.'


ES = Spanish()


def how(b):
    """The note at the bottom of a book's page (the English ones are tools/how_translated.py)."""
    he = b['t'] == 'ot'
    at = lambda ref: f'<a class="ref" href="#genesis-{ref.replace(":", "-")}~fn">{"" if b["s"] == "genesis" else "Génesis "}{ref}</a>'
    source = ('<li><b>Texto hebreo.</b> El hebreo es el texto de Leningrado, el mismo que se ve junto al español con el botón '
              '<span class="he" lang="he" dir="rtl">א</span>. Darwin Fish tradujo de la Biblia Hebraica Stuttgartensia (BHS), el texto de '
              'Leningrado (WTT) y la edición de Ginsburg del texto masorético de Bomberg/Ben Chayyim; donde su traducción o una nota suya '
              'sigue otra lectura, el español sigue la que él siguió.</li>' if he else
              '<li><b>Texto griego.</b> El griego es el Texto Mayoritario: la edición de Hodges y Farstad (2.ª edición), de la que tradujo '
              'Darwin Fish, y la de Robinson y Pierpont, que es la que se ve junto al español con el botón '
              '<span class="gr" lang="grc">α</span>. Donde las dos difieren, el español sigue la que sigue su inglés.</li>')
    gods = ('<li><b>Los nombres de Dios.</b> <span class="he" lang="he" dir="rtl">אֱלֹהִים</span> (\'elohiym) es un nombre plural y se traduce '
            f'«Dioses», con el verbo en singular como en el hebreo: «Dioses, él creó» ({at("1:1")}). '
            'El nombre personal de Dios, <span class="he" lang="he" dir="rtl">יְהוָה</span>, es «Yehvah» (' + at('2:4') + '). '
            'Los pronombres que se refieren a Dios no llevan mayúscula, como en su traducción.</li>' if he else
            f'<li><b>«Josué»{"" if b["s"] == "romans" else " y «Judá»"}.</b> El nombre del Salvador es «Josué», como “Joshua” en la traducción de Darwin Fish, porque es el mismo '
            f'nombre que el del Josué del Antiguo Testamento{"" if b["s"] == "romans" else "; y el que lo entregó es «Judá»"}. Los pronombres que se refieren a Dios no llevan '
            'mayúscula, como en su traducción.</li>')
    orig = 'hebreo' if he else 'griego'
    return (f'<h2>Cómo se hizo esta traducción</h2>\n'
            f'<p><b>Esta nota es de Claude, no de Darwin Fish.</b></p>\n<ul>\n'
            f'<li><b>Qué es.</b> Claude tradujo {esc(b["n"])} del {orig} al español, teniendo en cuenta en cada lugar las decisiones que Darwin Fish '
            f'tomó en su traducción al inglés: el sentido que da a cada palabra, dónde es más literal que las Biblias conocidas, sus párrafos, sus '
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


def how_claudes(b, d):
    """The same for Claude's books: "intro" of the data, which is "How this rendering was made" in Spanish, with a line on the
    Spanish before it and the line on the verse numbers after it (numbers() of tools/how_translated.py on the English pages)."""
    here = ('<li><b>El español.</b> Donde la versión en inglés no dice lo mismo que el original, el español sigue el original. Las notas son las '
            'de esa versión, traducidas. El español distingue lo que el inglés no puede: «tú» y «vosotros», masculino y femenino; '
            'cada uno sigue al original. Donde una nota cita una Biblia inglesa, se cita una española que diga lo mismo cuando la hay: la Reina-Valera '
            'de 1960 (RV1960), la de 1909 (RV1909) o La Biblia de las Américas (LBLA). Cuando no la hay, quedan las palabras inglesas entre “ ” con su '
            'sentido en español entre corchetes. Las notas con letra (a, b, c), donde las hay, son solo del español.</li>\n')
    start, ul, end = how_translated.marked(d['intro']).rpartition('</ul>')
    start = start.replace('<ul>\n', '<ul>\n' + here, 1)
    return start + (numbers(b, d) if b['t'] == 'ot' else '') + ul + end


def numbers(b, d):
    runs = d['shifted']      # build() counts them in the English data, which has every note
    says = 'y una nota en cada uno de esos versículos dice cómo.'
    if b['s'] == 'psalms':
        more = (f'. En {len(runs)} salmos el texto hebreo cuenta el título como versículo 1, o como versículos 1 y 2; por eso numera de otro modo los '
                f'versículos que siguen, {says}')
    elif runs:
        ref = lambda x: f'<a class="ref" href="#{b["s"]}-{x[0]}-{x[1]}~fn">{x[0]}:{x[1]}</a>'
        s = [f'desde {ref(r[0])} hasta {ref(r[-1])}' for r in runs]
        s = s[0] if len(s) == 1 else ', '.join(s[:-1]) + ' y ' + s[-1]
        more = f'. El texto {"arameo" if b["s"] == "daniel" else "hebreo"} numera de otro modo {s}, {says}'
    else: more = ', y el texto hebreo los numera igual.'
    return f'<li><b>Números de los versículos.</b> Los versículos llevan los números de las Biblias inglesas{more}</li>\n'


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
    row = lambda b: (f'<a class="bk c" href="{SLUG[b["s"]]}/"><span class="n">{esc(b["n"])}</span><em>{esc(b["sub"] or LIST_SUB.get(b["s"], ""))}</em><i></i>'
                     f'<small>Claude · {b["c"]} cap.</small></a>')
    part = lambda t: ''.join(row(b) for b in books if b['t'] == t)
    dl = lambda rows: '<dl>' + ''.join(f'<dt>{a}</dt><dd>{t}</dd>' for a, t in rows) + '</dl>'
    # "dos libros: Génesis y Juan" while they are few, then only how many
    names = [b['n'] for b in books]; n = len(books)
    many = ['', 'un libro', 'dos libros', 'tres libros', 'cuatro libros'][n] if n < 5 else f'{n} libros'
    few = ', '.join(names[:-1]) + (' e ' if names[-1].startswith(('I', 'Hi')) else ' y ') + names[-1] if 1 < n < 5 else names[0] if n == 1 else ''
    legend = f'{n} libros' if n == len(NAMES) else f'Por ahora, {many}' + (f': {few}' if few else '')
    what = few or ('La Biblia' if n == len(NAMES) else f'{n} libros de la Biblia')
    of = lambda t, title: f'<h2 class="t" id="{t}">{title}</h2><div class="blist">{part(t)}</div>' if part(t) else ''
    main = ('\n<div class="read books"><h1 class="book">Español</h1>' + (LABEL % 'hebreo y del griego' if all(b['d'] for b in books) else MIXED)
            + f'<p class="legend"><span>{legend}</span><a href="#notes">Abreviaturas de las notas</a></p></div>\n'
            f'{of("ot", "Antiguo Testamento")}{of("nt", "Nuevo Testamento")}\n'
            '<div class="read about"><h2 class="t" id="notes">Abreviaturas de las notas</h2>\n'
            '<p>Las de Darwin Fish, de sus notas de traducción:</p>\n' + dl(ABBR)
            + '\n<p>Las que añade esta traducción al español:</p>\n' + dl(OURS_ABBR) + '</div>\n')
    return pages.page(FOLDER.rstrip('/'), 'Español', f'{what} en español: traducción de Claude del hebreo, del arameo y del griego, que tiene en cuenta '
                      'la de Darwin Fish al inglés, con sus notas traducidas. No es una traducción de Darwin Fish.', main, ('share.js', 'mine.js'), L=ES)


# What heb_shift.py says of the verses that the Hebrew numbers differently -> Spanish; every form that it writes, in this order
N = r'((?:<span[^>]*>)?\d[\d:-]*(?:</span>)?)'      # 32:1, or <span ...>32:2-33</span>
SAID = [(r'^The Hebrew text ', 'El texto hebreo '), (r'^The Aramaic text ', 'El texto arameo '),
        (rf'numbers {N} through {N} differently: ', r'numera de otro modo desde \1 hasta \2: '),
        (rf'numbers {N} to the end of the book differently: ', r'numera de otro modo desde \1 hasta el final del libro: '),
        (r'numbers this psalm differently: ', 'numera de otro modo este salmo: '),
        # DIVIDED there
        (rf'the last sentence of {N} is ', r'la última oración de \1 es '), (rf'the last two sentences of {N} are ', r'las dos últimas oraciones de \1 son '),
        (rf'{N} is two verses, ', r'\1 son dos versículos, '), (rf'{N} is left out by the Leningrad Codex', r'el Códice de Leningrado omite \1'),
        (rf'{N} is the second half of ', r'\1 es la segunda mitad de '),
        (rf'the title is verse {N}', r'el título es el versículo \1'), (rf'the title is verses {N}', r'el título son los versículos \1'),
        (rf'\bverse {N}', r'el versículo \1'), (rf'\bverses {N}', r'los versículos \1'),
        (r' is ', ' es '), (r' are ', ' son '), (r', and ', ', y '),
        (rf' The numbers agree again at {N}\.', r' Los números vuelven a coincidir en \1.'),
        (re.escape(heb_shift.WHO) + '$', ' (Nota de Claude, según los números hebreos impresos en el libro de Darwin Fish.)')]
ENGLISH = re.compile(r'\b(?:the|this|is|are|and|of|by|verses?|title|numbers|half|begins|text)\b', re.I)


def said(note, where):
    """The one note on a stretch of such verses, in Spanish. docs/app.js reads its first words, "El texto hebreo "."""
    for a, b in SAID: note = re.sub(a, b, note)
    if ENGLISH.search(re.sub(r'<[^>]+>', '', note)): sys.exit(f'{where}: tools/spanish.py does not know how to say this note on the Hebrew verse numbers in Spanish: {note}')
    return note


def this(t, where):
    """What one verse is in the Hebrew, for its popover: "This is 32:10" -> "Este es 32:10"."""
    if not t: return ''
    m = re.fullmatch(r'(?:(This|The title) is (?:the (first|second) half of )?)?(?:(verses?) )?([\d:-]+)( begins here)?', t)
    if not m or bool(m[1]) == bool(m[5]): sys.exit(f'{where}: tools/spanish.py does not know how to say "{t}" in Spanish')
    ref = {'verse': 'el versículo ', 'verses': 'los versículos ', None: ''}[m[3]] + m[4]
    if m[5]: return f'Aquí empieza {ref}'
    if m[2]: return f'Esta es la {"primera" if m[2] == "first" else "segunda"} mitad de {ref}'.replace(' de el ', ' del ')
    many = m[3] == 'verses'
    return (('El título ' if m[1] == 'The title' else 'Estos ' if many else 'Este ') + ('son ' if many else 'es ') + ref)


def shift(d, b):
    """The one note on each stretch of verses that the Hebrew numbers differently (tools/heb_shift.py), as the English pages
    have it, in Spanish. The Spanish data keeps a note for each verse, like the English data."""
    en = json.load(open(f'{D}/data/{b["s"]}.json', encoding='utf-8'))
    d['shifted'] = heb_shift.stretches(en) if b['t'] == 'ot' else []
    if b['t'] == 'ot': heb_shift.shared(en, b['d'])
    for ch, e in zip(d['chapters'], en['chapters']):
        if not e.get('shift'): continue
        where = f'{b["s"]} {ch["n"]}'
        first, here = e['shift']
        ids = [n for n, _ in ch['notes'] if heb_shift.FIRST < n < heb_shift.LAST]
        if not ids or ids[0] != first: sys.exit(f'{where}: the notes on the Hebrew verse numbers are not those of the English')
        note = said(dict(map(tuple, e['notes']))[first], where)
        def one(k):
            return f'{k.group(2)}{first}{k.group(4)}{first}{k.group(5)}' if k.group(3) and int(k.group(3)) in ids else k.group(0)
        for box, k in heb_shift.pieces(ch): box[k] = heb_shift.VERSE_OR_MARK.sub(one, box[k])
        ch['notes'] = [[n, note if n == first else h] for n, h in ch['notes'] if n not in ids[1:]]
        ch['shift'] = first, {v: this(t, where) for v, t in here.items()}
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
    for s, es, t, his, c in BOOKS:
        b = {'s': s, 'n': es, 't': t, 'd': his, 'c': c}
        d = numbered(shift(json.load(open(f'{D}/data/spanish/{s}.json', encoding='utf-8')), b), s)
        assert d['name'] == es and [x['n'] for x in d['chapters']] == list(range(1, c + 1)), s
        if not his and not d.get('intro'): sys.exit(f'{s}: docs/data/spanish/{s}.json has no "intro"')
        b['sub'] = d['sub'][0] if d.get('sub') else ''
        books.append(b); data[s] = d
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
