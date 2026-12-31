from char import *
import json, random, sys, time, os
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT='/home/claude/art/bg/'; os.makedirs(OUT,exist_ok=True)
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
def rio(port):
    s=start(port); day(); Y0,Y1=-2.4,3.2
    n=land('near',[(-30,-14),(30,-14),(30,Y0),(-30,Y0)],-1.2,0,GR1,DIRT,0.16,2); noisy(n.data.materials[0],GR1,GR2,0.35)
    f=land('far',[(-34,Y1),(34,Y1),(34,40),(-34,40)],-1.2,0,GR1,DIRT,0.16,3); noisy(f.data.materials[0],GR1,GR2,0.3)
    w=box('water',-40,40,Y0-1,Y1+1,-1.3,-0.42,WAT,WAT,0,0.25); noisy(w.data.materials[0],(0.02,0.33,0.78),(0.05,0.47,0.88),0.5,1)
    ax,bx=(-0.9,0.9) if port else (-1.6,1.8)
    dock(ax,Y0-0.9,Y0+0.55); dock(bx,Y1-0.55,Y1+0.9)
    if port:
        A=[(-2.2+i*1.47,-4.1,0) for i in range(4)]+[(-2.2+i*1.47,-5.5,0) for i in range(4)]; B=[(-2.7+i*1.75,4.75,0) for i in range(4)]+[(-2.7+i*1.75,6.4,0) for i in range(4)]
        cam((0,-15.5,14.2),(0,1.2,0.35),50,True)
        av=[(-3.4,3.4,-6.2,-3),(-4,4,4,7)]
        tree('Willow_2',-4.5,9.5,5.2); tree('CommonTree_2',4.6,10,4.6,40); tree('PineTree_3',-1.4,12.5,5.4); tree('PineTree_1',1.6,13.5,5); inst('medieval_village_pack/Mill',(0.2,17,0),h=7,rz=-20); tree('CommonTree_1',-4.2,14,5); tree('CommonTree_4',5,15,5)
        tree('Bush_1',-4.0,-7.6,1.3); inst(NP+'BushBerries_1',(3.9,-7.7,0),h=1.2)
        inst(NP+'Rock_Moss_2',(3.3,0.2,-0.6),h=0.9); inst(NP+'Rock_4',(-3.4,1.6,-0.6),h=0.8); inst(NP+'Lilypad',(-2.8,-1.2,-0.41),k=0.7); inst(NP+'Lilypad',(3.1,2.2,-0.41),k=0.55)
        grass_bits(26,(-5,5),(-9,-2.9),av+[(ax-1,ax+1,-4,-2)],4); grass_bits(22,(-6,6),(3.8,11),av+[(bx-1,bx+1,3,5)],5)
        for x,y,z,sc,i in ((-4,34,12,1.2,1),(5,36,14.5,1.4,2)): cloud(x,y,z,sc,i)
        hill(-8,38,14,7,(0.22,0.6,0.35),'h1'); hill(9,42,16,9,(0.18,0.52,0.4),'h2')
    else:
        A=[(-7.4+i*1.72,-4.35,0) for i in range(8)]; B=[(-6.6+i*1.9,4.9,0) for i in range(8)]
        A=[(-5.7+i*1.63,-4.3,0) for i in range(8)]; B=[(-6.1+i*1.8,4.7,0) for i in range(8)]
        cam((0,-18.5,8.2),(0,3.0,1.5),46,False)
        av=[(-7,7,-5.2,-3),(-8,8,4,6)]
        for a in (('Willow_2',-9.2,8,5.4),('CommonTree_2',-12.5,11,5.2),('PineTree_3',-6.4,11.5,5),('PineTree_1',-4.4,13.5,5.4),('CommonTree_1',9.6,8.6,5),('PineTree_2',12.6,12,6),('CommonTree_4',7,12.5,4.8),('PineTree_4',1.8,15,5),('Willow_1',15.5,9,5.6),('CommonTree_3',-16.5,9,5.5)): tree(*a)
        inst('medieval_village_pack/Mill',(-1.5,19,0),h=7.6,rz=-24); inst('medieval_village_pack/House_2',(4.4,18.5,0),h=5,rz=20)
        tree('Bush_1',-8.6,-5.4,1.4); inst(NP+'BushBerries_1',(8.4,-5.2,0),h=1.3); inst(NP+'WoodLog_Moss',(9.6,-3.4,0),h=0.6,rz=70)
        inst(NP+'Rock_Moss_2',(6.8,0.4,-0.6),h=1); inst(NP+'Rock_4',(-7.4,1.4,-0.6),h=0.9); inst(NP+'Rock_Moss_5',(10.4,2,-0.6),h=0.8); inst(NP+'Lilypad',(-5.4,-1.2,-0.41),k=0.7); inst(NP+'Lilypad',(8,2.3,-0.41),k=0.6); inst(NP+'Lilypad',(-9,0,-0.41),k=0.8)
        grass_bits(34,(-11,11),(-7,-2.9),av+[(ax-1,ax+1,-4,-2)],4); grass_bits(34,(-13,13),(3.8,11),av+[(bx-1,bx+1,3,5)],5)
        for x,y,z,sc,i in ((-16,40,14,1.5,1),(3,44,16.5,1.6,2),(19,40,13,1.4,3)): cloud(x,y,z,sc,i)
        hill(-20,44,18,8,(0.22,0.6,0.35),'h1'); hill(6,50,24,7,(0.18,0.52,0.42),'h2'); hill(28,44,18,10,(0.2,0.56,0.36),'h3')
    done('rio',port,{'A':A,'B':B,'ra':(ax,Y0+1.35,-0.36),'rb':(bx,Y1-1.35,-0.36),'da':(ax,Y0+0.2,0.1),'db':(bx,Y1-0.2,0.1),'w0':(-3.2 if port else -9,Y0+0.6,-0.42),'w1':(3.2 if port else 9,Y1-0.6,-0.42)})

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
def baldes(port):
    start(port); day(); ground(); hills(port); clouds(port); village(port)
    path([(-2.2,-20),(2.2,-20),(3.4,-3),(2.6,4),(1.6,20),(-1.6,20),(-2.6,4),(-3.4,-3)],0)
    if port:
        cam((0,-13.5,6.4),(0,1.2,2.3),58,True); inst('medieval_village_pack/Well',(0.0,5.2,0),h=4.2,rz=-28)
        T=[(-2.5,0,0),(0.0,-0.3,0),(2.4,0,0)]; tree('CommonTree_2',-5.2,8,5); tree('CommonTree_1',5.4,8.4,5); inst('medieval_village_pack/Barrel',(3.6,4.2,0),h=1.5); inst('medieval_village_pack/Cart',(-3.6,5.2,0),h=1.7,rz=30)
        hu=(2.7,-3.2,0); grass_bits(30,(-5,5),(-6,8),[(-3.6,3.6,-20,20)],3)
    else:
        cam((0,-15.5,5.6),(0,1.4,2.2),44,False); inst('medieval_village_pack/Well',(-0.4,6.2,0),h=4.4,rz=-28)
        T=[(-3.6,0,0),(0,-0.3,0),(3.4,0,0)]; tree('CommonTree_2',-10.4,6,5.2); tree('CommonTree_1',10.6,6.4,5.2); inst('medieval_village_pack/Barrel',(4.8,5,0),h=1.5); inst('medieval_village_pack/Barrel',(5.9,5.6,0),h=1.5); inst('medieval_village_pack/Cart',(-5.4,5.6,0),h=1.8,rz=30); inst('medieval_village_pack/MarketStand_1',(9.2,9.6,0),h=3,rz=-20)
        hu=(6.4,-1.2,0); grass_bits(44,(-13,13),(-4,9),[(-3.6,3.6,-20,20)],3)
    done('baldes',port,{'T':T,'hu':hu})
