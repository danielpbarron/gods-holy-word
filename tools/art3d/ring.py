"""A huge disc of polished gold with bevelled steel edges, letters cut out of it, and a two-edged sword: airbrushed, in numpy."""
import sys;sys.path.insert(0,'/tmp/b3d');from post import *
from PIL import ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt
STEEL=((0,(4,7,20)),(.25,(16,28,66)),(.5,(62,92,150)),(.72,(150,190,232)),(.88,(222,238,255)),(1,(255,255,255)))
GOLDE=((0,(38,8,2)),(.25,(120,40,6)),(.5,(214,112,16)),(.72,(255,184,48)),(.9,(255,238,160)),(1,(255,255,235)))
FACE=((0,(96,26,4)),(.22,(168,62,8)),(.45,(226,118,16)),(.66,(250,164,34)),(.84,(255,214,96)),(1,(255,250,214)))
F='/tmp/b3d/fonts/Oswald.ttf'
def lum(t,u,v,seed,k=1.):
    """How bright a bevel is where it faces direction t: light from above left, warm bounce, and gleams that wander along the edge."""
    r=np.random.default_rng(seed);w=.46+.40*np.cos(t+2.2)+.16*np.cos(2*t+.7);
    for i in range(3):a=r.uniform(0,6.28);w+=.13*np.sin((u*np.cos(a)+v*np.sin(a))*r.uniform(5,12)*k+r.uniform(0,6))
    return np.clip(w,0,1)
def lay3(o,c,m):m=m[...,None];return o*(1-m)+c*m
def face(W,H,U,cx,cy,seed):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);u=(x-cx)/U;v=(y-cy)/U
    n=fbm(W,H,U*.75,seed,3,(1.5,.7),.4);n=(n-n.mean())/n.std();b=.52+n*.17-.12*v+.10*np.sin(u*3.1-v*5+seed)
    for (a,b0,sx,sy,k) in ((-.30,-.34,.34,.06,.30),(.34,-.22,.20,.10,.26),(-.05,.44,.42,.05,-.26),(.10,-.56,.34,.05,.30),(-.42,.18,.20,.05,-.18),(.46,.36,.16,.05,.18)):
        q=v-b0+.18*u*(1 if a>0 else -1);b+=k*np.exp(-((u-a)/sx)**2-(q/sy)**2)
    return ramp(np.clip(b,0,1),FACE)
def ell(W,H,cx,cy,rx,ry):
    """Signed distance (about) to an ellipse, in px, inside positive, and the edge's facing."""
    y,x=np.mgrid[0:H,0:W].astype(np.float32);X=(x-cx)/rx;Y=(y-cy)/ry;f=np.sqrt(X*X+Y*Y)+1e-6;g=np.sqrt((X/rx)**2+(Y/ry)**2)/f+1e-9;return (1-f)/g,np.arctan2(Y/ry,X/rx)
def disc(W,H,cx,cy,rx,ry,U,seed=3):
    """The whole ring: a gold lip, a black band, a steel lip, then the gold face."""
    o=np.zeros((H,W,3),np.float32);y,x=np.mgrid[0:H,0:W].astype(np.float32);u=(x-cx)/U;v=(y-cy)/U;d,t=ell(W,H,cx,cy,rx,ry);S=lambda a:np.clip(d-a*U+.5,0,1)
    gl=np.exp(-np.clip(-d,0,None)/(U*.05))*.34;o+=gl[...,None]*np.array([.9,.42,.08])
    L=lum(t,u,v,seed,1.3)
    o=lay3(o,ramp(np.clip(L*1.05+.05,0,1),GOLDE),S(0));o=lay3(o,ramp(np.clip(lum(t+np.pi,u,v,seed+1)*.8,0,1),GOLDE),S(.012))
    band=np.array([.012,.016,.035])+ramp(np.clip(lum(t+.5,u,v,seed+2,.7)**5*.85,0,1),STEEL)*.55;o=lay3(o,band,S(.019))
    o=lay3(o,ramp(np.clip(lum(t+np.pi,u,v,seed+3,1.4)*1.05,0,1),STEEL),S(.077));o=lay3(o,ramp(np.clip(lum(t,u,v,seed+4,1.4)*.55,0,1),GOLDE)*np.array([1,.8,.7]),S(.092))
    f=face(W,H,U,cx,cy,seed);sh=1-.55*np.exp(-np.clip(d-.099*U,0,None)/(U*.03))*np.clip(.5-.6*np.sin(t),0,1);o=lay3(o,f*sh[...,None],S(.099));return o
