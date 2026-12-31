from char import *
import sys, os, time
OUT='/home/claude/art2/prop/'; os.makedirs(OUT,exist_ok=True)
FONT='/home/claude/art/luckiest.ttf'
def ob(o,m,ink=1):
    o.data.materials.clear(); o.data.materials.append(m); o['ink']=ink
    return o
def cyl(r,h,loc,m,rot=(0,0,0),bev=0,seg=48,ink=1,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=seg)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=loc,rotation=rot,vertices=seg)
    o=bpy.context.object
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=5; md.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=abs(p.normal.z)<0.5 or bev>0
    if bev:
        wn=o.modifiers.new('wn','WEIGHTED_NORMAL')
    return ob(o,m,ink)
def bx(sz,loc,m,bev=0.05,rot=(0,0,0),ink=1):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=sz; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=4
    return ob(o,m,ink)
def tor(R,r,loc,m,rot=(0,0,0),ink=1):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=64,minor_segments=20); o=bpy.context.object
    for p in o.data.polygons: p.use_smooth=True
    return ob(o,m,ink)
def fin(name,c,S,elev,az=0,res=(384,384),th=0.02,pad=1.06):
    ink_all(S,th); cam_ortho(Vector(c),S*pad,elev,az); s=bpy.context.scene; s.render.resolution_x,s.render.resolution_y=res; render(OUT+name+'.png'); print('OK',name,flush=True)
def st(): reset((384,384),24); lights()
W1=(0.62,0.31,0.1); W2=(0.42,0.18,0.05)