def ranas(port):
    start(port); day(); hills(port); clouds(port)
    f=land('far',[(-34,5.2),(34,5.2),(34,60),(-34,60)],-1.2,0,GR1,DIRT,0.2,3); noisy(f.data.materials[0],GR1,GR2,0.3)
    n=land('near',[(-34,-20),(34,-20),(34,-5.6),(-34,-5.6)],-1.2,0,GR1,DIRT,0.2,5); noisy(n.data.materials[0],GR1,GR2,0.3)
    w=box('water',-50,50,-8,8,-1.3,-0.42,WAT,WAT,0,0.18); noisy(w.data.materials[0],(0.02,0.3,0.5),(0.04,0.44,0.6),0.35,1)
    if port:
        cam((0,-15,14),(0,0.4,0.4),54,True)
        T=[(-3.0+i*0.75,-4.5+i*1.12,-0.4) for i in range(9)]
        tree('Willow_3',-4.6,9,6); tree('Willow_1',4.8,10,6); tree('CommonTree_3',0.5,13,5); 
        for x,y,k in ((3.2,-3.6,0.9),(-3.3,3.2,0.8),(3.6,-1.2,0.6)): inst(NP+'Lilypad',(x,y,-0.41),k=k)
        for x,y in ((-3.6,5.2),(3.4,5.4),(4.2,-6),(-4,-6)): inst(NP+'Plant_3',(x,y,-0.1),h=1.1)
        inst(NP+'Rock_Moss_3',(-3.6,0.8,-0.6),h=1); grass_bits(20,(-5,5),(6,12),[],3); grass_bits(10,(-5,5),(-9,-6.2),[],4)
    else:
        cam((0,-17,8.8),(0,1.6,0.9),45,False)
        T=[(-6.4+i*1.6,-0.4,-0.4) for i in range(9)]
        for a in (('Willow_3',-10.5,9,6.2),('Willow_1',10.8,9.4,6.2),('CommonTree_3',-4.5,13,5.2),('PineTree_2',3.4,13.5,6),('CommonTree_2',-15.5,12,6),('PineTree_1',7,15,5.6),('CommonTree_1',16.4,12,6)): tree(*a)
        for x,y,k in ((-7.6,-3.4,0.9),(6.6,3.2,0.8),(8.4,-3.2,1),(-9.4,2.6,0.8),(-2.4,3.6,0.6)): inst(NP+'Lilypad',(x,y,-0.41),k=k)
        for x,y in ((-8.6,5.2),(-7.8,5.6),(6,5.6),(9.6,5.2),(9.2,-5.9),(-9.4,-5.9)): inst(NP+'Plant_3',(x,y,-0.1),h=1.2)
        inst(NP+'Rock_Moss_3',(2.2,3.6,-0.6),h=1); inst(NP+'WoodLog_Moss',(-6,6.6,0),h=0.8,rz=60); grass_bits(34,(-13,13),(6,12),[],3); grass_bits(20,(-10,10),(-8,-6.2),[],4)
    done('ranas',port,{'T':T})
