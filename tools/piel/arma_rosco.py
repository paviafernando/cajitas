import sys,os,shutil,json,glob,subprocess; sys.path.insert(0,'/home/claude/kit'); from hojas import *; from voces import *; import emofont
D='/home/claude/rosco/'; R=D+'piel/'; K='/home/claude/kit/piel/'; A2='/home/claude/art2/'
for d in ('img','sfx','music','voz','e'): os.makedirs(R+d,exist_ok=True)
shutil.copytree(K+'fonts',R+'fonts',dirs_exist_ok=True)
for f in ('piel.js','piel.css'): shutil.copy(K+f,R+f)
for s in 'tecla escucha acierto error tic tiempo moneda come gana aplauso confeti ruleta sale sube turno bocina'.split():
    if os.path.exists(K+f'sfx/{s}.mp3'): shutil.copy(K+f'sfx/{s}.mp3',R+f'sfx/{s}.mp3')
    else: print('FALTA sonido',s)
shutil.copy(K+'music/ruta.mp3',R+'music/ruta.mp3')
A={n:acertijos(n,R+'img') for n in ('nena','nene','mama','papa','huesito','granjero','princesa','lobo','oveja')}
M=json.load(open(A2+'via/micro.json')); A['micro']=M
for n in ('micro','micro_pr'): i=Image.open(A2+f'via/{n}.png').convert('RGBA'); i.save(R+f'img/{n}.webp',quality=90,method=6)
i=Image.open(A2+'via/rueda.png').convert('RGBA'); i=i.crop(i.getbbox()); i.save(R+'img/rueda.webp',quality=90,method=6)
i=Image.open(A2+'via/medio.png').convert('RGBA'); i.resize((i.width*430//i.height,430),Image.LANCZOS).save(R+'img/medio.webp',quality=82,method=6)
Image.open(A2+'via/ruta.png').convert('RGBA').save(R+'img/ruta.webp',quality=82,method=6)
for n in ('cielo_l','cielo_p'):
    if os.path.exists(A2+f'bg/{n}.png'): Image.open(A2+f'bg/{n}.png').convert('RGB').save(R+f'img/{n}.webp',quality=80,method=6)
    elif not os.path.exists(R+f'img/{n}.webp'): Image.linear_gradient('L').resize((1600,900) if n[-1]=='l' else (900,1600)).convert('RGB').point(lambda v:v).save(R+f'img/{n}.webp'); print('FALTA',n)
for f in ('ros1_es','ros2_es','ros1_en','ros2_en'):
    i=Image.open(A2+f'logo/{f}.png').convert('RGBA'); i=i.crop(i.getbbox()); i.thumbnail((760,420),Image.LANCZOS); i.save(R+f'img/{f}.webp',quality=88,method=6)
open(R+'arte.js','w').write('/* generado: hojas de personajes y medidas del micro */\nwindow.ARTE_PIEL='+json.dumps(A,separators=(',',':'))+';\n')
E_=json.loads(subprocess.run(['node','-e','''global.window={};require('/home/claude/rosco/categorias.js');require('/home/claude/rosco/categorias-en.js');const S=new Set(['🚗','🎲','🏆','⭐','🥇','🥈','🥉','🙂']);for(const c of window.CATEGORIAS.concat(window.ROSCO_EN.cats))S.add(c.emoji);const h=require('fs').readFileSync('/home/claude/rosco/index.html','utf8');for(const g of new Intl.Segmenter().segment(h.match(/const AVATARS = \\[([^\\]]+)/)[1]))if(/\\p{Extended_Pictographic}/u.test(g.segment))S.add(g.segment);console.log(JSON.stringify([...S].filter(Boolean)))'''],capture_output=True,text=True).stdout)
emofont.M={}; falta=[]
for e in E_:
    p=emofont.path(e); h='-'.join('%x'%ord(c) for c in e if c!='\uFE0F')
    if not p: falta.append(e); continue
    i=Image.open(p).convert('RGBA'); i.thumbnail((200,200),Image.LANCZOS); i.save(R+f'e/{h}.webp',quality=86,method=5)
print('dibujos',len(E_),'faltan',falta)
I,n=voces('rosco',R+'voz'); guarda(I,R+'voz.js'); P=sorted(os.path.basename(f)[:-4] for f in glob.glob(R+'voz/*.mp3')); open(R+'voz.js','a').write('window.VOZ_PACKS='+json.dumps(P)+';\n'); print('voz',n//1024,'KB',len(I['es']),len(I['en']))
os.system(f'python3 /home/claude/kit/emofont.py {R}emoji.ttf {D}index.html {D}pf-lang.js {D}pf-lang-dict.js {D}categorias.js {D}categorias-en.js'); os.system(f'du -sh {R}')
