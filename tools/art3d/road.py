"""A road at evening with two trails of fire running down it toward the reader, under a sky that breaks open with light. Painted in numpy, with the flames of flame.py."""
import sys;sys.path.insert(0,'/tmp/b3d');from post import *
from PIL import ImageDraw,ImageFont
FL=np.load('/tmp/b3d/flames.npy').astype(np.float32)[:, 40:322]
_h,_w=FL.shape[1:];_y=np.linspace(0,1,_h)[:,None];_x=np.abs(np.linspace(-1,1,_w))[None]
# soft feet: each flame fades out at its foot in a round shape, so that no cut edge shows
FL=(FL*np.clip((1-(np.clip((_y-.86)/.14,0,1)**2+(_x/(.62))**2*np.clip((_y-.70)/.3,0,1)))*2.4,0,1)).astype(np.float32)
FIRE=((0,(20,2,0)),(.10,(90,10,2)),(.26,(200,44,4)),(.45,(252,118,14)),(.66,(255,196,60)),(.85,(255,240,176)),(1,(255,255,240)))
def put(cv,sp,x,y,s,flip=False,amp=1.):
    """Lay a flame's heat on the canvas, its foot at x, y; s: its height in px."""
    H,W=cv.shape;h=max(4,int(s));w=max(4,int(s*sp.shape[1]/sp.shape[0]*.80));im=np.asarray(Image.fromarray(sp,'F').resize((w,h),Image.BICUBIC if s>90 else Image.BILINEAR))
    if flip:im=im[:,::-1]
    x0=int(x-w/2);y0=int(y-h);a=max(0,x0);b=min(W,x0+w);c=max(0,y0);d=min(H,y0+h)
    if a<b and c<d:cv[c:d,a:b]=np.maximum(cv[c:d,a:b],im[c-y0:d-y0,a-x0:b-x0]*amp)