def puente(port):
    start(port); sky((0.10,0.10,0.34),(0.015,0.02,0.10),(0.25,0.32,0.75),0.42); sun((38,20,28),1.5,(0.55,0.68,1.0),0.05)
    g1,g2=(0.045,0.2,0.09),(0.07,0.27,0.12)
    if port:
        a=land('na',[(-14,-16),(9,-16),(6,-7),(1.9,-3.6),(-3,-3.4),(-14,-3)],-14,0,g1,(0.17,0.11,0.13),0.25,2); b=land('nb',[(-3,4.3),(2.6,4.2),(14,3.4),(20,30),(-22,30),(-14,6)],-14,0,g1,(0.17,0.11,0.13),0.25,4)
        p0,p1=Vector((-0.7,-4.0,0)),Vector((0.8,4.7,0)); cam((0,-15,13.4),(0,1.2,0.6),54,True)
        A=[(-3.0+i*1.2,-5.6,0) for i in range(5)]; A=[(-2.6,-4.6,0),(-1.2,-5.7,0),(0.5,-5.9,0),(2.1,-5.6,0),(-2.6,-6.6,0)]; B=[(-2.2,5.8,0),(-0.4,6.6,0),(2.6,5.7,0),(1.7,7.2,0),(-1.6,7.6,0)]
        for q in (('PineTree_3',-4.4,9.5,6),('PineTree_1',4.6,9.8,6.4),('PineTree_2',-1.2,12.5,6),('PineTree_4',2,13,6.6),('PineTree_1',-5,14,7),('PineTree_3',5.4,14,7)): tree(*q)
        inst(NP+'Rock_2',(3.4,-7.6,0),h=1.1); inst(NP+'TreeStump',(-3.8,-8.2,0),h=0.8); grass_bits(16,(-4.5,4.5),(-10,-7.2),[],3); grass_bits(18,(-6,6),(5,11),[(-3,3,4,8.4)],6)
    else:
        a=land('na',[(-34,-16),(-4,-16),(-4.4,-6),(-3.6,2),(-4.6,7),(-34,9)],-16,0,g1,(0.17,0.11,0.13),0.3,2); b=land('nb',[(4.6,-16),(34,-16),(34,40),(3,40),(4.4,8),(3.6,1)],-16,0,g1,(0.17,0.11,0.13),0.3,4); c=land('nc',[(-34,16),(3.5,16),(3.5,60),(-34,60)],-16,-0.5,g1,(0.13,0.09,0.12),0.3,8)
        p0,p1=Vector((-4.3,-0.6,0)),Vector((4.3,-0.2,0)); cam((0,-17.5,6.4),(0,2.0,2.5),46,False)
        A=[(-5.2,-2.2,0),(-6.7,-0.4,0),(-7.3,-2.6,0),(-8.4,-0.6,0),(-9.2,-2.6,0)]; B=[(5.4,-2.0,0),(6.6,0,0),(7.4,-2.2,0),(8.6,-0.2,0),(9.4,-2.4,0)]
        for q in (('PineTree_3',-10.6,3.4,5.6),('PineTree_1',-8,5.6,6),('PineTree_2',8.4,4.6,6),('PineTree_4',11.4,3.6,5.6),('PineTree_1',-13,6,6.6),('PineTree_3',13.8,7,6.6),('PineTree_2',-3,20,7),('PineTree_4',-8,20,7.5),('PineTree_1',1,21,7),('PineTree_1',6.4,10,6.4)): tree(*q)
        inst(NP+'Rock_2',(-5.2,1.6,0),h=1); inst(NP+'TreeStump',(10.6,-4.6,0),h=0.9); inst(NP+'Rock_5',(-10.6,-4.8,0),h=0.9); grass_bits(22,(-12,-5),(-7,4),[(-10,-4,-3.6,0.6)],3); grass_bits(22,(5,12),(-7,4),[(4,10.4,-3.4,1)],6)
    d=p1-p0; n=int(d.length/0.36); u=d.normalized(); s_=Vector((-u.y,u.x,0)); ang=math.atan2(u.y,u.x)
    def at(t): return p0+d*t+Vector((0,0,-0.55*4*t*(1-t)+0.06))
    for i in range(n+1):
        t=i/n; c=at(t); o=box('pl%d'%(i%3),-0.14,0.14,-0.62,0.62,-0.05,0.05,[(0.42,0.24,0.12),(0.36,0.2,0.1),(0.47,0.28,0.15)][i%3],(0.2,0.1,0.05),0.02); o.location=o.location+c; o.rotation_euler=(0,0,ang); o['toink']=1; o['ink']=0.6
    for sg in (-1,1):
        for t0 in (0,1):
            q=p0+d*t0+s_*0.72*sg; bpy.ops.mesh.primitive_cylinder_add(radius=0.12,depth=1.7,location=(q.x,q.y,0.8)); o=bpy.context.object; o.data.materials.append(mat('post',(0.34,0.18,0.08),0.8)); o['toink']=1; o['ink']=0.6
        for hz in (0.62,1.15):
            cu=bpy.data.curves.new('r','CURVE'); cu.dimensions='3D'; cu.bevel_depth=0.035; sp=cu.splines.new('POLY'); sp.points.add(24)
            for i in range(25):
                t=i/24; c=at(t)+s_*0.68*sg+Vector((0,0,hz)); sp.points[i].co=(*c,1)
            o=bpy.data.objects.new('r',cu); bpy.context.collection.objects.link(o); cu.materials.append(mat('rope',(0.75,0.6,0.38),0.8))
    # luna y estrellas
    mz=(4.6,55,34,3.6) if port else (-9,60,19.5,3.2)
    m=ball(mz[:3],mz[3],mat('moon',(1,0.95,0.78),0.9,1.6)); m['noink']=1
    random.seed(5)
    for i in range(70):
        st=ball((random.uniform(-45,45),70,random.uniform(8,46)),random.uniform(0.07,0.2),mat('star',(1,1,0.9),0.9,3)); st['noink']=1
    done('puente',port,{'A':A,'B':B,'br':[tuple(at(i/10)) for i in range(11)]},0.032)
