# Deja un juego listo para publicar: ícono, créditos y guardado sin internet
import sys,os,glob,hashlib,json
from PIL import Image,ImageDraw,ImageFilter
A2='/home/claude/art2/'; SW='''// %(tit)s sin internet: guarda todo el juego la primera vez. (Generado: V cambia sola cuando cambia algo de piel/)
const V = '%(v)s', C = '%(c)s-' + V;
const BASE = %(base)s;
const PIEL = %(piel)s;
self.addEventListener('install', (e) => { self.skipWaiting(); e.waitUntil((async () => {
  const c = await caches.open(C), una = (u) => c.add(new Request(u, { cache: u[0] === '/' ? 'reload' : 'default' })).catch(() => {});
  await Promise.all(BASE.map(una));
  // de a tandas, para no trabar la conexión mientras se juega
  for (let i = 0; i < PIEL.length; i += 8) await Promise.all(PIEL.slice(i, i + 8).map((u) => una('/piel/' + u)));
})()); });
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== C) await caches.delete(k);
  await self.clients.claim();
})()));
const save = (key, r) => { if (r && (r.ok || r.type === 'opaque')) { const cp = r.clone(); caches.open(C).then((c) => c.put(key, cp)); } return r; };
self.addEventListener('fetch', (e) => {
  const req = e.request; if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== location.origin) {
    if (!/cdn\\.jsdelivr\\.net/.test(u.host)) return;
    e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((r) => save(req, r)))); return;
  }
  // dibujos, voces y música: primero lo guardado (no cambian dentro de una versión)
  if (/^\\/piel\\/.*\\.(webp|png|mp3|ttf|woff2)$/.test(u.pathname)) { e.respondWith(caches.open(C).then((c) => c.match(u.pathname)).then((hit) => hit || fetch(req).then((r) => save(u.pathname, r)))); return; }
  const key = req.mode === 'navigate' ? '/' : req;
  e.respondWith(fetch(req).then((r) => save(key, r)).catch(async () => (await caches.match(key, { ignoreSearch: true })) || Response.error()));
});
'''
CDN=['https://cdn.jsdelivr.net/npm/peerjs@1.5.5/dist/peerjs.min.js','https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js']
def grad(a,b,n=512):
    i=Image.new('RGB',(1,n)); [i.putpixel((0,y),tuple(int(a[k]+(b[k]-a[k])*y/n) for k in range(3))) for y in range(n)]; return i.resize((n,n)).convert('RGBA')
