"""Writes the twelve tract pages, docs/tract/<name>/ (Daniel 2026-12-26), from the words of docs/atc/tract/index.html, and stops
if a page's words differ from it. Run by tools/cachebust.py; when the tract changes, change docs/atc/tract/ only.
The list page docs/tract/index.html is written by hand. The QR codes and pictures on it: tools/tract_pictures.py.
The addresses are in QR codes people have saved: never change them."""
import json, math, os, re, random, sys
import hostmove
from bs4 import BeautifulSoup, NavigableString
D=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs'))
SRC=D+'/atc/tract/index.html'
# The article, or section of one, that each statement leads to (addresses under docs/)
A='atc/'
TOPIC={
 'JESUS KILLS!':'lordkills/',
 'repent-before-its-too-late':'whatmustido/#v-the-answer',
 'jesus-god-is-to-be-feared':'fearofgod/',
 'jesus-hates-people':'godhateseveryone/',
 'jesus-loves-people':'godislove/',
 'jesus-is-angry':'fathersloveletter/#ii-not-an-angry-god',
 'hell-is-eternal':'hell/#hell-is-eternal',
 'most-people-go-to-hell':'hell/#iii-the-people',
 'he-who-sins-is-of-the-devil':'whatmustido/#iii-true-salvation',
 'all-will-be-judged-by-works':'statement/#vi-judgment',
 'love-the-truth-to-be-saved':'savednot/#i-the-broad-way',
 'salvation-is-apart-from-works':'notbyworks/',
 'works-must-be-present':'whatmustido/#i-true-faith',
 'all-scripture-is-to-be-believed':'stand2/#viii-the-fundamentals-or-essentials',
 'believers-agree-on-all-doctrine':'unity/',
 'true-believers-judge':'judging/',
 'true-believers-hate':'fearofgod/#vi-true-fear-hates',
 'true-believers-love':'stevenanderson/#ii-teaches-christians-who-do-not-love-god-still-go-to-heaven',
 'believers-pray-against-people':'wolf/',
 'believers-contend-i-e-fight':'unity/',
 'suicide-hell':'suicide/',
 'christmas-is-a-lie':'christmas/',
 'most-debt-is-ungodly':'debt/',
 'self-love-self-esteem-is-no-virtue':'stanley/#v-a-lover-of-himself',
 'god-jesus-hates-divorce':'divorce/#viii-god-hates-divorce',
 'men-do-not-seek-god':'franklingraham/#i-the-false-gospel-of-the-void',
 'women-are-to-be-silent-in-church':'women/#submission-in-the-church',
 'false-teachers-are-in-church':'falseteachers/',
 'jesus-creates-evil':'letusreason/#vii-the-origin-of-evil',
 'jesus-causes-people-to-sin':'macwars/#i-the-cause-of-evil',
 'eternal-security-yes-no':'security/',
 'fire-breathing-dragons':'leviathan/#iv-his-fire',
 'jesus-kills-babies':'lordkills/',
 'god-creates-people-for-hell':'howcanagodoflovesendpeopletohell/',
 'god-creates-people-for-heaven':'calvinarmin/#ii-unconditional-election-or-conditional-election-john-calvi',
 'jesus-deceives-people':'deception/',
 'jesus-mocks-people':'deception/#i-via-satan',
 'the-lord-is-a-man':'lordisaman/',
 'the-lord-is-not-a-man':'lordisaman/#iv-but-god-is-not-a-man',
 'god-is-plural':'heisholygods/#i-various-testimonies',
 'spirit-of-god-is-seven-spirits':'sevenspirits/',
 'he-is-holy-gods':'heisholygods/',
 'god-is-one-in-plural-unity':'heisholygods/#vi-all-the-fullness',
 'there-is-only-one-god':'mormonism/#ii-polytheism-from-corruption',
 'jerusalem-is-god':'jerusalemisgod/',
 'jesus-is-god':'jw/#i-jehovah',
 'jesus-is-the-word-of-god':'stand1/#iii-christ-is-the-word',
 'jesus-died-for-all-men':'calvinarmin/#iii-limited-atonement-or-unlimited-atonement-iii',
 'jesus-was-virgin-born-twice':'twovirginbirths/',
 'true-pastors-expose-false-teachers':'falseteachers/#v-silence',
 'beware':'articles/#false-teachers',
}
# The article about each false teacher named under BEWARE (Daniel 2026-12-26). Chuck Swindoll, TBN and CBN have none.
TEACHERS={'James Dobson':'dobson/','John MacArthur':'macarthur/','Greg Laurie':'laurie/','Billy Graham':'graham/','Dave Hunt':'davehunt/',
 'Charles Stanley':'stanley/','Pat Robertson':'patrobertson/','Chuck Smith':'smith1/','Miles McPherson':'miles/','Paul Washer':'paulwasher/',
 'Fred Phelps':'godhatesphelps/','Steven Anderson':'stevenanderson/','John Hagee':'hagee/','T.D. Jakes':'jakes/','Tony Evans':'evans/',
 'David Jeremiah':'drjeremiah/','Jack Hayford':'hayford/','David Cloud':'cloud/','J. Vernon McGee':'mcgee/','Ray Comfort':'raycomfort/',
 'Les Feldick':'feldick/','Joel Osteen':'joelosteen/','Hank Hanegraaff':'hank/','Paul Chappell':'chappell/','Rick Warren':'rickwarren/',
 'Charles <b>Spurgeon</b>':'spurgeon/','Early Church Fathers':'earlychurchfathers/',
 'Chuck Swindoll':'../claude/swindoll/','TBN':'../claude/tbn/','CBN':'../claude/cbn/'}   # written by Claude
def topic(key,html): return f'<a class="h" href="../../{A}{TOPIC[key]}">{html}</a>'
def problems():
    """Statements without an article, and links whose page or place on the page is gone."""
    bad=[]; ids={}
    def has(path,frag):
        f=os.path.join(D,path,'index.html') if path.endswith('/') else os.path.join(D,path)
        if not os.path.isfile(f): return False
        if f not in ids: ids[f]=set(re.findall(r'\bid="([^"]+)"',open(f,encoding='utf8').read()))
        return not frag or frag in ids[f]
    links={a['href'][6:] for a in body.select('a') if a['href'].startswith('../../')}|{A+x for x in [*TOPIC.values(),*TEACHERS.values()]}
    for l in sorted(links):
        if ':~:' in l: continue
        p,_,fr=l.partition('#')
        if not has(p,fr): bad.append(l)
    return bad
soup=BeautifulSoup(open(SRC,encoding='utf8'),'html.parser'); body=soup.select_one('.body.tract')
for t in list(body.find_all(string=re.compile(r'\. \.'))):   # keep the dots of an ellipsis together
    x=str(t)
    while '. .' in x: x=x.replace('. .','.\u00a0.')
    t.replace_with(NavigableString(x.replace(' .\u00a0','\u00a0.\u00a0')))
for a in soup.select('.body.tract a'): a.attrs.pop('class',None)
for bq in body.select('blockquote'):            # what follows the line break is the reference
    p=bq.p; br=p.find('br',recursive=False)
    if br:
        rest=list(br.next_siblings); s=soup.new_tag('span',attrs={'class':'cite'}); br.replace_with(s)
        for r in rest: s.append(r.extract())
els=[e for e in body.children if getattr(e,'name',None)]
cover=[str(e) for e in els[:2]]
panels=[[]]
for e in els[2:]:
    if e.name=='hr': panels.append([]); continue
    if e.name=='h2': panels[-1].append({'id':e['id'],'t':e.decode_contents(),'txt':e.get_text(),'b':[]}); continue
    k = 'big' in e.get('class',[]) or e.name=='ul' or (not panels[-1]) or "= Joshua" in e.get_text()
    if k and not (e.name=='p' and 'atruechurch' in e.get_text()):
        if not(e.name=='p' and "= Joshua" in e.get_text() and panels[-1][-1]['t'] is None): panels[-1].append({'id':None,'t':None,'txt':'','b':[]})
    panels[-1][-1]['b'].append(str(e))
for p in panels:
    for s in p: s['b']='\n'.join(s['b'])
for name,to in TEACHERS.items():
    b=panels[-1][-1]['b']
    if b.count(name)!=1: sys.exit(f'tools/tracts.py: {name} is not in the tract once')
    panels[-1][-1]['b']=b.replace(name,f'<a class="who" href="../../{(A+to).replace(A+"../","")}">{name}</a>')
aside=soup.select_one('aside.correction p').decode_contents()
foot='<footer><p>'+aside+'</p><p>A True Church · <a href="../../atc/TRACT.pdf">The printed tract (PDF)</a></p></footer>'
H1='<h1>'+topic('JESUS KILLS!','<span>JESUS</span> <span>KILLS!</span>')+'</h1>'
SOURCE_WORDS=re.sub(r'\s+','',soup.h1.get_text()+body.get_text())

WRITTEN=0
def page(name,fonts,css,html,scheme='only light',js=''):
    global WRITTEN
    doc=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JESUS KILLS! · A True Church · God's Holy Word</title>
