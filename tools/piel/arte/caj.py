from props import *
from noisy import noisy
import random
OUT='/home/claude/art2/caj/'; os.makedirs(OUT,exist_ok=True)
E60=60; SY=1/math.sin(math.radians(E60)); PX=150; U=1.72
def shot(name,elev=E60,res=258,u=U,th=0.05,az=0,tr=True,c=(0,0,0)):
    # todo lo de la escena se estira en Y para que la celda se vea cuadrada
    if elev==E60:
        P=bpy.data.objects.new('Y',None); bpy.context.collection.objects.link(P)
        for o in list(bpy.context.scene.objects):
            if o.parent is None and o is not P and o.type in('MESH','EMPTY','ARMATURE'): o.parent=P
        P.scale=(1,SY,1); bpy.context.view_layer.update()
    for m in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        if m.get('noink')==1: continue
        sc=sum(m.matrix_world.to_scale())/3; outline(m,th*0.5/sc*(m.get('ink') or 1))
    cam_ortho(c,u,elev,az); s=bpy.context.scene; s.render.resolution_x=s.render.resolution_y=res; s.render.film_transparent=tr; render(OUT+name+'.png'); print('OK',name,flush=True)
def st(k=20): reset((258,258),k); world((0.62,0.68,0.9),0.5); sun((40,-14,-30),2.05,(1,0.95,0.86)); 
def glb(p,h=None,w=None,loc=(0,0,0),rz=0,cols=None,sat=1.25,val=1.25,k3=None):
    ob=add(G+p+'.glb'); P=parent(ob,'g'); bpy.context.view_layer.update(); mn,mx=bbox(ob); k=(w/(mx.x-mn.x)) if w else h/(mx.z-mn.z)
    P.scale=(k*P.scale.x,k*P.scale.y,k*P.scale.z*(k3 or 1)); P.rotation_euler=(P.rotation_euler.x,P.rotation_euler.y,P.rotation_euler.z+math.radians(rz)); bpy.context.view_layer.update(); mn,mx=bbox(ob); c=(mn+mx)/2
    P.location=P.location+Vector((loc[0]-c.x,loc[1]-c.y,loc[2]-mn.z))
    for m in meshes(ob):
        m['ink']=0.6 if 'Crate' in p else 1
        weld(m,max(m.dimensions[i]/abs(m.matrix_world.to_scale()[i]) for i in range(3))*0.0008); tweak(m,sat,val)
    for a,b in (cols or {}).items(): setcol(a,b)
    return P,ob
HB=0.6
def crate(name,cols,star=None):
    st(); P,ob=glb('platformer_pack/Crate',w=0.86,cols=cols,k3=HB/0.86)
    print([m.name for o in meshes(ob) for m in o.data.materials])
    if star:
        S,o2=glb(star[0],w=0.5,loc=(0,0,HB-0.02),cols=star[1]); S.rotation_euler=(math.radians(-90)+S.rotation_euler.x,S.rotation_euler.y,S.rotation_euler.z); bpy.context.view_layer.update(); mn,mx=bbox(o2); c=(mn+mx)/2; S.location=S.location+Vector((-c.x,-c.y,HB-0.03-mn.z))
        for q in o2: q['ink']=0.6
    shot(name)
