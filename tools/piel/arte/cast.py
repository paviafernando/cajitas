from char import *
import time, random, json, os, sys
OUT='/home/claude/art/spr/'; os.makedirs(OUT,exist_ok=True)
A=G+'animals_pack/'; M=G+'modular_men/'; WN=G+'modular_women/'
def brow(a,bone,pos,r,tilt,col=(0.03,0.03,0.05)):
    for i,(c,n) in enumerate(pos):
        s=1 if c.x>0 else -1
        o=ball(c+Vector((0,-r*0.35,r*1.15)),r*0.5,mat('Brow',col,0.6),(2.0,0.8,0.42)); o.rotation_euler=(0,math.radians(tilt*s),0); o['ink']=0.5
        bpy.context.view_layer.update(); bone_parent(o,a,bone)
def wool(ob,a,r,n,bones,seed=3,col=(0.96,0.95,0.98)):
    random.seed(seed); dg=bpy.context.evaluated_depsgraph_get(); o=meshes(ob)[0]; e=o.evaluated_get(dg); me=e.to_mesh(); pts=[]
    wi=[i for i,m in enumerate(o.data.materials) if m and m.name.startswith('White')]
    fs=[p for p in me.polygons if p.material_index in wi]; mn=min((e.matrix_world@p.center).z for p in fs); mx=max((e.matrix_world@p.center).z for p in fs)
    cand=[(e.matrix_world@p.center) for p in fs if (e.matrix_world@p.center).z>mn+(mx-mn)*0.36]; random.shuffle(cand)
    for c in cand:
        if all((c-q).length>r*0.95 for q in pts): pts.append(c)
        if len(pts)>=n: break
    e.to_mesh_clear(); B={b.name:(a.matrix_world@((b.head_local+b.tail_local)/2)) for b in a.data.bones if b.name in bones}
    m=mat('Wool',col,0.8)
    for c in pts:
        b=min(B,key=lambda k:(B[k]-c).length); q=ball(c,r*random.uniform(0.9,1.15),m); q['ink']=0.55; bone_parent(q,a,b)
def shoot(name,frames,setf,P,S,th=0.02,elev=9,res=384,pad=1.12):
    """frames: lista de (nombre, función que pone la pose). La cámara no se mueve: el origen (los pies) queda siempre en el mismo píxel."""
    ink_all(S,th); H=S*pad; cam_ortho(Vector((0,0,S*0.44)),H,elev)
    for fn in frames:
        setf(fn); bpy.context.view_layer.update(); render(OUT+name+'_'+fn+'.png')
def setpose(a,name,f):
    act(a,name,f)
def animal(name,path,hs=1.8,ln=0.76,er=0.04,az=-46,cols=None,manual=None,eyes=('Eyes_Black','Eyes','Eye_Black','Eye_Dark','Eyes_Pupil'),idle='Idle',walk='Walk',extra=None,ni=6,nw=8,sub=1,post=None,special=None,hz=1.0,eyescale=(1,1,1.25),bob=None):
    t=time.time(); reset((384,384),20); lights(); ob=add(path); a=arm(ob)
    a.data.pose_position='REST'; bpy.context.view_layer.update(); mn,mx=bbox(ob); H=max(mx-mn); hgt=mx.z-mn.z
    for m in meshes(ob): weld(m); smooth(m,sub); tweak(m,1.25,1.2)
    for k,v in (cols or {}).items(): setcol(k,v)
    pos=surf(ob,*manual) if manual else mat_center(ob,eyes)
    if pos: cartoon_eyes(a,'Head',pos,H*er,sz=eyescale)
    if extra: extra(ob,a,pos,H*er)
    a.data.pose_position='POSE'
    P=finish(ob,az); P.scale=(1,ln,hz); act(a,idle,0); 
    # cabezón: se escala la cabeza con una restricción para no pisar la animación
    c=a.pose.bones['Head'].constraints.new('TRANSFORM') if False else None
    acts={x:next((q for q in bpy.data.actions if q.name.split('|')[-1]==x or q.name==x),None) for x in (idle,walk,special) if x}
    def pose(fn):
        k,i=fn.split('_'); i=int(i)
        an,n={'i':(idle,ni),'w':(walk,nw),'s':(special,4)}[k]
        fr=i/n if k!='s' else 0.15+i*0.2
        act(a,an,fr); M_={b.name:b.matrix_basis.copy() for b in a.pose.bones}; ac=a.animation_data.action; a.animation_data.action=None
        for b in a.pose.bones: b.matrix_basis=M_[b.name]
        h=a.pose.bones['Head']; h.scale=(hs,)*3
        if post: post(a,k,i)
    bpy.context.view_layer.update(); pose('i_0'); bpy.context.view_layer.update(); mn,mx=bbox([o for o in bpy.context.scene.objects]); S=max((mx-mn).x,(mx-mn).z)*1.06
    # centrar sobre el origen
    cx=(mn.x+mx.x)/2; cy=(mn.y+mx.y)/2; P.location=(-cx,-cy,-mn.z)
    fr=['i_%d'%i for i in range(ni)]+['w_%d'%i for i in range(nw)]+(['s_%d'%i for i in range(4)] if special else [])
    if QUICK: fr=['i_0','w_2']
    shoot(name,fr,pose,P,S); print('OK',name,'S',round(S,2),round(time.time()-t,1),flush=True)