def torre(port):
    start(port); sky((1,0.72,0.45),(0.36,0.32,0.85),(0.85,0.66,0.8),0.75); sun((58,-10,-48),3.0,(1,0.82,0.62),0.05); ground('g',(0.10,0.36,0.05),(0.17,0.46,0.07)); hills(port); clouds(port)
    CP='modular_medieval_buildings_pack/'
    if port:
        cam((0,-13.5,6),(0,1.2,2.6),58,True); P=[(-2.55,0,0),(0,0,0),(2.55,0,0)]; ca=((-5.2,19,9),(5.2,19,9),(0.2,25,13)); tree('CommonTree_2',-5.6,7,4.6); tree('CommonTree_1',5.8,7,4.6); hu=(2.9,-3.4,0); gb=(-5,5)
    else:
        cam((0,-15.5,5.4),(0,1.4,2.5),44,False); P=[(-4.6,0,0),(0,0,0),(4.6,0,0)]; ca=((-8.4,24,10),(8.4,24,10),(0,30,14.5)); hu=(8.0,-1.4,0); gb=(-13,13)
        for q in (('CommonTree_2',-11.6,7,5.4),('CommonTree_1',11.8,7.4,5.4),('PineTree_2',-15,12,7),('PineTree_1',15,12,7)): tree(*q)
    st=(0.62,0.6,0.72)
    for x,y,h in ca: inst(CP+'LargeTower',(x,y,0),h=h,cols=None)
    w=(ca[1][0]-ca[0][0])
    for k in range(4 if port else 5): inst(CP+'TallWall',(ca[0][0]+w*(k+0.5)/(4 if port else 5),ca[0][1]+0.4,0),h=4.6)
    for mm in bpy.data.materials:
        if 'LightRock' in mm.name: setcol(mm.name,st)
    T=box('stage',P[0][0]-1.6,P[2][0]+1.6,-1.25,1.25,-0.2,0.28,(0.72,0.4,0.16),(0.42,0.2,0.07),0.1); T['toink']=1
    grass_bits(36,gb,(-5,8),[(P[0][0]-2,P[2][0]+2,-1.8,1.9)],3)
    done('torre',port,{'P':[(x,y,0.28) for x,y,z in P],'hu':hu})
