from char import *
import json, random, sys, time, os
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT='/home/claude/art2/bg/'; os.makedirs(OUT,exist_ok=True)
NP='nature_pack/'
CACHE={}
def inst(path,loc,h=None,rz=0,k=None,sat=1.35,val=1.5,cols=None,ink=1.0,sx=(1,1,1),sm=0):
    """trae un modelo (una sola vez), lo apoya en loc y lo escala a la altura h"""
    if path not in CACHE:
        ob=add(G+path+'.glb'); a=arm(ob)
        fol=any(k in path for k in ('Tree','Willow','Bush','Rock','Cloud','Mushroom','Lettuce','Cactus','Orange'))
        for m in meshes(ob):
            if fol: weld(m,0.001)
            smooth(m,1 if fol and 'Rock' not in path else 0) if fol else None
            tweak(m,sat,val*(1.25 if fol else 1))
        ms=meshes(ob); bpy.context.view_layer.update(); mn,mx=bbox(ob); P=bpy.data.objects.new('m_'+path,None); bpy.context.collection.objects.link(P)
        for o in ob:
            if o.parent is None: o.parent=P
        for o in ms: o.location  # noqa
        CACHE[path]=(P,mn,mx,ob); P.location=(0,0,-500)
    P,mn,mx,ob=CACHE[path]
    hh=(mx.z-mn.z); kk=k if k else h/hh; Q=bpy.data.objects.new('i',None); bpy.context.collection.objects.link(Q)
    for o in ob:
        if o.type=='MESH':
            c=o.copy(); bpy.context.collection.objects.link(c); mw=P.matrix_world.inverted()@o.matrix_world; c.parent=Q; c.matrix_parent_inverse=Matrix(); c.matrix_basis=Matrix.Translation(Vector((-(mn.x+mx.x)/2,-(mn.y+mx.y)/2,-mn.z)))@mw
            c.modifiers.clear() if False else None
            c['ink']=ink; c['sc']=kk; c['toink']=1
    Q.scale=(kk*sx[0],kk*sx[1],kk*sx[2]); Q.location=loc; Q.rotation_euler=(0,0,math.radians(rz)); return Q
def box(name,x0,x1,y0,y1,z0,z1,top,side,bev=0.12,rough=0.9):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); bpy.ops.object.transform_apply(scale=True)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3
    o.data.materials.append(mat(name+'_t',top,rough)); o.data.materials.append(mat(name+'_s',side,rough))
    for p in o.data.polygons: p.material_index=0 if p.normal.z>0.5 else 1
    return o
def land(name,pts,z0,z1,top,side,wob=0.0,seed=1):
    """isla con borde irregular"""
    import bmesh
    random.seed(seed); me=bpy.data.meshes.new(name); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); bm=bmesh.new()
    P=[]; n=len(pts)
    for i in range(n):
        a=Vector(pts[i]); b=Vector(pts[(i+1)%n]); L=(b-a).length; k=max(1,int(L/0.7))
        for j in range(k):
            p=a.lerp(b,j/k); P.append((p.x+random.uniform(-wob,wob),p.y+random.uniform(-wob,wob)))
    t=[bm.verts.new((x,y,z1)) for x,y in P]; m=[bm.verts.new((x*1.0,y,z1-0.16)) for x,y in P]; b=[bm.verts.new((x,y,z0)) for x,y in P]
    f=bm.faces.new(t); f.material_index=0
    N=len(P)
    for i in range(N):
        q=bm.faces.new((t[i],m[i],m[(i+1)%N],t[(i+1)%N])); q.material_index=0
        q=bm.faces.new((m[i],b[i],b[(i+1)%N],m[(i+1)%N])); q.material_index=1
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o.data.materials.append(mat(name+'_t',top,0.9)); o.data.materials.append(mat(name+'_s',side,0.95)); return o
def noisy(m,c1,c2,scale=0.5,detail=2):
    """mezcla suave de dos tonos, como pintado"""
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail
    r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=0.42; r.color_ramp.elements[1].position=0.58; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1)
    tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
def sky(c0,c1,c2=None,k=1.0):
    """cielo en degradé (sólo lo ve la cámara) + luz ambiente"""
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputWorld'); mix=nt.nodes.new('ShaderNodeMixShader'); lp=nt.nodes.new('ShaderNodeLightPath'); b1=nt.nodes.new('ShaderNodeBackground'); b2=nt.nodes.new('ShaderNodeBackground')
    tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].color=(*c0,1); r.color_ramp.elements[0].position=0.0; r.color_ramp.elements[1].color=(*c1,1); r.color_ramp.elements[1].position=0.45
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],r.inputs[0]); nt.links.new(r.outputs[0],b2.inputs[0]); b2.inputs[1].default_value=1
    b1.inputs[0].default_value=(*(c2 or (0.6,0.68,0.95)),1); b1.inputs[1].default_value=k
    nt.links.new(lp.outputs['Is Camera Ray'],mix.inputs[0]); nt.links.new(b1.outputs[0],mix.inputs[1]); nt.links.new(b2.outputs[0],mix.inputs[2]); nt.links.new(mix.outputs[0],out.inputs[0])
def cam(loc,look,fov,portrait):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL' if portrait else 'HORIZONTAL'; c.angle=math.radians(fov); c.clip_end=600; bpy.context.scene.camera=o; return o
def proj(p):
    s=bpy.context.scene; c=s.camera; bpy.context.view_layer.update(); a=w2c(s,c,Vector(p)); b=w2c(s,c,Vector(p)+Vector((0,0,1))); 
    return [round(a.x,4),round(1-a.y,4),round(abs(b.y-a.y),4)]   # u, v, alto de 1 unidad / alto de la imagen
