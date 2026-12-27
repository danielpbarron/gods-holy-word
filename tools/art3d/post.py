import numpy as np
from PIL import Image,ImageFilter
def load(p):return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255
def save(a,p,q=86):
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8));im.save(p,quality=q,**({'method':6} if p.endswith('webp') else {}))
def blur(a,r):
    k=max(1,int(r//4));h,w=a.shape[:2];c=a.shape[2] if a.ndim==3 else 1
    chans=[]
    for i in range(c):
        im=Image.fromarray((a[...,i] if a.ndim==3 else a).astype(np.float32),'F').resize((max(1,w//k),max(1,h//k)),Image.BILINEAR)
        n=np.asarray(im);pad=int(3*r/k)+1;n=np.pad(n,pad,mode='edge');s=r/k;x=np.arange(-pad+1,pad);g=np.exp(-x*x/(2*s*s));g/=g.sum()
        n=np.apply_along_axis(lambda m:np.convolve(m,g,'same'),0,n);n=np.apply_along_axis(lambda m:np.convolve(m,g,'same'),1,n);n=n[pad:-pad,pad:-pad]
        chans.append(np.asarray(Image.fromarray(n.astype(np.float32),'F').resize((w,h),Image.BICUBIC)))
    return np.stack(chans,-1) if a.ndim==3 else chans[0]
def bloom(rgb,t=.7,amt=.6,rs=(.006,.02,.06)):
    h=rgb.shape[0];b=np.clip(rgb-t,0,None)/(1-t);return 1-(1-np.clip(rgb,0,1))*np.prod([1-np.clip(blur(b,max(1.5,r*h))*amt/len(rs)*1.6,0,1) for r in rs],0)
def fbm(w,h,sc,seed,oc=6,stretch=(1,1),gain=.5):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(oc):
        nx=max(2,int(w/sc/stretch[0]*2**i)+3);ny=max(2,int(h/sc/stretch[1]*2**i)+3)
        if nx>w or ny>h:break
        n=r.random((ny,nx)).astype(np.float32);x=np.linspace(0,nx-2.001,w);y=np.linspace(0,ny-2.001,h);xi=x.astype(int);yi=y.astype(int);fx=x-xi;fy=(y-yi)[:,None];fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
        v=(n[yi][:,xi]*(1-fx)+n[yi][:,xi+1]*fx)*(1-fy)+(n[yi+1][:,xi]*(1-fx)+n[yi+1][:,xi+1]*fx)*fy;o+=a*v;t+=a;a*=gain
    return o/t
def warp(img,dx,dy):
    h,w=img.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);X=np.clip(x+dx,0,w-1.01);Y=np.clip(y+dy,0,h-1.01);xi=X.astype(int);yi=Y.astype(int);fx=X-xi;fy=Y-yi
    if img.ndim==3:fx=fx[...,None];fy=fy[...,None]
    return (img[yi,xi]*(1-fx)+img[yi,xi+1]*fx)*(1-fy)+(img[yi+1,xi]*(1-fx)+img[yi+1,xi+1]*fx)*fy
def ramp(t,stops):
    t=np.clip(t,0,1);xs=[s[0] for s in stops];return np.stack([np.interp(t,xs,[s[1][i]/255 for s in stops]) for i in range(3)],-1).astype(np.float32)
def over(bg,fg):
    a=fg[...,3:];return bg*(1-a)+fg[...,:3]*a
def rays(h,w,ox,oy,seed,n=34,sharp=2.2):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);a=np.arctan2(y-oy*h,x-ox*w);r=np.random.default_rng(seed);v=np.zeros_like(a)
    for k in range(5):f=r.integers(5,n);v+=np.sin(a*f+r.random()*7)/(1+k*.4)
    v=(v-v.min())/(v.max()-v.min());d=np.hypot((x-ox*w),(y-oy*h))/h;return v**sharp*np.exp(-d*1.1),d
def grain(a,s=.018,seed=1):return a+np.random.default_rng(seed).normal(0,s,a.shape[:2]).astype(np.float32)[...,None]
