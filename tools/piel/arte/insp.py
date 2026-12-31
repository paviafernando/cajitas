from cast import *
reset((300,300),8); ob=add(FARM+'Pig.blend'); a=arm(ob); print('HUESOS',[b.name for b in a.data.bones]); print('ACC',[x.name for x in bpy.data.actions]); print(bbox(ob), [m.name for o in meshes(ob) for m in o.data.materials])
