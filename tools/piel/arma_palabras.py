import sys,os,shutil,json,glob; sys.path.insert(0,'/home/claude/kit'); from hojas import *; from voces import *; import emofont
D='/home/claude/palabras/'; R=D+'piel/'; K='/home/claude/kit/piel/'; A2='/home/claude/art2/'
for d in ('img','sfx','music','voz','e'): os.makedirs(R+d,exist_ok=True)
shutil.copytree(K+'fonts',R+'fonts',dirs_exist_ok=True)
for f in ('piel.js','piel.css'): shutil.copy(K+f,R+f)
for s in 'tecla bien mal globo barro gana pierde moneda turno sobre magia baja sube aplauso confeti brillo toque'.split(): shutil.copy(K+f'sfx/{s}.mp3',R+f'sfx/{s}.mp3')
for s in ('feria','globos'): shutil.copy(K+f'music/{s}.mp3',R+f'music/{s}.mp3')
def ch(n):
    F=[(k[0],f'{A2}cer/{n}_{k}.png') for k in ('v0','v1','v2','v3','s0','s1','b0','b1','b2','b3','c0','c1')]; return hoja(n,F,.5,.7998,4.88*.988/11.2,R+'img',h=230)
A={'chancho':ch('chancho'),'chanchap':ch('chanchap'),'cerdo':acertijos('cerdo',R+'img'),'oveja':acertijos('oveja',R+'img'),'huesito':acertijos('huesito',R+'img')}
J=json.load(open(A2+'bg/scenes.json')); A['barro']={'l':J['feria']['L']['barro'][:2],'p':J['feria']['P']['barro'][:2]}
for f in glob.glob(A2+'glo/*.png'): i=Image.open(f); i=i.crop(i.getbbox()); i.thumbnail((150,190),Image.LANCZOS); i.save(R+'img/'+os.path.basename(f)[:-4]+'.webp',quality=88,method=6)
for n in ('feria_l','feria_p','feria_pr_l','feria_pr_p'):
    if os.path.exists(A2+f'bg/{n}.png'): Image.open(A2+f'bg/{n}.png').convert('RGB').save(R+f'img/{n}.webp',quality=80,method=6)
for f in ('pal1_es','pal2_es','pal1_en','pal2_en'):
    i=Image.open(A2+f'logo/{f}.png').convert('RGBA'); i=i.crop(i.getbbox()); i.thumbnail((760,420),Image.LANCZOS); i.save(R+f'img/{f}.webp',quality=88,method=6)
open(R+'arte.js','w').write('/* generado: hojas de personajes */\nwindow.ARTE_PIEL='+json.dumps(A,separators=(',',':'))+';\n')
for a,b in (('chancho','barro'),('chanchap','barrop')):
    i=Image.open(A2+f'cer/{a}_c0.png').convert('RGBA'); i.crop(i.getbbox()).save(R+f'img/{b}.webp',quality=90,method=6)
# dibujos de las palabras y las figuritas, en grande
import subprocess
E_=json.loads(subprocess.run(['node','-e','''global.window={};require('/home/claude/palabras/words.js');const S=new Set(['🐷','🎈','🤫']);for(const c in window.PS_WORDS)window.PS_WORDS[c].split('|').map(s=>s.trim()).filter(Boolean).forEach(s=>S.add(s.slice(s.lastIndexOf(' ')+1)));const h=require('fs').readFileSync('/home/claude/palabras/index.html','utf8');for(const m of h.matchAll(/items: '([^']+)'/g))for(const g of new Intl.Segmenter().segment(m[1]))S.add(g.segment);console.log(JSON.stringify([...S]))'''],capture_output=True,text=True).stdout)
emofont.M={}; falta=[]; tot=0
for e in E_:
    p=emofont.path(e); h='-'.join('%x'%ord(c) for c in e if c!='\uFE0F')
    if not p: falta.append(e); continue
    i=Image.open(p).convert('RGBA'); i.thumbnail((200,200),Image.LANCZOS); i.save(R+f'e/{h}.webp',quality=84,method=5); tot+=os.path.getsize(R+f'e/{h}.webp')
print('dibujos',len(E_),tot//1024,'KB faltan',falta)
al=lambda x: (['la '+x['t']] if x['l']=='es' else ['the letter '+x['t']]) if x['p']=='letras' and len(x['d'])<16 and (x['d'].startswith('La ') or x['d'].startswith('The letter')) else []
I,n=voces('palabras',R+'voz',al); guarda(I,R+'voz.js'); print('voz',n//1024,'KB',len(I['es']),len(I['en']))
os.system(f'python3 /home/claude/kit/emofont.py {R}emoji.ttf {D}index.html {D}pf-lang.js {D}pf-lang-dict.js {D}words.js'); os.system(f'du -sh {R}')
