# page_post.py <design> : pictures for the page, from the renders
import sys;sys.path.insert(0,'/tmp/b3d');from post import *;from files_post import sky
D='/home/user/gods-holy-word/docs/tract/ducts/'
def fin(o,gr=.01):o=bloom(o,.74,.42);o=np.clip(o,0,1);o=o*.55+(o*o*(3-2*o))*.45;return grain(o,gr)[...,:3]
for k,(ox,oy) in {'phone':(.95,.0),'wide':(.9,.1),'drawer':(.5,.2),'far':(.5,.5),'sky':(.62,.3),'forms':(.5,.5),'ducts':(.5,.5)}.items():
    f=load(f'/tmp/b3d/files_{k}.png');h,w=f.shape[:2];f[...,:3]*=1.55 if k=='far' else 1;o=over(sky(w,h,ox,oy,5),f) if k in('phone','wide','sky') else over(np.full((h,w,3),(.9,.93,1) if k=='far' else (0,0,0),np.float32),f);save(fin(o),D+f'art-{k}.webp',80)
