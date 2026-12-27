import bpy,math,random,sys,time
from mathutils import Vector,Matrix
S=bpy.context.scene
def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global S;S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;return S
def world(c,s):
    b=S.world.node_tree.nodes.get('Background');b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def mat(name,c=(.5,.5,.5),rough=.5,metal=0,emit=None,es=0,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if emit:b.inputs['Emission Color'].default_value=(*emit,1);b.inputs['Emission Strength'].default_value=es
    return m
def nd(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items():setattr(n,a,v)
    return n
def lk(m,a,b):m.node_tree.links.new(a,b)
def mesh(name,v,fa,m=None,mi=None):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],fa);me.update()
    for q in (m if isinstance(m,(list,tuple)) else [m] if m else []):me.materials.append(q)
    if mi:
        for p,i in zip(me.polygons,mi):p.material_index=i
    return me
def obj(me,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),name=None):
    o=bpy.data.objects.new(name or me.name,me);o.location=loc;o.rotation_euler=rot;o.scale=sc;S.collection.objects.link(o);return o
def boxv(x0,x1,y0,y1,z0,z1):
    return [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def boxes(name,bs,mats):
    """bs: list of (x0,x1,y0,y1,z0,z1,mat index)"""
    v=[];fa=[];mi=[]
    for b in bs:
        a,c=boxv(*b[:6]);n=len(v);v+=a;fa+=[tuple(i+n for i in q) for q in c];mi+=[b[6] if len(b)>6 else 0]*6
    return mesh(name,v,fa,mats,mi)
def bevel(o,w=.02,s=2):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE';return o
def cam(loc,look,lens=35,roll=0,shift=(0,0),sensor=36):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=loc;d=Vector(look)-Vector(loc);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('-Z','Y')@Matrix.Rotation(roll,4,'Z').to_quaternion();c.lens=lens;c.shift_x,c.shift_y=shift;c.clip_end=5000;S.camera=o;return o
def light(t,loc,e,c=(1,1,1),look=None,size=1,angle=60,blend=.5):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc
    if t=='AREA':l.size=size
    elif t=='SPOT':l.spot_size=math.radians(angle);l.spot_blend=blend;l.shadow_soft_size=size
    elif t=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if look is not None:o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def curve(pts,r,m,cyclic=False,res=8,name='cv'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.resolution_u=res;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    s.use_cyclic_u=cyclic;c.materials.append(m);return obj(c)
def text(t,font,size,m,loc,rot=(math.pi/2,0,0),ex=.05,bv=.02,align='CENTER',sp=1.,off=0):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(f'/tmp/b3d/fonts/{font}.ttf');c.size=size;c.extrude=ex;c.bevel_depth=bv;c.bevel_resolution=3;c.align_x=align;c.space_character=sp;c.offset=off;c.materials.append(m);return obj(c,loc,rot)
def render(path,w,h,samples=48,scale=1):
    r=S.render;r.resolution_x=int(w*scale);r.resolution_y=int(h*scale);r.resolution_percentage=100;r.filepath=path;S.cycles.samples=samples;t=time.time();bpy.ops.render.render(write_still=True);print('done',path,round(time.time()-t,1),flush=True)
def haze(d,c=(1,1,1),box=((-50,50),(-50,50),(-50,50)),an=.4):
    m=bpy.data.materials.new('hz');m.use_nodes=True;n=m.node_tree;n.nodes.clear();v=n.nodes.new('ShaderNodeVolumePrincipled');v.inputs['Density'].default_value=d;v.inputs['Color'].default_value=(*c,1);v.inputs['Anisotropy'].default_value=an;o=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(v.outputs[0],o.inputs['Volume']);a,b=boxv(*box[0],*box[1],*box[2]);return obj(mesh('hz',a,b,m))
