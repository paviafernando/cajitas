# Arma una tipografía de emojis (sbix) con dibujos 3D: Fluent Emoji 3D (Microsoft, MIT) + los íconos de Triples.
# uso: emofont.py salida.ttf archivo1 archivo2 …   (junta los emojis que aparecen en esos archivos)
import sys,re,os,io,glob
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.sbixStrike import Strike
from fontTools.ttLib.tables.sbixGlyph import Glyph as SG
from fontTools.pens.ttGlyphPen import TTGlyphPen
FE='/home/claude/src3d/fe/package/assets/'; UI='/home/claude/kit/ui/'
M={'🏠':'inicio','⚙':'opciones','👑':'coronaI','🔊':'sonido','🔇':'mudo','🤐':'mudo','🎵':'musica','🎶':'musica','⏸':'pausa','⛶':'pantalla','🗗':'pantalla','🪙':'monedaI','➕':'nuevo','✏':'editar','⭐':'estrella','🔒':'candado','✔':'ok','✓':'ok','✅':'ok','▶':'jugar','🎯':'practica','🏆':'concurso','🐣':'facil','🎤':'voz_no','↩':'volver','←':'volver','↶':'deshacer','🔄':'rotar','🗑':'basura','❌':'no','✖':'no',
 '🦄':'a_unicornio','🐱':'a_gato','🐶':'a_perro','🦊':'a_zorro','🐼':'a_panda','🐸':'a_rana','🦁':'a_leon','🐵':'a_mono','🐧':'a_pinguino','🐰':'a_conejo','🐯':'a_tigre','🐻':'a_oso','🐨':'a_koala','🐙':'a_pulpo','🦖':'a_dino','🐝':'a_abeja'}
RE=re.compile('(?:[\U0001F1E6-\U0001F1FF]{2})|(?:[\U0001F000-\U0001FAFF\u2190-\u21FF\u2300-\u27BF\u2B00-\u2BFF\u26F6\u2630](?:[\U0001F3FB-\U0001F3FF])?\uFE0F?(?:\u200D[\U0001F000-\U0001FAFF\u2600-\u27BF]\uFE0F?)*)')
def path(e):
    b=e.replace('\uFE0F','')
    if b in M and os.path.exists(UI+M[b]+'.webp'): return UI+M[b]+'.webp'
    h=['%04x'%ord(c) for c in e]; hb=['%04x'%ord(c) for c in b]
    for x in ('-'.join(h),'-'.join(hb),'-'.join(hb)+'-fe0f',hb[0]+'-fe0f-'+'-'.join(hb[1:])):
        if os.path.exists(FE+x+'.webp'): return FE+x+'.webp'
    c=[f for f in os.listdir(FE) if f[:-5].replace('-fe0f','')=='-'.join(hb)]
    return FE+c[0] if c else None
def png(p,z=128):
    a=Image.open(p).convert('RGBA'); a.thumbnail((z-6,z-6),Image.LANCZOS); o=Image.new('RGBA',(z,z)); o.paste(a,((z-a.width)//2,(z-a.height)//2)); q=o.quantize(256,Image.Quantize.FASTOCTREE,dither=Image.Dither.FLOYDSTEINBERG); b=io.BytesIO(); q.save(b,'PNG',optimize=True); return b.getvalue()
def build(out,seqs):
    names=['.notdef','vacio']; cmap={0x200D:'vacio',0xFE0F:'vacio'}; img={}; lig=[]; miss=[]
    for e in sorted(seqs):
        b=e.replace('\uFE0F',''); n='e'+'_'.join('%x'%ord(c) for c in b)
        if n in img: continue
        p=path(e)
        if not p: miss.append(e); continue
        names.append(n); img[n]=png(p)
        if len(b)==1: cmap[ord(b)]=n
        else: lig.append((b,n))
    for b,n in lig:
        for c in b:
            if ord(c) not in cmap: g='c%x'%ord(c); names.append(g); cmap[ord(c)]=g
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(names); fb.setupCharacterMap(cmap)
    def box(w):
        p=TTGlyphPen(None)
        if w:
            p.moveTo((0,-180)); p.lineTo((0,-180)); p.lineTo((1200,1020)); p.closePath()
        return p.glyph()
    fb.setupGlyf({n:box(n in img) for n in names}); fb.setupHorizontalMetrics({n:((0,0) if n=='vacio' else (1240 if n in img else 0,0)) for n in names}); fb.setupHorizontalHeader(ascent=950,descent=-250)
    fb.setupNameTable({'familyName':'PF Emoji','styleName':'Regular'}); fb.setupOS2(sTypoAscender=950,sTypoDescender=-250,usWinAscent=1020,usWinDescent=250); fb.setupPost(isFixedPitch=0)
    if lig:
        g=lambda c:cmap[ord(c)]
        L=sorted(lig,key=lambda x:-len(x[0])); t='feature ccmp {\n'
        vs=[n for n in names if n not in('.notdef','vacio')]
        t+=' lookup L { \n'+''.join('  sub '+' '.join(g(c) for c in b)+' by '+n+';\n' for b,n in L)+''.join('  sub '+' '.join(sum([[g(c)]+(['vacio'] if i in vsp else []) for i,c in enumerate(b)],[]))+' by '+n+';\n' for b,n in L for vsp in ([len(b)-1],[0],[0,len(b)-1]) if '\u200d' in b)+' } L;\n} ccmp;\n'
        fb.addOpenTypeFeatures(t)
    s=newTable('sbix'); s.version=1; s.flags=1; s.numStrikes=1; k=Strike(ppem=107,resolution=72)
    for n in names: k.glyphs[n]=SG(glyphName=n,graphicType='png ',imageData=img[n],originOffsetX=0,originOffsetY=-20) if n in img else SG(glyphName=n)
    s.strikes={107:k}; fb.font['sbix']=s; fb.save(out)
    print(out,len(img),'dibujos',os.path.getsize(out)//1024,'KB','faltan:',miss)
if __name__=='__main__':
    S=set()
    for f in sys.argv[2:]: S|=set(RE.findall(open(f,encoding='utf8').read()))
    S|={'🇦🇷','🇬🇧','🔁','🔊','🔄'}
    build(sys.argv[1],S)
