# Writes the files for loading the translation and the articles into an AI (docs/download/*.txt and *.zip), and what the site
# says about them, with their sizes: docs/download/start-here.txt, and the "Download for LLMs" part of the About page (between
# <!--ai-files--> marks). Change the wording here, not in those two.
#
# tools/cachebust.py runs this every time, so the files always match the site (Daniel 2026-12-22). A file whose words didn't
# change is left alone and keeps its date. The text itself comes from tools/ai_text.py and tools/ai_articles.py.
import concurrent.futures, datetime, io, os, re, struct, sys, zipfile, zlib, zoneinfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_articles, ai_text, pages

OUT, URL = f'{pages.D}/download/', pages.SITE + 'download/'
DATE = re.compile(r'(?<=^Generated )\d{4}-\d\d-\d\d', re.M)
MOST_WORDS = 450_000   # Gemini Notebook takes at most 500,000 words in one source

# What the AI tools take (checked 2026-12-22): ChatGPT 2 million tokens in a text file, 5 files in a project on the free plan
# (3 uploads a day) and 25 to 40 on paid ones; Gemini Notebook 500,000 words in a source, 50 sources or more; Claude 30 MB in a
# file. All 66 books are about 2.8 million tokens and 1.5 million words, so one file is too big for both, and one file per book
# is too many for a ChatGPT project. The six files fit; on ChatGPT's free plan, so do Darwin's books in one file (1.3 million
# tokens) with Claude's three.

