import sys
which=sys.argv[-2]
if which in('sky',):TOP=4
exec(open('/tmp/b3d/files.py').read())
sc=float(sys.argv[-1]);n=int(36 if sc<1 else 56);out='/tmp/b3d/files_%s.png'%which
AN=27
def lights(k=1):
    light('SPOT',(-9,-14,-13),42000*k,(.55,.75,1),(5.2,0,-3.2),.5,AN,1);light('SPOT',(-10,-14,8),3000*k,(.12,.26,1),(3,0,2),1,40,1);light('SPOT',(22,-10,12),3000*k,(.25,.2,1),(16,0,3),2,50,1);light('AREA',(8,5,16),1000*k,(.7,.65,1),(8,-1,8),10)
def size(w,h):S.render.resolution_x,S.render.resolution_y=w,h
if which=='phone':
    size(900,1950);cam((-3.6,-12.4,-3.0),(6.0,0,-1.6),33)
    throw([(.55,.70,12,1.0,.2,.5,.5),(.74,.80,11,1.0,-.5,-.7,.9),(.84,.63,12.5,.8,.9,-.3,.8),(.14,.70,12,.65,.2,-.7,.4),(.90,.93,10.5,.8,.6,.4,-.2),(.62,.55,13,.6,.4,.9,.2)]);lights()
elif which=='wide':
    size(2000,1250);cam((-6.5,-14,-4.2),(6.2,0,-3.4),27)
    throw([(.40,.60,13,1,.2,.5,.5),(.52,.72,12,1,-.5,-.7,.9),(.60,.66,13,.9,.9,-.3,.8),(.70,.84,12,.9,-.2,.9,1.),(.16,.62,12,.7,.2,-.7,.4),(.82,.60,13,.8,.6,.4,-.2),(.90,.80,11,.8,.3,.7,.5)]);AN=44;lights(1.7)
elif which=='drawer':
    size(2000,600);cam((1.6,-7.2,-4.4),(4.6,0,-7.3),34)
    throw([(.60,.30,7,.8,.2,.5,.5),(.72,.60,6.5,.9,-.5,-.7,.9),(.86,.32,7,.75,.9,-.3,.8),(.18,.4,7,.7,.2,-.7,.4),(.04,.6,6,.8,.5,.4,.1),(.95,.75,6,.8,-.3,.7,.3)]);light('SPOT',(-5,-9,-10),9000,(.55,.75,1),(5,0,-6.5),.4,40,1);light('AREA',(12,-8,0),260,(.3,.3,1),(6,0,-6),4)
elif which=='far':
    [obj(base[q.choices((0,1,2,3),(4,4,3,2))[0]],((i+1)*W,-6.4,j*H),(0,0,math.pi)) for i in range(-8,70) for j in range(-20,TOP)]
    size(2000,600);cam((-7.5,-3.2,-5),(30,-3.2,-3.4),24)
    throw([(.30,.6,6,.8,.2,.5,.5),(.55,.35,8,.8,-.5,-.7,.9),(.72,.7,6,.8,.9,-.3,.8)]);light('SPOT',(-9,-4,-7),1500,(.55,.75,1),(6,-1,-4),.5,60,1);light('AREA',(66,-3.2,-3),2600,(.6,.55,1),(20,-3.2,-3),5);light('AREA',(6,-3.2,7),160,(.2,.3,1),(6,-3.2,-3),3)
elif which=='sky':
    size(2000,600);cam((-3,-10,-1),(9,0,5.2),26);light('SPOT',(-9,-14,-8),20000,(.45,.6,1),(4,0,2),.5,34,1);light('AREA',(14,6,12),3000,(.8,.7,1),(10,-1,3),8);throw([(.3,.35,11,1,.2,.5,.5),(.5,.55,11,.9,-.5,-.7,.9),(.62,.25,12,.8,.9,-.3,.8)])
elif which=='forms':
    size(2000,440);[bpy.data.objects.remove(o) for o in list(S.collection.objects)];obj(mesh('fl',[(-9,-5,0),(9,-5,0),(9,5,0),(-9,5,0)],[(0,1,2,3)],mat('fl',(.01,.02,.08),.35)))
    for k in range(90):o=sheet((q.uniform(-6.5,6.5),q.uniform(-1.9,1.9),.06+k*.012),(-math.pi/2+q.uniform(-.1,.1),q.uniform(-.06,.06),q.uniform(-3.1,3.1)),1.05,q.uniform(.05,.25),q.uniform(-.1,.1))
    cam((0,-5.2,5.4),(0,-.1,0),36);light('SPOT',(-6,-3,5),2600,(.6,.78,1),(0,0,0),.3,60,1);light('AREA',(6,3,3),160,(.3,.25,1),(0,0,0),2)
elif which=='ducts':
    size(2000,440);[bpy.data.objects.remove(o) for o in list(S.collection.objects)];obj(mesh('wl',[(-14,1.6,-5),(14,1.6,-5),(14,1.6,5),(-14,1.6,5)],[(0,1,2,3)],mat('wl',(.06,.08,.2),.6)))
    a=mat('dk',(.5,.56,.72),.28,.85);br=mat('br',(.75,.42,.12),.3,.9)
    def duct(p,r,m=a):
        c=curve(p,r,m,res=24);dg=bpy.context.evaluated_depsgraph_get()
        P=[Vector(x) for x in p];L=[]
        sp=c.data.splines[0].bezier_points;from mathutils import geometry
        for u,v in zip(sp,sp[1:]):L+=geometry.interpolate_bezier(u.co,u.handle_right,v.handle_left,v.co,60)[:-1]
        d=0;last=L[0]
        for i in range(1,len(L)-1):
            d+=(L[i]-last).length;last=L[i]
            if d>r*.34:d=0;bpy.ops.mesh.primitive_torus_add(location=L[i],rotation=(L[i+1]-L[i-1]).to_track_quat('Z','Y').to_euler(),major_radius=r*1.0,minor_radius=r*.055,major_segments=40,minor_segments=6);bpy.context.object.data.materials.append(m);[setattr(z,'use_smooth',True) for z in bpy.context.object.data.polygons]
    duct([(-13,.6,1.0),(-6,.6,1.0),(-3.4,.6,-.9),(1,.6,-.9),(3.5,.6,.9),(13,.6,.9)],.62);duct([(-13,-.6,-1.1),(-7.6,-.6,-1.1),(-5.2,-.6,.6),(-1.4,-.6,.75),(.6,-.6,-2.8)],.5);duct([(2.2,-.5,3),(2.2,-.5,.2),(4.6,-.5,-1.1),(13,-.5,-1.1)],.55);duct([(-2.6,1.1,3),(-2.6,1.1,-3)],.3,br);duct([(6.4,1.1,3),(6.4,1.1,-3)],.3,br);duct([(-9.6,1.1,3),(-9.6,1.1,-3)],.3,br)
    cam((0,-9,.3),(0,0,0),50);light('SPOT',(-7,-7,-4),4200,(.55,.75,1),(-1,0,0),.4,60,1);light('AREA',(8,-5,4),420,(.45,.25,1),(4,0,0),2);light('AREA',(0,-3,5),200,(1,.35,.3),(0,0,0),2)
render(out,S.render.resolution_x,S.render.resolution_y,n,sc)
