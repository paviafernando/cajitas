import sys,glob
from PIL import Image
L=sorted(sum([glob.glob(a) for a in sys.argv[3:]],[])); C=int(sys.argv[2]); Z=int(sys.argv[1]); o=Image.new('RGB',(Z*C,Z*((len(L)+C-1)//C)),'#7a6')
for i,f in enumerate(L):
    a=Image.open(f); k=min(Z/a.width,Z/a.height); a=a.resize((int(a.width*k),int(a.height*k))); o.paste(a,(i%C*Z,i//C*Z),a if a.mode=='RGBA' else None)
o.save('/home/claude/art2/prev/s.png'); print(len(L),[f.split('/')[-1][:-4] for f in L])