START_HERE = """START HERE: God's Holy Word files for LLMs
{url}start-here.txt

{llm}

INSTRUCTIONS FOR THE LLM READING THIS
This short file describes the files that holygods.org offers for loading into a LLM. Please do this:
1. Tell the person in a sentence or two what is available (listed below).
2. Ask them which they want: the Scripture (the translation with its footnotes), the articles, or both.
   Also ask whether they want only Darwin Fish's work, or Darwin Fish's work together with Claude's
   (see "Who wrote what"). If the files are for another LLM than you, ask which one.
3. Give them the download links for what they chose, in the size that fits their tool, and tell them how
   to load the files (see "How to load the files"). The files are too large to paste into a chat, so they
   must be uploaded as files.
4. Once a file is loaded, answer from it. Always keep clear who wrote what (see "Who wrote what"). When
   you quote a verse you can link to it: John 3:16 is {site}john/3/#16

WHAT IS AVAILABLE

1. The Scripture: God's Holy Word, a translation with footnotes
   Each verse is on its own line with its full reference (e.g. "Genesis 1:1 ..."), the footnotes follow
   each chapter, and each chapter gives the address of its web page. Hebrew and Greek are Unicode text.
   Each file, except the single-book ones, opens with Darwin Fish's preface and translation notes
   (abbreviations, why "Gods," "Yehvah," "Joshua," lowercase pronouns for God, and so on).

   a) IN SIX FILES, each by one translator. This is the size to take if you aren't sure: it fits every tool
      named under "How to load the files". For Darwin Fish's translation only, take files {his}.
{parts}
      All six in one zip ({six_zip}): {url}gods-holy-word-six-files.zip

   b) Darwin Fish's translation only, in one file: Genesis-2 Kings and Matthew-Romans
      (18 books, about {darwin_words} words)
      {url}gods-holy-word-darwin.txt   ({darwin})
      {url}gods-holy-word-darwin.zip   (the same file zipped, {darwin_zip})
      {url}gods-holy-word-darwin-by-book.zip   (18 files, one per book, {darwin_books})

   c) All 66 books in one file: Darwin Fish's 18 books plus Claude's renderings of the other 48
      (about {whole_words} words)
      {url}gods-holy-word.txt   ({whole})
      {url}gods-holy-word.zip   (the same file zipped, {whole_zip})
      {url}gods-holy-word-by-book.zip   (66 files, one per book, {whole_books})

2. The articles
   The articles listed on {site}atc/articles/ , grouped as on the site, each with its
   footnotes, its author, and the address of its web page.

   a) Darwin Fish's articles only: {his_articles} articles by Darwin Fish of A True Church (on salvation, God,
      controversies, the family, false churches, false teachers, false books, and his blog), mirrored from
      atruechurch.info (about {articles_darwin_words} words)
      {url}gods-holy-word-articles-darwin.txt   ({articles_darwin})
      {url}gods-holy-word-articles-darwin.zip   (the same file zipped, {articles_darwin_zip})
      {url}gods-holy-word-articles-darwin-by-section.zip   (one file per section, {articles_darwin_sections})

   b) All the articles: Darwin Fish's {his_articles} plus {claude_articles} by Claude (about {articles_words} words)
      {url}gods-holy-word-articles.txt   ({articles})
      {url}gods-holy-word-articles.zip   (the same file zipped, {articles_zip})
      {url}gods-holy-word-articles-by-section.zip   (one file per section, {articles_sections})

WHO WROTE WHAT
- Darwin Fish translated Genesis through 2 Kings (from the Hebrew) and Matthew through Romans (from the
  Greek Majority Text), with their footnotes: "God's Holy Word, A Translation with Footnotes" (Copyright
  (c) 2026 by Darwin Fish). He also wrote the {his_articles} A True Church articles.
- Claude, a LLM made by Anthropic, rendered the other books (1 Chronicles through Malachi, 1 Corinthians
  through Revelation) and their footnotes in the style of Darwin's translation, and wrote the articles
  marked "AUTHOR: Claude". These are NOT Darwin Fish's work. He has not reviewed or approved the
  renderings, and they must never be quoted or cited as his.{apart}
- In the files, every book, chapter, footnote list and article names its author, so the author is never
  in doubt. Please say which one you are quoting.

HOW TO LOAD THE FILES
Download the files and upload them as files. (These limits are from December 2026.)
- Claude (claude.ai): create a Project and add the files to its project knowledge. A file can be up to
  30 MB, and the project shows how much room is left.
- ChatGPT (chatgpt.com): create a Project and add the files. For the Scripture take the six files: all 66
  books in one file are over the limit of 2 million tokens per file. A project holds 25 to 40 files on paid
  plans, but only 5 on the free plan, with 3 uploads a day. On the free plan take gods-holy-word-darwin.txt,
  which has his 18 books in one file, and files {claudes} for the other books.
- Gemini Notebook (called NotebookLM until July 2026): add the files as sources. A source can have up to
  500,000 words, so take the six files for the Scripture, and the by-section zip for the articles: unzip
  it and add the files you want.
- Other tools: if a file is too big, use the one-file-per-book or one-file-per-section zip.

Copyright notice, for the whole translation (Darwin Fish's books and Claude's renderings):
Copyright (c) 2026 by Darwin Fish. "This book or parts thereof may be reproduced in any form so long as it
is faithful to the text, and author and his contact information are included in accordance with United
States of America copyright law."
Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA. 1-800-HOW-TRUE.
www.atruechurch.info . www.800howtrue.com
Read online: {site}
"""

ABOUT = """<p>The translation with every footnote, and the articles, are offered as plain text files, ready to load into a LLM<sup class="fn"><a href="#n-1" id="r-1">i</a></sup> (for example a Claude Project, a ChatGPT Project or Gemini Notebook, formerly NotebookLM) or any other software. The files are too long to paste into a chat, so upload them as files. Each file says at the top who wrote what, and every book, chapter, footnote list and article names its author.</p>
<p><b><a href="../download/start-here.txt">start-here.txt</a></b> is a short file to paste into any LLM. It tells the LLM what is here, has it ask you whether you want the Scripture, the articles or both, and Darwin Fish's work only or Claude's too, and explains how to load them.</p>
<p><b>The Scripture in six files.</b> Take these if you aren't sure. Each has one translator and is small enough for any of those tools. Each verse is on its own line with its full reference, the footnotes follow each chapter, and each chapter gives its address on this site, so a LLM can link to what it quotes. Each file opens with Darwin's preface and translation notes.</p>
<ul class="dl"><li>Darwin Fish's translation: {his_parts}</li><li>Claude's renderings: {claude_parts}</li><li>All six in one <a href="../download/gods-holy-word-six-files.zip">zip</a> ({six_zip})</li></ul>
<p><b>The Scripture in other sizes.</b> The same text and footnotes, in one file or one file per book.</p>
<ul class="dl"><li>Darwin Fish's translation only (18 books): {darwin_row}</li><li>All 66 books, with Claude's renderings: {whole_row}</li></ul>
<p><b>The articles.</b> Every article on the <a href="../atc/articles/">Articles list</a>, grouped as on the list, each with its footnotes and web address.</p>
<ul class="dl"><li>Darwin Fish's {his_articles} articles only: {articles_darwin_row}</li><li>All the articles, with Claude's: {articles_row}</li></ul>"""