QUICK='quick' in sys.argv
def fluffy(ob,a,pos,r): wool(ob,a,0.52,46,('Back','Torso','Hips','Shoulders','Body'))
def lobo_x(ob,a,pos,r): brow(a,'Head',pos,r,-24)
def zorro_x(ob,a,pos,r): brow(a,'Head',pos,r,-14,(0.12,0.03,0.01))
AN={
 'lobo':lambda:animal('lobo',A+'Wolf.glb',cols={'Main':(0.13,0.16,0.27),'Main_Light':(0.55,0.6,0.72)},extra=lobo_x,special='Eating'),
 'zorro':lambda:animal('zorro',A+'Fox.glb',cols={'Main':(0.92,0.22,0.02),'Main_Light':(1,0.86,0.7),'Grey':(0.1,0.05,0.05)},extra=zorro_x),
 'huesito':lambda:animal('huesito',A+'ShibaInu.glb',er=0.046,cols={'Main':(0.93,0.42,0.06),'Main_Light':(1,0.9,0.76)},ln=0.8,hs=1.75),
 'perro':lambda:animal('perro',A+'Husky.glb',manual=(-1.95,2.72),er=0.046,ln=0.8,hs=1.75,cols={'Material':(0.09,0.11,0.2)}),
 'vaca':lambda:animal('vaca',A+'Cow.glb',er=0.036,cols={'Main':(0.55,0.2,0.06),'Main_Light':(1,0.93,0.85),'Muzzle':(1,0.5,0.45)}),
 'burro':lambda:animal('burro',A+'Donkey.glb',er=0.042,cols={'Main':(0.32,0.34,0.46),'Main_Light':(0.8,0.78,0.85),'Main_Dark':(0.2,0.2,0.3)}),
 'cerdo':lambda:animal('cerdo',FARM+'Pig.blend',manual=(-4.2,3.3),er=0.034,hs=1.5,ln=0.74,cols={'Material':(1,0.42,0.5)},idle='Idle',walk='Walk'),
 'oveja':lambda:animal('oveja',FARM+'Sheep.blend',manual=(-2.85,3.75),er=0.052,hs=1.55,ln=0.8,cols={'Black':(0.075,0.055,0.08),'White':(0.96,0.95,0.98)},extra=fluffy),
}

def rot(a,name,x=0,y=0,z=0):
    b=a.pose.bones.get(name)
    if b: b.rotation_mode='XYZ'; b.rotation_euler=(math.radians(x),math.radians(y),math.radians(z))
CROWN=G+'rpg_items_pack/Crown.glb'
def put(path,a,bone,loc,size,rotz=0,cols=None):
    o=add(path); ms=meshes(o); mn,mx=bbox(o); k=size/max((mx-mn).x,(mx-mn).y); P=bpy.data.objects.new('it',None); bpy.context.collection.objects.link(P)
    for q in o:
        if q.parent is None: q.parent=P
    c=(mn+mx)/2; P.scale=(k,)*3; P.location=Vector(loc)-Vector((c.x*k,c.y*k,mn.z*k)); P.rotation_euler=(0,0,rotz); bpy.context.view_layer.update()
    for m in ms: smooth(m,0); tweak(m,1.2,1.2)
    for kk,v in (cols or {}).items(): setcol(kk,v)
    bone_parent(P,a,bone); return P
