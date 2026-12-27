"""Pictures for the page: the road for phones and for wide screens, strips between the sections, and the title."""
from road import *;import os
D='/home/user/gods-holy-word/docs/tract/clock/';T='/home/user/gods-holy-word/tools/tract_art/';F='/tmp/b3d/fonts/Russo.ttf'
def go(k):
    if k=='code':
        W,H=1428,3360;o=lay(road(W,H,.655,.5,(.5,.478),near=.46,fh=.075,flare=1.25),letters(['JESUS KILLS!'],F,300,.26,.07),W*.495,H*.277,W*1.045);save(finish(o),T+'clock-code.jpg',88)
    if k=='phone':save(finish(road(1080,2280,.70,.5,(.5,.47),near=.46,fh=.085,flare=1.15)),D+'art-phone.webp',78)
    if k=='wide':save(finish(road(2200,1300,.70,.5,(.5,.50),near=.36,fh=.13,seed=4,flare=.95)),D+'art-wide.webp',78)
    if k=='fire':save(finish(road(2000,640,.10,.5,(.5,-.1),near=.30,fh=.46,seed=6,flare=.7,trails=(-1.45,-.5,.5,1.45))),D+'art-fire.webp',78)
    if k=='sky':save(finish(road(2000,640,1.35,.5,(.72,.62),seed=9,flare=.62,trails=())),D+'art-sky.webp',78)
    if k=='far':save(finish(road(2000,640,.72,.30,(.30,.60),near=.30,fh=.12,seed=12,flare=.62)),D+'art-far.webp',78)
    if k=='end':save(finish(road(2000,640,.62,.66,(.66,.2),near=.30,fh=.24,seed=15,flare=1.0,wob=.25)),D+'art-end.webp',78)
    if k=='cut':save(finish(road(2000,480,.05,.5,(.5,-.4),near=.5,fh=.62,seed=21,flare=.4,trails=(-.95,-.3,.3,.95))),D+'art-cut.webp',78)
    if k=='title':
        for n,l,r in (('two',['JESUS','KILLS!'],.10),('one',['JESUS KILLS!'],.05)):
            L=letters(l,F,420,.26,r,gap=.86);a=L[...,3]>.02;y=np.where(a.any(1))[0];x=np.where(a.any(0))[0];L=L[y[0]:y[-1]+1,x[0]:x[-1]+1];g=np.random.default_rng(3).normal(0,.03,L.shape[:2]);L[...,:3]+=g[...,None];im=Image.fromarray((np.clip(L,0,1)*255).astype(np.uint8));w=1100 if n=='two' else 1700;im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS);im.save(D+f'title-{n}.webp',quality=88);print(n,im.size)
for k in sys.argv[1:]:go(k)
