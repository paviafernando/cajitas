from fondos import *
import esc, props
from props import bx,cyl,tor
O2='/home/claude/art2/via/'; os.makedirs(O2,exist_ok=True)
def tk(o,ink=1): o['toink']=1; o['ink']=ink; o['sc']=1; return o
def cielo(port,k=10):
    start(port,k); day(); ground(); hills(port); clouds(port)
    if port: cam((0,-16,7),(0,2,7.0),58,True); M=((-7,40,11),(6,44,13))
    else: cam((0,-18,5),(0,2,5.4),46,False); M=((-20,42,13),(-2,48,15),(17,44,12))
    for x,y,h in M: inst(R+'MountainLarge_Single' if x>-5 else R+'Mountain_Group_1',(x,y,0),h=h,sat=1.2,val=1.6)
    esc.done('cielo',port,{'h':(0,20,0)})
def tira(name,W,res,elev,zc,fill,k=14):
    CACHE.clear(); s=reset(res,k,True); world((0.62,0.7,1.0),0.7); sun((42,-18,-32),2.9,(1,0.93,0.8),0.05); fill(W); inkscene(0.05)
    cam_ortho((0,0,zc),W,elev); s.render.filepath=O2+name+'.png'; bpy.ops.render.render(write_still=True); print('OK',name,flush=True)
def rep(path,x,y,h,W,rz=0,**q):
    for d in (-W,0,W):
        if abs(x+d)<W*0.75: inst(path,(x+d,y,0),h=h,rz=rz,**q)
def medio(W):
    g=box('pasto',-W,W,-1.4,9,-0.6,0,GR1,GR1,0); noisy(g.data.materials[0],GR1,GR2,2*math.pi/W*1.0)
    L=[(N+'CommonTree_1',-22,3,4.6),(V+'House_1',-18.5,5,5.2),(N+'PineTree_1',-15.5,2.6,4.6),(N+'PineTree_3',-14,4,5),(V+'Mill',-10,6,6.6),(N+'CommonTree_2',-6.4,2.8,4.2),(V+'Hay',-4.4,1.4,1.0),(V+'House_3',-1.4,5.4,5.2),(N+'CommonTree_4',2.4,3,4.4),(K+'Corn_4',4.4,1.4,1.5),(K+'Corn_4',5.3,1.6,1.6),(K+'Corn_4',6.2,1.3,1.4),(V+'Stable',9.4,5.6,4.2),(N+'PineTree_4',13,3,5),(N+'CommonTree_3',15.2,3.4,4.4),(V+'House_2',18.6,5.2,5),(N+'Bush_1',21.6,1.6,1.2),(V+'Cart',11.8,1.4,1.3)]
    for p,x,y,h in L: rep(p,x,y,h,W,rz=-10 if 'House' in p else 0)
    for i in range(int(W/2.4)): 
        x=-W/2+i*2.4+1.2
        if not (-12<x<-8 or 4<x<7): rep(PG+'Fence_Middle' if False else V+'Fence',x,0.3,1.0,W)
    random.seed(8)
    for i in range(46): rep(random.choice([N+'Grass_2',N+'Flowers',N+'Grass_Short']),random.uniform(-W/2,W/2),random.uniform(-1.2,2.5),random.uniform(.3,.5),W,rz=random.uniform(0,360),ink=.35)