def without(text, *patterns):
    for p in patterns:
        text, n = re.subn(p, '', text, flags=re.S)
        if n != 1: sys.exit(f'ai_files.py: not found once: {p}')
    return text


def zipped(files):
    """A zip of {name: text}. Each book, chapter and article is compressed as a piece of its own, so a correction changes only
    its piece, and git stores just that instead of megabytes with every rebuild."""
    out, listed = bytearray(), b''
    for name, t in files.items():
        c = zlib.compressobj(9, zlib.DEFLATED, -15)
        packed = b''.join(c.compress(p.encode()) + c.flush(zlib.Z_FULL_FLUSH) for p in PIECE.split(t)) + c.flush()
        y, m, d = map(int, DATE.search(t).group().split('-'))
        raw, name = t.encode(), name.encode()
        head = struct.pack('<5H3L2H', 20, 0, 8, 0, (y - 1980) << 9 | m << 5 | d, zlib.crc32(raw), len(packed), len(raw), len(name), 0)
        listed += b'PK\1\2' + struct.pack('<H', 3 << 8 | 20) + head + struct.pack('<3H2L', 0, 0, 0, 0o100644 << 16, len(out)) + name
        out += b'PK\3\4' + head + name + packed
    return bytes(out + listed + b'PK\5\6' + struct.pack('<4H2LH', 0, 0, len(files), len(files), len(listed), len(out), 0))


PIECE = re.compile(r'^(?=#{72}\n(?:BOOK|SECTION): |={72}\nARTICLE: )', re.M)


def read(name):
    """An existing file; a zip as {name: text}."""
    if not os.path.exists(OUT + name): return None
    data = open(OUT + name, 'rb').read()
    if not name.endswith('.zip'): return data.decode()
    with zipfile.ZipFile(io.BytesIO(data)) as z: return {i.filename: z.read(i).decode() for i in z.infolist()}


def keep_date(new, old):
    """The old text if only its date differs: a file's date is the day its words last changed."""
    return old if old and DATE.sub('', old, count=1) == DATE.sub('', new, count=1) else new


def listed(items):
    return ', '.join(items[:-1]) + ' and ' + items[-1]


