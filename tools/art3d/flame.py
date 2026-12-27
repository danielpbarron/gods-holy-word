"""Flames: a small 2-D fire, worked out step by step (hot gas rising, swirling, cooling), saved as frames to paint with."""
import numpy as np
from post import save
def sim(W=224,H=336,steps=420,keep=range(150,420,9),seed=1,width=.30,heat=1.):
    r=np.random.default_rng(seed);ky=np.fft.fftfreq(H)[:,None]*2*np.pi;kx=np.fft.rfftfreq(W)*2*np.pi;k2=kx**2+ky**2;k2[0,0]=1
    u=np.zeros((H,W),np.float32);v=u.copy();T=u.copy();Y,X=np.mgrid[0:H,0:W].astype(np.float32);out=[]
    def samp(a,x,y):
        x=np.clip(x,0,W-1.01);y=np.clip(y,0,H-1.01);i=x.astype(int);j=y.astype(int);f=x-i;g=y-j;return (a[j,i]*(1-f)+a[j,i+1]*f)*(1-g)+(a[j+1,i]*(1-f)+a[j+1,i+1]*f)*g
    ph=r.random(8)*7;fr=r.uniform(.6,2.4,8)
    for s in range(steps):
        src=sum(np.sin(X[0]/W*2*np.pi*(1.5+k*1.7)+ph[k]+s*.05*fr[k])/(1+k*.25) for k in range(8));src=np.clip(.5+src*.28,0,1)*np.clip(1-np.abs((X[0]-W/2)/(W*width))**3,0,1)
        b=H-10;T[b:H-3]=np.maximum(T[b:H-3],src*heat);v-=T*.16;v[b-4:b+2]=np.minimum(v[b-4:b+2],-2.6*src)
        w=(np.roll(v,-1,1)-np.roll(v,1,1)-np.roll(u,-1,0)+np.roll(u,1,0))*.5;aw=np.abs(w);gx=(np.roll(aw,-1,1)-np.roll(aw,1,1))*.5;gy=(np.roll(aw,-1,0)-np.roll(aw,1,0))*.5;m=np.sqrt(gx*gx+gy*gy)+1e-4;u+=gy/m*w*.13;v-=gx/m*w*.22
        u+=r.normal(0,.10,u.shape)*(T>.05);U=np.fft.rfft2(u);V=np.fft.rfft2(v);d=(kx*U+ky*V)/k2;U-=kx*d;V-=ky*d;u=np.fft.irfft2(U,(H,W)).astype(np.float32);v=np.fft.irfft2(V,(H,W)).astype(np.float32)
        x=X-u;y=Y-v;u=samp(u,x,y)*.995;v=samp(v,x,y)*.995;T=samp(T,x,y);T=np.clip(T*.996-.0055,0,1.2);v[b+2:]=0;u[b+2:]*=.5;v[:30]*=.9;u-=u.mean();v-=0;sp=np.sqrt(u*u+v*v)+1e-6;lim=np.minimum(1,7/sp);u*=lim;v*=lim;u[:,:8]*=.8;u[:,-8:]*=.8
        if s in keep:out.append(T.copy())
    return out
if __name__=='__main__':
    import time;t=time.time();fr=[]
    for sd in range(4):fr+=sim(seed=sd,width=(.30,.36,.42,.26)[sd])
    fr=np.stack(fr);np.save('/tmp/b3d/flames.npy',fr.astype(np.float16));print(fr.shape,round(time.time()-t),fr.max())
    from post import ramp;n=[ramp(f*1.25,((0,(0,0,0)),(.12,(60,6,0)),(.3,(190,36,2)),(.5,(250,120,10)),(.72,(255,206,60)),(.9,(255,246,190)),(1,(255,255,245)))) for f in fr[::12][:10]];save(np.concatenate(n,1),'/tmp/b3d/flames.jpg')
