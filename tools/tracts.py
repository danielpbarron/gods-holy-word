"""Writes the tract pages, docs/tract/<name>/ (Daniel 2026-12-26), from the words of docs/atc/tract/index.html, and stops
if a page's words differ from it. Run by tools/cachebust.py; when the tract changes, change docs/atc/tract/ only.
The list page docs/tracts/index.html is written by hand. The QR codes and pictures on it: tools/tract_pictures.py.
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

# ---------- 2 scroll, unrolled downward (it read sideways until 2026-12-27; Daniel: "have it scroll up and down instead of left and right")
NAME='<div class="name" lang="he" dir="rtl" aria-hidden="true" data-extra>יְהוֹשֻׁעַ</div>'
page('scroll','family=Frank+Ruhl+Libre:wght@400;500;700;900','''
body{background:#1d120b;color:#21140b;font:400 19px/1.42 "Frank Ruhl Libre",Georgia,serif;overflow-x:hidden}
.roll{max-width:860px;margin:0 auto;padding:14px 10px 24px}
.rod{height:44px;position:relative;z-index:1;border-radius:9px;background:linear-gradient(#3a1d0c,#a4683a 32%,#d19a62 44%,#7c4722 72%,#2d1508);box-shadow:0 0 22px #000a}
.rod:before,.rod:after{content:"";position:absolute;top:-7px;bottom:-7px;width:26px;border-radius:7px;background:linear-gradient(#2d1508,#8d5529 32%,#c48b53 44%,#66381a 72%,#241006)}.rod:before{left:12px}.rod:after{right:12px}
.skin{margin:0 12px;background-color:#e9d3a4;background-image:linear-gradient(90deg,#7a4a1a59,#0000 7%,#0000 93%,#7a4a1a59),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420'%3E%3Cfilter id='n' x='0' y='0' width='1' height='1'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.012 .03' numOctaves='5' seed='8' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .26 0 0 0 0 .08 0 0 0 .9 -.28'/%3E%3C/filter%3E%3Crect width='420' height='420' filter='url(%23n)' opacity='.55'/%3E%3C/svg%3E")}
.text{max-width:640px;margin:0 auto;padding:0 24px 40px}
.start{min-height:calc(100svh - 58px);display:flex;flex-direction:column;justify-content:center;text-align:center;gap:16px;padding:24px 0}
.name{font-size:clamp(92px,27vw,190px);line-height:1.2;font-weight:700;color:#160b05}
h1{font-size:clamp(50px,15vw,92px);line-height:.98;font-weight:900;color:#8f1d0f}
.start p{font-size:clamp(16px,4.4vw,20px)}.start b{font-weight:700}
section{margin-bottom:34px}h2{font-size:25px;line-height:1.15;font-weight:900;color:#8f1d0f;margin-bottom:8px}
.b>*{margin-bottom:10px}.cite{font-size:16px;color:#4f3018;margin-top:3px}b{font-weight:700}ul{padding-left:20px}
p.c [lang=he]{display:inline-block;font-size:1.7em;line-height:1.5;font-weight:500}.big{font-size:21px}
footer p{margin-bottom:12px;font-size:17px}
@media(min-width:700px){body{font-size:21px}.roll{padding:24px 24px 40px}.rod{height:60px}.rod:before{left:18px}.rod:after{right:18px}.skin{margin:0 26px}.text{padding-bottom:64px}.name{font-size:min(24svh,190px)}h1{font-size:min(13svh,100px)}h2{font-size:29px}.cite{font-size:17px}.big{font-size:23px}section{margin-bottom:44px}.start{min-height:calc(100svh - 84px)}}
''',f'<div class="roll"><div class="rod"></div><div class="skin"><div class="text"><div class="start">{NAME}{H1}<div>{"".join(cover)}</div></div>'+''.join(sec(s) for p in panels for s in p)+foot+'</div></div><div class="rod"></div></div>')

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

# ---------- 13 a world of blocks: down from the grass through stone and deep rock to the lava
import tract_blocks as tb
PIC={'repent-before-its-too-late':'clock','jesus-god-is-to-be-feared':'bolt','jesus-loves-people':'heart','jesus-is-angry':'flame','hell-is-eternal':'flame','most-people-go-to-hell':'skull','he-who-sins-is-of-the-devil':'snake','all-scripture-is-to-be-believed':'book','love-the-truth-to-be-saved':'book','true-believers-love':'heart','believers-contend-i-e-fight':'sword','suicide-hell':'skull','christmas-is-a-lie':'tree','most-debt-is-ungodly':'coin','men-do-not-seek-god':'eye','fire-breathing-dragons':'flame','jesus-kills-babies':'sword','god-creates-people-for-hell':'flame','god-creates-people-for-heaven':'crown','jesus-deceives-people':'eye','spirit-of-god-is-seven-spirits':'torch','jerusalem-is-god':'crown','jesus-is-god':'crown','jesus-is-the-word-of-god':'book','true-pastors-expose-false-teachers':'torch','beware':'skull'}
pix=lambda n:f'<i class="i i-{n}" aria-hidden="true"></i>'
grounds=[('dirt',['stone','dirt']),('stone',['coal','iron','coal']),('deep',['gold','gem','ruby']),('nether',['glow','lava'])]
layers=''; k=0
for i,p in enumerate(panels):
    x=''
    for s in p:
        c=['sign','inv','book','tip'][k%4] if s['t'] else 'note'; k+=1 if s['t'] else 0
        x+=sec(s,c,head=f'<h2>{pix(PIC[s["id"]]) if s["id"] in PIC else ""}{topic(s["id"],s["t"])}</h2>' if s['t'] else '')
    layers+=f'<div class="lay l{i}">{f"""<div class="seam s{i}"></div>""" if i else ""}<div class="in">{x}</div></div>'
B1=''.join(f'<span><img src="{tb.png(tb.lettering(w,[b]))}" alt=""><i class="v">{w}</i></span> ' for w,b in (('JESUS','stone'),('KILLS!','red'))).strip()
cl='<svg class="cl" viewBox="0 0 1000 200" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path fill="#fff" d="M40 60h40v-20h80v20h60v20h40v20H20V80h20zM420 120h40v-20h100v20h40v20h-20v20H400v-20h20zM720 40h60V20h80v20h80v20h20v20H700V60h20z"/><path fill="#d8e8f8" d="M20 100h240v10H20zM400 160h180v10H400zM700 80h260v10H700z"/></svg>'
page('blocks','family=VT323&family=Jersey+15&family=Frank+Ruhl+Libre:wght@700','''
body{background:#1b1b1f;font:400 24px/1.16 VT323,"Courier New",monospace;color:#1a1a1a}i{font-style:normal}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-size:1.1em}[lang=el]{font-family:Georgia,serif;font-size:.8em}img,.lay,.land,.seam,.i,.sign,.end{image-rendering:pixelated}
.v{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}em,.b i:not(.i){font-style:italic}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#5b9df0,#a9d2ff 70%);text-align:center;padding:5svh 12px 0}
.sun{position:absolute;top:43svh;right:max(30px,8vw);width:76px;height:76px;background:#fff6b0;box-shadow:inset 0 0 0 9px #ffe25a,0 0 0 14px #ffffff38,0 0 0 32px #ffffff1f}.cl{position:absolute;left:0;top:2svh;width:100%;height:34svh;opacity:.92}
.land{position:absolute;left:0;right:0;bottom:0;height:576px;background:url('''+tb.png(tb.landscape())+''') 50% 100%/1920px 576px repeat-x}
h1{position:relative;z-index:1}h1 span{display:block}h1 img{display:block;margin:0 auto;width:auto;height:min(23.4vw,15.5svh)}h1 span+span{margin-top:-.3svh}
.say{position:relative;z-index:1;color:#fff;font-size:clamp(25px,6.9vw,38px);line-height:1.1;margin-top:2svh;text-shadow:2px 2px 0 #222}.say p+p{font-size:22px;margin-top:2px}.say p{background:#000a;display:table;margin:0 auto;padding:3px 10px}
.bar{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);display:grid;grid-template-columns:repeat(9,38px);background:#555;border:3px solid #111;box-shadow:inset 0 0 0 2px #999}.bar b{height:38px;border:3px solid #777;border-right-color:#444;border-bottom-color:#444;background:#8b8b8b;display:grid;place-items:center}.bar b:nth-child(3){outline:4px solid #fff;z-index:1}.bar .i{width:24px;height:24px}
.i{display:block;width:48px;height:48px;background:0 0/100% 100% no-repeat}'''+''.join(f'.i-{n}{{background-image:url({tb.icon(n)})}}' for n in tb.ART)+'''
.lay{position:relative;padding:34px 14px 66px;background-size:384px 384px;background-position:50% 0}.l0{background-image:linear-gradient(#0000,#0003),url('''+tb.png(tb.ground(31,*grounds[0],share=.06))+''');background-size:auto,384px}'''
+''.join(f'.l{i}{{background-image:url({tb.png(tb.ground(31+i,*grounds[i]))})}}.s{i}{{background-image:url({tb.png(tb.seam(40+i,grounds[i-1][0],grounds[i][0]))})}}' for i in (1,2,3))+'''
.seam{position:absolute;left:0;right:0;top:-48px;height:96px;background-size:1152px 96px;background-position:50% 0}
.in{position:relative;display:grid;gap:26px;max-width:1160px;margin:auto}.l1 .in,.l2 .in,.l3 .in{padding-top:44px}
h2{font:400 clamp(35px,9.8vw,46px)/.9 "Jersey 15",VT323,monospace;display:flex;gap:14px;align-items:center;margin-bottom:14px;overflow-wrap:anywhere}h2 a{overflow-wrap:break-word}h2 .i{flex:none}
.b>*+*{margin-top:14px}.cite{font-size:21px;margin-top:4px}b{font-weight:700}ul{padding-left:20px;list-style:square}.big{font-size:28px;line-height:1.12}
section{padding:20px 18px 22px}
.sign{background:linear-gradient(#c79f67b0,#c79f67b0),url('''+tb.png(tb.lay([['plank','plank'],['plank','plank']]))+''') 0 0/128px 128px;border:6px solid #59381a;box-shadow:inset 0 0 0 3px #d9b27a,0 9px 0 #0006;color:#1c0f04}
.inv{background:#c6c6c6;border:3px solid #111;box-shadow:inset 4px 4px 0 #fff,inset -4px -4px 0 #555,0 9px 0 #0006}.inv h2 .i{background-color:#8b8b8b;box-shadow:inset 3px 3px 0 #373737,inset -3px -3px 0 #fff;width:60px;height:60px;background-size:42px 42px;background-position:50% 50%}
.book{background:#f7efd8;border:9px solid #7a1f1a;box-shadow:inset 0 0 0 4px #d8c79c,0 0 0 3px #111,0 12px 0 #0006;margin:3px}.book h2{color:#7a1f1a}
.tip{background:#13061ff2;color:#eee;border:3px solid #111;box-shadow:inset 0 0 0 4px #5a1fb0,0 9px 0 #0006}.tip h2{color:#ffe14d;text-shadow:3px 3px 0 #4a3d00}.tip .cite{color:#7df3ee}
.note{background:#000c;color:#fff;text-align:center;border:3px solid #fff8;font-size:26px}.note ul{text-align:left}.note .c{text-align:center}
#beware{background:#16060a;color:#fff;border:6px solid #e0201b;box-shadow:0 0 0 4px #111,0 0 50px #ff6a00}#beware h2{color:#ff4436;text-shadow:4px 4px 0 #4a0806;font-size:clamp(80px,26vw,170px);flex-direction:column;gap:0}#beware h2 .i{width:.8em;height:.8em}#beware .c{text-align:center}#beware .cite{color:#7df3ee}
.end{height:144px;background:url('''+tb.png(tb.lay([['lava']*4]*2))+''') 0 0/288px 144px;border-top:6px solid #ffd83a;animation:fl 9s steps(48) infinite}@keyframes fl{to{background-position:288px 0}}
footer{background:#1b1b1f;color:#e8e8e8;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:21px}
@media(min-width:860px){.in{grid-template-columns:1fr 1fr;gap:34px}.note,#beware{grid-column:1/-1}.note{justify-self:center;max-width:900px}#beware .b{max-width:44em;margin:auto}section{padding:26px 28px 30px}body{font-size:27px}.cite{font-size:23px}.sun{top:22px}h1 img{height:min(13vw,17svh)}}
@media(prefers-reduced-motion:reduce){.end{animation:none}}
''',f'<header><div class="sun"></div>{cl}<div class="land"></div><h1>{topic("JESUS KILLS!",B1)}</h1><div class="say">{"".join(cover)}</div><div class="bar" aria-hidden="true">'+''.join(f'<b>{pix(n)}</b>' for n in ['sword','book','flame','heart','skull','torch','crown','eye','clock'])+f'</div></header><main>{layers}</main><div class="end"></div>{foot}')

# ---------- 14 through a green portal: starry space, a garage lab, another planet (Daniel 2026-12-27: "a rick and morty themed
# tract"; the look is that kind of cartoon's, the drawings are our own: no characters, logo or lettering from the show)
def blob(cx,cy,rad,sd,n=40,wob=.05,sq=1):
    """A closed wobbly outline."""
    r=random.Random(sd); ph=[(r.uniform(0,6.3),r.uniform(.4,1)) for _ in range(4)]; q=[]
    for i in range(n):
        a=math.tau*i/n; k=1+wob*sum(w*math.sin((j+3)*a+f) for j,(f,w) in enumerate(ph)); q.append((cx+rad*k*math.cos(a),cy+sq*rad*k*math.sin(a)))
    mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); m=mid(q[-1],q[0]); d=f'M{m[0]:.0f} {m[1]:.0f}'
    for i in range(n): e=mid(q[i],q[(i+1)%n]); d+=f'Q{q[i][0]:.0f} {q[i][1]:.0f} {e[0]:.0f} {e[1]:.0f}'
    return d+'Z'
def arm(turn,r0,r1,wide,sd,twist=2.3):
    """One arm of the swirl, thick in the middle and pointed at its ends."""
    r=random.Random(sd); a,b=[],[]
    for i in range(19):
        t=i/18; an=turn+twist*math.pi*t; rad=r0+(r1-r0)*t**.8; w=wide*math.sin(math.pi*t)**.7*(1+r.uniform(-.14,.14))*(.4+.6*t)
        a.append(((rad+w)*math.cos(an),(rad+w)*math.sin(an))); b.append(((rad-w)*math.cos(an),(rad-w)*math.sin(an)))
    q=a+b[::-1]; mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2); m=mid(q[-1],q[0]); d=f'M{m[0]:.0f} {m[1]:.0f}'
    for i in range(len(q)): e=mid(q[i],q[(i+1)%len(q)]); d+=f'Q{q[i][0]:.0f} {q[i][1]:.0f} {e[0]:.0f} {e[1]:.0f}'
    return d+'Z'
def portal(cls='portal'):
    r=random.Random(3); drops=''.join(f'<circle cx="{k*math.cos(a):.0f}" cy="{k*math.sin(a):.0f}" r="{r.uniform(3,11):.0f}"/>' for a,k in ((r.uniform(0,6.3),r.uniform(272,310)) for _ in range(26)))
    arms=lambda n,c,r0,r1,w,sd,o=0:f'<path fill="{c}" d="{"".join(arm(math.tau*i/n+o,r0,r1,w,sd+i) for i in range(n))}"/>'
    return (f'<svg class="{cls}" viewBox="-320 -320 640 640" aria-hidden="true"><circle r="312" fill="url(#pg)"/><g fill="#8dfc4a">{drops}</g><path fill="#37b51f" d="{blob(0,0,268,5)}"/><path fill="#6fe832" d="{blob(0,0,250,6)}"/>'
            f'<g class="spin">{arms(5,"#3fc022",20,238,19,30)}{arms(5,"#b6ff6e",12,240,13,40,.6)}{arms(4,"#f0ffc4",6,190,7,50,.25)}<path fill="#f4ffd6" d="{blob(0,0,30,8,20,.08)}"/></g></svg>')
DEF='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="pg"><stop offset=".78" stop-color="#6dff2e" stop-opacity=".75"/><stop offset="1" stop-color="#6dff2e" stop-opacity="0"/></radialGradient><linearGradient id="bm" x2="0" y2="1"><stop stop-color="#c9ff7a"/><stop offset="1" stop-color="#c9ff7a" stop-opacity="0"/></linearGradient></defs></svg>'
def stars(sd,n,w,h):
    r=random.Random(sd); o=''
    for i in range(n):
        x,y,k=r.uniform(8,w-8),r.uniform(8,h-8),r.uniform(1,2.6); c=r.choice(['#fff','#fff','#ffe9a8','#a9e8ff','#ffb8e6'])
        o+=f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{k:.1f}' fill='{c}'/>" if i%6 else f"<path fill='{c}' d='M{x:.0f} {y-9:.0f}q1.500 7.500 9 9q-7.500 1.500-9 9q-1.500-7.500-9-9q7.500-1.500 9-9z'/>"
    return ('url("data:image/svg+xml,'+f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'>{o}</svg>".replace('<','%3C').replace('>','%3E').replace('#','%23')+'")')
K='#17122e'; G=f'stroke="{K}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
def flask(x,y,s,c,kind=0,tilt=0):
    body=['M-9 -92C-8 -74 -9 -62 -10 -56C-22 -44 -44 -14 -41 -4C-38 3 38 3 41 -4C44 -14 21 -44 10 -56C8 -64 9 -76 9 -92Z','M-10 -92C-9 -80 -10 -72 -10 -66C-44 -56 -46 -4 -18 0C-6 2 8 2 18 0C46 -4 44 -56 10 -66C10 -74 9 -82 10 -92Z','M-15 -92C-14 -60 -15 -30 -14 -12C-13 2 13 2 14 -12C15 -34 14 -62 15 -92Z'][kind]
    fill=['M-31 -26C-18 -31 -4 -20 10 -26C20 -30 27 -27 30 -26C37 -17 42 -9 41 -4C38 3 -38 3 -41 -4C-42 -9 -37 -18 -31 -26Z','M-35 -36C-22 -42 -6 -30 8 -36C20 -41 30 -38 35 -36C38 -18 32 -2 18 0C8 2 -6 2 -18 0C-32 -2 -38 -18 -35 -36Z','M-14 -58C-6 -63 4 -53 14 -58C15 -40 14 -24 14 -12C13 2 -13 2 -14 -12C-15 -26 -14 -42 -14 -58Z'][kind]
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><path fill="#e9fbffcc" {G} d="{body}"/><path fill="{c}" d="{fill}"/><path fill="none" {G} d="{body}M-16 -93C-8 -96 8 -95 16 -92"/><circle cx="-6" cy="-12" r="4" fill="#fff" opacity=".8"/><circle cx="7" cy="-20" r="2.600" fill="#fff" opacity=".8"/></g>'
def world(x,y,rad,c,d,ring='',sd=1):
    R=f'<path fill="none" stroke="{K}" stroke-width="17" d="M{x-rad*1.7:.0f} {y+rad*.35:.0f}C{x-rad*1.2:.0f} {y+rad*.95:.0f} {x+rad*1.5:.0f} {y+rad*.1:.0f} {x+rad*1.65:.0f} {y-rad*.45:.0f}"/><path fill="none" stroke="{ring}" stroke-width="8" d="M{x-rad*1.7:.0f} {y+rad*.35:.0f}C{x-rad*1.2:.0f} {y+rad*.95:.0f} {x+rad*1.5:.0f} {y+rad*.1:.0f} {x+rad*1.65:.0f} {y-rad*.45:.0f}"/>' if ring else ''
    return f'<path fill="{c}" {G} d="{blob(x,y,rad,sd,18,.02)}"/><path fill="{d}" d="{blob(x-rad*.35,y-rad*.3,rad*.2,sd+1,10,.1)}{blob(x+rad*.3,y+rad*.42,rad*.26,sd+2,10,.1)}{blob(x+rad*.42,y-rad*.4,rad*.12,sd+3,10,.1)}"/>{R}'
def stalk(x,y,h,c,look=0,s=1):
    """A plant with an eye."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path fill="none" stroke="{K}" stroke-width="17" stroke-linecap="round" d="M0 4C-18 {-h*.3:.0f} 16 {-h*.6:.0f} 0 {-h}"/><path fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" d="M0 4C-18 {-h*.3:.0f} 16 {-h*.6:.0f} 0 {-h}"/>'
            f'<path fill="{c}" {G} d="M-4 {-h*.35:.0f}C-34 {-h*.35-26:.0f} -46 {-h*.35-4:.0f} -48 {-h*.35+8:.0f}C-32 {-h*.35+14:.0f} -16 {-h*.35+10:.0f} -4 {-h*.35:.0f}Z"/><path fill="{c}" {G} d="{blob(0,-h-18,31,h,14,.05)}"/><circle cx="{look*.4}" cy="{-h-18}" r="19" fill="#fff" {G}/><circle cx="{look}" cy="{-h-17}" r="6.500" fill="{K}"/></g>')
def saucer(x,y,s): return f'<g transform="translate({x} {y}) rotate(-7) scale({s})"><path fill="url(#bm)" opacity=".7" d="M-38 24L-86 190L92 190L40 24Z"/><path fill="#bdf4ff" {G} d="M-42 -4C-44 -58 40 -62 44 -4Z"/><path fill="#a8a3bd" {G} d="M-96 8C-70 -18 72 -20 98 6C74 40 -70 42 -96 8Z"/><path fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" d="M-24 -20C-24 -34 -14 -41 -6 -42"/><g fill="#ffe14d" {G}><circle cx="-56" cy="11" r="8"/><circle cx="-18" cy="17" r="8"/><circle cx="22" cy="17" r="8"/><circle cx="60" cy="10" r="8"/></g></g>'
def strip(name,sky,art): return f'<svg class="st {name}" viewBox="0 0 800 230" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect x="-800" width="2400" height="230" fill="{sky}"/>{art}</svg>'
board=lambda y:f'<path fill="#a9713f" {G} d="M-820 {y}C-300 {y-4} 300 {y+5} 1620 {y-2}V{y+17}C1000 {y+21} 200 {y+14} -820 {y+18}Z"/>'
jars=[flask(250,150,1.05,'#6fe832',0),flask(330,150,.9,'#ff5fb4',1),flask(392,150,1,'#ffd83a',2),flask(450,150,1.2,'#35c9ff',0),flask(545,150,1,'#ff7a2e',1)]
more=''.join(flask(x,150,s,c,k) for x,s,c,k in ((-330,1,'#ff5fb4',0),(-240,.9,'#6fe832',2),(-150,1.1,'#ffd83a',1),(-40,1,'#35c9ff',0),(60,.9,'#ff7a2e',2),(150,1.1,'#b07bff',1),(640,.9,'#6fe832',2),(730,1.1,'#ff5fb4',0),(840,1,'#35c9ff',1),(950,1,'#ffd83a',0),(1060,.9,'#6fe832',1),(1130,1,'#ff7a2e',2)))
lab=strip('lab','#8fb5ad','<g stroke="#7da39b" stroke-width="6">'+''.join(f'<path d="M{x} 0V230"/>' for x in range(-760,1600,110))+'</g>'+more+''.join(jars)+board(150)+f'<path fill="none" {G} d="M180 168V230M620 168V230"/>')
tools=strip('lab','#8fb5ad','<g stroke="#7da39b" stroke-width="6">'+''.join(f'<path d="M{x} 0V230"/>' for x in range(-760,1600,110))+'</g>'
  +f'<g id="tl"><path fill="#c9c9d6" {G} d="M250 36C232 44 230 70 248 78L246 150C246 164 268 164 268 150L266 78C284 70 282 44 264 36V60H250Z"/><path fill="#ff5a3c" {G} d="M330 90H352V160C352 170 330 170 330 160Z"/><path fill="#c9c9d6" {G} d="M336 90V34L341 26L346 34V90Z"/><path fill="#a9713f" {G} d="M424 70H440L444 160C444 168 420 168 420 160Z"/><path fill="#8d8aa5" {G} d="M396 36C420 30 450 32 472 42L470 68C446 62 420 62 398 68Z"/><path fill="#ffe14d" {G} d="M528 84C528 40 590 40 590 84C590 104 574 108 574 124H544C544 108 528 104 528 84Z"/><path fill="#c9c9d6" {G} d="M546 126H572V146H546Z"/><path fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" d="M542 80C542 68 548 62 556 60"/></g><use href="#tl" x="420"/><use href="#tl" x="-420"/><use href="#tl" x="840"/>'+board(190))
hill=lambda c,y,sd:f'<path fill="{c}" {G} d="M-820 240V{y}'+''.join(f'Q{x+100} {y-random.Random(sd+x).uniform(16,62):.0f} {x+200} {y+random.Random(sd+x+1).uniform(-8,14):.0f}' for x in range(-820,1620,200))+'V240Z"/>'
alien=strip('ali','#ff9ec4',world(610,60,34,'#ffe9a8','#e8c46a',sd=4)+world(190,54,20,'#b9f0ff','#7cc7de',sd=9)+world(-160,70,40,'#c9b6ff','#9c82e8','#ffe14d',sd=5)+world(1010,64,38,'#9dffb8','#52cf7d','#ff5fb4',sd=6)+hill('#b85cc9',176,7)+''.join(stalk(x,206,h,c,l) for x,h,c,l in ((290,70,'#4fd1a1',7),(400,104,'#ffb02e',-6),(520,62,'#4fd1a1',-8),(40,90,'#ffb02e',6),(-190,70,'#4fd1a1',8),(740,96,'#4fd1a1',-7),(930,66,'#ffb02e',-8),(1130,92,'#4fd1a1',-8)))+hill('#7a3aa8',214,20))
space=strip('spc','none',world(196,120,50,'#ff8a5c','#d95f36','#ffe14d',sd=2)+saucer(470,90,.8)+world(690,130,30,'#7fe3ff','#38a9d6',sd=3)+world(-120,90,44,'#c9b6ff','#9c82e8',sd=5)+world(980,100,52,'#9dffb8','#52cf7d','#ff5fb4',sd=6))
drip=lambda c,sd:'<svg class="drip" viewBox="0 0 1200 70" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><path fill="'+c+f'" stroke="{K}" stroke-width="5" d="M-1210 -8V18'+''.join(f'q{9} {(q:=random.Random(sd+x).uniform(16,46)):.0f} {20} {q:.0f}q{11} 0 {17} {-q:.0f}q{6} {-9} {13} 0' for x in range(-1210,2410,50))+'V-8Z"/></svg>'
ST={'flask':flask(50,98,.98,'#6fe832',0),'round':flask(50,98,.98,'#ff5fb4',1),'world':f'<g transform="translate(50 50) scale(.86) translate(-50 -50)">{world(50,50,33,"#ff8a5c","#d95f36","#ffe14d",sd=2)}</g>','eye':stalk(56,96,46,'#4fd1a1',-6),'saucer':saucer(50,52,.5).replace('opacity=".7"','opacity="0"'),
 'fire':f'<path fill="#ff7a2e" {G} d="M50 95C20 95 8 74 18 52C23 40 33 36 31 12C47 20 53 34 51 48C58 42 60 32 57 22C80 38 92 60 84 78C78 91 66 95 50 95Z"/><path fill="#ffe14d" d="M50 90C38 88 34 76 42 64C47 57 49 53 49 48C61 60 69 73 62 83C59 88 55 90 50 90Z"/>','bolt':f'<path fill="#ffe14d" {G} d="M62 5L22 55H45L34 96L80 41H55L72 5Z"/>','heart':f'<path fill="#ff4a5c" {G} d="M50 90C8 58 6 34 20 22C33 11 46 20 50 33C54 20 68 11 81 22C95 34 92 58 50 90Z"/>'}
STK={'repent-before-its-too-late':'saucer','jesus-god-is-to-be-feared':'bolt','jesus-loves-people':'heart','jesus-is-angry':'bolt','hell-is-eternal':'fire','he-who-sins-is-of-the-devil':'eye','love-the-truth-to-be-saved':'flask','works-must-be-present':'round','true-believers-love':'heart','suicide-hell':'fire','christmas-is-a-lie':'flask','self-love-self-esteem-is-no-virtue':'eye','men-do-not-seek-god':'world','jesus-creates-evil':'bolt','fire-breathing-dragons':'fire','god-creates-people-for-hell':'fire','jesus-deceives-people':'eye','he-is-holy-gods':'world','there-is-only-one-god':'world','jesus-died-for-all-men':'heart','jesus-was-virgin-born-twice':'saucer','true-pastors-expose-false-teachers':'flask'}
cut={'christmas-is-a-lie':tools,'he-is-holy-gods':alien}; layers=''; k=0
for i,p in enumerate(panels):
    x=''
    for s in p:
        if s['id'] in cut: x+=cut[s['id']]
        ic=f'<svg class="stk" viewBox="0 0 100 100" aria-hidden="true">{ST[STK[s["id"]]]}</svg>' if s['id'] in STK else ''
        x+=sec(s,f'pn c{k%6} w{k%4}',head=f'<h2>{ic}{topic(s["id"],s["t"])}</h2>' if s['t'] else ''); k+=1
    layers+=f'<div class="lay l{i}">{[space,lab,alien,""][i]}{drip(["#1d1650","#1d1650","#8fb5ad","#f08ab8"][i],60+i) if i else ""}<div class="in">{x}</div></div>'
page('portal','family=Rubik+Wet+Paint&family=Slackey&family=Mali:ital,wght@0,500;0,700;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#1d1650;color:#17122e;font:500 18px/1.42 Mali,"Comic Sans MS",cursive}[lang=he]{font-family:"Frank Ruhl Libre",serif}[lang=el]{font-family:Georgia,serif}
header{position:relative;min-height:100svh;overflow:hidden;background:'''+stars(1,70,420,420)+''',radial-gradient(circle at 50% 46%,#4a2f9c,#1d1650 60%,#120d38);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3svh;padding:20px 14px;text-align:center;container-type:inline-size}
.po{position:relative;display:grid;place-items:center;width:min(100cqw,76svh);aspect-ratio:1}.portal{position:absolute;inset:-5%;width:110%;height:110%}.spin{animation:sp 26s linear infinite}@keyframes sp{to{transform:rotate(-360deg)}}
h1{position:relative;font:400 min(27cqw,20svh)/.94 "Rubik Wet Paint",Slackey,cursive;color:#fff36b;-webkit-text-stroke:min(3.6cqw,2.7svh) #17122e;paint-order:stroke fill;transform:rotate(-4deg)}h1 span+span{color:#ff5fb4}
.say{position:relative;background:#fff;border:4px solid #17122e;border-radius:255px 25px 225px 25px/25px 225px 25px 255px;padding:12px 22px;font-size:clamp(18px,5cqw,25px);line-height:1.3}.say p+p{font-size:16.5px}
.lay{position:relative;padding:0 14px 70px;overflow-x:clip}.l0{background:'''+stars(2,70,420,420)+''',#1d1650}.l1{background:repeating-linear-gradient(90deg,#8fb5ad 0 104px,#7da39b 104px 110px)}.l2{background:linear-gradient(#7a3aa8,#5a2a8c)}.l3{background:linear-gradient(#43c425,#218a14)}
.st{display:block;width:920px;height:264px;margin:0 0 0 calc(50% - 460px);overflow:visible}.in .st{grid-column:1/-1;margin-top:10px}
.drip{position:absolute;top:0;left:0;width:100%;height:58px}.l3{padding-top:84px}
.in{display:grid;grid-template-columns:minmax(0,1fr);gap:26px;max-width:1140px;margin:22px auto 0}
.pn{position:relative;background:var(--c);border:4px solid #17122e;padding:22px 20px 24px;box-shadow:5px 7px 0 #17122e70}
.w0{border-radius:255px 22px 225px 22px/22px 225px 22px 255px}.w1{border-radius:22px 225px 22px 255px/255px 22px 225px 22px}.w2{border-radius:26px 190px 30px 210px/200px 26px 190px 24px}.w3{border-radius:200px 30px 180px 28px/26px 190px 30px 210px}
.c0{--c:#c9f8ff}.c1{--c:#fff6ae}.c2{--c:#ffd6ea}.c3{--c:#dcffc0}.c4{--c:#e8deff}.c5{--c:#ffe2c0}
h2{font:400 clamp(24px,6.7vw,32px)/1.14 Slackey,cursive;display:flex;align-items:center;gap:12px;margin-bottom:14px}h2 a{overflow-wrap:break-word}.stk{flex:none;width:70px;height:70px;overflow:visible}
.b>*+*{margin-top:14px}.cite{font-size:16.5px;margin-top:4px}b{font-weight:700}ul{padding-left:20px}.big{font-size:21px;line-height:1.3}.plain{text-align:center;font-size:19px}.plain ul{text-align:left;font-size:18px}
#beware{background:#17122e;color:#fff;border-color:#b6ff6e;box-shadow:0 0 40px #b6ff6e}#beware h2{font:400 clamp(48px,16.500vw,170px)/1 "Rubik Wet Paint",Slackey,cursive;color:#8dfc4a;justify-content:center}#beware .c{text-align:center}
.out{position:relative;background:linear-gradient(#218a14,#120d38);display:grid;place-items:center;overflow:hidden;height:300px;margin-top:-1px}.out .portal{position:relative;inset:auto;width:290px;height:290px}
footer{background:#120d38;color:#fff;padding:26px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16px}
@media(min-width:860px){.in{grid-template-columns:repeat(2,minmax(0,1fr));gap:36px;margin-top:34px}.plain,#beware{grid-column:1/-1}.plain{justify-self:center;max-width:900px}#beware .b{max-width:44em;margin:auto}.pn{padding:30px 34px 34px}body{font-size:20px}.cite{font-size:18px}.po{width:min(64cqw,74svh)}h1{font-size:min(19cqw,24svh);-webkit-text-stroke-width:min(2.4cqw,3svh)}}
@media(prefers-reduced-motion:reduce){.spin{animation:none}}
''',f'{DEF}<header><div class="po">{portal()}{H1}</div><div class="say">{"".join(cover)}</div></header><main>{layers}</main><div class="out">{portal()}</div>{foot}')

# ---------- 15 dinosaurs, with behemoth and leviathan (Daniel 2026-12-27). Nothing in it may suggest an age before man: a man stands beside
# behemoth, "which I made along with you" (Job 40:15). The drawings are ours, in tract_creatures.py.
import tract_creatures as tc
def dstrip(art,h=330): return f'<svg class="st" viewBox="0 0 900 {h}" aria-hidden="true">{art}</svg>'
def many(i,seed,y,c,s,step,x0=-760,x1=1640,dy=8):
    r=random.Random(seed); o=''; x=x0
    while x<x1: o+=tc.use(i,round(x),round(y+r.uniform(-dy,dy)),round(s*r.uniform(.8,1.15),2),c,r.choice((1,-1))); x+=step*r.uniform(.7,1.3)
    return o
river=dstrip(tc.hills('#8fbf7a',190,3)+many('pa',4,214,'#5f9a5c',.62,330)+tc.hills('#6aa35a',250,5)+tc.put(tc.behemoth(),400,300,.78)+tc.put(tc.man(),592,300,.78)+many('fa',6,300,'#3d7a45',.5,190)+tc.waves('#4aa3b5',300,7)+tc.waves('#2f8297',314,8)+tc.use('re',215,322,.95,'#3c7a3a')+tc.use('re',820,324,1,'#3c7a3a',-1)+tc.use('re',-120,324,1,'#3c7a3a')+tc.use('re',1130,322,.9,'#3c7a3a'))
herd=dstrip(tc.hills('#d9b56a',170,8)+many('pa',9,190,'#8aa05a',.5,360)+tc.hills('#c79a4c',240,12)+tc.put(tc.plated(),610,292,.78,-1)+tc.put(tc.horned(),285,316,.82)+tc.put(tc.horned('#9c8a4a','#6f6130','#e6d79c','#7d6d36'),1130,300,.7,-1)+tc.put(tc.plated('#7d8f4a','#5a6a30','#e0dca0','#647438','#c94f2c'),-250,306,.75)+many('fa',10,326,'#7b8a3c',.45,170))
sky=dstrip(tc.put(tc.flyer(),300,130,.95)+tc.put(tc.flyer('#5a4a6a','#8a789c'),610,80,.55,-1)+tc.put(tc.flyer('#5a4a6a','#8a789c'),-160,90,.7)+tc.put(tc.flyer(),1080,110,.85,-1)+many('fa',11,296,'#7b8a3c',.75,150)+many('pa',12,300,'#6d7f38',.8,420),310)
sea=dstrip(tc.waves('#2f8297',215,12)+tc.put(tc.leviathan(),430,262,.86)+tc.waves('#23718a',250,14)+tc.waves('#185a72',284,15),330)
hunt=dstrip(tc.hills('#a8482a',190,30)+many('pa',31,210,'#7a2e22',.62,300)+tc.hills('#7a2e22',262,33)+tc.put(tc.rex(),470,308,.86)+tc.put(tc.rex('#7d5a34','#573b1e','#e0c08a','#573b1e'),1180,304,.7,-1)+tc.put(tc.rex('#7d5a34','#573b1e','#e0c08a','#573b1e'),-230,304,.7)+many('fa',34,326,'#4a1c1c',.6,150))
fish=lambda x,y,s,c,fl=1:tc.put(f'<path fill="{c}" d="{tc.limb([(-34,0,3),(-14,0,11),(10,0,13),(34,0,4)])}M-30 0L-56 -17Q-48 0 -56 17Z"/><circle cx="22" cy="-3" r="2.500" fill="#fff"/>',x,y,s,fl)
deep=dstrip(tc.put(tc.leviathan('#3c8a6a','#e6dca6','#27664c','#f0b23c',False),440,250,.72,-1)+fish(700,110,.8,'#f0b23c')+fish(770,160,.6,'#f0b23c')+fish(640,190,.55,'#ff8a5c')+fish(-60,120,.9,'#ff8a5c',-1)+fish(1020,130,.9,'#f0b23c',-1)+fish(1090,190,.6,'#ff8a5c',-1)+''.join(tc.use('re',x,316,1.1,c) for x,c in ((60,'#1f7a6a'),(820,'#2a8f78'),(-200,'#2a8f78'),(1040,'#1f7a6a'),(-420,'#1f7a6a'),(1300,'#2a8f78')))+tc.hills('#0f4257',300,41,up=14),330)
b64=lambda s:'url("data:image/svg+xml,'+s.replace('"',"'").replace('<','%3C').replace('>','%3E').replace('#','%23')+'")'
back=lambda c:b64(f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="26"><path fill="{c}" d="M2 26Q3 8 16 0Q28 9 30 26ZM33 26Q34 15 44 9Q54 16 56 26Z"/></svg>')
scale=lambda c,w=28:b64(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{w}" viewBox="0 0 28 28"><g fill="none" stroke="{c}" stroke-width="2"><path d="M0 0Q0 14 14 14Q28 14 28 0M-14 14Q-14 28 0 28Q14 28 14 14Q14 28 28 28Q42 28 42 14"/></g></svg>')
PET={'repent-before-its-too-late':(tc.flyer(),50,62,.25),'jesus-god-is-to-be-feared':(tc.rex(),47,92,.24),'hell-is-eternal':(f'<path fill="#ff7a1f" d="{tc.limb([(0,0,24),(-4,-30,26),(10,-62,13),(0,-92,1)])}{tc.limb([(-16,-8,14),(-26,-40,9),(-22,-66,1)])}{tc.limb([(18,-8,14),(30,-36,8),(32,-58,1)])}"/><path fill="#ffd23a" d="{tc.limb([(0,4,14),(2,-20,14),(6,-48,1)])}"/>',50,82,.85),'believers-contend-ie-fight':(tc.horned(),48,88,.25),'fire-breathing-dragons':(tc.leviathan(fire=False),64,76,.165),'most-people-go-to-hell':(tc.track('#5a3a1c'),50,82,1.4)}
cutd={'christmas-is-a-lie':sky,'he-is-holy-gods':deep}; layers=''; k=0
for i,p in enumerate(panels):
    x=''
    for s in p:
        if s['id'] in cutd: x+=cutd[s['id']]
        ic=''
        if s['id'] in PET: g,a,b,z=PET[s['id']]; ic=f'<svg class="pet" viewBox="0 0 100 100" aria-hidden="true">{tc.put(g,a,b,z)}</svg>'
        x+=sec(s,f'pn c{k%5}',head=f'<h2>{ic}{topic(s["id"],s["t"])}</h2>' if s['t'] else ''); k+=1
    layers+=f'<div class="lay l{i}">{[river,herd,sea,hunt][i]}<div class="in">{x}</div></div>'
front=(f'<svg class="scene" viewBox="0 0 900 560" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{tc.plants()}</defs>'+tc.hills('#f0b45c',210,50,low=600)+tc.put(tc.behemoth('#c98f45','#b57d38','#d9a55a','#bd8540'),240,312,.55)+many('pa',51,268,'#e6ab50',.56,250)
  +tc.hills('#7fa04a',330,52,low=600)+many('pa',53,370,'#5c8a45',1,390)+tc.hills('#4f7f3f',430,54,low=600)+tc.put(tc.rex(),415,520,1.02)+many('fa',55,540,'#2f6338',1.05,120)+many('fa',56,580,'#1d4a2c',1.3,130,dy=14)+'</svg>')
page('dinosaurs','family=Rammetto+One&family=Bree+Serif&family=Signika:wght@400;700&family=Frank+Ruhl+Libre:wght@700','''
body{background:#5f9a5c;color:#2a1d0e;font:400 19px/1.42 Signika,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}[lang=el]{font-family:Georgia,serif}em,i{font-style:italic}
header{position:relative;height:100svh;min-height:620px;overflow:hidden;background:radial-gradient(circle at 74% 47%,#fff3b8 0 72px,#ffe08a 73px 74px,#ffd98a00 230px),linear-gradient(#f7cf7a,#fbe3a4 60%);text-align:center;padding:5.500svh 10px 0}
.scene{--k:min(62svh,560px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.607);margin-left:calc(var(--k)*-.8035);overflow:visible}
h1{position:relative;font:400 min(22.500vw,14svh)/1 "Rammetto One",cursive;filter:drop-shadow(2px 0 0 #fff6da) drop-shadow(-2px 0 0 #fff6da) drop-shadow(0 2px 0 #fff6da) drop-shadow(0 -2px 0 #fff6da) drop-shadow(0 5px 0 #2f4a1e)}h1 span{display:block;color:#0000;-webkit-background-clip:text;background-clip:text;background-image:'''+scale('#2f5a2a')+''',linear-gradient(#7fb04a,#3d7a35)}h1 a{color:inherit}h1 span+span{background-image:'''+scale('#7a1c10')+''',linear-gradient(#e8622e,#b02a16)}
.say{position:relative;z-index:1;font-size:clamp(20px,5.600vw,30px);line-height:1.25;margin-top:2svh;font-weight:700}.say p+p{font-size:17px;font-weight:400}
.lay{position:relative;padding:0 14px 76px;overflow-x:clip}.l0{background:linear-gradient(#1d4a2c 0,#1d4a2c 4px,#cfe6b8 5px,#cfe6b8 200px,#2f8297 332px,#2f8297 420px,#3f7a4c 760px)}.l1{background:linear-gradient(#f3dfa2 0,#f3dfa2 180px,#c79a4c 330px,#b98a3e)}.l2{background:linear-gradient(#bfe3e0 0,#bfe3e0 180px,#185a72 330px,#0f4257)}.l3{background:linear-gradient(#ffb45c 0,#f58a42 180px,#4a1c1c 330px,#2e1016)}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible}.in .st{grid-column:1/-1;margin-top:-30px}
.in{display:grid;grid-template-columns:minmax(0,1fr);gap:62px;max-width:1140px;margin:52px auto 0}
.pn{position:relative;background:#fdf3d7;border-radius:10px 10px 16px 16px;padding:0 18px 20px;box-shadow:0 6px 0 #0003}.pn:before{content:"";position:absolute;left:14px;right:14px;top:-25px;height:26px;background:var(--p) 50% 0/64px 26px round}
.c0{--h:#4d7a3a;--s:'''+scale('#5f9148')+''';--p:'''+back('#e2643c')+'''}.c1{--h:#a8472a;--s:'''+scale('#c25c3a')+''';--p:'''+back('#f0b23c')+'''}.c2{--h:#1f6f78;--s:'''+scale('#32878f')+''';--p:'''+back('#e2643c')+'''}.c3{--h:#8a5a1f;--s:'''+scale('#a5722f')+''';--p:'''+back('#4d8a7c')+'''}.c4{--h:#6a4560;--s:'''+scale('#83597a')+''';--p:'''+back('#f0b23c')+'''}
h2{font:400 clamp(24px,6.700vw,31px)/1.12 "Bree Serif",serif;color:#fff8e4;background:var(--s),var(--h);margin:0 -18px 16px;padding:14px 18px;border-radius:10px 10px 0 0;display:flex;align-items:center;gap:12px;text-shadow:0 0 4px var(--h),0 0 4px var(--h),0 0 6px var(--h),0 0 6px var(--h)}.pet{flex:none;width:76px;height:76px;background:#fdf3d7;border-radius:50%;border:3px solid #fff8e4;overflow:hidden}
.b>*+*{margin-top:14px}.cite{font-size:17px;margin-top:4px}b{font-weight:700}ul{padding-left:20px}.big{font-size:22px;line-height:1.3}.plain{text-align:center;font-size:20px;padding-top:20px}.plain ul{text-align:left}
#beware{background:#1c0c0c;color:#fdf0d0}#beware h2{background:none;font:400 clamp(46px,14.500vw,130px)/1.1 "Rammetto One",cursive;color:#ff6a2e;justify-content:center;text-shadow:none;padding:24px 0 6px;margin-bottom:8px}#beware .c{text-align:center}
.end{display:block;width:100%;height:210px;background:#2e1016}footer{background:#1d4a2c;color:#fdf3d7;padding:20px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.in{grid-template-columns:repeat(2,minmax(0,1fr));gap:64px 36px}.plain,#beware{grid-column:1/-1}.plain{justify-self:center;max-width:900px;padding:30px 40px}#beware .b{max-width:44em;margin:auto}#beware{padding-bottom:40px}body{font-size:20.500px}.cite{font-size:18px}h1{font-size:min(11.400vw,17svh)}h1 span{display:inline-block;padding:0 .08em}.st{width:1100px;margin-left:calc(50% - 550px)}header{background:radial-gradient(circle at 78% 44%,#fff3b8 0 90px,#ffe08a 91px 92px,#ffd98a00 330px),linear-gradient(#f7cf7a,#fbe3a4 60%)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main><svg class="end" viewBox="0 0 900 210" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{many("fa",61,170,"#3a2a1c",1.1,130)}{many("fa",62,205,"#1d4a2c",1.25,110)}</svg>{foot}')

# ---------- 16 the horses of Zechariah 1 (Daniel 2026-12-27: "a horse themed tract", "there's also horses in zechariah 1, and they are God").
# Darwin's article is docs/atc/horses/. The pictures: Zechariah 1:8 at the top, 1:10, the chariots of 6:1-3, the horses of fire of 2 Kings 2:11,
# Habakkuk 3:15 (the sea), and the white horses of Revelation 19:14. Each panel has the color of one of the horses.
import tract_horses as th
LIB={}
def once(art,*a):
    """Each horse and branch is written once in the page and used many times."""
    k=(art.__name__,repr(a)); LIB.setdefault(k,(f'h{len(LIB)}',art(*a))); return f'<use href="#{LIB[k][0]}"/>'
head=lambda k,i=1: once(th.head,k,i%2+1 if k in (th.WHITE,) else 1,.9)
steed=lambda k,g,i=1: once(th.horse,k,g,1)
sprig=lambda i,leaf,light: once(th.myrtle,i%4+1,leaf,light,'#f6efe0',250,(40,-36,22,-24)[i%4])
hp=tc.put
def night(sd,n,w=900,h=330,x0=-900,x1=1800):
    r=random.Random(sd); return ''.join(f'<circle cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.choice((1,1,1.5,2.2))}" fill="{r.choice(("#fff","#dfe4ff","#ffe9b8"))}"/>' for _ in range(n))
DAPPLE=('#9d9fb4','#6d6f88','#d5d7e4','#4e5068','#5d5f78')
def herdline(y,row): return ''.join(hp(steed(k,g,i+1),x,y+dy,s) for i,(k,g,x,dy,s) in enumerate(row))
earth=dstrip(night(1,170,h=190)+tc.hills('#25305f',190,3)+tc.hills('#1c2650',232,5)+herdline(258,((th.SORREL,'walk',-420,0,.62),(th.RED,'walk',-140,-6,.62),(th.WHITE,'walk',130,-4,.62),(th.WHITE,'walk',760,-6,.62),(th.RED,'walk',1040,0,.62),(th.SORREL,'walk',1330,-4,.62)))+tc.hills('#141c3f',276,7)+herdline(312,((th.SORREL,'walk',320,2,.84),(th.RED,'walk',548,0,.84)))+tc.hills('#0e1430',318,9,up=8))
def mount(x,w,h,c,l): return f'<path fill="{c}" d="M{x-w} 340L{x-w*.62:.0f} {340-h*.55:.0f}L{x-w*.4:.0f} {340-h*.62:.0f}L{x-w*.12:.0f} {340-h}L{x+w*.1:.0f} {340-h*.9:.0f}L{x+w*.34:.0f} {340-h*.6:.0f}L{x+w*.62:.0f} {340-h*.5:.0f}L{x+w} 340Z"/><path fill="{l}" d="M{x-w*.12:.0f} {340-h}L{x+w*.1:.0f} {340-h*.9:.0f}L{x+w*.34:.0f} {340-h*.6:.0f}L{x+w*.62:.0f} {340-h*.5:.0f}L{x+w} 340L{x+w*.4:.0f} 340L{x+w*.16:.0f} {340-h*.45:.0f}L{x+w*.02:.0f} {340-h*.6:.0f}Z"/>'
bronze=dstrip(mount(130,330,300,'#7a4a1e','#c08a3e')+mount(800,340,310,'#6e421a','#b67f36')+mount(-520,300,220,'#5d3716','#8f6028')+mount(1420,300,230,'#5d3716','#8f6028')+''.join(hp(once(th.chariot,'#8a5524','#e2b052',k),x,316-d,s) for k,x,d,s in ((th.WHITE,-60,14,.5),(DAPPLE,-330,14,.5),(th.BLACK,230,10,.66),(th.RED,540,2,.8)))+tc.hills('#3a2114',320,12,up=8))
flame=dstrip(tc.P('#d23a0c',''.join(tc.limb([(x,330,30),(x-20,290,24),(x+6,250-h*.4,13),(x-10,215-h,1)]) for x,h in ((x,random.Random(x).uniform(0,60)) for x in range(-880,1780,44))))+tc.P('#ff8a1f',''.join(tc.limb([(x,336,24),(x-12,304,17),(x+6,276-h*.3,9),(x-4,250-h*.6,1)]) for x,h in ((x,random.Random(x+1).uniform(0,50)) for x in range(-860,1780,38))))+hp(th.chariot('#ff8a1f','#ffe45c',th.FIRE),330,268,.86)+hp(once(th.horse,th.FIRE,'run',5,True),610,290,.98)+hp(once(th.horse,th.FIRE,'run',5,True),-140,270,.7)+hp(once(th.horse,th.FIRE,'run',5,True),1030,280,.8)
  +tc.P('#ffd84a',''.join(tc.limb([(x,340,15),(x-6,322,10),(x+4,302-h*.3,1)]) for x,h in ((x,random.Random(x+2).uniform(0,50)) for x in range(-860,1780,30)))))
foam=lambda x,y,s:hp(tc.P('#e6f4f2',tc.limb([(-70,8,1),(-40,-8,9),(-8,-2,11),(26,-10,10),(64,6,1)])),x,y,s)
surf=dstrip(tc.waves('#1d5a6c',186,14)+hp(steed(th.WHITE,'run'),150,262,.8)+hp(steed(th.SORREL,'run'),-190,270,.8)+hp(steed(th.WHITE,'run'),1010,268,.85)+tc.waves('#17495c',244,16)+hp(steed(th.RED,'run'),470,300,1.12)+''.join(foam(x,y,s) for x,y,s in ((400,290,1),(560,284,.9),(110,250,.7),(960,256,.8),(-240,256,.7),(230,262,.5)))+tc.waves('#103748',292,17))
three=dstrip(night(5,90,h=300)+hp(head(th.WHITE,4),345,90,.5)+hp(head(th.SORREL,5),440,96,.54)+hp(head(th.RED,6),532,100,.6)+tc.hills('#0f3142',318,3,up=16)+''.join(hp(sprig(i,'#1c5a48','#3a8a6a'),x,336,.6) for i,(x,b) in enumerate(((330,-20),(385,10),(655,24),(740,-14),(250,-30),(150,20),(860,18),(40,-10),(960,26),(-90,16),(1080,-18),(-220,-16),(1200,16)))))
rays=lambda cx,cy,n,L,c,o:f'<g fill="{c}" opacity="{o}">'+''.join(f'<path d="M{cx} {cy}L{cx+L*math.cos(a-.045):.0f} {cy+L*math.sin(a-.045):.0f}L{cx+L*math.cos(a+.045):.0f} {cy+L*math.sin(a+.045):.0f}Z"/>' for a in (math.tau*i/n for i in range(n)))+'</g>'
puff=lambda c,y,sd,R:tc.P(c,''.join(tc.limb([(x-R,y+q,R*.62),(x,y-R*.3+q,R),(x+R,y+q,R*.62)]) for x,q in ((x,random.Random(sd+x).uniform(-12,16)) for x in range(-900,1800,int(R*1.5)))))
heaven=dstrip(rays(450,60,28,1500,'#fff1c2',.35)+''.join(hp(head(th.WHITE,i+11),x,y,s) for i,(x,y,s) in enumerate(((120,120,.42),(870,120,.42),(-160,110,.42),(1150,110,.42),(270,104,.48),(1010,100,.48),(0,100,.48),(360,92,.55),(1280,100,.5),(500,84,.66))))+puff('#e8d9c8',292,3,46)+puff('#c9a9a0',318,8,40)+tc.P('#4a0f14','M-900 336H1800V360H-900Z'),330)
cuth={'christmas-is-a-lie':flame,'he-is-holy-gods':three}; layers=''; k=0
for i,p in enumerate(panels):
    x=''
    for s in p:
        if s['id'] in cuth: x+=cuth[s['id']]
        x+=sec(s,f'pn c{k%4}',head=f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else ''); k+=1
    layers+=f'<div class="lay l{i}">{[earth,bronze,surf,heaven][i]}<div class="in">{x}</div></div>'
moon='<circle cx="640" cy="60" r="34" fill="#f6efd6"/><circle cx="640" cy="60" r="60" fill="#f6efd6" opacity=".12"/><circle cx="640" cy="60" r="100" fill="#f6efd6" opacity=".07"/>'
front=('<svg class="scene" viewBox="0 0 900 560" aria-hidden="true">'+night(9,240,h=420)+tc.hills('#222b5c',330,21,low=620,up=60,step=210)+tc.hills('#1a2249',400,22,low=620,up=50,step=190)
  +''.join(hp(head(k,i+21),x,y,s) for i,(k,x,y,s) in enumerate(((th.WHITE,-330,260,.4),(th.SORREL,-190,250,.44),(th.RED,-60,232,.48),(th.WHITE,95,205,.55),(th.SORREL,235,170,.64),(th.WHITE,342,135,.74))))+hp(head(th.RED,1),500,118,.95)
  +''.join(hp(sprig(i,'#174a3c','#2f7a5e'),x,590,round(L/250,2),1 if (b>0)==(i%2==0) else -1) for i,(x,L,b) in enumerate(((250,230,-30),(300,170,20),(590,150,-14),(650,270,30),(705,200,-20),(770,330,34),(850,250,-26),(930,340,30),(1010,240,-20),(1100,310,26),(1190,230,-20),(1290,300,24),(190,190,24),(120,260,-26),(40,200,20),(-50,270,-24),(-150,210,18),(-240,280,-20),(-340,220,20),(-440,270,-18),(-540,220,16),(1400,240,-18),(1500,300,20))))
  +''.join(hp(sprig(i,'#103529','#1f5c48'),x,600,round(L/250,2)) for i,(x,L,b) in enumerate((x,random.Random(x).uniform(110,170),random.Random(x+9).uniform(-26,26)) for x in range(-800,1700,62)))+'</svg>')
front=front.replace('aria-hidden="true">','aria-hidden="true"><defs>'+''.join(f'<g id="{i}">{a}</g>' for i,a in LIB.values())+'</defs>',1)
page('horses','family=Bellefair&family=Alegreya:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#10163a;color:#f5ecd9;font:500 20px/1.4 Alegreya,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0b1030,#1f2a63 62%,#141b45);text-align:center;padding:4svh 10px 0}
.scene{--k:min(64svh,600px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.607);margin-left:calc(var(--k)*-.8035);overflow:visible}
h1{position:relative;z-index:1;font:400 min(27vw,15svh)/.86 Bellefair,serif;color:#f5ecd9;-webkit-text-stroke:.018em currentColor;text-shadow:0 0 .2em #0b1030}h1 span{display:block}h1 span+span{color:#ea4a30}
.say{position:relative;z-index:1;font-size:clamp(19px,5.250vw,30px);line-height:1.22;margin-top:1.200svh;text-shadow:0 0 8px #0b1030,0 0 8px #0b1030}.say p+p{font-size:18px}
.lay{position:relative;padding:0 14px 76px;overflow-x:clip}.l0{background:linear-gradient(#0b1030,#1f2a63 240px,#0e1430 340px,#141b45)}.l1{background:linear-gradient(#e8a052,#c8703a 150px,#3a2114 330px,#24140e)}.l2{background:linear-gradient(#8fb8b8,#3f8090 170px,#103748 330px,#0a2636)}.l3{background:linear-gradient(#ffe7a8,#f0b86a 150px,#c9a9a0 300px,#4a0f14 336px,#2a080c)}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{grid-column:1/-1;margin-top:-6px}
.in{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;max-width:1140px;margin:34px auto 0}
.pn{position:relative;background:var(--g);color:var(--t);padding:24px 22px 26px;outline:1.500px solid var(--r);outline-offset:-8px;box-shadow:0 6px 18px #0006}
.c0{--g:#f3ead8;--t:#231a1c;--r:#b3271c;--h:#9c1c14}.c1{--g:#7c1712;--t:#fbeedd;--r:#e9a65a;--h:#ffd58a}.c2{--g:#e3b67a;--t:#2a1608;--r:#7a3f16;--h:#5e2408}.c3{--g:#14131d;--t:#f0ebe2;--r:#8d8ba6;--h:#f3ead8}
h2{font:400 clamp(28px,7.600vw,36px)/1.06 Bellefair,serif;color:var(--h);-webkit-text-stroke:.014em currentColor;margin-bottom:14px}
.b>*+*{margin-top:13px}.cite{font-size:18px;margin-top:3px}ul{padding-left:20px}.big{font-size:23px;line-height:1.28}.plain{text-align:center;font-size:21px}.plain ul{text-align:left}
#beware{--g:#14060a;--t:#f8e9da;--r:#ea4a30}#beware h2{font-size:clamp(72px,21vw,170px);line-height:1;text-align:center;color:#ea4a30}#beware .c{text-align:center}
footer{background:#1a0508;color:#f5ecd9;padding:34px 20px 46px;display:grid;gap:10px;text-align:center;font-size:18px}
@media(min-width:860px){.in{grid-template-columns:repeat(2,minmax(0,1fr));gap:36px;margin-top:44px}.plain,#beware{grid-column:1/-1}.plain{justify-self:center;max-width:900px;padding:34px 44px}.pn{padding:32px 36px 36px}#beware .b{max-width:42em;margin:auto}body{font-size:22px}.cite{font-size:19.500px}h1{font-size:min(15vw,22svh);line-height:1}h1 span{display:inline-block;padding:0 .08em}.st{width:1100px;margin-left:calc(50% - 550px)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')

# ---------- 17 a secret file (Daniel 2026-12-27: "a spy themed tract"). Black bars lie over the statements and draw back by themselves as they come
# into view; without scripts, or for readers who want no motion, there are no bars. The drawings are ours, in tract_spy.py.
import tract_spy as sp
desk=dstrip(hp(sp.case(),690,150,1)+hp(sp.camera(),300,190,1.05)+hp(sp.glass(),470,190,.95)+hp(sp.key(),-60,210,1)+hp(sp.phones(),-330,180,1.3)+hp(sp.case(),1040,160,.9)+hp(sp.key(),900,270,.7)+hp(sp.glass(),1330,170,1)+hp(sp.camera(),-620,190,1),310)
pic=lambda k,x,y,a,z=1.15:hp(sp.photo(k,a),x,y,z)
wall_=[(-640,92),(-420,60),(-190,88),(60,58),(300,88),(450,48),(610,96),(850,60),(1080,92),(1320,56)]
board=dstrip(''.join(pic(k,x,y+78,a) for (x,y),k,a in zip(wall_,('bridge','door','steps','street','door','steps','bridge','street','door','steps'),(4,-6,3,-4,-5,3,6,-3,5,-4)))+sp.string(wall_)+sp.string([(300,88),(420,330)])+sp.string([(610,96),(470,330)])+sp.string([(60,58),(170,330)])+sp.string([(850,60),(730,330)])+''.join(hp(sp.pin(),x,y) for x,y in wall_),300)
alley=dstrip(sp.city(3,300,'#1b2a38','#e9b84a',lo=120,hi=250,share=.16)+sp.city(5,320,'#101a24','#ffd36a',lo=40,hi=150,share=.1)+sp.light(550,40,math.pi/2,.5,320,'#ffe9a0',.28)+'<ellipse cx="560" cy="318" rx="170" ry="15" fill="#ffe9a0" opacity=".45"/>'+sp.P('#05080b','M532 318L300 332L330 336L572 322Z')+hp(sp.agent(),562,320,.76)+hp(sp.lamp(278),516,320,1)+sp.light(1240,40,math.pi/2,.5,320,'#ffe9a0',.2)+hp(sp.lamp(278),1206,320)+sp.light(-160,40,math.pi/2,.5,320,'#ffe9a0',.2)+hp(sp.lamp(278),-194,320),322)
safe=dstrip(''.join(sp.R(x,0,4,330,'#0e1a22') for x in range(-900,1800,150))+sp.R(-900,296,2700,40,'#0a141b')+hp(sp.vault(),450,160,.86)+sp.beams(6,26,0,330),330)
listen=dstrip(''.join(sp.L(f'M{x} {160-h}V{160+h}','#2fae8f',6,'opacity=".55"') for x,h in ((x,abs(60*math.sin(x/37)*math.sin(x/91)+38*math.sin(x/17))*.9+5) for x in range(-890,1790,16)))+hp(sp.recorder(),450,200,1)+hp(sp.phones(),770,190,1.3)+hp(sp.phones(),110,190,1.3),310)
sirens=dstrip(sp.light(180,330,-math.pi/2-.5,.09,620,o=.28)+sp.light(420,330,-math.pi/2+.42,.09,620,o=.28)+sp.light(900,330,-math.pi/2-.35,.09,620,o=.24)+sp.light(-300,330,-math.pi/2+.3,.09,620,o=.24)+sp.light(1300,330,-math.pi/2+.3,.09,620,o=.24)+sp.city(13,330,'#3a1016','#ffb347',lo=70,hi=210,share=.12)+sp.city(15,336,'#1a080b','#ffb347',lo=20,hi=110,share=.08),330)
cuts={'christmas-is-a-lie':alley,'he-is-holy-gods':listen}; layers=''; k=0
KIND=[['paper','card','wire'],['paper','card','wire','blue'],['night','blue','paper'],['paper','card']]
for i,p in enumerate(panels):
    x=''; n=0
    for s in p:
        if s['id'] in cuts: x+=cuts[s['id']]
        kd='slip' if not s['t'] else KIND[i][n%len(KIND[i])]; n+=1
        fix=f'<svg class="fix" viewBox="-60 -60 120 120" aria-hidden="true">{sp.pin() if i==1 else hp(sp.clip(),-4,4)}</svg>' if i==1 or n%3==1 else ''
        x+=sec(s,f'pn {kd} r{k%4}',head=fix+(f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else '')); k+=1
    layers+=f'<div class="lay l{i}">{[desk,board,safe,sirens][i]}<div class="in">{x}</div></div>'
rough='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="3" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 6.500" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="a"/><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="8" result="e"/><feDisplacementMap in="a" in2="e" scale="4"/></filter></svg>'
page('spy','family=Saira+Stencil+One&family=Special+Elite&family=Courier+Prime:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#2a1c13;color:#1b1a18;font:400 17.500px/1.42 "Courier Prime",Courier,monospace}[lang=he]{font-family:"Frank Ruhl Libre",serif}[lang=el]{font-family:Georgia,serif}em,i{font-style:italic}b{font-weight:700}
header{position:relative;min-height:100svh;overflow:hidden;background:radial-gradient(ellipse 90% 60% at 50% 34%,#b07a45,#5d3b22 60%,#23160e);display:grid;place-items:center;padding:52px 14px 40px;container-type:inline-size}
.file{position:relative;width:min(94cqw,900px);height:min(82svh,660px);background:linear-gradient(100deg,#d9b777,#e8cc92 40%,#dcbb7d);border-radius:4px 12px 10px 4px;box-shadow:0 18px 40px #000a,inset 0 0 0 1px #b08d4f;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4svh;text-align:center;padding:20px 10px}
.file:before{content:"";position:absolute;left:18px;top:-30px;width:42%;height:31px;background:#d9b777;border-radius:12px 12px 0 0;box-shadow:inset 0 1px 0 #f3deb0}.file:after{content:"";position:absolute;z-index:-1;left:4.500%;right:3.500%;top:4%;bottom:3.500%;background:#f6f1e3;border-radius:3px;transform:rotate(.900deg);box-shadow:0 2px 7px #0005}.file{z-index:0}
h1{font:400 min(25.500cqw,17svh)/.9 "Saira Stencil One",Impact,sans-serif;color:#b81414;border:min(2.200cqw,13px) solid;border-radius:14px;padding:.12em .16em .1em;transform:rotate(-7deg);filter:url(#ink);text-transform:uppercase}
.say{position:relative;background:#fbf7ea;padding:20px 18px 16px;box-shadow:0 4px 10px #0005;transform:rotate(1.500deg);font-size:clamp(17px,4.700cqw,25px);line-height:1.35;max-width:88%}.say p+p{font-size:16px}.say .cl{position:absolute;left:-10px;top:-34px;width:44px;height:70px}
.obj{position:absolute;overflow:visible;pointer-events:none;filter:drop-shadow(5px 9px 5px #0008)}.o1{width:min(44cqw,300px);right:-4cqw;bottom:-3svh}.o2{width:min(26cqw,170px);left:4cqw;bottom:2svh}
.lay{position:relative;padding:0 14px 76px;overflow-x:clip}.l0{background:linear-gradient(#1c110a,#4a2f1d 300px,#3a2417)}.l1{background:radial-gradient(#8a6236 1.200px,#0000 1.700px) 0 0/13px 17px,radial-gradient(#d3a86f 1px,#0000 1.600px) 5px 8px/19px 13px,#b98a55;box-shadow:inset 0 0 0 9px #4a2f1d}.l2{background:linear-gradient(#22333f,#13212b 300px,#0c161d)}.l3{background:linear-gradient(#5a0f16,#a32a1c 170px,#ce5a24 290px,#1a080b 336px,#12060a)}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{grid-column:1/-1;margin-top:-6px}.l1 .in .st{background:linear-gradient(#0d1a26,#2c4658);box-shadow:0 0 0 100vmax #0d1a26;clip-path:inset(0 -100vmax)}
.in{display:grid;grid-template-columns:minmax(0,1fr);gap:38px;max-width:1140px;margin:40px auto 0}
.pn{position:relative;padding:30px 20px 24px;box-shadow:0 5px 14px #0006}.r0{transform:rotate(-.700deg)}.r1{transform:rotate(.600deg)}.r2{transform:rotate(-.400deg)}.r3{transform:rotate(.900deg)}
.fix{position:absolute;z-index:2;pointer-events:none;width:76px;height:76px;left:50%;margin-left:-38px;top:-32px}.l0 .fix,.l2 .fix,.l3 .fix{left:auto;right:16px;margin:0;top:-34px;width:62px;height:62px}
.l1 .pn:before{content:"";position:absolute;pointer-events:none;z-index:1;left:50%;top:-52px;height:56px;border-left:3px solid #c01f1f;transform:rotate(9deg);transform-origin:50% 100%;filter:drop-shadow(2px 3px 0 #0003)}.l1 .r1:before,.l1 .r3:before{transform:rotate(-10deg)}
.paper{background:#fbf7ea}.card h2{border-bottom:2px solid #d9534f;padding-bottom:7px}.card{background:repeating-linear-gradient(#0000 0 27px,#a9c4dc77 27px 28px),#fffdf4}.wire{background:#efd98f;border:2px solid #7a5a1c;outline:1px solid #7a5a1c;outline-offset:-8px}.blue{background:linear-gradient(#ffffff14 1px,#0000 1px) 0 0/22px 22px,linear-gradient(90deg,#ffffff14 1px,#0000 1px) 0 0/22px 22px,#163f73;color:#eef5ff;border:2px solid #9fc3ee}
.night{background:repeating-linear-gradient(#0000 0 3px,#00000038 3px 4px),radial-gradient(#0f3d22,#06160d);color:#c8ffd6}.night:after,#beware:after{content:"";position:absolute;inset:9px;pointer-events:none;--c:#6dffa0;background:linear-gradient(var(--c),var(--c)) 0 0/26px 2px,linear-gradient(var(--c),var(--c)) 0 0/2px 26px,linear-gradient(var(--c),var(--c)) 100% 0/26px 2px,linear-gradient(var(--c),var(--c)) 100% 0/2px 26px,linear-gradient(var(--c),var(--c)) 0 100%/26px 2px,linear-gradient(var(--c),var(--c)) 0 100%/2px 26px,linear-gradient(var(--c),var(--c)) 100% 100%/26px 2px,linear-gradient(var(--c),var(--c)) 100% 100%/2px 26px;background-repeat:no-repeat}
h2{font:400 clamp(22px,6.200vw,28px)/1.24 "Special Elite","Courier Prime",monospace;margin-bottom:14px}h2 a{background:linear-gradient(currentColor,currentColor) 100% 50%/0 100% no-repeat;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:.06em .1em 0;margin-left:-.1em}
.js h2:not(.on) a{background-size:100% 100%}.js h2.on a{transition:background-size .7s .25s cubic-bezier(.6,0,.3,1)}
.b>*+*{margin-top:14px}.cite{font-size:16.500px;margin-top:4px}ul{padding-left:20px}.big{font-size:19px;line-height:1.34}.slip{text-align:center;font-size:18px;background:#fbf7ea}.slip ul{text-align:left;font-size:17px}
#beware{background:#0c0607;color:#f6e8e0;transform:none}#beware:after{--c:#ff4a3a}#beware h2{font:400 clamp(64px,19.500vw,170px)/1 "Saira Stencil One",Impact,sans-serif;color:#ff4a3a;text-align:center;margin:6px 0 14px}#beware h2 a{padding:0;margin:0}#beware .c{text-align:center}
footer{background:#12060a;color:#f1e6d6;padding:24px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16px}
@media(min-width:860px){.in{grid-template-columns:repeat(2,minmax(0,1fr));gap:46px 40px;margin-top:50px}.slip,#beware{grid-column:1/-1}.slip{justify-self:center;max-width:900px;padding:34px 44px 28px}.pn{padding:38px 36px 32px}#beware .b{max-width:44em;margin:auto}body{font-size:19px}.cite{font-size:17.500px}.st{width:1100px;margin-left:calc(50% - 550px)}h1{font-size:min(15.500cqw,25svh)}.file{width:min(80cqw,1040px)}h1 span{display:inline-block;padding:0 .06em}.o1{width:min(17cqw,230px);right:1cqw;bottom:-2svh}.o2{width:150px;left:2cqw;bottom:4svh}}
''',f'{rough}<header><div class="file">{H1}<div class="say"><svg class="cl" viewBox="-20 -56 48 124" aria-hidden="true">{sp.clip()}</svg>{"".join(cover)}</div></div><svg class="obj o2" viewBox="-34 -34 170 70" aria-hidden="true"><g transform="rotate(-14)">{sp.key()}</g></svg><svg class="obj o1" viewBox="-76 -76 240 240" aria-hidden="true">{sp.glass()}</svg></header><main>{layers}</main>{foot}',js='''<script>
if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
document.documentElement.className='js';
const o=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');o.unobserve(e.target)}}),{rootMargin:'0px 0px -14% 0px'});
document.querySelectorAll('h2').forEach(h=>h.closest('#beware')?h.classList.add('on'):o.observe(h));
addEventListener('beforeprint',()=>document.documentElement.className='')}
</script>
''')

# ---------- 18 stage lights (Daniel 2026-12-27: "a kpop demon hunters themed tract"): a concert at night. What it leaves out, and why, is at the top of tract_stage.py.
import tract_stage as tg
moonlit='<circle cx="330" cy="82" r="150" fill="#ffd9f0" opacity=".09"/><circle cx="330" cy="82" r="62" fill="#ffe9d6"/>'
people=dstrip(tg.beams(3,-10,17,330)+tg.crowd(5,150,'#2a1250',k=.7)+tg.crowd(6,235,'#160830',k=1.05),330)
seoul=dstrip(night(12,120,h=170)+moonlit+tc.P('#3c1a66','M-900 340V210Q-700 130 -500 200T-100 190Q160 60 420 150T900 190Q1100 120 1300 190T1800 180V340Z')+hp(tg.tower('#22104a','#ff9ad2'),520,176,.95)+sp.city(23,300,'#2a1250','#ffcf70',lo=50,hi=150,share=.3)+sp.city(27,322,'#170a33','#ff9ad2',lo=14,hi=80,share=.16)
  +''.join(hp(tg.roof(w,'#0d0620','#c86bff'),x,y) for x,y,w in ((450,300,120),(660,312,84),(240,312,84),(-160,304,110),(1080,304,110),(-560,308,120),(1480,308,120))),330)
music=dstrip('<defs><linearGradient id="eq" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="60" y2="300"><stop stop-color="#ffd35c"/><stop offset=".5" stop-color="#ff4fa8"/><stop offset="1" stop-color="#9a5cff"/></linearGradient></defs>'+tg.bars(4,300,230)+''.join(hp(tg.speaker(),x,302,s) for x,s in ((210,1),(690,1),(-150,1.1),(1050,1.1),(-560,1),(1460,1)))+tg.R(-900,300,2700,10,'#6b3fb0'),312)
blades=dstrip('<defs>'+tg.DEFS+'</defs>'+tg.flames(3,330,190,'#4a1a86')+''.join(f'<g transform="translate({x} {y}) rotate({180+a}) scale({s})">{tg.sword(c)}</g>' for x,y,a,s,c,t in ((450,34,0,.62,tg.GOLD,tg.PINK),(330,30,-7,.5,tg.PINK,tg.VIOLET),(570,30,7,.5,tg.PINK,tg.VIOLET),(150,20,-4,.46,tg.CYAN,tg.PINK),(750,20,4,.46,tg.CYAN,tg.PINK),(-90,30,-6,.5,tg.PINK,tg.VIOLET),(990,30,6,.5,tg.PINK,tg.VIOLET),(-330,20,3,.46,tg.GOLD,tg.PINK),(1230,20,-3,.46,tg.GOLD,tg.PINK),(-560,30,-4,.5,tg.CYAN,tg.PINK),(1460,30,4,.5,tg.CYAN,tg.PINK)))+tg.flames(5,334,110,'#2a0d55')+tg.flames(8,340,60,'#13062b'),335)
lamps=dstrip(''.join(hp(tg.lantern(c),x,y,s) for x,y,s,c in ((450,150,1.15,'#ff4fa8'),(310,190,.85,'#ffb347'),(590,190,.85,'#9a5cff'),(170,140,.95,'#ff7ad0'),(730,140,.95,'#ffb347'),(30,190,.8,'#9a5cff'),(870,190,.8,'#ff4fa8'),(-120,150,1,'#ffb347'),(1020,150,1,'#ff7ad0'),(-280,190,.85,'#ff4fa8'),(1180,190,.85,'#9a5cff'),(-440,140,.95,'#9a5cff'),(1340,140,.95,'#ffb347'))),300)
finale=dstrip(''.join(tg.burst(*a) for a in ((450,110,95,tg.GOLD),(250,160,60,tg.PINK),(640,150,66,tg.CYAN),(60,90,80,tg.VIOLET),(850,90,80,tg.PINK),(-200,140,90,tg.GOLD),(1120,140,90,tg.GOLD),(-480,100,80,tg.CYAN),(1390,100,80,tg.VIOLET)))+tg.confetti(7,150,-880,1780,10,270)+tg.crowd(15,275,'#0d0620',k=.95),330)
cutg={'christmas-is-a-lie':music,'he-is-holy-gods':lamps}; layers=''; k=0
for i,p in enumerate(panels):
    x=''
    for s in p:
        if s['id'] in cutg: x+=cutg[s['id']]
        x+=sec(s,f'pn {("glass","card","gold")[k%3] if s["t"] else "glass"}',head=f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else ''); k+=1
    layers+=f'<div class="lay l{i}">{[people,seoul,blades,finale][i]}<div class="in">{x}</div></div>'
front=('<svg class="scene" viewBox="0 0 900 560" aria-hidden="true"><defs>'+tg.DEFS+'</defs>'+tg.beams(1,-330,13,1000,-500,1400,.2)+'<ellipse cx="450" cy="446" rx="330" ry="46" fill="#ff4fa8" opacity=".35"/>'+tg.beams(2,440,9,900,-300,1200,.16,False)
  +tg.P('#3a1670','M-900 560V452Q450 404 1800 452V560Z')+tg.L('M-900 452Q450 404 1800 452','#ff9ad2',6)+tg.L('M-900 470Q450 422 1800 470','#9a5cff',4)+''.join(tg.C(x,447-23*(1-((x-450)/1350)**2)+26,6,'#fff3bd') for x in range(-870,1800,48))
  +'<g class="mid">'+''.join(f'<g transform="translate({x} {y}) rotate({180+a}) scale({s})">{tg.sword(c)}</g>' for x,y,a,s,c,t in ((x,y,a,s,c,0) for x,y,a,s,c in ((312,206,-17,.54,tg.CYAN),(588,206,17,.54,tg.CYAN),(450,176,0,.63,tg.GOLD))))+'</g><g class="wide">'+''.join(f'<g transform="translate({x} {y}) rotate({180+a}) scale({s})">{tg.sword(c)}</g>' for x,y,a,s,c in ((10,60,-9,.9,tg.PINK),(-130,90,-15,.8,tg.CYAN),(890,60,9,.9,tg.PINK),(1030,90,15,.8,tg.CYAN)))+'</g>'+'<ellipse cx="450" cy="430" rx="120" ry="17" fill="#fff" opacity=".5"/>'+tg.crowd(9,500,k=1.05,low=640)+'</svg>')
page('stage','family=Black+Han+Sans&family=Do+Hyeon&family=Gothic+A1:wght@500;800&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0d0620;color:#f6eeff;font:500 17.500px/1.5 "Gothic A1",sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}[lang=el]{font-family:Georgia,serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(ellipse 90% 60% at 50% 74%,#b03aa0,#4a1a86 45%,#0000 80%),linear-gradient(#120729,#2a1060 60%,#0d0620);text-align:center;padding:4.500svh 10px 0}
.wide{display:none}.scene{--k:min(66svh,620px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.607);margin-left:calc(var(--k)*-.8035);overflow:visible}
h1{position:relative;z-index:1;font:400 min(27.500vw,16.500svh)/.88 "Black Han Sans",Impact,sans-serif;filter:drop-shadow(0 0 2px #fff) drop-shadow(0 0 14px #ff4fa8) drop-shadow(0 4px 0 #3a0f6b)}h1 span{display:block;color:#0000;background:linear-gradient(172deg,#fff 18%,#ffc2e6 38%,#ff4fa8 56%,#b45cff 82%);-webkit-background-clip:text;background-clip:text;padding:.04em 0}h1 a{color:inherit}h1 span+span{background-image:linear-gradient(172deg,#fffbe0 18%,#ffd35c 44%,#ff9a3c 64%,#ff4fa8 90%)}
.say{position:relative;z-index:1;font-size:clamp(15.500px,4.300vw,28px);line-height:1.35;margin-top:1.200svh;text-shadow:0 0 6px #120729,0 0 10px #120729,0 0 14px #120729}.say p+p{font-size:16px}
.lay{position:relative;padding:0 14px 76px;overflow-x:clip}.l0{background:linear-gradient(#5a2196,#a03a9c 150px,#160830 300px,#1d0c3f)}.l1{background:linear-gradient(#2a1060,#b0408f 260px,#0d0620 332px,#1b0b3a)}.l2{background:linear-gradient(#ffd9a0,#e0569c 120px,#6a2aa8 230px,#13062b 334px,#1f0d45)}.l3{background:linear-gradient(#1a0a3a,#5a2196 240px,#0d0620 334px)}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{grid-column:1/-1}
.in{display:grid;grid-template-columns:minmax(0,1fr);gap:24px;max-width:1140px;margin:30px auto 0}
.pn{position:relative;padding:24px 20px 26px;border-radius:20px;border:2.500px solid #0000}
.glass{background:linear-gradient(#241048,#1a0b38) padding-box,linear-gradient(135deg,#ff4fa8,#9a5cff 50%,#6fe7ff) border-box;box-shadow:0 0 22px #ff4fa840}.glass h2{color:#ffb3dc}
.card{background:linear-gradient(120deg,#ffe3f3,#f0e4ff 30%,#dff4ff 55%,#fff3d6 80%,#ffe3f3) padding-box,linear-gradient(135deg,#fff,#d9a8ff,#fff) border-box;color:#26113f;box-shadow:0 8px 22px #0007}.card h2{color:#a3107a}
.gold{background:radial-gradient(circle at 0 50%,#0000 11px,#ffd98a 12px) 0 0/51% 100% no-repeat,radial-gradient(circle at 100% 50%,#0000 11px,#ffd98a 12px) 100% 0/51% 100% no-repeat;border:0;border-radius:12px;color:#2b1205;padding:26px 24px 28px}.gold:before{content:"";position:absolute;inset:8px 18px;border:1.500px dashed #a8561c;border-radius:6px;pointer-events:none}.gold h2{color:#8a1458}
h2{font:400 clamp(26px,7.200vw,33px)/1.1 "Do Hyeon","Gothic A1",sans-serif;margin-bottom:13px}
.b>*+*{margin-top:13px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:20px;line-height:1.36}.plain{text-align:center;font-size:18.500px}.plain ul{text-align:left}
#beware{background:linear-gradient(#0d0620,#0d0620) padding-box,linear-gradient(135deg,#ffd35c,#ff4fa8,#9a5cff) border-box;color:#f6eeff;border-radius:20px;border:3px solid #0000;box-shadow:0 0 44px #ff4fa880}#beware:before{content:none}#beware h2{font:400 clamp(54px,17.500vw,190px)/1 "Black Han Sans",Impact,sans-serif;text-align:center;color:#ff4fa8;text-shadow:0 0 22px #ff4fa8a0;margin-bottom:8px}#beware .c{text-align:center}
footer{background:#0d0620;color:#f6eeff;padding:26px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16px}
@media(min-width:860px){.in{grid-template-columns:repeat(2,minmax(0,1fr));gap:32px;margin-top:40px}.plain,#beware{grid-column:1/-1}.plain{justify-self:center;max-width:900px;padding:32px 44px}.pn{padding:32px 36px 34px}#beware .b{max-width:44em;margin:auto}body{font-size:19px}.cite{font-size:17.500px}h1{font-size:min(17vw,25svh)}h1 span{display:inline-block;padding:.04em .08em}.st{width:1100px;margin-left:calc(50% - 550px)}.wide{display:inline}.mid{display:none}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')

# ---------- 19 the horses of Revelation (Daniel 2026-12-27: "please also make your first horse idea into a tract"): the white horse and the armies of
# heaven (19:11-16), then a part of the page for each of the four horses (6:1-8), and the sixth seal (6:12-13). An old engraving on parchment, set in
# columns like an old Bible, to look nothing like the Zechariah tract (16). No rider is drawn; the drawings are in tract_revelation.py.
import tract_revelation as tv
LIB={}
rsteed=lambda k,x,y,s,w='':f'<g transform="translate({x} {y}) scale({s})">{once(tv.steed,k,0,0,1,w)}</g>'
rcloud=lambda y,sd,s,c='#fffaf0',ink=tv.INK:''.join(f'<g transform="translate({x} {round(y+random.Random(sd+x).uniform(-9,14)*s)}) scale({round(s*random.Random(x).uniform(.9,1.12),2)})">{once(tv.cloud,0,0,1,j%3+1,c,ink)}</g>' for j,x in enumerate(range(-950,1851,round(185*s))))
first=dstrip(tv.lines(6,250,tv.INK,11,seed=4,o=.35)+rcloud(215,3,.6)+tv.ground(292,'#efe3c6',tv.INK,2)+rsteed(tv.SNOW,430,300,1.02)+hp(tv.cut(tv.crown()),470,62,.72)+hp(tv.cut(tv.bow()),600,120,.85)+hp(tv.dust(0,0,1,'#fffaf0',tv.INK),720,292,-.6) +rsteed(tv.SNOW,-260,298,.9)+rsteed(tv.SNOW,1190,298,.9),340)
second=dstrip(tv.lines(6,240,'#2a0606',9,seed=6,o=.55)+tv.P('#5e0d0d','M-900 262'+'l40 -26l22 14l30 -44l26 38l36 -20l30 30l44 -14l42 22'*10+'V340H-900Z')+tv.ground(296,'#4a0a0a','#e9b9a0',5)+rsteed(tv.CRIMSON,440,304,1.06,'w')+f'<g transform="translate(330 118) rotate(-62) scale(.82)">{tv.cut(tv.blade(),"w")}</g>'+rsteed(tv.CRIMSON,-250,300,.9,'w')+rsteed(tv.CRIMSON,1180,300,.9,'w'),340)
third=dstrip(tv.lines(6,250,'#cfc6b4',10,seed=8,o=.3)+tv.ground(292,'#2a2724','#cfc6b4',7)+rsteed(tv.JET,430,300,1.04,'w')+hp(tv.scales(),470,96,.78)+rsteed(tv.JET,-260,298,.9,'w')+rsteed(tv.JET,1190,298,.9,'w'),340)
fourth=dstrip(tv.lines(6,240,'#2c3720',10,seed=9,o=.45)+''.join(f'<g transform="translate({x} {y}) scale({k})">{once(tv.cloud,0,0,1,2,"#3a4627","#10150a")}</g>' for x,y,k in ((860,110,.8),(1080,80,1),(1330,90,1),(1560,80,1),(760,190,.8),(960,190,1),(1210,180,1.1),(1480,190,1.1),(660,262,.7),(840,262,1),(1080,262,1.1),(1340,262,1.1),(1600,262,1.1),(-880,190,1),(-880,262,1)))+tv.ground(296,'#8e9a66','#1d2416',11)+rsteed(tv.PALE,410,304,1.04)+tv.hades(-900,-330,330)+rsteed(tv.PALE,-430,304,.9)+''.join(hp(tv.cut(tv.skull()),x,y,s) for x,y,s in ((566,66,.8),(730,140,1),(850,110,.9),(980,80,1),(1120,140,.8),(-760,120,.9))),340)
hosts=dstrip(tv.glory(450,20,110,1500,'#2a0606',150,seed=5,o=.5)+rsteed(tv.SNOW,150,150,.46)+rsteed(tv.SNOW,420,146,.46)+rsteed(tv.SNOW,700,152,.46)+rsteed(tv.SNOW,980,148,.46)+rsteed(tv.SNOW,-130,152,.46)+rsteed(tv.SNOW,1260,150,.46)+rsteed(tv.SNOW,-420,148,.46)+rcloud(190,21,.55)+rsteed(tv.SNOW,300,258,.68)+rsteed(tv.SNOW,630,262,.68)+rsteed(tv.SNOW,970,258,.68)+rsteed(tv.SNOW,-50,260,.68)+rsteed(tv.SNOW,1310,260,.68)+rsteed(tv.SNOW,-400,258,.68)+rcloud(300,27,.75),350)
seal=dstrip(tv.lines(6,300,'#cfc6b4',10,seed=12,o=.22)+tv.glory(330,130,78,170,'#cfc6b4',48,seed=3,o=.8)+'<circle cx="330" cy="130" r="70" fill="#000" stroke="#f0e7d6" stroke-width="4"/><circle cx="585" cy="110" r="58" fill="#a51717" stroke="#f0e7d6" stroke-width="4"/>'+tv.L('M556 78q30 -14 52 4M548 104q36 -14 70 2M552 130q30 12 58 -2','#5e0d0d',3)+''.join(tv.star(x,y,s,'#e8c25a',60) for x,y,s in ((230,240,1),(420,250,1.3),(500,210,.8),(660,250,1.1),(760,190,1.4),(130,180,1.2),(20,240,1),(880,250,1),(-120,200,1.3),(1010,200,1.2),(-260,240,.9),(1150,240,1),(-400,190,1.2),(1300,190,1.3))),300)
cutr={'christmas-is-a-lie':hosts,'he-is-holy-gods':seal}; layers=''
for i,p in enumerate(panels):
    x=''; run=''
    wrap=lambda r:f'<div class="cols">{r}</div>' if r else ''
    for s in p:
        if s['id'] in cutr: x+=wrap(run)+cutr[s['id']]; run=''
        h=sec(s,'v',head=f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else '')
        if s['t'] and s['id']!='beware': run+=h
        else: x+=wrap(run)+h; run=''
    x+=wrap(run); layers+=f'<div class="lay l{i}">{[first,second,third,fourth][i]}<div class="in">{x}</div></div>'
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+tv.glory(450,250,120,1500,tv.INK,168,seed=2,o=.62)+'<circle cx="450" cy="250" r="235" fill="url(#blaze)"/>'
  +''.join(rsteed(tv.SNOW,x,y,.36) for x,y in ((60,250),(840,250),(-160,262),(1060,262),(-390,250),(1290,250)))+rcloud(286,41,.5)+''.join(rsteed(tv.SNOW,x,y,.52) for x,y in ((95,352),(815,350),(-150,356),(1060,356),(-400,350),(1310,350)))+rcloud(400,47,.68)
  +rsteed(tv.SNOW,462,520,1.32)+'<circle cx="455" cy="262" r="120" fill="url(#blaze)"/>'+rcloud(585,53,1)+rcloud(660,59,1.15)+'</svg>').replace('@@',tv.DEFS+''.join(f'<g id="{i}">{a}</g>' for i,a in LIB.values()))
page('revelation','family=Germania+One&family=EB+Garamond:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#efe2c4;color:#17120e;font:500 20px/1.4 "EB Garamond",Garamond,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(circle at 50% 62%,#fff7dc,#f3dfa9 45%,#e2bf78);text-align:center;padding:4svh 10px 0}
.scene{--k:min(72svh,680px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(27vw,16.500svh)/.84 "Germania One",Impact,serif;color:#9c1414;filter:drop-shadow(2px 0 0 #fff7dc) drop-shadow(-2px 0 0 #fff7dc) drop-shadow(0 2px 0 #fff7dc) drop-shadow(0 -2px 0 #fff7dc)}h1 span{display:block}h1 span+span{color:#17120e}
.say{position:relative;z-index:1;display:inline-block;background:#fff7dc;border:solid #17120e;border-width:2px 0;outline:1px solid #17120e;outline-offset:3px;outline-width:1px 0;padding:6px 12px 7px;margin-top:1.600svh;font-size:clamp(15px,4.700vw,29px);line-height:1.2;padding-inline:8px;max-width:none;margin-inline:-6px}.say p+p{font-size:17.500px}
.lay{position:relative;padding:0 18px 64px;overflow-x:clip;--r:#9c1414}.l0{background:linear-gradient(#e9d7ad,#f6efdf 340px)}.l1{background:linear-gradient(#e07a50,#c4402a 180px,#8e1616 340px,#7c1111);color:#fdf1e0;--r:#f3c66a}.l2{background:linear-gradient(#4a4640,#24211e 340px,#141210);color:#f0e7d6;--r:#e8c25a}.l3{background:linear-gradient(#e3e7b8,#c3cb92 340px,#aeb87d);color:#1a2112;--r:#1f2a14}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:34px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:26px 0 0;break-inside:avoid}.v:not(.plain)+.v:not(.plain){margin-top:26px;border-top:2px solid var(--r);box-shadow:0 -4px 0 -3px var(--r)}
h2{font:400 clamp(27px,7.400vw,34px)/1.06 "Germania One",serif;color:var(--r);margin-bottom:11px}.l3 h2{color:#5c1010}
.b>*+*{margin-top:12px}.cite{font-size:18px;margin-top:3px}ul{padding-left:20px}.big{font-size:23px;line-height:1.28}.plain{text-align:center;font-size:21px;border:solid var(--r);border-width:3px 0;padding:18px 8px;margin:30px auto 8px;max-width:820px;position:relative}.plain:before{content:"";position:absolute;inset:3px 0;border:solid var(--r);border-width:1px 0;pointer-events:none}.plain ul{text-align:left}
#beware{background:#17120e;color:#f6efdf;border:4px double #d9a531;padding:20px 20px 28px;margin-top:40px;box-shadow:none}#beware h2{font-size:clamp(76px,23vw,190px);line-height:.95;text-align:center;color:#d9281c}#beware .c{text-align:center}
footer{background:#17120e;color:#f6efdf;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:18px}
@media(min-width:860px){.cols{columns:2;column-gap:64px;column-rule:1.500px solid var(--r);margin-top:20px}.v:first-child{padding-top:4px}.cols .v{padding-top:20px}body{font-size:21.500px}.cite{font-size:19px}h1{font-size:min(16vw,24svh);line-height:.95}h1 span{display:inline-block;padding:0 .08em}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:30px 60px 40px}#beware .b{max-width:44em;margin:auto}.scene{--k:min(70svh,760px)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')

# ---------- 20 Noah's ark and the flood (Daniel 2026-12-27: "a flood/noah's ark themed tract"): a judgment, not a nursery picture. The reader starts on
# the face of the waters, sinks past the covered mountains and the drowned cities to the springs of the deep, comes up to the mountains of Ararat, and
# ends at the altar and the bow, with fire at the foot of the page (2 Peter 3:7). In the manner of an old wood-block print; drawings in tract_ark.py.
import tract_ark as ta
LIB={}
def bands(strips,cuts):
    """The four panels, each led by its strip; statements in columns; cuts: a strip before the statement named."""
    o=''; wrap=lambda r:f'<div class="cols">{r}</div>' if r else ''
    for i,p in enumerate(panels):
        x=run=''
        for s in p:
            if s['id'] in cuts: x+=wrap(run)+cuts[s['id']]; run=''
            h=sec(s,'v',head=f'<h2>{topic(s["id"],s["t"])}</h2>' if s['t'] else '')
            if s['t'] and s['id']!='beware': run+=h
            else: x+=wrap(run)+h; run=''
        o+=f'<div class="lay l{i}">{strips[i]}<div class="in">{x+wrap(run)}</div></div>'
    return o
onlib=lambda:'<defs>'+''.join(f'<g id="{i}">{a}</g>' for i,a in LIB.values())+'</defs>'
first=dstrip(tc.P('#ffffff','M120 0L-60 340H60L190 0ZM420 0L330 340H470L500 0ZM700 0L760 340H900L790 0ZM-300 0L-420 340H-330L-230 0ZM1100 0L1200 340H1300L1170 0Z').replace('<path','<path opacity=".09"')+ta.peaks(300,11,'#2f6695','#12305a',210,342,step=230)+ta.peaks(330,4,'#1c4a7d','#0b1c36',130,342,step=170)+ta.bubbles(3,60,20,300),340)
second=dstrip(ta.city(21,330,'#1c4270','#0a1a33',342)+ta.city(8,352,'#133054','#0a1a33',342,-860)+ta.bubbles(5,50,10,300,'#4c86ae'),340)
deep=dstrip(ta.bubbles(6,40,10,220,'#4c86ae')+ta.peaks(330,31,'#0f2747','#4c86ae',60,344,step=150)+''.join(hp(once(ta.spring,230,k),x,310,z) for x,k,z in ((-560,1,.8),(-330,2,1),(-90,3,.75),(130,1,.9),(330,2,1),(560,3,1.05),(790,1,.8),(1010,2,1),(1260,3,.9),(1480,1,1)))+ta.swell(330,8,3,'#0a1a33',344,foam=False,lines=0),340)
third=dstrip('<circle cx="350" cy="120" r="62" fill="#b5301f"/>'+ta.peaks(300,12,'#8fa9b3',ta.INK,120,342,step=190,snow=ta.FOAM)+f'<path fill="#6f8793" stroke="{ta.INK}" stroke-width="4" stroke-linejoin="round" d="M60 342L200 268L290 232L330 236L560 232L610 236L700 276L840 342Z"/>'+ta.L('M250 262q-10 30 -40 50M330 250q6 30 -10 60M450 250q10 30 0 60M560 250q10 34 40 60M640 262q20 24 50 40',ta.INK,3,'opacity=".6"')+f'<g transform="translate(456 236) scale(.86)">{once(ta.ark)}</g>'+ta.swell(312,11,8,ta.MID,344)+hp(ta.bird('#17171f',ta.INK),585,74,.62,-1)+hp(ta.bird('#ffffff',ta.INK,True),455,70,.62),340)
be=lambda k,x,y,s,c='#2b1a10',fl=1:hp(once(lambda k,c:ta.beasts(c)[k],k,c),x,y,s,fl)
outs=''
for k,x,z in (('sheep',262,.62),('lion',400,.66),('elephant',560,.74),('camel',760,.7),('giraffe',900,.74),('ox',1060,.7),('sheep',1200,.62),('elephant',1400,.74),('camel',90,.7),('ox',-90,.7),('giraffe',-250,.72),('lion',-420,.66),('elephant',-610,.74)): outs+=be(k,x+62*z,264,z*.94,'#57361f',-1)+be(k,x,272,z,fl=-1)
going=dstrip('<circle cx="450" cy="190" r="120" fill="#f0c56a"/>'+tc.hills('#a9a55c',240,4,low=304)+outs+tc.hills('#7d8440',274,9,low=304,up=10),302)
fourth=dstrip('<g opacity=".92">'+ta.bow(450,330,300,14)+'</g>'+''.join(ta.cloud(x,y,s,k,'#dfe9ea',ta.INK,'#8fb0bd') for x,y,s,k in ((-560,90,1,4),(-120,70,.9,5),(1010,80,.95,6),(1450,90,1,7)))+tc.hills('#8ea357',286,4,low=344)+hp(ta.altar(),450,312,.6)+tc.hills('#6d8640',314,7,low=344,up=12),340)
fire=dstrip(tg.flames(3,152,150,'#7c1c10',-900,1800,60)+tg.flames(5,152,104,'#cf4a1c',-900,1800,50)+tg.flames(8,152,58,'#f2b33d',-900,1800,40),150)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':deep,'he-is-holy-gods':going})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true">@@'+''.join(ta.pour(x,-800,100,1310) for x in (60,330,620,850,-240,-520,1130,1400))+ta.swell(470,30,3,ta.MID,660)+hp(once(ta.great),300,560,1.02)+hp(once(ta.great),-560,580,1.02)+hp(once(ta.great),1190,600,.9)
  +ta.rain(1,330,60,560)+f'<g transform="translate(470 498) rotate(-7) scale(.86)">{once(ta.ark)}</g>'+ta.swell(520,24,5,ta.BLUE,660)+ta.swell(588,20,9,ta.DEEP,660,wave=250)+'</svg>').replace('@@',onlib())
sky='<svg class="sky" viewBox="0 -34 900 130" aria-hidden="true">'+''.join(ta.cloud(x,y,s,k) for x,y,s,k in ((-620,20,1,1),(-300,0,1.1,2),(40,14,1,3),(360,0,1.1,4),(690,12,1,5),(1000,0,1.1,6),(1330,16,1,7)))+'</svg>'
page('ark','family=Alfa+Slab+One&family=Vollkorn:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0b1c36;color:#f5ecd6;font:500 19px/1.42 Vollkorn,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0f2040,#1c3358 40%,#33557f 75%);text-align:center;padding:9svh 10px 0}
.scene{--k:min(62svh,620px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}.sky{position:absolute;left:50%;top:0;width:900px;margin-left:-450px;overflow:visible}
h1{position:relative;z-index:1;font:400 min(22.500vw,13.500svh)/.96 "Alfa Slab One",Rockwell,serif;color:#f5ecd6;filter:drop-shadow(3px 0 0 #0b1c36) drop-shadow(-3px 0 0 #0b1c36) drop-shadow(0 4px 0 #0b1c36) drop-shadow(0 -2px 0 #0b1c36)}h1 span{display:block}h1 span+span{color:#e2b45f}
.say{position:relative;z-index:1;display:inline-block;background:#f5ecd6;color:#0b1c36;border:3px solid #0b1c36;padding:5px 9px 6px;margin:1.500svh -6px 0;font-size:clamp(14px,4.150vw,28px);line-height:1.22}.say p+p{font-size:16.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--r:#e2b45f;--w:#9cc0cd}.l0{background:linear-gradient(#12305a,#2b5f92 60px,#24568a 340px,#1a4373)}.l1{background:linear-gradient(#1a4373,#143660 340px,#0c2244 60%,#0a1a33)}.l2{background:linear-gradient(#0a1a33,#33557f 60px,#c9a56a 150px,#efd9a4 340px,#f3e6c8 700px,#ecd6a2);color:#16233a;--r:#8f2417;--w:#1f4f86}.l3{background:linear-gradient(#ecd6a2,#bcd3d6 90px,#dbe5da 340px,#d5dfb9);color:#16233a;--r:#8f2417;--w:#1f4f86;padding-bottom:0}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:36px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:8px}
.v{padding:24px 0 0;break-inside:avoid}.v:not(.plain)+.v:not(.plain):before{content:"";display:block;height:12px;margin:2px 0 22px;background:var(--w);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='12'%3E%3Cpath d='M0 7q12-9 24 0t24 0' fill='none' stroke='%23000' stroke-width='3'/%3E%3C/svg%3E") 0 0/48px 12px repeat-x;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='12'%3E%3Cpath d='M0 7q12-9 24 0t24 0' fill='none' stroke='%23000' stroke-width='3'/%3E%3C/svg%3E") 0 0/48px 12px repeat-x}
h2{font:400 clamp(21px,5.900vw,26px)/1.16 "Alfa Slab One",Rockwell,serif;color:var(--r);margin-bottom:11px;letter-spacing:.01em}
.b>*+*{margin-top:12px}.cite{font-size:17px;margin-top:3px}ul{padding-left:20px}.big{font-size:22px;line-height:1.28}.plain{text-align:center;font-size:20px;background:#f5ecd6;color:#16233a;border:3px solid #0b1c36;box-shadow:inset 0 0 0 4px #f5ecd6,inset 0 0 0 6px #1f4f86;padding:20px 18px;margin:30px auto 8px;max-width:820px}.plain ul{text-align:left}
#beware{background:#0b1c36;color:#f5ecd6;border:0;padding:22px 20px 28px;margin-top:40px;box-shadow:inset 0 0 0 4px #0b1c36,inset 0 0 0 7px #e2b45f}#beware:before{display:none!important}#beware h2{font-size:clamp(48px,14.800vw,150px);line-height:1;text-align:center;color:#e0452b}#beware .c{text-align:center}
.fire{overflow-x:clip;padding-top:30px}footer{background:#0b1c36;color:#f5ecd6;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px;position:relative}
@media(min-width:860px){.cols{columns:2;column-gap:64px;margin-top:16px}.cols .v{padding-top:18px}body{font-size:20.500px}.cite{font-size:18px}h1{font-size:min(9.500vw,20svh);line-height:1.1}h1 span{display:inline-block;padding:0 .1em}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:30px 60px 40px}#beware .b{max-width:44em;margin:auto}header{padding-top:7svh}.scene{--k:min(66svh,760px)}}
''',f'<header>{sky}{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}<div class="fire" style="background:#d5dfb9">{fire}</div></main>{foot}')


# ---------- 21 Solomon's temple (Daniel 2026-12-27: "a solomon's temple themed tract"), from 1 Kings 6-8 and 2 Chronicles 3-7: the reader comes to the
# front of the house, through the court (altar, sea, basins), the temple with its lampstands and cedar walls, the curtain, and the inner sanctuary with
# the cherubs and the ark in the thick darkness; it ends with the house burned, as Yehvah warned (1 Kings 9:6-8). Drawings in tract_temple.py.
import tract_temple as tt
LIB={}
first=dstrip(tt.stones(-900,214,2700,60,3,'#d9c8a2')+tt.R(-900,206,2700,10,tt.GOLD)+tt.R(-900,274,2700,70,'#c9b68c')+tt.L(''.join(f'M{x} 274L{450+(x-450)*1.5:.0f} 344' for x in range(-560,1500,70))+'M-900 300H1800','#a08a5c',1.6)+hp(tt.altar(),344,318,.78)+hp(once(tt.sea),564,316,.8)+''.join(hp(once(tt.basin),x,312,.9) for x in (735,850,965,1080,1195,170,60,-50,-160,-270)),340)
second=dstrip(once(tt.wall,-900,0,2700,300)+tt.R(-900,300,2700,44,'#b98a2c')+tt.L(''.join(f'M{x} 300L{450+(x-450)*1.5:.0f} 344' for x in range(-560,1500,70)),'#7a5514',1.6)+''.join(hp(once(tt.lampstand),x,322,1.12) for x in (330,-120,-345,-570,780,1005,1230,1455,-795,105))+hp(once(tt.incense),450,326,1.05)+hp(once(tt.table),572,324,.95),340)
veil=dstrip(once(tt.curtain,-912,1848,300),300)
third=dstrip('<circle cx="450" cy="180" r="230" fill="url(#glo)" opacity=".28"/>'+hp(once(tt.cherubs),450,262,.61)+hp(tt.covenant(),450,262,.61)+once(tt.wall,-900,0,1155,270,'#1c0f08')+once(tt.wall,645,0,1155,270,'#1c0f08')+tt.R(-900,262,2700,10,'url(#gd)'),272)
glory=dstrip('<circle cx="450" cy="130" r="240" fill="url(#glo)" opacity=".8"/>'+''.join(tt.cloud(x,y,s,k,'#1f1512',tt.GOLD) for x,y,s,k in ((-560,70,1.2,1),(-250,60,1.3,2),(60,70,1.2,3),(850,66,1.2,4),(1160,60,1.3,5),(1480,70,1.2,6),(210,120,1.1,7),(690,124,1.1,8),(-420,170,1.4,1),(-60,180,1.4,2),(290,206,1.2,3),(610,206,1.2,5),(960,180,1.4,4),(1320,176,1.4,6))),262)
fourth=dstrip(''.join(tt.smoke(x,y,s,k) for x,y,s,k in ((-500,80,1.2,1),(-180,50,1.3,2),(160,70,1.2,3),(440,30,1.3,4),(760,66,1.2,5),(1080,50,1.3,6),(1420,80,1.2,7)))+hp(tt.ruin(),462,316,.86)+tt.P('#1b0f0a','M-900 344V310'+'q40 -14 80 -4t60 2t90 -6t70 8'*9+'V344Z')+''.join(tt.R(x,y,26,14,'#57483c',f'stroke="{tt.INK}" stroke-width="2" transform="rotate({a} {x} {y})"') for x,y,a in ((120,312,-12),(60,318,20),(-80,314,8),(-240,318,-20),(700,314,14),(790,318,-9),(930,312,22),(1100,318,-14))),340)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':veil,'he-is-holy-gods':glory})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+tt.rays(450,250,60,1500,tt.GOLD,84,.42)+'<circle cx="450" cy="280" r="330" fill="url(#glo)"/>'+tt.cloud(360,214,1.05,1)+tt.cloud(540,222,1.05,2)
  +tt.stones(-900,440,2700,118,3,'#d9c8a2')+tt.R(-900,430,2700,12,'url(#gd)')+tt.R(-900,556,2700,100,'#c9b68c')+tt.L(''.join(f'M{x} 556L{450+(x-450)*1.6:.0f} 650' for x in range(-900,1810,75))+'M-900 584H1800M-900 618H1800','#a08a5c',1.8)
  +hp(tt.house(),450,556,1.16)+hp(once(tt.pillar),358,566,1.16)+hp(once(tt.pillar),542,566,1.16)+tt.cloud(450,540,.5,3)+''.join(hp(once(tt.bowed,c),450+k*x,y,z,k*-1) for k in (-1,1) for x,y,z,c in ((170,606,.78,'#3a1f52'),(250,604,.78,'#7a1f3a'),(330,606,.78,'#2a1658'),(410,604,.78,'#5a2a14'),(490,606,.78,'#3a1f52'),(570,604,.78,'#7a1f3a'),(650,606,.78,'#2a1658'),(120,636,1,'#5a2a14'),(215,638,1,'#1f1136'),(315,636,1,'#7a1f3a'),(415,638,1,'#3a1f52'),(515,636,1,'#5a2a14'),(615,638,1,'#1f1136')))+'</svg>').replace('@@',tt.DEFS+onlib()[6:-7])
page('temple','family=Gloock&family=Crimson+Pro:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#1b0f0a;color:#f9ecd0;font:500 20px/1.4 "Crimson Pro",Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#1f1136,#43235f 45%,#8a4a5a 75%,#d9a05a);text-align:center;padding:4.500svh 10px 0}
.scene{--k:min(66svh,650px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(24vw,14.500svh)/.92 Gloock,Didot,serif;letter-spacing:.01em}h1 span{display:block;background:linear-gradient(#fff6cf 18%,#f0c964 48%,#b67d1c 62%,#f7dc8a 84%);-webkit-background-clip:text;background-clip:text;color:transparent}h1{filter:drop-shadow(0 3px 0 #1f1136) drop-shadow(0 0 10px #1f1136)}
.say{position:relative;z-index:1;display:inline-block;background:#1f1136;color:#fbeec6;border:2px solid #d9a531;box-shadow:inset 0 0 0 3px #1f1136,inset 0 0 0 4px #d9a531;padding:8px 12px 9px;margin:1.800svh -6px 0;font-size:clamp(15px,4.600vw,29px);line-height:1.2}.say p+p{font-size:17px}
.lay{position:relative;padding:0 14px 60px;overflow-x:clip;--r:#f3cf6a;--g:#d9a531;--c:#3f1c0d}.l0{background:linear-gradient(#e9dcbb,#f3ead5 340px,#eadfc3);color:#24140c;--r:#7a1f2c;--g:#a8741b;--c:#fbf5e6}.l1{background:linear-gradient(#5a2a14,#4a200e 340px,#35160a)}.l2{background:linear-gradient(#0d0805,#140c08 60%,#0d0805);--c:#0d0805}.l3{background:linear-gradient(#5e1f10,#8a2f14 200px,#3a120b 420px,#1b0f0a);--c:#2a0f09;--g:#c9562a;--r:#ffb25a}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:40px}
.in{max-width:1100px;margin:0 auto}.cols{padding-top:6px}
.v{position:relative;margin-top:22px;break-inside:avoid;background:var(--c);border:2px solid var(--g);box-shadow:inset 0 0 0 4px var(--c),inset 0 0 0 5px var(--g);padding:24px 20px 22px}
h2{font:400 clamp(24px,6.600vw,30px)/1.1 Gloock,Didot,serif;color:var(--r);margin-bottom:12px;padding-bottom:12px;border-bottom:1px solid var(--g);text-align:center;text-wrap:balance;-webkit-text-stroke:.5px currentColor}
.b>*+*{margin-top:12px}.cite{font-size:18px;margin-top:3px}ul{padding-left:20px}.big{font-size:23px;line-height:1.28}.plain{text-align:center;font-size:21px;background:linear-gradient(120deg,#c08a26,#f7dc8a 40%,#e0b044 65%,#b67d1c);color:#24140c;border-color:#24140c;box-shadow:inset 0 0 0 3px #d9a531,inset 0 0 0 4px #24140c;max-width:820px;margin:26px auto 4px}.plain ul{text-align:left}
#beware{background:#0d0805;border:3px solid #d9441c;box-shadow:inset 0 0 0 5px #0d0805,inset 0 0 0 6px #d9441c;padding:26px 22px 30px;margin-top:36px}#beware h2{font-size:clamp(56px,17vw,160px);line-height:1;color:#f0522a;border:0;padding:0}#beware .c{text-align:center}
footer{background:#0d0805;color:#f9ecd0;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:18px}
@media(min-width:860px){.cols{columns:2;column-gap:28px;margin-top:22px;padding:0}.cols .v{margin:0 0 26px;padding:28px 28px 26px}body{font-size:21.500px}.cite{font-size:19px}h1{font-size:min(11.500vw,21svh);line-height:1}h1 span{display:inline-block;padding:0 .12em}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 44px}#beware .b{max-width:44em;margin:auto}header{padding-top:3svh}.scene{--k:min(68svh,760px)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---------- 22 forty years in the wilderness (Daniel 2026-12-27: "a 40 years in the wilderness themed tract"): the pillar of fire over the dwelling and the
# tents, the pillar of cloud leading the people, Sinai, the calf, the fiery snakes and the serpent of bronze, the rock and the water, and the corpses that
# fell. Flat colors like an old travel poster; every statement is a tent. Drawings in tract_wilderness.py.
import tract_wilderness as tw
LIB={}
tents=lambda x,y,s,k:hp(once(tw.tent,*tw.TENTS[k%4]),x,y,s)
ab=lambda k,x,y,s,c:hp(once(lambda k,c:ta.beasts(c)[k],k,c),x,y,s,-1)
first=dstrip(tw.C(690,80,46,'#fff3d0')+tw.mesas(250,'#e2a063','#c47a45',5,low=344)+hp(tw.pillar_cloud(300,52),312,300)+tw.dunes(282,'#d98a45','#b0602c',5,low=344)+tw.folk(3,372,1000,316)+''.join(ab(k,x,322,s,c) for k,x,s,c in (('sheep',700,.7,'#fff3d0'),('sheep',760,.7,'#f1dcb0'),('camel',1080,.86,'#7a3b2a'),('sheep',1010,.7,'#fff3d0'),('ox',1230,.8,'#5a3520'),('camel',1370,.86,'#8f5230')))+tw.folk(8,1450,1790,318)+tw.manna(4,322,90,h=16),340)
second=dstrip(tw.stars(3,90,6,170)+''.join(tw.smoke(x,y,s,k,'#2a1a2c','#54343c') for x,y,s,k in ((180,60,1,1),(720,56,1.05,2),(320,30,.8,3),(590,28,.8,4)))+tw.mesas(296,'#1b2436','#121a29',7,low=344,up=70)+hp(tw.sinai(),450,322,.86)+tw.dunes(322,'#43222b','#2a141f',4,low=344,up=16)+''.join(tents(x,340,.42,k) for k,x in enumerate((270,330,392,452,515,580,640,150,210,700,760,90,20,820,880,-60,-130,960,1030,1110,-220,1190))),344)
calf=dstrip(tw.C(450,130,150,'#f3a43c')+tw.dunes(250,'#8f3f26','#6b2a1f',12,low=304,up=26)+hp(tw.calf(),412,272,1.16)+hp(tw.tablets(),580,284,1.05)+''.join(hp(once(tt.bowed,c),x,284,1,k) for x,c,k in ((250,'#e8c48a',1),(170,'#2f6d72',1),(90,'#d98a3a',1),(10,'#b5432a',1),(-70,'#f1dcb0',1),(-150,'#2f6d72',1),(740,'#2f6d72',-1),(820,'#e8c48a',-1),(900,'#b5432a',-1),(980,'#d98a3a',-1),(1060,'#f1dcb0',-1),(1140,'#2f6d72',-1))),302)
third=dstrip(tw.mesas(230,'#a83a22','#842818',9,low=344,up=120)+tw.dunes(270,'#d9662f','#b0461f',6,low=344)+''.join(tents(x,286,.8,k) for x,k in ((40,0),(150,1),(-90,2),(-210,3),(780,3),(900,1),(1030,0),(1160,2)))+hp(tw.bronze(),450,322,.96)+''.join(tw.snake([(x+a*k,y+b) for a,b in ((0,0),(26,-16),(52,0),(78,12),(104,-3),(130,-12),(152,-26))],'#5e0f12','#ff9b3a',8) for x,y,k in ((268,324,1),(640,316,-1),(700,330,1),(90,326,1),(-120,322,1),(980,322,-1),(1210,326,-1),(-330,320,1))),340)
water=dstrip(tw.C(300,84,44,'#fff3d0')+tw.mesas(240,'#e08a4c','#c26a34',11,low=344,up=80)+tw.dunes(276,'#d9763a','#b5552a',8,low=344,up=20)+hp(tw.rock(),440,300,1)+tw.P('#4fa3a8','M-900 312Q-200 300 300 306L700 306Q1200 300 1800 312V344H-900Z')+tw.L('M-300 326h160M20 330h120M560 328h140M860 326h180M1200 330h140','#c9ece4',4)+''.join(hp(once(tw.quail),x,y,s,-1) for x,y,s in ((590,70,.9),(650,110,.8),(540,40,.7),(760,60,.9),(860,100,.8),(130,60,.8),(30,90,.9),(-90,60,.8),(980,60,.8)))+tw.folk(12,660,1050,318)+tw.folk(15,-140,180,318),340)
fourth=dstrip(tw.C(450,150,104,'#e8552b')+''.join(hp(once(tw.vulture),x,y,s) for x,y,s in ((360,60,.9),(560,84,.7),(470,34,.5),(120,70,.8),(780,60,.8)))+tw.mesas(256,'#7a2a24','#571b1c',13,low=344,up=90)+tw.dunes(286,'#a4502c','#7a3520',10,low=344,up=24)+hp(once(tw.bones),372,312,1.05)+''.join(hp(once(tw.bones),x,y,s,k) for x,y,s,k in ((566,328,.86,-1),(160,326,.9,1),(-40,314,.8,-1),(-260,328,.9,1),(780,316,.8,1),(980,328,.95,-1),(1200,316,.8,1))),340)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':calf,'he-is-holy-gods':water})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+tw.stars(1,150,-420,330)+tw.mesas(420,'#4a2a3a','#33192c',3,low=660,up=130)+tw.dunes(452,'#7a3a30','#542428',2,low=660)
  +''.join(tents(x,y,.46,i) for i,(x,y) in enumerate([(x,462+(x//58)%2*9) for x in range(-880,1790,58) if not 330<x<570]))+''.join(tents(x,y,.64,i) for i,(x,y) in enumerate([(x,500+(x//80)%2*8) for x in range(-860,1790,80) if not 280<x<620]))
  +hp(tw.pillar_fire(430,40),450,470)+hp(tw.dwelling(),450,574,1.2)+tw.dunes(588,'#8f4a30','#6b3026',9,low=660,up=8)+''.join(tents(x,y,.92,i+1) for i,(x,y) in enumerate([(x,622+(x//112)%2*8) for x in range(-840,1790,112)]))+'</svg>').replace('@@',tw.DEFS+onlib()[6:-7])
page('wilderness','family=Rakkas&family=Cabin:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#2a141f;color:#2e1712;font:400 18px/1.45 Cabin,system-ui,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0e2734,#14323f 35%,#3d3a48 62%,#b5533a 84%);text-align:center;padding:3.500svh 10px 0}
.scene{--k:min(66svh,650px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(30vw,18svh)/.82 Rakkas,Impact,serif;color:#ffd98a;filter:drop-shadow(0 4px 0 #0e2734) drop-shadow(0 0 1px #0e2734)}h1 span{display:block}h1 span+span{color:#ff8a35}
.say{position:relative;z-index:1;display:inline-block;background:#f6e6c4;color:#2e1712;padding:7px 14px 8px;margin:1.600svh -6px 0;font-size:clamp(15px,4.300vw,27px);line-height:1.24;border-radius:3px}.say p+p{font-size:16px}
.lay{position:relative;padding:0 14px 60px;overflow-x:clip;--r:#a8301c;--c:#fff3d8;--d:#c4602f}.l0{background:linear-gradient(#f7d08a,#fbe0a8 250px,#d98a45 338px,#e2a05a 520px,#eab678)}.l1{background:linear-gradient(#0e2030,#14283a 200px,#43222b 338px,#3a1f2c 700px,#1c2c3d 60%,#142a3a);--c:#23394a;--r:#ffc46a;--d:#ff8a35;color:#fbeed2}.l2{background:linear-gradient(#f0a052,#e87a3a 260px,#d9662f 338px,#c9572a 700px,#b5472a)}.l3{background:linear-gradient(#f3b25a,#ee8a42 250px,#a4502c 338px,#8a3a24 700px,#5e2420);--c:#f6e6c4}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:4px}
.v{position:relative;margin-top:20px;break-inside:avoid;background:var(--c);padding:62px 20px 22px;clip-path:polygon(0 36px,50% 0,100% 36px,100% 100%,0 100%)}.v:before{content:"";position:absolute;inset:0 0 auto;height:46px;background:var(--d);clip-path:polygon(0 36px,50% 0,100% 36px,100% 46px,50% 10px,0 46px)}
h2{font:400 clamp(27px,7.500vw,34px)/1 Rakkas,Impact,serif;color:var(--r);margin-bottom:12px;text-align:center;text-wrap:balance}
.b>*+*{margin-top:12px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.3}.plain{text-align:center;font-size:19px;background:#ff9b45;--d:#2e1712;color:#2e1712;max-width:820px;margin:26px auto 4px}.plain ul{text-align:left}
#beware{background:#2a141f;--d:#e8552b;color:#fbeed2;padding:74px 20px 30px;margin-top:34px;clip-path:polygon(0 50px,50% 0,100% 50px,100% 100%,0 100%)}#beware:before{height:64px;clip-path:polygon(0 50px,50% 0,100% 50px,100% 64px,50% 14px,0 64px)}#beware h2{font-size:clamp(58px,18.500vw,190px);line-height:.85;color:#ff6a35}#beware .c{text-align:center}
footer{background:#2a141f;color:#fbeed2;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:30px;margin-top:22px;padding:0}.cols .v{margin:0 0 26px;padding:66px 28px 26px}body{font-size:19.500px}.cite{font-size:17.500px}h1{font-size:min(15vw,25svh);line-height:.9}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:0}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:80px 60px 44px}#beware .b{max-width:44em;margin:auto}header{padding-top:2svh}.scene{--k:min(70svh,780px)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---------- 23 Sodom and Gomorrah (Daniel 2026-12-27: "a sodom and gomorrah themed tract"), Genesis 19 in order: the evening at the gate, the blind men at
# the door, the messengers leading Lot out at dawn, the fire, the pillar of salt, and the smoke Abraham saw. A few hard colors and slanted lettering,
# like an old disaster film poster; that the look is a film's is not to make a story of it: it happened. Drawings in tract_sodom.py.
import tract_sodom as so
LIB={}
fires=lambda y,h,k=0:so.flames(2+k,y,h,so.RED)+so.flames(5+k,y+8,h*.66,so.ORANGE)+so.flames(6+k,y+18,h*.38,so.SULFUR)
first=dstrip(so.C(560,190,86,'#fff0a8')+so.town(8,300,'#b5501f','#7a2a12','#ffe98a',low=344,k=1.05)+so.P('#7a2a12','M-900 322H1800V344H-900Z')+hp(so.gate('#c9622a','#7a2a12','#3a140c'),392,328,1.02)+''.join(hp(so.man(so.INK,1,(18,-44),(-14,-40)),x,334,1.02,-1) for x in (560,622)),340)
second=dstrip(so.town(21,250,'#231a2a','#120a0a','#ffb52e',low=344,k=1.1)+so.P('#120a0a','M-900 318H1800V344H-900Z')+hp(so.door('#5a3a3a','#2a1616','#ffd21f'),450,324,1.12)+''.join(hp(so.man('#000',1,(a,b),(a-10,b+16)),x,334+i%3*3,1.02+i%2*.08,k) for i,(x,k,a,b) in enumerate(((372,1,30,-76),(326,1,34,-60),(282,1,26,-84),(236,-1,32,-66),(528,-1,30,-70),(574,-1,34,-56),(622,-1,26,-82),(668,1,32,-62),(180,1,34,-74),(130,-1,30,-58),(724,-1,32,-72),(780,1,28,-80),(840,-1,34,-60),(70,1,30,-70)))),340)
dawn=dstrip('<rect x="-900" width="2700" height="304" fill="url(#dn)"/>'+so.C(716,236,100,'#ffd21f')+so.C(716,236,78,'#fff0a8')+so.town(31,250,'#4a1510','#2a0b09','#ff7a12',-900,250,low=304)+so.P('#6b1c12','M-900 304V272H200Q420 262 640 274T1300 210L1500 150L1650 180L1800 120V304Z')+so.P('#2a0b09','M-900 304V288Q100 278 460 288T1800 280V304Z')+hp(so.led_out(so.SALT,so.INK),432,290,.94),302)
third=dstrip(so.hail(9,40,20,250)+so.town(14,308,'#1d0b0a','#000000','#ffd21f',low=360,broken=True)+fires(330,150),340)
pillar=dstrip(''.join(hp(so.billow(230,40,k,'#8a1a10','#4a0d0a','#d3200f'),x,250,1) for k,x in enumerate((-640,-380,-120,120,720,960,1230,1500)))+so.town(17,240,'#2a0b09','#120a0a','#ff7a12',low=304,k=.62,broken=True)+so.flames(3,250,54,so.ORANGE,step=34)+so.flames(8,254,30,so.SULFUR,step=26)+so.P('#120a0a','M-900 304V268Q-200 246 450 270T1800 262V304Z')+hp(so.salt(),430,282,1.32),302)
fourth=dstrip(''.join(hp(once(so.billow,280,56,k%3+1,'#5d5551','#37302e','#8d827c'),x,286,s) for k,(x,s) in enumerate(((-760,1),(-540,.8),(-300,1.05),(-60,.85),(120,.95),(330,1.05),(560,.8),(760,1),(1000,.9),(1240,1.05),(1500,.85),(1700,1))))+so.town(23,290,'#37302e','#231d1c','#ff7a12',low=344,k=.5,broken=True)+so.P('#231d1c','M-900 344V318Q100 300 420 316L520 300L640 262L760 250L860 262Q1100 312 1800 304V344Z'.replace('L640 262L760 250L860 262','L600 268L700 262L800 270'))+hp(so.man('#0d0807',1,(26,-52),(-12,-34))+so.L('M27 -62L25 -1','#0d0807',4),604,270,1.02,-1),340)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':dawn,'he-is-holy-gods':pillar})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs><circle cx="450" cy="470" r="460" fill="url(#hot)"/>'+so.hail(4,44,-330,330)+''.join(so.comet(*q) for q in ((372,196,300,30),(560,120,230,20),(640,300,260,24)))
  +''.join(hp(so.billow(330,44,k,'#5a1410','#35090a','#8f2416'),x,400,1) for k,x in enumerate((-560,-240,40,700,1010,1340)))+so.town(4,430,'#260c0b','#120506','#ffd21f',low=660,k=1.05,broken=True)+fires(500,190)
  +so.P('#0d0606','M-900 660V600Q100 540 450 572T1800 540V660Z')+hp(so.salt(),296,596,.72)+hp(so.man('#0d0606',1,(30,-52),(-24,-44)),640,570,1.06)+hp(so.man('#0d0606',1,(30,-50),(-20,-40),woman=True,skirt=2),574,574,.92)+hp(so.man('#0d0606',1,(30,-50),(-20,-40),woman=True,skirt=2),516,576,.9)+'</svg>').replace('@@',so.DEFS+onlib()[6:-7])
page('sodom','family=Rubik+Dirt&family=Barlow+Condensed:wght@800&family=Barlow:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#120a0a;color:#120a0a;font:500 18.500px/1.42 Barlow,system-ui,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#210606,#4a0d0a 40%,#8f1c0e 75%);text-align:center;padding:6svh 10px 0}
.scene{--k:min(72svh,700px);position:absolute;left:50%;bottom:-2px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(25vw,15svh)/.92 "Rubik Dirt",Impact,sans-serif;color:#ffd21f;transform:rotate(-6deg) skewX(-7deg);text-shadow:1px 1px 0 #d3200f,2px 2px 0 #d3200f,3px 3px 0 #d3200f,4px 4px 0 #b3180b,5px 5px 0 #b3180b,6px 6px 0 #8f1308,7px 7px 0 #8f1308,9px 10px 0 #210606}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#d3200f;color:#fff;padding:7px 14px 8px;margin:3.600svh -6px 0;font-size:clamp(15px,4.400vw,28px);line-height:1.2;transform:skewX(-7deg);box-shadow:5px 5px 0 #210606}.say>*{transform:skewX(7deg)}.say p+p{font-size:16.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--b:#120a0a;--t:#ffd21f}.l0{background:linear-gradient(#ff8f2a,#ffb52e 200px,#ffd21f 340px)}.l1{background:#120a0a;color:#f7f3ea;--b:#ffd21f;--t:#120a0a}.l2{background:linear-gradient(#3a0a08,#8f1c0e 240px,#ffd21f 341px,#ffd21f 342px,#d3200f 343px);color:#fff;--b:#120a0a;--t:#ffd21f}.l3{background:linear-gradient(#b8aea6,#d5cdc4 338px,#e9e3da);--b:#120a0a;--t:#f7f3ea}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:800 clamp(27px,7.600vw,34px)/1.02 "Barlow Condensed",Impact,sans-serif;letter-spacing:.01em;color:var(--t);background:var(--b);display:table;padding:7px 18px 9px 40px;margin:0 0 14px -22px;transform:skewX(-9deg);transform-origin:0 100%;text-wrap:balance}h2 a{display:block;transform:skewX(9deg)}
.b>*+*{margin-top:12px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:22px;line-height:1.28}.plain{text-align:center;font-size:20px;background:#d3200f;color:#fff;padding:20px 20px 22px;margin:34px auto 6px;max-width:820px;transform:rotate(-1.200deg);box-shadow:7px 7px 0 #ffd21f}.plain ul{text-align:left}
#beware{background:#120a0a;color:#f7f3ea;padding:26px 20px 30px;margin-top:44px;border:solid #d3200f;border-width:10px 0}#beware h2{display:block;font:400 clamp(56px,17.500vw,170px)/1 "Rubik Dirt",Impact,sans-serif;text-align:center;color:#ffd21f;background:none;margin:0 0 14px;padding:0;text-shadow:2px 2px 0 #d3200f,4px 4px 0 #d3200f,6px 6px 0 #8f1308}#beware .c{text-align:center}
footer{background:#120a0a;color:#f7f3ea;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}h2{margin-left:-14px;padding-left:28px}body{font-size:20px}.cite{font-size:18px}h1{font-size:min(12.500vw,21svh);line-height:1;transform:rotate(-3deg) skewX(-7deg)}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:1svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 44px}#beware .b{max-width:44em;margin:auto}header{padding-top:4svh}.scene{--k:min(76svh,820px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 25. Garden of Eden (Daniel 2026-12-27: "please make a garden of eden themed tract"): Genesis 2-3 as an old printed wallpaper of leaves and fruit.
# Drawings in tract_eden.py.
import tract_eden as te, tract_ezekiel as ez  # the cherubs, with four faces and four wings (Ezekiel 1 and 10)
LIB={}
gt=lambda s,x,y,k=1.: hp(once(te.tree,s),x,y,k)
ol=lambda s,x,y,k: hp(once(te.tree,s,'#0a211e','#0a211e',('#0f3029','#143f35','#0c2a26'),None,9,420,250,'#0a211e'),x,y,k)
first=dstrip(ta.P('#2f6b45','M-900 340V132Q-300 96 200 112T900 108T1800 130V340Z')+''.join(hp(once(te.tree,s,'#5a3a22','#8a5f38',(te.LEAF,'#3f7d4b',te.FRESH,te.PALE),f_,7,300,180,'#1c5243'),x,y,k) for s,x,y,k,f_ in ((2,-640,150,.62,None),(5,-380,146,.7,(te.GOLD,'#fff0b0',te.FRUIT)),(2,-120,142,.66,None),(5,120,140,.7,(te.GOLD,'#fff0b0',te.FRUIT)),(2,300,138,.62,None),(5,610,138,.64,(te.GOLD,'#fff0b0',te.FRUIT)),(2,800,140,.7,None),(5,1050,142,.66,(te.GOLD,'#fff0b0',te.FRUIT)),(2,1300,146,.7,None),(5,1560,146,.66,(te.GOLD,'#fff0b0',te.FRUIT))))+hp(te.river(),0,126,1)+te.undergrowth(3,336,s=.6),340)
second=dstrip(te.C(450,190,330,'url(#lt)')+te.C(450,190,190,'url(#lt)')+''.join(ol(3,x,330,k) for x,k in ((-760,.8),(-420,.9),(-90,.78),(190,.86),(712,.86),(990,.8),(1320,.9),(1660,.8)))+te.undergrowth(8,344,cs=('#0f3029','#143f35','#1c5243'),flowers=False),340)
belly=dstrip(te.P('#a8763a','M-900 180V120Q-300 96 250 112T1000 108T1800 118V180Z')+tw.snake([(700,120),(640,96),(575,128),(510,92),(445,126),(385,94),(330,112),(290,100)],'#d9c23a','#1d3b2a',12,te.FRUIT)+te.L('M720 132H760M205 118H240M180 128H196M236 132H262M770 122H784','#e8c78c',4),180)
third=dstrip(te.P('#8f6030','M-900 340V290Q-300 262 250 280T1000 272T1800 288V340Z')+te.bramble(5,-960,1800,300,'#6b4526','#8a6238',190,8)+te.bramble(3,-900,1800,326,'#3a2414','#8a6238',110,9)+''.join(hp(te.thistle(h),x,330,1.1,m) for x,h,m in ((-700,120,1),(-520,90,-1),(-240,130,1),(-60,96,-1),(120,120,1),(292,128,1),(362,92,-1),(560,134,1),(632,96,-1),(800,120,1),(960,90,-1),(1180,130,1),(1400,100,-1),(1600,124,1))),340)
life=dstrip(te.C(450,200,310,'url(#lt)')+hp(te.tree(9,'#a8741b','#f3cf6a',('#d9a531','#f3d57a','#a9c27a','#e8c050'),(te.FRUIT,),9,370,250,'#8a5c12'),450,420)+te.undergrowth(12,424,s=.8),420)
sent=lambda c,d: hp(so.man(c,1,(26,-50),(-22,-42),skirt=2),0,0,1)+hp(so.man(d,1,(24,-46),(-26,-48),woman=True,skirt=3),-62,0,.93)
fourth=dstrip(te.C(298,150,260,'url(#lt)')+''.join(ol(3,x,322,k) for x,k in ((-760,.9),(-470,.8),(-190,.86)))+'<defs>'+ez.DEFS+'</defs>'+hp(once(ez.cherub),152,322,.52)+hp(once(ez.cherub),446,322,.52)+hp(once(ez.wheel),372,292,.31)+hp(once(ez.wheel),226,292,.31)+hp(te.flaming_sword(),298,150,.72)+te.P('#5a3a22','M-900 340V318Q-200 300 500 316T1800 312V340Z')+te.bramble(6,760,1800,330,'#3a2414','#8a6238',70,6)+hp(sent('#2a1a10','#2a1a10'),617,326,.98),340)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':belly,'he-is-holy-gods':life})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+te.C(450,330,430,'url(#lt)').replace('/>','opacity=".5"/>')+''.join(gt(s,x,620,k) for s,x,k in ((4,-560,1.2),(4,-60,1.1),(4,960,1.1),(4,1460,1.2)))
  +hp(te.tree(3,fr=(te.FRUIT,),n=11,H=450,W=265),450,622,1.18)+hp(te.serpent(1.05),450,622,1.18)+te.undergrowth(4,636,s=1.05)+'</svg>').replace('@@',te.DEFS+onlib()[6:-7])
page('eden','family=Elsie+Swash+Caps:wght@900&family=Elsie:wght@900&family=Alegreya:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
:root{--p:PAPA}body{background:#0c2a26;color:#1d2a1c;font:500 19.500px/1.42 Alegreya,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#0c2a26 var(--p) 50% 0;text-align:center;padding:5svh 10px 0}
.scene{--k:min(66svh,660px);position:absolute;left:50%;bottom:-6px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:900 min(23vw,13.500svh)/.92 "Elsie Swash Caps",Georgia,serif;color:#f3cf6a;text-shadow:0 3px 0 #7a4a1c,0 5px 14px #06201c}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#f6ecd2;color:#1d2a1c;padding:7px 16px 9px;margin-top:2svh;font-size:clamp(15.500px,4.400vw,27px);line-height:1.2;border-radius:3px;box-shadow:0 0 0 4px #0c2a26,0 0 0 6px #e3ab3f}.say p+p{font-size:16.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#a8281e}.l0{background:#f6ecd2 PAPB 50% 0}.l1{background:#143f35 PAPC 50% 0;color:#f6ecd2;--h:#f3cf6a}.l2{background:#e2bf84 PAPD 50% 0;--h:#7a1f16}.l3{background:#f3e3b4 PAPE 50% 0;--h:#7a1f16}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.l0>.st{background:#f0cf83;box-shadow:0 0 0 100vw #f0cf83}.l1>.st{background:#0a211e;box-shadow:0 0 0 100vw #0a211e}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:900 clamp(26px,7.200vw,33px)/1.08 Elsie,Georgia,serif;color:var(--h);-webkit-text-stroke:.5px;margin:0 0 12px;padding-bottom:9px;text-wrap:balance;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='96' height='12'%3E%3Cpath d='M1 6H60' stroke='%236f9a4a' stroke-width='2.5'/%3E%3Cpath d='M58 6Q70 -3 84 3Q74 8 58 6ZM58 6Q68 14 80 10Q72 5 58 6Z' fill='%236f9a4a'/%3E%3Ccircle cx='89' cy='6' r='4.500' fill='%23c8352a'/%3E%3C/svg%3E") 0 100% no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:17px;margin-top:3px}ul{padding-left:20px}.big{font-size:23px;line-height:1.28}.plain{text-align:center;font-size:20.500px;background:#0c2a26;color:#f6ecd2;padding:22px 20px 24px;margin:36px auto 8px;max-width:820px;border-radius:3px;box-shadow:0 0 0 4px #0c2a26,0 0 0 6px #e3ab3f}.plain ul{text-align:left}
#beware{background:#0c2a26 var(--p) 50% 0;color:#f6ecd2;padding:28px 20px 34px;margin-top:46px;border:solid #e3ab3f;border-width:3px 0}#beware h2{font-size:clamp(52px,16vw,150px);line-height:1;text-align:center;color:#f3cf6a;background:none;margin:0 0 12px;padding:0;text-shadow:0 4px 0 #7a4a1c}#beware .c{text-align:center}
footer{background:#0c2a26;color:#f6ecd2;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:18px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:21px}.cite{font-size:18.500px}h1{font-size:min(12vw,18svh);line-height:1}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:1.500svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:36px 60px 46px}#beware .b{max-width:44em;margin:auto}header{padding-top:4svh}.scene{--k:min(70svh,760px)}}
'''.replace('PAPA',te.paper('#164a3f','#123d34','#1b5548',('#2a6654','#1a5043','#3a7a62'))).replace('PAPB',te.paper('#e9ddb6','#ece2c0','#e2d5aa',('#f0dcbc','#ecd3b2','#e6c98a'),vein='#d9cb9c')).replace('PAPC',te.paper('#1a4d41','#18473c','#1f5649',('#245f50','#1c5144','#2d6b59'))).replace('PAPD',te.paper('#d6b174','#d9b479','#d2aa6b',thorns=True,vein='#cda25f')).replace('PAPE',te.paper('#ebd798','#eddaa0','#e4cd88',('#efd08a','#e8c67a','#e3ab3f'),vein='#dcc07a')),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 26. Tower of Babel (Daniel 2026-12-27: "please make a tower of babel themed tract"): Genesis 11:1-9 as a builder's drawing, then brick, tar and
# dust. Drawings in tract_babel.py.
import tract_babel as bb
LIB={}
rose=lambda **k: once(lambda n:bb.tower(**k)[0],repr(sorted(k.items())))
top_=lambda e,b,lv=5,W=300,H=96: (lambda y,a: hp(bb.poles(-30,0,-104,56,e),-a*.45,y+H*.72+a*.2)+hp(bb.hoist(e,b),a*.52,y+H*.72+a*.19))(*bb.tower(levels=lv,W=W,H=H)[1:])
W_=bb.LINE
first=dstrip(bb.L('M-900 296H1800',W_,3)+bb.L(''.join(f'M{x} 296l-14 16' for x in range(-890,1800,22)),W_,1.6,'opacity=".6"')+''.join(hp(once(bb.kiln,bb.DEEP,W_,bb.FLAME),x,296,1.15) for x in (-620,-60,362,900,1420))+''.join(hp(once(bb.pile,bb.BLUE,W_,r_,n_),x,296) for x,r_,n_ in ((-820,5,6),(-420,6,5),(-250,4,6),(150,6,6),(790,7,6),(1130,5,6),(1650,6,5)))+''.join(hp(once(bb.carrier,'#eaf3ff',bb.BLUE,W_),x,296,1.12,k) for x,k in ((-520,1),(-160,1),(40,1),(506,1),(568,1),(630,1),(1040,-1),(1250,1),(1540,1)))+bb.dimension(266,458,326)+bb.upright(296,136,236),340)
second=dstrip(bb.wall(344,6,3)+''.join(hp(bb.wall(0,n,s,x0=0,x1=w),x,226) for x,w,n,s in ((-700,232,3,1),(-240,174,2,2),(60,116,2,4),(560,232,4,5),(1000,290,3,6),(1450,174,4,7)))+hp(once(bb.tar),500,222,.9)+hp(once(bb.pile,bb.BRICK,bb.TAR,3,4),270,222)+''.join(hp(so.man(bb.TAR,1,(a,b)),x,222,1.1,k) for x,k,a,b in ((390,-1,36,-40),(342,1,34,-46),(548,1,34,-84),(-440,1,36,-60),(-30,1,40,-50),(240,-1,32,-64),(900,1,40,-70),(1350,1,40,-80)))+''.join(hp(once(bb.carrier,bb.TAR,bb.BRICK),x,222,1.1,k) for x,k in ((-820,1),(450,-1),(180,-1),(840,-1),(1330,-1),(1700,-1))),340)
talk=dstrip(bb.P('#7d3120','M-900 300V270H1800V300Z')+''.join(hp(so.man(bb.TAR,1,(34,-66),(-20,-46)),x,274,1.25,k) for x,k in ((330,1),(560,-1),(60,1),(790,-1),(-300,1),(1130,-1)))+''.join(hp(bb.said(i,58,'#f7ecd2',bb.TAR,bb.TAR,k),x,116,1.05) for i,x,k in ((3,318,1),(9,572,-1),(26,48,1),(12,802,-1),(6,-312,1),(29,1142,-1)))+hp(once(bb.pile,bb.BRICK,bb.TAR,2,4),446,274),300)
third=dstrip('<path fill="url(#ry)" d="M330 0H570L980 340H-80Z"/>'+hp(rose(c='#5a2417',top='#6d3a26',e='#0a0706',dark='#1d0b07',levels=5,W=280,H=62),450,318)+bb.P('#0a0706','M-900 340V312Q-200 300 450 312T1800 308V340Z')+bb.scatter(2,26,-860,150,30,280,'#e9cf9f',(.2,.5),.9,90)+bb.scatter(5,26,750,1760,30,280,'#e9cf9f',(.2,.5),.9,90)+bb.scatter(9,7,250,320,20,190,'#ff9a2e',(.2,.4),1,70)+bb.scatter(11,7,590,650,20,190,'#ff9a2e',(.2,.4),1,70),340)
left_=dstrip(bb.P('#7d3120','M-900 180V150Q200 138 700 150T1800 146V180Z')+hp(once(bb.pile,bb.BRICK,bb.TAR,3,3),600,152)+hp(bb.trowel(),330,146,1)+hp('<g transform="rotate(100)">'+bb.tar()+'</g>',440,134,.9)+hp(bb.basket(),528,152)+hp('<g transform="rotate(74)">'+bb.ladder(260,bb.TAR)+'</g>',90,148)+hp(once(bb.pile,bb.BRICK,bb.TAR,5,6),-240,152)+hp(once(bb.pile,bb.BRICK,bb.TAR,4,5),920,152)+hp(bb.trowel(),1130,146,1,-1)+''.join(bb.B(bb.BRICK,bb.TAR,f'M{x} {y}l22 {k}l4 -11l-22 {-k}Z',1.6) for x,y,k in ((278,150,4),(486,156,-5),(566,160,3),(660,156,6),(20,156,5),(780,158,-4))),180)
far=lambda x,y,s,k: hp(so.man('#4a2418',1,(26,-52),(-18,-40)),x,y,s,k)
fourth=dstrip(hp(rose(c='#a8552f',top='#c98a5a',e='#5a2417',dark='#4a1d12',levels=4,W=170,H=46),450,200)+bb.P('#d2a766','M-900 340V214Q-200 176 450 192T1800 206V340Z')+''.join(far(*q) for q in ((270,206,.42,-1),(300,204,.4,-1),(600,204,.42,1),(632,206,.42,1),(240,232,.6,-1),(660,232,.6,1),(120,236,.62,-1),(780,236,.62,1)))+bb.P('#bb8a4a','M-900 340V270Q-100 236 450 250T1800 262V340Z')+''.join(far(*q) for q in ((384,276,.9,-1),(338,280,.84,-1),(530,276,.9,1),(578,280,.84,1),(20,286,.9,-1),(-60,290,.9,-1),(900,288,.9,1),(980,290,.9,1),(-420,300,1,-1),(1300,300,1,1)))+hp(once(bb.donkey,'#2e1510'),290,324,.86,-1)+hp(once(bb.donkey,'#2e1510'),650,326,.86,1)+hp(once(bb.donkey,'#2e1510'),-200,322,.9,-1)+hp(once(bb.donkey,'#2e1510'),1150,322,.9,1)+hp(so.man('#2e1510',1,(26,-52)),402,332,1.05,-1)+hp(so.man('#2e1510',1,(26,-52)),520,332,1.05,1),340)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':talk,'he-is-holy-gods':left_})
gy,ga=bb.tower()[1:]
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@<linearGradient id="ry" x2="0" y2="1"><stop stop-color="#fff0b8" stop-opacity=".85"/><stop offset="1" stop-color="#ffb52e" stop-opacity="0"/></linearGradient></defs>'
  +bb.L('M-900 560H1800M450 610V60',W_,1.4,'opacity=".5" stroke-dasharray="26 8 5 8"')+hp(bb.tower()[0]+top_(W_,bb.BLUE),450,548,1.04)+bb.dimension(138,762,614)+bb.upright(548,548+gy*1.04,800)+bb.upright(548,450,96)
  +''.join(hp(so.man('#eaf3ff',1,(26,-52)),x,584,.42,k) for x,k in ((250,1),(300,1),(640,-1),(590,-1),(30,1),(-60,1),(850,-1),(960,-1)))+''.join(hp(bb.kiln(bb.DEEP,W_,bb.FLAME),x,560,1) for x in (-240,1130))+''.join(hp(bb.pile(bb.BLUE,W_,5,6),x,560) for x in (-440,-90,1000,1330))+'</svg>').replace('@@',onlib()[6:-7])
grid=lambda a,b_:f'linear-gradient({b_} 1px,transparent 1px) 0 0/100px 100px,linear-gradient(90deg,{b_} 1px,transparent 1px) 50% 0/100px 100px,linear-gradient({a} 1px,transparent 1px) 0 0/20px 20px,linear-gradient(90deg,{a} 1px,transparent 1px) 50% 0/20px 20px'
page('babel','family=Saira+Stencil+One&family=IBM+Plex+Sans:ital,wght@0,500;0,700;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#17120f;color:#17120f;font:500 17.500px/1.45 "IBM Plex Sans",system-ui,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-size:1.1em}em,i{font-style:italic}b{font-weight:700}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:GRID,#17457d;text-align:center;padding:5svh 10px 0}
.scene{--k:min(64svh,640px);position:absolute;left:50%;bottom:0;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(24vw,14.500svh)/.9 "Saira Stencil One",Impact,sans-serif;color:#fff;letter-spacing:-.01em}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#17457d;border:2px solid #eaf3ff;outline:1px solid #eaf3ff;outline-offset:3px;color:#fff;padding:7px 14px 8px;margin-top:2.400svh;font-size:clamp(14.500px,4.100vw,25px);line-height:1.25}.say p+p{font-size:15px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#17120f;--r:#b5512f}.l0{background:GRID,#17457d;color:#fff;--h:#fff;--r:#8fc0f0}.l1{background:#e9cf9f;--h:#8f341b}.l2{background:#17120f;color:#f7ecd2;--h:#ff9a2e;--r:#b5512f}.l3{background:linear-gradient(#f6e3b8,#ecd09a);--h:#8f341b}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l0>.st{padding-top:22px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(24px,6.800vw,30px)/1.06 "Saira Stencil One",Impact,sans-serif;color:var(--h);margin:0 0 13px;padding-bottom:10px;text-wrap:balance;background:linear-gradient(90deg,var(--r) 34px,transparent 34px 38px,var(--r) 38px 72px,transparent 72px 76px,var(--r) 76px 110px,transparent 110px) 0 100%/100% 7px no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:15.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.28}.plain{text-align:center;font-size:18.500px;background:#f7ecd2;color:#17120f;border:solid #b5512f;border-width:12px 0;padding:18px 20px 20px;margin:36px auto 8px;max-width:820px;box-shadow:0 0 0 4px #17120f}.plain ul{text-align:left}
#beware{background:#a8482a;background-image:linear-gradient(335deg,#17120f 0,transparent 0),WALL;color:#17120f;padding:26px 14px 30px;margin-top:46px;border:4px solid #17120f}#beware h2{font-size:clamp(46px,14.500vw,130px);line-height:1;text-align:center;color:#ff9a2e;background:#17120f;margin:0 0 14px;padding:12px 0 14px}#beware .b{background:#f7ecd2;border:4px solid #17120f;padding:18px 16px 20px}#beware .c{text-align:center}
footer{background:#17120f;color:#f7ecd2;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19px}.cite{font-size:16.500px}h1{font-size:min(12.500vw,19svh);line-height:1}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:1svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b,#beware h2{max-width:7.350em;margin-left:auto;margin-right:auto}#beware .b{max-width:50em;padding:24px 32px 28px}header{padding-top:4svh}.scene{--k:min(70svh,760px)}}
'''.replace('GRID',grid('#ffffff12','#ffffff2b')).replace('linear-gradient(335deg,#17120f 0,transparent 0),WALL','''url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='116' height='48'%3E%3Crect width='116' height='48' fill='%2317120f'/%3E%3Cpath fill='%23b5512f' d='M2 2h54v20h-54zM31 26h54v20h-54z'/%3E%3Cpath fill='%23a34627' d='M60 2h54v20h-54zM89 26h27v20h-27zM0 26h27v20h-27z'/%3E%3C/svg%3E")'''),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 27. David and Goliath (Daniel 2026-12-27: "please make a david vs goliath themed tract"): 1 Samuel 17 cut from colored paper. Drawings in
# tract_goliath.py.
import tract_goliath as gl
LIB={}
def host(s,x0,x1,y,c,step=30,flip=1):
    g=''; r=__import__('random').Random(s)
    for x in range(x0,x1,step): g+=hp(once(gl.soldier,c),x+r.randrange(-6,7),y+r.randrange(-5,6),.62,flip)
    return g
first=dstrip(gl.P(gl.HILL,'M-900 340V96L-640 70L-420 104L-180 62L60 92L220 84L330 150L400 236L470 262L540 232L610 150L700 78L900 96L1120 58L1360 100L1560 70L1800 92V340Z')+host(3,-880,-190,88,gl.INK)+host(4,-160,226,86,gl.INK)+''.join(hp(once(gl.tent,gl.CREAM,gl.INK),x,y,k) for x,y,k in ((-760,150,1),(-520,160,1.1),(-260,148,1),(-20,156,1.1),(130,150,1),(262,158,.9)))+host(5,690,1790,84,gl.INK,30,-1)+''.join(hp(once(gl.tent,gl.RED,gl.INK),x,y,k) for x,y,k in ((640,158,.9),(770,146,1),(900,158,1.1),(1120,142,1),(1340,160,1.1),(1600,146,1)))
  +gl.G('#1d3c45',[(-900,340),(-900,236),(-300,216),(120,230),(330,262),(470,290),(600,262),(820,226),(1300,218),(1800,236),(1800,340)])+gl.P('#4d93a0','M420 262L486 268L452 288L540 306L470 340H330L440 308L400 290Z')+''.join(hp(once(gl.stone,14,s_),x,y) for x,y,s_ in ((396,330,'#a69f90'),(566,322,'#a69f90'),(356,318,'#a69f90'),(520,288,'#a69f90')))+hp(once(gl.soldier,gl.CREAM),344,262,.7)+hp(once(gl.goliath),592,268,.36,-1),340)
second=dstrip(gl.P('#8a2a18','M-900 460V404L-500 388L-60 402L420 390L900 404L1400 388L1800 402V460Z')+hp(once(gl.goliath),326,410,1.06)+hp(once(gl.shieldman),470,416,1)+''.join(hp(once(gl.fleeing,gl.INK),x,y,k) for x,y,k in ((572,416,.86),(634,408,.8),(700,418,.9),(770,406,.8),(846,418,.88),(930,410,.8),(1020,418,.9),(1130,408,.8),(1240,418,.88),(1380,410,.84),(1520,418,.9),(1680,410,.84)))+host(8,-880,150,400,gl.INK,36),460)
kit=dstrip(gl.brook(112,70)+gl.P('#c8923e','M-900 180V150L-300 158L200 146L500 160L1000 148L1800 158V180Z')+hp(gl.sling_kit(),450,104,.98)+''.join(hp(once(gl.stone,k,'#a69f90','#7d766a'),x,y) for x,y,k in ((60,134,22),(120,146,15),(780,138,24),(850,150,16),(-200,140,20),(1080,142,22),(-500,146,18),(1400,146,20))),180)
third=dstrip(gl.P('#1d3c45','M-900 400V330L-300 318L300 336L800 322L1800 334V400Z')+gl.L('M300 134L588 64',gl.LIT,3,'stroke-dasharray="22 14"')+hp(once(gl.david),310,350,1.22)+hp(once(gl.goliath),606,356,.94,-1)+gl.G(gl.LIT,[(578,66),(566,40),(556,62),(530,54),(546,74),(522,88),(550,88),(552,112),(566,92)])+hp(once(gl.stone,9),556,74)+host(6,-880,130,330,gl.INK,34)+host(7,800,1790,328,gl.INK,34,-1),400)
beasts_=dstrip(gl.P('#c8923e','M-900 300V262L-400 250L200 266L700 252L1800 264V300Z')+hp(gl.lion(),344,268,.92)+hp(gl.bear(),585,270,1.02)+''.join(hp(once(gl.sheep),x,y,k,m) for x,y,k,m in ((130,276,1,-1),(60,282,1,-1),(-40,274,1,1),(-200,280,1,-1),(-330,276,1,1),(740,276,1,1),(810,284,1,1),(920,276,1,-1),(1080,282,1,1),(1260,278,1,1),(1500,282,1,-1))),300)
fourth=dstrip(gl.P('#c8923e','M-900 400V300L-300 288L300 304L900 290L1800 302V400Z')+''.join(hp(once(gl.fleeing,gl.INK),x,y,k) for x,y,k in ((726,296,.7),(800,300,.76),(870,294,.7),(960,300,.76),(1060,296,.7),(1180,300,.76),(1300,296,.7),(1450,300,.76),(1620,298,.7)))+host(9,-880,120,300,gl.INK,36)+hp(gl.david(False,False),398,322,1.5)+hp(gl.sword(),470,170,1.22)+hp(gl.fallen(),452,374,1.02)+''.join(hp(tw.vulture(gl.INK),x,y,k) for x,y,k in ((300,60,.6),(612,50,.7),(700,110,.5),(180,120,.5),(-100,70,.7),(1000,70,.6),(1300,110,.5),(-500,100,.6))),400)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':kit,'he-is-holy-gods':beasts_})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+gl.P(gl.HILL,'M-900 660V420L-600 372L-300 410L-60 366L260 400L380 470L520 470L660 402L940 366L1200 414L1500 370L1800 410V660Z')+host(3,-880,1790,392,gl.INK)
  +gl.P('#1d3c45','M-900 660V560L-200 540L450 556L1100 540L1800 562V660Z')+hp(gl.david(),462,606,1.62)+gl.between()+'</svg>').replace('@@',gl.DEFS+onlib()[6:-7])
page('goliath','family=Londrina+Solid:wght@900&family=Karla:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#191416;color:#191416;font:500 17.500px/1.45 Karla,system-ui,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-size:1.1em}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#dd4622;text-align:center;padding:4svh 10px 0}
.scene{--k:min(58svh,600px);position:absolute;left:50%;bottom:0;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:900 min(31vw,18svh)/.82 "Londrina Solid",Impact,sans-serif;color:#191416}h1 span{display:block}h1 span:first-child{color:#f5e9d0;transform:rotate(-2deg)}h1 span:last-child{transform:rotate(1.500deg)}
.say{position:relative;z-index:1;display:inline-block;background:#191416;color:#f5e9d0;padding:11px 18px 13px;margin:2svh -8px 0;font-size:clamp(14.500px,4.050vw,26px);line-height:1.22;clip-path:polygon(1% 8%,98% 0,100% 90%,3% 100%)}.say p+p{font-size:15.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#191416;--b:#f0c05a}.l0{background:#f5e9d0;--h:#f5e9d0;--b:#dd4622}.l1{background:#eab05a;--h:#f5e9d0;--b:#191416}.l2{background:#28505a;color:#f5e9d0}.l3{background:#f5e9d0;--h:#f5e9d0;--b:#28505a}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.l0>.st{background:#eab05a;box-shadow:0 0 0 100vw #eab05a}.l1>.st{background:#dd4622;box-shadow:0 0 0 100vw #dd4622}.l2>.st{background:#dd4622;box-shadow:0 0 0 100vw #dd4622}.l3>.st{background:#dd4622;box-shadow:0 0 0 100vw #dd4622}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:8px}
.v{padding:28px 0 0;break-inside:avoid}
h2{font:900 clamp(29px,8.200vw,36px)/.98 "Londrina Solid",Impact,sans-serif;letter-spacing:.01em;color:var(--h);background:var(--b);display:table;padding:10px 20px 11px 22px;margin:0 0 13px -18px;text-wrap:balance;clip-path:polygon(0 6%,97% 0,100% 88%,2% 100%)}.v:nth-child(even) h2{clip-path:polygon(0 0,100% 9%,97% 100%,1% 92%)}h2 a{display:block}
.b>*+*{margin-top:12px}.cite{font-size:15.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.28}.plain{text-align:center;font-size:19px;background:#dd4622;color:#fff;padding:30px 24px 32px;margin:34px auto 6px;max-width:820px;clip-path:polygon(1% 5%,99% 0,100% 95%,0 100%)}.plain ul{text-align:left}
#beware{background:#191416;color:#f5e9d0;padding:40px 24px 44px;margin-top:44px;clip-path:polygon(0 1.500%,99% 0,100% 99%,1% 100%)}#beware h2{display:block;font-size:clamp(66px,20vw,180px);line-height:.9;text-align:center;color:#dd4622;background:none;margin:0 0 14px;padding:0;clip-path:none}#beware .c{text-align:center}
footer{background:#191416;color:#f5e9d0;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}h2{margin-left:0}body{font-size:19.500px}.cite{font-size:17px}h1{font-size:min(17vw,25svh);line-height:.95}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:0}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:44px 60px 54px}#beware .b{max-width:44em;margin:auto}header{padding-top:2svh}.scene{--k:min(66svh,720px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 28. Seven Spirits of God (Daniel 2026-12-27: "please make a seven spirits of God themed tract"): a mosaic of small stones, after Revelation 4:5,
# Exodus 25:31-37, Zechariah 3:9 and 4:2-10, and docs/atc/sevenspirits/. Drawings in tract_spirits.py.
import tract_spirits as sv
layers=bands([dstrip(sv.one_lampstand(),350),dstrip(sv.seven_eyes(),330),dstrip(sv.all_the_earth(),360),dstrip(sv.before_the_throne(h=420,cy=-120,y=392,tall=120,fire=128),420)],{'christmas-is-a-lie':dstrip(sv.two_olives(),320),'he-is-holy-gods':dstrip(sv.seven_flames(),190)})
front='<svg class="scene" viewBox="0 0 900 1100" preserveAspectRatio="xMidYMax meet" aria-hidden="true">'+sv.before_the_throne(-560,1460,1100,cy=548,y=1062,gap=62,tall=126,fire=122,size=10)+'</svg>'
page('spirits','family=Cinzel:wght@800;900&family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0a1630;color:#14264a;font:400 19px/1.45 "Gentium Book Plus",Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#0a1630 PLAIN;text-align:center;padding:4svh 10px 0}
.scene{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.ins{position:relative;z-index:1;display:inline-block;background:#0a1630;padding:14px 18px 14px;border:3px solid #e6b035;box-shadow:0 0 0 9px #0a1630,0 0 0 11px #a8741c}
h1{font:900 min(20vw,12svh)/1 Cinzel,Georgia,serif;letter-spacing:-.02em;color:#e6b035}h1 span{display:block}
@supports(-webkit-background-clip:text) or (background-clip:text){h1,#beware h2{background:#6b4410 STONES;-webkit-background-clip:text;background-clip:text;color:transparent}}
.say{color:#fff8e0;margin-top:1.200svh;font-size:clamp(14.500px,4vw,24px);line-height:1.25}.say p+p{font-size:15.500px}
.lay{position:relative;padding:0 18px 66px;overflow-x:clip;--h:#17376f}.lay::before,.lay::after{content:"";display:block;height:36px;margin:0 -18px;background:BAND 50% 0}.lay::after{position:absolute;left:0;right:0;bottom:0;margin:0;height:0}.l0{background:#f7f0dc}.l1{background:#10254d;color:#fbf4e2;--h:#f8d977}.l2{background:#ecd9a6}.l3{background:#0e463c;color:#fbf4e2;--h:#f8d977}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw);background:#0a1630;box-shadow:0 0 0 100vw #0a1630}.in .st{margin-top:44px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:900 clamp(22px,6.200vw,28px)/1.12 Cinzel,Georgia,serif;color:var(--h);margin:0 0 12px;padding-bottom:16px;text-wrap:balance;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='90' height='9'%3E%3Cpath fill='%23cf3518' d='M0 0h9v9H0zM13 0h9v9h-9zM26 0h9v9h-9zM39 0h9v9h-9zM52 0h9v9h-9zM65 0h9v9h-9zM78 0h9v9h-9z'/%3E%3Cpath fill='%23ffb93d' d='M2.500 2.500h4v4h-4zM15.500 2.500h4v4h-4zM28.500 2.500h4v4h-4zM41.500 2.500h4v4h-4zM54.500 2.500h4v4h-4zM67.500 2.500h4v4h-4zM80.500 2.500h4v4h-4z'/%3E%3C/svg%3E") 0 100% no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:22px;line-height:1.28}.plain{text-align:center;font-size:20px;background:#0a1630;color:#fbf4e2;border:3px solid #e6b035;box-shadow:0 0 0 7px #0a1630,0 0 0 9px #a8741c;padding:20px 18px 22px;margin:44px auto 14px;max-width:820px}.plain ul{text-align:left}
#beware{background:#0a1630;color:#fbf4e2;border:3px solid #e6b035;box-shadow:0 0 0 7px #0a1630,0 0 0 9px #a8741c;padding:26px 18px 30px;margin-top:52px}#beware h2{font-size:clamp(46px,14vw,130px);line-height:1;text-align:center;color:#e6b035;margin:0 0 14px;padding:0}#beware .c{text-align:center}
footer{background:#0a1630;color:#fbf4e2;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@supports(-webkit-background-clip:text) or (background-clip:text){#beware h2{background:#6b4410 STONES;-webkit-background-clip:text;background-clip:text;color:transparent}}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:20.500px}.cite{font-size:18px}h1{font-size:min(9vw,14svh)}h1 span{display:inline-block;padding:0 .12em}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:36px 60px 46px}#beware .b{max-width:44em;margin:auto}}
'''.replace('PLAIN',sv.css(sv.plain(),180,180,sv.GROUT)).replace('BAND',sv.band()).replace('h1,#beware h2{background:#6b4410 STONES','h1{background:#6b4410 STONES',1).replace('STONES',sv.css(sv.gold(),90,90,'#6b4410'))
 .replace('.lay::before,.lay::after{','.lay::before{').replace('.lay::after{position:absolute;left:0;right:0;bottom:0;margin:0;height:0}',''),f'<header>{front}<div class="ins">{H1}<div class="say">{"".join(cover)}</div></div></header><main>{layers}</main>{foot}')


# ---- 29. Ezekiel 10 (Daniel 2026-12-27: "please make an ezekiel 10 themed tract"): 1930s metalwork in black, gold and beryl. The cherubs are as
# Ezekiel tells of them, with four faces and four wings. Drawings in tract_ezekiel.py.
import tract_ezekiel as ez
LIB={}
ch=lambda x,y,k: hp(once(ez.cherub),x,y,k)
wh=lambda x,y,k: hp(once(ez.wheel),x,y,k)
first=dstrip(ez.fan(450,-40,0,1500,'#2a1410',61,180,360,.5)+ez.city(3,322,'#241a16',ez.GOLD,340,k=1.05,lit=ez.LIT)+ez.falling(1,26,-880,1780,96,250)+ez.falling(6,5,250,650,60,170,(12,18))+''.join(hp(once(ez.fire,60,90,s_),x,340) for s_,x in ((1,-700),(2,-330),(3,60),(4,330),(2,560),(1,860),(3,1200),(4,1580))),340)
second=dstrip(ez.L(''.join(f'M{x} {y}l46 34l-26 10l52 40l-28 8l40 44' for x,y in ((-640,40),(-320,30),(170,-30),(610,-30),(1010,40),(1420,30))),ez.LIT,5)+''.join(wh(x,168,1.02) for x in (108,336,564,792))+ez.P(ez.GOLD,'M-900 312H1800V318H-900ZM-900 324H1800V327H-900Z'),330)
hand_=dstrip(''.join(hp(once(ez.fire,170,260,s_),x,300) for s_,x in ((7,560),))+''.join(hp(once(ez.fire,96,150,s_),x,300) for s_,x in ((2,-700),(3,-420),(1,-120),(4,120),(3,880),(2,1140),(1,1420)))+hp(ez.reaching(),470,166,1.02)+ez.P(ez.OLD,'M-900 300V294H1800V300Z'),300)
third=dstrip(ez.C(450,190,360,'url(#gl)')+ez.fan(450,250,60,1400,ez.LIT,47,0,180,.4).replace('/>',' opacity=".28"/>')+hp(ez.house(),450,322,1.02)+ez.clouds(3,318)+ez.clouds(5,344,r=50)+''.join(ez.cloud(x,y,r,ez.IVORY,'#d9bf86',4) for x,y,r in ((250,250,40),(214,196,34),(650,250,40),(690,196,34),(280,290,36),(620,290,36))),350)
eyes=dstrip(''.join(ez.feather(x,196,90,184,40,('url(#em)',ez.EMBER)[i%2],ez.INK,(.84,.6,.36)) for i,x in enumerate(range(-890,1800,40))),170)
fourth=dstrip(ez.C(450,96,300,'url(#gl)')+ez.fan(450,110,40,1400,ez.LIT,47,0,180,.4).replace('/>',' opacity=".3"/>')+ez.city(9,396,'#241a16',ez.OLD,430,k=.7)+hp(ez.gate(),450,424,1)+''.join(ch(x,y,k) for x,y,k in ((330,262,.42),(570,262,.42)))+''.join(wh(x,y,k) for x,y,k in ((238,236,.3),(662,236,.3)))+''.join(ch(x,y,k) for x,y,k in ((410,300,.46),(496,300,.46)))+wh(330,292,.32)+wh(576,292,.32)+ez.P(ez.GOLD,'M-900 424H1800V430H-900Z'),430)
layers=bands([first,second,third,fourth],{'christmas-is-a-lie':hand_,'he-is-holy-gods':eyes})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>@@</defs>'+hp(ez.throne(),450,186,.86)+hp(once(ez.fire,150,240,5),450,636)+''.join(hp(once(ez.fire,100,170,s_),x,636) for s_,x in ((1,-420),(2,-90),(3,240),(4,660),(2,990),(1,1320)))
  +'<g class="one">'+''.join(ch(x,612,.86) for x in (0,900,1350))+ch(450,616,.9)+''.join(wh(x,572,.68) for x in (262,638,1125,1560))+'</g><g class="four">'+''.join(ch(x,616,.84) for x in (-153,249,651,1053))+''.join(wh(x,580,.56) for x in (-26,376,524,926))+'</g></svg>').replace('@@',ez.DEFS+onlib()[6:-7])
page('ezekiel10','family=Limelight&family=Spectral:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#100e13;color:#1c1714;font:500 18px/1.47 Spectral,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-size:1.08em}em,i{font-style:italic}b{font-weight:800}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#100e13;text-align:center;padding:4.500svh 10px 0}
.scene{--k:min(62svh,640px);position:absolute;left:50%;bottom:0;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(22.500vw,13.500svh)/1 Limelight,Georgia,serif;color:#d9a63c}h1 span{display:block}
@supports(-webkit-background-clip:text) or (background-clip:text){h1 span{background:linear-gradient(#fbe3a0,#d9a63c 45%,#94651d 52%,#fbe3a0 88%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.four{display:none}
.say{position:relative;z-index:1;display:inline-block;background:#100e13;color:#fbe3a0;padding:7px 16px 8px;margin-top:1.200svh;font-size:clamp(14.500px,4.100vw,25px);line-height:1.25;border:solid #d9a63c;border-width:2px 0;box-shadow:0 5px 0 #100e13,0 7px 0 #d9a63c,0 -5px 0 #100e13,0 -7px 0 #d9a63c}.say p+p{font-size:15.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#d9a63c;--b:#100e13;--e:#d9a63c}.l0{background:#17141b;color:#f4ead4;--h:#fbe3a0;--b:#5e1a10}.l1{background:#f4ead4;--h:#fbe3a0;--e:#0f4d4a;--b:#0f4d4a}.l2{background:#0f4d4a;color:#f4ead4;--h:#fbe3a0;--b:#100e13}.l3{background:#f4ead4;--h:#fbe3a0;--e:#a3240f;--b:#a3240f}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.lay>.st,.in .st{background:#100e13;box-shadow:0 0 0 100vw #100e13}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(21px,6vw,27px)/1.16 Limelight,Georgia,serif;color:var(--h);background:linear-gradient(90deg,var(--b) 0 calc(100% - 22px),transparent 0 calc(100% - 18px),var(--b) 0 calc(100% - 12px),transparent 0 calc(100% - 8px),var(--b) 0 calc(100% - 5px),transparent 0);display:table;padding:8px 38px 9px 18px;margin:0 0 13px -18px;text-wrap:balance}h2 a{display:block}
.b>*+*{margin-top:12px}.cite{font-size:15.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21.500px;line-height:1.28}.plain{text-align:center;font-size:19px;background:#100e13;color:#fbe3a0;border:2px solid #d9a63c;box-shadow:0 0 0 5px #100e13,0 0 0 7px #d9a63c;padding:20px 18px 22px;margin:42px auto 14px;max-width:820px}.plain ul{text-align:left}
#beware{background:#100e13;color:#f4ead4;border:2px solid #d9a63c;box-shadow:0 0 0 5px #100e13,0 0 0 7px #d9a63c;padding:26px 18px 30px;margin-top:52px}#beware h2{display:block;font-size:clamp(44px,14vw,130px);line-height:1;text-align:center;color:#ff9a2e;background:none;margin:0 0 14px;padding:0}#beware .c{text-align:center}
footer{background:#100e13;color:#f4ead4;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}h2{margin-left:0}body{font-size:19.500px}.cite{font-size:17px}h1{font-size:min(11vw,17svh)}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:.6svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:36px 60px 46px}#beware .b{max-width:44em;margin:auto}header{padding-top:2.500svh}.scene{--k:min(68svh,740px)}.one{display:none}.four{display:inline}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 30. Falling code (Daniel 2026-12-27: "please make a “the matrix” themed tract"): green Hebrew and Greek letters coming down a dark screen, a red
# pill and a blue one. Our own art, nothing from the film. Drawings in tract_falling.py.
import tract_falling as fc
LIB={}
hall=dstrip('<g>'+fc.hallway()+'</g>',340)
skyline=dstrip(fc.rain(4,-890,1790,-10,230,20,1.25,3,.75)+fc.city(3,342),340)
ring=dstrip('<g opacity=".9">'+fc.telephone().join(('<g transform="translate(552 176)">','</g>'))+'</g>'+fc.L('M-900 178H1800',fc.MID,2),190)
halt=dstrip(fc.ripples(((300,70,1.1),(500,150,1.35),(330,236,.9),(40,190,1.2),(-240,90,1.1),(-520,210,1.3),(780,80,1.1),(1010,200,1.3),(1290,110,1.1),(1560,210,1.2)),300),300)
both=dstrip(fc.rain(9,-890,1790,-10,240,20,1.2,2,.8)+hp(fc.pill('pr',-14),354,120,.95)+hp(fc.pill('pb',12),546,124,.95),240)
opened=dstrip(fc.doorway(),360)
layers=bands([hall,skyline,ring,opened],{'christmas-is-a-lie':halt,'he-is-holy-gods':both})
front=f'<div class="rain far"></div><div class="rain"></div><svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>{fc.defs()}{fc.PILLS}{fc.LIGHT}</defs>'+fc.C(450,400,330,'url(#lo)').replace('/>','opacity=".55"/>')+fc.floor(470,180,n=30)+hp(fc.table(),450,430)+hp(fc.pill('pr',-10),345,408,.92)+hp(fc.pill('pb',10),555,408,.92)+'</svg>'
page('code','family=Share+Tech+Mono&family=JetBrains+Mono:ital,wght@0,500;0,800;1,500&family=Noto+Sans+Hebrew:wght@600','''
body{background:#010603;color:#c9f7d6;font:500 16px/1.5 "JetBrains Mono",ui-monospace,monospace}[lang=he]{font-family:"Noto Sans Hebrew",sans-serif}em,i{font-style:italic}b{font-weight:800;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#010603;text-align:center;padding:5svh 10px 0}
.rain{position:absolute;left:0;right:0;top:-900px;bottom:0;background:RAIN 50% 0;animation:fall 34s linear infinite}.rain.far{background-image:FARR;animation-duration:70s}@keyframes fall{to{transform:translateY(900px)}}@media(prefers-reduced-motion:reduce){.rain{animation:none}}
.scene{--k:min(62svh,640px);position:absolute;left:50%;bottom:-8px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(31vw,17svh)/.86 "Share Tech Mono",ui-monospace,monospace;letter-spacing:-.045em;color:#f2fff6;-webkit-text-stroke:.022em #f2fff6;text-shadow:0 0 .04em #35f07c,0 0 .14em #35f07c,0 0 .4em #17a24d,0 0 .1em #010603}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#010603e8;border:1.500px solid #35f07c;color:#c9f7d6;padding:8px 13px 9px;margin-top:2.400svh;font:clamp(12.500px,3.480vw,24px)/1.3 "Share Tech Mono",ui-monospace,monospace;letter-spacing:-.025em;box-shadow:0 0 18px #17a24d88}.say p+p{font-size:14px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#35f07c;--b:#f2fff6;--r:#17a24d}.l0{background:#010603}.l1{background:#04150b}.l2{background:#c4f2d0;color:#03180b;--h:#03180b;--b:#03180b;--r:#118041}.l3{background:#010603}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l2 .st{background:#010603;box-shadow:0 0 0 100vw #010603}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(25px,7.200vw,32px)/1.06 "Share Tech Mono",ui-monospace,monospace;letter-spacing:-.02em;color:var(--h);-webkit-text-stroke:.6px;margin:0 0 13px;padding:0 0 9px;text-wrap:balance;border-bottom:2px solid var(--r)}h2::after{content:"";display:inline-block;width:.48em;height:.78em;margin-left:.16em;background:var(--h);vertical-align:-.06em}
.b>*+*{margin-top:12px}.cite{font-size:14.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:19px;line-height:1.3}.plain{text-align:center;font-size:16.500px;background:#010603;color:#c9f7d6;--b:#f2fff6;border:1.500px solid #35f07c;box-shadow:0 0 22px #17a24d66;padding:20px 18px 22px;margin:36px auto 8px;max-width:820px}.plain ul{text-align:left}
#beware{background:#010603;color:#c9f7d6;--b:#f2fff6;border:3px solid #ff3b2a;box-shadow:0 0 26px #ff3b2a77;padding:22px 16px 26px;margin-top:46px}#beware h2{font-size:clamp(58px,19vw,170px);line-height:1;text-align:center;color:#ff4a38;-webkit-text-stroke:.02em;border:0;margin:0 0 12px;padding:0;text-shadow:0 0 .2em #ff3b2a99}#beware h2::after{display:none}#beware .c{text-align:center}
footer{background:#010603;border-top:2px solid #17a24d;color:#c9f7d6;--b:#f2fff6;padding:28px 18px 46px;display:grid;gap:10px;text-align:center;font-size:15.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:17px}.cite{font-size:15px}h1{font-size:min(14vw,22svh);line-height:.95}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:.600svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b{max-width:46em;margin:auto}header{padding-top:4svh}.scene{--k:min(66svh,720px)}}
'''.replace('RAIN',fc.sheet(3,420,900,20,14,0,.8)).replace('FARR',fc.sheet(8,300,900,14,14,3,.9)),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 31. Soap (Daniel 2026-12-27: "please make a “fight club” themed tract"): the title pressed into a bar of pink soap, in a concrete basement under one
# bare bulb. Our own art, nothing from the film. Drawings in tract_soap.py.
import tract_soap as sp_
LIB={}
under=dstrip(sp_.basement(),340)
blow=dstrip(hp(sp_.burst(),450,160)+hp(sp_.fist(),440,166,.95)+hp(sp_.fist('#a8744f','#6a432c'),460,166,.95,-1)+f'<path fill="#d8a27c" stroke="{sp_.INK}" stroke-width="4" d="M44 137H-930V204H44"/><path fill="#a8744f" stroke="{sp_.INK}" stroke-width="4" d="M856 137H1830V204H856"/>',320)
sheets=dstrip(''.join(f'<g transform="translate({x} {24+(i*37)%22}) rotate({(-3,2,-1.5,3,-2)[i%5]})">{once(sp_.sheet,i%4+1)}</g>' for i,x in enumerate(range(-860,1800,186))),290)
wash=dstrip(sp_.pipe(150,w=14)+''.join(hp(once(lambda s:sp_.bar()+hp(sp_.suds(s,250,64),0,78),i%3+2),x,82,.86) for i,x in enumerate(range(-790,1800,248)))+sp_.bubbles(6,60,-900,1800,6,60,12),180)
goods=dstrip(hp(sp_.catalog(),0,246),256)
hill=lambda c,y,a: f'<path fill="{c}" d="M-900 342V{y}Q-300 {y-a} 450 {y}T1800 {y-a/2:.0f}V342Z"/>'
wires=''.join(sp_.L(f'M{x} 340V96M{x-34} 112H{x+34}M{x-28} 130H{x+28}','#23221b',7)+sp_.L(f'M{x-30} 108Q{x+160} 150 {x+320} 108M{x+30} 108Q{x+190} 160 {x+380} 108','#23221b',2) for x in (-840,-490,-140,210,690,1040,1390,1740))
lone=dstrip(sp_.C(700,70,26,'#d8d2a8')+hill('#33312a',250,30)+wires+hp(once(sp_.house),462,304,.86)+hill('#1c1b15',314,8)+sp_.L(''.join(f'M{x} 318l{d} -{h}' for x,d,h in ((x,(x*7)%9-4,10+(x*13)%14) for x in range(-890,1800,17))),'#1c1b15',3),340)
layers=bands([under,blow,sheets,lone],{'christmas-is-a-lie':goods,'he-is-holy-gods':wash})
front=(f'<svg class="hang" viewBox="0 0 900 200" aria-hidden="true"><defs>{sp_.DEFS}{onlib()[6:-7]}</defs>'+sp_.pipe(6,joints=(-300,120,300,640,900,1300),drips=(350,))+hp(sp_.bulb(66,420),450,12)+'</svg>')
low=(f'<svg class="scene" viewBox="0 0 900 260" aria-hidden="true"><path fill="{sp_.FLOOR}" d="M-1500 96H2400V262H-1500Z"/>'+sp_.L('M-1500 97H2400',sp_.INK,6)+'<ellipse cx="450" cy="180" rx="330" ry="58" fill="#d9cf6a" opacity=".3"/>'
  +hp(sp_.bar(),350,120,.72)+hp(sp_.bar(),560,124,.72)+hp(sp_.bar(),455,66,.72)+hp(sp_.suds(5,420,90,60,8,28),455,196)+''.join(hp(sp_.shoes(),x,112,1.3,k) for x,k in ((150,1),(60,-1),(780,1),(880,-1),(-160,1),(1080,-1)))+sp_.bubbles(3,16,240,680,0,120,16)+'</svg>')
grit='''url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420'%3E%3Cfilter id='n' x='0' y='0' width='1' height='1'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='FREQ' numOctaves='4' seed='SEED' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 TINT 0 0 0 0 TINT 0 0 0 0 TINT KEYS'/%3E%3C/filter%3E%3Crect width='420' height='420' filter='url(%23n)'/%3E%3C/svg%3E")'''
def gritty(freq,seed,tint,keys):
    return grit.replace('FREQ',str(freq)).replace('SEED',str(seed)).replace('TINT',str(tint)).replace('KEYS',keys)
page('soap','family=Bowlby+One&family=Courier+Prime:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#12110d;color:#12110d;font:400 18px/1.42 "Courier Prime",Courier,monospace}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(90vmax 70vmax at 50% 14%,#0000 0,#12110d99 100%),STAIN,GRIT,#7a7769;text-align:center;padding:23svh 12px 0}
.hang{--k:min(24svh,230px);position:absolute;left:50%;top:0;height:var(--k);width:calc(var(--k)*4.500);margin-left:calc(var(--k)*-2.250);overflow:visible}
.scene{--k:min(27svh,270px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*3.460);margin-left:calc(var(--k)*-1.730);overflow:visible}
h1{position:relative;z-index:1;display:inline-block;font:400 min(20.500vw,11.400svh)/.98 "Bowlby One",Impact,sans-serif;letter-spacing:-.02em;color:#b84a6b;padding:.24em .4em .3em;border-radius:.62em;background:linear-gradient(#ffd3df,#f19ab4 22%,#d9708f);box-shadow:inset 0 0 0 .05em #ffd3dfaa,inset 0 0 0 .13em #f19ab4,inset 0 .03em 0 .17em #a8405f88,0 .24em 0 #a8405f,0 .42em .4em #12110dbb;text-shadow:0 -.02em .01em #6d1f38,0 .032em .01em #ffdbe5}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#e9e6da;color:#12110d;padding:9px 14px 8px;margin-top:5.500svh;font-size:clamp(11.600px,3.180vw,24px);letter-spacing:-.025em;line-height:1.25;transform:rotate(-1.200deg);box-shadow:3px 5px 0 #12110d88}.say::before,.say::after{content:"";position:absolute;top:-9px;width:46px;height:17px;background:#d8cf9add}.say::before{left:-16px;transform:rotate(-34deg)}.say::after{right:-16px;transform:rotate(34deg)}.say p+p{font-size:14px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#12110d;--k:#f19ab4;--t:#12110d}.l0{background:GRIT,#b3af9f}.l1{background:TONER,#e9e6da}.l2{background:GRIT,#f0b3c4}.l3{background:GRIL,#1c1b15;color:#e9e6da;--h:#f19ab4;--k:#f19ab4}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l1>.st{background:#4a4840;box-shadow:0 0 0 100vw #4a4840}.l2>.st{background:#6f6c60;box-shadow:0 0 0 100vw #6f6c60}.l2 .in .st{background:#3d3b32;box-shadow:0 0 0 100vw #3d3b32}.l3>.st{background:#5a574c;box-shadow:0 0 0 100vw #5a574c}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(21px,5.900vw,27px)/1.12 "Bowlby One",Impact,sans-serif;color:var(--h);margin:0 0 12px;text-wrap:balance}h2::after{content:"";display:block;width:64px;height:12px;border-radius:6px;margin-top:9px;background:linear-gradient(#ffd3df,#f19ab4 40%,#d9708f);box-shadow:0 3px 0 #a8405f}
.b>*+*{margin-top:12px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.28}.plain{position:relative;text-align:center;font-size:18.500px;background:TONER,#e9e6da;color:#12110d;padding:26px 18px 22px;margin:40px auto 8px;max-width:820px;transform:rotate(-.700deg);box-shadow:5px 7px 0 #12110d66;border:1px solid #a8a493}.plain::before{content:"";position:absolute;top:-10px;left:50%;width:84px;height:20px;margin-left:-42px;background:#d8cf9add;transform:rotate(2deg)}.plain ul{text-align:left}
#beware{position:relative;background:linear-gradient(#ffd3df,#f19ab4 60px,#f19ab4 70%,#e08aa5);color:#12110d;border-radius:44px;box-shadow:inset 0 0 0 5px #ffd3dfaa,0 18px 0 #a8405f,0 30px 34px #000;padding:30px 24px 38px;margin-top:48px}#beware h2{font-size:clamp(46px,14.500vw,140px);line-height:1;text-align:center;color:#b84a6b;margin:0 0 14px;text-shadow:0 -.02em .01em #6d1f38,0 .032em .01em #ffdbe5}#beware h2::after{display:none}#beware .c{text-align:center}
footer{background:#12110d;color:#e9e6da;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19.500px}.cite{font-size:17.500px}h1{font-size:min(9.800vw,17svh);line-height:1}h1 span{display:inline-block;padding:0 .12em}#beware{padding:36px 60px 50px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(28svh,300px)}}
'''.replace('STAIN',gritty('.006 .0025',4,.05,'2.6 0 0 0 -1.25')).replace('GRIT',gritty('.7',2,.07,'0 1.5 0 0 -.68')).replace('GRIL',gritty('.7',2,.6,'0 1 0 0 -.5')).replace('TONER',gritty('.35',7,.05,'0 7 0 0 -5.05')),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div>{low}</header><main>{layers}</main>{foot}')


# ---- 32. Masks (Daniel 2026-12-27: "please make an “eyes wide shut” themed tract"): empty masks of gold and white, red velvet, candles and a dark great
# hall. Our own art, nothing from the film. Drawings in tract_masks.py.
import tract_masks as mk
LIB={}
hall=dstrip(mk.hall(),340)
FANS=((mk.RED,mk.WINE),('#1c1416','#6a585a'),('#1f4a3a','#0d2a20'),('#e9dcc4','#a88a5a'))
hung=lambda i,x,k=1.: mk.L(f'M{x-128*k:.0f} 172Q{x-150*k:.0f} 90 {x-126*k:.0f} -4M{x+128*k:.0f} 172Q{x+150*k:.0f} 90 {x+126*k:.0f} -4',mk.RED,5)+hp(once(lambda i:mk.half(('go','bk','go','iv')[i],('#8e1020','#1f6a4a','#1f4a7a','#8e1020')[i],FANS[i]),i%4),x,232,k)
walls=dstrip(f'<path fill="{mk.NIGHT}" d="M-900 0H1800V340H-900Z"/>'+''.join(f'<path fill="#1d0c10" d="M{x} 0h44v340h-44Z"/>' for x in range(-900,1800,88))+''.join(mk.C(x,190,260,'url(#cg)','opacity=".55"') for x in (-400,450,1300))+''.join(hung(i,x,.98) for i,x in enumerate((-882,-549,-216,117,450,783,1116,1449,1782))),340)
row_=dstrip(''.join(hp(once(mk.candle,h,w),x,212) for x,h,w in ((x,random.Random(x).randrange(44,132),random.Random(x+1).choice((16,20,24,28))) for x in range(-880,1800,46)))+f'<path fill="url(#go)" d="M-900 210H1800V220H-900Z"/>',222)
parted=dstrip(f'<path fill="{mk.BLACK}" d="M-900 0H1800V340H-900Z"/>'+mk.C(450,200,330,'url(#cg)')+hp(once(mk.fullface),450,184,.84)+hp(once(mk.fullface,'bk'),-240,190,.8)+hp(once(mk.fullface,'go',mk.GOLD,'#1f4a3a',False),1140,190,.8)+''.join(hp(once(mk.curtain,0,250,326,9,.5),x,0,1,k) for x,k in ((-600,1),(100,-1),(796,1),(1490,-1),(-610,-1),(1500,1)))+hp(once(mk.curtain,0,250,326,9,.72),110,0)+hp(once(mk.curtain,0,250,326,9,.72),790,0,1,-1)+hp(once(mk.valance,-900,1800,0,18,42),0,8),346)
post=dstrip(''.join(hp(once((mk.letter,mk.key,mk.beak)[i%3]),x+(26 if i%3==2 else 0),100-(8 if i%3==2 else 0),(1,.9,.66)[i%3]) for i,x in enumerate(range(-855,1800,217))),200)
shut=dstrip(f'<path fill="#0b0a14" d="M-900 0H1800V340H-900Z"/>'+night(6,110,h=200)+mk.C(640,60,30,mk.LIT)+mk.C(628,54,26,'#0b0a14')+f'<path fill="#15101a" d="M-900 340V210Q-700 120 -560 200T-200 180T60 170Q200 90 330 180T640 170Q800 90 960 180T1300 170T1800 160V340Z"/>'+f'<path fill="#2e2422" d="M-900 200H242V326H-900ZM658 200H1800V326H658Z"/><path fill="#5a4a46" d="M-900 190H242V206H-900ZM658 190H1800V206H658Z"/>'+''.join(mk.L(f'M{x} 188v-34m-6 10l6 -14l6 14','#b98a3a',4) for x in [*range(-880,230,30),*range(676,1800,30)])+hp(mk.gate(),450,326,.98)+f'<path fill="{mk.BLACK}" d="M-900 324H1800V342H-900Z"/>',340)
layers=bands([hall,walls,parted,shut],{'christmas-is-a-lie':row_,'he-is-holy-gods':post})
front=(f'<svg class="side" viewBox="0 0 250 640" preserveAspectRatio="none" aria-hidden="true">{mk.curtain(0,250,622,8,.42,3)}</svg><svg class="side r" viewBox="0 0 250 640" preserveAspectRatio="none" aria-hidden="true">{mk.curtain(0,250,622,8,.42,3)}</svg>'
  f'<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>{mk.DEFS}{onlib()[6:-7]}</defs>'+mk.checks(520,122)+mk.C(450,350,400,'url(#cg)').replace('/>','opacity=".8"/>')+hp(mk.candelabra(),30,600,1.05)+hp(mk.candelabra(),870,600,1.05)+''.join(hp(mk.candle(h,w),x,600) for x,h,w in ((256,120,24),(292,76,28),(644,84,28),(608,58,22),(326,46,22),(680,130,24)))+hp(mk.fullface(),450,430,1.12)+'</svg>'
  f'<svg class="top" viewBox="0 0 900 100" aria-hidden="true">{hp("<use href=chr34#vachr34/>".replace("chr34",chr(34)),0,0)}<defs><g id="va">{mk.valance(-1800,2700,8,18,36)}</g></defs></svg>')
dam=lambda c,o: f'''url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='96' height='132'%3E%3Cg fill='none' stroke='%23{c}' stroke-opacity='{o}' stroke-width='2' stroke-linecap='round'%3E%3Cg id='a'%3E%3Cpath d='M48 14C60 26 60 40 48 54C36 40 36 26 48 14ZM48 54C48 66 30 70 26 58C24 50 34 46 36 53M48 54C48 66 66 70 70 58C72 50 62 46 60 53M48 24V44'/%3E%3C/g%3E%3Cuse href='%23a' x='48' y='66'/%3E%3Cuse href='%23a' x='-48' y='66'/%3E%3C/g%3E%3C/svg%3E")'''
page('masks','family=Abril+Fatface&family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0a0506;color:#f6ead0;font:500 20.500px/1.36 "Cormorant Garamond",Garamond,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif;font-size:1.15em}em,i{font-style:italic}b{font-weight:700;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(70vmax 60vmax at 50% 60%,#3d0710,#160a0d 60%,#0a0506);text-align:center;padding:13svh 10px 0}
.side{position:absolute;left:-2vw;top:0;height:100%;width:clamp(80px,26vw,420px)}.side.r{left:auto;right:-2vw;transform:scaleX(-1)}.top{--k:min(12svh,110px);position:absolute;left:50%;top:0;height:var(--k);width:calc(var(--k)*9);margin-left:calc(var(--k)*-4.500);overflow:visible}
.scene{--k:min(62svh,620px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(24vw,13svh)/.9 "Abril Fatface",Didot,"Bodoni MT",serif;color:#f0c765;text-shadow:0 1px 0 #fff0bd,0 3px 0 #7d5419,0 0 26px #0a0506,0 0 14px #0a0506,0 6px 12px #000}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#f6ead0;color:#1d0c10;--b:#1d0c10;padding:6px 16px 8px;margin-top:2.200svh;font-size:clamp(16px,4.550vw,28px);line-height:1.18;box-shadow:inset 0 0 0 3px #f6ead0,inset 0 0 0 4.500px #a8752a,0 6px 18px #000}.say p+p{font-size:16.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#f0c765;--b:#fff6e0;--r:#d3a045}.l0{background:DAMA,#1c0b0f}.l1{background:DAMB,#f4e8cd;color:#1d0c10;--h:#8e1020;--b:#1d0c10;--r:#a8752a}.l2{background:DAMC,#5e0b18;--r:#f0c765}.l3{background:DAMA,#0d0709}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l1 .in .st{background:#160a0d;box-shadow:0 0 0 100vw #160a0d}.l2 .in .st{background:#2c060c;box-shadow:0 0 0 100vw #2c060c}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(26px,7.200vw,33px)/1.08 "Abril Fatface",Didot,"Bodoni MT",serif;color:var(--h);margin:0 0 11px;padding-bottom:14px;text-wrap:balance;background:radial-gradient(5px 5px at 50px 50%,var(--r) 98%,#0000),linear-gradient(90deg,var(--r) 38px,#0000 38px 62px,var(--r) 62px 100px,#0000 100px) 0 50%/100% 2px no-repeat;background-size:100% 10px,100% 2px;background-position:0 100%,0 calc(100% - 4px);background-repeat:no-repeat}
.b>*+*{margin-top:11px}.cite{font-size:18.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:24px;line-height:1.25}.plain{text-align:center;font-size:21.500px;background:#f6ead0;color:#1d0c10;--b:#1d0c10;padding:24px 22px 26px;margin:36px auto 8px;max-width:820px;box-shadow:inset 0 0 0 5px #f6ead0,inset 0 0 0 7px #a8752a,0 8px 20px #0a050699}.plain ul{text-align:left}
#beware{background:DAMB,#f4e8cd;color:#1d0c10;--b:#8e1020;padding:30px 22px 32px;margin-top:46px;box-shadow:inset 0 0 0 7px #f4e8cd,inset 0 0 0 10px #a8752a,0 0 0 4px #d3a045}#beware h2{font-size:clamp(54px,17vw,160px);line-height:1;text-align:center;color:#8e1020;background:none;margin:0 0 10px;padding:0}#beware .c{text-align:center}
footer{background:#0a0506;border-top:3px solid #d3a045;color:#f6ead0;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:19px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:22px}.cite{font-size:19.500px}header{padding-top:12svh}h1{font-size:min(11vw,18svh);line-height:1}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:1svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:36px 60px 46px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(62svh,680px)}}
'''.replace('DAMA',dam('d3a045','.1')).replace('DAMB',dam('a8752a','.13')).replace('DAMC',dam('f0c765','.1')),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 33. Old Los Angeles (Daniel 2026-12-27: "please make a “chinatown (film)” themed tract"): a detective's window in 1937, in sepia and amber. Our own
# art, nothing from the film. Drawings in tract_noir.py.
import tract_noir as no
LIB={}
d_hat,d_phone,d_cam,d_lamp,d_photo=no.shelf()
thing=lambda k: once(lambda k:{'hat':d_hat,'phone':d_phone,'camera':d_cam,'lamp':d_lamp}[k](),k)
snap=lambda a,k: once(d_photo,a,k)
groves=dstrip(no.grove(),340)
works=dstrip(no.dam(),340)
desk=dstrip(f'<path fill="{no.SEPIA}" d="M-900 186H1800V212H-900Z"/><path fill="{no.TAN}" d="M-900 186H1800v5H-900Z"/>'+''.join(hp(thing(k),x,188-(10 if k=='hat' else 0),s) for x,k,s in ((330,'phone',.95),(462,'hat',.86),(-10,'lamp',1),(140,'camera',1),(-250,'hat',.86),(-440,'phone',.95),(-640,'camera',1),(880,'camera',1),(1060,'hat',.86),(1240,'phone',.95),(1420,'lamp',1),(1620,'hat',.86)))+''.join(hp(snap(a,k),x,188) for x,a,k in ((604,-5,1),(690,4,0),(770,-3,1),(1530,4,0),(-820,-4,1),(-780,5,0))),212)
bed=dstrip(no.river(),340)
fruit=dstrip(''.join(no.P(no.LEAF if i%2 else '#7d8a3a',f'M{x} 60q{30*k} -44 64 {-20*k}q-20 34 -64 {20*k}Z') for i,(x,k) in enumerate((x,(-1)**i) for i,x in enumerate(range(-880,1800,54))))+no.L('M-900 64Q-450 40 0 64T900 64T1800 64',no.BROWN,8)+''.join(no.L(f'M{x} 58v26',no.BROWN,4)+no.C(x,112,34,no.ORANGE,f'stroke="{no.RUST}" stroke-width="3"')+no.L(f'M{x-20} 102q6 -14 18 -16','#ffd08a',5)+no.P(no.LEAF,f'M{x} 80q14 -16 32 -10q-12 14 -32 10Z') for x in range(-870,1800,88)),160)
lights=dstrip(no.street()+hp(no.car(),440,326,.92),340)
layers=bands([groves,works,bed,lights],{'christmas-is-a-lie':desk,'he-is-holy-gods':fruit})
front=(f'<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>{no.DEFS}{no.orange_defs()}{onlib()[6:-7]}</defs>'+no.C(450,330,300,'url(#lm)')+no.C(560,300,46,'#fff3cc')+no.hills('#b5682a',400,5,54,640)+no.city(12,540,'#8a4a20',None,lo=60,hi=150)+hp(no.tower(0,'#6a3517',no.GLOW),450,540,.98)+no.city(3,540,'#4a2413',no.AMBER,lo=30,hi=92)
  +''.join(hp(no.palm(h,s),x,560,k) for x,h,s,k in ((262,230,1,1.1),(318,170,4,1),(640,250,2,1.1),(-60,240,3,1.2),(60,180,5,1.1),(860,230,6,1.2),(990,190,7,1.1),(1180,240,8,1.2),(-300,230,9,1.2),(-460,180,2,1.1),(1360,190,3,1.1)))
  +'<g class="sl">'+no.L(''.join(f'M-1200 {y}H2100' for y in range(-560,520,34)),no.INK,11,'opacity=".2"')+'</g>'
  +f'<path fill="{no.BROWN}" d="M-1200 530H2100V642H-1200Z"/><path fill="{no.SEPIA}" d="M-1200 530H2100v16H-1200Z"/><path fill="{no.TAN}" d="M-1200 530H2100v5H-1200Z"/>'+hp(thing('hat'),328,578,1)+hp(thing('phone'),484,590,1.02)+hp(thing('lamp'),640,592,.98)+hp(thing('camera'),130,590,1.1)+hp(snap(-5,1),770,592,1.16)+hp(snap(4,0),862,594,1.16)+'</svg>')
page('noir','family=Righteous&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#170d08;color:#24140b;font:400 17.500px/1.5 "Libre Caslon Text",Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:repeating-linear-gradient(#170d0833 0 11px,#0000 11px 34px),linear-gradient(#5e2c13,#c4742a 42%,#f4c06c 78%);text-align:center;padding:10.500svh 10px 0}
.blind{position:absolute;inset:0 0 auto;height:8.500svh;background:repeating-linear-gradient(#e6c78f 0 7px,#b98a52 7px 9px,#3a2314 9px 11px);box-shadow:0 6px 0 #6d4626,0 8px 0 #f5e3bd,0 14px 20px #170d08aa}
.scene{--k:min(66svh,660px);position:absolute;left:50%;bottom:-6px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(26.500vw,14.500svh)/.88 Righteous,"Broadway",sans-serif;letter-spacing:-.015em;color:#fbe9c4;text-shadow:.012em .012em 0 #8f3a18,.024em .024em 0 #8f3a18,.036em .036em 0 #8f3a18,.05em .05em 0 #170d08,.066em .066em 0 #170d08,.08em .08em .02em #170d08}h1 span{display:block}
.say{position:relative;z-index:1;display:inline-block;background:#170d08;color:#f5e3bd;padding:7px 15px 8px;margin-top:2.400svh;font-size:clamp(13px,3.500vw,24px);line-height:1.3;border:1.500px solid #dd932c;outline:3px solid #170d08}.say p+p{font-size:14px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#8f3a18;--r:#dd932c}.l0{background:BLND,#f5e3bd}.l1{background:BLNL,#24140c;color:#f5e3bd;--h:#f8cd78}.l2{background:BLND,#dcb67a;--h:#6e2a10;--r:#8f3a18}.l3{background:BLNL,#170d08;color:#f5e3bd;--h:#f8cd78}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l1 .in .st{background:#b5733a;box-shadow:0 0 0 100vw #b5733a}.l2 .in .st{background:#f5e3bd;box-shadow:0 0 0 100vw #f5e3bd}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(25px,7vw,32px)/1.06 Righteous,"Broadway",sans-serif;color:var(--h);margin:0 0 12px;padding-bottom:14px;text-wrap:balance;background:linear-gradient(var(--r) 0 0) 0 100%/110px 2px,linear-gradient(var(--r) 0 0) 0 calc(100% - 4px)/76px 2px,linear-gradient(var(--r) 0 0) 0 calc(100% - 8px)/42px 2px;background-repeat:no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:15.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:20.500px;line-height:1.32}.plain{text-align:center;font-size:18px;background:#f5e3bd;color:#24140b;padding:20px 18px 22px;margin:36px auto 8px;max-width:820px;border:7px solid #fff6df;box-shadow:0 7px 16px #00000088}.plain ul{text-align:left}
#beware{background:#0f0805;color:#f5e3bd;border:3px solid #ff9a2e;border-radius:16px;box-shadow:0 0 22px #ff7a1e88,inset 0 0 22px #ff7a1e44;padding:24px 18px 28px;margin-top:46px}#beware h2{font-size:clamp(52px,17vw,160px);line-height:1;text-align:center;color:#fff0dc;background:none;margin:0 0 14px;padding:0;text-shadow:0 0 .05em #ff5a3a,0 0 .14em #ff5a3a,0 0 .34em #ff3a1e}#beware .c{text-align:center}
footer{background:#170d08;border-top:3px solid #6d4626;color:#f5e3bd;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:18.500px}.cite{font-size:16.500px}h1{font-size:min(13vw,19svh);line-height:.98}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:.800svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b{max-width:46em;margin:auto}header{padding-top:9.500svh}.scene{--k:min(66svh,740px)}}
'''.replace('BLND','repeating-linear-gradient(172deg,#6d46260f 0 26px,#0000 26px 60px)').replace('BLNL','repeating-linear-gradient(172deg,#f8cd7809 0 26px,#0000 26px 60px)'),f'<header>{front}<div class="blind"></div>{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 34. Clock tower (Daniel 2026-12-27: "please make a “back to the future” themed tract"): chrome lettering, lightning on a clock tower, two tracks of
# fire. Our own art, nothing from the film; the time displays are blank, since no one knows the day (Mark 13:32). Drawings in tract_clock.py.
import tract_clock as ck
LIB={}
CLOCKS,EIGHTIES=ck.clocks(),ck.eighties()
tick=lambda i: once(lambda i,_:CLOCKS[i],i,'clock'); toy=lambda i: once(lambda i,_:EIGHTIES[i],i,'toy')
dashes=dstrip(ck.panel(),340)
ticks=dstrip(f'<path fill="#2f4590" d="M-900 0H1800V262H-900Z"/>'+''.join(f'<path fill="#3a529f" d="M{x} 0h26v262h-26Z"/>' for x in range(-900,1800,52))+ck.C(450,140,300,'url(#fl)','opacity=".5"')+f'<path fill="#6d3a1c" stroke="{ck.INK}" stroke-width="4" d="M-910 234H1810V258H-910Z"/>'+''.join(hp(tick(i%6),x,234,.96) for i,x in zip([3,4,5,0,1,2,3,4,5,0,2,1,4,3,5,0,1,2],range(-840,1800,152))),264)
toys=dstrip(ck.L(''.join(f'M-900 {y}H1800' for y in (170,182,198,220)),'#e23d6b',3,'opacity=".7"')+ck.L(''.join(f'M{450+i*60} 160L{450+i*150} 240' for i in range(-24,25)),'#e23d6b',2,'opacity=".6"')+''.join(hp(toy(i),x,206,.92) for i,x in zip([1,2,4,0,1,5,3,2,0,1,4,5,3,1,2],range(-800,1800,176))),240)
main_st=dstrip(ck.town(),340)
trail=dstrip('<path fill="#0b0e1c" d="M-900 70H1800V182H-900Z"/>'+ck.L('M-900 72H1800',ck.STEEL,3)+ck.tongues(5,-900,104,1800,104,26,26,150)+ck.tongues(8,-900,168,1800,168,34,34,130),182)
gone=dstrip(ck.road(),340)
layers=bands([dashes,ticks,main_st,gone],{'christmas-is-a-lie':toys,'he-is-holy-gods':trail})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+ck.DEFS+onlib()[6:-7]+'</defs>'+ck.C(450,190,420,'url(#fl)','opacity=".8"')+ck.P('#1a2350',''.join(f'M{x} 566V{566-h}h{w}V566Z' for x,h,w in ((x,30+(x*13)%70,50+(x*7)%40) for x in range(-1200,2100,62))))
  +ck.bolt(9,700,-520,450,142,8,6)+f'<path fill="#0d1022" d="M-1200 560H2100V642H-1200Z"/><path fill="{ck.STEEL}" d="M-1200 560H2100v3H-1200Z"/>'+''.join(ck.C(x,520,20,'#16264a')+ck.C(x-16,536,20,'#16264a')+ck.C(x+16,536,20,'#16264a')+ck.L(f'M{x} 560V540','#0d1022',6) for x in (214,686,140,760,60,850,-60,980,-240,1160))
  +hp(ck.tower(),450,562,.79)+ck.C(450,142,46,'url(#fl)')+ck.tongues(2,268,640,405,572,26,7,20)+ck.tongues(3,632,640,495,572,26,7,20)+'</svg>')
page('clock','family=Russo+One&family=Chakra+Petch:ital,wght@0,500;0,700;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#070a18;color:#dfe6f2;font:500 18px/1.42 "Chakra Petch",system-ui,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:radial-gradient(60vmax 22vmax at 20% 0,#3d4f93,#0000),radial-gradient(70vmax 26vmax at 85% 8%,#4a5a9f,#0000),linear-gradient(#0c1230,#26357a 60%,#5a5aa8 90%);text-align:center;padding:5svh 10px 0}
.scene{--k:min(66svh,660px);position:absolute;left:50%;bottom:-6px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(25vw,14svh)/.94 "Russo One",Impact,sans-serif;letter-spacing:-.01em;filter:drop-shadow(0 .025em 0 #070a18) drop-shadow(0 .03em .05em #070a18)}h1 span{display:block;color:#dfe6f2;background:linear-gradient(#fff 14%,#8fb0e8 34%,#eaf2ff 49%,#1c2a63 51%,#7a3f7e 62%,#ff8a3e 76%,#ffe08a 88%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;-webkit-text-stroke:.018em #fff}
.say{position:relative;z-index:1;display:inline-block;background:#05070f;color:#ffb52e;--b:#ffcf6a;padding:8px 14px 9px;margin-top:2.200svh;font-size:clamp(14px,3.950vw,25px);line-height:1.25;border:3px solid #a9b8dc;border-radius:8px;box-shadow:0 0 0 2px #070a18,0 0 20px #ffb52e55}.say p+p{font-size:14.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#ffb52e;--b:#fff}.l0{background:#141a30}.l1{background:linear-gradient(90deg,#fff3,#fff0 20%,#fff4 45%,#fff0 70%,#fff3),#d3dbea;color:#0d1230;--h:#1f3a94;--b:#070a18}.l2{background:linear-gradient(#ffd992,#ffc37a);color:#1d1230;--h:#8a1f4a;--b:#1d1230}.l3{background:#070a18}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.l1 .in .st{background:#1a1440;box-shadow:0 0 0 100vw #1a1440}.l2 .in .st,.l3>.st{background:#141a40;box-shadow:0 0 0 100vw #141a40}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(23px,6.400vw,29px)/1.1 "Russo One",Impact,sans-serif;color:var(--h);margin:0 0 12px;padding-bottom:13px;text-wrap:balance;background:linear-gradient(90deg,#ff3b30 28px,#0000 28px 36px,#12b84a 36px 64px,#0000 64px 72px,#ff9f12 72px 100px,#0000 100px) 0 100%/100% 5px no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:16px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.28}.plain{text-align:center;font-size:18.500px;background:#05070f;color:#6dffa0;--b:#b6ffcf;padding:20px 18px 22px;margin:36px auto 8px;max-width:820px;border:5px solid #8e9ab4;border-radius:12px;box-shadow:0 0 0 2px #070a18,inset 0 0 26px #3dff7a22}.plain ul{text-align:left}
#beware{background:#0a0508;color:#f6dfe0;border:5px solid #8e9ab4;border-radius:14px;box-shadow:0 0 0 2px #000,inset 0 0 40px #ff3b3033;padding:22px 16px 28px;margin-top:46px}#beware h2{font-size:clamp(50px,15.500vw,150px);line-height:1;text-align:center;color:#ff4a3e;background:none;margin:0 0 14px;padding:0;text-shadow:0 0 .18em #ff3b30aa}#beware .c{text-align:center}
footer{background:#070a18;border-top:3px solid #5b6fae;color:#dfe6f2;--b:#fff;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19px}.cite{font-size:17px}h1{font-size:min(12vw,19svh);line-height:1}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:.600svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b{max-width:48em;margin:auto}header{padding-top:3svh}.scene{--k:min(70svh,760px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 35. City of bats (Daniel 2026-12-27: "please make a “batman” themed tract"): a dark city of pointed towers in the rain, the title in a searchlight's
# beam on the clouds, and real bats. Our own art, no emblem. Drawings in tract_bats.py.
import tract_bats as bt
LIB={}
perch=dstrip(bt.heights(),340)
lane=dstrip(bt.alley(),340)
asleep=dstrip(f'<path fill="{bt.NIGHT}" d="M-900 0H1800V180H-900Z"/>'+bt.L(''.join(f'M{x} {y}h40' for y in range(30,180,26) for x in range(-890+(y*3)%60,1800,120)),'#17222e',4)+f'<path fill="#33434f" stroke="{bt.INK}" stroke-width="3" d="M-910 -6H1810V22H-910Z"/>'+''.join(hp(once(bt.hung),x,22,1+(i*7%5)*.05) for i,x in enumerate(range(-880,1800,67)) if i%7!=3)+hp(once(bt.bat,.5),1080,110,.8)+hp(once(bt.bat,.5),-300,112,.8),180)
span_=dstrip(bt.bridge(),340)
moon=dstrip('<path fill="url(#ni)" d="M-900 -140H1800V200H-900Z"/>'+bt.C(560,86,62,'url(#mo)')+hp(once(bt.bat,-.4),392,128,.84)+hp(once(bt.bat,.7),292,64,.56)+hp(once(bt.bat,.1),606,140,.5)+hp(once(bt.bat,.7),492,50,.4)+''.join(hp(once(bt.bat,k),x,y,s) for x,y,s,k in ((90,130,.7,.4),(810,80,.6,-.6),(980,140,.8,.7),(-140,70,.7,-.4),(-400,130,.8,.1),(-690,80,.6,.7),(1240,70,.6,.1),(1520,130,.75,-.6)))+bt.flock(3,40,-880,1780,14,180,.3,.7),200)
out=dstrip(bt.cave(),340)
layers=bands([perch,lane,span_,out],{'christmas-is-a-lie':asleep,'he-is-holy-gods':moon})
front=('<div class="beam"></div><svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+bt.DEFS+onlib()[6:-7]+'</defs>'+'<path fill="url(#bm)" d="M414 470L-240 -740H1140L486 470Z" opacity=".34"/>'+bt.skyline(3,600,'#2c4152',150,330,-1200,2100,0,'#1f2e3a')+'<path fill="url(#mi)" d="M-1200 330H2100V642H-1200Z"/>'+bt.skyline(17,642,'#17242f',110,240,-1200,2100)
  +f'<path fill="url(#st)" stroke="{bt.INK}" stroke-width="4" d="M330 642V566H570V642Z"/><path fill="#33434f" stroke="{bt.INK}" stroke-width="4" d="M314 566V550H586V566Z"/>'+hp(bt.searchlight(),450,550,1)+''.join(hp(once(bt.bat,k),x,y,s) for x,y,s,k in ((300,300,.86,.6),(602,352,.7,-.4),(566,214,.52,.2),(330,420,.42,-.7),(130,330,.8,.1),(790,280,.9,.7),(980,400,.7,-.4),(-40,260,.7,-.7)))+bt.flock(9,30,-700,1600,170,440,.3,.7)
  +hp(bt.gargoyle(),40,644,1.2)+hp(bt.gargoyle(),860,644,1.2,-1)+bt.rain(8,420,-1100,2000,-330,630)+'</svg>')
clouds='''url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='900' height='500'%3E%3Cfilter id='n' x='0' y='0' width='1' height='1'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.006 .014' numOctaves='5' seed='11' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .42 0 0 0 0 .53 0 0 0 0 .58 2.6 0 0 0 -1.05'/%3E%3C/filter%3E%3Crect width='900' height='500' filter='url(%23n)'/%3E%3C/svg%3E")'''
page('bats','family=Germania+One&family=Grenze:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#05070b;color:#dfe6dc;font:500 20.500px/1.36 Grenze,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0a0f1600 40%,#1b2a37 80%),CLOUDS 50% 0,#0e151d;text-align:center;padding:6.500svh 8px 0}
.beam{position:absolute;left:50%;top:1.500svh;width:min(104vw,86svh);height:45svh;margin-left:calc(min(104vw,86svh)*-.5);border-radius:50%;background:CLOUDS 50% 0/700px,radial-gradient(closest-side,#fdfdf0,#f3f4dc 72%,#dfe3c6 90%,#dfe3c600);background-blend-mode:soft-light;box-shadow:0 0 90px #f3efc966}
.scene{--k:min(66svh,660px);position:absolute;left:50%;bottom:-6px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(29vw,15.500svh)/.84 "Germania One",Impact,sans-serif;letter-spacing:-.01em;color:#0b1016}h1 span{display:block}
.say{position:relative;z-index:1;color:#0b1016;--b:#0b1016;margin:1.600svh auto 0;font-size:clamp(15px,4.200vw,27px);line-height:1.12}.say p+p{font-size:16px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#f3efc9;--b:#fff;--r:#8a3324}.l0{background:#17222e}.l1{background:#d5ddd6;color:#0e151d;--h:#16242f;--b:#05070b}.l2{background:#2a3a49}.l3{background:#0a0e13}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:6px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(28px,7.800vw,35px)/1.02 "Germania One",Impact,sans-serif;color:var(--h);margin:0 0 12px;padding-bottom:16px;text-wrap:balance;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='11'%3E%3Cpath fill='%23GG' d='M0 0H22V2C16 2 11 5 11 11C11 5 6 2 0 2Z'/%3E%3C/svg%3E") 0 100%/22px 11px repeat-x}
.b>*+*{margin-top:11px}.cite{font-size:18.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:24px;line-height:1.24}.plain{text-align:center;font-size:21.500px;background:#f0f2de;color:#0b1016;--b:#0b1016;padding:24px 22px 26px;margin:36px auto 8px;max-width:820px;border-radius:50px/28px;box-shadow:0 0 34px #f3efc966}.plain ul{text-align:left}
#beware{background:#05070b;color:#dfe6dc;border:3px solid #51626f;outline:1px solid #51626f;outline-offset:5px;padding:24px 18px 28px;margin-top:50px}#beware h2{font-size:clamp(64px,21vw,190px);line-height:.95;text-align:center;color:#f3efc9;background:none;margin:0 0 12px;padding:0;text-shadow:0 0 .3em #f3efc955}#beware .c{text-align:center}
footer{background:#05070b;border-top:3px solid #33434f;color:#dfe6dc;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:19px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:22px}.cite{font-size:19.500px}header{padding-top:5svh}.beam{width:min(96vw,150svh);height:42svh;margin-left:calc(min(96vw,150svh)*-.5)}h1{font-size:min(14vw,23svh);line-height:.95}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:0}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(66svh,740px)}}
'''.replace('CLOUDS',clouds).replace('GG','6d7f8a'),f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 36. Stripes (Daniel 2026-12-27: "please make a “beetlejuice (film)” themed tract"): crooked stripes, a leaning house, sickly green and purple.
# Our own art, nothing from the film, and no ghosts (Hebrews 9:27). Drawings in tract_stripes.py.
import tract_stripes as ss
LIB={}
worms=dstrip(ss.desert(),340)
queue=dstrip(ss.waiting(),340)
stubs=dstrip(hp(ss.warp(6,2700,190,54,ss.PLUM,'#3a1a5a',14),-900,0)+ss.tickets(),190)
knoll=dstrip(ss.hill(),340)
curls=dstrip(hp(ss.warp(8,2700,160,60,sway=14),-900,0)+''.join(ss.C(x,80,60,(ss.SLIME,ss.VIOLET)[i%2],f'stroke="{ss.INK}" stroke-width="5"')+hp(once(ss.swirl,50,3,ss.PAPER,8,(-1)**i),x,80) for i,x in enumerate(range(-810,1800,180))),160)
yard=dstrip(ss.graves(),340)
layers=bands([worms,queue,knoll,yard],{'christmas-is-a-lie':stubs,'he-is-holy-gods':curls})
front=('<svg class="wall" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'+ss.warp(5,1600,900,25,sway=17)+'</svg><svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+ss.DEFS+onlib()[6:-7]+'</defs>'
  +ss.C(450,380,350,'url(#gg)')+ss.C(450,400,262,ss.PLUM,f'stroke="{ss.INK}" stroke-width="9"')+ss.C(450,400,232,ss.VIOLET)+ss.C(560,300,62,'#e9f7b0')+hp(ss.tree(300,4),286,612,1)+hp(ss.tree(280,7),636,612,1,-1)
  +f'<path fill="{ss.MOSS}" stroke="{ss.INK}" stroke-width="7" d="M-1200 660V610Q-300 572 160 590C300 590 340 552 440 552S610 590 740 592Q1300 572 2100 610V660Z"/>'+hp(ss.house(),446,556,.88)+ss.L('M446 572C470 590 420 604 446 646',ss.BONE,22)+''.join(hp(ss.tree(h,s),x,606,1.2,k) for x,h,s,k in ((-20,230,2,1),(900,240,5,-1),(-330,250,6,-1),(1230,230,3,1)))+'</svg>')
page('stripes','family=Londrina+Solid:wght@900&family=Bitter:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0b080f;color:#0b080f;font:500 17.500px/1.48 Bitter,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#f3f0e2;text-align:center;padding:4svh 10px 0}
.wall{position:absolute;inset:0;width:100%;height:100%}.scene{--k:min(60svh,600px);position:absolute;left:50%;bottom:-6px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;display:inline-block;font:900 min(31vw,16.500svh)/.84 "Londrina Solid",Impact,sans-serif;color:#9be22d;-webkit-text-stroke:.09em #0b080f;paint-order:stroke fill;padding:.1em .22em .12em;text-shadow:.03em .045em 0 #0b080f}h1::before{content:"";position:absolute;inset:0;z-index:-1;background:#5b2a86;border:7px solid #0b080f;border-radius:6px;clip-path:none;transform:rotate(-2deg) skewX(-5deg)}h1 span{display:block}h1 span:first-child{transform:rotate(-3deg)}h1 span:last-child{transform:rotate(2deg)}
.say{position:relative;z-index:1;display:table;margin:2.600svh auto 0;background:#f3f0e2;color:#0b080f;--b:#0b080f;border:5px solid #0b080f;padding:6px 13px 8px;font-size:clamp(13.500px,3.720vw,24px);line-height:1.25;transform:rotate(1.500deg)}.say p+p{font-size:14px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#0b080f;--b:#0b080f}.l0{background:#2a1240;color:#f3f0e2;--h:#9be22d;--b:#fff}.l1{background:#f3f0e2;--h:#5b2a86}.l2{background:#bfe06a}.l3{background:#0b080f;color:#f3f0e2;--h:#9be22d;--b:#fff}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}.st+.in,.lay>.st{border-bottom:0}
.lay>.st{box-shadow:0 6px 0 #0b080f}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:10px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:900 clamp(29px,8.200vw,38px)/.98 "Londrina Solid",Impact,sans-serif;letter-spacing:.01em;color:var(--h);margin:0 0 12px;padding-bottom:17px;text-wrap:balance;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='72' height='11'%3E%3Cpath fill='%23f3f0e2' stroke='%230b080f' stroke-width='2' d='M1 2H71V9H1Z'/%3E%3Cpath fill='%230b080f' d='M8 1L16 1L12 10H5ZM24 1H33L28 10H20ZM42 1H49L46 10H37ZM58 1H66L61 10H53Z'/%3E%3C/svg%3E") 0 100%/144px 11px no-repeat;background-size:72px 11px;background-repeat:repeat-x}
.b>*+*{margin-top:12px}.cite{font-size:15.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:20.500px;line-height:1.3}.plain{text-align:center;font-size:18px;background:#9be22d;color:#0b080f;--b:#0b080f;border:6px solid #0b080f;padding:18px 18px 20px;margin:38px auto 10px;max-width:820px;transform:rotate(-1deg)}.plain ul{text-align:left}
#beware{background:#5b2a86;color:#fff;--b:#d6ff7a;border:14px solid #0b080f;border-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='90' height='90'%3E%3Crect width='90' height='90' fill='%23f3f0e2'/%3E%3Cpath fill='%230b080f' d='M0 0H15V15H0ZM30 0H45V90H30ZM60 0H75V90H60ZM0 30H90V45H0ZM0 60H90V75H0Z'/%3E%3Cpath fill='%235b2a86' d='M15 15H75V75H15Z'/%3E%3C/svg%3E") 15 round;padding:18px 12px 24px;margin-top:46px}#beware h2{font-size:clamp(66px,22vw,190px);line-height:.9;text-align:center;color:#9be22d;-webkit-text-stroke:.09em #0b080f;paint-order:stroke fill;background:none;margin:0 0 12px;padding:0}#beware .c{text-align:center}
footer{background:#0b080f;color:#f3f0e2;--b:#fff;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:18.500px}.cite{font-size:16.500px}header{padding-top:3svh}h1{font-size:min(15vw,24svh);line-height:.9}h1 span{display:inline-block;padding:0 .1em}.say{margin-top:1.600svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:28px 50px 40px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(60svh,680px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 37. Bowling alley (Daniel 2026-12-27: "please make a “the big lebowski” themed tract"): starbursts, polished lanes, pins going down, a patterned rug.
# Our own art, nothing from the film; no drink and no drugs. Drawings in tract_lanes.py.
import tract_lanes as ln
LIB={}
strike=dstrip(ln.strike(),340)
balls=dstrip(ln.ret(),340)
sheets=dstrip(ln.score(),190)
carpet=dstrip(ln.rug(),340)
hired=dstrip(ln.shoes(),190)
lanes=dstrip(ln.alley(),340)
layers=bands([strike,balls,carpet,lanes],{'christmas-is-a-lie':sheets,'he-is-holy-gods':hired})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+ln.DEFS+onlib()[6:-7]+'</defs>'
  +''.join(hp(ln.star(r,16,c,h),x,y) for x,y,r,c,h in ((300,-420,74,ln.GOLD,ln.ORANGE),(640,-330,60,ln.SEA,ln.CREAM),(270,-60,54,ln.ORANGE,ln.GOLD),(610,40,70,ln.GOLD,ln.RED),(420,-250,40,ln.ORANGE,ln.CREAM),(330,120,42,ln.SEA,ln.GOLD),(60,20,84,ln.GOLD,ln.ORANGE),(900,-20,90,ln.ORANGE,ln.GOLD),(-170,-150,70,ln.SEA,ln.CREAM),(-330,60,86,ln.GOLD,ln.RED),(1130,90,64,ln.SEA,ln.CREAM),(1300,-80,92,ln.GOLD,ln.ORANGE),(-600,-40,80,ln.ORANGE,ln.GOLD),(1560,50,80,ln.GOLD,ln.RED),(1010,-300,60,ln.GOLD,ln.ORANGE),(-60,-330,66,ln.ORANGE,ln.CREAM)))
  +ln.R(-1200,196,3300,16,ln.GOLD)+ln.R(-1200,212,3300,110,'#120c0a')+ln.floor(318,650,250,620,6)+''.join(ln.rack10(1.12,450+k*250,346) for k in range(-6,7))+''.join(ln.R(450+(k-.5)*250-13,212,26,112,ln.TEAL) for k in range(-6,8))
  +'<ellipse cx="520" cy="596" rx="86" ry="14" opacity=".4"/>'+hp(ln.ball(84,ln.TEAL,3),508,520)+'</svg>')
page('lanes','family=Shrikhand&family=Jost:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#14535a;color:#1d1512;font:400 18px/1.48 Jost,Arial,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0d3a40,#1f6e70 70%);text-align:center;padding:4svh 8px 0}
.scene{--k:min(56svh,580px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;display:inline-block;font:400 min(19.800vw,13.500svh)/.92 Shrikhand,Georgia,serif;color:#fbeccb;background:#d5342a;border:6px solid #1d1512;box-shadow:0 0 0 6px #f4b63c,0 0 0 11px #1d1512,8px 18px 0 6px rgba(0,0,0,.35);border-radius:46% 46% 46% 46%/34%;padding:.24em .42em .3em;transform:rotate(-4deg);text-shadow:.045em .055em 0 #1d1512}h1 span{display:block}
.say{position:relative;z-index:1;display:table;margin:4.600svh auto 0;background:#fbeccb;--b:#6e1f24;border:4px solid #1d1512;border-radius:12px;padding:7px 14px 8px;font-size:clamp(14px,4vw,25px);line-height:1.25}.say p+p{font-size:15px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#b5421f;--b:#1d1512}.l0{background:#fbeccb}.l1{background:#14535a;color:#fbeccb;--h:#f4b63c;--b:#fff}.l2{background:#f7d9a0;--h:#6e1f24}.l3{background:#6e1f24;color:#fbeccb;--h:#f4b63c;--b:#fff}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.lay>.st{box-shadow:0 7px 0 #f4b63c}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:10px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(23px,6.400vw,30px)/1.12 Shrikhand,Georgia,serif;color:var(--h);margin:0 0 12px;text-wrap:balance}h2::after{content:"";display:block;height:12px;margin-top:9px;background:radial-gradient(circle at 7px 6px,#d5342a 5px,transparent 5.500px),linear-gradient(currentColor,currentColor) 20px 5px/86px 3px no-repeat;background-repeat:no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:16px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.3}.plain{text-align:center;font-size:18.500px;background:#fffaea;color:#1d1512;--b:#1d1512;border:4px solid #1d1512;outline:5px solid #ee7d2b;border-radius:14px;padding:20px 18px;margin:42px auto 12px;max-width:820px}.plain ul{text-align:left}
#beware{background:#1d1512;color:#fbeccb;--b:#f4b63c;border:7px dotted #f4b63c;border-radius:26px;outline:9px solid #d5342a;padding:20px 16px 26px;margin:56px 6px 10px}#beware h2{font-size:clamp(48px,15.600vw,140px);line-height:1;text-align:center;color:#ee7d2b;text-shadow:.04em .05em 0 #6e1f24;margin:0 0 14px}#beware h2::after{content:none}#beware .c{text-align:center}
footer{background:#1d1512;color:#fbeccb;--b:#fff;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19px}.cite{font-size:17px}h1{font-size:min(9.400vw,18svh);padding:.2em .6em .26em}h1 span{display:inline-block;padding:0 .12em}.say{margin-top:3.400svh}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:28px 50px 40px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(58svh,660px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 38. Ducts (Daniel 2026-12-27: "please make a “brazil (film)” themed tract"): a gray office state of ducts, tubes and stamped forms, one patch of sky.
# Our own art, nothing from the film. Drawings in tract_ducts.py.
import tract_ducts as du
LIB={}
rows=dstrip(du.office(),340)
pipes=dstrip(du.ducts(),340)
triplicate=dstrip(du.forms(),190)
papers=dstrip(du.files(),340)
post=dstrip(du.tubes(),190)
open_sky=dstrip(du.sky(),340)
layers=bands([rows,pipes,papers,open_sky],{'christmas-is-a-lie':triplicate,'he-is-holy-gods':post})
front=('<svg class="wall" viewBox="-350 0 1600 900" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs>'+du.DEFS+onlib()[6:-7]+'</defs>'+du.well(900)+'</svg><svg class="scene" viewBox="0 0 900 440" aria-hidden="true">'
  +''.join(du.duct(d,w,c) for d,w,c in (('M-1300 60H120C230 60 250 160 250 240V460',78,du.STONE),('M2200 90H790C690 90 660 180 660 260V460',78,du.PALE),('M-1300 210H40C110 210 120 300 120 460',60,du.MOSS),('M2200 240H880C800 240 790 320 790 460',60,du.STONE)))
  +''.join(du.collar(*q) for q in ((60,60,90,86),(250,270,0,86),(860,90,90,86),(660,290,0,86),(-300,60,90,86),(1240,90,90,86)))+hp(du.gauge(40,40),668,196)+hp(du.gauge(32,-60),236,190)
  +du.R(-1300,372,3500,80,'#6e7a74')+du.L('M-1300 372H2200',du.INK,6)+du.R(-1300,362,3500,18,du.PALE)+du.L('M-1300 360H2200M-1300 381H2200',du.INK,5)+''.join(hp(du.form(du.PAPER,k,i),x,250+i*3%7,.68) for i,(x,k) in enumerate(((-60,1),(-230,0),(960,1),(1150,0),(-520,1),(1420,1))))+hp(du.machine(1),450,362,2.05)+'</svg>')
page('ducts','family=Saira+Stencil+One&family=Zilla+Slab:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#2c3538;color:#14181a;font:400 18.500px/1.47 "Zilla Slab",Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:700;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:#39464a;text-align:center;padding:4svh 8px 0}
.wall{position:absolute;inset:0;width:100%;height:100%}.scene{--k:min(40svh,400px);position:absolute;left:50%;bottom:-3px;height:var(--k);width:calc(var(--k)*2.0455);margin-left:calc(var(--k)*-1.0227);overflow:visible}
h1{position:relative;z-index:1;display:inline-block;font:400 min(25.500vw,14.500svh)/.96 "Saira Stencil One",Impact,sans-serif;color:#a8322a;background:radial-gradient(circle at 14px 14px,#14181a 5px,transparent 6px),radial-gradient(circle at calc(100% - 14px) 14px,#14181a 5px,transparent 6px),radial-gradient(circle at 14px calc(100% - 14px),#14181a 5px,transparent 6px),radial-gradient(circle at calc(100% - 14px) calc(100% - 14px),#14181a 5px,transparent 6px),#ece6d2;border:5px solid #14181a;outline:7px solid #7d8b89;padding:.12em .2em .14em}h1 span{display:block}
.say{position:relative;z-index:1;display:table;margin:3.400svh auto 0;background:#ece6d2;--b:#14181a;border:3px solid #14181a;padding:7px 13px 8px;font-size:clamp(14px,4.100vw,25px);line-height:1.25}.say p+p{font-size:15.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#a8322a;--b:#14181a}.l0{background:#ece6d2}.l1{background:#2c3538;color:#e2e6dc;--h:#e2c27c;--b:#fff}.l2{background:#c9d2c4;--h:#8c261f}.l3{background:#d8f0fa;--h:#1d5f92}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.lay>.st{box-shadow:0 5px 0 #14181a}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:12px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(24px,6.600vw,31px)/1.06 "Saira Stencil One",Impact,sans-serif;color:var(--h);margin:0 0 12px;padding:9px 0 8px;border-top:3px solid currentColor;border-bottom:1.500px solid currentColor;text-wrap:balance}
.b>*+*{margin-top:12px}.cite{font-size:16.500px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.3}.plain{text-align:center;font-size:19px;background:#ece6d2;color:#14181a;--b:#a8322a;border:3px solid #14181a;box-shadow:7px 7px 0 -1px #c3d6de,7px 7px 0 2px #14181a,14px 14px 0 -1px #e4b9b4,14px 14px 0 2px #14181a;padding:20px 18px;margin:40px 14px 26px 0;max-width:820px}.plain ul{text-align:left}
#beware{background:#ece6d2;color:#14181a;--b:#a8322a;border:4px solid #14181a;outline:9px solid #b08a45;padding:14px 16px 26px;margin:60px 9px 14px;box-shadow:0 0 0 12px #14181a}#beware h2{font-size:clamp(46px,14.800vw,150px);line-height:1;text-align:center;border:8px double #a8322a;color:#a8322a;margin:8px 0 18px;padding:6px 0;transform:rotate(-2deg)}#beware .c{text-align:center}
footer{background:#14181a;color:#e2e6dc;--b:#fff;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17.500px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19.500px}.cite{font-size:17.500px}h1{font-size:min(12vw,21svh)}h1 span{display:inline-block;padding:0 .12em}.say{margin-top:3svh}.plain{margin:44px auto 34px}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:28px 50px 40px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(48svh,520px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 39. Desert road (Daniel 2026-12-27: "please make a “fear and loathing in las vegas” themed tract"): a red convertible, bats in a blazing sky, melting neon,
# a casino carpet, thrown ink. Our own art, nothing from the film, book or its drawings; no drink and no drugs. Drawings in tract_desert.py.
import tract_desert as ds
LIB={}
hiway=dstrip(ds.road(),340)
melt=dstrip(ds.neon(),340)
table=dstrip(ds.dice(),190)
whirl=dstrip(ds.carpet(),340)
crawl=dstrip(ds.lizards(),190)
sundown=dstrip(ds.end(),340)
layers=bands([melt,whirl,hiway,sundown],{'christmas-is-a-lie':table,'he-is-holy-gods':crawl})
bats_=''.join(hp(ds.bat(s),x,y) for x,y,s in ((300,96,.62),(620,60,.74),(560,150,.5),(286,210,.46),(640,232,.56),(80,60,.9),(860,120,.8),(-160,140,1),(1080,60,1),(-420,60,.8),(1330,150,.8),(1560,70,1),(-680,150,1)))
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+ds.DEFS+onlib()[6:-7]+'</defs>'+''.join(ds.P(ds.SUN,f'M450 300L{ds.f(450+2600*math.cos(a))} {ds.f(300+2600*math.sin(a))}L{ds.f(450+2600*math.cos(a+.11))} {ds.f(300+2600*math.sin(a+.11))}Z').replace('/>',' opacity=".5"/>') for a in [-math.pi+i*.224 for i in range(15)])
  +ds.C(450,300,150,ds.WHITE)+ds.P(ds.PLUM,'M-1200 316L-900 250L-700 312L-380 262L-60 316H190L250 268L340 274L380 316H560L640 256L720 262L790 316L1100 250L1400 316L1700 256L2100 316V350H-1200Z')+ds.R(-1200,312,3300,340,ds.SAND)+bats_
  +''.join(hp(ds.cactus(h),x,y) for x,y,h in ((262,392,130),(668,372,110),(20,440,190),(930,430,180),(-300,390,150),(-560,440,190),(1230,390,150),(1500,440,200)))
  +ds.P(ds.INK,'M-1200 440Q-800 380 -400 436T300 428T900 424T1500 440T2100 420V652H-1200Z')+ds.P(ds.SUN,''.join(f'M{x} {588+(12 if i%2 else -6)}l84 {-10 if i%2 else 10}v15l-84 {10 if i%2 else -10}Z' for i,x in enumerate(range(-1200,2100,168))))
  +hp(ds.L('M190 -20h90M186 -44h150M194 -66h80',ds.WHITE,6),452,560)+hp(ds.car(),446,556,1.2)+hp(ds.splat(18,3),256,300)+hp(ds.splat(26,8),640,300)+'</svg>')
page('desert','family=Knewave&family=Sansita:ital,wght@0,400;0,800;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#ff7a1a;color:#120d14;font:400 18px/1.46 Sansita,Georgia,serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#e8281e,#ff7a1a 40%,#ffd84a 72%);text-align:center;padding:3.500svh 6px 0}
.scene{--k:min(66svh,640px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;display:inline-block;font:400 min(27vw,16svh)/.92 Knewave,Impact,sans-serif;color:#fff8e4;-webkit-text-stroke:.13em #120d14;paint-order:stroke fill;transform:rotate(-5deg);padding:.05em .1em}h1 span{display:block}h1 span:last-child{transform:translateX(.08em) rotate(2deg)}
.say{position:relative;z-index:1;display:table;margin:2svh auto 0;background:#120d14;color:#fff8e4;--b:#ffc928;padding:8px 16px 9px;font-size:clamp(14px,4.100vw,26px);line-height:1.25;clip-path:polygon(0 8%,4% 0,30% 5%,61% 0,97% 4%,100% 12%,98.500% 55%,100% 94%,70% 97%,38% 100%,3% 96%,1.500% 52%)}.say p+p{font-size:15px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#e8281e;--b:#120d14}.l0{background:#1c0a2a;color:#fff8e4;--h:#ff6aa6;--b:#ffc928}.l1{background:#ffc928;--h:#b3150d}.l2{background:#fff8e4;--h:#0b7f7b}.l3{background:#120d14;color:#fff8e4;--h:#ffc928;--b:#ff9a4a}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.lay>.st{box-shadow:0 7px 0 #120d14}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:12px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(27px,7.600vw,36px)/1.02 Knewave,Impact,sans-serif;color:var(--h);margin:0 0 12px;text-wrap:balance;transform:rotate(-1.500deg);transform-origin:0 100%}h2::after{content:"";display:block;width:150px;height:9px;margin-top:8px;background:currentColor;clip-path:polygon(0 60%,14% 10%,46% 34%,72% 0,100% 40%,78% 62%,52% 52%,30% 100%,8% 72%)}
.b>*+*{margin-top:12px}.cite{font-size:16px;margin-top:3px}ul{padding-left:20px}.big{font-size:21px;line-height:1.3}.plain{text-align:center;font-size:19px;background:#fff8e4;color:#120d14;--b:#b3150d;padding:28px 24px;margin:36px auto 10px;max-width:820px;clip-path:polygon(0 3%,9% 0,27% 3%,50% 0,78% 4%,100% 0,98% 30%,100% 62%,97.500% 100%,70% 97%,44% 100%,18% 97%,1% 100%,2.500% 60%)}.plain ul{text-align:left}
#beware{background:#e8281e;color:#fff;--b:#ffe07a;padding:32px 24px 38px;margin:48px -4px 6px;clip-path:polygon(0 2%,8% 0,22% 2%,43% 0,66% 2.500%,84% 0,100% 2%,98% 22%,100% 47%,97.500% 71%,100% 98%,81% 100%,60% 97.500%,37% 100%,14% 98%,0 100%,2.500% 66%,0 38%)}#beware h2{font-size:clamp(64px,21vw,190px);line-height:.95;text-align:center;color:#ffc928;-webkit-text-stroke:.12em #120d14;paint-order:stroke fill;transform:rotate(-4deg);transform-origin:50% 50%;margin:0 0 16px}#beware h2::after{content:none}#beware .c{text-align:center}
footer{background:#120d14;color:#fff8e4;--b:#ffc928;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:17px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:19px}.cite{font-size:17px}h1{font-size:min(15vw,25svh)}h1 span{display:inline-block!important;padding:0 .1em}.say{margin-top:1svh}.st{width:1100px;margin-left:calc(50% - 550px)}h1{transform:rotate(-3deg)}#beware{padding:44px 70px 54px}#beware h2{font-size:150px;margin-bottom:34px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(66svh,700px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# ---- 40. Slime (Daniel 2026-12-27: "please make a “ghostbusters” themed tract"): an old fire station at night, green slime, two beams, a storm over a tower.
# Our own art, nothing from the film, no ghosts and no men with gadgets: it is Christ who casts out demons. Drawings in tract_slime.py.
import tract_slime as sm
LIB={}
row=dstrip(sm.street(),340)
river=dstrip(sm.under(),340)
rays=dstrip(sm.beams(),190)
cards_=dstrip(sm.drawers(),340)
taxis=dstrip(sm.cabs(),190)
squall=dstrip(sm.storm(),340)
layers=bands([river,cards_,row,squall],{'christmas-is-a-lie':rays,'he-is-holy-gods':taxis})
front=('<svg class="drip" viewBox="0 0 900 200" aria-hidden="true">'+sm.slime(-1300,2200,30,17,14,86,40,-300)+'</svg><svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+sm.DEFS+onlib()[6:-7]+'</defs>'+sm.C(640,70,58,sm.PAPER)+sm.city(560,x0=-1300,x1=2200,lo=180,hi=380,seed=5)
  +''.join(hp(sm.house(w,h,c,i),x,600,1.3) for i,(x,w,h,c) in enumerate(((96,134,262,'#6a4436'),(630,128,282,'#7a4a3a'),(800,130,240,'#5a3a40'),(974,130,290,'#6a4436'),(1148,140,250,'#7a4a3a'),(1334,130,280,'#5a3a40'),(1508,150,250,'#6a4436'),(1708,140,290,'#7a4a3a'),(-82,132,290,'#7a4a3a'),(-262,134,246,'#5a3a40'),(-444,136,286,'#6a4436'),(-628,136,250,'#7a4a3a'),(-812,136,288,'#5a3a40'),(-1000,140,250,'#6a4436'))))
  +hp(sm.station(),450,600,1.3)+sm.R(-1300,598,3500,50,'#23253a')+sm.L('M-1300 598H2200',sm.INK,5)+''.join(hp(sm.lamp(170),x,622,1.35) for x in (-40,-420,-800,930,1310,1690))+f'<g transform="translate(450 {600-1.3*334:.0f}) scale(1.3)">{sm.slime(-150,150,4,8,18,92,25,-8)}</g></svg>')
page('slime','family=Bungee&family=Titan+One&family=Chivo:ital,wght@0,400;0,800;1,400&family=Frank+Ruhl+Libre:wght@700','''
body{background:#0c0d16;color:#0c0d16;font:400 17px/1.5 Chivo,Arial,sans-serif}[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:800;color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;background:linear-gradient(#0c0d16,#3a3f86 80%);text-align:center;padding:15svh 6px 0}
.drip{--k:min(16svh,150px);position:absolute;left:50%;top:0;height:var(--k);width:calc(var(--k)*4.5);margin-left:calc(var(--k)*-2.25);overflow:visible}
.scene{--k:min(54svh,540px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1;font:400 min(25.500vw,13.500svh)/.9 Bungee,Impact,sans-serif;letter-spacing:-.02em;color:#fff;-webkit-text-stroke:.12em #0c0d16;paint-order:stroke fill;text-shadow:.05em .075em 0 #c8281e}h1 span{display:block}
.say{position:relative;z-index:1;display:table;margin:2svh auto 0;background:#ffdf7a;--b:#0c0d16;border:4px solid #0c0d16;padding:6px 12px 7px;font-size:clamp(13.500px,3.850vw,24px);line-height:1.28}.say p+p{font-size:14.500px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip;--h:#8c1a12;--b:#0c0d16}.l0{background:#0c0d16;color:#e9ecf4;--h:#6fe02a;--b:#fff}.l1{background:#f3ead2}.l2{background:#a8ef6e;--h:#0c0d16}.l3{background:#241038;color:#f4e6f4;--h:#ff9ad4;--b:#fff}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.lay>.st{box-shadow:0 6px 0 #0c0d16}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:12px}
.v{padding:30px 0 0;break-inside:avoid}
h2{font:400 clamp(23px,6.300vw,30px)/1.1 "Titan One",Impact,sans-serif;color:var(--h);margin:0 0 12px;text-wrap:balance}h2::after{content:"";display:block;width:112px;height:15px;margin-top:8px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='112' height='15'%3E%3Cpath fill='%2350c414' d='M0 0H112V4A5 5 0 0 1 102 4A5 5 0 0 0 92 4V9A5 5 0 0 1 82 9V5A5 5 0 0 0 72 5A5 5 0 0 1 62 5A5 5 0 0 0 52 5V10A5 5 0 0 1 42 10V4A5 5 0 0 0 32 4V7A5 5 0 0 1 22 7V4A5 5 0 0 0 12 4A6 6 0 0 1 0 4Z'/%3E%3C/svg%3E") no-repeat}
.b>*+*{margin-top:12px}.cite{font-size:15px;margin-top:3px}ul{padding-left:20px}.big{font-size:20px;line-height:1.32}.plain{text-align:center;font-size:17.500px;background:#fff;color:#0c0d16;--b:#8c1a12;border:4px solid #0c0d16;border-top:22px solid #c8281e;box-shadow:0 0 0 4px #0c0d16;padding:18px 18px 20px;margin:42px 4px 12px;max-width:820px}.plain ul{text-align:left}
#beware{background:linear-gradient(#6fe02a,#3fa516);color:#0c0d16;--b:#0c0d16;border:6px solid #0c0d16;border-radius:30px 34px 60px 48px/34px 30px 46px 62px;box-shadow:inset 10px 12px 0 -4px #c8ff6a;padding:24px 20px 30px;margin:46px 0 10px}#beware h2{font-family:Bungee,Impact,sans-serif;font-size:clamp(46px,14.200vw,150px);line-height:1;text-align:center;color:#fff;-webkit-text-stroke:.12em #0c0d16;paint-order:stroke fill;margin:0 0 14px}#beware h2::after{content:none}#beware .c{text-align:center}
footer{background:#0c0d16;color:#e9ecf4;--b:#fff;padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}body{font-size:18px}.cite{font-size:16px}header{padding-top:12svh}h1{font-size:min(11.500vw,20svh)}h1 span{display:inline-block;padding:0 .12em}.say{margin-top:1.400svh}.plain{margin:44px auto 16px}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:32px 60px 44px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(56svh,620px)}}
''',f'<header>{front}{H1}<div class="say">{"".join(cover)}</div></header><main>{layers}</main>{foot}')


# The page layout the film designs from no. 41 on share; each design's own rules come after it and win.
FILM='''[lang=he]{font-family:"Frank Ruhl Libre",serif}em,i{font-style:italic}b{font-weight:var(--bw,700);color:var(--b)}
header{position:relative;height:100svh;min-height:640px;overflow:hidden;text-align:center;padding:4svh 8px 0}
.scene{--k:min(56svh,560px);position:absolute;left:50%;bottom:-4px;height:var(--k);width:calc(var(--k)*1.406);margin-left:calc(var(--k)*-.703);overflow:visible}
h1{position:relative;z-index:1}h1 span{display:block}
.say{position:relative;z-index:1;display:table;margin:1.800svh auto 0;padding:6px 12px 7px;font-size:clamp(14px,3.950vw,25px);line-height:1.28}.say p+p{font-size:15px}
.lay{position:relative;padding:0 18px 60px;overflow-x:clip}
.st{display:block;width:900px;height:auto;margin:0 0 0 calc(50% - 450px);overflow:visible;clip-path:inset(0 -200vw)}.in .st{margin-top:44px}
.in{max-width:1080px;margin:0 auto}.cols{padding-top:12px}
.v{padding:30px 0 0;break-inside:avoid}
h2{color:var(--h);margin:0 0 12px;text-wrap:balance}
.b>*+*{margin-top:12px}.cite{font-size:.9em;margin-top:3px}ul{padding-left:20px}.big{font-size:1.16em;line-height:1.3}.plain{text-align:center;padding:20px 18px 22px;margin:42px 4px 12px;max-width:820px}.plain ul{text-align:left}
#beware{padding:24px 20px 30px;margin:46px 0 10px}#beware h2{line-height:1;text-align:center;margin:0 0 14px}#beware .c{text-align:center}
footer{padding:28px 20px 46px;display:grid;gap:10px;text-align:center;font-size:16px}
@media(min-width:860px){.cols{columns:2;column-gap:70px;margin-top:20px}.cols .v{padding:14px 0 18px}h1 span{display:inline-block;padding:0 .12em}.plain{margin:44px auto 16px}.st{width:1100px;margin-left:calc(50% - 550px)}#beware{padding:34px 60px 46px}#beware .b{max-width:46em;margin:auto}.scene{--k:min(60svh,640px)}}
'''


# ---- 41. Circus bill (Daniel 2026-12-27: "please make a “the greatest showman” themed tract"): an old printed bill in red, cream and gold, a big top,
# rings of fire, elephants, wagons, one light on an empty ring. Our own art, nothing from the film. Drawings in tract_circus.py.
import tract_circus as cu
LIB={}
layers=bands([dstrip(cu.fire(),340),dstrip(cu.bigtop(),340),dstrip(cu.seats(),340),dstrip(cu.ring(),340)],{'christmas-is-a-lie':dstrip(cu.parade(),190),'he-is-holy-gods':dstrip(cu.wagons(),190)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+cu.DEFS+'</defs>'+''.join(cu.P('#f3d48a',f'M450 330L{cu.f(450+2600*math.cos(a))} {cu.f(330+2600*math.sin(a))}L{cu.f(450+2600*math.cos(a+.13))} {cu.f(330+2600*math.sin(a+.13))}Z') for a in [-math.pi+i*.2618 for i in range(13)])
  +cu.P(cu.OCHRE,'M-1300 640V560Q450 520 2200 560V640Z')+''.join(hp(cu.tent(5,240,h),x,574) for x,h in ((60,220),(840,220),(1150,240),(-250,240),(-560,220),(1460,220)))+hp(cu.tent(11,620,500),450,600)
  +hp(cu.hoop(96,26,3),450,492)+''.join(hp(cu.wagon(c,k),x,628,.95) for x,c,k in ((150,cu.BLUE,1),(752,cu.RED,0),(1010,cu.OCHRE,1),(-110,cu.OCHRE,0),(1270,cu.BLUE,1),(-370,cu.RED,1),(1530,cu.RED,0),(-630,cu.BLUE,0)))+'</svg>')
page('circus','family=Rye&family=Old+Standard+TT:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#741410;color:#2a120c;font:400 18.500px/1.42 "Old Standard TT",Georgia,serif}
header{background:#f6e6c0;padding-top:3.200svh}header::after{content:"";position:absolute;inset:8px;border:5px double #b8241c;pointer-events:none;z-index:2}
h1{font:400 min(22.500vw,13.500svh)/.92 Rye,Georgia,serif;color:#b8241c;text-shadow:.028em .028em 0 #f6e6c0,.055em .055em 0 #2a120c}
.say{background:#2a120c;color:#f6e6c0;--b:#ffcf5a;border:3px solid #e2a72e;outline:3px solid #2a120c}
.lay{--h:#b8241c;--b:#2a120c}.l0{background:#2a120c;color:#f6e6c0;--h:#f2bd4a;--b:#fff}.l1{background:#f6e6c0}.l2{background:#e9bd58;--h:#741410}.l3{background:#741410;color:#f9ecd0;--h:#ffcf5a;--b:#fff}
.lay>.st{box-shadow:0 7px 0 #e2a72e}
h2{font:400 clamp(24px,6.500vw,31px)/1.12 Rye,Georgia,serif}h2::before{content:"";display:block;width:132px;height:14px;margin-bottom:9px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='132' height='14'%3E%3Cpath fill='%23e2a72e' stroke='%232a120c' d='M0 5H50L58 1L66 7L74 1L82 5H132V9H82L74 13L66 7L58 13L50 9H0Z'/%3E%3C/svg%3E") no-repeat}
.plain{background:#fff6dc;color:#2a120c;--b:#b8241c;border:4px solid #b8241c;outline:2px solid #b8241c;outline-offset:4px}
#beware{background:#b8241c;color:#fff3d6;--b:#ffd76a;border:5px solid #e2a72e;outline:4px solid #2a120c}#beware h2{font-size:clamp(50px,15.500vw,160px);color:#ffcf5a;text-shadow:.03em .03em 0 #2a120c}#beware h2::before{content:none}
footer{background:#2a120c;color:#f6e6c0;--b:#fff}
@media(min-width:860px){body{font-size:20px}h1{font-size:min(10.600vw,19svh)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 42. Under the water, at /tract/shark/ (Daniel 2026-12-27: "please make a “jaws (film)” themed tract"): a sunny beach with a fin off it; then the page
# sinks through the water to the dark. Our own art, nothing from the film; no swimmer, no blood. Drawings in tract_shark.py.
import tract_shark as sk
LIB={}
layers=bands([dstrip(sk.below(),340),dstrip(sk.chase(),340),dstrip(sk.wreck(),340),dstrip(sk.deep(),340)],{'christmas-is-a-lie':dstrip(sk.minnows(),180),'he-is-holy-gods':dstrip(sk.gloom(),180)})
umb=lambda x,y,s,a,b,t:hp(sk.brolly(a,b,t),x,y,s)
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+sk.DEFS+'</defs>'+sk.sun(640,196,58)+sk.wave(300,sk.NAVY,3,660,x0=-1300,x1=2200)+hp(sk.boat(),610,322,.62)+hp(sk.boat(),-420,322,.6)+hp(sk.boat(),1500,322,.6,-1)+sk.wave(320,sk.SEA,1,660,x0=-1300,x1=2200)+hp(sk.fin(),330,392,1.0)+hp(sk.fin(),1130,386,.7)+sk.wave(372,'#2f97a3',2,660,e=sk.AQUA,x0=-1300,x1=2200)+sk.wave(410,sk.AQUA,5,660,e=sk.FOAM,x0=-1300,x1=2200)
  +sk.P(sk.SAND,'M-1300 470Q-300 430 450 462T2200 450V660H-1300Z')+sk.L('M-1300 470Q-300 430 450 462T2200 450',sk.FOAM,11)+umb(270,630,1.25,sk.RED,sk.FOAM,-9)+hp(sk.chair(),386,634,1.1)+hp(sk.tower(),620,612,1.0)+umb(820,630,1.2,sk.NAVY,sk.YELLOW,8)+umb(40,624,1.2,sk.ORANGE,sk.FOAM,-6)+umb(1080,628,1.2,sk.YELLOW,sk.RED,-7)+hp(sk.chair(sk.NAVY),1200,634,1.1)+umb(-220,628,1.2,sk.NAVY,sk.FOAM,7)+hp(sk.chair(sk.RED),-100,634,1.1)+umb(1360,628,1.2,sk.RED,sk.FOAM,9)+umb(-520,628,1.2,sk.RED,sk.YELLOW,-7)+umb(1640,628,1.2,sk.ORANGE,sk.FOAM,-7)+umb(-820,628,1.2,sk.ORANGE,sk.FOAM,7)
  +''.join(hp(sk.gull(),x,y,s) for x,y,s in ((310,190,.9),(390,232,.7),(90,210,.8),(1010,190,.9),(-240,200,.9),(1320,230,.8)))+'</svg>')
page('shark','family=Bowlby+One&family=Karla:ital,wght@0,400;0,800;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{--bw:800;background:#06121d;color:#0b1c2c;font:400 17.500px/1.48 Karla,Arial,sans-serif}
header{background:linear-gradient(#e8742f,#f08a3c 25%,#f7c15e 62%);padding-top:4svh}
h1{font:400 min(23.500vw,13.500svh)/.92 "Bowlby One",Impact,sans-serif;letter-spacing:-.02em;color:#fbf5de;-webkit-text-stroke:.1em #0b1c2c;paint-order:stroke fill;text-shadow:.045em .06em 0 #0b1c2c}
.say{background:#0b1c2c;color:#fbf5de;--b:#ffd766;border-radius:8px}
.lay{--b:#0b1c2c}.l0{background:#c9ebe4;--h:#b3261a}.l1{background:#7fc8c5;--h:#0b1c2c}.l2{background:#134a63;color:#e8f6f2;--h:#ffd766;--b:#fff}.l3{background:#06121d;color:#dcebec;--h:#ff7a5c;--b:#fff}
h2{font:400 clamp(22px,6.100vw,29px)/1.12 "Bowlby One",Impact,sans-serif}h2::after{content:"";display:block;width:120px;height:12px;margin-top:9px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='12'%3E%3Cpath fill='none' stroke='%23000' stroke-width='4' d='M-2 2Q6 14 12 4Q18 14 26 2'/%3E%3C/svg%3E") repeat-x;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='12'%3E%3Cpath fill='none' stroke='%23000' stroke-width='4' d='M-2 2Q6 14 12 4Q18 14 26 2'/%3E%3C/svg%3E") repeat-x}
.plain{background:#fbf5de;color:#0b1c2c;--b:#b3261a;border:4px solid #0b1c2c;border-radius:10px;box-shadow:0 8px 0 #0b1c2c}
#beware{background:#f4c13d;color:#0b1c2c;--b:#0b1c2c;border:6px solid #0b1c2c;border-radius:12px;box-shadow:0 0 0 4px #f4c13d}#beware h2{font-size:clamp(46px,14.500vw,150px);color:#d8392b;-webkit-text-stroke:.09em #0b1c2c;paint-order:stroke fill}#beware h2::after{content:none}
footer{background:#030a12;color:#dcebec;--b:#fff}
@media(min-width:860px){body{font-size:18.500px}h1{font-size:min(10.600vw,19svh);line-height:1}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 43. The sword (Daniel 2026-12-27: "please make a “kill bill” themed tract"): yellow with black stripes, a drawn sword, screens lit blue, a garden in the
# snow. Our own art, nothing from the film; nobody in it and no blood: the sword is the Lord's (Revelation 19:15). Drawings in tract_sword.py.
import tract_sword as sw
LIB={}
layers=bands([dstrip(sw.screens(),340),dstrip(sw.grove(),340),dstrip(sw.garden(),340),dstrip(sw.rack(),340)],{'christmas-is-a-lie':dstrip(sw.stripes(),180),'he-is-holy-gods':dstrip(sw.tiles(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+sw.DEFS+'</defs>'+sw.C(450,330,212,sw.RED)+''.join(hp(sw.bamboo(760,'#d9a400',k=i),x,650,1.15) for i,x in enumerate((-60,-250,-330,-560,-760,960,1040,1240,1420,1700)))
  +f'<g transform="translate(318 470) rotate(-40) scale(1.02)">{sw.sword(sw.INK,6)}</g></svg>')
page('sword','family=Big+Shoulders+Display:wght@800;900&family=Barlow:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#0b0b0d;color:#0b0b0d;font:400 17.500px/1.48 Barlow,Arial,sans-serif}
header{background:linear-gradient(90deg,#0b0b0d 26px,#ffd400 26px 36px,#0b0b0d 36px 44px,#ffd400 44px calc(100% - 44px),#0b0b0d calc(100% - 44px) calc(100% - 36px),#ffd400 calc(100% - 36px) calc(100% - 26px),#0b0b0d calc(100% - 26px));padding-top:2.500svh}
h1{font:900 min(34vw,18.500svh)/.8 "Big Shoulders Display",Impact,sans-serif;letter-spacing:-.005em;color:#0b0b0d}
.say{background:#0b0b0d;color:#fff;--b:#ffd400;margin-top:2.400svh}
.lay{--b:#0b0b0d}.l0{background:#0c1738;color:#e8effc;--h:#ffd400;--b:#fff}.l1{background:#ffd400;--h:#0b0b0d}.l2{background:#f4f8ff;--h:#d0161c}.l3{background:#0b0b0d;color:#f2f2ee;--h:#ffd400;--b:#fff}
h2{font:900 clamp(33px,9.200vw,43px)/.96 "Big Shoulders Display",Impact,sans-serif;padding-left:20px;border-left:7px solid var(--h);position:relative}h2::before{content:"";position:absolute;left:4px;top:0;bottom:0;width:4px;background:var(--h)}
.plain{background:#0b0b0d;color:#fff;--b:#ffd400;border-top:9px solid #d0161c;border-bottom:9px solid #d0161c}
#beware{background:linear-gradient(#0b0b0d 14px,#ffd400 14px 22px,#0b0b0d 22px 28px,#ffd400 28px calc(100% - 28px),#0b0b0d calc(100% - 28px) calc(100% - 22px),#ffd400 calc(100% - 22px) calc(100% - 14px),#0b0b0d calc(100% - 14px));color:#0b0b0d;--b:#0b0b0d;padding:44px 20px 50px}#beware h2{font-size:clamp(70px,25.5vw,240px);line-height:.86;color:#d0161c;border:0;padding:0}#beware h2::before{content:none}
footer{background:#0b0b0d;color:#f2f2ee;--b:#fff;border-top:6px solid #ffd400}
@media(min-width:860px){body{font-size:18.500px}h1{font-size:min(15vw,25svh)}.say{margin-top:1.600svh}#beware{padding:52px 60px 60px}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 44. Little submarine (Daniel 2026-12-27: "please make a “the life aquatic” themed tract"): a yellow submarine, a ship cut open, red caps, striped creatures
# of the sea, and the great fish of Jonah 1:17. Our own art, nothing from the film. Drawings in tract_diver.py.
import tract_diver as dv
LIB={}
layers=bands([dstrip(dv.cutaway(),340),dstrip(dv.reef(),340),dstrip(dv.jonah(),340),dstrip(dv.lights(),340)],{'christmas-is-a-lie':dstrip(dv.caps(),180),'he-is-holy-gods':dstrip(dv.ports(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+dv.DEFS+'</defs><path fill="#5fb3c8" d="M-1400 60'+'q25 -20 50 0t50 0'*38+'V640H-1400Z"/><rect x="-1400" y="84" width="3800" height="560" fill="url(#dg)"/>'
  +''.join(f'<path fill="#fff" opacity=".1" d="M{x} 84H{x+90}L{x-20} 640H{x-200}Z"/>' for x in range(-1200,2300,300))+dv.bubbles(3,60,-1300,2200,120,560)+dv.floor(588)
  +''.join(hp(o,450+d*x,y,s,d) for d in (1,-1) for o,x,y,s in ((dv.coral(dv.PINK,170),150,600,1),(dv.coral(dv.ORG,250),330,602,1),(dv.weed('#2f9b7e',300),480,604,1),(dv.tube(),620,606,1.5),(dv.coral(dv.PINK,300),800,606,1),(dv.weed('#2f9b7e',380),980,606,1),(dv.coral(dv.ORG,240),1180,606,1),(dv.tube(),1360,606,1.7)))
  +''.join(hp(o,450+d*x,y,s,-d) for d in (1,-1) for o,x,y,s in ((dv.horse(),150,446,1),(dv.little(),180,180,1),(dv.little(dv.MINT,dv.RED),320,250,1.2),(dv.jelly('#f7b9d2',dv.RED),470,230,1.2),(dv.horse(dv.YEL),660,380,1.4),(dv.little(),820,220,1.5),(dv.jelly(dv.YEL,dv.RED),1020,240,1.4)))
  +hp(dv.crab(),450,580,1.1)+hp(dv.sub(),440,322,.9)+'</svg>')
page('submarine','family=Jost:ital,wght@0,400;0,600;0,800;0,900;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#123f5c;color:#17313f;font:400 17.500px/1.48 Jost,Arial,sans-serif;--bw:600}
header{background:#bfe3ea;padding-top:4svh}
h1{font:900 min(25vw,15svh)/.9 Jost,Arial,sans-serif;letter-spacing:-.02em;color:#ffd21f;-webkit-text-stroke:.09em #17313f;paint-order:stroke fill;text-shadow:0 .05em 0 #17313f}
.say{background:#d8342b;color:#fff;--b:#ffd21f;border:4px solid #17313f;border-radius:14px;margin-top:2svh}
.lay{--b:#17313f}.l0{background:#f7f0dc;--h:#c62a22}.l1{background:#f2dfae;--h:#14607a}.l2{background:#123f5c;color:#e4f3f6;--h:#ffd21f;--b:#fff}.l3{background:#0d2f47;color:#e4f3f6;--h:#ff9db6;--b:#fff}
h2{font:900 clamp(26px,7.200vw,34px)/1.03 Jost,Arial,sans-serif;letter-spacing:-.01em}
.plain{background:#ffd21f;color:#17313f;--b:#17313f;border:5px solid #17313f;border-radius:22px;box-shadow:inset 0 0 0 5px #fdf3d9}
#beware{background:#d8342b;color:#fff;--b:#ffe98a;border-top:12px solid #fdf3d9;border-bottom:12px solid #fdf3d9}#beware h2{font-size:clamp(50px,17vw,170px);line-height:.95;color:#ffd21f;-webkit-text-stroke:.09em #17313f;paint-order:stroke fill}
footer{background:#ffd21f;color:#17313f;--b:#17313f}
@media(min-width:860px){body{font-size:18.500px}h1{font-size:min(11.500vw,20svh)}.say{margin-top:1.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 45. Swing club (Daniel 2026-12-27: "please make a “the mask (film)” themed tract"): a loud cartoon of a jazz club: a green whirlwind, a yellow suit, a hat
# with a feather, and our own carved mask of wood, the hypocrite's (Matthew 23:27-28). No green face, nothing from the film. Drawings in tract_swing.py.
import tract_swing as sg
LIB={}
layers=bands([dstrip(sg.band(),340),dstrip(sg.masks(),340),dstrip(sg.street(),340),dstrip(sg.hats(),340)],{'christmas-is-a-lie':dstrip(sg.ties(),180),'he-is-holy-gods':dstrip(sg.notes(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+sg.DEFS+'</defs>'+sg.skyline(560,-1300,2200,1.25)+'<rect x="-1300" y="556" width="3600" height="90" fill="#2a1550"/><path stroke="#140c26" stroke-width="6" d="M-1300 556H2300"/>'+''.join(f'<rect x="{x}" y="596" width="90" height="10" fill="#ffe01b"/>' for x in range(-1290,2300,170))
  +hp(sg.whirl(470),450,618,1)+f'<g transform="translate(452 128) rotate(-9) scale(1.12)">{sg.hat()}</g>'+hp(sg.note(),292,330,1.4)+hp(sg.note(sg.RED,1),616,360,1.5)+f'<g transform="translate(300 470) rotate(-24)">{sg.bin_()}</g><g transform="translate(596 500) rotate(34)">{sg.bin_()}</g>'
  +''.join(hp(o,x,y,s) for o,x,y,s in ((sg.note(sg.CREAM),90,330,1.7),(sg.note(sg.LIME,1),850,290,1.7),(sg.bass(),-120,606,1.15),(sg.drum(),1040,604,1.2),(sg.bass(),1290,606,1.15),(sg.drum(),-400,604,1.2),(sg.note(),-300,330,1.8),(sg.note(sg.RED,1),1180,240,1.8)))+'</svg>')
page('swing','family=Bangers&family=Nunito:ital,wght@0,500;0,800;1,500&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#5a1e8c;color:#140c26;font:500 17.500px/1.48 Nunito,Arial,sans-serif;--bw:800}
header{background:repeating-conic-gradient(from 0deg at 50% 62%,#5a1e8c 0 9deg,#7a2aa8 9deg 18deg);padding-top:3.500svh}
h1{font:400 min(31vw,17.500svh)/.9 Bangers,Impact,sans-serif;letter-spacing:.02em;color:#ffe01b;-webkit-text-stroke:.09em #140c26;paint-order:stroke fill;text-shadow:.03em .07em 0 #ee2737;transform:rotate(-4deg)}
.say{background:#ee2737;color:#fff;--b:#ffe01b;border:4px solid #140c26;transform:rotate(1.500deg);margin-top:3.500svh}
.lay{--b:#140c26}.l0{background:#fff6d6;--h:#c8102e}.l1{background:#ffe01b;--h:#5a1e8c}.l2{background:#5a1e8c;color:#f7ecff;--h:#a6f03c;--b:#fff}.l3{background:#c4f27a;--h:#8c1226}
h2{font:400 clamp(34px,9.400vw,44px)/1 Bangers,Impact,sans-serif;letter-spacing:.03em}
.plain{background:#140c26;color:#fff;--b:#ffe01b;border:5px solid #a6f03c;border-radius:26px 6px}
#beware{background:repeating-linear-gradient(90deg,#ffe01b 0 28px,#e2b600 28px 32px);color:#140c26;--b:#8c1226;border:7px solid #140c26}#beware h2{font-size:clamp(84px,27vw,230px);line-height:.95;color:#ee2737;-webkit-text-stroke:.07em #140c26;paint-order:stroke fill}
footer{background:#140c26;color:#f7ecff;--b:#fff}
@media(min-width:860px){body{font-size:18.500px}h1{font-size:min(14vw,24svh);transform:rotate(-2deg)}.say{margin-top:2.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 46. Flower garlands (Daniel 2026-12-27: "please make a “midsommar (film)” themed tract"): a meadow at noon, wreaths, painted boards, and the yellow wooden
# house that burns at the end: worship that looks lovely and is not God's (Deuteronomy 12:31). Our own art and patterns, no real runes, nothing from the film.
# Drawings in tract_garland.py.
import tract_garland as gl
LIB={}
layers=bands([dstrip(gl.table(),340),dstrip(gl.painted(),340),dstrip(gl.fieldhouse(),340),dstrip(gl.burning(),340)],{'christmas-is-a-lie':dstrip(gl.rope(),180),'he-is-holy-gods':dstrip(gl.border(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+gl.DEFS+'</defs><path fill="#b5dc92" d="M-1300 470Q-700 380 -100 460T900 440T2300 460V640H-1300Z"/>'+''.join(hp(gl.house(),x,560,.8) for x in (-420,1300))
  +'<circle cx="450" cy="296" r="188" fill="#d8f0fa"/><path fill="#b5dc92" d="M268 344Q450 290 632 344A188 188 0 0 1 268 344Z"/>'+hp(gl.house(),450,436,1)+hp(gl.wreath(196,2,1.45),450,296)+gl.meadow(-1300,2200,590,8,96,40,150)+'</svg>')
page('garland','family=Grenze+Gotisch:wght@700;900&family=Alegreya+Sans:ital,wght@0,400;0,800;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f3efe2;color:#24384f;font:400 18.500px/1.46 "Alegreya Sans",Arial,sans-serif;--bw:800}
header{background:linear-gradient(#7cc6ee,#e6f6fb 80%);padding-top:2.500svh}
h1{font:900 min(33vw,18svh)/.82 "Grenze Gotisch",Georgia,serif;color:#d63a34;-webkit-text-stroke:.07em #fffdf5;paint-order:stroke fill}
.say{background:#fffdf5;color:#24384f;--b:#d63a34;border:3px solid #3f6fd0;outline:3px solid #ffcf2e;margin-top:2.200svh}
.lay{--b:#142436}.l0{background:#fffdf5;--h:#c22c27}.l1{background:repeating-linear-gradient(#f3efe2 0 32px,#e6e0cd 32px 34px);--h:#2c55ad}.l2{background:#dcefc4;--h:#c22c27}.l3{background:#4a1f12;color:#ffeedd;--h:#ffcf2e;--b:#fff}
h2{font:900 clamp(35px,9.800vw,46px)/.92 "Grenze Gotisch",Georgia,serif}
.plain{background:#fffdf5;color:#24384f;--b:#c22c27;border:9px solid #3f6fd0;outline:3px solid #ffcf2e;outline-offset:-15px;padding:26px 24px}
#beware{background:linear-gradient(#e23a1c,#a81f12);color:#fff;--b:#ffe14a;border:9px solid #ffcf2e}#beware h2{font-size:clamp(58px,18.5vw,230px);line-height:.85;color:#ffe14a}
footer{background:#24384f;color:#fffdf5;--b:#fff}
@media(min-width:860px){body{font-size:19.500px}h1{font-size:min(14.500vw,24svh)}.say{margin-top:1.600svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 47. Scout camp (Daniel 2026-12-27: "please make a “moonrise kingdom (film)” themed tract"): an island in 1965 as a picture book would have it, with tents, a
# lighthouse, a drawn map and sewn badges, then the storm and the flood (Matthew 7:24-27). Our own art, nobody in it, nothing from the film. Drawings: tract_camp.py.
import tract_camp as cp
LIB={}
layers=bands([dstrip(cp.isle(),340),dstrip(cp.camp(),340),dstrip(cp.storm(),340),dstrip(cp.flood(),340)],{'christmas-is-a-lie':dstrip(cp.badges(),180),'he-is-holy-gods':dstrip(cp.kit(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+cp.DEFS+'</defs>'
  +''.join(f'<path fill="#fbf1d3" stroke="#3a2a1a" stroke-width="4" d="M{x} {y}h{150}c26 -4 24 -38 -4 -38c0 -32 -46 -38 -56 -12c-18 -18 -52 -4 -46 20c-34 -8 -62 18 -44 30Z"/>' for x,y in ((230,250),(560,190),(-160,180),(-520,260),(980,240),(1340,170),(1760,250),(-1000,190)))
  +'<path fill="#b9b56a" stroke="#3a2a1a" stroke-width="4" d="M-1400 470Q-700 380 -100 440T860 420T2300 450V660H-1400Z"/>'+''.join(hp(cp.pine('#7f8c45',170),x,480-(i%3)*8,.9+(i%2)*.3) for i,x in enumerate(range(-1290,2250,86)) if not 330<x<570)
  +'<path fill="#7d8f3e" stroke="#3a2a1a" stroke-width="5" d="M-1400 530Q-500 470 450 500T2300 520V660H-1400Z"/>'+hp(cp.light(330),450,520,1.12)
  +''.join(hp(cp.tent(),x,600,s) for x,s in ((300,.95),(604,.95),(20,1.15),(900,1.15),(-320,1.2),(1230,1.2),(-680,1.2),(1580,1.2)))+'</svg>')
page('camp','family=Caprasimo&family=Alegreya:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f0dca8;color:#3a2a1a;font:400 18px/1.46 Alegreya,Georgia,serif;--bw:700}
header{background:linear-gradient(#f3c65a,#fbe9b8);padding-top:3.500svh}
h1{font:400 min(25vw,14.500svh)/.92 Caprasimo,Georgia,serif;color:#c8432c;-webkit-text-stroke:.09em #fbf1d3;paint-order:stroke fill;filter:drop-shadow(0 .035em 0 #3a2a1a)}
.say{background:#7d8f3e;color:#fff;--b:#fff;border:3px solid #3a2a1a;outline:3px dashed #fbf1d3;outline-offset:-9px;padding:11px 22px 12px;border-radius:12px;margin-top:2svh;background:#4a5f34}
.lay{--b:#24180c}.l0{background:#f0dca8;--h:#b5371f}.l1{background:#dcd7a2;--h:#3f5228}.l2{background:#2c3a40;color:#eae4cc;--h:#f3c65a;--b:#fff}.l3{background:#33605f;color:#f0eedc;--h:#ffdf86;--b:#fff}
h2{font:400 clamp(25px,6.900vw,33px)/1.05 Caprasimo,Georgia,serif}
.plain{background:#fbf1d3;color:#3a2a1a;--b:#b5371f;border:4px solid #3a2a1a;outline:3px dashed #c2a25a;outline-offset:-13px;border-radius:14px;padding:26px 24px}
#beware{background:#c8432c;color:#fff8e4;--b:#ffe98a;border:5px solid #3a2a1a;outline:3px dashed #fbf1d3;outline-offset:-16px;border-radius:18px}#beware h2{font-size:clamp(52px,16.500vw,170px);line-height:1;color:#ffe08a}
footer{background:#3a2a1a;color:#f0dca8;--b:#fff}
@media(min-width:860px){body{font-size:19px}h1{font-size:min(11.500vw,20svh)}.say{margin-top:1.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 48. The coin (Daniel 2026-12-27: "please make a “no country for old men” themed tract"): west Texas in 1980: a plain, a windmill, a far storm, a motel's sign,
# and a coin that falls as Yehvah decides (Proverbs 16:33). Our own art, nobody in it, nothing bloody, nothing from the film. Drawings in tract_coin.py.
import tract_coin as cn
LIB={}
layers=bands([dstrip(cn.counter(),340),dstrip(cn.plain(),340),dstrip(cn.storm(),340),dstrip(cn.motel(),340)],{'christmas-is-a-lie':dstrip(cn.tosses(),180),'he-is-holy-gods':dstrip(cn.wire(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+cn.DEFS+'</defs>'+hp(cn.coin(196),450,330)+'<g transform="translate(0 266) scale(1.2)">'+cn.mesa()+'</g><g transform="translate(1100 290) scale(1.1)">'+cn.mesa()+'</g><path fill="#c98f52" d="M-1300 540Q0 518 900 536T2300 530V660H-1300Z"/>'
  +cn.brush(3,190,548,80,-1300,2200)+hp(cn.mill(),250,590,1.05)+''.join(hp(cn.mill(),x,590,1.1) for x in (1240,-560))+cn.fence(628,64,-1300,2300)+''.join(hp(cn.yucca(),x,634,s) for x,s in ((640,1.1),(960,1.3),(40,1.2),(-260,1.2),(1500,1.3)))+'</svg>')
page('coin','family=Rokkitt:wght@900&family=Libre+Franklin:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#e3bd84;color:#1d1512;font:400 16.500px/1.5 "Libre Franklin",Arial,sans-serif}
header{background:linear-gradient(#d9642a,#f0a24e 55%,#fbdc9c);padding-top:3svh}
h1{font:900 min(29vw,17svh)/.8 Rokkitt,Georgia,serif;letter-spacing:-.02em;color:#1d1512}
.say{background:#1d1512;color:#f6e2bd;--b:#ffc65c;margin-top:3svh}
.lay{--b:#1d1512}.l0{background:#e3bd84;--h:#8c2f0e}.l1{background:#f6e2bd;--h:#8c2f0e}.l2{background:#3c3a44;color:#efe4d0;--h:#ffc65c;--b:#fff}.l3{background:#241a22;color:#efe0cc;--h:#f58a4a;--b:#fff}
h2{font:900 clamp(33px,9vw,43px)/.9 Rokkitt,Georgia,serif;letter-spacing:-.01em}
.plain{background:#a8431c;color:#fff4e2;--b:#ffdc94;border-top:6px solid #1d1512;border-bottom:6px solid #1d1512}
#beware{background:#ffc65c;color:#1d1512;--b:#8c2f0e;border:7px solid #1d1512;outline:7px solid #a8431c}#beware h2{font-size:clamp(54px,17.200vw,220px);line-height:.82;color:#8c2f0e}
footer{background:#1d1512;color:#e3bd84;--b:#fff;margin-top:0}
@media(min-width:860px){body{font-size:17.500px}h1{font-size:min(12.800vw,25svh)}.say{margin-top:2svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 49. Old radio (Daniel 2026-12-27: "please make a “o brother, where art thou” themed tract"): Mississippi in the 1930s in sepia and gold: a microphone, a radio
# tower, records, a handcar, cotton, and at the end the valley under water (Luke 17:26-27). Our own art, nobody in it, nothing from the film. Drawings: tract_radio.py.
import math as mt, tract_radio as rd
LIB={}
layers=bands([dstrip(rd.parlor(),340),dstrip(rd.field(),340),dstrip(rd.station(),340),dstrip(rd.flood(),340)],{'christmas-is-a-lie':dstrip(rd.records(),180),'he-is-holy-gods':dstrip(rd.rows(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+rd.DEFS+'</defs>'+''.join(f'<path fill="#d99a24" opacity=".28" d="M450 300L{450+1900*mt.cos(a):.0f} {300+1900*mt.sin(a):.0f}L{450+1900*mt.cos(a+.13):.0f} {300+1900*mt.sin(a+.13):.0f}Z"/>' for a in (i*mt.tau/24 for i in range(24)))
  +'<path fill="#b99a4a" d="M-1300 500Q-500 440 100 490T1100 480T2300 490V660H-1300Z"/>'+''.join(hp(rd.tower(300),x,530,1) for x in (-60,960,-620,1540))+''.join(hp(rd.cotton(),x+(r%2)*st/2,y,s) for r,(y,s,st) in enumerate(((530,.6,40),(580,1,68))) for x in range(-1290,2300,st))
  +hp(rd.mike(),450,300,1.42)+''.join(hp(rd.cotton(),x,662,1.5) for x in range(-1280,2300,104))+'</svg>')
page('radio','family=Rye&family=Vollkorn:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f3d08a;color:#2a1a0c;font:400 17.500px/1.48 Vollkorn,Georgia,serif}
header{background:linear-gradient(#e2a640,#f3d08a 60%,#fbeccb);padding-top:3.500svh}
h1{font:400 min(24.500vw,14.500svh)/.96 Rye,Georgia,serif;color:#2a1a0c;text-shadow:.03em .035em 0 #f8ebc8,.05em .06em 0 #a23c1c}
.say{background:#a23c1c;color:#fff6e0;--b:#ffdf90;border:3px solid #2a1a0c;margin-top:2.400svh}
.lay{--b:#1c1006}.l0{background:#f8ebc8;--h:#962f12}.l1{background:#efd296;--h:#5b3a10}.l2{background:#4a2f16;color:#f6e6c4;--h:#f0b83c;--b:#fff}.l3{background:#5c5a38;color:#fbf3d8;--h:#ffe08a;--b:#fff}
h2{font:400 clamp(24px,6.700vw,32px)/1.08 Rye,Georgia,serif}
.plain{background:#f8ebc8;color:#2a1a0c;--b:#962f12;border:4px solid #2a1a0c;outline:2px solid #2a1a0c;outline-offset:-11px;padding:26px 24px}
#beware{background:#a23c1c;color:#fff6e0;--b:#ffdf90;border:5px solid #2a1a0c;outline:2px solid #e9c166;outline-offset:-15px}#beware h2{font-size:clamp(48px,15.200vw,170px);line-height:1;color:#ffd87a}
footer{background:#2a1a0c;color:#efd296;--b:#fff}
@media(min-width:860px){body{font-size:18.500px}h1{font-size:min(11vw,20svh)}.say{margin-top:1.600svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 50. The open window (Daniel 2026-12-27: "please make a “one flew over the cuckoo's nest” themed tract"): a locked ward in the 1960s, wired glass, a clock,
# cards, keys, and a window broken open on the morning with wild geese over the hills (John 8:36). Our own art; no patients drawn, none mocked, nothing from the
# film. Drawings in tract_ward.py.
import tract_ward as wd
LIB={}
layers=bands([dstrip(wd.ward(),340),dstrip(wd.office(),340),dstrip(wd.table(),340),dstrip(wd.morning(),340)],{'christmas-is-a-lie':dstrip(wd.cards(),180),'he-is-holy-gods':dstrip(wd.flight(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+wd.DEFS+'</defs><rect x="-1300" y="470" width="3600" height="180" fill="#a9d0bd"/><path stroke="#22373a" stroke-width="5" d="M-1300 470H2300"/><rect x="-1300" y="478" width="3600" height="6" fill="#fafcf8"/><g transform="translate(-400 594)"><rect x="-900" width="3600" height="60" fill="#c9d8d0"/>'
  +''.join(f'<rect x="{x+(j%2)*46}" y="{j*23}" width="46" height="23" fill="#b3c7bd"/>' for j in range(2) for x in range(-900,2700,92))+'<path stroke="#22373a" stroke-width="5" d="M-900 0H2700"/></g>'
  +hp(wd.window(340,400,1),280,120)+''.join(hp(wd.window(230,300,0),x,150) for x in (-250,920,-880,1560))+''.join(hp(wd.clock(62),x,240) for x in (80,820,-460,1380))+''.join(hp(wd.bed(),x,606,1.25) for x in (0,900,-560,1480))
  +''.join(f'<path fill="#eaf5f1" stroke="#22373a" stroke-width="3" d="M{x} {y}l{a} -26l18 32Z"/>' for x,y,a in ((330,606,12),(390,622,-8),(452,608,16),(520,624,4),(570,610,12)))+'</svg>')
page('ward','family=Archivo+Black&family=Archivo:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#dcece2;color:#22373a;font:400 16.500px/1.5 Archivo,Arial,sans-serif}
header{background:#dcece2;padding-top:3.500svh}
h1{font:400 min(24.500vw,14.500svh)/.9 "Archivo Black",Arial,sans-serif;letter-spacing:-.04em;color:#22373a}
.say{background:#d8432f;color:#fff;--b:#fff;margin-top:2.200svh}
.lay{--b:#14272a}.l0{background:#fafcf8;--h:#b8301e}.l1{background:#c6e0d2;--h:#1f5b49}.l2{background:#2f5f50;color:#e9f5ee;--h:#ffd98a;--b:#fff}.l3{background:#ffe3b6;--h:#b8301e}
h2{font:400 clamp(24px,6.600vw,31px)/1.02 "Archivo Black",Arial,sans-serif;letter-spacing:-.025em}
.plain{background:#fafcf8;color:#22373a;--b:#b8301e;border:5px solid #22373a;border-top-width:16px;border-radius:8px}
#beware{background:#22373a;color:#eaf5f1;--b:#ffd98a;border:5px solid #fafcf8;outline:4px solid #22373a}#beware h2{font-size:clamp(50px,15.600vw,170px);line-height:1;color:#ff8a70}
footer{background:#22373a;color:#dcece2;--b:#fff}
@media(min-width:860px){body{font-size:17.500px}h1{font-size:min(11vw,20svh)}.say{margin-top:1.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 51. Arcade (Daniel 2026-12-27: "please make a “scott pilgrim vs. the world” themed tract"): an old fighting game in a city under snow, in square dots, with
# strength bars, hearts, coins and an hourglass: a man dies once, and then the judgment (Hebrews 9:27). Our own dots, no fighters, no added words, nothing from
# the film. Drawings in tract_arcade.py.
import tract_arcade as ac
LIB={}
layers=bands([dstrip(ac.lives(),340),dstrip(ac.round1(),340),dstrip(ac.coins(),340),dstrip(ac.over(),340)],{'christmas-is-a-lie':dstrip(ac.hearts(),180),'he-is-holy-gods':dstrip(ac.snow(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" shape-rendering="crispEdges" aria-hidden="true">'+ac.city(-1300,2300,560,11,14,20,8)+ac.ground(550,100,-1300,2300,14)
  +ac.bar(226,92,26,.9)+ac.bar(466,92,26,0,1)+ac.dots(ac.GLASS,9,450,300)+ac.dots(ac.SWORD,14,330,574)+ac.dots(ac.GUITAR,12,570,578)+''.join(ac.dots(ac.LAMP,15,x,592) for x in (110,790,-420,1330))
  +''.join(ac.dots(o,u,x,y) for o,u,x,y in ((ac.HEART,12,330,232),(ac.HEART,12,-60,300),(ac.EMPTY,12,570,232),(ac.EMPTY,12,960,300),(ac.COIN,12,-660,340),(ac.COIN,12,1580,340)))+ac.flakes(3,330,-1300,2300,0,560,8)+'</svg>')
page('arcade','family=Press+Start+2P&family=Chakra+Petch:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#120b2e;color:#fff;font:400 17px/1.5 "Chakra Petch",Arial,sans-serif}
header{background:linear-gradient(#22124f 0 12.500%,#2f1759 0 25%,#3a1c64 0 37.500%,#48216e 0 50%,#552679 0 62.500%,#622b84 0 75%,#6f308f 0);padding-top:5svh}
h1{font:400 min(15.200vw,10.500svh)/1.2 "Press Start 2P",monospace;letter-spacing:-.03em;color:#ffe03a;text-shadow:.06em .06em 0 #ff5fa8,.12em .12em 0 #e8197d,.18em .18em 0 #120b2e}
.say{background:#120b2e;color:#fff;--b:#5fd4f4;border:4px solid #fff;box-shadow:0 0 0 4px #120b2e;margin-top:2.600svh}
.lay{--b:#fff}.l0{background:#120b2e;color:#f0eaff;--h:#ff7fb8}.l1{background:#cfeaff;color:#120b2e;--h:#b3105c;--b:#120b2e}.l2{background:#22124f;color:#f0eaff;--h:#ffe03a}.l3{background:#4a0d24;color:#ffeaf0;--h:#ffb84a}
h2{font:400 clamp(16px,4.500vw,21px)/1.45 "Press Start 2P",monospace;letter-spacing:-.04em}
.plain{background:#120b2e;color:#fff;--b:#ffe03a;border:4px solid #fff;box-shadow:0 0 0 4px #120b2e,inset 0 0 0 4px #ff5fa8}
#beware{background:#e8203a;color:#fff;--b:#ffe03a;border:6px solid #fff;box-shadow:0 0 0 6px #120b2e}#beware h2{font-size:clamp(30px,11vw,110px);line-height:1.3;color:#ffe03a;text-shadow:.08em .08em 0 #120b2e}
footer{background:#120b2e;color:#cfeaff;--b:#fff}
@media(min-width:860px){body{font-size:18px}h1{font-size:min(7.600vw,14svh)}.say{margin-top:2.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 52. The diner (Daniel 2026-12-27: "please make a “seinfeld (show)” themed tract"): New York in the 1990s: a corner diner, a red booth, a brick wall with a
# microphone, a door and its buzzer, and the loud shapes of those years; all of it vanity (Ecclesiastes 1:2). Our own art, nothing from the show. Drawings in
# tract_diner.py.
import tract_diner as di
LIB={}
layers=bands([dstrip(di.booth(),340),dstrip(di.stage(),340),dstrip(di.door(),340),dstrip(di.corner(),340)],{'christmas-is-a-lie':dstrip(di.shapes(),180),'he-is-holy-gods':dstrip(di.cups(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+di.DEFS+'</defs>'+di.skyline(560,-1300,2300,1.5)+'<rect x="-1300" y="552" width="3600" height="100" fill="#3a3658"/><path stroke="#1c1a2e" stroke-width="6" d="M-1300 552H2300"/>'+''.join(f'<rect x="{x}" y="596" width="80" height="9" fill="#fff4dc"/>' for x in range(-1290,2300,160))
  +hp(di.diner(),450,552,.8)+di.L('M392 340V300M508 340V300',di.INK,9)+'<rect x="352" y="172" width="196" height="138" rx="16" fill="#1c1a2e" stroke="#d9252a" stroke-width="8"/>'+hp(di.cup(di.PINK),446,248,1.08)+hp(di.cab(),300,612,.95)+''.join(hp(di.cab(),x,612,1.1) for x in (-120,980,1560,-820))+'</svg>')
page('diner','family=Bowlby+One&family=Figtree:ital,wght@0,400;0,800;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#fff4dc;color:#1c1a2e;font:400 17px/1.5 Figtree,Arial,sans-serif;--bw:800}
header{background:linear-gradient(#1a1f5c,#5a3a9c 65%,#e06a8c);padding-top:3.500svh}
h1{font:400 min(22vw,13.500svh)/.98 "Bowlby One",Impact,sans-serif;letter-spacing:-.02em;color:#ffc928;-webkit-text-stroke:.08em #1c1a2e;paint-order:stroke fill;text-shadow:.05em .07em 0 #d9252a;transform:rotate(-3deg)}
.say{background:#fff4dc;color:#1c1a2e;--b:#c4161c;border:4px solid #1c1a2e;box-shadow:6px 6px 0 #1fa39a;margin-top:2.600svh}
.lay{--b:#1c1a2e}.l0{background:#fff4dc;--h:#c4161c}.l1{background:#ffd9c2;--h:#8a2a16}.l2{background:#2447a8;color:#eef3ff;--h:#ffc928;--b:#fff}.l3{background:#ffc928;--h:#b01219}
h2{font:400 clamp(23px,6.300vw,30px)/1.1 "Bowlby One",Impact,sans-serif;letter-spacing:-.02em}
.plain{background:#fffaf0;color:#1c1a2e;--b:#c4161c;border:4px solid #1c1a2e;box-shadow:9px 9px 0 #ff6fa3}
#beware{background:#d9252a;color:#fff;--b:#ffe27a;border:5px solid #1c1a2e;box-shadow:10px 10px 0 #1fa39a}#beware h2{font-size:clamp(46px,14.200vw,160px);line-height:1.05;color:#ffc928}
footer{background:#1c1a2e;color:#fff4dc;--b:#fff}
@media(min-width:860px){body{font-size:18px}h1{font-size:min(10vw,18svh);transform:rotate(-1.500deg)}.say{margin-top:1.800svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 53. Under the ground (Daniel 2026-12-27: "please make a “silo (show)” themed tract"): a vast round shaft of concrete with one winding stair, level under
# level to the machine at the bottom, and at the top a smeared window on a dead hill (2 Corinthians 4:4). Our own art, nothing from the show. Drawings in
# tract_levels.py.
import tract_levels as lv
LIB={}
layers=bands([dstrip(lv.window(),340),dstrip(lv.homes(),340),dstrip(lv.farm(),340),dstrip(lv.machine(),340)],{'christmas-is-a-lie':dstrip(lv.lamps(),180),'he-is-holy-gods':dstrip(lv.pipes(),180)})
front='<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+lv.DEFS+'</defs>'+lv.shaft(-1300,2300,60,660,150,230)+'</svg>'
page('levels','family=Saira+Stencil+One&family=Saira:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#2a2720;color:#ece4cf;font:400 16.500px/1.52 Saira,Arial,sans-serif}
header{background:linear-gradient(#5d584a,#4a463a);padding-top:3.500svh}
h1{font:400 min(27vw,16svh)/.92 "Saira Stencil One",Impact,sans-serif;color:#ffcf5c;text-shadow:0 0 .22em rgba(255,207,92,.45),.03em .04em 0 #15130f}
.say{background:#15130f;color:#ffe9a6;--b:#ffcf5c;border:3px solid #9c4a22;margin-top:1.800svh}
.lay{--b:#fff}.l0{background:#c9bd9c;color:#1c1912;--h:#7e3410;--b:#1c1912}.l1{background:#5d584a;color:#f6efdc;--h:#ffcf5c}.l2{background:#2f3b20;color:#eef0d8;--h:#c8e07a}.l3{background:#1c130c;color:#efdfc8;--h:#f0884a}
h2{font:400 clamp(27px,7.600vw,36px)/1 "Saira Stencil One",Impact,sans-serif}
.plain{background:#15130f;color:#ffe9a6;--b:#ffcf5c;border:4px solid #8a8370;border-radius:18px}
#beware{background:#ffcf5c;color:#15130f;--b:#7e2c08;border:16px solid;border-image:repeating-linear-gradient(-45deg,#15130f 0 14px,#ffcf5c 14px 28px) 16}#beware h2{font-size:clamp(54px,17vw,180px);line-height:.95;color:#15130f}
footer{background:#15130f;color:#c9bd9c;--b:#fff}
@media(min-width:860px){body{font-size:17.500px}h1{font-size:min(12vw,21svh)}.say{margin-top:1.200svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 54. Space camper (Daniel 2026-12-27: "please make a “spaceballs (film)” themed tract"): a camper van with wings among the stars, a spaceship so long that it
# goes on down the whole page, plaid streaks, switches much too large. The pictures are funny; the tract's words are untouched. Our own art, nothing from the
# film. Drawings in tract_camper.py.
import tract_camper as cr
LIB={}
layers=bands([dstrip(cr.nose(),340),dstrip(cr.mid(),340),dstrip(cr.mid2(),340),dstrip(cr.tail(),340)],{'christmas-is-a-lie':dstrip(cr.fly(),180),'he-is-holy-gods':dstrip(cr.switches(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+cr.DEFS+'</defs>'+cr.stars(7,330,-1300,2300,-60,640)
  +''.join(f'<g transform="translate({x} {y})">{cr.planet(r,c,k,g)}</g>' for x,y,r,c,k,g in ((632,120,62,cr.TEAL,'#1d7f78',0),(250,520,74,cr.ORG,'#c65f10',0),(-160,220,96,cr.RED,'#ffcb2d',1),(1120,480,104,cr.BLUE,'#8ff0ff',1),(-620,470,80,cr.YEL,'#d99a10',0),(1640,210,90,cr.TEAL,'#ffcb2d',1),(930,90,34,cr.CREAM,'#d8bf90',0),(-900,170,70,cr.BLUE,'#1f4fa8',0)))
  +'<g transform="translate(462 322) rotate(-13) scale(1.02)">'+cr.camper()+'</g></svg>')
page('camper','family=Bungee&family=Rubik:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#181a45;color:#f1f3ff;font:400 16.500px/1.52 Rubik,Arial,sans-serif}
header{background:linear-gradient(#0d0e28,#2b2a72);padding-top:4svh}
h1{font:400 min(24.500vw,14.500svh)/.94 Bungee,Impact,sans-serif;letter-spacing:-.03em;color:#ffcb2d;-webkit-text-stroke:.07em #10112b;paint-order:stroke fill;text-shadow:.03em .06em 0 #f58a1f,.05em .11em 0 #e2362f}
.say{background:#e2362f;color:#fff;--b:#ffe58a;border:4px solid #10112b;border-radius:16px;margin-top:3.200svh}
.lay{--b:#fff}.l0{background:#fff2d6;color:#10112b;--h:#c4231c;--b:#10112b}.l1{background:#d5dbe8;color:#10112b;--h:#1f4fb0;--b:#10112b}.l2{background:#2b2a72;color:#eef0ff;--h:#ffcb2d}.l3{background:#0d0e28;color:#e8ecff;--h:#8ff0ff}
h2{font:400 clamp(22px,6.200vw,29px)/1.1 Bungee,Impact,sans-serif;letter-spacing:-.02em}
.plain{background:#10112b;color:#fff;--b:#ffcb2d;border:5px solid #f58a1f;border-radius:22px}
#beware{background:#ffcb2d;color:#10112b;--b:#a81812;border:6px solid #10112b;border-radius:24px;box-shadow:0 0 0 6px #e2362f}#beware h2{font-size:clamp(48px,15vw,165px);line-height:1;color:#c4231c}
footer{background:#10112b;color:#d5dbe8;--b:#fff}
@media(min-width:860px){body{font-size:17.500px}h1{font-size:min(11vw,20svh)}.say{margin-top:2.400svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 55. The watchman (Daniel 2026-12-27: "please make a “watchmen (film)” themed tract"): a city in the rain in 1985 in rows of even panels, ink blots, a clock
# with no hands (Mark 13:32: no one knows the day or the hour), and the watchman's tower and trumpet of Ezekiel 33:1-9. Our own art, no badge, no blood, nobody in
# it, nothing from the comic or film. Drawings in tract_midnight.py.
import tract_midnight as md
LIB={}
layers=bands([dstrip(md.wet(),340),dstrip(md.blots(),340),dstrip(md.clocks(),340),dstrip(md.watch(),340)],{'christmas-is-a-lie':dstrip(md.small(),180),'he-is-holy-gods':dstrip(md.drops(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true">'+md.grid([['b4','street','sword','umb','window','b3','lamp','tower','b2','puddle','lamp','fire','umb','c2','b5','street','trump','b1','window','sword','puddle','b4','lamp'],
  ['lamp','fire','c2','b5','puddle','trump','b1','umb','sword','window','clock','street','b3','trump','b4','lamp','fire','umb','c2','tower','b2','street','window'],
  ['puddle','b2','window','lamp','trump','street','fire','sword','b5','umb','trump','b1','tower','street','window','b3','puddle','c2','lamp','b4','sword','fire','umb']],-1229,146)+'</svg>')
page('midnight','family=Antonio:wght@700&family=Barlow+Semi+Condensed:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f5f0dc;color:#15101f;font:400 18px/1.45 "Barlow Semi Condensed",Arial,sans-serif}
header{background:#f2d72e;padding-top:2.500svh}
h1{font:700 min(35vw,18.500svh)/1.02 Antonio,Impact,sans-serif;letter-spacing:-.03em;color:#15101f}
.say{background:#15101f;color:#f5f0dc;--b:#f2d72e;margin-top:1.600svh}
.lay{--b:#15101f}.l0{background:#33215a;color:#efe8ff;--h:#f2d72e;--b:#fff}.l1{background:#f5f0dc;--h:#a81f26}.l2{background:#f2d72e;--h:#4a2c78}.l3{background:#15101f;color:#f0ead8;--h:#f08a44;--b:#fff}
h2{font:700 clamp(31px,8.600vw,41px)/1.08 Antonio,Impact,sans-serif;letter-spacing:-.015em}
.plain{background:#f2d72e;color:#15101f;--b:#8f141b;border:5px solid #15101f}.l2 .plain{background:#f5f0dc}
#beware{background:#b8252c;color:#fff;--b:#f2d72e;border:6px solid #f5f0dc;outline:5px solid #15101f}#beware h2{font-size:clamp(84px,27vw,230px);line-height:1.02;color:#f2d72e}
footer{background:#15101f;color:#f0ead8;--b:#fff;border-top:5px solid #f2d72e}
@media(min-width:860px){body{font-size:19px}h1{font-size:min(15vw,23svh)}.say{margin-top:.8svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 56. Cartoon town (Daniel 2026-12-27: "please make a “who framed roger rabbit (film)” themed tract"): Hollywood in 1947, a tunnel of grey brick that opens on
# a loud cartoon town, falling pianos and safes, ink and paint, and a barrel of green stuff that dissolves what goes in, for the lake of fire (Revelation 20:15).
# Our own art, no cartoon characters, nothing from the film. Drawings in tract_toon.py.
import tract_toon as tn
LIB={}
layers=bands([dstrip(tn.lot(),340),dstrip(tn.tunnel(),340),dstrip(tn.falling(),340),dstrip(tn.dip(),340)],{'christmas-is-a-lie':dstrip(tn.paints(),180),'he-is-holy-gods':dstrip(tn.street(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true"><defs>'+tn.DEFS+'</defs>'+''.join(hp(tn.cloud(),x,y,1.3) for x,y in ((210,190),(700,150),(-200,140),(1120,170),(-700,190),(1620,150)))+hp(tn.sun(48),622,250)+tn.town(-1300,2300,580,1,1.05)
  +''.join(f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{g()}</g>' for x,y,a,s,g in ((430,216,-13,1.05,tn.piano),(-40,280,14,1.1,tn.safe),(950,270,-14,1.1,tn.safe),(-470,240,-12,1.1,tn.piano),(1390,240,12,1.1,tn.piano),(150,330,16,.9,tn.anvil),(800,350,-16,.9,tn.anvil)))
  +tn.L('M370 96v-50M430 84v-60M490 96v-50',tn.CREAM,8)+'</svg>')
page('toon','family=Chango&family=Comic+Neue:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#fff6dc;color:#1a1426;font:400 18px/1.45 "Comic Neue",Arial,sans-serif}
header{background:linear-gradient(#38b8f8,#c4f0ff);padding-top:3.500svh}
h1{font:400 min(20.500vw,13svh)/.98 Chango,Impact,sans-serif;letter-spacing:-.03em;color:#ee3338;-webkit-text-stroke:.1em #1a1426;paint-order:stroke fill;text-shadow:.03em .08em 0 #1a1426;transform:rotate(-3deg)}
.say{background:#ffd52e;color:#1a1426;--b:#b8141c;border:4px solid #1a1426;border-radius:18px 24px 16px 26px;margin-top:2.600svh}
.lay{--b:#1a1426}.l0{background:#ded6c6;--h:#3d3a44}.l1{background:#fff6dc;--h:#c81a22}.l2{background:#ffd52e;--h:#1f47b8}.l3{background:#25222f;color:#efeaf6;--h:#b4f53c;--b:#fff}
h2{font:400 clamp(23px,6.400vw,31px)/1.08 Chango,Impact,sans-serif;letter-spacing:-.025em}
.plain{background:#fff;color:#1a1426;--b:#c81a22;border:5px solid #1a1426;border-radius:26px 18px 30px 16px;box-shadow:6px 7px 0 #1a1426}
#beware{background:#b4f53c;color:#1a1426;--b:#9c1018;border:6px solid #1a1426;border-radius:30px 20px 34px 22px;box-shadow:0 0 0 7px #35b83a}#beware h2{font-size:clamp(42px,12.500vw,138px);line-height:1;color:#ee3338;-webkit-text-stroke:.09em #1a1426;paint-order:stroke fill}
footer{background:#1a1426;color:#fff6dc;--b:#fff}
@media(min-width:860px){body{font-size:19px}h1{font-size:min(10.500vw,19svh);transform:rotate(-1.500deg)}.say{margin-top:2svh}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 57. Jerusalem (Daniel 2026-12-28: "please make a jerusalem themed tract"): glazed tiles painted in blue, turquoise and gold. Zion with her towers (Psalm
# 48:12-14; see atc/jerusalemisgod/), the city burned (2 Kings 25:9-10), New Jerusalem, her gates of pearl and twelve foundations (Revelation 21), the river and the
# tree of life (Revelation 22:1-2). Nobody is in it; the glory is only light. Drawings in tract_jerusalem.py.
import tract_jerusalem as jm
LIB={}
layers=bands([dstrip(jm.towers(),340),dstrip(jm.burned(),340),dstrip(jm.bride(),340),dstrip(jm.river(),340)],{'christmas-is-a-lie':dstrip(jm.vines(),180),'he-is-holy-gods':dstrip(jm.twelve(),180)})
front=('<svg class="scene" viewBox="0 0 900 640" aria-hidden="true">'+jm.rays(450,330,2400,64,jm.GOLD,.5)+jm.far(470,3,x0=-1300,x1=2300)+jm.hill('#8fc08a',560,150,-1300,2300,w=760)
  +f'<g transform="translate(450 556) scale(1.12)">{jm.zion(0,0,wide=400)}{jm.wall(0,0,420,66,th=112)}</g>'+jm.B('#5aa66a','M-1300 700V566Q-300 530 60 572T900 566T1800 560T2300 566V700Z')+jm.B(jm.WHITE,'M414 557H486L560 660H340Z',4)
  +jm.grove([x for x in range(-1260,2300,104) if not 300<x<600],620)+jm.joints(-1350,-1000,2300,640,90)+'</svg>')
page('jerusalem','family=Suez+One&family=David+Libre:wght@400;700&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f8f5ea;color:#14275e;font:400 19px/1.42 "David Libre",Georgia,serif}
header{background:#f8f5ea;padding-top:3.200svh}
h1{font:400 min(25vw,14.500svh)/.98 "Suez One",Georgia,serif;letter-spacing:-.02em;color:#2350b0;-webkit-text-stroke:.07em #f8f5ea;paint-order:stroke fill}
.say{background:#2350b0;color:#fff;--b:#f4c945;border:3px solid #f4c945;outline:4px solid #2350b0;margin-top:2.200svh}
.lay{--b:#14275e}.l0{background:#f8f5ea;--h:#2350b0}.l1{background:#14275e;color:#e9eefa;--h:#f4c945;--b:#fff}.l2{background:#d3e5ee;--h:#1c479f;--b:#0c1d4c}.l3{background:#f7e3ae;--h:#a33420;--b:#14275e}
h2{font:400 clamp(26px,7.200vw,34px)/1.1 "Suez One",Georgia,serif}
.plain{position:relative;background:#f8f5ea;color:#14275e;--b:#a33420;border:7px solid #1fa3a8;outline:4px solid #14275e}
#beware{background:#2350b0;color:#fff;--b:#f4c945;border:7px solid #f4c945;outline:5px solid #14275e}#beware h2{font-size:clamp(60px,18vw,170px);color:#f4c945}
footer{background:#14275e;color:#e9eefa;--b:#fff;border-top:7px solid #1fa3a8}
@media(min-width:860px){body{font-size:21px}h1{font-size:min(11.500vw,19svh)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')


# ---- 58. Daniel 7 (Daniel 2026-12-28: "please make a Daniel 7 themed tract"): an old painted book of the visions, flat bands of strong color. The four winds, the
# great sea and the four beasts (7:2-8), the river of fire and the opened books (7:10). No figure for the Ancient of Days or the one like a son of man, no throne,
# and nothing about which kingdoms the beasts are. Drawings in tract_daniel7.py.
import tract_daniel7 as d7
LIB={}
layers=bands([dstrip(d7.one(),340),dstrip(d7.two(),340),dstrip(d7.three(),340),dstrip(d7.four(),340)],{'christmas-is-a-lie':dstrip(d7.winds(),180),'he-is-holy-gods':dstrip(d7.court(),180)})
front=f'<svg class="scene" viewBox="0 0 900 640" aria-hidden="true">{d7.cover()}</svg>'
page('daniel7','family=Uncial+Antiqua&family=Alegreya:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#f8ead0;color:#1c1220;font:400 19px/1.42 "Alegreya",Georgia,serif}
header{background:#4b2350;padding-top:3.200svh}
h1{font:400 min(21vw,13svh)/1 "Uncial Antiqua",Georgia,serif;color:#f3b32b;-webkit-text-stroke:.06em #1c1220;paint-order:stroke fill}
.say{background:#f8ead0;color:#1c1220;--b:#b02a12;border:4px solid #1c1220;outline:5px solid #cf3a1e;margin-top:2.200svh}
.l0{background:#f8ead0;--h:#b02a12;--b:#1f3f86}.l1{background:#1f3f86;color:#f8ead0;--h:#f3b32b;--b:#fff}.l2{background:#f3b32b;--h:#8a1a0c;--b:#4b2350}.l3{background:#4b2350;color:#f8ead0;--h:#f3b32b;--b:#fff}
h2{font:400 clamp(24px,6.600vw,32px)/1.15 "Uncial Antiqua",Georgia,serif}
.plain{position:relative;background:#f8ead0;color:#1c1220;--b:#b02a12;border:5px solid #1c1220;outline:6px solid #cf3a1e}
#beware{background:#b02a12;color:#fff;--b:#ffd467;border:5px solid #1c1220;outline:6px solid #f3b32b}#beware h2{font-size:clamp(52px,15.500vw,150px);color:#ffd467}
footer{background:#1c1220;color:#f8ead0;--b:#f3b32b;border-top:7px solid #f3b32b}
@media(min-width:860px){body{font-size:21px}h1{font-size:min(10vw,17svh)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}</main>{foot}')




# ---- 59. Daniel 2 (Daniel 2026-12-28: "please make a Daniel 2 themed tract"): shining metal. The page goes down the great image from its head of gold to its feet of
# iron and clay (2:31-33); the stone cut out without hands strikes it (2:34), the wind carries it off like chaff, and the stone becomes the mountain that fills the
# whole earth (2:35). Nothing about which kingdoms they are. Drawings in tract_daniel2.py.
import tract_daniel2 as d2
LIB={}
layers=bands([dstrip(d2.gold(),340),dstrip(d2.silver(),340),dstrip(d2.bronze(),340),dstrip(d2.iron(),340)],{'christmas-is-a-lie':dstrip(d2.cut(),180),'he-is-holy-gods':dstrip(d2.chaff(),180)})
front=f'<svg class="scene" viewBox="0 0 900 640" aria-hidden="true">{d2.cover()}</svg>'
page('daniel2','family=Cinzel:wght@700;900&family=Spectral:ital,wght@0,400;0,700;1,400&family=Frank+Ruhl+Libre:wght@700',FILM+'''
body{background:#0b141b;color:#1d1405;font:400 18px/1.45 "Spectral",Georgia,serif}
header{background:#12202b;padding-top:3.200svh}
h1{font:900 min(19.500vw,12.500svh)/1.04 "Cinzel",Georgia,serif}
h1 span{color:#e0a526;background:linear-gradient(#fff7cf 12%,#f0be3c 42%,#a8700f 56%,#f9d868 78%,#c98a1a);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 3px 0 #3c2503)}
.say{background:linear-gradient(100deg,#c3ccd4,#f7f9fa 32%,#d3dae0 62%,#f0f3f5);color:#151b20;--b:#7a1c12;border:3px solid #55626d;box-shadow:0 0 0 3px #e0a526;margin-top:2svh}
.l0{background:linear-gradient(100deg,#e3b84a,#fae9ae 30%,#ecc868 62%,#f8e3a0);--h:#6b2208;--b:#6b2208}
.l1{background:linear-gradient(100deg,#c3ccd4,#f3f6f8 30%,#d2d9df 62%,#eef1f4);color:#151b20;--h:#22323f;--b:#7a1c12}
.l2{background:linear-gradient(100deg,#5c2f12,#8a4c20 30%,#6d3916 62%,#824619);color:#fff1df;--h:#ffd39a;--b:#ffe2b4}
.l3{background:linear-gradient(100deg,#232a30,#434d56 30%,#2d353c 62%,#3c464e);color:#eef2f5;--h:#d5dee6;--b:#fff}
h2{font:900 clamp(21px,5.900vw,30px)/1.2 "Cinzel",Georgia,serif}
.plain{position:relative;background:linear-gradient(100deg,#e2a37f,#f3c9ac 32%,#e6ae8c);color:#2b1006;--b:#7a1c12;border:4px solid #5a2612}
#beware{background:linear-gradient(100deg,#8a4226,#a5573a 32%,#8f472b);color:#fff6ee;--b:#ffe08a;border:4px solid #e8b18f}#beware h2{font-size:clamp(46px,14vw,140px);color:#ffe9d6}
footer{background:#0b141b;color:#dfe7ed;--b:#f9d868}
@media(min-width:860px){body{font-size:20px}h1{font-size:min(9.500vw,16svh)}}
''',f'<header>{H1}<div class="say">{"".join(cover)}</div>{front}</header><main>{layers}<div style="overflow-x:clip">{dstrip(d2.earth(),340)}</div></main>{foot}')




# ---- The designs of events in Scripture (Daniel 2026-12-28: "make a list of events in Scripture that might make for good tract themes", then "please make all of these").
# Each has its own look; what they share is only the way the page is put together, here, and the drawing tools in tract_kit.py.
def event(n,fonts,hf,bf,strips,cuts,front,c,size=(25,14.5,11.5,19),h2=(26,7.2,34),bw=(60,18,170),lh=.98,css='',end='',scheme='only light'):
    """strips: the four that lead the panels, 340 high; cuts: the two before "Christmas is a lie" and "He is holy Gods", 180 high; hf: weight and family of the headings; c: the colors."""
    global LIB
    LIB={}; h=lambda s,q:dstrip(s,q)
    layers=bands([h(s,340) for s in strips],{'christmas-is-a-lie':h(cuts[0],180),'he-is-holy-gods':h(cuts[1],180)})
    lays=''.join(f'.l{i}{{background:{b};color:{k};--h:{t};--b:{s}}}' for i,(b,k,t,s) in enumerate(c['l']))
    page(n,fonts+'&family=Frank+Ruhl+Libre:wght@700',FILM+f'''
body{{background:{c['page']};color:{c['l'][0][1]};font:400 19px/1.42 {bf}}}
header{{background:{c['head']};padding-top:3.2svh}}
h1{{font:{hf[0]} min({size[0]}vw,{size[1]}svh)/{lh} {hf[1]};{c['h1']}}}
.say{{margin-top:2.2svh;{c['say']}}}
{lays}
h2{{font:{hf[0]} clamp({h2[0]}px,{h2[1]}vw,{h2[2]}px)/1.12 {hf[1]}}}
.plain{{position:relative;{c['plain']}}}
#beware{{{c['beware']}}}#beware h2{{font-size:clamp({bw[0]}px,{bw[1]}vw,{bw[2]}px);color:{c['bh']}}}
footer{{{c['foot']}}}
@media(min-width:860px){{body{{font-size:21px}}h1{{font-size:min({size[2]}vw,{size[3]}svh)}}}}
{css}''',f'<header>{H1}<div class="say">{"".join(cover)}</div><svg class="scene" viewBox="0 0 900 640" aria-hidden="true">{front}</svg></header><main>{layers}{f"""<div style="overflow-x:clip">{h(end,340)}</div>""" if end else ""}</main>{foot}',scheme)

# ---- 60. The Red Sea (Exodus 14): layers of clear blue water, a path between two walls of it. Drawings in tract_redsea.py.
import tract_redsea as rs
event('redsea','family=Yeseva+One&family=Mulish:ital,wght@0,400;0,800;1,400',('400','"Yeseva One",Georgia,serif'),'"Mulish",sans-serif',[rs.one(),rs.two(),rs.three(),rs.four()],[rs.crests(),rs.between()],rs.cover(),{
 'page':'#0a2f4d','head':'linear-gradient(#06172b,#0d3352 45%,#1d5a74)','h1':'color:#f1fffb;text-shadow:0 .03em 0 #12788a,0 .06em .2em #06172b','say':'background:#f1fffb;color:#0a2f4d;--b:#b5301c;border-radius:4px;box-shadow:0 0 0 4px #35aeb4',
 'l':[('#0a2f4d','#e8fbf7','#ffd27a','#fff'),('linear-gradient(#d9f3ee,#f1fbf6 30%,#e6f6ef)','#0b2a40','#0b6273','#a62f1b'),('linear-gradient(#f3dcae,#f8e9c9)','#33200f','#0b5566','#a62f1b'),('linear-gradient(#0a2f4d,#06172b)','#e8fbf7','#ffd27a','#fff')],
 'plain':'background:#0d4f6e;color:#f1fffb;--b:#ffd27a;border-radius:6px;box-shadow:0 0 0 4px #35aeb4','beware':'background:#a62f1b;color:#fff;--b:#ffd98f;border-radius:6px;box-shadow:0 0 0 5px #ffd27a','bh':'#ffe3a6','foot':'background:#06172b;color:#dff6f0;--b:#ffd27a'},
 size=(22.5,13,10.5,17.5),bw=(50,15.5,150),end=rs.morning())

# ---- 61. The writing on the wall (Daniel 5): lamplight on plaster, the words burnt into it. The hand is only "the fingers of a man's hand". Drawings in tract_writing.py.
import tract_writing as ww
event('writing','family=Marcellus+SC&family=Crimson+Text:ital,wght@0,400;0,700;1,400',('400','"Marcellus SC",Georgia,serif'),'"Crimson Text",Georgia,serif',[ww.one(),ww.two(),ww.three(),ww.four()],[ww.frieze(),ww.band()],ww.cover(),{
 'page':'#120805','head':'#120805','h1':'color:#ffe3a0;text-shadow:0 .03em 0 #6d420c,0 0 .5em #120805,0 0 .3em #120805','say':'background:#1d0d08;color:#f8e6c2;--b:#ffc65a;border:2px solid #ecb640;outline:4px solid #1d0d08',
 'l':[('linear-gradient(#3a1a0e,#2a120a)','#f8e6c2','#ffc65a','#fff4d2'),('linear-gradient(#f0d3a0,#f8e6c4 30%,#edcf9a)','#2a120a','#7a1c10','#7a1c10'),('linear-gradient(#17375e,#0c2140)','#eaf2f8','#ffd98a','#ffe9b8'),('linear-gradient(#2a120a,#120805)','#f8e6c2','#ffc65a','#fff4d2')],
 'plain':'background:#17375e;color:#f3f6f8;--b:#ffd98a;border:4px solid #ecb640;outline:3px solid #0c2140','beware':'background:#5c1424;color:#fdeedd;--b:#ffd98a;border:4px solid #ecb640;outline:4px solid #2a0810','bh':'#ffd98a','foot':'background:#0b0403;color:#f0dcb6;--b:#ffc65a'},
 size=(23,13.5,10.5,17.5),bw=(54,16.5,150))

# ---- 62. Mount Carmel (1 Kings 18): a lino cut in black, orange, yellow and blue. Drawings in tract_carmel.py.
import tract_carmel as cm
event('carmel','family=Passion+One:wght@700;900&family=Asap:ital,wght@0,400;0,800;1,400',('900','"Passion One",Impact,sans-serif'),'"Asap",sans-serif',[cm.one(),cm.two(),cm.three(),cm.four()],[cm.ring(),cm.cloud()],cm.cover(),{
 'page':'#f5ead2','head':'#15110f','h1':'color:#f5ead2;-webkit-text-stroke:.05em #15110f;paint-order:stroke fill;text-transform:uppercase','say':'background:#ee5a1c;color:#15110f;--b:#15110f;border:5px solid #15110f;outline:4px solid #fbb934',
 'l':[('#f5ead2','#15110f','#b8280f','#b8280f'),('#15110f','#f5ead2','#ff7a3c','#fbb934'),('#fbb934','#15110f','#8e1c08','#8e1c08'),('#1f5b7c','#fdf5e2','#ffd06a','#ffd06a')],
 'plain':'background:#ee5a1c;color:#15110f;--b:#15110f;border:5px solid #15110f;outline:4px solid #fbb934','beware':'background:#15110f;color:#f5ead2;--b:#fbb934;border:6px solid #ee5a1c;outline:4px solid #15110f','bh':'#ff7a3c','foot':'background:#15110f;color:#f5ead2;--b:#fbb934'},
 size=(32,16.5,14.5,22),h2=(30,8.2,40),bw=(60,20,180),lh=.86)

# ---- 63. The plagues of Egypt (Exodus 7-12): painted like the walls of an Egyptian tomb, the ten in their order, none of Egypt's gods drawn. Drawings in tract_plagues.py.
import tract_plagues as pg
event('plagues','family=Metamorphous&family=Gelasio:ital,wght@0,400;0,700;1,400',('400','"Metamorphous",Georgia,serif'),'"Gelasio",Georgia,serif',[pg.one(),pg.two(),pg.three(),pg.four()],[pg.dead(),pg.swarm()],pg.cover(),{
 'page':'#ecd6a0','head':'#12294a','h1':'color:#f4c654;-webkit-text-stroke:.09em #12294a;paint-order:stroke fill','say':'background:#fbf2dc;color:#1d1511;--b:#a8321c;border:4px solid #1d1511;outline:4px solid #e9b43c',
 'l':[('#ecd6a0','#24140c','#a8321c','#8e2412'),('#fbf2dc','#24140c','#17607d','#a8321c'),('#a8321c','#fdf3df','#ffd66a','#ffe39a'),('#12294a','#f3ecd9','#f4c654','#ffe39a')],
 'plain':'background:#17607d;color:#fbf2dc;--b:#ffe08a;border:4px solid #1d1511;outline:4px solid #e9b43c','beware':'background:#1d1511;color:#fbf2dc;--b:#f4c654;border:5px solid #a8321c;outline:4px solid #e9b43c','bh':'#f4c654','foot':'background:#0b1a30;color:#f3ecd9;--b:#f4c654'},
 size=(20.5,12,9.5,15.5),h2=(22,6.2,30),bw=(42,13,120),end=pg.five())

# ---- 64. The Passover (Exodus 12): indigo cloth with the pattern kept white; red only for the blood on the lintel and the doorposts. The lamb is not drawn. Drawings in tract_passover.py.
import tract_passover as po
event('passover','family=Chonburi&family=Nunito+Sans:ital,wght@0,400;0,800;1,400',('400','"Chonburi",Georgia,serif'),'"Nunito Sans",sans-serif',[po.one(),po.two(),po.three(),po.four()],[po.bread(),po.bound()],po.cover(),{
 'page':'#1d2f6f','head':'#1d2f6f','h1':'color:#f3f7ff;-webkit-text-stroke:.1em #1d2f6f;paint-order:stroke fill','say':'background:#101b47;color:#f3f7ff;--b:#fff;border:3px solid #f3f7ff;outline:4px dotted #f3f7ff;outline-offset:4px',
 'l':[('#f3f7ff','#16214f','#1d2f6f','#b00d27'),('#1d2f6f','#f3f7ff','#ffffff','#c9dbff'),('#dfe8fa','#16214f','#1d2f6f','#b00d27'),('#101b47','#f3f7ff','#ffffff','#c9dbff')],
 'plain':'background:#1d2f6f;color:#f3f7ff;--b:#fff;border:3px solid #f3f7ff;outline:4px dotted #a9c0e6;outline-offset:5px','beware':'background:#c8102e;color:#fff;--b:#fff;border:4px solid #f3f7ff;outline:4px solid #101b47','bh':'#fff','foot':'background:#0a1130;color:#f3f7ff;--b:#a9c0e6'},
 size=(21,12.5,10,16),h2=(23,6.4,31),bw=(46,14,130))

# ---- 65. The burning bush (Exodus 3:1-6): windows of colored glass in lead; in the fire there is only light. Drawings in tract_bush.py.
import tract_bush as bu
event('bush','family=Almendra:wght@700&family=Lora:ital,wght@0,400;0,700;1,400',('700','"Almendra",Georgia,serif'),'"Lora",Georgia,serif',[bu.one(),bu.two(),bu.three(),bu.four()],[bu.flames(),bu.border()],bu.cover(),{
 'page':'#130d0c','head':'#130d0c','h1':'color:#ffe27a;-webkit-text-stroke:.17em #130d0c;paint-order:stroke fill','say':'background:#fdf3dc;color:#1c1210;--b:#a5161b;border:6px solid #130d0c;outline:5px solid #f5a21c;outline-offset:0;box-shadow:0 0 0 10px #130d0c',
 'l':[('#fdf3dc','#1c1210','#a5161b','#a5161b'),('#16296a','#f6f0e2','#ffd84d','#ffe58a'),('#fff0bf','#1c1210','#8a3208','#a5161b'),('#4a0f24','#fbeee2','#ffc83d','#ffe08a')],
 'plain':'background:#128046;color:#fff;--b:#ffe680;border:6px solid #130d0c;outline:5px solid #f5a21c;box-shadow:0 0 0 10px #130d0c','beware':'background:#8f1218;color:#fff3dc;--b:#ffd84d;border:7px solid #130d0c;outline:6px solid #f5a21c;box-shadow:0 0 0 12px #130d0c','bh':'#ffd84d','foot':'background:#130d0c;color:#f3e6cc;--b:#ffc83d'},
 size=(26,14.5,11.5,19),h2=(26,7.2,34),bw=(60,18,160))

# ---- 66. Mount Sinai (Exodus 19-20): white and amber scratched out of black. Drawings in tract_sinai.py.
import tract_sinai as sn
event('sinai','family=League+Gothic&family=PT+Serif:ital,wght@0,400;0,700;1,400',('400','"League Gothic",Impact,sans-serif'),'"PT Serif",Georgia,serif',[sn.one(),sn.two(),sn.three(),sn.four()],[sn.sound(),sn.teeth()],sn.cover(),{
 'page':'#0b0a0a','head':'#0b0a0a','h1':'color:#f4efe4;letter-spacing:.012em;-webkit-text-stroke:.12em #0b0a0a;paint-order:stroke fill','say':'background:#0b0a0a;color:#f4efe4;--b:#ffb347;border:2px solid #f4efe4;outline:2px solid #f0941f;outline-offset:4px;box-shadow:0 0 0 9px #0b0a0a',
 'l':[('#0b0a0a','#efe9dc','#ffb347','#ffd27a'),('#f4efe4','#171412','#171412','#a85a06'),('#171412','#efe9dc','#f4efe4','#ffb347'),('#ece4d3','#171412','#8f4a04','#8f4a04')],
 'plain':'background:#f0941f;color:#120d08;--b:#120d08;border:3px solid #0b0a0a;outline:2px solid #f0941f','beware':'background:#0b0a0a;color:#efe9dc;--b:#ffb347;border:3px solid #f0941f;outline:2px solid #f4efe4;outline-offset:5px','bh':'#ffb347','foot':'background:#0b0a0a;color:#d9d2c4;--b:#ffb347'},
 size=(36,20,16,26),h2=(37,9.8,48),bw=(90,27,250),lh=.88,css='h2{letter-spacing:.02em}')

# ---- 67. Korah's rebellion (Numbers 16): the earth cut open, deeper with every picture; the page's own colors go down with it. Drawings in tract_korah.py.
import tract_korah as kr
event('korah','family=Sigmar+One&family=Hind:wght@400;700',('400','"Sigmar One",Impact,sans-serif'),'"Hind",sans-serif',[kr.one(),kr.two(),kr.three(),kr.four()],[kr.pans(),kr.plates()],kr.cover(),{
 'page':'#180a0d','head':'#5b2418','h1':'color:#fdf0d6;-webkit-text-stroke:.16em #2a120c;paint-order:stroke fill;text-transform:uppercase','say':'background:#fdf0d6;color:#2a120c;--b:#a8281a;border:5px solid #2a120c',
 'l':[('#dfa253','#2a120c','#6d1610','#7d1a10'),('#91422a','#fdf0d6','#ffd98a','#ffd98a'),('#4c2220','#fbe9cf','#ffb35a','#ffc77a'),('#180a0d','#f3dfc6','#ff8a4a','#ffb35a')],
 'plain':'background:#fdf0d6;color:#2a120c;--b:#a8281a;border:5px solid #2a120c;outline:4px solid #dfa253','beware':'background:#a8281a;color:#fff3dc;--b:#ffd98a;border:5px solid #2a120c;outline:4px solid #dfa253','bh':'#ffd98a','foot':'background:#0e0507;color:#f3dfc6;--b:#ffb35a'},
 size=(20,11.5,9,15),h2=(22,6,30),bw=(42,13,120),end=kr.closed())

# ---- 68. The bronze serpent (Numbers 21:5-9; John 3:14-15): a tent rug, every picture woven on a grid; the pole is a plain pole. Drawings in tract_serpent.py.
import tract_serpent as sp
event('serpent','family=Kumar+One&family=Mukta:wght@400;800',('400','"Kumar One",Georgia,serif'),'"Mukta",sans-serif',[sp.one(),sp.two(),sp.three(),sp.four()],[sp.border(),sp.coils()],sp.cover(),{
 'page':'#9c2420','head':'#9c2420','h1':'color:#f7cf73;-webkit-text-stroke:.16em #231312;paint-order:stroke fill','say':'background:#f1e2c0;color:#231312;--b:#9c2420;border:5px solid #231312;outline:5px solid #dd9f35',
 'l':[('#f1e2c0','#231312','#9c2420','#9c2420'),('#1f4a66','#f7ecd2','#f7cf73','#f7cf73'),('#dd9f35','#231312','#231312','#7d1512'),('#231312','#f1e2c0','#e8a33a','#f7cf73')],
 'plain':'background:#5c6f3a;color:#fdf5df;--b:#ffe39a;border:5px solid #231312;outline:5px solid #dd9f35','beware':'background:#9c2420;color:#fdf0d6;--b:#f7cf73;border:5px solid #231312;outline:5px solid #dd9f35','bh':'#f7cf73','foot':'background:#231312;color:#f1e2c0;--b:#e8a33a'},
 size=(21,12,9.5,16),h2=(22,6.2,30),bw=(44,13.5,125),lh=1.05)

# ---- 69. The walls of Jericho (Joshua 6): seen from above at a slant and built brick by brick; it stands at the top of the page and falls further down. Drawings in tract_jericho.py.
import tract_jericho as jr
event('jericho','family=Bevan&family=Cabin:ital,wght@0,400;0,700;1,400',('400','"Bevan",Georgia,serif'),'"Cabin",sans-serif',[jr.one(),jr.two(),jr.three(),jr.four()],[jr.band(),jr.rubble()],jr.cover(),{
 'page':'#e9c78e','head':'#53396b','h1':'color:#fbe3b4;text-shadow:.02em .02em 0 #b5342a,.04em .04em 0 #b5342a,.06em .06em 0 #3a1f2b,.08em .08em 0 #3a1f2b','say':'background:#fbf0d9;color:#3a1f2b;--b:#b5342a;border:4px solid #3a1f2b;box-shadow:6px 6px 0 #3a1f2b',
 'l':[('#f6dfb4','#3a1f2b','#8f2a20','#9c2a20'),('#7c3f63','#fdf0dc','#fbd079','#fbd79c'),('#e4b874','#32161f','#5a1c18','#7d1c14'),('#53396b','#fbeedd','#ffc27a','#fbd79c')],
 'plain':'background:#2c7a78;color:#fdf6e6;--b:#ffe0a0;border:4px solid #3a1f2b;box-shadow:7px 7px 0 #3a1f2b','beware':'background:#b5342a;color:#fff3e0;--b:#ffd98a;border:4px solid #3a1f2b;box-shadow:9px 9px 0 #3a1f2b','bh':'#ffd98a','foot':'background:#3a1f2b;color:#f7e6cc;--b:#fbd079'},
 size=(21.5,12.5,10,16.5),h2=(23,6.4,31),bw=(46,14,130))

# ---- 70. The day the sun stood still (Joshua 10:9-14): nothing but circles, squares, triangles and straight lines. Drawings in tract_sunstill.py.
import tract_sunstill as ss
event('sunstill','family=Poppins:ital,wght@0,400;0,600;0,800;1,400',('800','"Poppins",Arial,sans-serif'),'"Poppins",Arial,sans-serif',[ss.one(),ss.two(),ss.three(),ss.four()],[ss.hours('sun'),ss.hours('moon')],ss.cover(),{
 'page':'#f6f0e4','head':'#1d55b5','h1':'color:#f6f0e4;letter-spacing:-.03em','say':'background:#ffc60b;color:#141414;--b:#141414','l':[('#f6f0e4','#141414','#e2301c','#c4230f'),('#ffc60b','#141414','#141414','#141414'),('#1d55b5','#ffffff','#ffc60b','#ffd84d'),('#141414','#f6f0e4','#ff7a1a','#ffc60b')],
 'plain':'background:#e2301c;color:#fff;--b:#fff;border-radius:0','beware':'background:#141414;color:#f6f0e4;--b:#ffc60b;border-left:16px solid #e2301c','bh':'#ffc60b','foot':'background:#12244f;color:#f6f0e4;--b:#ffc60b'},
 size=(23,13,10.5,17.5),h2=(22,6.2,30),bw=(46,14,135),lh=.98,css='h2{letter-spacing:-.015em}')

# ---- 71. Samson and Dagon's house (Judges 16:21-30): black figures on red clay, as on old jars; Dagon is not drawn. Drawings in tract_samson.py.
import tract_samson as sm
event('samson','family=Caesar+Dressing&family=Cardo:ital,wght@0,400;0,700;1,400',('400','"Caesar Dressing",Georgia,serif'),'"Cardo",Georgia,serif',[sm.one(),sm.two(),sm.three(),sm.four()],[sm.ring(),sm.locks()],sm.cover(),{
 'page':'#190e0a','head':'#d8742f','h1':'color:#190e0a','say':'background:#190e0a;color:#f4e2c4;--b:#f0995a;border:3px solid #d8742f;outline:4px solid #190e0a',
 'l':[('#d8742f','#190e0a','#190e0a','#5c0f0a'),('#190e0a','#f4e2c4','#ef8f4c','#ffb37c'),('#f4e2c4','#2a130a','#7e1c14','#7e1c14'),('#7e1c14','#fbecd2','#ffb37c','#ffcf9e')],
 'plain':'background:#190e0a;color:#f4e2c4;--b:#ffb37c;border:4px solid #d8742f;outline:4px solid #190e0a','beware':'background:#190e0a;color:#f4e2c4;--b:#ffb37c;border:4px double #d8742f;outline:5px solid #190e0a','bh':'#ef8f4c','foot':'background:#100805;color:#f4e2c4;--b:#ef8f4c'},
 size=(27.5,15.5,12.5,20),h2=(28,7.8,36),bw=(62,19,175))

# ---- 72. 185,000 dead in one night (2 Kings 19): carved in stone like the wall panels of Assyria's kings; the messenger is only light. Drawings in tract_assyria.py.
import tract_assyria as ay
event('assyria','family=Forum&family=Sorts+Mill+Goudy:ital@0;1',('400','"Forum",Georgia,serif'),'"Sorts Mill Goudy",Georgia,serif',[ay.one(),ay.two(),ay.three(),ay.four()],[ay.arrows(),ay.helms()],ay.cover(),{
 'page':'#cdbfa9','head':'#76809a','h1':'color:#cdd7ea;text-shadow:-.018em -.022em 0 #dbe3f4,.022em .028em 0 #2b3142,.04em .05em .05em #2b314299','say':'background:#76809a;color:#fff;--b:#fff;border:0;box-shadow:inset 3px 4px 0 #3f475c,inset -2px -2px 0 #b9c4dc',
 'l':[('#d8ccb8','#33291d','#6d4a2a','#6e2f18'),('#39415a','#edf0f7','#c6d2ea','#ffffff'),('#cdbfa9','#33291d','#5f3f22','#6e2f18'),('#e6c6a8','#38241a','#7a3a22','#7a2a14')],
 'plain':'background:#76809a;color:#fff;--b:#fff;box-shadow:inset 4px 5px 0 #3f475c,inset -3px -3px 0 #b9c4dc','beware':'background:#2d3346;color:#eef1f8;--b:#fff;box-shadow:inset 4px 5px 0 #171b28,inset -3px -3px 0 #76809a','bh':'#dbe3f4','foot':'background:#2b3142;color:#e3e8f3;--b:#fff'},
 size=(24.5,14,11,18),h2=(27,7.4,36),bw=(58,17,165),end=ay.home(),css='h2{letter-spacing:.02em}.b p{font-size:1.06em}')

# ---- 73. The fiery furnace (Daniel 3): as a heat camera would show it; the fourth is only white light. Drawings in tract_furnace.py.
import tract_furnace as fu
event('furnace','family=Oxanium:wght@700;800&family=Exo+2:ital,wght@0,400;0,700;1,400',('800','"Oxanium",Arial,sans-serif'),'"Exo 2",Arial,sans-serif',[fu.one(),fu.two(),fu.three(),fu.four()],[fu.music(),fu.ropes()],fu.cover(),{
 'page':'#07031f','head':'#170a52','h1':'color:#ffe35c;text-shadow:0 0 .05em #e8402f,0 0 .12em #c21d7a','say':'background:#07031f;color:#fffdf0;--b:#ffb31f;border:3px solid #fb7a1c',
 'l':[('#ffb31f','#170a52','#8a0f3f','#7a0c52'),('#170a52','#eee8ff','#ffb31f','#ffe35c'),('#ffdf7a','#1b0b45','#a3123f','#7d1070'),('#4a1080','#f6ecff','#ffc53d','#ffe35c')],
 'plain':'background:#07031f;color:#fffdf0;--b:#ffb31f;border:4px solid #e8402f;outline:4px solid #7d17a0','beware':'background:#07031f;color:#fffdf0;--b:#ffb31f;border:4px solid #ffb31f;outline:5px solid #e8402f','bh':'#ffe35c','foot':'background:#07031f;color:#eee8ff;--b:#ffb31f'},
 size=(23.5,13.4,10.6,18),h2=(24,6.8,32),bw=(54,16,152))

# ---- 74. The valley of dry bones (Ezekiel 37): X-ray films. Drawings in tract_bones.py.
import tract_bones as bo
event('bones','family=Oswald:wght@600;700&family=Roboto+Condensed:ital,wght@0,400;0,700;1,400',('700','"Oswald",Arial,sans-serif'),'"Roboto Condensed",Arial,sans-serif',[bo.one(),bo.two(),bo.three(),bo.four()],[bo.spine(),bo.winds()],bo.cover(),{
 'page':'#050c14','head':'#0a1a29','h1':'color:#f1fafd;text-shadow:0 0 .06em #7fb4d0,0 0 .3em #2f6079','say':'background:#dcecf3;color:#0a1a29;--b:#0a1a29;border:4px solid #f1fafd;box-shadow:0 0 22px #7fb4d0aa',
 'l':[('#dcecf3','#0a1a29','#0f4260','#0b3650'),('#0a1a29','#dcecf3','#f1fafd','#ffffff'),('#c3dbe6','#0a1a29','#0f4260','#0b3650'),('#050c14','#cfe2eb','#a9d3e6','#ffffff')],
 'plain':'background:#dcecf3;color:#0a1a29;--b:#0b3650;border:5px solid #f1fafd;box-shadow:0 0 26px #7fb4d0aa','beware':'background:#dcecf3;color:#0a1a29;--b:#0b3650;border:5px solid #f1fafd;box-shadow:0 0 30px #7fb4d0cc','bh':'#0f4260','foot':'background:#050c14;color:#cfe2eb;--b:#fff'},
 size=(28,16.5,13,20.5),h2=(25,7,33),bw=(68,20,190))

# ---- 75. Jonah and Nineveh: an old sea chart in ink and wash. Drawings in tract_jonah.py.
import tract_jonah as jo
event('jonah','family=IM+Fell+DW+Pica+SC&family=IM+Fell+DW+Pica:ital@0;1',('400','"IM Fell DW Pica SC",Georgia,serif'),'"IM Fell DW Pica",Georgia,serif',[jo.one(),jo.two(),jo.three(),jo.four()],[jo.cargo(),jo.days()],jo.cover(),{
 'page':'#3f2817','head':'#efdfb8','h1':'color:#8f2d18;text-shadow:.02em .025em 0 #efdfb8,.04em .045em 0 #3f281799','say':'background:#f8efd4;color:#3f2817;--b:#8f2d18;border:2px solid #3f2817;outline:2px solid #3f2817;outline-offset:3px',
 'l':[('#efdfb8','#33200f','#8f2d18','#7e2417'),('#2f5a54','#f6ecd2','#f0c860','#ffe19a'),('#e6cf98','#33200f','#8f2d18','#7e2417'),('#4a2f1c','#f3e5c2','#eab655','#ffd88a')],
 'plain':'background:#f8efd4;color:#33200f;--b:#7e2417;border:3px solid #3f2817;outline:2px solid #3f2817;outline-offset:4px','beware':'background:#f8efd4;color:#33200f;--b:#7e2417;border:4px double #8f2d18;outline:2px solid #3f2817;outline-offset:4px','bh':'#8f2d18','foot':'background:#2b190d;color:#f3e5c2;--b:#eab655'},
 size=(27.5,16.2,12.8,20),h2=(29,8,38),bw=(56,16.4,164),css='.b p{font-size:1.07em}')

# ---- 76. The crucifixion (Matthew 27; John 19): the curtain of the temple in needlework, split from above until below. The Lord and the cross are not drawn. Drawings in tract_crucifixion.py.
import tract_crucifixion as xi
event('crucifixion','family=Cormorant+SC:wght@600;700&family=EB+Garamond:ital,wght@0,400;0,700;1,400',('700','"Cormorant SC",Georgia,serif'),'"EB Garamond",Georgia,serif',[xi.one(),xi.two(),xi.three(),xi.four()],[xi.tear(),xi.colors()],xi.cover(),{
 'page':'#1c0a24','head':'#120a26','h1':'color:#ffe7a6;text-shadow:0 .02em 0 #a5162a,0 .045em 0 #1c0a24','say':'background:#f1e6cf;color:#2a1030;--b:#8c1526;border:3px dashed #8c1526;outline:4px solid #f1e6cf',
 'l':[('#f1e6cf','#2a1030','#8c1526','#5c1f62'),('#2c2a78','#f6eedd','#f3d483','#ffe7a6'),('#7d1222','#fbeedd','#ffd98a','#ffe7a6'),('#4d1a54','#f8ecdf','#f3d483','#ffe7a6')],
 'plain':'background:#f1e6cf;color:#2a1030;--b:#8c1526;border:3px dashed #5c1f62;outline:5px solid #f1e6cf','beware':'background:#f1e6cf;color:#2a1030;--b:#8c1526;border:4px dashed #8c1526;outline:5px solid #f1e6cf','bh':'#8c1526','foot':'background:#120a26;color:#f1e6cf;--b:#f3d483'},
 size=(26,14.6,11.6,19.5),h2=(28,7.8,37),bw=(62,18,176),end=xi.hem(),css='.b p{font-size:1.06em}')

# ---- 77. The empty tomb (Matthew 28; John 20): soft chalks at dawn. The Lord and the messenger are not drawn. Drawings in tract_tomb.py.
import tract_tomb as et
event('tomb','family=Philosopher:ital,wght@0,400;0,700;1,400',('700','"Philosopher",Georgia,serif'),'"Philosopher",Georgia,serif',[et.one(),et.two(),et.three(),et.four()],[et.spices(),et.garden()],et.cover(),{
 'page':'#47477f','head':'#4b4f8f','h1':'color:#fff3cf;text-shadow:0 0 .12em #4b4f8f,.02em .03em 0 #7a4f86','say':'background:#fff6e2;color:#3a2a4a;--b:#8a3a6a;border-radius:14px;box-shadow:0 0 0 5px #f3b8a888',
 'l':[('#fbe3cf','#3a2a4a','#8a3a6a','#7a2f5c'),('#47477f','#fbf1ea','#fdd9a4','#ffe9c0'),('#e6dcf0','#33284a','#5a3f93','#7a2f5c'),('#fdf3d2','#3a2a4a','#96521e','#7a2f5c')],
 'plain':'background:#fff6e2;color:#3a2a4a;--b:#8a3a6a;border-radius:18px;box-shadow:0 0 0 6px #dca3b888','beware':'background:#fff6e2;color:#3a2a4a;--b:#8a3a6a;border-radius:18px;box-shadow:0 0 0 7px #f3b8a8','bh':'#8a3a6a','foot':'background:#33335f;color:#fbf1ea;--b:#fdd9a4'},
 size=(25,14.4,11.3,18.6),h2=(25,7.1,33),bw=(58,17,164))

# ---- 78. Ananias and Sapphira (Acts 5): engraved like an old bank note; no words or marks of money added. Drawings in tract_ananias.py.
import tract_ananias as an
event('ananias','family=Playfair+Display+SC:wght@700;900&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400',('900','"Playfair Display SC",Georgia,serif'),'"Libre Caslon Text",Georgia,serif',[an.one(),an.two(),an.three(),an.four()],[an.coins(),an.lathe()],an.cover(),{
 'page':'#1d3b32','head':'#dfe7cf','h1':'color:#1d3b32;text-shadow:.018em .018em 0 #eef0dc,.034em .034em 0 #8a3420','say':'background:#1d3b32;color:#eef0dc;--b:#f3cfae;border:2px solid #eef0dc;outline:3px solid #1d3b32',
 'l':[('#eef0dc','#1d2f28','#1d5a45','#8a3420'),('#1d3b32','#eaf0dd','#c9e0b4','#f3cfae'),('#f3dcc6','#33201a','#8a3420','#7a2a18'),('#cddfdc','#1a2f2b','#1d5a45','#8a3420')],
 'plain':'background:#eef0dc;color:#1d2f28;--b:#8a3420;border:2px solid #1d3b32;outline:2px solid #1d3b32;outline-offset:4px','beware':'background:#f6f4e2;color:#1d2f28;--b:#8a3420;border:5px double #8a3420;outline:2px solid #1d3b32;outline-offset:4px','bh':'#8a3420','foot':'background:#142a23;color:#eaf0dd;--b:#f3cfae'},
 size=(23.5,13.4,10.4,17.4),h2=(24,6.6,31),bw=(54,15.4,150),css='.b p{font-size:.95em}.say{font-size:clamp(12px,3.6vw,23px)}')

# ---- 79. The great white throne (Revelation 20:11-15): only light, greys, and the lake of the fire as the one color. Drawings in tract_whitethrone.py.
import tract_whitethrone as wt
event('whitethrone','family=Bodoni+Moda:opsz,wght@6..96,700;6..96,900&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,700;1,6..72,400',('900','"Bodoni Moda",Georgia,serif'),'"Newsreader",Georgia,serif',[wt.one(),wt.two(),wt.three(),wt.four()],[wt.great(),wt.cast()],wt.cover(),{
 'page':'#eef2f5','head':'#c9d3dc','h1':'color:#15191e;text-shadow:0 .03em .14em #fff','say':'background:#fff;color:#22272d;--b:#000;box-shadow:0 2px 22px rgba(86,97,109,.4)',
 'l':[('#ffffff','#262b31','#000000','#000000'),('#e6ebf0','#22272d','#000000','#000000'),('#ffffff','#262b31','#000000','#000000'),('#8f1a08','#fff1e4','#ffc97a','#ffd98f')],
 'plain':'background:#fff;color:#22272d;--b:#000;box-shadow:0 2px 22px rgba(60,20,10,.4)','beware':'background:#fff;color:#22272d;--b:#a81f0a;box-shadow:0 2px 22px rgba(60,20,10,.4)','bh':'#c4260e','foot':'background:#2c0502;color:#ffe9d9;--b:#ffb066'},
 size=(24,13.8,10.8,17.8),h2=(25,6.9,32),bw=(54,15.4,152),css='h1{font-variation-settings:"opsz" 11}h2{font-variation-settings:"opsz" 11}#beware h2{font-variation-settings:"opsz" 14}body{font-size:20px}@media(min-width:860px){body{font-size:22px}}')

def apply_all():
    b=problems()
    if b: print('tract links that lead nowhere:',b)
    return WRITTEN
if __name__=='__main__': print('tract pages written:',apply_all())
