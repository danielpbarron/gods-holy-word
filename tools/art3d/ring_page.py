"""Pictures for the page: the gold disc and the sword for phones and wide screens, strips between the sections, and the title."""
from ring import *
D='/home/user/gods-holy-word/docs/tract/bats/'
BATS=[load(f'/tmp/b3d/bat{k}.png') for k in('-0.4','0.1','0.7')]
def bat(o,k,x,y,w,rot=0,flip=False,rim=(1.,.55,.14),dark=.10):
    """A bat in flight, dark, its edges lit by the gold below it."""
    im=Image.fromarray((BATS[k]*255).astype(np.uint8)).rotate(rot,Image.BICUBIC,expand=True);im=im.resize((int(w),int(w*im.height/im.width)),Image.LANCZOS)
    if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=np.asarray(im).astype(np.float32)/255;m=a[...,3];n=max(1,int(w*.006));e=np.clip(m-np.roll(m,-n,0),0,1)*.9+np.clip(m-np.roll(np.roll(m,-n,0),n,1),0,1)*.4;h,wd=m.shape;s=np.linspace(0,1,h)[:,None];c=(.012+.075*s[...,None]**2)*np.array(rim)+e[...,None]*np.array(rim)*.9;m=blur(m,max(1.,w*.004))
    x0=int(x-wd/2);y0=int(y-h/2);H,W=o.shape[:2];p,q,r,t=max(0,x0),min(W,x0+wd),max(0,y0),min(H,y0+h)
    if p<q and r<t:mm=m[r-y0:t-y0,p-x0:q-x0,None];o[r:t,p:q]=o[r:t,p:q]*(1-mm)+c[r-y0:t-y0,p-x0:q-x0]*mm
    return o
def go(k):
    if k=='phone':
        W,H=1080,2280;U=W;o=disc(W,H,W*.5,H*.375,W*1.0,H*.335,U,3);o=on(o,sword(W,H,(W*.07,H*.905),(W*.93,H*.735),62,U),18);o=star(o,W*.105,H*.897,230);o=star(o,W*.90,H*.105,170,.3)
    if k=='wide':
        W,H=2200,1300;U=1300;o=disc(W,H,W*.5,H*.40,W*.60,H*.475,U,6);o=on(o,sword(W,H,(W*.08,H*.86),(W*.86,H*.755),64,U),18);o=star(o,W*.098,H*.857,260);o=star(o,W*.90,H*.13,190,.3)
    if k=='hoard':
        f=load('/tmp/b3d/hoard.png')[...,:3];H,W=f.shape[:2];y=np.linspace(0,1,H)[:,None,None];o=f*(.42+.72*np.clip(y*1.6-.15,0,1))
        for a in((0,230,150,250,8,0),(1,640,90,170,-8,1),(2,860,210,300,6,0),(0,1080,70,140,0,0),(1,1230,190,210,12,1),(2,1560,110,330,-10,1),(0,1820,220,190,4,0),(1,1880,60,120,0,0),(2,460,250,130,-14,1)):o=bat(o,a[0],a[1],a[2],a[3],a[4],a[5])
    if k=='blade':
        W,H=2000,640;U=1500;o=np.zeros((H,W,3),np.float32);y,x=np.mgrid[0:H,0:W].astype(np.float32);o+=(np.exp(-((y-H*.95)/(H*.30))**2)*.5)[...,None]*np.array([.9,.38,.05])*(.6+.4*np.sin(x/W*3)[...,None]);o=on(o,sword(W,H,(W*.045,H*.60),(W*.80,H*.40),104,U,5),26);o=star(o,W*.066,H*.594,330);o=star(o,W*.52,H*.33,200,.3)
    if k=='rim':
        W,H=2000,640;U=1700;o=disc(W,H,W*.62,H*2.62,W*1.02,H*2.30,U,9);o=star(o,W*.36,H*.42,280)
    if k=='two':
        W,H=2000,640;U=1500;o=disc(W,H,W*.5,-H*.62,W*.66,H*1.42,U,12);o=on(o,sword(W,H,(W*.985,H*.86),(W*.20,H*.62),74,U,11),22);o=star(o,W*.968,H*.855,270)
    if k=='cut':
        W,H=2000,480;U=1500;o=np.zeros((H,W,3),np.float32);y,x=np.mgrid[0:H,0:W].astype(np.float32);n=fbm(W,H,500,4,5,(2.4,.6));o+=(np.exp(-((y-H*1.02)/(H*.42))**2)*(.35+1.1*n))[...,None]*np.array([1.,.44,.07]);r=np.random.default_rng(7)
        for i in range(26):w=r.uniform(50,120) if i<18 else r.uniform(170,320);o=bat(o,int(r.integers(3)),W*r.uniform(0,1),H*(.16+.6*r.random()),w,r.uniform(-16,16),bool(r.random()<.5))
    if k=='title':
        for n,l,W,H in(('two',[('JESUS',560,330),('KILLS!',560,690)],1120,740),('one',[('JESUS KILLS!',900,260)],1800,320)):
            m=words(W,H,l,F,300 if n=='one' else 340,20);U=1500;b=np.full((H,W,3),(.86,.45,.06),np.float32);c,mm=cut(b,m,U,.0085,alpha=True);sh=np.clip(blur(mm,14)*.75,0,.8);A=np.maximum(mm,sh);rgb=np.where(mm[...,None]>.02,c,np.array([.16,.05,.0]));save(np.dstack([rgb,A]),D+f'title-{n}.webp',88)
        return
    save(finish(o),D+f'art-{k}.webp',80)
for k in sys.argv[1:]:go(k)