def cut(o,m,U,bw=.010,seed=5,fill=(.004,.005,.012),lipk=STEEL,alpha=None):
    """Cut a shape (mask 0..1) out of the metal: black inside, a bevelled steel edge around it."""
    H,W=m.shape;s=m>.5;di=edt(s);do=edt(~s);sd=blur((do-di).astype(np.float32),max(1.2,U*.0012));gy,gx=np.gradient(sd);t=np.arctan2(gy,gx);y,x=np.mgrid[0:H,0:W].astype(np.float32);b=bw*U;mm=np.clip(b-sd+.5,0,1);L=lum(t+np.pi,x/U,y/U,seed,2.2)
    sh=np.clip(1-(sd-b)/(U*.02),0,1)*(sd>b-1)*np.clip(.55+.5*np.sin(t+.6),0,1);o=o*(1-.6*sh[...,None]);o=lay3(o,ramp(np.clip(L*1.05,0,1),lipk),mm);o=lay3(o,np.zeros(3)+np.array(fill)+ramp(np.clip(blur(m,U*.004)*0+lum(t,x/U,y/U,seed+1,1.4)*np.clip(1-di/(U*.012),0,1)*.55,0,1),STEEL)*.35,np.clip(-sd+.5,0,1));return (o,mm) if alpha else o
def star(o,x0,y0,s,rot=.5,c=(.86,.93,1.)):
    H,W=o.shape[:2];y,x=np.mgrid[0:H,0:W].astype(np.float32);x=x-x0;y=y-y0;r=np.hypot(x,y);g=1.15*np.exp(-(r/(s*.07))**1.2)+.30*np.exp(-r/(s*.20))
    for k,(a,l) in enumerate(((rot,1),(rot+np.pi/2,.86),(rot+np.pi/4,.42),(rot-np.pi/4,.42))):
        p=np.abs(x*np.cos(a)+y*np.sin(a));q=np.abs(-x*np.sin(a)+y*np.cos(a));L=s*l;w=s*.016*np.clip(1-p/L,0,1)+.35;g+=np.clip(1-p/L,0,1)**1.4*np.exp(-(q/w)**1.5)*1.1
    return 1-(1-np.clip(o,0,1))*(1-np.clip(g[...,None]*np.array(c),0,1))
def finish(o,seed=5,sp=1.):
    o=bloom(np.clip(o,0,1.2),.80,.34);o=np.clip(o,0,1);H,W=o.shape[:2];r=np.random.default_rng(seed);n=r.normal(0,1,(H,W)).astype(np.float32);n=n*.6+np.asarray(Image.fromarray(r.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),'F').resize((W,H),Image.BILINEAR))*.6;return np.clip(o*(1+n[...,None]*.05*sp),0,1)
def words(W,H,lines,font,size,sp=0,wide=None):
    """Mask of centred capitals; lines: (text, x, baseline y)."""
    F=ImageFont.truetype(font,size);im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
    for t,x,y in lines:
        w=sum(F.getlength(c) for c in t)+sp*(len(t)-1);q=x-w/2
        for c in t:d.text((q,y),c,255,F,anchor='ls');q+=F.getlength(c)+sp
    return np.asarray(im).astype(np.float32)/255