def ruta(W):
    a=box('banq',-W,W,-3.6,3.6,-0.5,-0.02,(0.62,0.42,0.2),(0.4,0.25,0.12),0); r=box('asf',-W,W,-2.6,2.6,-0.5,0.03,(0.115,0.12,0.16),(0.1,0.1,0.13),0,0.95)
    for y in (-2.35,2.35): box('lin',-W,W,y-0.06,y+0.06,0,0.045,(0.95,0.95,0.98),(0.9,0.9,0.95),0)
    for i in range(-4,5): x=i*3.0; box('dash%d'%i,x-0.75,x+0.75,-0.09,0.09,0,0.045,(1,0.78,0.12),(1,0.78,0.12),0)
    p=box('p1',-W,W,3.6,6,-0.5,-0.01,GR1,GR1,0); p2=box('p2',-W,W,-9,-3.6,-0.5,-0.01,GR1,GR1,0)
    random.seed(4)
    for i in range(16): rep(random.choice([N+'Grass_2',N+'Grass_Short',N+'Flowers',N+'Rock_2']),random.uniform(-W/2,W/2),random.choice([random.uniform(-5.4,-3.9),random.uniform(3.8,4.6)]),random.uniform(.28,.5),W,rz=random.uniform(0,360),ink=.4)
WX=[-2.62,-1.31,0,1.31,2.62]; WR=0.53; ZU=3.72; ZD=2.02
def micro(name,c1,c2,stripe,k=22):
    CACHE.clear(); res=(1000,790); s=reset(res,k,True); world((0.62,0.7,1.0),0.75); sun((46,-16,-30),2.8,(1,0.95,0.86),0.05); L=7.3
    a=mat('a',c1,0.25); b=mat('b',c2,0.3); st_=mat('st',stripe,0.3); gl=mat('gl',(0.05,0.09,0.2),0.08); bl=mat('bl',(0.03,0.03,0.05),0.5); cr=mat('cr',(0.8,0.84,0.92),0.2); ye=mat('ye',(1,0.8,0.2),0.2,.6); re=mat('re',(0.9,0.05,0.05),0.2,.5)
    tk(bx((L,2.6,4.15),(0,0,2.72),a,0.42)); tk(bx((L-.25,2.5,0.5),(0,0,4.78),b,0.24)); tk(bx((L+.06,2.66,0.34),(0,0,2.86),st_,0.06),.5); tk(bx((L+.1,2.68,0.3),(0,0,0.86),b,0.1),.6)
    for x in WX: tk(tor(WR,0.085,(x,-1.3,ZU),cr,(math.pi/2,0,0)),.6); q=tk(cyl(WR,0.05,(x,-1.29,ZU),gl,(math.pi/2,0,0)),0)
    for x in WX[:3]: tk(tor(WR,0.085,(x,-1.3,ZD),cr,(math.pi/2,0,0)),.6); tk(cyl(WR,0.05,(x,-1.29,ZD),gl,(math.pi/2,0,0)),0)
    tk(bx((1.5,0.12,1.3),(2.62,-1.27,1.98),cr,0.2),.6); tk(bx((1.28,0.16,1.08),(2.62,-1.28,1.98),gl,0.16),0)      # ventana del chofer
    tk(bx((0.7,0.1,1.75),(1.32,-1.27,1.62),st_,0.12),.6); tk(bx((0.5,0.14,0.9),(1.32,-1.28,1.95),gl,0.1),0)       # puerta
    for z,h in ((ZU,1.1),(ZD+.1,1.25)): tk(bx((0.12,2.0,h),(L/2-.02,0,z),gl,0.1),.6)
    tk(ball((L/2-.05,-0.95,1.12),0.24,ye),.6); tk(bx((0.14,0.3,0.42),(-L/2+.02,-1.1,1.2),re,0.05),.5); tk(bx((0.3,2.7,0.34),(L/2,0,0.72),cr,0.12),.7); tk(bx((0.3,2.7,0.34),(-L/2,0,0.72),cr,0.12),.7)
    for x in (-2.25,2.2): tk(tor(0.86,0.13,(x,-1.27,0.72),b,(math.pi/2,0,0)),.6); tk(cyl(0.8,0.2,(x,-1.18,0.66),bl,(math.pi/2,0,0)),0)
    # valijas en el techo
    for x0,x1 in ((-2.9,1.6),): 
        for y in (-0.9,0.9): tk(cyl(0.05,x1-x0,((x0+x1)/2,y,5.35),cr,(0,math.pi/2,0)),.4)
        for x in (x0,(x0+x1)/2,x1): tk(cyl(0.05,0.36,(x,-0.9,5.18),cr),.4)
    v1=mat('v1',(0.62,0.3,0.1),0.6); v2=mat('v2',(0.1,0.55,0.85),0.5); v3=mat('v3',(1,0.72,0.1),0.5)
    tk(bx((1.5,1.2,0.85),(-2.1,0,5.5),v1,0.12)); tk(bx((0.16,1.24,0.87),(-2.5,0,5.5),v3,0.03),.3); tk(bx((0.16,1.24,0.87),(-1.7,0,5.5),v3,0.03),.3); tk(bx((1.15,1.1,0.6),(-0.65,0,5.4),v2,0.1)); tk(bx((0.95,0.9,0.5),(-0.7,0,5.93),v3,0.1)); 
    tk(ball((0.42,0,5.52),0.44,mat('pel',(0.95,0.95,1),0.3))); tk(tor(0.44,0.09,(0.42,0,5.52),mat('pr',(0.95,0.12,0.2),0.4),(math.pi/2,0,math.radians(20))),.4); tk(tor(0.42,0.09,(0.42,0,5.52),v2,(math.radians(100),math.radians(70),0)),.4); tk(bx((0.8,0.9,0.55),(1.12,0,5.37),mat('v4',(0.3,0.7,0.25),0.5),0.12))
    U=8.6; inkscene(0.055); cam_ortho((0.0,0,3.0),U,5); s.render.filepath=O2+name+'.png'; bpy.ops.render.render(write_still=True)
    if name=='micro': json.dump({'w':res[0],'h':res[1],'rad':WR/U,'alto':[[*[round(v,4) for v in proj((x,-1.33,ZU))[:2]]] for x in WX],'bajo':[[*[round(v,4) for v in proj((x,-1.33,ZD))[:2]]] for x in WX[:3]],'chofer':[round(v,4) for v in proj((2.62,-1.35,1.98))[:2]],'ruedas':[[round(v,4) for v in proj((x,-1.3,0.6))[:2]] for x in (-2.25,2.2)],'piso':round(proj((0,-1.3,0))[1],4),'rr':0.66/U},open(O2+'micro.json','w'))
    print('OK',name,flush=True)