def human(name,path,hs=2.6,cols=None,az=-48,flat=0.7,wide=1.12,eye=0.043,extra=None,small=1.0,er=None):
    t=time.time(); reset((384,384),20); lights(); ob=add(path); a=arm(ob)
    a.data.pose_position='REST'; bpy.context.view_layer.update()
    for m in meshes(ob): weld(m,0.0001); smooth(m,0); tweak(m,1.3,1.35)
    for k,v in (cols or {}).items(): setcol(k,v)
    f=mat_center(ob,('Eye',)); z=1.7; y=-0.142
    if f: z=f[0][0].z; y=min(c.y for c,n in f)
    cartoon_eyes(a,'Head',[(Vector((0.05,y+0.006,z)),Vector((0.12,-1,0))),(Vector((-0.05,y+0.006,z)),Vector((-0.12,-1,0)))],eye)
    if extra: extra(a,z,y)
    a.data.pose_position='POSE'; freeze(a)
    P=finish(ob,az); P.scale=(wide,wide,flat)
    base={b.name:b.matrix_basis.copy() for b in a.pose.bones}
    def pose(fn):
        k,i=fn.split('_'); i=int(i)
        for b in a.pose.bones: b.matrix_basis=base[b.name]
        a.pose.bones['Head'].scale=(hs,hs/flat,hs)
        for s_ in 'LR':
            b=a.pose.bones.get('Hand.'+s_)
            if b: b.scale=(1.6,)*3
        if k=='i':
            for s_ in 'LR': rot(a,'UpperArm.'+s_,-75+i*4); rot(a,'LowerArm.'+s_,18)
        elif k=='w':
            q=math.sin(i/4*2*math.pi+0.6)
            for s_,sg in (('L',1),('R',-1)):
                rot(a,'UpperLeg.'+s_,30*q*sg); rot(a,'LowerLeg.'+s_,-max(0,-q*sg)*38 if False else max(0,q*sg)*10)
                rot(a,'UpperArm.'+s_,-70,0,-30*q); rot(a,'LowerArm.'+s_,22)
        else:
            for s_ in 'LR': rot(a,'UpperArm.'+s_,50+i*14); rot(a,'LowerArm.'+s_,14)
    pose('c_0'); bpy.context.view_layer.update(); mn,mx=bbox([o for o in bpy.context.scene.objects]); S=max((mx-mn).x,(mx-mn).z)*1.05
    P.location=(0,0,-mn.z)
    fr=['i_0','i_1','w_0','w_1','w_2','w_3','c_0','c_1']
    if QUICK: fr=['i_0','w_0','c_0']
    shoot(name,fr,pose,P,S,0.018,8); print('OK',name,'S',round(S,2),round(time.time()-t,1),flush=True)
