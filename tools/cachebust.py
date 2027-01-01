# Give every page's local .css/.js links a ?v=<md5> of the file, so browsers fetch a changed stylesheet or script
# instead of a cached one. Safe to run again (only changes pages whose files changed).
import glob, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heb_tidy
print("Darwin's footnote Hebrew tidied:", heb_tidy.apply_all())
import pages
print('Scripture pages written:', pages.build())
import spanish
print('Spanish pages written:', spanish.build())
import tracts
print('tract designs written:', tracts.apply_all())
import empty_quotes
import exact
print('pages with empty quote boxes removed:', empty_quotes.apply_all())
import end_rules
print('pages with empty ruled lines at the end removed:', end_rules.apply_all())
import correction
print('pages with correction note updated:', correction.apply_all())
import addresses
print('pages with Scripture links updated:', addresses.apply_all())
import trackbacks
print('pages with trackbacks updated:', trackbacks.apply_all())
import byline_link
print('bylines linked to the original article:', byline_link.apply_all())
import checked_note
print('articles with the note "checked and edited by Daniel and Darwin":', checked_note.apply_all())
import byline_parts
print('bylines split into parts:', byline_parts.apply_all())
import updated_date
print('pages with updated date changed:', updated_date.apply_all())
import sections
print("pages with section headings marked:", sections.apply_all())
import same_chapter
print('pages with "verse n" for a reference to the chapter just named:', same_chapter.apply_all())
import scripture_bold
print('pages with quoted Scripture made bold:', scripture_bold.apply_all())
import hostmove
print('pages with host redirect updated:', hostmove.apply_all())
import home_icon
print('pages with the icon added:', home_icon.apply_all())
import minebox
print('pages with My Notes script added:', minebox.apply_all())
import searchbox
print('pages with the header updated:', searchbox.apply_all())
import search_index
import play_clips
print('quotes with a play button:', play_clips.apply_all())
import orig
print('Hebrew and Greek beside the English:', orig.apply_all())
import orig_words
print('how each Hebrew and Greek word is translated (the word box):', orig_words.main())
import spanish_orig
print('Spanish words matched to the Hebrew and Greek:', spanish_orig.check())
print('how the Spanish books translate each Hebrew and Greek word (the word box):', spanish_orig.count())
print('the word box\'s form descriptions in Spanish:', spanish_orig.forms())
import page_buttons
print('pages with the button row updated:', page_buttons.apply_all())
print('search data (verses, articles):', search_index.build())
print('closest-in-meaning search:', search_index.behind())
import newest
print('articles new to the Articles list:', newest.apply())
import changes
print('checked and edited articles that say something else since (the next article on what has changed tells it):', ', '.join(changes.keep()) or 'none')
print('articles on what has changed that have come out:', changes.build())
import feed
print('entries in the RSS file:', feed.build(), '· pages that name it:', feed.link_all())
import ai_files
print('files for AI written:', ai_files.build())
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs')
D = os.path.normpath(D)
cache = {}
def ver(path):
    if path not in cache:
        cache[path] = hashlib.md5(open(path, 'rb').read()).hexdigest()[:8] if os.path.isfile(path) else None
    return cache[path]
n = 0
for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
    s = open(page, encoding='utf-8').read()
    def r(m):
        url = m.group(2)
        if '://' in url or url.startswith(('data:', '//')): return m.group(0)
        base = url.split('?')[0]
        v = ver(os.path.normpath(os.path.join(os.path.dirname(page), base)))
        return m.group(0) if not v else f'{m.group(1)}{base}?v={v}"'
    t = re.sub(r'((?:href|src)=")([^"]+\.(?:css|js)(?:\?v=[0-9a-f]*)?)"', r, s)
    if t != s:
        open(page, 'w', encoding='utf-8').write(t); n += 1
print('pages updated:', n)
import sitemap
print('pages in the sitemap:', sitemap.build())
import link_previews
print('link previews:', link_previews.reminder())
