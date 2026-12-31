f='/home/claude/rosco/index.html'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('NO ESTÁ: '+a[:110]); s=s.replace(a,b,n)
s=s.replace('color-mix(in srgb,var(--accent) 45%,transparent)','rgba(255,159,28,.45)').replace('color-mix(in srgb,var(--accent) 20%,transparent)','rgba(255,159,28,.3)').replace('color-mix(in srgb,var(--pc) 45%,transparent)','var(--pc)').replace('color-mix(in srgb,var(--bg2) 88%,transparent)','rgba(20,10,58,.86)').replace('color-mix(in srgb,var(--ok) 35%,transparent)','rgba(54,208,122,.35)')
assert 'color-mix' not in s
s=s.replace('#btnPlay.off{opacity:.55}','').replace('.big.off{opacity:.55}','')
s=s.replace('<link rel="icon" href="/icon.svg"','<link rel="apple-touch-icon" href="/icon-192.png">\n<link rel="icon" href="/icon-192.png"')
R('</style>\n</head>','''</style>
<link rel="stylesheet" href="piel/piel.css">
<style>
/* propio de Rosco viajero sobre la piel común */
.screen{z-index:2;padding-top:calc(env(safe-area-inset-top) + 62px);padding-bottom:calc(env(safe-area-inset-bottom) + 14px)}
.screen>*{flex-shrink:0}
#start,#newp,#opts{justify-content:flex-start}
#start>#logo1,#newp>:first-child,#opts>:first-child{margin-top:auto}
#start>#joinBox,#newp>#editExtra,#opts>:last-child{margin-bottom:auto}
#start.sinqr>.row:last-of-type{margin-bottom:auto}
.titulo{width:min(60vw,36vh,360px)}
.titulo+.titulo{margin-top:-12px;width:min(68vw,41vh,410px);animation-delay:-1.4s}
#start h1{position:absolute;height:0;overflow:hidden;opacity:0}
.ib{width:46px;height:46px;font-size:27px}
.corner{top:calc(env(safe-area-inset-top) + 10px)}
.corner.r{right:66px}
#fsBtn{top:calc(env(safe-area-inset-top) + 10px);right:10px}
.fe{width:1em;height:1em;object-fit:contain;vertical-align:-.12em;display:inline-block}
/* configurar */
.mode{font-size:clamp(13px,2.5vmin,18px)}
.mode b{font-size:clamp(19px,3.6vmin,28px)}
.pill{font-size:clamp(15px,2.6vmin,20px)}
.lv{background:var(--p1);border:3px solid var(--tinta);box-shadow:0 4px 0 var(--tinta);font-size:clamp(15px,2.6vmin,20px);font-weight:700}
.secT{color:#fff;font-size:clamp(16px,2.8vmin,22px)}
.cchips .pill{font-size:clamp(14px,2.4vmin,18px)}
/* partida: el micro familiar viaja abajo y cada uno mira por su ventanilla */
#game{padding:calc(env(safe-area-inset-top) + 8px) 10px calc(env(safe-area-inset-bottom) + 8px)}
#gtop{padding-right:58px}
#gplayers{padding:12px 6px 8px}
.gp{background:var(--carta);border:3px solid var(--pc);font-size:clamp(14px,2.5vmin,19px);font-weight:700}
.gp.turn{background:var(--pc);border-color:#fff;color:#fff;text-shadow:0 2px 3px rgba(0,0,0,.45)}
#ring:before{content:"";position:absolute;top:-1.5%;left:-1.5%;width:103%;height:103%;border-radius:50%;background:rgba(30,18,80,.82);border:4px solid var(--linea);box-shadow:0 12px 34px rgba(10,4,40,.4)}
.rl{font-family:var(--ttl);font-weight:400;padding-top:.1em;background:#43309c;border:2px solid var(--tinta);color:#fff}
.rl.cur{background:#ffd23f;color:#2b1600}
.rl.won{border-color:#fff}
.rl.none{background:#8d3350;opacity:.85}
#cAv{border:4px solid var(--pc,var(--accent));box-shadow:none}
#cName,#cTime,#cLetter{font-family:var(--ttl);font-weight:400}
#cTime{text-shadow:0 3px 0 var(--tinta)}
#roundCard{background:var(--carta);border:3px solid var(--linea);box-shadow:0 10px 30px rgba(10,4,40,.4)}
#rcLetter{font-family:var(--ttl);font-weight:400;padding-top:.1em;background:linear-gradient(#ffb938,#ff9f1c);border:4px solid var(--tinta);color:#fff;text-shadow:0 .05em 0 var(--tinta)}
body.princess #rcLetter{background:linear-gradient(#ff93cf,#ff5fb2)}
#rcCat b{font-family:var(--ttl);font-weight:400;letter-spacing:.02em}
#hint:not(:empty),#heard:not(:empty){background:var(--carta);border-radius:14px;padding:.25em .8em;color:#fff}
#hint:not(:empty){color:#ffd23f}
.sw{background:var(--carta);border:2px solid var(--linea);font-weight:700}
.sw.ok{background:rgba(20,110,66,.92)}
#gact .ok{background:linear-gradient(#52e08d,#23b563)}
#gact .no,#bNoVale{background:linear-gradient(#ff8080,#ee4040)}
.feed{font-family:var(--ttl);font-weight:400;text-shadow:0 4px 0 var(--tinta),0 0 22px rgba(10,4,40,.7);color:#fff}
.chgrid button{background:linear-gradient(#5a45c4,#3c2a94);border:3px solid var(--tinta);box-shadow:0 4px 0 var(--tinta),inset 0 2px 0 rgba(255,255,255,.25);font-family:var(--ttl);font-weight:400;padding-top:.12em}
.chgrid.cats button{font-family:var(--fx);font-weight:700}
.prize{font-family:var(--ttl);font-weight:400;text-shadow:0 3px 0 var(--tinta)}
.rr.win{background:rgba(24,130,78,.9)!important}
.pod .blk{font-family:var(--ttl)}
@media (max-aspect-ratio:115/100){
  #game{padding-bottom:0}
  #ring{--D:min(72vw,35.5vh)}
  #stage{justify-content:flex-start;gap:9px;padding-top:4px}
  #side{gap:5px}
  #rcLetter{width:62px;border-radius:18px;font-size:44px}
  #rcCat{flex-direction:row;flex-wrap:wrap;align-items:center;gap:0 8px;max-width:64vw}
  #rcCat .e{font-size:40px}#rcCat b{font-size:22px}#rcCat small{font-size:15px;width:100%}
  #roundCard{padding:7px 14px 7px 8px;gap:12px;border-radius:22px}
  #hint,#heard{font-size:17px;min-height:0}#tries{font-size:17px;min-height:0}
  #gact{gap:7px}#gact .pill{font-size:15px;padding:.45em .8em}
  .sw{font-size:14px}
}
@media (min-aspect-ratio:115/100){
  #stage{flex-direction:row;gap:3vw;align-items:flex-start;padding-top:.6vh}
  #ring{--D:min(44vw,74vh)}
  #side{max-width:46vw;gap:1.3vh}
  .titulo{width:25vh}.titulo+.titulo{width:29vh}
  .whoBox{width:min(860px,60vw)}#start{gap:1.6vh}
  .wb{width:clamp(74px,12.5vmin,118px)}.wb .av{width:clamp(58px,10.5vmin,96px);font-size:clamp(36px,6.4vmin,58px)}
  #gact{flex-wrap:nowrap;gap:.7vw}#gact .pill{font-size:clamp(12px,1.38vw,22px);padding:.55em .75em;white-space:nowrap}
}
@media (min-aspect-ratio:115/100) and (max-height:800px){#start>.sub{display:none}#joinBox{padding:7px 14px}#joinBox .qr{width:13vh;height:13vh}#start{padding-top:calc(env(safe-area-inset-top) + 46px)}}
@media (min-aspect-ratio:115/100) and (max-height:480px){
  #start>.titulo{position:absolute;margin:0;top:calc(env(safe-area-inset-top) + 8px);width:17vw;left:30vw}#start>.titulo+.titulo{left:48vw;width:20vw;top:calc(env(safe-area-inset-top) + 8px)}#start>.whoBox{margin-top:auto;padding:6px 12px}
  #ring{--D:67vh}#stage{padding-top:0}#roundCard{padding:5px 14px 5px 6px}#rcLetter{width:54px;font-size:38px;border-radius:16px}#rcCat{gap:0}#rcCat .e{font-size:30px}#rcCat b{font-size:20px}#rcCat small{font-size:13px}#gact{flex-wrap:nowrap;gap:5px}#gact .pill{font-size:12.5px;padding:.4em .55em;white-space:nowrap}#hint,#heard{font-size:15px;min-height:0}#tries{font-size:14px;min-height:0}#side{gap:4px}
}
body.jugando #toast{bottom:auto;top:calc(env(safe-area-inset-top) + 66px)}
/* celu como control */
#pad{padding-top:calc(env(safe-area-inset-top) + 10px);padding-bottom:calc(env(safe-area-inset-bottom) + 58px);z-index:2}
#pStatus{background:var(--carta);border:3px solid var(--linea)}
#pStatus.turn{background:#ff9f1c;border-color:var(--tinta);color:#2b1300}
#pLetter,#pTime{font-family:var(--ttl);font-weight:400;text-shadow:0 3px 0 var(--tinta)}
body.pad #pfl-bar{top:auto!important;bottom:calc(env(safe-area-inset-bottom) + 8px)!important}
</style>
</head>''')
R('<body>\n','<body>\n<div id="velo"></div>\n')
R('  <div class="logo">🚗</div>\n','  <img class="titulo" id="logo1" alt=""><img class="titulo" id="logo2" alt="">\n')
R('<script>window.PFL_CFG = { bottom: 10, left: 10 };</script>','<script src="piel/arte.js"></script>\n<script src="piel/voz.js"></script>\n<script src="piel/piel.js"></script>\n<script>window.PFL_CFG = { top: 10, left: 10 };</script>')
# ---- sonidos y voz grabados
i=s.index("let AC = null;\nfunction ac()"); j=s.index("let voices = [];")
s=s[:i]+'''PIEL.efectos = ['tecla','escucha','acierto','error','tic','tiempo','moneda','come','gana','aplauso','confeti','ruleta','sale','sube','turno','bocina'];
PIEL.sfxOn = () => S.prefs.sfx; PIEL.musOn = () => S.prefs.music !== false; PIEL.volMus = .26;
const ac = () => PIEL.ac(), T_ = PIEL.toca;
const SFX = {
  key: () => T_('tecla', .5),
  listen: () => T_('escucha', .6),
  ok: () => { T_('acierto', .6); V.turbo = 1.6; },
  bad: () => { T_('error', .5); V.golpe = 1; },
  tick: () => T_('tic', .4),
  time: () => T_('tiempo', .5),
  coin: () => T_('moneda', .45),
  eat: () => T_('come', .6),
  spin: () => T_('ruleta', .5),
  out: () => T_('sale', .55),
  win: () => { T_('gana', .7); T_('confeti', .4, 1, .2); T_('aplauso', .45, 1, .4); },
};
// La música suena en los menús; en la partida no, para que el micrófono escuche bien
const musica = () => PIEL.musica(G && !G.over ? null : G && G.listen === 'voz' ? null : 'ruta');
// Dibujo 3D de un emoji (si falta el archivo, queda el emoji común)
const EH = e => [...String(e)].map(c => c.codePointAt(0).toString(16)).filter(x => x !== 'fe0f').join('-');
const EM = e => `<img class="fe" src="piel/e/${EH(e)}.webp" alt="${esc(e)}" onerror="this.outerHTML=this.alt">`;
const ponE = (el, e) => { if (el.dataset.e !== e) { el.dataset.e = e; el.innerHTML = e ? EM(e) : ''; } };
'''+s[j:]
R("  SFX.key(); let i = 0;\n  $('#rcLetter').classList.add('spin');","  SFX.spin(); let i = 0;\n  $('#rcLetter').classList.add('spin');")
R("$('#rcLetter').textContent = pick(G.letters); if (i++ % 3 === 0) SFX.tick(); }, 70);","if (G) $('#rcLetter').textContent = pick(G.letters); }, 70);")
R("function startRound(L, cat) {\n","function startRound(L, cat) {\n  if (!G) return;\n")
R("  G.next = nextTurn;\n  SFX.coin();","  G.next = nextTurn;\n  SFX.out();")
R("$('#cAv').textContent = av; $('#cName')","ponE($('#cAv'), av); $('#cName')")
R("$('#rcCat .e').textContent = e;","ponE($('#rcCat .e'), e);")
R("$('#pEmoji').textContent = turn ? turn.emoji || '' : '';","ponE($('#pEmoji'), turn ? turn.emoji || '' : '');")
R("""['🥇', '🥈', '🥉'][rank.indexOf(p)]}</div>""","""EM(['🥇', '🥈', '🥉'][rank.indexOf(p)])}</div>""")
R("""<div class="res-e">${solo ? (champ.right >= G.round * .6 ? '🏆' : '⭐') : '🏆'}</div>""","""<div class="res-e">${EM(solo && champ.right < G.round * .6 ? '⭐' : '🏆')}</div>""")
R("function applyPrefs() {","function applyPrefs() {\n  setTimeout(escenario, 0);")
R("  document.querySelector('meta[name=theme-color]').content = S.prefs.theme === 'princess' && !S.prefs.night ? '#ffd3e8' : '#1b2a4a';","  document.querySelector('meta[name=theme-color]').content = S.prefs.theme === 'princess' ? '#5d1f78' : '#1a1044';")
R("  cur = id;\n","  cur = id; escenario(); musica();\n")
R("    ['voice', o.voice ?","    ['music', o.music !== false ? '🎵 Música' : '🔇 Música', o.music !== false],\n    ['voice', o.voice ?")
R("S.prefs.theme === 'princess' ? 'normal' : 'princess'; else S.prefs[k] = !S.prefs[k];","S.prefs.theme === 'princess' ? 'normal' : 'princess'; else if (k === 'music') { S.prefs.music = S.prefs.music === false; } else S.prefs[k] = !S.prefs[k];\n    musica();")
R("$('#voiceInfo').textContent = cv ? 'Voz: ' + cv.name :","$('#voiceInfo').textContent = cv ? 'Voz grabada · los nombres los dice: ' + cv.name :")
R("  show('game', false); stack = ['start'];","  PIEL.sesion(G.listen === 'voz' ? 'play-and-record' : 'playback');\n  { const ls = PFL.lang === 'both' ? ['es', 'en'] : [PFL.main() === 'en' ? 'en' : 'es']; PIEL.precarga(ls.flatMap(l => ['base'].concat(G.cats).map(c => l + '-' + c)).filter(p => (window.VOZ_PACKS || []).includes(p))); }\n  V.sale = 1; T_('bocina', .4);\n  show('game', false); stack = ['start'];")
R("  G.over = true; T = null; clearInterval(tickT); clearTimeout(chooseT); recStop();","  G.over = true; T = null; clearInterval(tickT); clearTimeout(chooseT); recStop(); musica(); if (G.listen !== 'voz') PIEL.sesion('playback');")
R("    if (n < 2","    if (n < 2") if "    if (n < 2" in s else None
R("      if (!matchMedia('(pointer:coarse)').matches || innerWidth > 900 || HUB) $('#joinBox').classList.remove('hidden');","      if (!matchMedia('(pointer:coarse)').matches || innerWidth > 900 || HUB) { $('#joinBox').classList.remove('hidden'); $('#start').classList.remove('sinqr'); }")
R('<section class="screen" id="start">','<section class="screen sinqr" id="start">')
R("  document.body.classList.add('pad');","  document.body.classList.add('pad'); setTimeout(() => { $('#velo').className = ''; }, 0);")
R("/* ================= NAVEGACIÓN ================= */",'''/* ================= ESCENARIO: el micro familiar en la ruta ================= */
// Cada jugador va en una ventanilla (la del que le toca se ilumina), Huesito maneja y en los lugares libres viaja la familia.
const V = { d: 0, vel: 0, turbo: 0, golpe: 0, sale: 0, r: 0, humo: [], salto: {} };
let escAct = '';
function escenario() {
  document.body.classList.toggle('jugando', cur === 'game'); if (HUB) document.body.classList.add('conhub');
  if (cur === 'setup') PIEL.precarga((PFL.lang === 'both' ? ['es', 'en'] : [PFL.main() === 'en' ? 'en' : 'es']).map(l => l + '-base'));
  $('#velo').className = cur === 'game' ? 'nada' : cur === 'start' ? 'suave' : '';
  const l = PFL.main() === 'en' ? 'en' : 'es', src = `piel/img/ros1_${l}.webp`; if ($('#logo1') && $('#logo1').getAttribute('src') !== src) { $('#logo1').src = src; $('#logo2').src = `piel/img/ros2_${l}.webp`; }
  if (!escAct) { escAct = 'x'; PIEL.escena({ bg: 'cielo', ancla: 0, despues: viaje }); }
}
PFL.on(() => escenario());
const quieto = () => !!G && (G.paused || (G.over && V.d > 0));
function tira(x, nom, y, h, d, W) { const im = PIEL.img('piel/img/' + nom + '.webp'); if (!PIEL.listo(im)) return; const w = h * im.naturalWidth / im.naturalHeight; for (let X = -((d % w) + w) % w; X < W; X += w) x.drawImage(im, X, y, w + 1, h); }
const FAMILIA = [['nene', 0], ['papa', 1], ['granjero', 2], ['princesa', 3], ['lobo', 4], ['mama', 5], ['nena', 6], ['oveja', 7]];
function viaje(x, W, H, t, dt) {
  const v = H > W * .87, jug = cur === 'game', A = ARTE_PIEL.micro, hb = v ? Math.min(H * (jug ? .185 : .19), W * .5) : H * (jug ? .345 : .3), wb = hb * A.w / A.h, hr = v ? H * .15 : H * .25, yr = H - hr, suelo = yr + hr * (v ? .62 : .6), u = hb / 7.9;
  if (V.turbo > 0) V.turbo -= dt; if (V.golpe > 0) V.golpe = Math.max(0, V.golpe - dt * 2.4);
  const meta = quieto() ? 0 : (jug ? 5.2 : 3.6) + (V.turbo > 0 ? 7 : 0); V.vel += (meta - V.vel) * Math.min(1, dt * 1.8); V.d += V.vel * dt; V.r += V.vel * dt / (A.rr * wb / u);
  const hm = v ? H * .2 : H * .4; tira(x, 'medio', yr - hm + hm * .06, hm, V.d * u * .45, W); tira(x, 'ruta', yr, hr, V.d * u, W);
  // dónde va el micro: en la partida a la derecha (tele) o en el medio (celu); en el menú pasea de punta a punta
  V.x = V.x == null ? .2 : V.x; const cx = jug ? (v ? .56 : .745) : .5 + (v ? Math.sin(t / 9000) * .1 : Math.tanh(3 * Math.sin(t / 11000)) * .375); V.x += (cx - V.x) * Math.min(1, dt * 1.2);
  const bob = Math.sin(t / 95) * hb * .0035 * Math.min(1, V.vel / 3) + Math.sin(t / 620) * hb * .004, X = V.x * W - wb / 2 + (V.golpe ? Math.sin(t / 28) * V.golpe * hb * .02 : 0), Y = suelo - A.piso * hb + bob;
  x.fillStyle = 'rgba(15,8,35,.34)'; x.beginPath(); x.ellipse(X + wb / 2, suelo + hb * .012, wb * .47, hb * .035, 0, 0, 7); x.fill();
  if (V.vel > 1 && Math.random() < dt * (V.turbo > 0 ? 26 : 7)) V.humo.push({ x: X + wb * .04, y: suelo - hb * .07, r: hb * .018, l: 1 });
  V.humo = V.humo.filter(p => (p.l -= dt * .9) > 0); for (const p of V.humo) { p.x -= (V.vel * u * .5 + 12) * dt; p.y -= hb * .06 * dt; p.r += hb * .05 * dt; x.fillStyle = `rgba(255,255,255,${.5 * p.l})`; x.beginPath(); x.arc(p.x, p.y, p.r, 0, 7); x.fill(); }
  const im = PIEL.img(`piel/img/${S.prefs.theme === 'princess' ? 'micro_pr' : 'micro'}.webp`); if (!PIEL.listo(im)) return; x.drawImage(im, X, Y, wb, hb);
  const ru = PIEL.img('piel/img/rueda.webp'), rr = A.rr * wb; if (PIEL.listo(ru)) for (const [a, b] of A.ruedas) { x.save(); x.translate(X + a * wb, Y + b * hb - bob); x.rotate(V.r); x.drawImage(ru, -rr, -rr, rr * 2, rr * 2); x.restore(); }
  // ventanillas: arriba 5 y abajo 3
  const VT = A.alto.concat(A.bajo), R = A.rad * wb * .985, ps = G ? G.players : cur === 'start' || cur === 'setup' ? allPlayers() : [], orden = [4, 3, 2, 1, 0, 7, 6, 5], usadas = {};
  ps.forEach((p, i) => { const k = orden[i]; if (k == null) return; usadas[k] = 1; const [a, b] = VT[k], turno = !!(T && !T.done && T.p.id === p.id), cxv = X + a * wb, cyv = Y + b * hb, fuera = G && !p.alive;
    x.save(); x.beginPath(); x.arc(cxv, cyv, R, 0, 7); x.fillStyle = turno ? '#ffd23f' : p.color || PCOL[i % PCOL.length]; x.fill(); x.clip(); x.globalAlpha = fuera ? .35 : 1;
    const e = PIEL.img(`piel/e/${EH(p.av)}.webp`), s = R * (turno ? 1.72 : 1.5), by = turno ? -Math.abs(Math.sin(t / 170)) * R * .22 : Math.sin(t / 420 + i) * R * .05; if (PIEL.listo(e)) x.drawImage(e, cxv - s / 2, cyv - s / 2 + by + R * .08, s, s); x.restore();
    if (turno) { x.strokeStyle = '#fff'; x.lineWidth = R * .16; x.beginPath(); x.arc(cxv, cyv, R * (1.06 + .05 * Math.sin(t / 150)), 0, 7); x.stroke(); } });
  FAMILIA.forEach(([q, k], i) => { if (usadas[k]) return; const [a, b] = VT[k]; cabeza(x, q, X + a * wb, Y + b * hb, R, t, i); });
  { const [a, b] = A.chofer, w2 = wb * .078, h2 = hb * .083, X2 = X + a * wb, Y2 = Y + b * hb; x.save(); x.beginPath(); x.rect(X2 - w2, Y2 - h2, w2 * 2, h2 * 2); x.clip(); const al = h2 * 3.3; PIEL.cuadro('huesito', V.vel > 1 ? 'w' : 'i', Math.floor(t / 240), x, X2 - w2 * .3, Y2 + al * .62, al, false); x.restore(); }
}
// tamaño de cada cabeza y a qué altura del cuerpo está (los chicos son más cabezones)
const CAB = { papa: [3.5, .74], mama: [3.4, .74], nena: [2.75, .67], nene: [2.75, .66], princesa: [2.75, .66], granjero: [3.3, .72], oveja: [2.9, .66], lobo: [2.9, .68] };
function cabeza(x, q, X, Y, R, t, i) { const c = CAB[q] || CAB.papa, al = R * c[0], fl = i % 3 === 2; x.save(); x.beginPath(); x.arc(X, Y, R, 0, 7); x.clip(); PIEL.cuadro(q, 'i', Math.floor(t / 520 + i), x, X + (fl ? 1 : -1) * R * .12, Y + al * c[1] + Math.sin(t / 480 + i * 2) * R * .05, al, fl); x.restore(); }
PIEL.zona = () => !$('#ov').classList.contains('hidden') ? $('#ov') : $('#' + cur);

/* ================= NAVEGACIÓN ================= */''')
s=s.replace("sayThen(`${p.name}: ${c.frase} con la ${LN[G.letter]}.`, beginListen)","sayThen(bi(`${p.name}: ${fES(c.id)} con la ${LN[G.letter]}.`, `${p.name}: ${fEN(c.id)} with the letter ${G.letter}.`), beginListen)")
s=s.replace("sayThen(`${T.p.name}: ${CAT[G.cat].frase} con la ${LN[G.letter]}.`, beginListen)","sayThen(bi(`${T.p.name}: ${fES(G.cat)} con la ${LN[G.letter]}.`, `${T.p.name}: ${fEN(G.cat)} with the letter ${G.letter}.`), beginListen)")
R("/* ================= ARRANQUE ================= */\napplyPrefs();","/* ================= ARRANQUE ================= */\napplyPrefs(); PIEL.musica('ruta');")
s=s.replace("let G = null, T = null, tickT","G = null; T = null; let tickT",1).replace("/* ================= ESCENARIO:","let G = null, T = null; // partida y turno\n/* ================= ESCENARIO:",1)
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
d='/home/claude/rosco/pf-lang-dict.js'; q=open(d).read()
if 'Voz grabada' not in q:
    i=q.index('{',q.index('PFL_DICT'))+1; q=q[:i]+"\n  'Voz grabada · los nombres los dice: {0}': 'Recorded voice · names are read by: {0}', 'Jugar ({0})': 'Play ({0})',\n  '¡Ganó {0}!': '{0} wins!', 'Promedio de todos: {0} s': 'Average: {0} s', 'Fácil · {0}': 'Easy · {0}', 'Medio · {0}': 'Medium · {0}', 'Difícil · {0}': 'Hard · {0}', '{0} con la {1}': '{0} with {1}', '{0} no vale': '{0} doesn\\'t count',\n  '{0} le come {1} segundos a {2}.': '{0} eats {1} seconds from {2}.', '{0} le come {1} s a {2}': '{0} eats {1} s from {2}', 'Ronda para {0}.': 'Round goes to {0}.', '{0}, y {1} segundos a {2}': '{0}, and {1} seconds from {2}', 'Letras difíciles (K Ñ Q W X Y)': 'Hard letters (K Ñ Q W X Y)',"+("" if "'Música'" in q else " 'Música': 'Music',")+q[i:]; open(d,'w').write(q)
