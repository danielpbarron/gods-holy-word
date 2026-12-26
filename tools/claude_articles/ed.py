import re, json
from bs4 import BeautifulSoup, NavigableString
E='/mnt/project-files/darwin-editions/html'
SLUG={'Genesis':'genesis','Exodus':'exodus','Matthew':'matthew','Mark':'mark','Luke':'luke','John':'john','Acts':'acts','Romans':'romans','Leviticus':'leviticus','Deuteronomy':'deuteronomy','1 Samuel':'1-samuel','Ruth':'ruth','Numbers':'numbers','Joshua':'joshua','Judges':'judges','2 Samuel':'2-samuel','1 Kings':'1-kings','2 Kings':'2-kings'}
_c={}
def doc(slug):
    if slug not in _c: _c[slug]=open(f'{E}/{slug}.html',encoding='utf-8').read()
    return _c[slug]
def passage(book, ch, v1, v2=None):
    """Darwin's text of book ch:v1-v2 (html, verse markers removed, footnote markers kept as data-n) + its notes"""
    v2=v2 or v1; s=doc(SLUG[book])
    a=s.find(f'id="v{ch}-{v1}"'); a=s.rfind('<span',0,a)
    b=s.find(f'id="v{ch}-{v2+1}"')
    if b<0: b=s.find('<ol class="notes"',s.find(f'id="v{ch}-{v2}"'))   # up to the chapter's end, also when it takes several paragraphs
    else: b=s.rfind('<span',0,b)
    frag=s[a:b]
    soup=BeautifulSoup(frag,'html.parser')
    for v in soup.select('span.v'): v.decompose()
    for p in soup.find_all('p'): p.insert_before(' '); p.unwrap()   # a new page or paragraph must not run two words together
    notes=[]
    for sup in soup.find_all('sup'):
        a_=sup.find('a'); n=re.sub(r'\D','',a_.get('href','') if a_ else sup.get_text())
        notes.append(n)
    return soup, notes
def note(book, n):
    s=doc(SLUG[book]); soup=BeautifulSoup(s[s.find(f'<li id="fn{n}"'):s.find('</li>',s.find(f'<li id="fn{n}"'))+5],'html.parser')
    li=soup.find('li')
    for x in li.select('a.back'): x.decompose()
    # links to verses in the same book are written "#v37-7" in the editions; give them the book (Daniel 2026-12-18)
    for x in li.find_all('a', href=True):
        m=re.match(r'^#v(\d+)-(\d+)$', x['href'])
        if m: x['href']=f'https://www.biblegateway.com/passage/?search={book.replace(" ","+")}+{m.group(1)}%3A{m.group(2)}&version=NKJV'
    return li
if __name__=='__main__':
    s,n=passage('John',8,58); print(s, n)
    s,n=passage('Exodus',20,3,5); print(str(s)[:600], n); print(str(note('Exodus',n[1]))[:400])