def hill(x,y,r,h,col,name):
    o=ball((x,y,-0.6),r,mat(name,col,0.95),(1,0.7,h/r)); o['noink']=0; o['ink']=0; o['toink']=1; o['sc']=1; return o
def cloud(x,y,z,s,i=1):
    return inst('platformer_game_pack/Cloud_%d'%i,(x,y,z),k=s,val=1.4,sat=0.6,ink=0.6)
def inkscene(th):
    for m in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        if m.get('noink')==1 or not m.get('toink'): continue
        if m.location.z<-400: continue
        sc=sum(abs(x) for x in m.matrix_world.to_scale())/3; 
        if sc>0: 
            m.data=m.data.copy() if False else m.data; outline(m,th/sc*(m.get('ink') or 1))
def scatter(fn,n,x,y,avoid,seed=1,gap=0.5):
    random.seed(seed); pts=[]; t=0
    while len(pts)<n and t<n*40:
        t+=1; p=(random.uniform(*x),random.uniform(*y))
        if any(a[0]<p[0]<a[1] and a[2]<p[1]<a[3] for a in avoid): continue
        if any((p[0]-q[0])**2+(p[1]-q[1])**2<gap*gap for q in pts): continue
        pts.append(p); fn(p[0],p[1],random.random())
def start(port,samples=18):
    CACHE.clear(); return reset((900,1600) if port else (1600,900),samples,False)
def done(name,port,pts,th=0.035):
    inkscene(th); J=json.load(open(OUT+'scenes.json')) if os.path.exists(OUT+'scenes.json') else {}
    J.setdefault(name,{})['P' if port else 'L']={k:([proj(q) for q in v] if isinstance(v[0],(list,tuple)) else proj(v)) for k,v in pts.items()}
    json.dump(J,open(OUT+'scenes.json','w')); render(OUT+name+('_p' if port else '_l')+'.png')
GR1=(0.07,0.36,0.035); GR2=(0.13,0.47,0.055); DIRT=(0.36,0.17,0.07); WAT=(0.03,0.36,0.75)
def day():
    sky((0.62,0.86,1),(0.1,0.42,0.95),(0.62,0.7,1.0),0.7); sun((42,-18,-32),3.0,(1,0.93,0.8),0.05)
def grass_bits(n,x,y,avoid,seed,k=1.0):
    ks=[('Grass_Short',0.32),('Grass_2',0.4),('Flowers',0.34),('Grass_Short',0.28),('Plant_1',0.4)]
    def f(px,py,r):
        q=ks[int(r*len(ks))]; inst(NP+q[0],(px,py,0),h=q[1]*k,rz=r*360,ink=0.35)
    scatter(f,n,x,y,avoid,seed,0.6)
def tree(kind,x,y,h,rz=0): inst(NP+kind,(x,y,0),h=h,rz=rz,ink=1.0,sm=0)
def dock(x,y0,y1,w=1.5,z=0.02):
    n=int((y1-y0)/0.32)
    for i in range(n):
        o=box('plank%d'%(i%3),x-w/2,x+w/2,y0+i*0.32,y0+i*0.32+0.27,z,z+0.1,[(0.62,0.33,0.12),(0.55,0.28,0.1),(0.68,0.38,0.15)][i%3],(0.35,0.17,0.06),0.03); o['toink']=1; o['ink']=0.6
    for sx in (-1,1):
        for y in (y0+0.1,y1-0.1):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.1,depth=1.1,location=(x+sx*w/2,y,0.12)); o=bpy.context.object; o.data.materials.append(mat('post',(0.42,0.2,0.07),0.8)); o['toink']=1; o['ink']=0.6
def village(port,yy=9):
    H=[('House_1',-7.5,13,5.2,24),('House_3',7.6,13.5,5.4,-22),('House_4',-13,16,6,30),('House_2',13.5,16,5.6,-30),('Bell_Tower',2.2,19,8,0)] if not port else [('House_1',-4.2,13,5.4,22),('House_3',4.4,13.5,5.4,-22),('Bell_Tower',0.3,19,9,0)]
    for n,x,y,h,r in H: inst('medieval_village_pack/'+n,(x,y,0),h=h,rz=r)
def ground(name='g',c1=GR1,c2=GR2):
    n=land(name,[(-60,-20),(60,-20),(60,60),(-60,60)],-1,0,c1,DIRT,0,2); noisy(n.data.materials[0],c1,c2,0.3); return n
def path(pts,w,col=(0.62,0.42,0.2)):
    """camino de tierra"""
    o=land('path',pts,-0.5,0.02,col,col,0.12,7); noisy(o.data.materials[0],(0.55,0.36,0.17),(0.66,0.46,0.24),0.8); return o
def hills(port):
    hill(-22,46,20,9,(0.13,0.42,0.2),'h1'); hill(7,52,26,8,(0.1,0.36,0.25),'h2'); hill(30,46,20,11,(0.12,0.4,0.2),'h3')
def clouds(port):
    for x,y,z,sc,i in (((-16,40,13,1.5,1),(3,44,15.5,1.6,2),(19,40,12,1.4,3)) if not port else ((-5,38,18,1.3,1),(5,40,22,1.5,2),(-2,42,26,1.2,3))): cloud(x,y,z,sc,i)
