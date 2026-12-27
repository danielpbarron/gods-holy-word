"""Gold cast away to the bats: fallen vessels and coins in a dark cave (Isaiah 2:20)."""
import sys;sys.path.insert(0,'/tmp/b3d');from lib import *
clean();S=bpy.context.scene;S.view_settings.view_transform='Standard';S.view_settings.look='None'
world((.02,.035,.09),.5);random.seed(4)
g=mat('gold',(1.,.52,.11),.17,1);n=nd(g,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;b=nd(g,'ShaderNodeBump');b.inputs['Strength'].default_value=.10;lk(g,n.outputs[0],b.inputs['Height']);lk(g,b.outputs[0],g.node_tree.nodes['Principled BSDF'].inputs['Normal'])
rk=mat('rock',(.05,.055,.075),.62);n=nd(rk,'ShaderNodeTexNoise');n.inputs['Scale'].default_value=2.2;n.inputs['Detail'].default_value=9;b=nd(rk,'ShaderNodeBump');b.inputs['Strength'].default_value=.9;b.inputs['Distance'].default_value=.25;lk(rk,n.outputs[0],b.inputs['Height']);lk(rk,b.outputs[0],rk.node_tree.nodes['Principled BSDF'].inputs['Normal'])
def ball(mb,p,r,s=(1,1,1),rot=(0,0,0)):
    e=mb.elements.new(type='ELLIPSOID');e.co=p;e.radius=r*1.6;e.size_x,e.size_y,e.size_z=s;import mathutils;e.rotation=mathutils.Euler(rot).to_quaternion();return e
def lathe(pf,loc,rot,s):
    N=56;v=[];f=[]
    for r,z in pf:v+=[(r*math.cos(i*2*math.pi/N),r*math.sin(i*2*math.pi/N),z) for i in range(N)]
    for j in range(len(pf)-1):f+=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for i in range(N)]
    me=mesh('l',v,f,g);[setattr(p,'use_smooth',True) for p in me.polygons];q=obj(me,loc,rot,(s,s,s));u=q.modifiers.new('u','SUBSURF');u.levels=u.render_levels=2;m=q.modifiers.new('s','SOLIDIFY');m.thickness=.03;return q
jar=[(0,0),(.32,0),(.34,.05),(.16,.14),(.13,.24),(.36,.46),(.50,.78),(.44,1.08),(.22,1.26),(.19,1.42),(.30,1.52)];bowl=[(0,0),(.26,0),(.27,.05),(.07,.12),(.07,.34),(.30,.46),(.52,.72),(.56,.98)]
lathe(jar,(3.0,-.1,.42),(1.45,.2,-.9),1.1);lathe(bowl,(4.4,-.9,0),(0,0,0),.9);lathe(bowl,(-4.6,-.2,.35),(1.9,.3,.6),1);lathe(jar,(-5.6,1.5,0),(0,.06,0),1.25);lathe(jar,(5.5,1.6,0),(0,-.05,0),1.35);lathe(bowl,(6.6,-.4,.3),(1.8,0,-.4),1.1)
urn=[(0,0),(.42,0),(.44,.06),(.24,.16),(.20,.3),(.62,.62),(.78,1.05),(.74,1.45),(.40,1.72),(.30,1.95),(.34,2.15),(.52,2.28)]
lathe(urn,(-1.0,.2,.72),(1.52,.0,.95),1.05);lathe(urn,(-3.2,1.1,0),(0,.04,0),1.05);lathe(bowl,(.9,-1.2,0),(.0,.0,0),1.0);lathe(jar,(1.7,1.4,0),(0,.0,0),1.6);lathe(bowl,(-2.6,-1.5,.5),(1.9,0,-.7),.95);c=bpy.data.meshes.new('co');cv,cf=[],[]
for i in range(20):a=i*math.pi/10;cv+=[(.13*math.cos(a),.13*math.sin(a),0),(.13*math.cos(a),.13*math.sin(a),.03)]
cf=[tuple(range(0,40,2))[::-1],tuple(range(1,40,2))]+[(i,(i+2)%40,(i+3)%40,i+1) for i in range(0,40,2)];co=mesh('coin',cv,cf,g)
for i in range(900):
    x=random.gauss(0,4.2);y=random.uniform(-2.6,1.6);p=obj(co,(x,y,random.uniform(.0,.07)+max(0,.28-abs(y)*.1)*random.random()),(random.gauss(0,.35),random.gauss(0,.35),0))
def slab(z0,seed,amp,flip=1):
    r=random.Random(seed);N=90;M=40;v=[];f=[]
    from mathutils import noise
    for j in range(M):
        for i in range(N):
            x=-14+28*i/(N-1);y=-6+16*j/(M-1);h=noise.fractal(Vector((x*.5+seed,y*.5,0)),1,2,6)*amp;v.append((x,y,z0+flip*h))
    for j in range(M-1):f+=[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for i in range(N-1)]
    me=mesh('s',v,f,rk);[setattr(p,'use_smooth',True) for p in me.polygons];return obj(me)
slab(-.06,1,.10)
back=slab(0,7,1.3);back.rotation_euler=(1.35,0,0);back.location=(0,7.5,3)
light('AREA',(-6,-3,7),900,(1,.62,.25),(0,0,.5),3);light('AREA',(7,1,5),520,(.45,.65,1),(0,0,1),2);light('AREA',(0,-7,3),120,(1,.8,.5),(0,0,1),6);light('AREA',(0,6,5.5),260,(.3,.45,1),(0,6,1),3)
cam((0,-10.5,2.7),(0,0,1.15),40);s=float(sys.argv[1]);render('/tmp/b3d/hoard.png',2000,640,64,s)