def balanza(port):
    start(port); day(); ground(); hills(port); clouds(port); village(port)
    path([(-30,-20),(30,-20),(30,2.6),(-30,2.6)],0)
    if port:
        cam((0,-12.5,6.6),(0,0.9,1.5),60,True); S=(0,0.4,0.9); tb=(-3.1,3.1,-1.0,1.6); inst('modular_dungeon_1/Chest_Gold',(2.9,4.4,0),h=1.7,rz=-30); inst('medieval_village_pack/Barrel',(-3.2,4.2,0),h=1.5); hu=(-2.9,-3.6,0)
    else:
        cam((0,-15,6),(0,1.0,1.7),44,False); S=(0,0.4,0.9); tb=(-4.6,4.6,-1.1,1.6); inst('modular_dungeon_1/Chest_Gold',(7.4,1.6,0),h=2,rz=-30); inst('medieval_village_pack/Barrel',(-7,2.6,0),h=1.6); inst('medieval_village_pack/Bags',(-8.6,1.4,0),h=1.2); inst('medieval_village_pack/MarketStand_2',(-9.4,7.4,0),h=3.2,rz=24); inst('medieval_village_pack/MarketStand_1',(9.6,7.8,0),h=3.2,rz=-24); hu=(8.0,-2.2,0)
    o=box('tb',tb[0],tb[1],tb[2],tb[3],0.62,0.9,(0.72,0.4,0.16),(0.45,0.22,0.08),0.08); o['toink']=1
    for x in (tb[0]+0.4,tb[1]-0.4):
        for y in (tb[2]+0.3,tb[3]-0.3): q=box('lg',x-0.16,x+0.16,y-0.16,y+0.16,0,0.64,(0.45,0.22,0.08),(0.4,0.2,0.07),0.03); q['toink']=1
    done('balanza',port,{'S':S,'hu':hu,'t0':(tb[0],tb[2],0.9),'t1':(tb[1],tb[3],0.9)})