def road(W,H,hz,vx,src,near=.42,seed=2,fh=.17,wob=.0,trails=(-1,1),clock=None,flare=1.,spread=1.,bright=1.):
    r=np.random.default_rng(seed);y,x=np.mgrid[0:H,0:W].astype(np.float32);hy=hz*H;vX=vx*W;U=max(W,H*.5)
    t=np.clip(y/hy,0,1);sky=ramp(t,((0,(8,16,56)),(.22,(16,42,112)),(.46,(48,84,176)),(.64,(128,84,178)),(.78,(214,104,150)),(.89,(252,140,84)),(1,(255,196,92))))
    s=U*.62;wx=(fbm(W,H,s,seed+1)-.5)*s*.8;wy=(fbm(W,H,s,seed+2)-.5)*s*.45;n=warp(fbm(W,H,s*.7,seed+3,7,(1.9,.7),.55),wx,wy);n=(n-n.mean())/n.std()
    sky*=np.clip(1-.42*np.clip(-n,0,2),.2,1)[...,None];lit=np.clip(n-.1,0,2)[...,None]*.27;sky+=lit*ramp(t,((0,(70,120,210)),(.5,(170,170,240)),(.8,(255,170,170)),(1,(255,220,150))))
    sx,sy=src[0]*W,src[1]*H;a=np.arctan2(y-sy,x-sx);d=np.hypot(x-sx,y-sy)/U;bm=np.zeros((H,W),np.float32)
    for i in range(15):
        c=r.uniform(-np.pi,np.pi);w=r.uniform(.03,.13);k=np.abs((a-c+np.pi)%(2*np.pi)-np.pi);bm=np.maximum(bm,np.clip(1.25-k/w,0,1)**.8*r.uniform(.35,.95))
    bm=blur(bm,U*.004);sky+=(bm*np.exp(-d*1.5)*.85*flare)[...,None]*np.array([.80,.90,1.]);g=(.050/(d*d*16+.045)+.30*np.exp(-d*3.4));sky+=(np.clip(g,0,1.6)*flare)[...,None]*np.array([.86,.94,1.])
    out=sky.copy()
    assert np.isfinite(out).all(),'sky'
    # the land
    hill=hy-U*(.018+.055*fbm(W,64,U*.5,seed+7)[0]*np.clip(np.abs(np.arange(W)-vX)/U*3,.15,1.6));m=np.clip(y-hill[None,:],0,1);land=np.array([.030,.026,.055]);rim=np.exp(-np.clip(y-hill[None,:],0,None)/(U*.006))[...,None]*np.array([.75,.36,.24])*.35;out=out*(1-m[...,None])+(land+rim)*m[...,None]
    gy=np.clip(y-hy,.5,None);z=U/gy;X=(x-vX)*z/U*spread;grd=y>hy
    q=fbm(W,H,U*.02,seed+9,5)-.5;nz=np.interp(1/z,(0,.02,.2,1),(0,.2,1,1));wet=np.clip((warp(fbm(W,H,U*.35,seed+11,5,(2.6,.5)),wx*.1,wy*.1)-.42)*3.4,0,1)
    asp=np.array([.085,.082,.125])*(1+q[...,None]*1.7*nz[...,None]);mir=np.clip(2*hy-y+0,0,H-1).astype(int);ref=blur(sky,U*.012)[mir,np.arange(W)[None,:]]
    f=np.clip(1.05-gy/(H-hy)*.86,.10,1);on=1/(1+np.exp(np.clip((np.abs(X)-1.42)*26,-60,60)));gr=asp+ref*(f*(.10+.34*wet))[...,None]*np.array([.82,.86,1]);col=np.exp(-(np.abs(x-vX)/(U*.02+gy*.16))**1.5)*np.clip(1.1-gy/(H-hy),0,1);gr+=(col*(.22+.75*wet)*.5*flare)[...,None]*np.array([.85,.93,1])
    side=np.array([.028,.026,.045])*(1+q[...,None]*2.6)+np.array([.32,.14,.10])*np.clip(1-gy/(U*.10),0,1)[...,None]*.5;gr=gr*on[...,None]+side*(1-on[...,None]);dash=(np.abs(X)<.028)&((z*2.3)%1<.5);gr=np.where(dash[...,None]&grd[...,None],gr*.5+np.array([.95,.70,.25])*.8*np.clip(1.2-gy/(H-hy)*.4,0,1)[...,None],gr);edge=(np.abs(np.abs(X)-1.28)<.022)[...,None]&grd[...,None];gr=np.where(edge,gr*.6+np.array([.8,.8,.9])*.22,gr);out=np.where(grd[...,None],gr,out)
    assert np.isfinite(out).all(),'land'
    # lamps with starry lights
    for i,zz in enumerate((2.1,3.0,4.6,7.6,13) if hz<1 else ()):
        gyy=U/zz*.30;px=vX+1.9*gyy*(1 if wob>=0 else -1)*1.05/spread;py=hy+gyy;top=py-gyy*2.5
        if 0<=px<W+U*.2:
            w=max(1,gyy*.022);c=np.clip(w/2+.6-np.abs(x-px-(np.clip(top+gyy*.3-y,0,None)*.0)),0,1)*((y>top)&(y<py));out=out*(1-c[...,None]*.9)
            lx=px-gyy*.42;arm=np.clip(w/2+.5-np.abs(y-top),0,1)*((x>lx)&(x<px));out=out*(1-arm[...,None]*.9);dd=np.hypot(x-lx,y-top)/U;e=gyy/U;out+=(np.exp(-(dd/(e*.10))**1.1)*1.6+.45*np.exp(-np.abs(x-lx)/U/(e*.012))*np.exp(-np.abs(y-top)/U/(e*.34))+.45*np.exp(-np.abs(y-top)/U/(e*.012))*np.exp(-np.abs(x-lx)/U/(e*.34)))[...,None]*np.array([1,.95,.84])
    assert np.isfinite(out).all(),'lamps'
    # the fire
    cv=np.zeros((H,W),np.float32);rf=cv.copy();g_=0.004
    ys=[]
    while g_<1.12:ys.append(g_);g_*=1.05
    for u in ys:
        for sd in trails:
            for _ in range(3):
                yy=hy+u*(H-hy)*(1+r.uniform(-.03,.03));xx=vX+sd*near*W*u*(1+wob*np.sin(u*5))+r.normal(0,.06)*W*u*.9;h=fh*H*u*r.uniform(1.1,3.0)+3;k=r.integers(len(FL));fl=r.random()<.5;put(cv,FL[k],xx,yy+h*.07,h,fl,r.uniform(.85,1.1));put(rf,FL[k][::-1],xx,yy+h*.86,h*.9,fl,.8)
    assert np.isfinite(cv).all() and np.isfinite(rf).all(),('heat',np.isfinite(FL).all())
    cv=np.maximum(cv,blur(cv,U*.0035)*1.15);cv=cv+blur(cv,U*.010)*.16
    glow=blur(cv,U*.05)+blur(cv,U*.012)*.6;floor=blur(cv,U*.09)*grd
    out+=floor[...,None]*np.array([1.,.36,.07])*(.75+q[...,None]*2)*.9;rf=blur(rf,U*.004)*grd;c=ramp(rf*1.1,FIRE);out+=c*(np.clip(rf*1.6,0,1)*(.16+.5*wet))[...,None]
    c=ramp(cv*1.1*bright,FIRE);al=np.clip(cv*2.6-.10,0,1)[...,None];out=out*(1-al)+c*al;out+=glow[...,None]*np.array([1.,.34,.06])*.8
    assert np.isfinite(out).all(),'fire'
    return out