<meta name="description" content="“I will kill her children with death” Rev. 2:23">
<link rel="icon" href="data:,">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:{scheme}}}*{{box-sizing:border-box;min-width:0}}html{{-webkit-text-size-adjust:100%}}
body,h1,h2,p,blockquote,ul{{margin:0;padding:0}}a{{color:inherit;text-decoration-thickness:1px;text-underline-offset:3px}}
h1 span{{display:block}}.h,.who{{text-decoration:none}}.b p .who{{color:inherit}}.cite{{display:block}}[lang=he]{{font-size:1.3em}}
{css}
</style></head><body>
{html}
{js}</body></html>'''
    d=BeautifulSoup(doc,'html.parser')
    for x in d.select('footer,[data-extra],script,style,title'): x.decompose()
    got=re.sub(r'\s+','',d.body.get_text())
    if got!=SOURCE_WORDS: sys.exit(f'tools/tracts.py: the words of {name} differ from docs/atc/tract/')
    f=f'{D}/tract/{name}/index.html'; os.makedirs(os.path.dirname(f),exist_ok=True)
    doc=hostmove.add(doc)
    old=open(f,encoding='utf8').read() if os.path.isfile(f) else ''
    for block in re.findall(r'<!--(?:lp|tb)-->.*?<!--/(?:lp|tb)-->\n?',old,re.S): doc=doc.replace('</head>',block+'</head>',1)  # keep the preview tags
    if doc!=old: open(f,'w',encoding='utf8').write(doc); WRITTEN+=1
def sec(s,cls='',tag='section',head=None):
    i=f' id="{s["id"]}"' if s['id'] else ''
    h=head if head is not None else (f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else '')
    return f'<{tag} class="{cls}{"" if s["t"] else " plain"}"{i}>{h}<div class="b">{s["b"]}</div></{tag}>'

# ---------- 1 poster: every heading set line by line to fill the width
# widths of Anton's letters, thousandths of the type size
ANTON={" ": 234, "!": 229, "\"": 429, "#": 546, "$": 462, "%": 1057, "&": 520, "'": 214, "(": 291, ")": 291, "*": 452, "+": 355, ",": 236, "-": 311, ".": 229, "/": 405, "0": 494, "1": 331, "2": 494, "3": 494, "4": 494, "5": 494, "6": 494, "7": 494, "8": 494, "9": 494, ":": 242, ";": 245, "<": 321, "=": 311, ">": 321, "?": 492, "@": 864, "A": 485, "B": 479, "C": 474, "D": 493, "E": 412, "F": 399, "G": 485, "H": 499, "I": 227, "J": 466, "K": 472, "L": 397, "M": 746, "N": 498, "O": 486, "P": 472, "Q": 494, "R": 477, "S": 461, "T": 396, "U": 474, "V": 469, "W": 712, "X": 484, "Y": 446, "Z": 410, "[": 318, "\\": 405, "]": 318, "^": 474, "_": 365, "`": 317, "a": 483, "b": 501, "c": 491, "d": 498, "e": 488, "f": 280, "g": 504, "h": 505, "i": 243, "j": 263, "k": 491, "l": 248, "m": 758, "n": 499, "o": 497, "p": 501, "q": 498, "r": 347, "s": 475, "t": 305, "u": 499, "v": 461, "w": 696, "x": 459, "y": 461, "z": 386, "{": 340, "|": 216, "}": 340, "~": 493, "“": 464, "”": 463, "’": 232}
wide=lambda x: sum(ANTON.get(c,500) for c in x)/1000
def fit(key,html):
    t=BeautifulSoup(html,'html.parser').get_text(); w=t.split(); n=len(w); best=None
    for m in range(1<<(n-1)):
        L=[[w[0]]]
        for i in range(1,n):
            if m>>(i-1)&1: L.append([w[i]])
            else: L[-1].append(w[i])
        L=[' '.join(x) for x in L]; W=[wide(x) for x in L]; fs=[min(97/x,46) for x in W]
        total=sum(fs); c=abs(total-(62 if n>2 else 50))+ (max(fs)/min(fs)-1)*9
        if best is None or c<best[0]: best=(c,L,fs)
    esc=lambda x:x.replace('&','&amp;')
    return '<h2>'+topic(key,' '.join(f'<span style="font-size:{f:.2f}cqw">{esc(x)}</span>' for x,f in zip(best[1],best[2])))+'</h2>'
cols=['red','black','white','red','white','black']; h=[];i=0
for p in panels:
    for s in p:
        c='yell' if not s['t'] else cols[i%6]; i+= 1 if s['t'] else 0
        h.append(sec(s,c,head=(f'<div class="hw">{fit(s["id"],s["t"])}</div>' if s['t'] else '')))
page('poster','family=Anton&family=Archivo:ital,wght@0,400;0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@500','''
html{overflow-x:clip}body{background:#000;font:500 18px/1.45 Archivo,Arial,sans-serif}
header{background:#e10600;color:#fff;min-height:100svh;display:flex;flex-direction:column;justify-content:space-between;padding:14px 16px 26px;container-type:inline-size}
h1,h2{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:none}
h1{color:#000;line-height:1.08;margin-top:-.05em}h1 span{font-size:min(43.5cqw,41svh);white-space:nowrap}
header p{font-size:clamp(21px,5.6cqw,40px);line-height:1.25}header p+p{font-size:18px;margin-top:8px}header b{font-weight:800}
section{padding:30px 16px 40px}.hw{container-type:inline-size}h2 span{display:block;line-height:1.16;white-space:nowrap}
.red{background:#e10600;color:#fff}.red h2{color:#000}.black{background:#000;color:#fff}.black h2{color:#fff}.white{background:#fff;color:#000}.white h2{color:#e10600}.yell{background:#ffd800;color:#000;font-size:21px}
.b>*{margin-top:18px}.b>p.c{font-weight:500}.plain .b>*:first-child{margin-top:0}b{font-weight:800}.cite{margin-top:8px;font-size:16px}
ul{list-style:none}li+li{margin-top:12px}.big{font-size:1.35em;line-height:1.25}
#beware .big{font-size:clamp(22px,7.4vw,30px)}
footer{background:#000;color:#fff;padding:32px 16px 48px;font-size:16px;display:grid;gap:12px}
@media(min-width:860px){section:not(.plain){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;padding:52px 5vw;align-items:start}.plain,footer,header{padding-inline:5vw}body{font-size:21px}.cite{font-size:17px}.b>*:first-child{margin-top:4px}.b{max-width:34em}
header{display:grid;grid-template-columns:1fr;}h1 span{font-size:min(40cqw,39svh)}}
''',f'<header>{H1}<div>{"".join(cover)}</div></header><main>{"".join(h)}</main>{foot}')

# ---------- 2 scroll, read sideways
NAME='<div class="name" lang="he" dir="rtl" aria-hidden="true" data-extra>יְהוֹשֻׁעַ</div>'
page('scroll','family=Frank+Ruhl+Libre:wght@400;500;700;900','''
html,body{height:100%}body{background:#1d120b;color:#21140b;font:400 19px/1.42 "Frank Ruhl Libre",Georgia,serif;overflow:hidden}
.sheet{height:100svh;overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity}
.roll{display:flex;width:max-content;height:100%;padding:20px 0}
.rod{flex:none;width:44px;position:relative;margin:-8px 0;border-radius:9px;background:linear-gradient(90deg,#3a1d0c,#a4683a 32%,#d19a62 44%,#7c4722 72%,#2d1508);box-shadow:0 0 22px #000a}
.rod:before,.rod:after{content:"";position:absolute;left:-7px;right:-7px;height:26px;border-radius:7px;background:linear-gradient(90deg,#2d1508,#8d5529 32%,#c48b53 44%,#66381a 72%,#241006)}.rod:before{top:14px}.rod:after{bottom:14px}
.skin{height:100%;background-color:#e9d3a4;background-image:linear-gradient(#7a4a1a59,#0000 7%,#0000 93%,#7a4a1a59),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.012 .03' numOctaves='5' seed='8' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .26 0 0 0 0 .08 0 0 0 .9 -.28'/%3E%3C/filter%3E%3Crect width='420' height='420' filter='url(%23n)' opacity='.55'/%3E%3C/svg%3E");padding:34px 0}
.text{height:100%;column-width:calc(100vw - 64px);column-gap:36px;column-fill:auto;margin:0 32px;width:calc(100vw - 64px);column-rule:1px solid #8a5a2a40}
.start{height:calc(100svh - 110px);display:flex;flex-direction:column;justify-content:center;text-align:center;break-after:column;gap:16px;padding-right:36px}
.name{font-size:clamp(92px,27vw,190px);line-height:1.2;font-weight:700;color:#160b05}
h1{font-size:clamp(50px,15vw,92px);line-height:.98;font-weight:900;color:#8f1d0f}
.start p{font-size:clamp(16px,4.4vw,20px)}.start b{font-weight:700}
section{margin-bottom:26px}h2{font-size:23px;line-height:1.15;font-weight:900;color:#8f1d0f;break-after:avoid;margin-bottom:8px}
.b>*{margin-bottom:10px;orphans:3;widows:3}.cite{font-size:16px;color:#4f3018;margin-top:3px}b{font-weight:700}ul{padding-left:20px}
p.c [lang=he]{display:inline-block;font-size:1.7em;line-height:1.5;font-weight:500}.big{font-size:21px}
footer p{margin-bottom:12px;font-size:17px}
@media(min-width:700px){.text{column-width:360px;column-gap:64px;margin:0 60px;width:360px}.rod{width:64px}.name{font-size:min(22svh,150px)}h1{font-size:min(11svh,84px)}.roll{padding:34px 0}.start{height:calc(100svh - 138px);padding-right:0}}
''',f'<div class="sheet" tabindex="0"><div class="roll"><div class="rod"></div><div class="skin"><div class="text" id="tx"><div class="start">{NAME}{H1}<div>{"".join(cover)}</div></div>'+''.join(sec(s) for p in panels for s in p)+foot+'</div></div><div class="rod"></div></div></div>',js='''<script>{
const s=document.querySelector('.sheet'),t=document.getElementById('tx'),k=t.parentElement;
// the columns run on past the text box, so the parchment is made as wide as they reach
const size=()=>{const r=[...t.lastElementChild.getClientRects()].pop(),m=parseFloat(getComputedStyle(t).marginRight);k.style.width=Math.ceil(r.right-k.getBoundingClientRect().left+m)+'px'};
size();addEventListener('resize',size);document.fonts&&document.fonts.ready.then(size);
s.addEventListener('wheel',e=>{if(Math.abs(e.deltaY)>Math.abs(e.deltaX)){s.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false});
}</script>''')

# ---------- 3 one statement a screen
pal=[('#5b0f1a','#ffd9cf'),('#f2b705','#1a1200'),('#0d3b66','#e8f4ff'),('#f4ebe1','#5b0f1a'),('#1f1147','#f3c6ff'),('#ff5a36','#1c0500'),('#06302b','#c9ffe9'),('#c9b6ff','#1f1147'),('#101010','#ff7a59'),('#9fe0d0','#06302b')]
allS=[s for p in panels for s in p]; h=[]
for i,s in enumerate(allS):
    b,f=pal[(i+1)%10]; n=len(BeautifulSoup(s['b'],'html.parser').get_text())
    sz='l' if n>620 else 'm' if n>330 else 's'
    x=sec(s,'s '+sz); h.append(x.replace('<section ',f'<section style="--b:{b};--f:{f}" ',1))
page('cards','family=Archivo:ital,wdth,wght@0,100..125,400..900;1,100,400..700&family=Frank+Ruhl+Libre:wght@500','''
html{scroll-snap-type:y proximity;background:#5b0f1a}
body{font:500 19px/1.45 Archivo,Arial,sans-serif}
.s{background:var(--b);color:var(--f);min-height:100svh;scroll-snap-align:start;padding:56px 24px 64px;display:flex;flex-direction:column;justify-content:center;gap:28px}
h1,h2{font-stretch:125%;font-weight:900;letter-spacing:-.025em;line-height:1;overflow-wrap:break-word}
h1{font-size:clamp(56px,17.4vw,200px)}h2{font-size:clamp(33px,9.4vw,96px)}
.b,.in{display:grid;gap:18px;max-width:40em}.cite{font-size:16px;margin-top:10px}b{font-weight:800}ul{list-style:none;display:grid;gap:18px}
.l{font-size:17px}.l h2{font-size:clamp(28px,8vw,72px)}.l .cite{font-size:15px}
.plain{font-size:25px;line-height:1.3;font-weight:700}.first p{font-size:24px;line-height:1.3}.first p+p{font-size:18px}
footer{background:#101010;color:#fff;padding:48px 24px 72px;display:grid;gap:14px;font-size:17px;scroll-snap-align:end}
@media(min-width:860px){.s{padding:7vh 8vw}body{font-size:24px}.l{font-size:20px}.cite,.l .cite{font-size:18px}h2{max-width:13em}.plain{font-size:36px}footer{padding-inline:8vw}}
''',f'<section class="s first" style="--b:#5b0f1a;--f:#ffd9cf">{H1}<div class="in">{"".join(cover)}</div></section>{"".join(h)}{foot}')

# ---------- 4 storm down to fire
random.seed(7)
def ridge(w,h,base,amp,n,sd):
    r=random.Random(sd); pts=[(0,base)]
    for k in range(1,n): pts.append((w*k/n+r.uniform(-.3,.3)*w/n, base+r.uniform(-amp,amp)))
    pts.append((w,base)); return f'M0 {h}L'+' '.join(f'{x:.0f} {y:.0f}' for x,y in pts)+f'L{w} {h}Z'
def flames(sd,n,hi,lo,W=1200,H=320):
    r=random.Random(sd); d=f'M-40 {H}'; x=-40; step=(W+80)/n
    d+=f'L-40 {H-lo}'
    for k in range(n):
        t=H-r.uniform(lo+30,hi); mx=x+step*r.uniform(.35,.65); e=x+step; lean=step*r.uniform(.1,.4)
        d+=f'C{x+step*.05:.0f} {(H-lo+t)/2:.0f} {mx-lean:.0f} {t+50:.0f} {mx+lean*.4:.0f} {t:.0f}C{mx-lean*.1:.0f} {t+60:.0f} {e-step*.02:.0f} {(H-lo+t)/2+20:.0f} {e:.0f} {H-lo-r.uniform(-12,18):.0f}'; x=e
    return d+f'L{W+40} {H}Z'
fire=lambda c='':f'<svg class="fire {c}" viewBox="0 0 1200 320" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path class="f1" fill="#a81c06" d="{flames(3,11,310,90)}"/><path class="f2" fill="#e24a0a" d="{flames(5,13,235,65)}"/><path class="f3" fill="#ff9a1c" d="{flames(9,16,160,40)}"/><path class="f1" fill="#ffe08a" d="{flames(12,19,88,14)}"/></svg>'
def cloud(y,c,sd,s=1):
    r=random.Random(sd); return ''.join(f'<ellipse cx="{x+r.uniform(-30,30):.0f}" cy="{y+r.uniform(-26,26)*s:.0f}" rx="{r.uniform(90,170):.0f}" ry="{r.uniform(34,66)*s:.0f}" fill="{c}"/>' for x in range(-60,1300,80))
bolt=lambda x,y,s:f'<path transform="translate({x} {y}) scale({s})" fill="#fff6d8" d="M30 0L-14 118L10 112L-34 236L-8 228L-46 372L44 196L16 204L58 92L30 98L62 0Z"/>'
scene=f'''<svg class="scene" viewBox="0 0 1200 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset=".55" stop-color="#2a2740"/><stop offset=".82" stop-color="#8b2f1c"/><stop offset="1" stop-color="#e06a1a"/></linearGradient>
<radialGradient id="r"><stop offset="0" stop-color="#ffd27a"/><stop offset=".3" stop-color="#ff7a1c" stop-opacity=".8"/><stop offset="1" stop-color="#ff4a00" stop-opacity="0"/></radialGradient>
<linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a1a10"/><stop offset=".35" stop-color="#2a1218"/><stop offset="1" stop-color="#120a10"/></linearGradient></defs>
<rect width="1200" height="1000" fill="url(#g)"/>{cloud(40,"#161a2c",1,1.6)}{cloud(120,"#20233a",2)}
<g class="bolt">{bolt(400,140,1.15)}{bolt(830,120,1.35)}</g>{cloud(150,"#2c2d47",4,.7)}
<path fill="#4a2430" d="{ridge(1200,1000,790,50,13,2)}"/>
<ellipse cx="600" cy="585" rx="330" ry="210" fill="url(#r)"/>
<path fill="#ff9a1c" d="M520 640C500 560 560 560 552 480C600 530 590 560 606 575C612 520 650 500 640 440C690 510 680 570 690 640Z"/><path fill="#ffe08a" d="M550 640C545 590 580 590 582 545C610 580 610 600 622 610C630 580 646 566 646 536C670 580 664 610 662 640Z"/>
<path fill="url(#m)" d="M120 1000L250 880L330 850L420 730L470 712L525 622L560 640L604 612L655 636L690 620L742 716L800 742L880 860L960 885L1090 1000Z"/>
<path fill="#7d2412" d="M604 612L655 636L690 620L742 716L800 742L770 760L716 742L690 780L668 700L640 716Z"/>
<path fill="#120a10" d="{ridge(1200,1000,930,34,18,6)}"/></svg>'''
edge=lambda c,sd:f'<svg class="edge" viewBox="0 0 1200 80" preserveAspectRatio="none" aria-hidden="true"><path fill="{c}" d="{ridge(1200,82,42,30,26,sd)}"/></svg>'
bg=['#120a10','#2b1610','#3a0f0a','#5c0d04']
layers=''.join((edge(bg[i],20+i) if i else '')+f'<div class="lay l{i}"><div class="in">'+''.join(sec(s) for s in p)+'</div></div>' for i,p in enumerate(panels))
layers=re.sub(r'(<svg class="edge")',r'\1',layers)
page('mountain','family=Grenze:ital,wght@0,400;0,700;0,800;0,900;1,400&family=Frank+Ruhl+Libre:wght@500','''
body{background:#120a10;color:#f7e6d2;font:400 21px/1.42 Grenze,Georgia,serif;overflow-x:clip}
header{position:relative;height:100svh;min-height:560px;overflow:hidden;text-align:center;display:flex;flex-direction:column;justify-content:space-between;padding:26px 20px 24px}
.scene{position:absolute;inset:0;width:100%;height:100%}header>*:not(.scene){position:relative}
h1,h2{font-family:Grenze,Georgia,serif;font-weight:900}h1{font-size:min(29.5vw,18.5svh);line-height:.78;color:#fff;text-shadow:0 4px 30px #0009;padding-top:.08em}
header p{font-size:clamp(18px,5vw,26px);line-height:1.3;text-shadow:0 1px 8px #000}header b{font-weight:700}
.lay{position:relative;padding:44px 22px 90px}.in{max-width:660px;margin:auto}
.l0{background:linear-gradient(#120a10,#1c0f12)}.l1{background:linear-gradient(#2b1610,#3a1a10 50%,#2a0f0b)}.l2{background:linear-gradient(#3a0f0a,#4d0f07)}.l3{background:linear-gradient(#5c0d04,#8a1504)}
.edge{display:block;width:100%;height:56px;margin-top:-55px;position:relative;z-index:1;margin-bottom:-1px}
section{padding:26px 0}h2{font-size:clamp(33px,8.8vw,50px);line-height:1;color:#ffb347;margin-bottom:14px}.l2 h2{color:#ffc46a}.l3 h2{color:#ffe08a}
.b>*+*{margin-top:16px}.cite{font-size:18px;opacity:.85;margin-top:4px}b{font-weight:700;color:#fff}ul{padding-left:20px}.big{font-size:27px;line-height:1.2}
.plain{text-align:center}.plain ul{text-align:left}
.end{position:relative;background:linear-gradient(#8a1504,#c93406);height:250px;margin-top:-1px;overflow:hidden}.fire{position:absolute;left:-3%;bottom:0;width:106%;height:100%}
.fire path{transform-origin:50% 100%;animation:k 2.6s ease-in-out infinite alternate}.fire .f2{animation-duration:1.9s}.fire .f3{animation-duration:1.4s}@keyframes k{to{transform:scaleY(1.13) skewX(2deg)}}
@media(prefers-reduced-motion:reduce){.fire path{animation:none}}
footer b{color:inherit}footer{background:#ffe08a;color:#3a0f04;padding:26px 22px 44px;font-size:18px;text-align:center;display:grid;gap:10px}
@media(min-width:860px){body{font-size:24px}.cite{font-size:20px}}
''',f'<header>{scene}{H1}<div>{"".join(cover)}</div></header><main>{layers}</main><div class="end">{fire()}</div>{foot}',scheme='only dark')

# ---------- 5 list, tap to open
h=[]
for s in allS:
    if s['t']: h.append(f'<details name="" id="{s["id"]}"><summary><h2>{topic(s["id"],s["t"])}</h2><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M4 12h16"/></svg></summary><div class="b">{s["b"]}</div></details>'.replace(' name=""',''))
    else: h.append(sec(s,'p'))
page('list','family=Hanken+Grotesk:ital,wght@0,400;0,600;0,800;1,400&family=Frank+Ruhl+Libre:wght@500','''
body{background:#fff;color:#000;font:400 18px/1.5 "Hanken Grotesk",Helvetica,Arial,sans-serif}
.w{max-width:900px;margin:auto;padding:0 18px}
header{padding:22px 0 30px}h1{font-weight:800;font-size:clamp(66px,20.5vw,190px);line-height:.86;letter-spacing:-.055em;margin:0 0 26px -.04em}
header p{font-size:21px;line-height:1.35}header p+p{font-size:17px;margin-top:4px}
b{font-weight:600;background:linear-gradient(#ffe600,#ffe600) 0 58%/100% 78% no-repeat;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.all{font-family:inherit;font-weight:600;font-size:16px;min-height:44px;background:#000;color:#fff;border:0;border-radius:22px;padding:0 20px;margin-bottom:20px;cursor:pointer}
details{border-top:2px solid #000}summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:14px;justify-content:space-between;padding:15px 0;min-height:60px}summary::-webkit-details-marker{display:none}
h2{font-weight:800;font-size:clamp(23px,6.5vw,42px);line-height:1.04;letter-spacing:-.03em}
summary svg{flex:none;width:26px;fill:none;stroke:#000;stroke-width:2.6;transition:transform .2s}[open] summary svg{transform:rotate(45deg)}
.b{padding:2px 40px 28px 0}.b>*+*{margin-top:16px}.cite{font-size:16px;margin-top:6px}.p{border-top:2px solid #000;padding:24px 0 0;font-size:20px;line-height:1.35}.p .b{padding-right:0;padding-bottom:26px}ul{padding-left:18px}li+li{margin-top:10px}
summary:focus-visible,.all:focus-visible{outline:3px solid #06f;outline-offset:3px}
footer{border-top:2px solid #000;padding:24px 0 60px;display:grid;gap:12px;font-size:16px}
@media(min-width:860px){.b{padding-left:0;padding-right:120px;font-size:20px}}@media(prefers-reduced-motion:reduce){summary svg{transition:none}}
''',f'<div class="w"><header>{H1}{"".join(cover)}</header><button class="all" id="all" data-extra>Open all</button><main>{"".join(h)}</main>{foot}</div>',js='''<script>{
const b=document.getElementById('all'),d=[...document.querySelectorAll('details')];
b.onclick=()=>{const o=d.some(x=>!x.open);d.forEach(x=>x.open=o);b.textContent=o?'Close all':'Open all'};
document.querySelectorAll('summary .h').forEach(a=>a.addEventListener('click',e=>{const x=a.closest('details');if(!x.open){e.preventDefault();x.open=true}}));
const go=()=>{const t=location.hash.length>1&&document.getElementById(location.hash.slice(1));if(t&&t.matches('details')){t.open=true;t.scrollIntoView()}};
addEventListener('hashchange',go);go();document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>setTimeout(go)));
}</script>''')

# ---------- 6 newspaper front page
nh=[]
for i,p in enumerate(panels):
    x=''; run=[]
    def flush():
        global x,run
        if run: x+='<div class="cols">'+''.join(run)+'</div>'; run=[]
    for s in p:
        if s['t']: run.append(sec(s,'',tag='article'))
        else: flush(); x+=sec(s,'wide')
    # the last article of the last panel (BEWARE) runs across the page
    if i==len(panels)-1: last=run.pop(); flush(); x+=last.replace('class=""','class="bew"',1)
    flush(); nh.append(f'<div class="pan">{x}</div>')
page('newspaper','family=Playfair+Display:wght@700;900&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&family=Frank+Ruhl+Libre:wght@500','''
body{background:#e9e6df;color:#141414;font:400 18px/1.45 "Source Serif 4",Georgia,serif}
.pg{max-width:1240px;margin:auto;padding:14px 16px 40px;background:#f6f3ec}
header{text-align:center;border-block:5px double #141414;padding:12px 0 16px;container-type:inline-size}
h1,h2{font-family:"Playfair Display",Georgia,serif;font-weight:900}
h1{font-size:28.5cqw;line-height:.86;letter-spacing:-.03em;padding:.02em 0 .12em}
header p{font-size:clamp(21px,5.8cqw,34px);line-height:1.2}header p+p{font-size:17px;margin-top:6px}
.cols article{padding:16px 0 18px;border-bottom:1px solid #141414}h2{font-size:29px;line-height:1.04;margin-bottom:9px}
.b>*+*{margin-top:12px}.cite{font-size:15.5px;margin-top:3px;font-style:italic}.cite b{font-style:normal}p.c{font-size:17px}
.wide{border-block:3px solid #141414;margin:22px 0;padding:18px 0;text-align:center;font-size:23px;line-height:1.3}.wide+.wide{border-top:0;margin-top:-22px}.wide ul{text-align:left;font-size:18px;padding-left:18px}.wide p.c{font-size:20px}
.bew{border:5px solid #141414;padding:18px 16px;margin-top:22px}.bew h2{font-size:clamp(56px,17vw,150px);text-align:center;line-height:.9;margin:0 0 16px}.bew .c{text-align:center;margin-top:18px}.bew .big{font-size:clamp(22px,6.4vw,40px);margin-top:10px}
footer{border-top:5px double #141414;margin-top:26px;padding-top:16px;font-size:16px;display:grid;gap:8px;text-align:center}
@media(min-width:700px){.cols{columns:2;column-gap:36px;column-rule:1px solid #141414}.cols article{break-inside:avoid}h1 span{display:inline}h1{font-size:14.4cqw}.pg{padding:20px 36px 56px}.cols{margin-top:6px}.bew{padding:28px 40px}.wide ul{max-width:40em;margin:auto}.bew .b{max-width:44em;margin:auto}}
@media(min-width:1040px){.cols{columns:3}}
''',f'<div class="pg"><header>{H1}{"".join(cover)}</header><main>{"".join(nh)}</main>{foot}</div>')

# ---------- 7 granite tablets, the words cut into the stone
def grain(freq,seed,rgb,a): return f"""url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Cfilter id='n' x='0' y='0' width='1' height='1'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='4' seed='{seed}' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 {rgb} 0 0 0 0 {rgb} 0 0 0 0 {rgb} 0 0 0 2.4 -1'/%3E%3C/filter%3E%3Crect width='360' height='360' filter='url(%23n)' opacity='{a}'/%3E%3C/svg%3E")"""
def crack(sd):
    r=random.Random(sd); x=r.uniform(30,70); d=f'M{x:.0f} 0'; y=0
    while y<100:
        y+=r.uniform(6,16); x+=r.uniform(-9,9); d+=f'L{x:.1f} {min(y,100):.0f}'
        if r.random()<.3: d+=f'l{r.uniform(-12,12):.1f} {r.uniform(4,9):.1f}M{x:.1f} {y:.0f}'
    return f'<svg class="crack" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/><path d="{d}"/></svg>'
h=[]
for i,s in enumerate(allS):
    x=sec(s,f'slab g{i%3}'+(' arch' if i%5==0 and s['t'] else ''))
    if s['id'] in ('hell-is-eternal','suicide-hell','false-teachers-are-in-church','jesus-kills-babies'): x=x.replace('>','>'+crack(i),1)
    h.append(x)
page('stone','family=Cinzel:wght@700;900&family=Spectral:ital,wght@0,500;0,700;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#17181a '''+grain('.02 .035',4,'.32','.8')+''';color:#17181a;font:500 19px/1.42 Spectral,Georgia,serif;padding:18px 12px 50px}
.slab{position:relative;background-color:#a5a49f;background-image:linear-gradient(160deg,#ffffff4d,#0000 34%,#00000038),'''+grain('.7',2,'.12','.55')+','+grain('.012 .02',9,'.95','.45')+''';border-radius:7px 10px 6px 12px;padding:30px 24px 34px;box-shadow:inset 3px 4px 3px #ffffff80,inset -4px -6px 5px #00000080,0 10px 22px #000c;text-shadow:0 1px 0 #ffffff8c}
.g1{background-color:#97989a;border-radius:12px 5px 11px 7px}.g2{background-color:#aca599;border-radius:5px 12px 9px 6px}
main{display:grid;gap:16px;max-width:1180px;margin:16px auto 0;align-items:start}
h1,h2{font-family:Cinzel,Georgia,serif;font-weight:900;color:#1d1e20;text-shadow:0 2px 1px #ffffffa6,0 -1px 1px #000}
header{max-width:760px;margin:auto;text-align:center;border-radius:50% 50% 8px 10px/27% 27% 8px 10px!important;min-height:calc(100svh - 50px);display:flex;flex-direction:column;justify-content:center;gap:34px;container-type:inline-size;padding-top:60px!important}
h1{font-size:29cqw;line-height:.98;letter-spacing:-.03em}h1 span+span{font-size:.95em}header p{font-size:22px;line-height:1.35}header p+p{font-size:18px;margin-top:8px}
h2{font-size:clamp(25px,7vw,32px);line-height:1.12;margin-bottom:16px;padding-bottom:14px;box-shadow:0 1px 0 #ffffff8c,0 2px 0 #0000,inset 0 -2px 0 #0000008c;overflow-wrap:break-word}
.arch{border-radius:50% 50% 8px 8px/110px 110px 8px 8px;padding-top:74px}.arch h2{text-align:center}
.b>*+*{margin-top:14px}.cite{font-size:17px;margin-top:3px}b{font-weight:700}ul{padding-left:20px}.big{font-size:23px;line-height:1.3}.plain{text-align:center;font-size:21px}.plain ul{text-align:left;font-size:19px}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-weight:700}
.slab>*{position:relative}.slab>.crack{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.crack path{fill:none;stroke:#0000008c;stroke-width:1.6;vector-effect:non-scaling-stroke}.crack path+path{stroke:#ffffff59;transform:translateX(.5px)}
#beware{text-align:center}#beware h2{font-size:clamp(48px,15vw,120px)}
footer{color:#d3d1ca;text-align:center;max-width:700px;margin:34px auto 0;display:grid;gap:10px;font-size:17px;padding:0 12px}
@media(min-width:760px){body{font-size:21px;padding:34px 34px 60px}main{grid-template-columns:1fr 1fr;gap:26px;margin-top:26px;align-items:stretch}.slab{padding:38px 40px 42px}.arch{padding-top:90px}.plain,#beware{grid-column:1/-1}#beware .b{max-width:44em;margin:auto}h2{font-size:32px}h1{font-size:22cqw}}
''',f'<header class="slab">{H1}<div>{"".join(cover)}</div></header><main>{"".join(h)}</main>{foot}')

# ---------- 8 road signs beside a highway at dusk
STOP={'repent-before-its-too-late','most-people-go-to-hell','suicide-hell','false-teachers-are-in-church','god-creates-people-for-hell'}
DIAMOND={'hell-is-eternal','jesus-is-angry','true-believers-judge','christmas-is-a-lie','men-do-not-seek-god','fire-breathing-dragons','jesus-mocks-people','jesus-kills-babies','beware'}
other=['green','white','orange','blue','green','brown']; h=[]; k=0
for s in allS:
    if not s['t']: c='white'
    elif s['id'] in STOP: c='stop'
    elif s['id'] in DIAMOND: c='dia'
    else: c=other[k%6]; k+=1
    x=sec(s,'sg '+c,head=f'<div class="hd"><h2>{topic(s["id"],s["t"])}</h2></div>' if s['t'] else ''); h.append(x)
dusk=f'''<svg class="scene" viewBox="0 0 800 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>
<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2350"/><stop offset=".45" stop-color="#7b3b73"/><stop offset=".8" stop-color="#f0743e"/><stop offset="1" stop-color="#ffd07a"/></linearGradient></defs>
<rect width="800" height="640" fill="url(#sk)"/><circle cx="400" cy="622" r="70" fill="#fff0b8"/>
<path fill="#4a2856" d="{ridge(800,1000,585,26,12,3)}"/><path fill="#251a38" d="{ridge(800,1000,632,12,16,8)}"/>
<path fill="#1b1a24" d="M0 650H800V1000H0Z"/><path fill="#34343c" d="M388 640H412L900 1000H-100Z"/>
<path fill="#f4f1e6" d="M386 640L-130 1000H-90L388 640ZM414 640L930 1000H890L412 640Z"/>
<path fill="#ffc61a" d="M399 655h2l1 12h-4ZM398 680h4l2 20h-8ZM395 722h10l4 34h-18ZM390 790h20l7 58h-34ZM381 896h38l12 104h-62Z"/></svg>'''
page('road','family=Overpass:ital,wght@0,600;0,800;0,900;1,600&family=Frank+Ruhl+Libre:wght@700','''
body{font:600 18px/1.4 Overpass,Arial,sans-serif;color:#fff;background:#34343c}
header{position:relative;height:100svh;min-height:600px;overflow:hidden;padding:7svh 14px 0}.scene{position:absolute;inset:0;width:100%;height:100%}
.gan{position:relative;max-width:640px;margin:auto;container-type:inline-size}
.gan:before,.gan:after{content:"";position:absolute;top:-10svh;bottom:-34svh;width:12px;left:5%;background:linear-gradient(90deg,#5b6068,#c9cdd2 45%,#555a61)}.gan:after{left:auto;right:5%}
.brd{position:relative;z-index:1;background:#00704a;border-radius:18px;padding:22px 16px 20px;box-shadow:inset 0 0 0 5px #00704a,inset 0 0 0 9px #fff,0 12px 30px #0008;text-align:center}
h1,h2{font-weight:900;letter-spacing:-.02em}h1{font-size:25.5cqw;line-height:.95;padding-top:.12em}
header p{font-size:clamp(19px,5.2cqw,27px);line-height:1.25;margin-top:6px}header p+p{font-size:17px}header b,b{font-weight:800}
main{position:relative;padding:50px 14px 70px;background:linear-gradient(90deg,#1b1a24 0 7px,#f4f1e6 7px 12px,#0000 12px calc(100% - 12px),#f4f1e6 calc(100% - 12px) calc(100% - 7px),#1b1a24 calc(100% - 7px)),#34343c}
.sg{position:relative;max-width:460px;margin:0 auto 74px;filter:drop-shadow(0 8px 12px #0009)}
.sg:before{content:"";position:absolute;top:10px;bottom:-46px;left:calc(50% - 7px);width:14px;background:radial-gradient(circle,#2c2f34 2.2px,#0000 2.6px) center/14px 22px,linear-gradient(90deg,#6d7279,#c3c7cc 45%,#5c6168)}
.sg>*{position:relative}.hd,.b{background:var(--c);color:var(--t);border-radius:14px;box-shadow:inset 0 0 0 4px var(--c),inset 0 0 0 7px var(--t);padding:24px 24px 20px}
.b{padding:22px 24px;margin-top:8px}h2{font-size:clamp(28px,8.4vw,38px);line-height:1.02;text-align:center;overflow-wrap:break-word}
.green{--c:#00704a;--t:#fff}.white{--c:#fff;--t:#111}.orange{--c:#ff8a1f;--t:#111}.blue{--c:#0a4da2;--t:#fff}.brown{--c:#6a3b1c;--t:#fff}.stop{--c:#c1121f;--t:#fff}.dia{--c:#ffcb05;--t:#111}
.stop .b{--c:#fff;--t:#111}.stop .hd{width:320px;height:320px;margin:auto;padding:0 26px;border-radius:0;display:grid;place-content:center;box-shadow:none;background:#fff;clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%);isolation:isolate}
.stop .hd:before{content:"";position:absolute;inset:7px;background:#c1121f;clip-path:inherit;z-index:-1}
.dia .hd{width:340px;height:340px;margin:auto;padding:0 76px;display:grid;place-content:center;background:none;box-shadow:none;isolation:isolate}
.dia .hd:before{content:"";position:absolute;inset:50px;transform:rotate(45deg);background:#ffcb05;border-radius:18px;box-shadow:inset 0 0 0 5px #ffcb05,inset 0 0 0 9px #111;z-index:-1}
.stop h2{font-size:34px}.dia h2{font-size:31px;margin-inline:-14px}#beware h2{font-size:42px;margin-inline:-20px}#fire-breathing-dragons h2{font-size:29px;margin-inline:-20px}
.b>*+*{margin-top:14px}.cite{font-size:16px;margin-top:5px}ul{padding-left:18px}li+li{margin-top:8px}.plain{text-align:center}.plain ul{text-align:left}.big{font-size:22px;line-height:1.25}
footer{background:#1b1a24;padding:34px 20px 50px;text-align:center;font-size:16px;display:grid;gap:10px}
@media(min-width:1000px){main{padding:70px max(5vw,calc(50vw - 640px));background:linear-gradient(90deg,#1b1a24 0 7px,#f4f1e6 7px 12px,#0000 12px calc(100% - 12px),#f4f1e6 calc(100% - 12px) calc(100% - 7px),#1b1a24 calc(100% - 7px)),repeating-linear-gradient(#ffc61a 0 60px,#0000 60px 130px) center/10px 100% no-repeat,#34343c}.sg{width:44%;margin:0 0 90px;max-width:none}.sg:nth-child(even){margin-left:56%;margin-top:-120px}.sg:nth-child(odd):not(:first-child){margin-top:-120px}h2{font-size:42px}body{font-size:20px}.stop h2{font-size:34px}.dia h2{font-size:31px}}
''',f'<header>{dusk}<div class="gan"><div class="brd">{H1}{"".join(cover)}</div></div></header><main>{"".join(h)}</main>{foot}')

# ---------- 9 neon signs on a brick wall at night
tube=['#ff3355','#28e0ff','#ffb01f','#5dff7a','#ff5fd2','#9d8bff']
flame='M50 96C22 96 12 74 20 54C26 40 34 38 34 20C48 28 52 40 50 50C58 46 60 34 57 24C76 38 88 58 82 74C78 90 66 96 50 96ZM50 92C38 90 36 78 44 68C48 63 50 60 50 54C60 64 66 76 60 86C58 90 54 92 50 92'
sword='M50 4L58 16V66H42V16ZM28 66H72M50 66V90M44 92H56M50 16V60'
arrow='M50 6V84M24 60L50 88L76 60'
bolt2='M58 4L26 54H48L38 96L76 40H54L66 4Z'
crown='M12 80V30L32 52L50 18L68 52L88 30V80ZM12 90H88'
snake='M22 88C60 96 88 84 74 68C62 56 26 62 26 44C26 28 60 30 74 24M74 24C70 10 86 6 90 18C92 28 80 30 74 24M90 18L98 16M83 16v2'
book='M50 24C40 14 22 14 8 18V80C22 76 40 76 50 86C60 76 78 76 92 80V18C78 14 60 14 50 24ZM50 24V86'
tree='M50 6L28 38H38L20 64H34L12 88H88L66 64H80L62 38H72ZM8 8L92 96'
eye='M4 50C26 18 74 18 96 50C74 82 26 82 4 50ZM50 34A16 16 0 1 0 50 66A16 16 0 1 0 50 34'
heart='M50 88C8 58 6 34 18 22C32 10 46 20 50 32C54 20 68 10 82 22C94 34 92 58 50 88Z'
ICON={'repent-before-its-too-late':arrow,'jesus-god-is-to-be-feared':bolt2,'jesus-loves-people':heart,'jesus-is-angry':bolt2,'hell-is-eternal':flame,'most-people-go-to-hell':arrow,'he-who-sins-is-of-the-devil':snake,'all-scripture-is-to-be-believed':book,'believers-contend-i-e-fight':sword,'suicide-hell':flame,'christmas-is-a-lie':tree,'true-believers-love':heart,'fire-breathing-dragons':flame,'jesus-kills-babies':sword,'jesus-deceives-people':eye,'jesus-is-god':crown,'jesus-is-the-word-of-god':book,'beware':eye}
h=[]
for i,s in enumerate(allS):
    ic=f'<svg class="ic" viewBox="-4 -4 108 108" aria-hidden="true"><path d="{ICON[s["id"]]}"/><path d="{ICON[s["id"]]}"/></svg>' if s['id'] in ICON else ''
    x=sec(s,f'n k{i%3}'); h.append(x.replace('<section ',f'<section style="--n:{tube[i%6]};--m:{tube[(i+2)%6]}" ',1).replace('<h2>',ic+'<h2>',1))
page('neon','family=Tilt+Neon&family=Quicksand:wght@500;700&family=Frank+Ruhl+Libre:wght@500','''
body{color:#fbf3f6;font:500 19px/1.5 Quicksand,Arial,sans-serif;background-color:#1a0f14;background-image:radial-gradient(120% 420px at 50% 0,#ff33552e,#0000),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='64'%3E%3Crect width='120' height='64' fill='%23100a0d'/%3E%3Cg fill='%23261419'%3E%3Crect x='1' y='1' width='57' height='29' rx='2'/%3E%3Crect x='61' y='1' width='58' height='29' rx='2' fill='%232b171c'/%3E%3Crect x='-29' y='33' width='57' height='29' rx='2' fill='%23221216'/%3E%3Crect x='31' y='33' width='57' height='29' rx='2'/%3E%3Crect x='91' y='33' width='57' height='29' rx='2' fill='%23221216'/%3E%3C/g%3E%3C/svg%3E");background-size:auto,90px 48px}
h1,h2{font-family:"Tilt Neon",Quicksand,sans-serif;font-weight:400;color:color-mix(in srgb,var(--n) 22%,#fff);text-shadow:0 0 3px var(--n),0 0 11px var(--n),0 0 26px var(--n),0 0 60px var(--n)}
header{--n:#ff3355;min-height:100svh;display:flex;flex-direction:column;justify-content:center;gap:44px;padding:34px 18px;text-align:center;container-type:inline-size}
h1{font-size:min(29cqw,34svh);line-height:1}h1 span+span{--n:#28e0ff;color:#e2fbff;text-shadow:0 0 3px var(--n),0 0 11px var(--n),0 0 26px var(--n),0 0 60px var(--n);animation:f 7s infinite}
@keyframes f{0%,41%,44%,47%,100%{opacity:1}42%,45.5%{opacity:.35}}
header>div{max-width:680px;margin:0 auto}header p{font-size:clamp(20px,5.4cqw,28px);line-height:1.35}header p+p{font-size:18px;margin-top:8px}b{font-weight:700;color:#fff}
main{max-width:1240px;margin:auto;padding:0 16px 40px;display:grid;gap:64px 44px}
.n{position:relative;background:radial-gradient(90% 260px at 50% 60px,color-mix(in srgb,var(--n) 17%,#0000),#0000)}
.k0{border:4px solid color-mix(in srgb,var(--m) 35%,#fff);border-radius:26px;box-shadow:0 0 6px var(--m),0 0 22px var(--m),inset 0 0 6px var(--m),inset 0 0 22px var(--m);padding:30px 20px}
.k1,.k2{padding:8px 6px}.k2 h2:after{content:"";display:block;height:5px;border-radius:3px;margin:18px 0 6px;background:#fff;background:color-mix(in srgb,var(--m) 30%,#fff);box-shadow:0 0 6px var(--m),0 0 20px var(--m)}
h2{font-size:clamp(34px,9.6vw,50px);line-height:1.1;margin-bottom:18px;overflow-wrap:break-word}.k1 h2,.k1 .ic{text-align:center;margin-inline:auto}
.ic{display:block;width:104px;height:104px;margin-bottom:16px;overflow:visible}.ic path{fill:none;stroke:var(--m);stroke-width:9;stroke-linejoin:round;stroke-linecap:round;opacity:.5;filter:blur(5px)}.ic path+path{stroke:color-mix(in srgb,var(--m) 25%,#fff);stroke-width:3.4;opacity:1;filter:none}
.b{background:#120a0dcc;border-radius:12px;padding:4px 8px}.b>*+*{margin-top:15px}.cite{font-size:17px;margin-top:4px;color:color-mix(in srgb,var(--n) 45%,#fff)}ul{padding-left:20px}.big{font-size:24px;line-height:1.3}.plain{text-align:center}.plain ul{text-align:left}
#beware h2{font-size:clamp(64px,19vw,170px);text-align:center}#beware .ic{margin:auto}
footer{background:#0c0709;padding:34px 20px 50px;text-align:center;display:grid;gap:10px;font-size:17px}
@media(min-width:900px){main{grid-template-columns:1fr 1fr;gap:80px 70px;padding:0 40px 60px}.plain,#beware{grid-column:1/-1;width:100%;max-width:900px;margin:auto}h1{font-size:min(25cqw,36svh)}body{font-size:20px}}
@media(prefers-reduced-motion:reduce){h1 span+span{animation:none}}
''',f'<header>{H1}<div>{"".join(cover)}</div></header><main>{"".join(h)}</main>{foot}',scheme='only dark')

# ---------- 10 written by hand on notebook paper
ring='<svg class="mk ring" viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true"><path d="M150 8C90 -2 12 8 5 46C0 86 70 98 120 95C172 92 200 74 195 44C190 16 130 4 70 10"/></svg>'
under='<svg class="mk und" viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 8C50 3 120 3 198 6C130 8 70 11 28 16"/></svg>'
h=[]; k=0
for p in panels:
    x=''
    for s in p:
        if s['t']:
            m=['hl','un','','ri'][k%4]; k+=1
            if m=='ri' and len(s['txt'])>22: m='un'
            t=f'<span class="t {m}">{topic(s["id"],s["t"])}{ring if m=="ri" else under if m=="un" else ""}</span>'
            x+=sec(s,'r' if k%3==0 else '',head=f'<h2>{t}</h2>')
        else: x+=sec(s)
    h.append(f'<div class="sheet"><div class="in">{x}</div></div>')
page('letter','family=Permanent+Marker&family=Kalam:wght@400;700&family=Frank+Ruhl+Libre:wght@500','''
body{--l:32px;background:#6b4a30 repeating-linear-gradient(92deg,#0000 0 38px,#0000001c 38px 40px,#ffffff08 40px 71px);color:#1b2f8a;font:400 21px/var(--l) Kalam,"Comic Sans MS",cursive;padding:10px 0 40px}
.sheet{position:relative;max-width:820px;margin:0 auto 22px;background:radial-gradient(circle at 17px 50%,#5a3e28 7px,#00000040 8px,#0000 9.5px) 0 0/34px 288px repeat-y,linear-gradient(90deg,#0000 46px,#e8515f 46px 48px,#0000 48px),linear-gradient(#0000 calc(var(--l) - 1.5px),#9cc3e6 calc(var(--l) - 1.5px)) 0 0/100% var(--l),#fdfcf4;box-shadow:0 5px 16px #0008}
.in{padding:var(--l) 16px calc(var(--l)*2) 60px}
header .in{min-height:calc(var(--l)*20);container-type:inline-size}
h1{font:400 min(29cqw,150px)/1 "Permanent Marker",Kalam,cursive;color:#d3121f;transform:rotate(-3deg);padding:var(--l) 0 calc(var(--l)*1);height:calc(var(--l)*9);display:flex;flex-direction:column;justify-content:center}
header p{font-size:25px}header p+p{font-size:21px}
b{font-weight:700}h2{font:400 27px/var(--l) "Permanent Marker",Kalam,cursive;color:#14204f;margin:0 0 0;padding-top:0}.r h2{color:#d3121f}
section{padding-bottom:calc(var(--l)*2)}.t{position:relative;display:inline-block}.hl .h{background:linear-gradient(175deg,#0000 12%,#fff04c 14% 84%,#0000 86%);-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:0 6px;margin-left:-6px}
.mk{position:absolute;pointer-events:none;overflow:visible}.mk path{fill:none;stroke:#d3121f;stroke-width:3;stroke-linecap:round;vector-effect:non-scaling-stroke}.r .mk path{stroke:#1b2f8a}.ring{left:-12px;top:-7px;width:calc(100% + 24px);height:calc(100% + 14px)}.und{left:0;bottom:-11px;width:100%;height:13px}
.un,.ri{margin-bottom:0}section:has(.un) .b,section:has(.ri) .b{padding-top:var(--l)}
.b>*+*{margin-top:var(--l)}[lang=he],[lang=el]{line-height:1}.cite{font-size:20px}.cite a,.b p a{color:#0c6b3c}ul{list-style:none}li:before{content:"→ "}.big{font-size:25px}
#beware h2{font-size:64px;line-height:calc(var(--l)*3)}
footer{color:#fff;max-width:760px;margin:auto;padding:14px 20px;display:grid;gap:8px;font-size:18px;line-height:1.45}
@media(min-width:760px){body{--l:36px;font-size:24px;padding-top:34px}.in{padding-left:84px;padding-right:50px}.sheet{background-position:0 0,16px 0,0 0}h2{font-size:33px}.cite{font-size:22px}.sheet:nth-child(odd){transform:rotate(.35deg)}.sheet:nth-child(even){transform:rotate(-.3deg)}}
''',f'<header class="sheet"><div class="in">{H1}{"".join(cover)}</div></header><main>{"".join(h)}</main>{foot}')

# ---------- 11 a text conversation: the statement in blue, Scripture answers in gray
h=[sec(s,'',tag='section') for s in allS]
page('chat','family=Inter:ital,opsz,wght@0,14..32,400;0,14..32,600;0,14..32,700;1,14..32,400&family=Frank+Ruhl+Libre:wght@500','''
body{background:#d9dee6;color:#000;font:400 17.5px/1.36 Inter,-apple-system,Helvetica,Arial,sans-serif}
.ph{max-width:600px;margin:auto;background:#fff;min-height:100svh}
.bar{position:sticky;top:0;z-index:2;background:#f7f7f9ee;backdrop-filter:blur(14px);border-bottom:1px solid #d3d3d8;display:grid;justify-items:center;gap:4px;padding:10px 0 9px;font-size:13px;font-weight:600}
.av{width:50px;height:50px;border-radius:50%;background:linear-gradient(#ff6a3d,#b3000c);display:grid;place-items:center}.av svg{width:27px;fill:#fff}
.th{padding:20px 14px 34px;display:flex;flex-direction:column}
h1,h2{font-weight:700;letter-spacing:-.02em;color:#fff}
h1{margin-bottom:14px}h1 a{display:grid;justify-items:end;gap:5px}h1 span{background:#0a6cff;border-radius:34px;padding:.12em .3em .16em;font-size:clamp(58px,18.5vw,104px);line-height:1;letter-spacing:-.05em}h1 span+span{border-bottom-right-radius:8px}
h2{align-self:flex-end;background:#0a6cff;border-radius:22px 22px 6px 22px;padding:11px 17px 12px;font-size:23px;line-height:1.14;max-width:86%;margin:30px 0 10px}
section,.b,.first{display:flex;flex-direction:column}.b,.first{gap:4px;align-items:flex-start}
.b>*,.first>*{background:#e9e9ec;border-radius:20px;padding:10px 15px 11px;max-width:88%;overflow-wrap:break-word}.b>*:last-child,.first>*:last-child{border-bottom-left-radius:6px}
.cite{font-size:15.5px;color:#45454d;margin-top:4px}b{font-weight:600}.first p:first-child{font-size:20px}ul{list-style:none}.b>ul{background:none;padding:0;display:grid;gap:4px;justify-items:start}li{background:#e9e9ec;border-radius:20px;padding:10px 15px 11px}
.plain{margin-top:30px}.big{font-size:20px}#beware h2{font-size:46px;background:#e01b24}
#hell-is-eternal h2,#most-people-go-to-hell h2,#suicide-hell h2{background:#e01b24}
.dots{align-self:flex-start;display:flex;gap:5px;background:#e9e9ec;border-radius:20px;padding:14px 16px;margin-top:22px}.dots i{width:9px;height:9px;border-radius:50%;background:#8b8b93;animation:d 1.3s infinite}.dots i+i{animation-delay:.18s}.dots i+i+i{animation-delay:.36s}@keyframes d{0%,60%,100%{opacity:.35}30%{opacity:1}}
footer{border-top:1px solid #d3d3d8;color:#45454d;font-size:15px;padding:20px 20px 44px;display:grid;gap:8px;text-align:center}
@supports(animation-timeline:view()){@media(prefers-reduced-motion:no-preference){main h2,main .b>*{animation:pop both;animation-timeline:view();animation-range:entry 0% entry 70px}main h2{transform-origin:100% 100%}main .b>*{transform-origin:0 100%}@keyframes pop{from{transform:scale(.86)}to{transform:none}}}}
@media(prefers-reduced-motion:reduce){.dots i{animation:none}}
@media(min-width:760px){.ph{margin:30px auto;border-radius:38px;box-shadow:0 0 0 12px #111,0 24px 60px #0007;overflow:clip}body{padding:12px 0}}
''',f'<div class="ph"><div class="bar" data-extra><span class="av"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="{flame.split("ZM")[0]}Z"/></svg></span>A True Church</div><div class="th">{H1}<div class="first">{"".join(cover)}</div><main>{"".join(h)}</main><div class="dots" aria-hidden="true"><i></i><i></i><i></i></div></div>{foot}</div>')

# ---------- 12 comic book
def burst(sd,n=17,lo=.74,fill='#ffe11a',edge='#111'):
    r=random.Random(sd); q=[]
    for i in range(n*2):
        a=math.pi*i/n; k=r.uniform(.93,1) if i%2==0 else r.uniform(lo-.05,lo+.04); q.append(f'{50+49*k*math.cos(a):.1f},{50+49*k*math.sin(a):.1f}')
    return f'<svg class="bu" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon points="{" ".join(q)}" fill="{fill}" stroke="{edge}" stroke-width="5" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>'
fl=lambda x,y,s,c='#ff7a12',d='#ffe11a':f'<g transform="translate({x} {y}) scale({s})"><path fill="{c}" d="M50 100C18 100 4 74 14 50C20 36 32 32 30 6C48 16 54 32 52 44C60 38 62 26 58 16C82 34 96 58 88 76C82 92 68 100 50 100Z"/><path fill="{d}" d="M50 98C36 96 30 82 40 68C46 60 48 56 48 50C62 62 72 76 64 88C60 95 56 98 50 98Z"/></g>'
man=lambda x,y,s,c='#111':f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><circle cx="0" cy="-44" r="8"/><path d="M-10 -34H10L13 -8L8 -8L7 -22L8 12H2L0 -8L-2 12H-8L-7 -22L-8 -8H-13Z"/></g>'
rays=lambda c,x=150,y=70,R=1500:''.join(f'<path stroke="none" fill="{c}" d="M{x} {y}L{x+R*math.cos(a/10*3.14159):.0f} {y+R*math.sin(a/10*3.14159):.0f}L{x+R*math.cos((a+.9)/10*3.14159):.0f} {y+R*math.sin((a+.9)/10*3.14159):.0f}Z"/>' for a in range(0,20,2))
zig='M158 -4L112 62L142 60L104 122L118 118L84 160L172 84L142 88L190 28L160 32L186 -4Z'
ART={
 'repent-before-its-too-late':('#1d6fd6',rays('#4c97ee')+'<circle cx="150" cy="72" r="54" fill="#fff"/><path fill="none" stroke-width="7" d="M150 72L131 38M150 72L147 47"/><path fill="none" d="M150 22v9M150 113v9M200 72h-9M100 72h9"/><circle cx="150" cy="72" r="6" fill="#111"/>'),
 'jesus-god-is-to-be-feared':('#3b2a7a','<path fill="#55419f" d="M-5 30C40 0 70 40 110 20S200 0 230 24S290 10 310 26V-5H-5Z"/><path fill="#fff" d="'+zig+'"/><path fill="#111" d="M-5 145V122H40V104H62V128H96V112H120V145M190 145V118H214V100H240V126H270V110H305V145"/>'),
 'jesus-loves-people':('#ffd9e2',rays('#ffb4c5')+'<path fill="#e3172a" d="M150 126C84 84 84 46 104 30C124 16 146 28 150 48C154 28 176 16 196 30C216 46 216 84 150 126Z"/>'),
 'jesus-is-angry':('#e3172a',rays('#ff5a3c')+'<path fill="#ffe11a" d="'+zig+'"/>'),
 'hell-is-eternal':('#7a0d10',fl(-10,20,1.3)+fl(80,-4,1.5)+fl(200,14,1.35)+fl(40,60,.9,'#ffe11a','#fff')+fl(160,62,.85,'#ffe11a','#fff')),
 'most-people-go-to-hell':('#ff9a2e','<path fill="#7a0d10" d="M170 145V80L186 88L200 74L214 90L232 72L250 90L272 74L305 86V145Z"/>'+fl(172,50,.7)+fl(228,40,.8)+'<path fill="#fff" d="M-5 126H172V145H-5Z"/>'+man(24,112,1)+man(50,114,.95)+man(76,112,1)+man(102,114,.95)+man(128,112,1)+man(154,114,1)),
 'he-who-sins-is-of-the-devil':('#8fd14a','<path fill="none" stroke-width="26" d="M20 120C90 140 170 128 150 100C130 76 70 84 78 56C86 32 160 44 214 40"/><path fill="none" stroke="#1c8a3c" stroke-width="18" d="M20 120C90 140 170 128 150 100C130 76 70 84 78 56C86 32 160 44 214 40"/><path fill="#1c8a3c" d="M206 24C232 14 262 28 266 44C254 58 226 60 206 54Z"/><circle cx="238" cy="34" r="5" fill="#ffe11a"/><path fill="none" stroke="#e3172a" d="M264 46L284 50M284 50L296 44M284 50L294 60"/>'),
 'all-will-be-judged-by-works':('#ffe11a','<path fill="none" stroke-width="7" d="M150 14V122M112 124H188M70 40L230 24"/><path fill="none" d="M70 40L46 88H94ZM230 24L206 72H254Z"/><path fill="#1d6fd6" d="M40 88H100C96 108 44 108 40 88ZM200 72H260C256 92 204 92 200 72Z"/>'),
 'all-scripture-is-to-be-believed':('#1d6fd6',rays('#4c97ee')+'<path fill="#fff" d="M150 40C122 22 84 24 58 32V116C84 108 122 108 150 124C178 108 216 108 242 116V32C216 24 178 22 150 40Z"/><path fill="none" d="M150 40V124M74 50C96 44 116 46 134 54M74 68C96 62 116 64 134 72M74 86C96 80 116 82 134 90M226 50C204 44 184 46 166 54M226 68C204 62 184 64 166 72M226 86C204 80 184 82 166 90"/>'),
 'believers-contend-i-e-fight':('#e3172a',rays('#ff5a3c')+'<g transform="rotate(62 150 70)"><path fill="#fff" d="M150 -36L162 -18V100H138V-18Z"/><path fill="none" d="M150 -16V92"/><path fill="#ffe11a" d="M118 100H182V112H118ZM143 112H157V146H143Z"/></g>'),
 'suicide-hell':('#111',fl(60,14,1.2)+fl(140,24,1.1)+fl(20,60,.8)+fl(210,56,.8)),
 'christmas-is-a-lie':('#bfe6ff','<path fill="#1c8a3c" d="M150 8L116 50H130L104 82H122L92 116H208L178 82H196L170 50H184Z"/><path fill="#8a5a2a" d="M140 116H160V136H140Z"/><circle cx="142" cy="62" r="6" fill="#ffe11a"/><circle cx="164" cy="88" r="6" fill="#e3172a"/><circle cx="126" cy="100" r="6" fill="#ffe11a"/><path fill="none" stroke-width="20" d="M88 14L212 128M212 14L88 128"/><path fill="none" stroke="#e3172a" stroke-width="12" d="M88 14L212 128M212 14L88 128"/>'),
 'most-debt-is-ungodly':('#8fd14a','<circle cx="214" cy="84" r="42" fill="#333"/><path fill="none" stroke-width="13" d="M20 40L176 78"/><path fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="16 8" d="M20 40L176 78"/><path fill="none" stroke="#fff" d="M194 62C202 54 212 52 220 54"/>'),
 'god-jesus-hates-divorce':('#ffd9e2','<path fill="none" stroke-width="20" d="M136 38A36 36 0 1 0 136 100M164 100A36 36 0 1 0 164 38"/><path fill="none" stroke="#ffc61a" stroke-width="12" d="M136 38A36 36 0 1 0 136 100M164 100A36 36 0 1 0 164 38"/><path fill="#fff" d="M156 4L140 62L154 64L138 136L166 58L152 56L170 4Z"/>'),
 'false-teachers-are-in-church':('#ffe11a','<path fill="#fff" d="M90 60C70 50 72 24 94 24C100 6 130 4 140 14C156 0 186 4 190 20C216 16 226 42 210 58C224 78 208 98 196 98H104C84 98 76 76 90 60Z"/><path fill="#666" d="M112 46L104 26L128 36H172L196 26L188 46C196 74 176 96 160 124H140C124 96 104 74 112 46Z"/><path fill="#ffe11a" d="M122 56L142 64L126 68ZM178 56L158 64L174 68Z"/><path fill="#111" d="M142 104H158L150 114Z"/><path fill="#fff" d="M128 88L133 100L138 90ZM172 88L167 100L162 90Z"/>'),
 'fire-breathing-dragons':('#ff9a2e','<path fill="#1c8a3c" d="M-5 145V70C20 30 60 22 84 34L90 16L104 34L120 20L128 40C156 40 184 52 190 66C176 74 150 74 138 76C156 82 170 88 178 98C150 108 110 104 88 98C70 108 66 130 66 145Z"/><circle cx="118" cy="52" r="6" fill="#ffe11a"/><path fill="#fff" d="M150 75L156 86L162 74ZM168 72L173 82L178 69Z"/><path fill="#e3172a" d="M186 82L236 40L228 64L290 44L262 78L305 88L258 98L282 124L230 106L232 128Z"/><path fill="#ffe11a" d="M192 84L230 66L228 80L260 82L230 92L240 106Z"/>'),
 'jesus-kills-babies':('#111','<path fill="#fff" d="'+zig+'"/>'),
 'jesus-deceives-people':('#3b2a7a',rays('#55419f')+'<path fill="#fff" d="M60 72C96 22 204 22 240 72C204 122 96 122 60 72Z"/><circle cx="150" cy="72" r="33" fill="#1d6fd6"/><circle cx="150" cy="72" r="15" fill="#111"/>'),
 'spirit-of-god-is-seven-spirits':('#3b2a7a',''.join(fl(10+40*i,60-abs(3-i)*-6,.42) for i in range(7))),
 'jerusalem-is-god':('#1d6fd6',rays('#4c97ee')+'<path fill="#ffe11a" d="M50 122V60H66V72H82V60H98V40H112V52H126V40H140V22H160V40H174V52H188V40H202V60H218V72H234V60H250V122Z"/><path fill="#111" d="M136 122V96C136 78 164 78 164 96V122Z"/><path fill="#fff" d="M20 145C10 120 44 108 60 122C74 104 110 106 120 122C140 106 172 108 184 122C204 104 236 108 244 122C270 110 292 124 284 145Z"/>'),
 'jesus-is-god':('#e3172a',rays('#ff5a3c')+'<path fill="#ffe11a" d="M84 112V42L116 74L150 22L184 74L216 42V112ZM84 112H216V128H84Z"/>'),
 'jesus-is-the-word-of-god':('#ffe11a','<path fill="#fff" d="M150 40C122 22 84 24 58 32V116C84 108 122 108 150 124C178 108 216 108 242 116V32C216 24 178 22 150 40Z"/><path fill="#e3172a" d="M58 32L58 116L70 113V30Z"/><path fill="none" d="M150 40V124M80 52C100 48 118 50 134 56M80 72C100 68 118 70 134 76M226 52C204 48 184 50 166 56M226 72C204 68 184 70 166 76"/>'),
 'true-pastors-expose-false-teachers':('#8fd14a','<path fill="#e3172a" d="M76 58L176 14V126L76 84Z"/><path fill="#fff" d="M52 56H78V86H52Z"/><path fill="#111" d="M84 90L96 130H114L104 96Z"/><path fill="none" stroke-width="7" d="M200 40L244 22M204 70H256M200 100L244 118"/>'),
}
SCENE={'jesus-god-is-to-be-feared','hell-is-eternal','most-people-go-to-hell','suicide-hell','fire-breathing-dragons'}   # drawn to the edges
col=['#ffe11a','#6cc6ff','#ff7a5c','#fff','#b6e36a','#ffc1d4']; h=[]
for i,s in enumerate(allS):
    a=''
    if s['id'] in ART:
        c,d=ART[s['id']]; a=f'<svg class="art" viewBox="0 0 300 140" preserveAspectRatio="xMidYMid {'slice' if s['id'] in SCENE else 'meet'}" aria-hidden="true"><rect x="-1200" y="-100" width="2700" height="340" fill="{c}" stroke="none"/>{d}</svg>'
    n=len(BeautifulSoup(s['b'],'html.parser').get_text()); x=sec(s,'pn'+(' wd' if n>300 else ''))
    h.append(x.replace('<section ',f'<section style="--c:{col[i%6]}" ',1).replace('>',f'>{a}',1))
night='''<svg class="scene" viewBox="0 0 800 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="800" height="1000" fill="#1d3f9e"/>'''+rays('#2c5bd0',400,420,1500)+f'''<g stroke="#111" stroke-width="7" stroke-linejoin="round"><path fill="#fff" d="M640 -20L560 170L622 160L520 400L700 130L636 142L730 -20Z"/><path fill="#fff" d="M130 -20L170 150L118 146L230 390L212 210L262 216L210 -20Z"/>
<path fill="#e3172a" d="M-20 1020V800H50V730H120V820H170V690H250V790H310V840H370V740H440V810H500V680H590V790H640V720H710V810H820V1020Z"/><path fill="#111" d="M-20 1020V880H80V840H150V900H230V850H300V910H400V860H470V900H560V840H650V900H720V860H820V1020Z"/></g><g fill="#ffe11a">{"".join(f'<rect x="{x}" y="{y}" width="14" height="20"/>' for x,y in [(66,760),(90,760),(190,720),(215,720),(190,755),(390,770),(414,770),(520,710),(550,710),(520,745),(660,750),(685,750),(20,900),(100,866),(250,880),(420,890),(590,870),(610,870),(750,890)])}</g></svg>'''
page('comic','family=Bangers&family=Comic+Neue:ital,wght@0,700;1,700&family=Frank+Ruhl+Libre:wght@700','''
body{background:#fff;color:#111;font:700 18.5px/1.36 "Comic Neue","Comic Sans MS",cursive;padding:10px}b{color:#c20d1c}
header{position:relative;border:5px solid #111;height:calc(100svh - 20px);min-height:580px;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:12px;container-type:inline-size}
.scene{position:absolute;inset:0;width:100%;height:100%}header:after{content:"";position:absolute;inset:0;background:radial-gradient(circle,#0b1d5c 1.7px,#0000 2.1px) 0 0/9px 9px;opacity:.45;pointer-events:none;-webkit-mask:linear-gradient(#000,#0000 65%);mask:linear-gradient(#000,#0000 65%)}
.pow{position:relative;z-index:1;margin:auto -14px;display:grid;place-items:center;padding:23cqw 0 21cqw}.bu{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
h1,h2{font-family:Bangers,Impact,sans-serif;font-weight:400;letter-spacing:.045em}
h1{position:relative;font-size:min(32cqw,300px);line-height:.88;color:#e3172a;text-align:center;transform:rotate(-7deg);-webkit-text-stroke:min(3cqw,22px) #111;paint-order:stroke fill;padding-right:.06em}
.cap{position:relative;z-index:1;background:#fff8c9;border:4px solid #111;padding:10px 14px;font-size:clamp(18px,5cqw,26px);line-height:1.25}.cap p+p{font-size:17px}
main{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.pn{flex:1 1 100%;border:5px solid #111;background:radial-gradient(circle,#00000024 1.8px,#0000 2.2px) 0 0/9px 9px,var(--c);display:flex;flex-direction:column;overflow:hidden}
.art{display:block;width:100%;height:170px;border-bottom:5px solid #111;stroke:#111;stroke-width:4.5;stroke-linejoin:round;stroke-linecap:round}
h2{font-size:clamp(34px,10vw,44px);line-height:.98;padding:16px 14px 0;color:#fff;-webkit-text-stroke:7px #111;paint-order:stroke fill;transform:rotate(-1.4deg);transform-origin:0 100%;overflow-wrap:break-word}.pn:nth-child(3n) h2{color:#ffe11a}.pn:nth-child(4n) h2{transform:rotate(1deg)}
.b{margin:14px 12px 12px;background:#fff;border:3.5px solid #111;border-radius:16px;padding:14px 15px}.pn:nth-child(even) .b{border-radius:0;background:#fff8c9}.b>*+*{margin-top:13px}
.cite{font-size:17px;margin-top:4px}ul{padding-left:20px}.big{font-size:23px;line-height:1.2}.plain{justify-content:center;text-align:center}.plain ul{text-align:left}
#beware h2{font-size:clamp(84px,25vw,190px);text-align:center;color:#e3172a;-webkit-text-stroke-width:12px}#beware .c{text-align:center}
footer{border:5px solid #111;margin-top:10px;padding:18px;display:grid;gap:8px;text-align:center;font-size:17px}
@media(min-width:760px){.art{height:200px}body,main{gap:14px}body{padding:16px;max-width:1300px;margin:auto}.pn{flex:1 1 30%}.wd{flex-basis:46%}.plain,#beware{flex-basis:100%}.pow{width:min(88%,980px);margin:auto;padding:12cqw 0 11cqw}h1{font-size:min(21cqw,27svh)}.cap{align-self:center}.pow{padding:9svh 0 8svh}header{height:calc(100svh - 32px)}#beware .b{max-width:46em;margin-inline:auto}}
''',f'<header>{night}<div class="pow">{burst(5,19,.8)}{H1}</div><div class="cap">{"".join(cover)}</div></header><main>{"".join(h)}</main>{foot}')

def apply_all():
    b=problems()
    if b: print('tract links that lead nowhere:',b)
    return WRITTEN
if __name__=='__main__': print('tract pages written:',apply_all())
