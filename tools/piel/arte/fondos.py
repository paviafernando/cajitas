from esc import *
import esc
esc.OUT='/home/claude/art2/bg/'; OUT=esc.OUT
N='nature_pack/'; D='modular_dungeon_1/'; PG='platformer_game_pack/'; V='medieval_village_pack/'; R='real_time_strategy_pack/'; K='crops_pack/'
def g(c1,c2,sc=0.25):
    n=land('g',[(-60,-60),(60,-60),(60,60),(-60,60)],-1,0,c1,c1,0,2); noisy(n.data.materials[0],c1,c2,sc,3); return n
W={
 'granja':dict(c=((0.12,0.36,0.05),(0.2,0.46,0.08)),big=[(N+'CommonTree_1',2.8),(N+'CommonTree_3',2.6),(V+'Cart',1.3),(K+'Wheat_4',1.0),(K+'Corn_4',1.5),(N+'BushBerries_1',1.0),(V+'Barrel',1.0)],sm=[(K+'Pumpkin_Harvested',0.5),(N+'Flowers',0.35),(N+'Grass_2',0.4),(N+'Grass_Short',0.3),(K+'Lettuce_Harvested',0.35),(N+'Rock_2',0.3)]),
 'bosque':dict(c=((0.035,0.2,0.05),(0.06,0.28,0.07)),big=[(N+'PineTree_1',3.6),(N+'PineTree_3',3.2),(N+'PineTree_4',3.4),(N+'TreeStump_Moss',0.8),(N+'WoodLog_Moss',0.7),(N+'Rock_Moss_3',1.1),(N+'Bush_1',1.0)],sm=[(K+'Mushroom_Harvested',0.45),(N+'Plant_1',0.45),(N+'Grass_2',0.4),(N+'Flowers',0.35),(N+'Plant_3',0.5),(N+'Rock_Moss_1',0.3)]),
 'deposito':dict(c=((0.2,0.21,0.27),(0.27,0.28,0.34)),big=[(R+'Crate_Stack1',1.5),(R+'Crate_Stack2',1.6),(R+'Crate_Big_Stack2',1.6),(D+'Barrel',1.1),(D+'Barrel2',1.1),(PG+'Cube_Crate',1.1),(R+'Logs',0.9)],sm=[(D+'Bucket',0.5),(R+'Crate',0.6),(D+'Brick',0.2),(R+'Barrel',0.7)]),
 'castillo':dict(c=((0.13,0.12,0.2),(0.18,0.17,0.27)),big=[(D+'Column',2.6),(D+'Column2',2.6),(D+'Chest',0.9),(D+'Woodfire',0.6),(D+'Pedestal',0.9),(D+'Vase',0.9),(D+'Statue_Horse',1.8)],sm=[(D+'Bag_Coins',0.45),(D+'Brick',0.2),(D+'Vase',0.6),(D+'Skull',0.35),(N+'Rock_1',0.35)]),
 'nieve':dict(c=((0.62,0.74,0.92),(0.75,0.85,0.98)),big=[(N+'PineTree_Snow_1',3.6),(N+'PineTree_Snow_3',3.2),(N+'PineTree_Snow_4',3.4),(N+'Rock_Snow_3',1.1),(N+'WoodLog_Snow',0.7),(N+'TreeStump_Snow',0.8),(N+'Bush_Snow_1',1.0)],sm=[(N+'Rock_Snow_1',0.35),(N+'Rock_Snow_5',0.4),(N+'Bush_Snow_2',0.5)]),
 'princesa':dict(c=((0.72,0.36,0.62),(0.82,0.48,0.72)),big=[(N+'CommonTree_1',2.8,'p'),(N+'CommonTree_3',2.6,'p'),(PG+'Heart',0.9),(PG+'Gem_Pink',0.8),(PG+'Gem_Blue',0.8),(N+'BushBerries_1',1.0,'p'),(PG+'Star',0.9)],sm=[(N+'Flowers',0.4),(N+'Flowers',0.45),(K+'Flower_4',0.5),(PG+'Gem_Pink',0.3),(K+'Mushroom_Harvested',0.4)]),
}
def fondo(w,port,k=9):
    c=W[w]; s=start(port,k)
    if w=='castillo': sky((0.3,0.3,0.5),(0.3,0.3,0.5),(0.5,0.5,0.9),0.55); sun((40,-14,-30),1.7,(1,0.9,0.95),0.05)
    else: sky((0.6,0.8,1),(0.6,0.8,1),(0.62,0.7,1.0),0.5); sun((40,-14,-30),2.5,(1,0.95,0.85),0.05)
    g(*c['c']); HX,HY=(6.2,11.0*1.155) if port else (11.0,6.2*1.155)
    ax,ay=(4.0,7.6) if port else (6.6,4.4)
    random.seed(sum(map(ord,w))+port); used=[]
    def place(L,n,gap,inn,ks=1):
        t=0; m=0
        while m<n and t<4000:
            t+=1; x,y=random.uniform(-HX-0.5,HX+0.5),random.uniform(-HY-1.2,HY+0.5)
            if abs(x)<ax-inn and -ay+inn<y<ay-inn: continue
            if any((x-q[0])**2+(y-q[1])**2<(gap+q[2])**2 for q in used): continue
            used.append((x,y,gap)); e=L[m%len(L)]; col={'Leaves':(1,0.42,0.68),'Green':(1,0.42,0.68),'DarkGreen':(0.95,0.3,0.6),'LightGreen':(1,0.6,0.8)} if len(e)>2 else None
            try: inst(e[0],(x,y,0),h=e[1]*ks*random.uniform(.85,1.15),rz=random.uniform(0,360) if e[1]<1.2 else random.uniform(-35,35),ink=0.9 if e[1]>0.7 else 0.5,sat=1.5,val=1.75)
            except Exception as ex: print('falta',e[0],ex)
            m+=1
    big=c['big'][:]; random.shuffle(big); place(big,20 if not port else 20,0.95,0); place(c['sm'],46,0.36,1.0)
    if w=='princesa':
        for mm in bpy.data.materials:
            if any(q in mm.name for q in ('Leaves','Green')) and 'Grass' not in mm.name: setcol(mm.name,(1,0.45,0.7))
    cam_ortho((0,0,0),22 if not port else 22,60); 
    done('t_'+w,port,{'c':(0,0,0)},0.05)
