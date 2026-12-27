import sys;sys.path.insert(0,'/tmp/b3d');from lib import *;import lib
S=clean();lib.S=S;S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.view_settings.look='None';TOP=int(globals().get('TOP',10));world((.02,.03,.12),.25);q=random.Random(4)
W,H=1.0,.86
def front(tag,es):
    met=mat('steel',(.30,.40,.66),.4,.3);dark=mat('dark',(.02,.025,.05),.5,.3);lab=mat('lab%s'%tag,(.8,.86,1),.6,0,(.35,.5,1),es)
    g=.018;bs=[(g,W-g,-.04,.3,g,H-g,0),(.34,.66,-.075,-.04,.16,.42,1),(.365,.635,-.082,-.07,.185,.395,2),(.32,.68,-.15,-.13,.58,.70,0),(.32,.68,-.15,-.04,.68,.71,0),(.32,.345,-.15,-.04,.58,.7,0),(.655,.68,-.15,-.04,.58,.7,0)]
    me=boxes('dr%s'%tag,bs,[met,dark,lab]);return me
kinds=[front(i,e) for i,e in enumerate((.05,.15,.35,.7))]
base=[]
for k in kinds:
    o=obj(k);bevel(o,.012,2);dg=bpy.context.evaluated_depsgraph_get();base.append(bpy.data.meshes.new_from_object(o.evaluated_get(dg)));bpy.data.objects.remove(o)
OPEN=(3,-9)
for i in range(-8,70):
    for j in range(-20,TOP):
        if (i,j)==OPEN:continue
        o=obj(base[q.choices((0,1,2,3),(4,4,3,2))[0]],(i*W,q.uniform(-.012,.012),j*H))
back=obj(mesh('bk',[(-9,.28,-18),(72,.28,-18),(72,.28,TOP*H),(-9,.28,TOP*H)],[(0,1,2,3)],mat('k',(.004,.005,.012),.9)))
# the open drawer
px,pz=OPEN[0]*W,OPEN[1]*H;D=2.0;met=mat('steel2',(.42,.5,.68),.35,.6);ins=mat('ins',(.10,.13,.24),.6,.3)
o=obj(base[1],(px,-D,pz));obj(boxes('dbox',[(.03,.06,-D,.3,.03,.72,0),(W-.06,W-.03,-D,.3,.03,.72,0),(.03,W-.03,-D,.3,.03,.06,0)],[met]),(px,0,pz))
pap=mat('paper',(.86,.9,1),.75);b=pap.node_tree.nodes['Principled BSDF'];tc=nd(pap,'ShaderNodeUVMap');wv=nd(pap,'ShaderNodeTexWave');wv.wave_type='BANDS';wv.bands_direction='Y';wv.inputs['Scale'].default_value=4.6;wv.inputs['Distortion'].default_value=0;rp=nd(pap,'ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.86;rp.color_ramp.elements[0].color=(.86,.9,1,1);rp.color_ramp.elements[1].position=.95;rp.color_ramp.elements[1].color=(.36,.42,.62,1);lk(pap,tc.outputs[0],wv.inputs[0]);lk(pap,wv.outputs[1],rp.inputs[0]);lk(pap,rp.outputs[0],b.inputs['Base Color'])
for k in range(26):
    y=-D+.16+k*.075;t=q.uniform(-.12,.05);h=q.uniform(.62,.82);obj(mesh('f',[(.08,y,.06),(W-.08,y,.06),(W-.08,y+t,h),(.08,y+t,h+q.uniform(-.03,.03))],[(0,1,2,3)],mat('fo%d'%k,q.choice(((.8,.84,.95),(.62,.7,.9),(.75,.68,.5))),.8)),(px,0,pz))
def sheet(loc,rot,s=1,bend=.5,tw=.3):
    n=14;v=[];fa=[];uv=[]
    for a in range(n+1):
        for c in range(n+1):
            x=(a/n-.5);z=(c/n-.5)*1.36;v.append((x*s,(bend*(x*x*1.6+math.sin(z*2.6)*.32)+tw*x*z)*s,z*s));uv.append((a/n,c/n))
    for a in range(n):
        for c in range(n):i=a*(n+1)+c;fa.append((i,i+n+1,i+n+2,i+1))
    me=mesh('sh',v,fa,pap);u=me.uv_layers.new()
    for l in me.loops:u.data[l.index].uv=uv[l.vertex_index]
    for p in me.polygons:p.use_smooth=True
    return obj(me,loc,rot)

obj(boxes('cap',[(-9,72,-.22,.4,TOP*H,TOP*H+.28,0)],[met]))
def neon(t,D,cx,cy,wide,W_,H_,size=1,lines=None,es=1.6,li=60):
    """cx, cy: where the words stand in the picture (0..1); wide: how much of its width they fill."""
    from mathutils import Matrix
    c=S.camera;bpy.context.view_layer.update();M=c.matrix_world.to_3x3();lens=c.data.lens;fh=D*36/lens*(1 if H_>=W_ else H_/W_);fw=fh*W_/H_
    red=mat('neon',(1,.05,.04),.35,0,(1,.03,.025),es);blue=mat('nblue',(.05,.28,.75),.3,0,(.03,.28,.85),.75);base=Vector(c.matrix_world.translation)+M@Vector(((cx-.5)*fw,(.5-cy)*fh,-D));rot=c.matrix_world.to_quaternion().to_euler()
    out=[]
    for m,off,e in ((blue,(.050,-.045,-.10),.02),(red,(0,0,0),.02)):
        o=text(t,'Sacramento',1,m,(0,0,0),(0,0,0),e,.007,'CENTER',1.,.002);o.data.space_line=.78;bpy.context.view_layer.update();w=o.dimensions.x;k=wide*fw/w;o.scale=(k,k,k);bb=[Vector(b) for b in o.bound_box];mid=sum(bb,Vector())/8;o.rotation_euler=(c.matrix_world.to_quaternion()@Matrix.Rotation(.09,4,'Z').to_quaternion()).to_euler();R=c.matrix_world.to_quaternion()@Matrix.Rotation(.09,4,'Z').to_quaternion();o.location=base+R@(Vector(off)*k-mid*k);out.append(o)
    return out
def throw(ps):
    """Papers placed by where they stand in the picture: x, y (0..1), how far off, size, turn."""
    c=S.camera;bpy.context.view_layer.update();M=c.matrix_world.to_3x3();W_,H_=S.render.resolution_x,S.render.resolution_y
    for x,y,D,s,a,b_,g in ps:fh=D*36/c.data.lens*(1 if H_>=W_ else H_/W_);sheet(Vector(c.matrix_world.translation)+M@Vector(((x-.5)*fh*W_/H_,(.5-y)*fh,-D)),(a,b_,g),s,q.uniform(.25,.6),q.uniform(-.7,.7))