def pone(o,f,cx,cy,h,rot=0):
    i=Image.open(f).convert('RGBA'); i=i.crop(i.getbbox()); w=round(i.width*h/i.height); i=i.resize((w,h),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC)
    s=Image.new('RGBA',o.size); s.paste((10,4,40,110),(cx-i.width//2,cy-i.height//2+10),i.split()[3]); o.alpha_composite(s.filter(ImageFilter.GaussianBlur(9))); o.alpha_composite(i,(cx-i.width//2,cy-i.height//2)) if cx-i.width//2>=0 and cy-i.height//2>=0 else o.paste(i,(cx-i.width//2,cy-i.height//2),i)
def icono(g):
    if g=='palabras':
        o=grad((126,205,255),(94,190,96))
        d=ImageDraw.Draw(o); G=[(110,150),(205,112),(307,112),(402,150)]
        for x,y in G: d.line([(x,y+60),(262,318)],fill='white',width=5)
        for k,(x,y) in enumerate(G): pone(o,A2+f'glo/globo{[0,2,3,4][k]}.png',x,y,170,(1.5-k)*9)
        pone(o,A2+'cer/chancho_v0.png',256,380,215)
    if g=='cajitas':
        o=grad((255,196,84),(240,122,16)); pone(o,A2+'caj/b_caja.png',385,365,215); pone(o,A2+'her/obrero_d_c0.png',205,262,430)
    if g=='rosco':
        o=grad((126,205,255),(250,214,120)); d=ImageDraw.Draw(o); d.rectangle((0,400,512,512),fill=(70,74,96)); [d.rectangle((x,448,x+70,460),fill=(255,226,120)) for x in range(20,512,130)]; pone(o,A2+'via/micro_ico.png',256,268,330)
    return o.convert('RGB')
CRED={
 'todos':'''# Créditos de los dibujos y sonidos

Todo lo que está en esta carpeta se puede usar libremente; estas son las fuentes.

- **Emojis en 3D:** Fluent Emoji de Microsoft (licencia MIT). Íconos de botones: de Triples (3dicons, CC0).
- **Letras:** Fredoka (OFL) y Luckiest Guy (Apache 2.0).
- **Personajes y escenarios:** modelos 3D de Quaternius (CC0), armados y dibujados con Blender para este juego.
- **Efectos de sonido:** colección `@fastmotion/sfx` (CC0), mezclados para este juego.
- **Música:** original, hecha para estos juegos, con instrumentos de FluidR3 GM (CC BY 3.0, Frank Wen).
''',
 'cajitas':'''- **Ambientes:** lluvia (alex36917, CC BY), mar (Luftrum, CC BY), pájaros (kvgarlic, CC0), fogata (ezwa, dominio público) y grillos (Lisa Redfern, dominio público).
''',
 'voz':'''- **Voz:** grabada con Kokoro (Apache 2.0), en español y en inglés.
'''}
def main(g,tit,c,base,cdn,voz,sin=lambda f:False):
    D=f'/home/claude/{g}/'; o=icono(g)
    for n in (512,192): o.resize((n,n),Image.LANCZOS).save(D+f'icon-{n}.png',optimize=True)
    m=json.load(open(D+'manifest.webmanifest')); m['background_color']='#1a1044'; m['theme_color']='#1a1044'; m['icons']=[{'src':f'/icon-{n}.png','sizes':f'{n}x{n}','type':'image/png','purpose':p} for n,p in ((192,'any'),(512,'any'),(512,'maskable'))]; json.dump(m,open(D+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
    open(D+'piel/CREDITOS.md','w').write(CRED['todos']+CRED.get(g,'')+(CRED['voz'] if voz else ''))
    F=sorted(os.path.relpath(f,D+'piel') for f in glob.glob(D+'piel/**/*',recursive=True) if os.path.isfile(f) and not f.endswith('.md')); h=hashlib.sha1()
    for f in F: h.update(f.encode()); h.update(open(D+'piel/'+f,'rb').read())
    for f in base:
        if f!='/': h.update(open(D+f[1:],'rb').read())
    h.update(open(D+'index.html','rb').read())
    L=lambda x: json.dumps(x,ensure_ascii=False,separators=(', ',': '))
    F=[f for f in F if not sin(f)]  # lo que no entra se guarda la primera vez que se usa
    # lo que hace falta para jugar primero; voces y dibujos grandes al final
    F.sort(key=lambda f:(f.startswith('voz/'),f.startswith('e/'),f))
    open(D+'sw.js','w').write(SW%dict(tit=tit,v=h.hexdigest()[:10],c=c,base=L(base+(CDN if cdn else [])),piel=L(F)))
    print(g,'sw',len(F),'archivos',sum(os.path.getsize(D+'piel/'+f) for f in F)//1024,'KB')
B=['/','/pf-lang.js','/pf-lang-dict.js','/manifest.webmanifest','/icon-192.png','/icon-512.png']
if __name__=='__main__':
    g=sys.argv[1]
    if g=='palabras': main(g,'Palabra secreta','palabras',B+['/words.js','/words-en.js'],True,True,lambda f:f.startswith('e/'))
    if g=='cajitas': main(g,'Cajitas','cajitas',B,False,False)
    if g=='rosco': main(g,'Rosco viajero','rosco',B+['/categorias.js','/categorias-en.js'],True,True,lambda f:f.startswith('voz/') and f[4:-4].split('-',1)[1] not in ('base','animales','frutas','colores','comidas','cuerpo','ropa','casa','juguetes'))
