import sys,os,shutil,json,glob; sys.path.insert(0,'/home/claude/kit'); from hojas import *
R='/home/claude/cajitas/piel/'; K='/home/claude/kit/piel/'; os.makedirs(R+'img',exist_ok=True)
for d in ('fonts',): shutil.copytree(K+d,R+d,dirs_exist_ok=True)
for f in ('piel.js','piel.css'): shutil.copy(K+f,R+f)
os.makedirs(R+'sfx',exist_ok=True); os.makedirs(R+'music',exist_ok=True); os.makedirs(R+'amb',exist_ok=True)
for s in 'paso1 paso2 empuja llega choque deshacer uy pista toque gana aplauso confeti brillo'.split(): shutil.copy(K+f'sfx/{s}.mp3',R+f'sfx/{s}.mp3')
for s in 'cajita calma aventura vals'.split(): shutil.copy(K+f'music/{s}.mp3',R+f'music/{s}.mp3')
for s in glob.glob(K+'amb/*.mp3'): shutil.copy(s,R+'amb/')
A={'obrero':heroe('obrero',2.12,R+'img'),'princesa':heroe('princesa',2.32,R+'img'),'huesito':acertijos('huesito',R+'img'),'oveja':acertijos('oveja',R+'img')}
for f in glob.glob('/home/claude/art2/caj/*.png'):
    i=Image.open(f); n=os.path.basename(f)[:-4]; i.save(R+f'img/{n}.webp',quality=88,method=6)
for f in glob.glob('/home/claude/art2/bg/*.png'):
    n=os.path.basename(f)[:-4]
    if n.startswith('t_') or n.startswith('menu_'): Image.open(f).convert('RGB').save(R+f'img/{n}.webp',quality=80,method=6)
for f in ('caj_es','caj_en','reg_es','reg_en'):
    i=Image.open(f'/home/claude/art2/logo/{f}.png').convert('RGBA'); i=i.crop(i.getbbox()); i.thumbnail((900,500),Image.LANCZOS); i.save(R+f'img/{f}.webp',quality=88,method=6)
open(R+'arte.js','w').write('/* generado: hojas de personajes */\nwindow.ARTE_PIEL='+json.dumps(A,separators=(',',':'))+';\n')
os.system(f'python3 /home/claude/kit/emofont.py {R}emoji.ttf /home/claude/cajitas/index.html /home/claude/cajitas/pf-lang.js /home/claude/cajitas/pf-lang-dict.js'); os.system(f'du -sh {R}')
