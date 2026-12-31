from lib import *
import re
def mat(name,col,rough=0.35,emit=0):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; m['tw']=1
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    return m
def ball(loc,r,m,scale=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=r,location=loc); o=bpy.context.object; o.scale=scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    o['noink']=0; return o
def bone_parent(o,a,bone):
    mw=o.matrix_world.copy(); o.parent=a; o.parent_type='BONE'; o.parent_bone=bone; bpy.context.view_layer.update(); o.matrix_world=mw; bpy.context.view_layer.update()
def mat_center(objs,names):
    """centros (mundo, pose de reposo) de las caras con ese material, izq/der por x"""
    dg=bpy.context.evaluated_depsgraph_get(); L=[];R=[]
    for o in meshes(objs):
        e=o.evaluated_get(dg); me=e.to_mesh(); idx=[i for i,m in enumerate(o.data.materials) if m and m.name.split('.')[0] in names]
        for p in me.polygons:
            if p.material_index in idx:
                w=e.matrix_world@p.center; (L if w.x>0 else R).append((w,p.area,(e.matrix_world.to_3x3()@p.normal).normalized()))
        e.to_mesh_clear()
    out=[]
    for S in (L,R):
        if S:
            A=sum(x[1] for x in S); c=sum((x[0]*x[1] for x in S),Vector())/A; n=sum((x[2]*x[1] for x in S),Vector()).normalized(); out.append((c,n))
    return out
def cartoon_eyes(a,bone,pos,r,look=Vector((0,-1,0)),white=(1,1,1),pup=0.6,sz=(1,1,1.25)):
    for c,n in pos:
        w=ball(c,r,mat('EyeW',white,0.2),sz); d=(n*0.45+look*0.75).normalized()
        p=ball(c+d*r*0.62,r*pup,mat('EyeB',(0.01,0.01,0.02),0.15),(1,1,1.2)); h=ball(c+d*r*1.12+Vector((0,0,r*0.35)),r*0.2,mat('EyeH',(1,1,1),0.1,1.5))
        w['ink']=0.6
        for o in (w,p,h): bone_parent(o,a,bone)
        p['noink']=1; h['noink']=1
def finish(ob,az=-40,th=0.02,elev=10,pad=1.12,res=None,fixed=None,sub=1,ground=True):
    allo=[o for o in bpy.context.scene.objects if o.type=='MESH']
    P=bpy.data.objects.new('P',None); bpy.context.collection.objects.link(P)
    for o in bpy.context.scene.objects:
        if o.parent is None and o is not P and o.type in('MESH','ARMATURE','EMPTY'): o.parent=P
    P.rotation_euler=(0,0,math.radians(90+az)); bpy.context.view_layer.update()
    return P
def ink_all(H,th):
    for m in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        if m.get('noink')==1: continue
        sc=sum(m.matrix_world.to_scale())/3; outline(m,H*th/sc*0.5*(m.get('ink') or 1))

def freeze(a):
    """congela la pose actual (saca la animación) para poder retocar huesos"""
    M={b.name:b.matrix_basis.copy() for b in a.pose.bones}
    a.animation_data_clear()
    for b in a.pose.bones: b.matrix_basis=M[b.name]
    bpy.context.view_layer.update()
def surf(ob,y,z):
    """puntos de la superficie (los dos costados) a esa altura y largo, en reposo"""
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get(); best=[]
    for sgn in (1,-1):
        hit=None
        for o in meshes(ob):
            e=o.evaluated_get(dg); inv=e.matrix_world.inverted(); org=inv@Vector((sgn*50,y,z)); d=(inv.to_3x3()@Vector((-sgn,0,0))).normalized()
            r=e.ray_cast(org,d)
            if r[0]:
                w=e.matrix_world@r[1]; n=(e.matrix_world.to_3x3()@r[2]).normalized()
                if hit is None or w.x*sgn>hit[0].x*sgn: hit=(w,n)
        if hit: best.append(hit)
    return best