def sword(W,H,tip,hilt,wd,U,seed=8):
    """A two-edged sword from hilt to tip (px): RGBA layer. wd: half width of the blade."""
    y,x=np.mgrid[0:H,0:W].astype(np.float32);tx,ty=tip;hx,hy=hilt;L=np.hypot(tx-hx,ty-hy);ax,ay=(tx-hx)/L,(ty-hy)/L;s=((x-hx)*ax+(y-hy)*ay)/L;q=(-(x-hx)*ay+(y-hy)*ax);r=q/wd
    o=np.zeros((H,W,3),np.float32);A=np.zeros((H,W),np.float32)
    def put(c,m):
        nonlocal o,A;o=lay3(o,c,m);A=np.maximum(A,m)
    E=lambda d:np.clip(d+.5,0,1)
    # blade: edges run nearly parallel, then close to the point
    hw=wd*(1-.20*np.clip(s,0,1))*np.clip((1-s)/.13,0,1)**.62;n=fbm(W,H,U*.12,seed,4);str_=np.sin(s*46+seed)*.05+np.sin(s*17+1)*.12+np.sin(s*7.3+seed)*.16
    up=np.clip(.80+str_*1.1+.10*r+(n-.5)*.2,0,1);dn=np.clip(.27-str_*1.0+.16*r+(n-.5)*.2,0,1);amb=np.clip(np.sin(s*9+2.4),0,1)**3
    cu=ramp(up,STEEL);cd=ramp(dn,STEEL)*(1-.6*amb[...,None])+ramp(np.clip(dn+.32,0,1),GOLDE)*.8*amb[...,None];c=np.where((q<0)[...,None],cu,cd);edge=np.clip(1-(hw-np.abs(q))/(wd*.20),0,1);ee=np.where(q<0,.95+str_,.62-str_);c=lay3(c,ramp(np.clip(ee,0,1),STEEL),np.clip(edge*6,0,1)*(edge>0))
    fl=np.abs(r)<.17*np.clip((.62-s)/.10,0,1);c=np.where(fl[...,None],ramp(np.clip(.5+r*2.6-str_*1.2,0,1),STEEL)*.75,c);m=E(hw-np.abs(q))*(s>0)*(s<1);put(c,m)
    # guard, grip and pommel in gold
    gx=s*L;G=lambda d,rn,k: ramp(np.clip(.52+.46*np.cos(rn*2.6+1.0)+.16*np.sin(gx/wd*3+k)+(n-.5)*.2,0,1),GOLDE)
    span=wd*4.3;bow=gx-wd*.55*(q/span)**2*2.2+wd*.25;th=wd*(.42+.30*np.abs(q/span)**3);put(G(0,bow/th,1),E(th*np.sqrt(np.clip(1-np.clip((np.abs(q)-span*.88)/(span*.12),0,1)**2,0,1))-np.abs(bow))*E(span-np.abs(q)))
    gl=wd*5.2;gr=wd*(.40+.07*np.sin(np.pi*np.clip(-gx/gl,0,1)));tw=.5+.5*np.sin((gx*1.0+q*.8)/wd*6.5);rn=q/gr;c=ramp(np.clip((.10+.34*np.sqrt(np.clip(1-(rn+.25)**2,0,1)))*(.35+.9*tw),0,1),STEEL)*.8;c+=np.clip(tw-.86,0,1)[...,None]*4*np.array([1,.6,.15])*np.clip(1-rn**2,0,1)[...,None];put(c,E(gr-np.abs(q))*(gx<-wd*.2)*(gx>-gl))
    d=np.hypot(gx+gl+wd*.55,q);R=wd*.80;c=ramp(np.clip(1.02-np.hypot(gx+gl+wd*.75,q+wd*.30)/R*.75+(n-.5)*.2,0,1),GOLDE);put(c,E(R-d));return np.dstack([o,A])
def on(o,L,sh=0,U=1):
    a=L[...,3:]
    if sh:q=np.roll(np.roll(blur(L[...,3],sh),int(sh*1.2),0),int(sh*.8),1);q[:int(sh*1.2)]=0;q[:,:int(sh*.8)]=0;q=q[...,None];o=o*(1-.72*q)
    return o*(1-a)+L[...,:3]*a
def gold_words(o,m,U,bw,seed=4,glow=.5):
    """Black capitals with a glowing gold edge."""
    g=blur(m,U*.012)*glow+blur(m,U*.035)*glow*.8;o=o+g[...,None]*np.array([1.,.46,.08])*(1-m[...,None]);return cut(o,m,U,bw,seed,lipk=((0,(150,60,8)),(.4,(226,128,20)),(.7,(255,196,60)),(1,(255,246,190))))
if __name__=='__main__':
    s=float(sys.argv[1]);W,H=int(1428*s),int(3360*s);U=W/1.0;k=1.2*s;P=lambda x,y:((x+(W/k-1200)/2)*k,(y+700)*k);cx,cy=P(600,530)
    o=disc(W,H,cx,cy,1120*k,772*k,U);m=words(W,H,[('JESUS KILLS!',*P(600,190))],F,int(190*k),12*k);o=cut(o,m,U,.0065)
    m=words(W,H,[('REPENT BEFORE',*P(600,1424)),("IT'S TOO LATE!",*P(600,1560))],F,int(122*k),26*k);o=gold_words(o,m,U,.0045)
    o=on(o,sword(W,H,P(96,-120),P(1010,-618),56*k,U),16*k);o=star(o,*P(140,-141),270*k);o=star(o,*P(1040,28),170*k,.3);save(finish(o),sys.argv[2],89)
