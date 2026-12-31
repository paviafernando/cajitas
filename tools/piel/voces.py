# Junta las frases grabadas en paquetes (un archivo por tema e idioma) y anota dónde está cada una
import json,re,os,glob,hashlib
LIM=lambda t: re.sub(r'\s+',' ',re.sub(r'[¡!¿?.,;:…"“”()«»—–]',' ',t.lower())).strip()
def voces(juego,dst,alias=lambda x:[]):
    L=json.load(open(f'/home/claude/kit/voz/{juego}.json')); [x.update(h=hashlib.md5((x['l']+x['d']).encode()).hexdigest()[:12]) for x in L]; O=f'/home/claude/kit/voz/out_{juego}/'; os.makedirs(dst,exist_ok=True); [os.remove(f) for f in glob.glob(dst+'/*.mp3')]; I={'es':{},'en':{}}; P={}; pos={}
    for x in L:
        f=O+x['h']+'.mp3'
        if not os.path.exists(f): continue
        p=x['l']+'-'+x['p']; k=(p,x['h'])
        if k not in pos: d=open(f,'rb').read(); b=P.setdefault(p,bytearray()); pos[k]=[p,len(b),len(d)]; b+=d
        for t in [x['t']]+alias(x):
            t=LIM(t)
            if t not in I[x['l']]: I[x['l']][t]=pos[k]
    for p,b in P.items(): open(f'{dst}/{p}.mp3','wb').write(b)
    return I,sum(len(b) for b in P.values())
def guarda(I,f):
    # compacto: {es:{paquete:{texto:[pos,largo]}}} → se desarma al cargar
    C={}
    for l in I:
        C[l]={}
        for t,(p,a,n) in I[l].items(): C[l].setdefault(p,{})[t]=[a,n]
    open(f,'w').write('/* generado: frases grabadas del narrador */\n(function(){var C='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';var V=window.VOZ={};for(var l in C){V[l]={};for(var p in C[l])for(var t in C[l][p])V[l][t]=[p].concat(C[l][p][t]);}})();\n')
