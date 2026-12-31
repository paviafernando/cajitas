import json,os,sys,subprocess,hashlib,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/acertijos/tools'); from voz_motor import *
juego=sys.argv[1]; L=json.load(open(f'{juego}.json')); O=f'out_{juego}/'; os.makedirs(O,exist_ok=True); T={}
for lang in ('es','en'):
    for x in L:
        if x['l']!=lang: continue
        h=hashlib.md5((lang+x['d']).encode()).hexdigest()[:12]; f=O+h+'.mp3'; x['h']=h
        if os.path.exists(f): continue
        if lang not in T: T[lang]=es() if lang=='es' else en()
        a=T[lang].generate(x['d'],sid=28 if lang=='es' else 3,speed=0.9 if lang=='es' else 0.92); s=np.array(a.samples); sr=a.sample_rate
        i=np.where(np.abs(s)>0.01)[0]
        if len(i): s=s[max(0,i[0]-int(.03*sr)):i[-1]+int(.12*sr)]
        s=np.concatenate([np.zeros(int(.03*sr)),s,np.zeros(int(.06*sr))]); w=f'/tmp/g_{juego}.wav'; sf.write(w,s,sr)
        r=np.sqrt(np.mean(s**2))+1e-9; g=min(0.09/r,0.95/(np.abs(s).max()+1e-9)); sf.write(w,s*g,sr)
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ar','22050','-ac','1','-b:a','32k','-write_xing','0','-id3v2_version','0',f],check=True)
json.dump(L,open(f'{juego}_h.json','w')); print('LISTO',juego,len(L))
