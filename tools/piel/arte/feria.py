from fondos import *
import fondos, esc
def charco(x,y,rx,ry,c=(0.2,0.09,0.035)):
    pts=[]; random.seed(3); n=22
    for i in range(n): a=i/n*2*math.pi; r=1+0.10*math.sin(3*a+1)+0.06*math.sin(5*a); pts.append((x+math.cos(a)*rx*r,y+math.sin(a)*ry*r))
    b=land('borde',[(x+(p[0]-x)*1.13,y+(p[1]-y)*1.16) for p in pts],-0.3,0.05,tuple(q*1.7 for q in c),c,0.03,5)
    o=land('barro',pts,-0.3,0.09,c,c,0.02,6); m=o.data.materials[0]; m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.12; b['toink']=1; b['ink']=1; b['sc']=1
    for i in range(9):
        a=random.uniform(0,6.28); r=random.uniform(.2,.75); q=ball((x+math.cos(a)*rx*r,y+math.sin(a)*ry*r,0.08),random.uniform(.06,.16),m,(1,1,.5)); q['toink']=1; q['ink']=.4; q['sc']=1
def feria(port,pr=False,k=12,res=None):
    s=start(port,k); day()
    if res: s.render.resolution_percentage=res
    if pr: sky((1,0.8,0.9),(0.75,0.5,0.95),(1,0.8,0.95),0.65); ground('g',(0.72,0.36,0.6),(0.82,0.48,0.7)); hill(-22,46,20,9,(0.8,0.45,0.75),'h1'); hill(7,52,26,8,(0.7,0.42,0.85),'h2'); hill(30,46,20,11,(0.85,0.5,0.75),'h3')
    else: ground(); hills(port)
    clouds(port); mud=(0.2,0.09,0.035) if not pr else (0.28,0.1,0.2)
    F=V+'Fence'
    if port:
        cam((0,-19,8.2),(0,1.0,-2.6),58,True); px,py=0,0.2; charco(px,py,3.4,1.5,mud)
        inst(V+'MarketStand_1',(-5.4,9,0),h=3.6,rz=14); inst(V+'MarketStand_2',(5.4,9.4,0),h=3.6,rz=-14); inst(V+'Gazebo',(0.4,15,0),h=6,rz=10); tree('CommonTree_1',-7.6,14,6); tree('CommonTree_2',7.8,14.5,6)
        for i in range(-3,4): inst(F,(i*2.1,6.2,0),h=1.15,rz=0)
        inst(V+'Hay',(-5.0,2.2,0),h=1.2,rz=20); inst(V+'Barrel',(5.0,2.4,0),h=1.4); inst(V+'Bags',(6.0,1.2,0),h=.9)
        grass_bits(26,(-6,6),(2.6,6),[],3); grass_bits(36,(-6,6),(-12,-2.2),[],4)
    else:
        cam((0,-19,5.4),(0,1.4,3.2),46,False); px,py=-4.7,-1.0; charco(px,py,3.3,1.3,mud)
        inst(V+'MarketStand_1',(-11.6,8,0),h=4,rz=16); inst(V+'MarketStand_2',(9.4,8.4,0),h=4,rz=-14); inst(V+'Gazebo',(1.6,14,0),h=6.4,rz=10); inst(V+'Bell_Tower',(-6,19,0),h=8.6); tree('CommonTree_1',-15,12,6.4); tree('CommonTree_2',14.6,10,6); tree('CommonTree_3',6.4,16,5.6)
        for i in range(-8,9): inst(F,(i*2.1,5.4,0),h=1.15,rz=0)
        inst(V+'Hay',(-11.0,-0.4,0),h=1.4,rz=20); inst(V+'Barrel',(11,-1.6,0),h=1.5); inst(V+'Bags',(9.2,-2.6,0),h=1)
        grass_bits(44,(-14,14),(-6,5),[(px-4,px+4,py-2,py+2)],3)
    if pr:
        for mm in list(bpy.data.materials):
            if any(q in mm.name for q in ('Leaves','Green')): setcol(mm.name,(1,0.45,0.7))
            if any(q in mm.name for q in ('Roof','Red')): setcol(mm.name,(0.85,0.3,0.75))
    esc.done('feria'+('_pr' if pr else ''),port,{'barro':(px,py,0.09)})
if __name__=='__main__':
    q='quick' in sys.argv
    for p in (True,False): feria(p,False,6 if q else 12,40 if q else None); print('OK',p,flush=True)
    if not q:
        for p in (True,False): feria(p,True); print('OK pr',p,flush=True)
