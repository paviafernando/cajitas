from cast import *
OUT='/home/claude/art2/cer/'; os.makedirs(OUT,exist_ok=True)
def chancho(name,crowned=False,quick=False):
    for modo in ('v','b'):
        t=time.time(); reset((330,330),18); lights(); ob=add(FARM+'Pig.blend'); a=arm(ob); a.data.pose_position='REST'; bpy.context.view_layer.update(); mn,mx=bbox(ob); Hh=max(mx-mn); er=0.034
        for m in meshes(ob): weld(m); smooth(m,1); tweak(m,1.25,1.2)
        setcol('Material',(1,0.42,0.5)); pos=surf(ob,-4.2,3.3); cartoon_eyes(a,'Head',pos,Hh*er,sz=(1,1,1.25))
        z=mx.z
        if modo=='v': # arnés con argolla
            r=mat('arnes',(0.95,0.2,0.55) if crowned else (0.12,0.3,0.95),0.4); o=ball((0,0.2,2.62),1,r,(1.86,0.42,1.92)); o['ink']=1; bone_parent(o,a,'Torso'); y=mat('arg',(1,0.75,0.1),0.3)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.34,minor_radius=0.1,location=(0,0.2,4.45),rotation=(math.radians(90),0,0)); o=bpy.context.object; o.data.materials.append(y); o['ink']=.7; bone_parent(o,a,'Torso')
        else:
            b=mat('barro',(0.2,0.09,0.035),0.35); random.seed(4)
            for (sx,yy,zz,rr) in ((1,-0.6,2.2,.7),(1,1.4,1.9,.85),(1,2.7,2.9,.55),(-1,0.4,2.4,.8),(1,-3.9,2.3,.42),(1,0.6,3.5,.5),(1,-2.6,3.9,.4),(-1,-3.4,3.3,.45)):
                h=[p for p in surf(ob,yy,zz) if p[0].x*sx>0]
                if h: o=ball(h[0][0]-h[0][1]*rr*.25,rr,b,(.28,1,.8)); o['ink']=.5; bone_parent(o,a,'Head' if yy<-2.4 else 'Torso')
        if crowned: put(CROWN,a,'Head',(0,-3.15,3.72),1.45,0)
        a.data.pose_position='POSE'; P=finish(ob,-50); P.scale=(1,0.76,1)
        def R(n,ax,g):
            b=a.pose.bones.get(n); bpy.context.view_layer.update(); M_=b.matrix.copy(); h=M_.to_translation(); v={'X':Vector((1,0,0)),'Y':Vector((0,1,0))}[ax]; v=a.matrix_world.to_3x3().inverted()@(P.rotation_euler.to_matrix()@v); b.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(g),4,v.normalized())@Matrix.Translation(-h)@M_; bpy.context.view_layer.update()
        def pose(fn):
            k,i=fn[0],int(fn[1]); an,fr={'v':('Idle',i/4),'s':('Idle',i/2),'f':('Jump',.45),'b':('Idle',i/4),'c':('Jump',(.2,.5)[i%2])}[k]
            act(a,an,fr); M_={b.name:b.matrix_basis.copy() for b in a.pose.bones}; a.animation_data.action=None
            for b in a.pose.bones: b.matrix_basis=M_[b.name]
            a.pose.bones['Head'].scale=(1.5,)*3
            if k in 'vs':
                q=math.sin(i/4*2*math.pi) if k=='v' else (1 if i else -1)*1.5
                for n,s in (('FrontUpLeg.L',1),('FrontUpLeg.R',-1),('BackUpLeg.L',-1),('BackUpLeg.R',1)): R(n,'X',(12 if 'Front' in n else -14)+34*q*s)
                R('Head','X',(-6 if k=='v' else 12)+3*q)
        pose('v0' if modo=='v' else 'b0'); bpy.context.view_layer.update(); mn,mx=bbox([o for o in bpy.context.scene.objects]); S=11.2; P.location=(-(mn.x+mx.x)/2,-(mn.y+mx.y)/2,-mn.z); print('S',round((mx-mn).z,2),round((mx-mn).x,2))
        ink_all(S,0.02); cam_ortho(Vector((0,0,3.4)),S,9)
        fr=['v0','v1','v2','v3','s0','s1'] if modo=='v' else ['b0','b1','b2','b3','c0','c1']
        if quick: fr=fr[:1]+fr[-1:]
        for f in fr: pose(f); bpy.context.view_layer.update(); render(OUT+name+'_'+f+'.png')
        print('OK',name,modo,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    q='quick' in sys.argv; chancho('chancho',False,q)
    if not q: chancho('chanchap',True)
    else: chancho('chanchap',True,True)