def gift(name,c1,rib,ok=False):
    st(); m=mat('g',c1,0.4); r=mat('r',rib,0.35)
    bx((0.8,0.8,HB*0.8),(0,0,HB*0.4),m,0.05); bx((0.88,0.88,HB*0.26),(0,0,HB*0.87),m,0.05)
    bx((0.17,0.82,HB*0.8),(0,0,HB*0.405),r,0.02,ink=0.2); bx((0.82,0.17,HB*0.8),(0,0,HB*0.405),r,0.02,ink=0.2)
    bx((0.18,0.9,HB*0.27),(0,0,HB*0.88),r,0.03,ink=0.2); bx((0.9,0.18,HB*0.27),(0,0,HB*0.88),r,0.03,ink=0.2)
    for s in (-1,1):
        o=tor(0.13,0.055,(s*0.15,0.0,HB+0.07),r,(math.radians(62),0,math.radians(s*28))); o.scale=(1.25,0.85,1); o['ink']=0.6
        o=bx((0.24,0.1,0.03),(s*0.17,-0.16,HB+0.03),r,0.01,(0,0,math.radians(-s*40)),0.6)
    o=ball((0,0,HB+0.08),0.085,r); o['ink']=0.6
    if ok:
        for a in range(6):
            q=ball((math.cos(a)*0.3,math.sin(a)*0.3,HB+0.03),0.03,mat('br',(1,1,1),0.1,2)); q['noink']=1
    shot(name)
def rocky(v,c1,c2,joint,name):
    """bloque de piedras o ladrillos"""
    st(); random.seed(v); base=mat('j',joint,0.95); bx((0.98,0.98,HB*0.9),(0,0,HB*0.45),base,0.03)
    rows=2; hh=HB/rows
    for r in range(rows):
        cuts=[-0.5,(-0.02 if (r+v)%2 else -0.18)+random.uniform(-.04,.04),0.5] if r==0 else [-0.5,-0.22+random.uniform(-.03,.03),0.2+random.uniform(-.03,.03),0.5]
        for i in range(len(cuts)-1):
            a,b=cuts[i],cuts[i+1]; t=random.random(); col=tuple(c1[j]*(1-t)+c2[j]*t for j in range(3)); bx((b-a-0.035,1.0,hh-0.035),((a+b)/2,0,r*hh+hh/2),mat('s%d%d'%(r,i),col,0.85),0.045,ink=0.35)
    # tapa
    k=[(-0.5,0.02,-0.5,0.0),(0.02,0.5,-0.5,-0.08),(-0.5,-0.08,0.0,0.5),(-0.08,0.5,-0.08,0.5)] if v%2 else [(-0.5,-0.1,-0.5,0.06),(-0.1,0.5,-0.5,-0.02),(-0.5,0.12,0.06,0.5),(0.12,0.5,-0.02,0.5)]
    for i,(a,b,c,d) in enumerate(k):
        t=random.random(); col=tuple(min(1,(c1[j]*(1-t)+c2[j]*t)*1.12) for j in range(3)); bx((b-a-0.03,d-c-0.03,0.09),((a+b)/2,(c+d)/2,HB+0.0),mat('t%d'%i,col,0.85),0.04,ink=0.35)
    shot(name)