def finish(o,seed=5,sp=1.):
    """Bloom, a poster's contrast, airbrush grain and specks of paint."""
    o=bloom(np.clip(o,0,1.4),.78,.40);H,W=o.shape[:2];o=np.clip(o,0,1);o=o*.7+(o*o*(3-2*o))*.3;r=np.random.default_rng(seed);n=r.normal(0,1,(H,W)).astype(np.float32);n=n*.6+np.asarray(Image.fromarray(r.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),'F').resize((W,H),Image.BILINEAR))*.7;o=o*(1+n[...,None]*.040*sp)+n[...,None]*.007*sp
    k=np.zeros((H,W),np.float32);m=int(W*H/3800*sp);k[r.integers(0,H,m),r.integers(0,W,m)]=r.random(m);k=blur(k,1.)*7;o*=1-np.clip(k,0,.6)[...,None];return np.clip(o,0,1)
def letters(lines,font,size,skew=.24,rise=.0,grad=((0,(214,20,24)),(.42,(246,92,28)),(.72,(255,178,30)),(1,(255,240,70))),edge=(96,206,240),ew=.035,sh=(6,10,34),gap=.9,sp=0):
    """Slanted block capitals fading from red to yellow, with a light blue edge. Returns RGBA."""
    F=ImageFont.truetype(font,size);ws=[F.getlength(l) for l in lines];pad=int(size*.5);W=int(max(ws)+pad*2+size*skew*len(lines));H=int(size*gap*len(lines)+pad*2);M=[]
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im);G=np.zeros((H,W),np.float32)
    for i,l in enumerate(lines):
        x=pad+(max(ws)-ws[i])/2;yb=pad+size*(.86+gap*i);d.text((x,yb),l,255,F,anchor='ls');cap=size*.72;G[int(yb-cap-size*.08):int(yb+size*.1)]=np.clip((np.arange(int(yb+size*.1)-int(yb-cap-size*.08))-size*.08)/cap,0,1)[:,None]
    a=np.asarray(im).astype(np.float32)/255;y,x=np.mgrid[0:H,0:W].astype(np.float32);cy=H/2;X=x+(y-cy)*skew;a=warp(a,X-x,(x-W/2)*rise);g=warp(G,X-x,(x-W/2)*rise)
    def fat(m,r):b=blur(m,r*.55);return np.clip((b-.06)*9,0,1)
    e=fat(a,size*ew);o=fat(a,size*ew*1.7);dx,dy=int(size*.045),int(size*.05);sd=np.roll(np.roll(o,dx,1),dy,0);rgb=np.zeros((H,W,3),np.float32)+np.array(sh)/255;al=np.maximum(o,sd)
    rgb=rgb*(1-e[...,None])+np.array(edge)/255*(1-.35*g[...,None])*e[...,None];c=ramp(g,grad);hl=np.clip(a-np.roll(np.roll(a,int(size*.012)+1,0),int(size*.012)+1,1),0,1);c=c+hl[...,None]*.35;rgb=rgb*(1-a[...,None])+c*a[...,None];return np.dstack([rgb,al])
def lay(o,L,cx,cy,w):
    h=int(L.shape[0]*w/L.shape[1]);w=int(w);pm=L.copy();pm[...,:3]*=pm[...,3:];im=np.stack([np.asarray(Image.fromarray(pm[...,i].astype(np.float32),'F').resize((w,h),Image.LANCZOS)) for i in range(4)],-1);x0=int(cx-w/2);y0=int(cy-h/2);H,W=o.shape[:2];a,b,c,d=max(0,x0),min(W,x0+w),max(0,y0),min(H,y0+h);k=im[c-y0:d-y0,a-x0:b-x0];o[c:d,a:b]=o[c:d,a:b]*(1-k[...,3:])+k[...,:3];return o
if __name__=='__main__':
    s=float(sys.argv[1]);W,H=int(1428*s),int(3360*s);o=road(W,H,.655,.5,(.5,.478),near=.46,fh=.075,flare=1.25)
    o=lay(o,letters(['JESUS KILLS!'],'/tmp/b3d/fonts/Russo.ttf',300,.26,.07),W*.495,H*.277,W*1.045);save(finish(o),'/tmp/b3d/road_code.jpg',90)