def menu(port,pr=False,k=12):
    start(port,k); day()
    if pr: sky((1,0.8,0.9),(0.75,0.5,0.95),(1,0.8,0.95),0.65)
    if pr: ground('g',(0.72,0.36,0.6),(0.82,0.48,0.7))
    else: ground()
    if not pr: hills(port)
    else: hill(-22,46,20,9,(0.8,0.45,0.75),'h1'); hill(7,52,26,8,(0.7,0.42,0.85),'h2'); hill(30,46,20,11,(0.85,0.5,0.75),'h3')
    clouds(port); 
    if not pr: path([(-30,-7),(30,-7),(30,2.0),(-30,2.0)],0,(0.62,0.42,0.2))
    else: path([(-30,-7),(30,-7),(30,2.0),(-30,2.0)],0); setcol('path_t',(0.95,0.75,0.88)); setcol('path_s',(0.8,0.5,0.7))
    CR='platformer_pack/Crate'
    def pile(x,y,rows,s=1.35):
        for r,n in enumerate(rows):
            for i in range(n):
                if not pr: inst(CR,(x+(i-(n-1)/2)*s*1.04,y,r*s),h=s,rz=random.uniform(-6,6),sat=1.3,val=1.9)
                else: regalo((x+(i-(n-1)/2)*s*1.04,y,r*s),s,random.choice([((0.1,0.55,0.95),(1,0.85,0.15)),((0.62,0.25,0.9),(1,0.45,0.7)),((0.05,0.72,0.62),(1,0.3,0.45)),((1,0.7,0.06),(1,0.18,0.5))]))
    random.seed(5)
    if port:
        cam((0,-15.5,5.0),(0,1.4,3.6),58,True); pile(-2.9,4.4,[2,1]); pile(3.2,4.8,[2,2,1]); 
        if not pr: inst(V+'Mill',(-3.4,17,0),h=8.5,rz=-20); inst(V+'House_1',(4.8,15,0),h=6,rz=-20)
        else: inst(V+'Bell_Tower',(-3.6,16,0),h=9,rz=-20); inst(V+'House_1',(4.8,15,0),h=6,rz=-20)
        tree('CommonTree_1',-6.2,9,5); tree('CommonTree_2',6.6,9.6,5); grass_bits(24,(-6,6),(2.4,9),[],3); grass_bits(10,(-5,5),(-11,-7.4),[],4)
    else:
        cam((0,-16.5,4.6),(0,1.4,3.1),44,False); pile(-7.0,3.4,[3,2,1]); pile(7.2,3.6,[3,2,1]); pile(3.9,5.6,[1])
        if not pr: inst(V+'Mill',(-3.6,17,0),h=8.5,rz=-20); inst(V+'House_1',(5.0,15.5,0),h=6,rz=-20); inst(V+'House_3',(13,15,0),h=5.6,rz=-24)
        else: inst(V+'Bell_Tower',(-4.2,17,0),h=9.5,rz=-20); inst(V+'House_1',(5.0,15.5,0),h=6,rz=-20); inst(V+'House_3',(13,15,0),h=5.6,rz=-24)
        tree('CommonTree_1',-13.4,8,5.4); tree('CommonTree_2',13.4,9,5.4); tree('PineTree_1',-9,13,6); grass_bits(40,(-14,14),(2.4,9),[],3); grass_bits(14,(-10,10),(-9,-7.3),[],4)
    if pr:
        for mm in list(bpy.data.materials):
            if any(q in mm.name for q in ('Leaves','Green')): setcol(mm.name,(1,0.45,0.7))
            if any(q in mm.name for q in ('Roof','Red')): setcol(mm.name,(0.85,0.3,0.75))
    y=-1.4; done('menu_'+('princesa' if pr else 'caja'),port,{'p':[(-6,y,0),(6,y,0),(-3,y,0),(3,y,0)]})