def heno(v):
    st(); m=mat('h',(0.95,0.62,0.12),0.95); nt=m.node_tree; b=nt.nodes['Principled BSDF']
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=4; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,1.2,9); tc=nt.nodes.new('ShaderNodeTexCoord'); r=nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position=0.35; r.color_ramp.elements[1].position=0.65; r.color_ramp.elements[0].color=(0.72,0.36,0.04,1); r.color_ramp.elements[1].color=(1,0.76,0.24,1)
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs[0]); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=0.6; nt.links.new(n.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
    bx((0.97,0.97,HB),(0,0,HB/2),m,0.1); rp=mat('rp',(0.75,0.16,0.08),0.8)
    for x in ((-0.24,0.24) if v else (-0.27,0.2)): bx((0.055,1.0,HB+0.03),(x,0,HB/2),rp,0.02,ink=0.3)
    random.seed(v+3); s=mat('st',(1,0.8,0.3),0.9)
    for i in range(9):
        a=random.uniform(-0.45,0.45); d=random.uniform(-0.45,0.45); o=bx((0.16,0.018,0.018),(a,d,HB+0.02),s,0,(0,random.uniform(-.5,.5),random.uniform(0,3)),0.25)
    shot('w_granja%d'%v)
def seto(v,name='w_bosque',c1=(0.05,0.4,0.06),c2=(0.16,0.62,0.1),fl=((1,0.3,0.45),(1,0.85,0.2))):
    st(); random.seed(v*7+1); bx((0.92,0.92,HB*0.86),(0,0,HB*0.43),mat('d',tuple(x*0.6 for x in c1),0.9),0.12)
    pts=[]
    for i in range(240):
        f=random.random()
        if f<0.6: p=(random.uniform(-.42,.42),random.uniform(-.42,.42),HB*0.86)
        else: p=(random.uniform(-.44,.44),-0.42,random.uniform(0.06,HB*0.8))
        if all((p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2>0.012 for q in pts): pts.append(p)
    for p in pts:
        t=random.random(); col=tuple(c1[j]*(1-t)+c2[j]*t for j in range(3)); o=ball(p,random.uniform(0.075,0.115),mat('l%d'%int(t*5),tuple(c1[j]*(1-int(t*5)/4)+c2[j]*int(t*5)/4 for j in range(3)),0.8),(1,1,0.75)); o['ink']=0.42
    top=[p for p in pts if p[2]>HB*0.8]; random.shuffle(top)
    for i,p in enumerate(top[:4]):
        c=fl[i%2]
        for a in range(5): o=ball((p[0]+math.cos(a*1.257)*0.05,p[1]+math.sin(a*1.257)*0.05,p[2]+0.11),0.035,mat('f%d'%(i%2),c,0.5),(1,1,0.6)); o['ink']=0.25
        o=ball((p[0],p[1],p[2]+0.13),0.03,mat('fc',(1,0.75,0.1) if i%2==0 else (1,0.5,0.1),0.5)); o['noink']=1
    shot(name+'%d'%v)
def hielo(v):
    st(); m=mat('i',(0.35,0.72,0.98),0.12); bx((0.97,0.97,HB*0.86),(0,0,HB*0.43),m,0.08); random.seed(v)
    n=mat('n',(0.95,0.98,1),0.8)
    o=bx((1.0,1.0,0.16),(0,0,HB*0.9),n,0.075)
    for i in range(6): 
        x=-0.42+i*0.165; o=ball((x,-0.47,HB*0.84-random.uniform(0,.1)),random.uniform(0.07,0.1),n,(1,0.6,1.3)); o['ink']=0.4
    for i in range(3): o=bx((0.05,0.01,0.2),(-0.3+i*0.28,-0.487,0.17+random.uniform(-.05,.05)),mat('b',(0.75,0.92,1),0.1),0,(0,math.radians(28),0),0); o['noink']=1
    shot('w_nieve%d'%v)
def floor(name,c1,c2,kind,v):
    st(16); random.seed(v); w=bpy.context.scene
    if kind=='tablas':
        for i in range(4):
            t=random.random(); m=mat('p%d'%i,tuple(c1[j]*(1-t)+c2[j]*t for j in range(3)),0.8); bx((1.0,0.238,0.1),(0,-0.375+i*0.25,0),m,0.018,ink=0); 
        bx((1,1,0.05),(0,0,-0.05),mat('u',tuple(x*0.45 for x in c1),0.9),0,ink=0)
    elif kind=='losas':
        bx((1,1,0.05),(0,0,-0.05),mat('u',tuple(x*0.62 for x in c1),0.95),0,ink=0); m=mat('p',c1,0.85); noisy(m,c1,c2,2.2+v); bx((0.955,0.955,0.12),(0,0,0),m,0.05,ink=0)
    else:
        m=mat('p',c1,0.95); noisy(m,c1,c2,3.0 if kind=='pasto' else 2.2,3); bx((1.02,1.02,0.1),(0,0,0),m,0,ink=0)
        for i in range(9 if kind=='pasto' else 6):
            x,y=random.uniform(-.4,.4),random.uniform(-.4,.4); g=mat('b',tuple(min(1,x_*1.35) for x_ in c2),0.9)
            if kind=='pasto':
                for a in (-0.5,0,0.5): bx((0.018,0.07,0.02),(x+a*0.05,y,0.07),g,0.004,(0,0,a),0)
            else: o=ball((x,y,0.05),random.uniform(0.015,0.03),mat('b2',tuple(x_*0.75 for x_ in c1),0.9),(1.3,1,0.5)); o['noink']=1
    for o in bpy.context.scene.objects: o['noink']=1
    shot('f_'+name+str(v),90,144,1.0,0,tr=False)
def goal(name,col,heart=False):
    st(); m=mat('g',col,0.35); w=mat('w',(1,1,1),0.4)
    if heart:
        P,ob=glb('platformer_game_pack/Heart',w=0.62,cols={'Red':col}); P.rotation_euler=(P.rotation_euler.x-math.radians(90),P.rotation_euler.y,P.rotation_euler.z+math.pi); bpy.context.view_layer.update(); mn,mx=bbox(ob); c=(mn+mx)/2; P.location=P.location+Vector((-c.x,-c.y,-mn.z-0.05)); P.scale=(P.scale.x,P.scale.y,P.scale.z)
        cyl(0.42,0.03,(0,0,-0.02),w,bev=0.01)
    else:
        cyl(0.4,0.06,(0,0,0),m,bev=0.02); cyl(0.32,0.08,(0,0,0.0),w,bev=0.02,ink=0.4); cyl(0.24,0.1,(0,0,0.0),m,bev=0.02,ink=0.4); cyl(0.12,0.13,(0,0,0.0),w,bev=0.03,ink=0.4)
    shot('g_'+name,90,192,1.0,0.03)
J={
 'cajas':lambda:(crate('b_caja',{'DarkBrown':(0.6,0.26,0.06),'Brown':(0.86,0.45,0.13)}),crate('b_caja_ok',{'DarkBrown':(0.03,0.42,0.09),'Brown':(0.06,0.58,0.14)},('platformer_game_pack/Star',{'Gold':(1,0.72,0.05)}))),
 'regalos':lambda:(gift('b_reg1',(0.1,0.55,0.95),(1,0.85,0.15)),gift('b_reg2',(0.62,0.25,0.9),(1,0.45,0.7)),gift('b_reg3',(0.05,0.72,0.62),(1,0.3,0.45)),gift('b_reg_ok',(1,0.7,0.06),(1,0.18,0.5),True)),
 'muros':lambda:([heno(v) for v in (0,1)],[seto(v) for v in (0,1)],[hielo(v) for v in (0,1)],[rocky(v,(0.75,0.2,0.1),(0.9,0.34,0.17),(0.62,0.52,0.45),'w_deposito%d'%v) for v in (0,1)],[rocky(v,(0.36,0.42,0.58),(0.52,0.58,0.74),(0.16,0.18,0.28),'w_castillo%d'%v) for v in (0,1)],[rocky(v,(1,0.55,0.76),(0.86,0.58,1),(0.75,0.4,0.72),'w_princesa%d'%v) for v in (0,1)]),
 'pisos':lambda:[(floor('granja',(0.62,0.4,0.2),(0.7,0.47,0.25),'tierra',v),floor('bosque',(0.24,0.6,0.12),(0.32,0.7,0.17),'pasto',v),floor('deposito',(0.8,0.5,0.24),(0.92,0.62,0.33),'tablas',v),floor('castillo',(0.62,0.6,0.66),(0.7,0.68,0.75),'losas',v),floor('nieve',(0.78,0.88,1),(0.9,0.95,1),'tierra',v),floor('princesa',(1,0.84,0.91),(1,0.91,0.95),'losas',v)) for v in (0,1)],
 'metas':lambda:(goal('normal',(1,0.22,0.12)),goal('princesa',(1,0.16,0.45),True)),
}
if __name__=='__main__':
    for k in (sys.argv[1:] or J): J[k]()
