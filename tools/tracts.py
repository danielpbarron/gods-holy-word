"""Writes the six tract pages, docs/tract/<name>/ (Daniel 2026-12-26), from the words of docs/atc/tract/index.html, and stops
if a page's words differ from it. Run by tools/cachebust.py; when the tract changes, change docs/atc/tract/ only.
The list page docs/tract/index.html is written by hand. The QR codes and pictures on it: tools/tract_pictures.py.
The addresses are in QR codes people have saved: never change them."""
import json, os, re, random, sys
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
def topic(key,html): return f'<a class="h" href="../../{A}{TOPIC[key]}">{html}</a>'
def problems():
    """Statements without an article, and links whose page or place on the page is gone."""
    bad=[]; ids={}
    def has(path,frag):
        f=os.path.join(D,path,'index.html') if path.endswith('/') else os.path.join(D,path)
        if not os.path.isfile(f): return False
        if f not in ids: ids[f]=set(re.findall(r'\bid="([^"]+)"',open(f,encoding='utf8').read()))
        return not frag or frag in ids[f]
    links={a['href'][6:] for a in body.select('a') if a['href'].startswith('../../')}|{A+x for x in TOPIC.values()}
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
h1 span{{display:block}}.h{{text-decoration:none}}.cite{{display:block}}[lang=he]{{font-size:1.3em}}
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
body{background:#000;font:500 18px/1.45 Archivo,Arial,sans-serif}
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

def apply_all():
    b=problems()
    if b: print('tract links that lead nowhere:',b)
    return WRITTEN
if __name__=='__main__': print('tract pages written:',apply_all())
