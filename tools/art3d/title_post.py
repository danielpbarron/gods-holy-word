import sys;sys.path.insert(0,'/tmp/b3d');from post import *
for k in('two','one'):
    f=load(f'/tmp/b3d/title_{k}.png');h,w=f.shape[:2];a=f[...,3];m=np.clip((f[...,0]-np.maximum(f[...,1],f[...,2]))*1.6,0,1)*a;H=600
    gl=np.clip(sum(blur(m,r*H)*z for r,z in((.008,.5),(.024,.6),(.07,.65))),0,1);A=a+gl*(1-a)*.9;rgb=(f[...,:3]*a[...,None]+np.array([1,.09,.11])*(gl*(1-a)*.9)[...,None])/np.maximum(A,1e-4)[...,None];rgb+=gl[...,None]*np.array([.5,.02,.05])*(1-m[...,None])
    save(np.dstack([rgb,A]),f'/home/user/gods-holy-word/docs/tract/ducts/title-{k}.webp',84)
