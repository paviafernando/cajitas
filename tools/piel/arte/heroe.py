import cast
from cast import *
OUT='/home/claude/art2/her/'; os.makedirs(OUT,exist_ok=True)
def heroe(name,path,hs=3.0,cols=None,flat=0.62,wide=1.12,eye=0.043,extra=None,dirs=(('d',-90+14),('r',-8),('u',90+12)),elev=30,quick=False,sets='iwp',res=300,S=2.12):
    for dn,az in dirs:
        t=time.time(); reset((res,res),18); lights(); ob=add(path); a=arm(ob); a.data.pose_position='REST'; bpy.context.view_layer.update()
        for m in meshes(ob): weld(m,0.0001); smooth(m,0); tweak(m,1.3,1.35)
        for k,v in (cols or {}).items(): setcol(k,v)
        f=mat_center(ob,('Eye',)); z=1.7; y=-0.142
        if f: z=f[0][0].z; y=min(c.y for c,n in f)
        cartoon_eyes(a,'Head',[(Vector((0.05,y+0.006,z)),Vector((0.12,-1,0))),(Vector((-0.05,y+0.006,z)),Vector((-0.12,-1,0)))],eye)
        if extra: extra(a,z,y)
        a.data.pose_position='POSE'; freeze(a); P=finish(ob,az); P.scale=(wide,wide,flat); base={b.name:b.matrix_basis.copy() for b in a.pose.bones}
        def pose(k,i):
            for b in a.pose.bones: b.matrix_basis=base[b.name]
            a.pose.bones['Head'].scale=(hs,hs/flat,hs)
            for s_ in 'LR':
                b=a.pose.bones.get('Hand.'+s_)
                if b: b.scale=(1.7,)*3
            q=math.sin(i/4*2*math.pi+0.6)
            def R(n,ax,g):
                b=a.pose.bones.get(n)
                if not b: return
                bpy.context.view_layer.update(); M_=b.matrix.copy(); h=M_.to_translation(); v={'X':Vector((1,0,0)),'Y':Vector((0,1,0)),'Z':Vector((0,0,1))}[ax]; v=a.matrix_world.to_3x3().inverted()@(P.rotation_euler.to_matrix()@v); r=Matrix.Rotation(math.radians(g),4,v.normalized()); b.matrix=Matrix.Translation(h)@r@Matrix.Translation(-h)@M_; bpy.context.view_layer.update()
            D=(('L',1),('R',-1))
            if k in 'wp':
                for s_,sg in D: R('UpperLeg.'+s_,'X',-36*q*sg); R('LowerLeg.'+s_,'X',max(0,-q*sg)*42+4)
            if k=='i':
                for s_,sg in D: R('UpperArm.'+s_,'Y',sg*(66-i*5)); R('LowerArm.'+s_,'X',-14)
            elif k=='w':
                for s_,sg in D: R('UpperArm.'+s_,'Y',sg*66); R('UpperArm.'+s_,'X',40*q*sg); R('LowerArm.'+s_,'X',-26)
            elif k=='p':
                for s_,sg in D: R('UpperArm.'+s_,'Y',sg*12); R('UpperArm.'+s_,'Z',-sg*80); R('Hand.'+s_,'X',-62)
                R('Torso' if a.pose.bones.get('Torso') else 'Abdomen','X',10)
            elif k=='c':
                for s_,sg in D: R('UpperArm.'+s_,'Y',-sg*(48+i*16)); R('LowerArm.'+s_,'Y',-sg*(12+i*8))
        pose('i',0); bpy.context.view_layer.update(); mn,mx=bbox([o for o in bpy.context.scene.objects]); P.location=(0,0,-mn.z); print('alto',round((mx-mn).z,2),round((mx-mn).x,2))
        ink_all(S,0.02); cam_ortho(Vector((0,0,S*0.39)),S,elev)
        fr=[(k,i) for k,n in (('i',2),('w',4),('p',4),('c',2)) if k in sets for i in range(n) if not(k=='c' and dn!='d')]
        if quick: fr=[('i',0),('p',1)]
        for k,i in fr: pose(k,i); bpy.context.view_layer.update(); render(OUT+f'{name}_{dn}_{k}{i}.png')
        print('OK',name,dn,round(time.time()-t,1),flush=True)
PUSH=(-75,0,90,0,0)
H={'obrero':dict(path=M+'Worker.glb',cols={'Skin':(1,0.62,0.42)}),
   'princesa':dict(S=2.32,path=WN+'Formal.glb',extra=crown(0.17,0.08),cols={'LimeGreen':(1,0.35,0.7),'Red':(1,0.62,0.12),'Skin':(1,0.7,0.55)})}
if __name__=='__main__':
    q='quick' in sys.argv
    for k in [x for x in sys.argv[1:] if x in H] or H: heroe(k,quick=q,sets='iwpc',**H[k])
