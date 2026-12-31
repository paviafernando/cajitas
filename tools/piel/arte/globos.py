from props import *
OUT='/home/claude/art2/glo/'; os.makedirs(OUT,exist_ok=True)
C=[(1,0.1,0.2),(1,0.5,0.03),(0.08,0.72,0.25),(0.06,0.42,1),(0.55,0.2,1),(1,0.28,0.05),(0.03,0.7,0.68),(1,0.25,0.7),(1,0.75,0.05),(0.4,0.85,0.12)]
for i,c in enumerate(C):
    reset((190,230),24); world((0.7,0.75,0.95),0.7); sun((50,-18,-35),2.6,(1,0.96,0.88)); m=mat('g',c,0.12); 
    o=ball((0,0,0),1,m,(1,1,1.16)); o['ink']=1
    import bmesh
    bm=bmesh.new(); bm.from_mesh(o.data)
    for v in bm.verts:
        if v.co.z<0: v.co.x*=1-0.22*v.co.z**2; v.co.y*=1-0.22*v.co.z**2
    bm.to_mesh(o.data); bm.free()
    k=cyl(0.17,0.2,(0,0,-1.24),m,r2=0.05); k['ink']=.7
    h=ball((-0.42,-0.82,0.62),0.17,mat('h',(1,1,1),0.1,1.2),(1,.4,1.5)); h['noink']=1; h.rotation_euler=(0,math.radians(28),0)
    for q in [o for o in bpy.context.scene.objects if o.type=='MESH']:
        if q.get('noink')!=1: outline(q,0.05*(q.get('ink') or 1))
    cam_ortho((0,0,-0.1),2.75,4); render(OUT+'globo%d.png'%i); print('OK',i,flush=True)