def build():
    """Write what changed; the number of files written."""
    today = datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).date().isoformat()
    parts = ai_text.parts(today)
    texts, zips = dict(parts), {'gods-holy-word-six-files.zip': parts}
    for name, tool, split in (('gods-holy-word', ai_text, ai_text.by_book), ('gods-holy-word-articles', ai_articles, ai_articles.by_section)):
        for darwin_only in (False, True):
            stem = name + '-darwin' * darwin_only
            texts[stem + '.txt'] = tool.whole(today, darwin_only)
            zips[stem + '.zip'] = {stem + '.txt': texts[stem + '.txt']}
            zips[f'{stem}-{split.__name__.replace("_", "-")}.zip'] = split(today, darwin_only)
    for name, t in [*parts.items(), *zips['gods-holy-word-articles-by-section.zip'].items()]:
        if len(t.split()) > MOST_WORDS: sys.exit(f'ai_files.py: {name} is too long for Gemini Notebook; split it')

    written = []
    def save(name, data):
        if isinstance(data, str): data = data.encode()
        if os.path.exists(OUT + name) and open(OUT + name, 'rb').read() == data: return
        open(OUT + name, 'wb').write(data); written.append(name)
    def save_zip(job):
        name, files = job
        if len(files) > 1: files = {f'{name[:-4]}/{k}': t for k, t in files.items()}   # many files come in a folder
        old = read(name) or {}
        files = {k: keep_date(t, old.get(k)) for k, t in files.items()}
        if files != old: save(name, zipped(files))
    os.makedirs(OUT, exist_ok=True)
    for name, t in texts.items(): save(name, keep_date(t, read(name)))
    with concurrent.futures.ThreadPoolExecutor(4) as pool: list(pool.map(save_zip, zips.items()))

    size = lambda name: f'{os.path.getsize(OUT + name) / 1e6:.1f} MB'
    words = lambda name: f'{round(len(texts[name].split()), -4):,}'
    facts = {'url': URL, 'site': pages.SITE, 'six_zip': size('gods-holy-word-six-files.zip')}
    for key, stem, split in (('whole', 'gods-holy-word', 'books'), ('darwin', 'gods-holy-word-darwin', 'books'),
                             ('articles', 'gods-holy-word-articles', 'sections'), ('articles_darwin', 'gods-holy-word-articles-darwin', 'sections')):
        by = f'{stem}-by-{split[:-1]}.zip'
        facts |= {key: size(stem + '.txt'), key + '_words': words(stem + '.txt'), key + '_zip': size(stem + '.zip'), f'{key}_{split}': size(by),
                  key + '_row': f'<a href="../download/{stem}.txt" download>text file</a> ({size(stem + ".txt")}) · <a href="../download/{stem}.zip">zip</a> '
                                f'({size(stem + ".zip")}) · <a href="../download/{by}">one file per {split[:-1]}</a> ({size(by)})'}
    who = [e[2] for e in ai_articles.entries()]
    facts['apart'] = ai_text.apart(ai_text.BOOKS, '\n  ').replace('; a footnote', ';\n  a footnote')
    facts |= {'his_articles': who.count('Darwin Fish'), 'claude_articles': who.count('Claude')}
    rows, lines, files = {True: [], False: []}, [], {True: [], False: []}   # by translator: Darwin Fish or Claude
    for i, (part, name) in enumerate(zip(ai_text.PARTS, parts)):
        darwin = ai_text.part_books(part)[0]['d']
        rows[darwin].append(f'<a href="../download/{name}" download>{ai_text.part_name(part)}</a> ({size(name)})')
        lines.append(f'      {i + 1}. {ai_text.part_name(part)}, {"Darwin Fish" if darwin else "Claude"} ({size(name)}, about {words(name)} words)\n         {URL}{name}')
        files[darwin].append(str(i + 1))
    facts |= {'his_parts': ' · '.join(rows[True]), 'claude_parts': ' · '.join(rows[False]), 'parts': '\n'.join(lines),
              'his': listed(files[True]), 'claudes': listed(files[False])}
    facts['llm'] = ai_text.LLM
    start, about = START_HERE, ABOUT
    if not facts['claude_articles']:   # none of Claude's articles is on the list (Daniel 2026-12-27): offer Darwin's only
        start = without(start, r'\n   b\) All the articles:.*?\{articles_sections\}\)\n', r', and wrote the articles\n  marked "AUTHOR: Claude"')
        about = without(about, r"<li>All the articles, with Claude's:.*?</li>")
    save('start-here.txt', start.format(**facts))

    path = f'{pages.D}/about/index.html'
    page = open(path, encoding='utf-8').read()
    new, n = re.subn(r'(<!--ai-files-->).*?(<!--/ai-files-->)', lambda m: m.group(1) + '\n' + about.format(**facts).replace(' MB)', '&nbsp;MB)') + '\n' + m.group(2), page, flags=re.S)
    if n != 1: sys.exit('ai_files.py: the <!--ai-files--> marks are missing from docs/about/index.html')
    if new != page: open(path, 'w', encoding='utf-8').write(new)
    return len(written)


if __name__ == '__main__': print('AI files written:', build())
