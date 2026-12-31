# hoja de prueba de modelos
from char import *
import sys
L=sys.argv[1:]; OUT='/home/claude/art2/prev/'; os.makedirs(OUT,exist_ok=True)
reset((1500,int(300*((len(L)+4)//5))),12); lights()
n=len(L); rows=(n+4)//5
for i,p in enumerate(L):
    ob=add(G+p+'.glb'); P=parent(ob,'P%d'%i); bpy.context.view_layer.update(); mn,mx=bbox(ob); k=1.5/max(mx-mn); P.scale=(k*P.scale.x,k*P.scale.y,k*P.scale.z); x=(i%5-2)*2.2; z=-(i//5)*2.2
    c=(mn+mx)/2*k; P.location=(x-c.x,-c.y,z-c.z); print(p,[round(v,2) for v in (mx-mn)],[m.name for o in meshes(ob) for m in o.data.materials if m][:6])
    for m in meshes(ob): tweak(m,1.2,1.2)
cam_ortho((0,0,-(rows-1)*1.1),11,28,-25); bpy.context.scene.render.film_transparent=True; render(OUT+'m.png')
