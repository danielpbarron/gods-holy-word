import sys;sys.path.insert(0,'/tmp/b3d');from post import *
def sky(w,h,ox,oy,seed=3):
    s=.55*w if h>w else .3*w;wx=(fbm(w,h,s,seed+1)-.5)*s*.9;wy=(fbm(w,h,s,seed+2)-.5)*s*.5;n=warp(fbm(w,h,s*.8,seed,7,(1.7,.8),.55),wx,wy);n=(n-n.min())/(n.max()-n.min());R,d=rays(h,w,ox,oy,seed)
    t=np.clip((n-.5)*1.5+.36+.6*np.exp(-(d/.09)**2)+R*.42*np.exp(-d*2),0,1);c=ramp(t,((0,(24,14,70)),(.28,(62,46,150)),(.5,(120,104,214)),(.7,(196,186,248)),(.86,(246,244,255)),(1,(255,255,255))))
    return c
if __name__=='__main__':
    f=load('/tmp/b3d/files_code.png');h,w=f.shape[:2];bg=sky(w,h,.72,.10);o=over(bg,f);y,x=np.mgrid[0:h,0:w]/h;o*=1;m=np.clip((f[...,0]-np.maximum(f[...,1],f[...,2]))*1.6,0,1)*f[...,3];gl=sum(blur(m,r*h)*a for r,a in((.004,.5),(.012,.7),(.035,.7)));o=o+gl[...,None]*np.array([1,.10,.12],np.float32)*(1-m[...,None]);o=bloom(o,.72,.45);o=np.clip(o,0,1);o=o*.55+(o*o*(3-2*o))*.45;o=grain(o,.012);save(o[...,:3],'/tmp/b3d/files_code.jpg',90)
