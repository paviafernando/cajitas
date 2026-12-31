# Junta los cuadros de cada personaje en una hoja (webp) y anota medidas para piel.js
import json,glob,re,os,sys
from PIL import Image
H='/home/claude/art2/her/'
def hoja(nombre,archivos,ax,ay,alto,out,h=220,cols=6,q=86):
    """archivos: [(anim, ruta)]; ax,ay: dónde están los pies (0..1); alto: alto del personaje (0..1)"""
    I=[Image.open(f).convert('RGBA') for _,f in archivos]; W,Hh=I[0].size; bb=None
    for i in I:
        b=i.getbbox(); bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    bb=(max(0,bb[0]-2),max(0,bb[1]-2),min(W,bb[2]+2),min(Hh,bb[3]+2)); k=min(1,h/(bb[3]-bb[1])); w,hh=round((bb[2]-bb[0])*k),round((bb[3]-bb[1])*k); n=len(I); rows=(n+cols-1)//cols; o=Image.new('RGBA',(w*cols,hh*rows)); a={}
    for i,(an,_) in enumerate(archivos): o.paste(I[i].crop(bb).resize((w,hh),Image.LANCZOS),(i%cols*w,i//cols*hh)); a.setdefault(an,[]).append(i)
    o.save(f'{out}/{nombre}.webp',quality=q,method=6); return dict(w=w,h=hh,cols=cols,ax=round((ax*W-bb[0])*k,1),ay=round((ay*Hh-bb[1])*k,1),alto=round(alto*Hh*k,1),a=a)
def acertijos(nombre,out,quien=None):
    """reusa una hoja de Acertijos"""
    s=open('/home/claude/acertijos/js/arte.js').read(); m=json.loads(re.search(r'window\.ARTE=(\{.*\});?\s*$',s,re.S).group(1))['c'][nombre]; Image.open(f'/home/claude/acertijos/img/c/{nombre}.webp').save(f'{out}/{quien or nombre}.webp',quality=88,method=6)
    return dict(w=m['w'],h=m['h'],cols=m['cols'],ax=m['ax'],ay=m['ay'],alto=round(m['ht']/m['u'],1),a=m['a'])
def heroe(n,S,out,quien=None,h=230):
    F=[]
    for d in 'dru':
        for k in ('i0','i1','w0','w1','w2','w3','p0','p1','p2','p3')+(('c0','c1') if d=='d' else ()):
            F.append((d+k[0],f'{H}{n}_{d}_{k}.png'))
    m=hoja(n,F,.5,.5+.39*.866,1.81*.9/S,out,h); m['a']['i']=m['a']['ri']; m['a']['w']=m['a']['rw']; m['a']['c']=m['a']['dc']; return m