def quien(port):
    start(port); day(); ground(); hills(port); clouds(port)
    inst('medieval_village_pack/Stable',((0,12,0) if port else (-6.5,12,0)),h=6,rz=14); inst('medieval_village_pack/Hay',((-3.6,6.6,0) if port else (-10,6,0)),h=1.5); inst('medieval_village_pack/Hay',((-2.2,7.4,0) if port else (-8.4,7,0)),h=1.3,rz=50)
    if port: cam((0,-13.5,7),(0,1.6,2.4),58,True); tree('CommonTree_2',-5.6,8,5); tree('Orange_4' if False else 'CommonTree_1',5.6,8.6,5.4)
    else:
        cam((0,-15.5,6),(0,1.4,2.2),44,False); inst('medieval_village_pack/Mill',(8.5,17,0),h=8.6,rz=-20)
        for q in (('CommonTree_2',-15,8,5.6),('CommonTree_1',12.6,7.4,5.4),('CommonTree_4',2.4,13,5)): tree(*q)
    n=6 if port else 12
    for i in range(-n,n+1): inst('medieval_village_pack/Fence',(i*1.5,4.6,0),k=1.6)
    grass_bits(50,((-5,5) if port else (-13,13)),(-6,9),[],3)
    done('quien',port,{'C':(0,-1,0)})
def menu(port):
    start(port); day(); Y0,Y1=(0.6,6.4)
    n=land('near',[(-34,-20),(34,-20),(34,Y0),(-34,Y0)],-1.2,0,GR1,DIRT,0.2,2); noisy(n.data.materials[0],GR1,GR2,0.35)
    f=land('far',[(-34,Y1),(34,Y1),(34,60),(-34,60)],-1.2,0,GR1,DIRT,0.2,3); noisy(f.data.materials[0],GR1,GR2,0.3)
    w=box('water',-50,50,Y0-1,Y1+1,-1.3,-0.42,WAT,WAT,0,0.22); noisy(w.data.materials[0],(0.02,0.33,0.78),(0.05,0.47,0.88),0.5,1); hills(port); clouds(port)
    if port:
        cam((0,-13,5.4),(0,3,4.6),62,True); inst('medieval_village_pack/Mill',(2.6,15,0),h=8,rz=-24); tree('Willow_2',-4.6,9.5,6); tree('PineTree_3',-1,13,6.4); tree('CommonTree_1',6,11,5.4); dock(1.6,Y0-1,Y0+0.9,1.8)
    else:
        cam((0,-15,4.8),(0,3,3.6),46,False); inst('medieval_village_pack/Mill',(9.6,15.5,0),h=9,rz=-24); inst('medieval_village_pack/House_2',(-13,16,0),h=6.4,rz=26)
        for q in (('Willow_2',-10,9.6,6.6),('PineTree_3',-5.4,13,6.6),('PineTree_1',-2.6,15.5,7),('CommonTree_1',5.2,12,5.6),('CommonTree_2',14.6,9.6,6.4),('PineTree_2',2,17,7)): tree(*q)
        dock(5.4,Y0-1,Y0+0.9,1.9)
    grass_bits(40,((-6,6) if port else (-13,13)),(-8,0.2),[],3); grass_bits(24,((-6,6) if port else (-13,13)),(7,12),[],6)
    done('menu',port,{'C':(0,-2,0)})
SC={'rio':rio,'baldes':baldes,'ranas':ranas,'puente':puente,'torre':torre,'balanza':balanza,'quien':quien,'menu':menu}
if __name__=='__main__':
    FAST='fast' in sys.argv
    for k in sys.argv[1:]:
        if k=='fast': continue
        n,o=k.split(':'); t=time.time()
        if FAST:
            _s=start
            def start(port,samples=6,_s=_s):
                q=_s(port,6); q.render.resolution_percentage=40; return q
        try: SC[n](o=='p'); print('OK',k,round(time.time()-t,1),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc()
        if FAST: start=_s
