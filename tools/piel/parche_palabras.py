f='/home/claude/palabras/index.html'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('NO ESTÁ: '+a[:100]); s=s.replace(a,b,n)
R('</style>\n</head>','''</style>
<link rel="stylesheet" href="piel/piel.css">
<style>
/* propio de Palabra secreta sobre la piel común */
.screen{z-index:2;padding-top:calc(env(safe-area-inset-top) + 62px)}
.screen>*{flex-shrink:0}
#start{justify-content:flex-start}
#start>#logo1{margin-top:auto}
#start>#joinBox,#start>.row:last-of-type{margin-bottom:auto}
.titulo{width:min(74vw,46vh,440px)}
.titulo+.titulo{margin-top:-14px;width:min(66vw,41vh,392px);animation-delay:-1.4s}
#start h1{position:absolute;height:0;overflow:hidden;opacity:0}
.ib{width:46px;height:46px;font-size:27px}
.corner{top:calc(env(safe-area-inset-top) + 10px)}
.corner.r{right:66px}
#fsBtn{top:calc(env(safe-area-inset-top) + 10px);right:10px}
.fe{width:1em;height:1em;object-fit:contain;vertical-align:-.12em;display:inline-block}
.pcard.on{background:rgba(255,159,28,.3)}
.mode{font-size:clamp(13px,2.5vmin,18px)}
.mode b{font-size:clamp(19px,3.8vmin,28px)}
.pill{font-size:clamp(15px,2.8vmin,21px)}
#mode,#opts,#album,#newp,#secret{justify-content:flex-start}
#mode>:first-child,#opts>:first-child,#newp>:first-child,#secret>:first-child{margin-top:auto}
#mode>:last-child,#opts>:last-child,#newp>:last-child,#secret>:last-child{margin-bottom:auto}
/* partida: el chanchito vuela a la izquierda (tele) o arriba (celu) */
#gtop{padding-right:58px}
#game{padding:calc(env(safe-area-inset-top) + 8px) 10px calc(env(safe-area-inset-bottom) + 8px)}
#balloons{display:none!important}
#cielo{flex:none;width:100%}
#gplayers{padding:12px 4px 6px}
.gp{background:var(--carta);border:3px solid var(--linea);font-size:clamp(14px,2.6vmin,19px)}
.gp.turn{background:#ff9f1c;border-color:var(--tinta);color:#2b1300;transform:scale(1.06)}
.gp.turn .sc{color:#5a2300}
#ginfo{background:var(--carta);border-radius:12px;padding:6px 10px;font-weight:700;color:#fff}
#turnMsg{font-family:var(--ttl);font-weight:400;text-shadow:0 3px 0 var(--tinta);font-size:clamp(20px,4vmin,34px)}
#hintBox{min-height:0;gap:12px}
#hintEmoji{font-size:clamp(64px,13vmin,120px);filter:drop-shadow(0 5px 6px rgba(10,4,40,.4))}
#hintCat{background:var(--carta);border:2px solid var(--linea);border-radius:99px;padding:5px 14px;color:#fff;font-size:clamp(15px,2.8vmin,22px)}
.tl{border:3px solid var(--tinta);border-radius:16%;box-shadow:0 .1em 0 var(--tinta);font-family:var(--ttl);font-weight:400;padding-top:.08em;background:linear-gradient(#fff,#e9e2ff)}
.tl.hid{background:rgba(34,22,86,.72);box-shadow:inset 0 -.12em 0 rgba(0,0,0,.25);border-color:rgba(255,255,255,.5);border-style:dashed}
.tl.gift{background:linear-gradient(#fff3b8,#ffd23f)}
.tl.lost{background:linear-gradient(#ff8a8a,#ff5b5b)}
.k{background:linear-gradient(#5a45c4,#3c2a94);border:3px solid var(--tinta);box-shadow:0 4px 0 var(--tinta),inset 0 2px 0 rgba(255,255,255,.25);font-family:var(--ttl);font-weight:400;padding-top:.14em;color:#fff}
.k.v{background:linear-gradient(#ff9f1c,#f07a10)}
body.princess .k{background:linear-gradient(#b04fc0,#85309a)}
body.princess .k.v{background:linear-gradient(#ff7ac6,#f04fa4)}
.k:active{transform:translateY(3px);box-shadow:0 1px 0 var(--tinta)}
.k.ok{background:linear-gradient(#52e08d,#23b563)!important}
.k.bad{background:rgba(20,10,50,.55)!important;box-shadow:none;opacity:.45;color:#fff}
#kb{margin-top:auto}
#guessTxt{background:#fff;color:#2a1b66;border:4px solid var(--tinta);font-family:var(--ttl);font-weight:400}
.res-e{font-size:clamp(96px,20vmin,180px);filter:drop-shadow(0 8px 10px rgba(10,4,40,.5))}
.st{background:rgba(20,10,50,.4);border:2px solid var(--linea)}
.st.has,.card3{background:linear-gradient(#fff,#e4dcff)}
.st .fe{width:78%;height:78%}
.card3 .fe{width:76%;height:auto}
.card3{border:4px solid var(--tinta)}
#packBtn{font-size:clamp(20px,3.6vmin,32px)}
@media (max-aspect-ratio:115/100){
  #ginfo{position:fixed;z-index:3;bottom:calc(env(safe-area-inset-bottom) + 12px);right:10px;font-size:13px}
  #gtop{padding-right:56px}
  #game{padding-bottom:calc(env(safe-area-inset-bottom) + 56px)}
  #kb{gap:6px}
  #kb .k{height:min(12.4vw,7vh,70px);font-size:min(6.6vw,34px)}
  #gact .pill{font-size:17px}
}
@media (max-aspect-ratio:115/100) and (max-height:720px){
  #game{padding-bottom:calc(env(safe-area-inset-bottom) + 50px)}
  #hintBox{gap:8px}#hintEmoji{font-size:44px}#hintCat{padding:2px 10px;font-size:14px}
  #word{--ts:min(9.4vw,34px)!important}
  #kb{gap:4px 5px}#kb .k{height:5vh;font-size:19px;border-width:2px}
  #gact .pill{padding:.25em .9em;font-size:15px}#gp,.gp{font-size:13px}
}
@media (min-aspect-ratio:115/100){
  .titulo{width:36vh}.titulo+.titulo{width:32vh}
  #game>:not(#gtop):not(#cielo){margin-left:36vw;width:61vw;max-width:61vw}
  #cielo{display:none}
  #hintBox,#gact,#guessBar,#word{justify-content:center}
  #kb{width:61vw}
  #kb .k{height:min(9.2vh,82px);font-size:min(6vh,46px)}
  #word{margin-top:auto;max-width:61vw}
  #turnMsg{margin-top:0}
}
@media (min-aspect-ratio:115/100) and (max-height:480px){#start>.titulo{position:absolute;margin:0;top:calc(env(safe-area-inset-top) + 8px);width:19vw;left:29.5vw}#start>.titulo+.titulo{left:49.5vw;width:18vw;top:calc(env(safe-area-inset-top) + 12px)}#start>.whoBox{margin-top:auto}#game{gap:3px}#hintEmoji{font-size:44px}#turnMsg{font-size:17px;min-height:0}#gact .pill{padding:.25em .8em;font-size:14px}.whoBox{padding:6px 12px}}
/* los avisos no tapan las letras */
body.jugando #toast{bottom:auto;top:37vh}
@media (min-aspect-ratio:115/100){body.jugando #toast{top:auto;bottom:calc(env(safe-area-inset-bottom) + 62px);left:18vw;max-width:33vw}}
/* celu como control */
#pad .pill.on{background:linear-gradient(#ffb938,#ff9f1c)!important;color:#2b1300!important;font-family:var(--ttl);font-weight:400;font-size:26px;justify-content:center;padding:.7em 1em}
body.pad{background:none!important}
#pad{padding-top:calc(env(safe-area-inset-top) + 10px);padding-bottom:calc(env(safe-area-inset-bottom) + 58px)}
#pStatus{background:var(--carta);border:3px solid var(--linea)}
#pStatus.turn{background:#ff9f1c;border-color:var(--tinta)}
body.pad #pfl-bar{top:auto!important;bottom:calc(env(safe-area-inset-bottom) + 8px)!important}
</style>
</head>''')
R('<!-- ============ INICIO ============ -->','<div id="velo"></div>\n<!-- ============ INICIO ============ -->')
R('  <div class="logo small">🎈</div>\n','  <img class="titulo" id="logo1" alt=""><img class="titulo" id="logo2" alt="">\n')
s=s.replace('#btnPlay.off{opacity:.55}','')
R('  <div id="balloons"></div>','  <div id="cielo"></div>\n  <div id="balloons"></div>')
R('<script>window.PFL_CFG = { bottom: 10, right: 10 };</script>','<script src="piel/arte.js"></script>\n<script src="piel/voz.js"></script>\n<script src="piel/piel.js"></script>\n<script>window.PFL_CFG = { top: 10, left: 10 };</script>')
# ---- sonidos y música grabados
i=s.index("let AC = null, musicT = null;"); j=s.index("let voice = null;")
s=s[:i]+'''PIEL.efectos = ['tecla','bien','mal','globo','barro','gana','pierde','moneda','turno','sobre','magia','baja','sube','aplauso','confeti','brillo','toque'];
PIEL.sfxOn = () => S.prefs.sfx; PIEL.musOn = () => S.prefs.music; PIEL.volMus = .24;
const ac = () => PIEL.ac(), T_ = PIEL.toca;
const SFX = {
  key: () => T_('tecla', .5),
  ok: n => { for (let i = 0; i < Math.min(n, 4); i++) T_('bien', .5, 1 + i * .12, i * .11); },
  bad: () => { T_('mal', .55); T_('baja', .4, 1, .12); },
  pop: () => T_('globo', .6, .95 + Math.random() * .15),
  win: () => { T_('gana', .7); T_('confeti', .4, 1, .2); T_('aplauso', .45, 1, .4); T_('sube', .4); },
  lose: () => { T_('pierde', .6); },
  coin: () => T_('moneda', .5),
  turn: () => T_('turno', .45),
  pack: () => { T_('sobre', .6); T_('magia', .6, 1, .35); },
};
const music = on => PIEL.musica(on ? 'globos' : 'feria');
// Dibujo 3D de un emoji (si falta el archivo, queda el emoji común)
const EH = e => [...String(e)].map(c => c.codePointAt(0).toString(16)).filter(x => x !== 'fe0f').join('-');
const EM = e => `<img class="fe" src="piel/e/${EH(e)}.webp" alt="${esc(e)}" onerror="this.outerHTML=this.alt">`;
'''+s[j:]
R("$('#hintEmoji').textContent = G.word.e;","if ($('#hintEmoji').dataset.e !== G.word.e) { $('#hintEmoji').dataset.e = G.word.e; $('#hintEmoji').innerHTML = EM(G.word.e); }")
R('<div class="res-e">${won ? esc(G.word.e) : \'🎈\'}</div>','<div class="res-e">${won ? EM(G.word.e) : `<img src="piel/img/barro${S.prefs.theme === \'princess\' ? \'p\' : \'\'}.webp" alt="🐷" style="height:1.25em">`}</div>')
R("${p.list.map((e, i) => { const n = pr.album[p.pi + '-' + i] || 0; return `<div class=\"st${n ? ' has' : ''}${i >= 10 ? ' gold' : ''}\"><span>${e}</span>","${p.list.map((e, i) => { const n = pr.album[p.pi + '-' + i] || 0; return `<div class=\"st${n ? ' has' : ''}${i >= 10 ? ' gold' : ''}\"><span style=\"display:contents\">${EM(e)}</span>")
R('s">${g.e}<small>','s">${EM(g.e)}<small>')
R("$('#pHintE').textContent = inGame ? st.emoji || '' : '';","{ const e = inGame ? st.emoji || '' : ''; if ($('#pHintE').dataset.e !== e) { $('#pHintE').dataset.e = e; $('#pHintE').innerHTML = e ? EM(e) : ''; } }")
s=s.replace(".st:not(.has) span{opacity:.18;filter:grayscale(1) brightness(.2)}",".st:not(.has) .fe{opacity:.3;filter:grayscale(1) brightness(.15)}")
R("? '#ffd3e8' : '#1d2540';","? '#5d1f78' : '#1a1044';")
R("function applyPrefs() {","function applyPrefs() {\n  setTimeout(escenario, 0);")
R("  cur = id;\n","  cur = id; escenario();\n")
R("if (k === 'music' && !S.prefs.music) music(false);","if (k === 'music') music(!!G);")
R("/* ================= NAVEGACIÓN ================= */",'''/* ================= ESCENARIO: el chanchito que vuela con globos ================= */
// Cada letra que no está pincha un globo y el chanchito baja; sin globos, cae al barro (¡y le encanta!).
const V = { y: 1, n: 0, x: 0, pop: [], gotas: [], cayo: 0, G: null, vel: 0 };
let escAct = '';
function escenario() {
  document.body.classList.toggle('jugando', cur === 'game'); if (HUB) document.body.classList.add('conhub');
  const pr = S.prefs.theme === 'princess', k = (cur === 'game' ? 'g' : 'm') + pr; $('#velo').className = cur === 'game' ? 'nada' : cur === 'start' ? 'suave' : '';
  const l = PFL.main() === 'en' ? 'en' : 'es'; if ($('#logo1')) { $('#logo1').src = `piel/img/pal1_${l}.webp`; $('#logo2').src = `piel/img/pal2_${l}.webp`; }
  if (k === escAct) return; escAct = k; const bg = pr ? 'feria_pr' : 'feria';
  if (cur === 'game') PIEL.escena({ bg, get ancla() { return innerWidth > innerHeight ? 1 : 0; }, despues: vuelo });
  else PIEL.escena({ bg, ancla: 0, antes: globosSueltos, gente: [{ s: 'cerdo', x0: .05, x1: .95, y: .93, yp: .955, h: .15, hp: .085, v: .05 }, { s: 'oveja', x0: .05, x1: .95, y: .9, yp: .93, h: .16, hp: .09, v: .035 }, { s: 'huesito', x0: .05, x1: .95, y: .965, yp: .98, h: .15, hp: .085, v: .07 }] });
}
PFL.on(() => escenario());
const GLOBO = i => PIEL.img(`piel/img/globo${i % 10}.webp`);
function dibGlobo(x, i, X, Y, h, a) { const im = GLOBO(i); if (!PIEL.listo(im)) return; x.save(); x.translate(X, Y); x.rotate(a); const w = h * im.naturalWidth / im.naturalHeight; x.drawImage(im, -w / 2, -h, w, h); x.restore(); }
const SUELTOS = Array.from({ length: 7 }, (_, i) => ({ i, x: (i + .5) / 7, y: Math.random(), v: .02 + Math.random() * .025, f: Math.random() * 7 }));
function globosSueltos(x, W, H, t, dt) { for (const g of SUELTOS) { g.y -= g.v * dt; if (g.y < -.25) { g.y = 1.1; g.x = Math.random(); } const h = Math.min(W, H) * .13, X = g.x * W + Math.sin(t / 1300 + g.f) * 22, Y = g.y * H; x.strokeStyle = 'rgba(255,255,255,.6)'; x.lineWidth = 2; x.beginPath(); x.moveTo(X, Y - 2); x.quadraticCurveTo(X + 8 * Math.sin(t / 500 + g.f), Y + h * .3, X, Y + h * .6); x.stroke(); dibGlobo(x, g.i, X, Y, h, Math.sin(t / 900 + g.f) * .1); } }
function vuelo(x, W, H, t, dt, b) {
  if (!G || !G.letters) return;
  const A = ARTE_PIEL.barro[b.v ? 'p' : 'l'], bx = b.ox + A[0] * b.w, by = b.oy + A[1] * b.h, top = b.v ? 74 : Math.min(90, H * .1), Z = by - top;
  if ($('#cielo').dataset.h !== String(Math.round(by))) { $('#cielo').dataset.h = String(Math.round(by)); $('#cielo').style.height = Math.max(40, by - $('#gtop').getBoundingClientRect().bottom + Z * .05) + 'px'; }
  const alto = Z * (b.v ? .27 : .235), gh = Z * (b.v ? .215 : .19), N = G.maxLives;
  if (V.G !== G.word) { V.G = G.word; V.n = G.lives; V.y = 1.25; V.cayo = 0; V.pop.length = V.gotas.length = 0; }
  const perdio = G.over && G.lives <= 0, gano = G.over && !perdio, alt = perdio ? 0 : gano ? 1.02 : .16 + .84 * (G.lives - 1) / Math.max(1, N - 1);
  if (perdio && !V.cayo) { V.vel += dt * 2.6; V.y -= V.vel * dt; if (V.y <= 0) { V.y = 0; V.cayo = t; V.vel = 0; PIEL.toca('barro', .7); for (let i = 0; i < 34; i++) V.gotas.push({ x: bx + (Math.random() - .5) * alto * 1.3, y: by - 4, vx: (Math.random() - .5) * alto * 3.4, vy: -Math.random() * alto * 5 - alto, r: alto * (.03 + Math.random() * .06) }); } }
  else if (!V.cayo) { V.vel = 0; V.y += (alt - V.y) * Math.min(1, dt * (gano ? 1.4 : 2.2)); }
  const vaiven = V.cayo ? 0 : Math.sin(t / 900) * alto * .28, X = bx + vaiven, yMax = top + gh * 2.35 + alto * .95, Y = by - (by - yMax) * V.y + (V.cayo ? 0 : Math.sin(t / 640) * alto * .06), incl = V.cayo ? 0 : Math.cos(t / 900) * .09;
  // globos en abanico, atados a la argolla del arnés
  const ax = X + alto * .02, ay = Y - alto * 1.02, pos = [];
  for (let i = 0; i < N; i++) { const f = i < 5 ? 0 : 1, enF = f ? N - 5 : Math.min(5, N), j = f ? i - 5 : i, c = j - (enF - 1) / 2; pos.push([ax + c * gh * .66 + Math.sin(t / 700 + i * 1.7) * gh * .06 - vaiven * .35, ay - gh * (f ? 1.25 : .5) - gh * .16 * (1 - Math.abs(c) / 3) + Math.sin(t / 520 + i) * gh * .04, c * .13 + Math.sin(t / 800 + i) * .05]); }
  while (V.n > G.lives) { V.n--; const p = pos[V.n]; for (let i = 0; i < 16; i++) { const a = Math.random() * 7, v = gh * (1 + Math.random() * 3); V.pop.push({ x: p[0], y: p[1] - gh * .5, vx: Math.cos(a) * v, vy: Math.sin(a) * v, c: BCOLORS[V.n % 10], r: gh * (.05 + Math.random() * .07), l: .7 }); } }
  if (V.n < G.lives) V.n = G.lives;
  if (V.cayo && t - V.cayo < 60000) { x.fillStyle = 'rgba(60,28,10,.35)'; x.beginPath(); x.ellipse(bx, by, alto * .75, alto * .13, 0, 0, 7); x.fill(); }
  else { const k = .35 + .65 * (1 - Math.min(1, V.y)); x.fillStyle = `rgba(30,12,10,${.32 * k})`; x.beginPath(); x.ellipse(bx + vaiven, by, alto * .5 * k + alto * .12, alto * .1 * k + 2, 0, 0, 7); x.fill(); }
  const orden = [...Array(G.lives).keys()].sort((a, b2) => b2 - a);
  x.lineWidth = Math.max(1.5, gh * .022); x.strokeStyle = '#fff'; for (const i of orden) { const p = pos[i]; x.beginPath(); x.moveTo(p[0], p[1]); x.quadraticCurveTo((p[0] + ax) / 2, (p[1] + ay) / 2 + gh * .12, ax, ay); x.stroke(); }
  const hoja = S.prefs.theme === 'princess' ? 'chanchap' : 'chancho'; x.save(); x.translate(ax, ay); x.rotate(incl); x.translate(-ax, -ay);
  if (V.cayo) PIEL.cuadro(hoja, (t - V.cayo) % 2600 < 1500 ? 'c' : 'b', Math.floor(t / 260), x, X, Y + alto * .05 - (((t - V.cayo) % 2600 < 1500) ? Math.abs(Math.sin(t / 190)) * alto * .12 : 0), alto);
  else PIEL.cuadro(hoja, G.lives <= 2 && !gano ? 's' : 'v', Math.floor(t / (G.lives <= 2 ? 120 : 210)), x, X, Y, alto);
  x.restore(); for (const i of orden) dibGlobo(x, i, pos[i][0], pos[i][1], gh, pos[i][2]);
  V.pop = V.pop.filter(p => (p.l -= dt) > 0); for (const p of V.pop) { p.x += p.vx * dt; p.y += p.vy * dt; p.vy += gh * 6 * dt; x.globalAlpha = Math.min(1, p.l * 2.4); x.fillStyle = p.c; x.beginPath(); x.arc(p.x, p.y, p.r, 0, 7); x.fill(); } x.globalAlpha = 1;
  V.gotas = V.gotas.filter(p => p.y < by + alto * .5); for (const p of V.gotas) { p.x += p.vx * dt; p.y += p.vy * dt; p.vy += alto * 13 * dt; x.fillStyle = '#5a2c12'; x.strokeStyle = '#1b0f33'; x.lineWidth = 2; x.beginPath(); x.arc(p.x, p.y, p.r, 0, 7); x.fill(); x.stroke(); }
}
PIEL.zona = () => !$('#ov').classList.contains('hidden') ? $('#ov') : $('#' + cur);

/* ================= NAVEGACIÓN ================= */''')
# menos texto repetido: cuando se pierde, se cuenta que cayó al barro
R("'¡Uy! Se volaron los globos'","'¡Al barro! ¡Se quedó sin globos!'")
R("  music(true);\n  nextWord();","  music(true); { const l = PFL.main(), k = Object.keys(window.PS_WORDS).indexOf(G.cat); PIEL.precarga([l + '-letras'].concat(k >= 0 ? [l + '-c' + (k + 1)] : [])); }\n  nextWord();")
R("document.body.classList.add('pad');","document.body.classList.add('pad'); $('#velo').className = '';")
R("/* ================= ARRANQUE ================= */\napplyPrefs();","/* ================= ARRANQUE ================= */\napplyPrefs(); PIEL.musica('feria');")
s=s.replace('<link rel="icon" href="/icon.svg"','<link rel="apple-touch-icon" href="/icon-192.png">\n<link rel="icon" href="/icon-192.png"')
R("toggle('night', S.prefs.night)","toggle('night', !!S.prefs.night)")
# teles con navegador viejo: sin inset ni color-mix
import re
def ins(m):
    v=m.group(1).split(); v=(v+[v[0]] if len(v)==1 else v); v=v+v if len(v)==2 else v+[v[1]] if len(v)==3 else v; return 'top:%s;right:%s;bottom:%s;left:%s'%tuple(v)
