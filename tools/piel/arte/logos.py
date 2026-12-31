from props import *
OUT='/home/claude/art2/logo/'; os.makedirs(OUT,exist_ok=True)
def logo(txt,out,cols=((1,0.62,0.04),(1,0.2,0.03)),blue=(0.02,0.16,0.75),arc=0.9,tilt=9):
    reset((1400,560),32); world((0.7,0.7,0.95),0.9); sun((48,-10,-30),3.0,(1,0.96,0.9)); 
    f=bpy.data.fonts.load(FONT); m=mat('face',cols[0],0.3); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*cols[1],1); r.color_ramp.elements[1].color=(*cols[0],1); r.color_ramp.elements[0].position=0.12; r.color_ramp.elements[1].position=0.62
    e=r.color_ramp.elements.new(0.85); e.color=(1,0.86,0.25,1); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Y'],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    sd=mat('side',blue,0.4); xs=0; ls=[]
    for ch in txt:
        if ch==' ': xs+=0.35; continue
        c=bpy.data.curves.new('t','FONT'); c.body=ch; c.font=f; c.size=2; c.extrude=0.34; c.bevel_depth=0.05; c.bevel_resolution=3; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); o=bpy.data.objects.new('L',me); bpy.context.collection.objects.link(o)
        me.materials.clear(); me.materials.append(m); me.materials.append(sd)
        for p in me.polygons: p.material_index=0 if p.normal.z>0.35 else 1
        w=o.dimensions.x; mnx=min(v.co.x for v in me.vertices); ls.append((o,xs-mnx,w)); xs+=w+0.07
    T=xs-0.07
    for i,(o,x,w) in enumerate(ls):
        cx=x+min(v.co.x for v in o.data.vertices)+w/2-T/2; t=cx/(T/2); y=arc*(1-t*t)*0.55; a=-t*math.radians(tilt)
        k=1+0.16*t*t; o.scale=(k,k,1); o.rotation_euler=(math.radians(90),0,0); piv=Vector((cx,0,y)); o.rotation_euler=Euler((math.radians(90),0,0)); 
        M_=Matrix.Translation(piv)@Matrix.Rotation(-a if False else a,4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Scale(k,4)@Matrix.Translation(Vector((-(min(v.co.x for v in o.data.vertices)+w/2),-0.7,0))); o.matrix_world=M_; o['ink']=1
    bpy.context.view_layer.update(); mn,mx=bbox([o for o,_,_ in ls]); ink_all(T,0.0065)
    cam_ortho((mn+mx)/2+Vector((0,0,-0.1)),(mx-mn).x*1.09,-24,0); bpy.context.scene.render.resolution_x=1400; bpy.context.scene.render.resolution_y=int(1400*((mx-mn).z+1.1)/((mx-mn).x*1.09)); render(OUT+out+'.png'); print('OK',out,flush=True)

OR=((1,0.62,0.04),(1,0.2,0.03)); VI=((1,0.42,0.72),(0.95,0.1,0.35)); VE=((0.55,0.95,0.2),(0.05,0.6,0.15))
L={'cajitas':[('CAJITAS','caj_es',OR,(0.45,0.16,0.03)),('BOXES','caj_en',OR,(0.45,0.16,0.03)),('REGALITOS','reg_es',VI,(0.4,0.08,0.7)),('LITTLE GIFTS','reg_en',VI,(0.4,0.08,0.7))],
 'palabras':[('PALABRA','pal1_es',VI,(0.25,0.08,0.7)),('SECRETA','pal2_es',OR,(0.25,0.08,0.7)),('SECRET','pal1_en',VI,(0.25,0.08,0.7)),('WORD','pal2_en',OR,(0.25,0.08,0.7))],
 'rosco':[('ROSCO','ros1_es',OR,(0.02,0.2,0.7)),('VIAJERO','ros2_es',VE,(0.02,0.2,0.7)),('ROAD TRIP','ros1_en',VE,(0.02,0.2,0.7)),('ROSCO','ros2_en',OR,(0.02,0.2,0.7))]}
for k in (sys.argv[1:] or L):
    for t,o,c,b in L[k]:
        if not os.path.exists(OUT+o+'.png'): logo(t,o,c,b,0.5 if o[3]=='2' or o[:4] in('pal2','ros2') else 0.9)