def rueda(k=22):
    s=reset((200,200),k,True); world((0.62,0.7,1.0),0.75); sun((46,-16,-30),2.8,(1,0.95,0.86),0.05); R_=(math.pi/2,0,0)
    tk(tor(0.46,0.2,(0,0,0),mat('g',(0.035,0.035,0.05),0.7),R_)); tk(cyl(0.4,0.2,(0,0,0),mat('ll',(0.82,0.86,0.94),0.25),R_,0.03),.6); tk(cyl(0.12,0.3,(0,0,0),mat('c',(1,0.75,0.1),0.3),R_,0.03),.5)
    for i in range(5): a=i*2*math.pi/5; tk(cyl(0.075,0.24,(math.cos(a)*.25,0,math.sin(a)*.25),mat('h',(0.1,0.12,0.2),0.5),R_),.3)
    inkscene(0.055); cam_ortho((0,0,0),1.4,0); s.render.filepath=O2+'rueda.png'; bpy.ops.render.render(write_still=True); print('OK rueda',flush=True)
if __name__=='__main__':
    q=sys.argv[1:]
    if 'micro' in q: micro('micro',(0.95,0.12,0.08),(1,0.62,0.05),(1,0.95,0.85),10 if 'quick' in q else 22); rueda()
    if 'pr' in q: micro('micro_pr',(1,0.35,0.65),(0.6,0.25,0.9),(1,0.95,1))
    if 'ruta' in q: tira('ruta',12,(1200,330),22,0.0,ruta)
    if 'medio' in q: tira('medio',44,(2640,560),9,3.6,medio)
    if 'cielo' in q: cielo(False); cielo(True); print('OK cielo')
