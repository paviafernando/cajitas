import subprocess,os
S='/home/claude/src3d/fsfx/package/sounds/'; A='/home/claude/acertijos/sfx/'; O='/home/claude/kit/piel/sfx/'
M={'paso1':A+'step1.mp3','paso2':A+'step2.mp3','empuja':'foley/foley-wood-slide','llega':'notifications/notification-success-ding-ding','choque':'impacts/impact-light-firm','deshacer':'swishes-and-zips/swish-medium','uy':'notifications/notification-failure-wobble','pista':'notifications/notification-success-bubble','toque':'interface/click-tap-medium','gana':'notifications/notification-success-fanfare','aplauso':'celebration/celebration-applause-small','confeti':'celebration/celebration-confetti','brillo':'shimmers/shimmer-short-sparkle',
 'tecla':'keyboard/keyboard-letter-medium','bien':'tones/tone-ding-high','mal':'notifications/notification-failure-knock','globo':'celebration/celebration-popper','barro':'everyday-props/props-splash','pierde':'notifications/notification-failure-fall','moneda':'money/money-coin-drop','turno':'notifications/notification-attention-soft','sobre':'everyday-props/props-box-open','magia':'shimmers/shimmer-medium-sparkle','baja':'shape-changes/transform-deflate','sube':'shape-changes/transform-inflate',
 'escucha':'notifications/notification-message-in-clear','acierto':'notifications/notification-success-chime','error':'notifications/notification-error-soft','tic':'data/data-tick','tiempo':'time/time-timer','ruleta':'mechanical/mechanical-ratchet-light','come':'pops/pop-large-bubble','sale':'pops/pop-medium-out','listo':'logo-stings/sting-playful-short'}
os.makedirs(O,exist_ok=True)
import numpy as np, soundfile as sf
for k,p in M.items():
    f=p if p.startswith('/') else S+p+'.flac'; subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-ar','44100','-ac','1','/tmp/fx.wav'],check=True)
    x,sr=sf.read('/tmp/fx.wav'); pk=np.abs(x).max(); n=np.where(np.abs(x)>pk*0.02)[0]; x=x[max(0,n[0]-60):min(len(x),n[-1]+2000)][:sr*4]
    w=int(.05*sr); e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same')).max(); g=min(.22/e,.95/np.abs(x).max()); x=x*g; q=min(len(x),int(.03*sr)); x[-q:]*=np.linspace(1,0,q); x=np.concatenate([x,np.zeros(int(.05*sr))])
    sf.write('/tmp/fx2.wav',x,sr); subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/fx2.wav','-b:a','64k',O+k+'.mp3'],check=True); print(k,round(len(x)/sr,2),end=' · ')
print()
A2={'lluvia':('rain',28,4),'mar':('waves',40,6),'pajaros':('birds',40,4),'fogata':('fireplace',22,3),'grillos':('summer-night',36,4)}
os.makedirs('/home/claude/kit/piel/amb',exist_ok=True)
for k,(n_,L,xf) in A2.items():  # corte con fundido cruzado, para que el loop no se note
    f=f'/home/claude/src3d/blanket/data/resources/sounds/{n_}.ogg'; subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','3','-t',str(L+xf+2),'-i',f,'-ar','44100','-ac','1','/tmp/am.wav'],check=True)
    a,sr=sf.read('/tmp/am.wav'); L=min(L,len(a)/sr-xf-.1); c=int(xf*sr); N=int(L*sr); y=a[c:c+N].copy(); t=np.linspace(0,np.pi/2,c); y[-c:]=y[-c:]*np.cos(t)+a[:c]*np.sin(t); y*=min(.06/np.sqrt((y**2).mean()),.9/np.abs(y).max()); sf.write('/tmp/am2.wav',y,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/am2.wav','-b:a','56k',f'/home/claude/kit/piel/amb/{k}.mp3'],check=True); print(k,round(L,1),'s',os.path.getsize(f'/home/claude/kit/piel/amb/{k}.mp3')//1024,'KB')
