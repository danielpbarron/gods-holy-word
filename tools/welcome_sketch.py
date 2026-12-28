#!/usr/bin/env python3
# Draws docs/img/titus-sketch.webp, the pencil sketch behind the title on the welcome page (Daniel 2026-12-28), from his photo of
# the Arch of Titus. The picture holds only the pencil strokes, as transparency; style.css (.welcome .sketch) gives them their color
# by day and by night and says how faint they are. Needs opencv-python-headless, numpy and pillow.
#   python3 tools/welcome_sketch.py <the full photo, 1920x1072>
import os,sys
import cv2,numpy as np
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs','img','titus-sketch.webp')
a=np.array(Image.open(sys.argv[1]).convert('RGB'))[:,:,::-1].copy()
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
# even the lighting, then smooth the stone's grain but keep the carved edges
S=1.5
g=cv2.resize(g,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
f=g.astype(np.float32)/255
bg=cv2.GaussianBlur(f,(0,0),90); even=np.clip(f/bg*.55,0,1)
s=(even*255).astype(np.uint8)
raw=cv2.fastNlMeansDenoising(s,None,9,7,15);raw=cv2.bilateralFilter(raw,7,18,4).astype(np.float32)/255
s=cv2.fastNlMeansDenoising(s,None,11,7,15)
for _ in range(3): s=cv2.bilateralFilter(s,9,24,6)
s=s.astype(np.float32)/255
tone=s
# same strength of line in the bright and the dark parts of the stone
mu=cv2.GaussianBlur(s,(0,0),28);sd=np.sqrt(np.maximum(cv2.GaussianBlur((s-mu)**2,(0,0),45),0))
s=np.clip(.5+(s-mu)/(sd+.035)*.13,0,1).astype(np.float32)
# flow-following difference of gaussians
def etf(x,r=9):
    b=cv2.GaussianBlur(x,(0,0),1.5)
    gx=cv2.Sobel(b,cv2.CV_32F,1,0);gy=cv2.Sobel(b,cv2.CV_32F,0,1)
    E=cv2.GaussianBlur(gx*gx,(0,0),r/2);F=cv2.GaussianBlur(gx*gy,(0,0),r/2);G=cv2.GaussianBlur(gy*gy,(0,0),r/2)
    th=.5*np.arctan2(2*F,E-G)+np.pi/2
    return np.cos(th).astype(np.float32),np.sin(th).astype(np.float32)
tx,ty=etf(s)
h,w=s.shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
def along(d,n,sig):
    out=d.copy();W=1.0
    for sgn in(1,-1):
        px,py=X.copy(),Y.copy();vx,vy=tx*sgn,ty*sgn
        for i in range(1,n+1):
            px+=vx;py+=vy
            nx=cv2.remap(tx,px,py,1,borderMode=cv2.BORDER_REPLICATE);ny=cv2.remap(ty,px,py,1,borderMode=cv2.BORDER_REPLICATE)
            k=np.sign(nx*vx+ny*vy);k[k==0]=1;vx,vy=nx*k,ny*k
            wt=float(np.exp(-i*i/(2*sig*sig)));out+=wt*cv2.remap(d,px,py,1,borderMode=cv2.BORDER_REPLICATE);W+=wt
    return out/W
def lines(sig,thr,k):
    d=cv2.GaussianBlur(s,(0,0),sig)-cv2.GaussianBlur(s,(0,0),sig*1.6)
    d=along(d,14,6)
    return np.clip((-d-thr)*k,0,1)
def edges(sig,thr,k):
    b=along(cv2.GaussianBlur(s,(0,0),sig),8,4)
    gx=cv2.Sobel(b,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(b,cv2.CV_32F,0,1)/8
    m=np.sqrt(gx*gx+gy*gy)
    r=cv2.GaussianBlur(m,(0,0),1.2)-cv2.GaussianBlur(m,(0,0),3.2)   # the middle of each edge
    return np.clip((along(r,14,6)-thr)*k,0,1)
L=np.maximum(np.maximum(lines(1.6,.009,40),lines(3,.02,30)*.8),edges(2,.0021,330)*.75)
# drop short specks
m=(L>.2).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8)
keep=np.maximum(st[:,2],st[:,3])>=46;keep[0]=False
km=cv2.GaussianBlur(cv2.dilate(keep[lab].astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),1);L=L*km
# pencil shading: slanted strokes
rng=np.random.default_rng(3)
def hatch(ang,seed):
    r=np.random.default_rng(seed).random((h+w,h+w)).astype(np.float32)
    r=cv2.GaussianBlur(r,(0,0),sigmaX=26,sigmaY=1.3);r=(r-r.mean())/r.std()
    M=cv2.getRotationMatrix2D(((h+w)/2,(h+w)/2),ang,1);r=cv2.warpAffine(r,M,(h+w,h+w),borderMode=cv2.BORDER_REFLECT)
    y0,x0=w//2,h//2
    return r[y0:y0+h,x0:x0+w]
t=cv2.GaussianBlur(tone,(0,0),3)
def shade(dark,ang,seed): return np.clip((hatch(ang,seed)+(dark-.5)*3.2)*.55,0,1)*np.clip(dark*1.6,0,1)
# soft graphite: whatever is darker than the stone around it, at three sizes (faces, folds, the lampstand's arms)
def darker(sig):
    return 1-cv2.GaussianBlur(raw,(0,0),1.1)/(cv2.GaussianBlur(raw,(0,0),sig)+.02)
def clean(P):   # leave out the stone's own specks: short marks standing alone
    m=(P>.16).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    k=np.maximum(st[:,2],st[:,3])>=34;k[0]=False
    return P*cv2.GaussianBlur(cv2.dilate(k[lab].astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),1.5)
def soft(ks,ang,seed):
    P=np.clip(sum(np.clip(darker(sig)-thr,0,1)*k for sig,thr,k in ks),0,1)**.85
    return clean(P)*np.clip(.72+.3*hatch(ang,seed),.25,1.25)
P=soft(((5,.025,3.6),(13,.045,2.2),(34,.08,1.0)),52,5)
dk=np.clip((.50-t)/.32,0,1)
grain=np.clip(.82+.16*cv2.GaussianBlur(rng.standard_normal((h,w)).astype(np.float32),(0,0),.8)*2,.35,1)
day=np.clip(1-(1-L*.7)*(1-P*.75)*(1-shade(dk,52,1)*.4),0,1)*grain
H=960   # down to the ledge under the men's feet
z=cv2.resize((day*255).astype(np.uint8),(1920,1072),interpolation=cv2.INTER_AREA)[:H]
im=Image.merge('RGBA',[Image.new('L',(1920,H))]*3+[Image.fromarray(z)])
im.save(OUT,quality=40,alpha_quality=25,method=6)
print(OUT,os.path.getsize(OUT))
