import bpy, math, os, sys
from mathutils import Vector, Euler, Matrix
G='/home/claude/src3d/quaternius-showcase/public/glb/'
F='/home/claude/src3d/FreeAssetsByKenneyNLandQuaternius/FreeModels by Quaternius[Patreon]/Characters and Animals/'
FARM=F+'Farm Animals Animated  - Jun 2018/Blends/'
INK=(0.012,0.008,0.03,1)
def reset(res=(420,420), samples=24, transparent=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples
    s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=12
    s.render.resolution_x,s.render.resolution_y=res; s.render.film_transparent=transparent
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    s.render.threads_mode='FIXED'; s.render.threads=2
    return s
def world(col=(0.55,0.6,0.85),k=0.75):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=k
def sun(rot,k,col=(1,1,1),ang=0.12):
    l=bpy.data.lights.new('s','SUN'); l.energy=k; l.color=col; l.angle=ang
    o=bpy.data.objects.new('s',l); o.rotation_euler=Euler([math.radians(a) for a in rot]); bpy.context.collection.objects.link(o); return o
def lights():
    world(); sun((48,-12,-38),3.1,(1,0.95,0.86)); sun((60,0,140),1.6,(0.62,0.72,1.0))
def cam_ortho(target,scale,elev=12,az=0,dist=30):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=scale; c.clip_end=500
    o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o)
    e=math.radians(elev); a=math.radians(az)
    d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist
    o.location=Vector(target)+d; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def ink_mat():
    m=bpy.data.materials.get('INK')
    if m: return m
    m=bpy.data.materials.new('INK'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); L=m.node_tree.links
    out=n.new('ShaderNodeOutputMaterial'); mix=n.new('ShaderNodeMixShader'); tr=n.new('ShaderNodeBsdfTransparent'); em=n.new('ShaderNodeEmission'); g=n.new('ShaderNodeNewGeometry'); lp=n.new('ShaderNodeLightPath')
    em.inputs[0].default_value=INK
    # visible sólo a la cámara y con la cara de atrás
    mul=n.new('ShaderNodeMath'); mul.operation='MULTIPLY'; inv=n.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1
    L.new(g.outputs['Backfacing'],inv.inputs[1]); L.new(inv.outputs[0],mul.inputs[0]); L.new(lp.outputs['Is Camera Ray'],mul.inputs[1])
    L.new(mul.outputs[0],mix.inputs[0]); L.new(tr.outputs[0],mix.inputs[1]); L.new(em.outputs[0],mix.inputs[2]); L.new(mix.outputs[0],out.inputs[0]); return m
def outline(o,th):
    if o.type!='MESH': return
    me=ink_mat(); 
    if 'INK' not in [m.name for m in o.data.materials if m]: o.data.materials.append(me)
    md=o.modifiers.new('ink','SOLIDIFY'); md.thickness=th; md.offset=1; md.use_flip_normals=True; md.use_rim=False; md.material_offset=99
    try: md.use_quality_normals=True
    except: pass
def tweak(o,sat=1.15,val=1.1,rough=0.55):
    import colorsys
    for m in o.data.materials:
        if not m or m.name=='INK' or m.get('tw'): continue
        m['tw']=1; m.use_nodes=True
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED':
                n.inputs['Roughness'].default_value=rough; n.inputs['Metallic'].default_value=0
                if 'Specular IOR Level' in n.inputs: n.inputs['Specular IOR Level'].default_value=0.35
                if not n.inputs['Base Color'].is_linked:
                    r,g,b,a=n.inputs['Base Color'].default_value; h,s,v=colorsys.rgb_to_hsv(r,g,b); s=min(1,s*sat); v=min(1,v*val); n.inputs['Base Color'].default_value=(*colorsys.hsv_to_rgb(h,s,v),1)
def setcol(name,col):
    for m in bpy.data.materials:
        if m.name==name or (m.name.split('.')[0]==name and '.' not in name and name!='Material'):
            m.use_nodes=True
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED':
                    for l in list(n.inputs['Base Color'].links): m.node_tree.links.remove(l)
                    n.inputs['Base Color'].default_value=(*col,1)
def smooth(o,sub=1):
    for p in o.data.polygons: p.use_smooth=True
    if sub:
        md=o.modifiers.new('sub','SUBSURF'); md.levels=sub; md.render_levels=sub
def weld(o,d=0.0005):
    md=o.modifiers.new('weld','WELD'); md.merge_threshold=d
def add(path):
    before=set(bpy.data.objects)
    if path.endswith('.glb'): bpy.ops.import_scene.gltf(filepath=path)
    elif path.endswith('.fbx'): bpy.ops.import_scene.fbx(filepath=path)
    else:
        with bpy.data.libraries.load(path) as (a,b): b.objects=a.objects; b.actions=a.actions
        for o in b.objects:
            if o and o.type in('MESH','ARMATURE'): bpy.context.collection.objects.link(o)
    new=[o for o in bpy.data.objects if o not in before]
    for o in list(new):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o,do_unlink=True); new.remove(o)
    return new
def arm(objs): return next((o for o in objs if o.type=='ARMATURE'),None)
def meshes(objs): return [o for o in objs if o.type=='MESH']
def act(a,name,frame):
    ac=next((x for x in bpy.data.actions if x.name.split('|')[-1]==name or x.name==name),None)
    if not ac: print('NO ACT',name,[x.name for x in bpy.data.actions]); return None
    a.animation_data_create(); a.animation_data.action=ac
    try:
        if ac.slots: a.animation_data.action_slot=ac.slots[0]
    except Exception as e: pass
    f0,f1=ac.frame_range; f=f0+(f1-f0)*frame; bpy.context.scene.frame_set(int(f),subframe=f-int(f)); return ac
def bbox(objs):
    dg=bpy.context.evaluated_depsgraph_get(); mn=Vector((1e9,)*3); mx=Vector((-1e9,)*3)
    for o in meshes(objs):
        e=o.evaluated_get(dg); me=e.to_mesh()
        for v in me.vertices:
            w=e.matrix_world@v.co
            for i in range(3): mn[i]=min(mn[i],w[i]); mx[i]=max(mx[i],w[i])
        e.to_mesh_clear()
    return mn,mx
def parent(objs,name='P'):
    p=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(p)
    for o in objs:
        if o.parent is None and o is not p: o.parent=p
    return p
def render(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
