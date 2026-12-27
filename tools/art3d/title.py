import sys;TOP=1
exec(open('/tmp/b3d/files.py').read())
[bpy.data.objects.remove(o) for o in list(S.collection.objects)];world((0,0,0),0)
for k,t,w,h in (('two','Jesus\nKills!',1100,1150),('one','Jesus Kills!',1900,760)):
    S.render.resolution_x,S.render.resolution_y=w,h;cam((0,-6,0),(0,0,0),40);a=neon(t,6,.5,.5,.80 if k=='two' else .9,w,h);render(f'/tmp/b3d/title_{k}.png',w,h,48);[bpy.data.objects.remove(o) for o in list(S.collection.objects)]