def crown(sz=0.3,dz=0.13,cols=None): return lambda a,z,y: put(CROWN,a,'Head',(0,0.0,z+dz),sz,0,cols)
GOLD=(1,0.62,0.05)
HU={
 'granjero':lambda:human('granjero',M+'Farmer.glb',cols={'LightBlue':(0.08,0.22,0.75),'Brown':(0.75,0.12,0.06),'Beige':(1,0.72,0.3),'Skin':(1,0.62,0.42)}),
 'mama':lambda:human('mama',WN+'Casual.glb',cols={'White':(1,0.36,0.5),'Orange':(0.12,0.2,0.6),'Skin':(1,0.62,0.45),'Hair_Blond':(0.3,0.1,0.03),'Hair_Brown':(0.3,0.1,0.03)}),
 'papa':lambda:human('papa',M+'Casual2.glb',cols={'Skin':(0.95,0.56,0.38)}),
 'nena':lambda:human('nena',WN+'Formal.glb',hs=3.3,flat=0.55,cols={'LimeGreen':(1,0.3,0.62),'Red':(0.95,0.4,0.06),'Skin':(1,0.66,0.5)}),
 'nene':lambda:human('nene',M+'Casual.glb',hs=3.3,flat=0.55,cols={'Purple':(0.1,0.65,0.3),'Skin':(1,0.64,0.46),'Hair':(0.25,0.09,0.03)}),
 'rey':lambda:human('rey',M+'King.glb',cols={'Blue':(0.7,0.04,0.1),'Gold':GOLD,'Skin':(1,0.64,0.48)}),
 'reina':lambda:human('reina',WN+'Formal.glb',extra=crown(0.2,0.075),cols={'LimeGreen':(0.45,0.1,0.75),'Red':(0.2,0.05,0.02),'Skin':(1,0.68,0.52)}),
 'principe':lambda:human('principe',M+'Casual.glb',hs=3.0,flat=0.58,extra=crown(0.17,0.08),cols={'Purple':(0.08,0.25,0.9),'Skin':(1,0.66,0.5),'Hair':(0.95,0.55,0.1)}),
 'principe2':lambda:human('principe2',M+'Casual.glb',hs=3.0,flat=0.58,extra=crown(0.17,0.08),cols={'Purple':(0.05,0.6,0.62),'Skin':(0.75,0.4,0.24),'Hair':(0.05,0.03,0.04)}),
 'princesa':lambda:human('princesa',WN+'Formal.glb',hs=3.0,flat=0.58,extra=crown(0.17,0.08),cols={'LimeGreen':(1,0.35,0.7),'Red':(1,0.62,0.12),'Skin':(1,0.7,0.55)}),
 'princesa2':lambda:human('princesa2',WN+'Formal.glb',hs=3.0,flat=0.58,extra=crown(0.17,0.08),cols={'LimeGreen':(1,0.75,0.1),'Red':(0.12,0.04,0.03),'Skin':(0.72,0.38,0.22)}),
 'guardia':lambda:human('guardia',M+'Worker.glb',cols={'Worker_Yellow':(0.05,0.2,0.75),'Worker_Vest':(0.08,0.3,0.95),'LightBrown':(0.05,0.1,0.35),'Grey':(0.75,0.82,0.95),'Brown':(0.05,0.1,0.35),'Skin':(1,0.62,0.45)}),
 'ladron':lambda:human('ladron',WN+'Medieval.glb',cols={'Brown':(0.1,0.2,0.1),'DarkBrown':(0.06,0.12,0.07),'LightBrown':(0.3,0.42,0.2),'Skin':(1,0.62,0.45)}),
}
FR=G+'easy_enemies_pack/Frog.glb'
def frog(name,col,belly):
    t=time.time(); reset((384,384),20); lights(); ob=add(FR); a=arm(ob)
    a.data.pose_position='REST'; bpy.context.view_layer.update(); mn,mx=bbox(ob); H=max(mx-mn)
    for m in meshes(ob): weld(m); smooth(m,1); tweak(m,1.3,1.3)
    setcol('Green',col); setcol('Yellow',belly); setcol('Red',col); setcol('Black',col)
    pos=[(Vector((0.42,-0.98,1.45)),Vector((0.35,-1,0.1))),(Vector((-0.42,-0.98,1.45)),Vector((-0.35,-1,0.1)))]
    cartoon_eyes(a,'Head',pos,0.36,sz=(1,1,1.1))
    a.data.pose_position='POSE'; P=finish(ob,-42)
    def pose(fn):
        k,i=fn.split('_'); i=int(i); an={'i':'Frog_Idle','j':'Frog_Jump'}[k]
        act(a,an,i/4 if k=='i' else 0.05+i*0.13); M_={b.name:b.matrix_basis.copy() for b in a.pose.bones}; a.animation_data.action=None
        for b in a.pose.bones: b.matrix_basis=M_[b.name]
        a.pose.bones['Head'].scale=(1.25,)*3
    pose('i_0'); bpy.context.view_layer.update(); mn,mx=bbox([o for o in bpy.context.scene.objects]); S=max((mx-mn).x,(mx-mn).z)*1.62
    P.location=(-(mn.x+mx.x)/2,-(mn.y+mx.y)/2,-mn.z)
    fr=['i_%d'%i for i in range(4)]+['j_%d'%i for i in range(7)]
    if QUICK: fr=['i_0','j_3']
    shoot(name,fr,pose,P,S,0.02,12); print('OK',name,round(S,2),round(time.time()-t,1),flush=True)
FG={'rana1':lambda:frog('rana1',(0.12,0.72,0.12),(0.85,0.95,0.4)),'rana2':lambda:frog('rana2',(1,0.36,0.03),(1,0.85,0.45))}
if __name__=='__main__':
    ks=[k for k in sys.argv[1:] if k!='quick']
    if not ks: ks=list(AN)+list(HU)+list(FG)
    for k in ks: (AN.get(k) or HU.get(k) or FG.get(k))()