def regalo(loc,s,cols):
    from props import bx,tor
    def add_(o,ink=1): o['toink']=1; o['ink']=ink; return o
    i=str(cols[0]); m=mat('g'+i,cols[0],0.4); r=mat('r'+str(cols[1]),cols[1],0.35); x,y,z=loc
    add_(bx((s*.9,s*.9,s*.76),(x,y,z+s*.38),m,0.06)); add_(bx((s,s,s*.24),(x,y,z+s*.87),m,0.06)); add_(bx((s*.2,s*.94,s*.76),(x,y,z+s*.385),r,0.02),.3); add_(bx((s*.94,s*.2,s*.76),(x,y,z+s*.385),r,0.02),.3); add_(bx((s*.21,s*1.02,s*.26),(x,y,z+s*.87),r,0.02),.3); add_(bx((s*1.02,s*.21,s*.26),(x,y,z+s*.87),r,0.02),.3)
    for q in (-1,1): o=add_(tor(s*.16,s*.06,(x+q*s*.17,y,z+s*1.07),r,(math.radians(90),0,math.radians(q*12))),.6); o.scale=(1.2,.8,1)
if __name__=='__main__':
    import time
    for a in sys.argv[1:]:
        n,o=a.split(':'); t=time.time()
        for p in o:
            if n=='menu': menu(p=='p')
            elif n=='menupr': menu(p=='p',True)
            else: fondo(n,p=='p')
            print('OK',n,p,round(time.time()-t,1),flush=True)