s=re.sub(r'(?<=[{;])inset:([^;}]+)',ins,s)
s=s.replace('color-mix(in srgb,var(--accent) 55%,#fff)','#ffe59b').replace('color-mix(in srgb,var(--vow) 55%,transparent)','rgba(255,159,28,.6)')
mix={'accent':'255,159,28','ok':'54,208,122','bad':'255,91,91','bg2':'20,10,58','accent2':'255,159,28','panelS':'42,27,102'}
s=re.sub(r'color-mix\(in srgb,\s*var\(--(\w+)\)\s*(\d+)%,\s*transparent\)',lambda m:'rgba(%s,%s)'%(mix[m.group(1)],int(m.group(2))/100),s)
assert 'color-mix' not in s and 'inset:' not in s,re.findall(r'.{30}(?:color-mix|inset:).{50}',s)
open(f,'w').write(s)
d='/home/claude/palabras/pf-lang-dict.js'; q=open(d).read()
if '¡Al barro!' not in q:
    i=q.index('{',q.index('PFL_DICT'))+1; q=q[:i]+"\n  '¡Al barro! ¡Se quedó sin globos!': 'Into the mud! No balloons left!',\n  'Jugar ({0})': 'Play ({0})', 'Siguiente palabra': 'Next word', '¡Abrir sobres!': 'Open packs!', '{0} de {1} figuritas · {2} 🪙 · {3} {4}': '{0} of {1} stickers · {2} 🪙 · {3} {4}', '{0} de {1} figuritas': '{0} of {1} stickers',"+q[i:]; open(d,'w').write(q)
