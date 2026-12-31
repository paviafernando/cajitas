import re
f='/home/claude/cajitas/index.html'; s=open(f).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,('NO ESTÁ: '+a[:90]); s=s.replace(a,b,n)
def corte(a,b,nuevo):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+nuevo+s[j:]
# ---- estilos y archivos
R('</style>\n</head>','''</style>
<link rel="stylesheet" href="piel/piel.css">
<style>
/* propio de Cajitas sobre la piel común */
#cv{z-index:1;visibility:hidden}
body.jugando #cv{visibility:visible}
#bar{display:none;padding-top:max(8px,env(safe-area-inset-top))}
body.jugando #bar{display:flex}
#bar .info{background:var(--carta);border:2px solid var(--linea);border-radius:15px;padding:5px 8px 4px;min-height:50px}
#bar .info{max-width:380px;margin:0 auto}
#bar .info b{font-family:var(--ttl);font-weight:400;letter-spacing:.01em;font-size:19px}
@media (max-width:420px){#bar{gap:5px;padding-left:7px;padding-right:7px}#bar .ib{width:46px!important;height:46px!important}#bar .info{padding:5px 2px 3px}#bar .info b{font-size:16px}#bar .info span{font-size:12.5px}}
#bar .ib{width:50px;height:50px;font-size:27px}
#dpad{display:none}
body.jugando #dpad:not(.hidden){display:grid}
#dpad button{font-family:system-ui,sans-serif;background:var(--p1);border:3px solid var(--tinta);box-shadow:0 4px 0 var(--tinta),inset 0 2px 0 rgba(255,255,255,.25);font-size:24px}
#dpad button:active{background:#ff9f1c;transform:translateY(3px);box-shadow:0 1px 0 var(--tinta)}
body:not(.land) #dpad{left:auto;right:12px;transform:none;bottom:max(12px,env(safe-area-inset-bottom))}
body:not(.land).padon #toast{bottom:210px}
.screen{padding-top:calc(env(safe-area-inset-top) + 64px);gap:12px;justify-content:flex-start}
#start>.titulo{margin-top:auto}
#start>:last-child{margin-bottom:auto}
#start h1{position:absolute;opacity:0;pointer-events:none;height:0;overflow:hidden}
.fsCorner{top:max(8px,env(safe-area-inset-top));right:max(10px,env(safe-area-inset-right));width:46px;height:46px}
.lv{background:var(--carta);border:3px solid var(--linea);font-family:var(--ttl);font-weight:400}
.lv.cur{border-color:#ff9f1c;box-shadow:0 0 0 3px var(--tinta)}
.lv small{letter-spacing:0;font-family:var(--fx);font-size:14px}
.sect{font-size:20px;color:#fff;font-family:var(--ttl);font-weight:400;margin-top:12px;text-shadow:0 2px 0 var(--tinta)}
#levels header{padding-right:56px}
.modal{background:rgba(20,10,58,.62)}
.seg button,.menu button{border:2px solid var(--linea)}
.seg button.on{background:#ffd23f!important;color:#2b1600!important}
.menu button.primary{border:3px solid var(--tinta)!important}
.whoBox{display:flex;flex-direction:column;align-items:center;padding:10px 14px 12px;border-radius:26px;width:min(620px,94vw)}
.whoBox h2{font-size:clamp(20px,3.6vmin,32px);margin:0}
.who{display:flex;flex-wrap:wrap;justify-content:center}
.wb{position:relative;display:flex;flex-direction:column;align-items:center;width:92px;margin:4px;border-radius:18px;padding:4px 0;font-size:16px}
.wb .av{width:68px;height:68px;border-radius:50%;display:grid;place-items:center;font-size:44px;line-height:1}
.wb.add .av{border:3px dashed rgba(255,255,255,.5);font-size:34px}
.wb .nm{max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.wb small{color:var(--soft);font-size:13px}
.wb .ck{position:absolute;top:0;right:6px;font-size:20px}
.avs{display:grid;grid-template-columns:repeat(8,1fr);gap:6px;margin:12px 0}
@media (max-width:520px){.avs{grid-template-columns:repeat(4,1fr)}}
.avb{font-size:34px;line-height:1;padding:7px 0;border-radius:15px;border:3px solid transparent}
.inp{font:inherit;font-size:22px;padding:.45em .8em;border-radius:15px;text-align:center;width:100%}
@media (orientation:landscape) and (max-height:520px){.screen{gap:7px;padding-top:54px}.titulo{width:min(29vw,240px)}#start .sub{display:none}.big{font-size:22px;padding-left:40px;padding-right:40px}.wb .av{width:52px;height:52px;font-size:34px}.whoBox{padding:6px 12px}}
</style>
</head>''')
R('<canvas id="cv"></canvas>\n','<div id="velo"></div>\n<canvas id="cv"></canvas>\n')
corte('  <div class="logo" id="logo">📦</div>','  <button class="big" id="bPlay">','''  <img class="titulo" id="logo" alt="">
  <h1 id="title">Cajitas</h1>
  <p class="sub" id="subtitle">Empujá cada caja hasta su lugar</p>
  <div class="whoBox"><h2>¿Quién juega?</h2><div class="who" id="who"></div></div>
''')
R('    <button class="pill" id="bSettings">⚙️ Ajustes</button>','    <button class="pill" id="bSettings">⚙️ Ajustes</button>\n    <button class="pill hidden" id="bEdit">✏️ Editar</button>')
R('<!-- niveles -->','''<!-- jugador -->
<div id="newp" class="modal hidden">
  <div class="card">
    <h2 id="newpTitle">Nuevo jugador</h2>
    <input class="inp" id="newName" maxlength="12" placeholder="Nombre" autocomplete="off">
    <div class="avs" id="avs"></div>
    <div class="menu">
      <button class="primary" data-act="savePlayer">¡Listo!</button>
      <button data-act="resetPlayer" class="soloEd">🔄 Reiniciar su progreso</button>
      <button data-act="deletePlayer" class="soloEd">🗑️ Borrar jugador</button>
      <button data-act="closePlayer">↩ Cancelar</button>
    </div>
  </div>
</div>

<!-- niveles -->''')
R('<script>window.PFL_CFG = { bottom: 10, left: 10 };</script>','<script src="piel/arte.js"></script>\n<script src="piel/piel.js"></script>\n<script>window.PFL_CFG = { top: 10, left: 10 };</script>')
# ---- jugadores: el progreso es de cada uno
R("function save(){ try{ localStorage.setItem(KEY, JSON.stringify(P)); }catch(e){} }",'''const PROG = ['best','stars','cur','save'];   // lo que se guarda por jugador
P.jug = P.jug || {};
function save(){ if(P.yo && P.jug[P.yo]) PROG.forEach(k => P.jug[P.yo][k] = P[k]); try{ localStorage.setItem(KEY, JSON.stringify(P)); }catch(e){} }
if(P.piel !== 1){ P.piel = 1; if(P.track === 'off') P.track = 'cajita'; }   // la primera vez con la música nueva''')
R('const maxPlayable = () =>','''function elegir(id){ save(); P.yo = id; const j = P.jug[id]; P.best = j.best == null ? -1 : j.best; P.stars = j.stars || {}; P.cur = Math.min(j.cur || 0, LEVELS.length-1); P.save = j.save || null; G = null; save(); renderWho(); buildGrid(); }
const maxPlayable = () =>''')
# ---- dibujo con las piezas renderizadas
corte("const TH = {","function burst(p, n)",'''const AVS = ['🦄','🐱','🐶','🦊','🐼','🐸','🦁','🐵','🐧','🐰','🐯','🐻','🐨','🐙','🦖','🐝'];
// cada cantidad de cajas tiene su mundo
const MUNDOS = ['granja','bosque','deposito','nieve','castillo'], NOMBRES = ['La granja','El bosque','El depósito','La nieve','El castillo'];
const cajasDe = i => (LEVELS[i].r.match(/[$*]/g) || []).length;
const mundo = () => P.theme === 'princess' ? 'princesa' : MUNDOS[Math.min(5, cajasDe(L ? L.i : 0)) - 1];
const pieza = n => PIEL.img('piel/img/' + n + '.webp');
const HINT = '#ffd23f';
const cx = p => lay.ox + (p % L.w) * lay.ts, cy = p => lay.oy + Math.floor(p / L.w) * lay.ts;
const ease = t => t<0?0:t>1?1:1-(1-t)*(1-t);
function star(x, y, r){ ctx.beginPath(); for(let i=0;i<10;i++){ const a = -Math.PI/2 + i*Math.PI/5, rr2 = i%2 ? r*.45 : r; ctx.lineTo(x+Math.cos(a)*rr2, y+Math.sin(a)*rr2); } ctx.closePath(); }
// las piezas están dibujadas en 1,72 celdas, con el centro de la celda en el centro del dibujo
function poner(n, x, y, ts, k){ const im = pieza(n); if(!PIEL.listo(im)) return; const z = ts*1.72*(k||1); ctx.drawImage(im, x + ts/2 - z/2, y + ts/2 - z/2, z, z); }
const nCaja = (i, on) => P.theme === 'princess' ? (on ? 'b_reg_ok' : 'b_reg' + (i%3 + 1)) : (on ? 'b_caja_ok' : 'b_caja');
const HEROE = () => P.theme === 'princess' ? 'princesa' : 'obrero';
function precarga(){ const m = P.theme === 'princess' ? ['princesa'] : MUNDOS; m.forEach(w => ['w_'+w+0,'w_'+w+1,'f_'+w+0,'f_'+w+1].forEach(pieza)); ['g_normal','g_princesa','b_caja','b_caja_ok','b_reg1','b_reg2','b_reg3','b_reg_ok','obrero','princesa'].forEach(pieza); }
function draw(t){
  ctx.setTransform(dpr,0,0,dpr,0,0); ctx.clearRect(0,0,W,H);
  if(!L || !document.body.classList.contains('jugando')) return;
  const ts = lay.ts, w = mundo(), pr = P.theme === 'princess', N = L.cell.length;
  // sombra de todo el tablero sobre el terreno
  ctx.fillStyle = 'rgba(16,8,40,.3)'; ctx.beginPath(); for(let p=0;p<N;p++) if(L.cell[p]) ctx.rect(cx(p) - ts*.12, cy(p) - ts*.12, ts*1.24, ts*1.3); ctx.fill();
  // piso
  for(let p=0;p<N;p++){ if(L.cell[p]!==2) continue; const x = cx(p), y = cy(p), f = pieza('f_' + w + (((p % L.w) + Math.floor(p / L.w)) % 2));
    if(PIEL.listo(f)) ctx.drawImage(f, x, y, ts+.6, ts+.6);
    if(L.cell[p-L.w] === 1){ ctx.fillStyle = 'rgba(20,10,40,.2)'; ctx.fillRect(x, y, ts+.6, ts*.16); }
    if(L.cell[p-1] === 1){ ctx.fillStyle = 'rgba(20,10,40,.13)'; ctx.fillRect(x, y, ts*.1, ts+.6); }
  }
  for(const p of L.goals){ const k = (pr ? .8 : .78)*(1 + .05*Math.sin(t/300 + p)), im = pieza(pr ? 'g_princesa' : 'g_normal'), z = ts*k, x = cx(p)+ts/2, y = cy(p)+ts/2;
    ctx.fillStyle = 'rgba(255,240,150,' + (.22 + .12*Math.sin(t/300 + p)) + ')'; ctx.beginPath(); ctx.arc(x, y, ts*.47, 0, 7); ctx.fill(); if(PIEL.listo(im)) ctx.drawImage(im, x - z/2, y - z/2, z, z); }
  // camino de la ayuda
  if(G.hint){ const a = .6 + .4*Math.sin(t/180); ctx.fillStyle = HINT; ctx.strokeStyle = '#1b0f33'; ctx.lineWidth = Math.max(1.5, ts*.03);
    G.hint.path.forEach((p, i) => { if(i === 0) return; ctx.globalAlpha = a; ctx.beginPath(); ctx.arc(cx(p)+ts/2, cy(p)+ts/2, ts*.1, 0, 7); ctx.fill(); ctx.stroke(); }); ctx.globalAlpha = 1; }
  // paredes, cajas y personaje, de atrás para adelante
  let k = 1; if(anim) k = ease((t - anim.t0) / anim.dur); const cosas = [];
  for(let p=0;p<N;p++) if(L.cell[p] === 1){ const x = cx(p), y = cy(p); cosas.push([y, () => poner('w_' + w + ((p*7 + Math.floor(p/L.w)*3) % 5 < 2 ? 1 : 0), x, y, ts)]); }
  G.boxes.forEach((b, i) => {
    let x = cx(b), y = cy(b); const mueve = anim && anim.bi === i && k < 1, on = L.goalSet.has(b) && !mueve, dead = G.dead.has(b);
    if(mueve){ x = cx(anim.bFrom) + (x - cx(anim.bFrom))*k; y = cy(anim.bFrom) + (y - cy(anim.bFrom))*k; }
    if(dead && !on) x += Math.sin(t/60)*ts*.012;
    cosas.push([y, () => { ctx.fillStyle = 'rgba(16,8,40,.22)'; ctx.fillRect(x + ts*.1, y + ts*.2, ts*.9, ts*.82); poner(nCaja(i, on), x, y, ts, on ? 1 + .025*Math.sin(t/260 + b) : 1);
      if(dead && !on){ ctx.lineCap = 'round'; for(const [c, lw] of [['#1b0f33', .15], ['#ff4d4d', .085]]){ ctx.strokeStyle = c; ctx.lineWidth = ts*lw; ctx.beginPath(); ctx.moveTo(x+ts*.32, y+ts*.08); ctx.lineTo(x+ts*.68, y+ts*.44); ctx.moveTo(x+ts*.68, y+ts*.08); ctx.lineTo(x+ts*.32, y+ts*.44); ctx.stroke(); } } }]);
  });
  let px = cx(G.player), py = cy(G.player);
  if(anim && k < 1){ px = cx(anim.pFrom) + (px - cx(anim.pFrom))*k; py = cy(anim.pFrom) + (py - cy(anim.pFrom))*k; }
  if(G.shake && t - G.shake < 250){ const [dx, dy] = [[0,-1],[1,0],[0,1],[-1,0]][G.face]; const s = Math.sin((t - G.shake)/250*Math.PI)*ts*.1; px += dx*s; py += dy*s; }
  if(anim) G.anduvo = t; const sigue = t - (G.anduvo || 0) < 90, empuja = anim ? anim.bi != null : sigue && G.empujo; if(anim) G.empujo = anim.bi != null;
  const dir = ['u','r','d','r'][G.face], cuad = Math.floor((G.moves + Math.min(k, .99)) * 2) % 4;
  cosas.push([py + ts*.04, () => { const X = px + ts/2, Y = py + ts*.8; ctx.fillStyle = 'rgba(16,8,40,.28)'; ctx.beginPath(); ctx.ellipse(X, Y, ts*.3, ts*.1, 0, 0, 7); ctx.fill();
    if(G.won) PIEL.cuadro(HEROE(), 'c', Math.floor(t/170), ctx, X, Y - Math.abs(Math.sin(t/170))*ts*.16, ts*1.42);
    else PIEL.cuadro(HEROE(), dir + (sigue ? (empuja ? 'p' : 'w') : 'i'), sigue ? cuad : Math.floor(t/480), ctx, X, Y, ts*1.42, G.face === 3); }]);
  cosas.sort((a, b) => a[0] - b[0]).forEach(c => c[1]());
  if(G.hint){ const h = G.hint, bx = cx(h.box)+ts/2, by = cy(h.box)+ts*.36, [dx, dy] = [[0,-1],[1,0],[0,1],[-1,0]][h.d], sh = ts*(.62 + .08*Math.sin(t/150));
    ctx.save(); ctx.translate(bx + dx*sh, by + dy*sh); ctx.rotate(Math.atan2(dy, dx)); ctx.beginPath(); ctx.moveTo(ts*.28, 0); ctx.lineTo(-ts*.14, -ts*.25); ctx.lineTo(-ts*.06, 0); ctx.lineTo(-ts*.14, ts*.25); ctx.closePath(); ctx.lineJoin = 'round'; ctx.strokeStyle = '#1b0f33'; ctx.lineWidth = ts*.1; ctx.stroke(); ctx.fillStyle = HINT; ctx.fill(); ctx.restore(); }
  // partículas
  for(let i = particles.length-1; i >= 0; i--){ const q = particles[i]; q.life -= 16; if(q.life <= 0){ particles.splice(i, 1); continue; }
    q.x += q.vx; q.y += q.vy; q.vy += q.g; q.r += q.vr;
    ctx.save(); ctx.globalAlpha = Math.min(1, q.life/400); ctx.translate(q.x, q.y); ctx.rotate(q.r); ctx.fillStyle = q.c;
    if(q.star){ star(0, 0, q.s); ctx.fill(); } else ctx.fillRect(-q.s/2, -q.s/4, q.s, q.s/2);
    ctx.restore(); }
}
const particles = [];
const COLORS = () => P.theme === 'princess' ? ['#ff5c9a','#ffd166','#b06ae0','#8fd3ff','#fff'] : ['#ffd23f','#36d07a','#4d7cfe','#ff5b5b','#fff'];
''')
i=s.index("const rr = (x,y,w,h,r)") if "const rr = (x,y,w,h,r)" in s else -1
R("if(P.dpad){ if(land) aw -= 200; else ah -= 200; }\n  const ts = Math.floor(Math.min(aw / L.w, ah / L.h, 120));\n  lay.ts = ts; lay.ox = ax + Math.floor((aw - ts*L.w)/2); lay.oy = barH + Math.floor((ah - ts*L.h)/2);",
  "if(P.dpad){ if(land) aw -= 200; else ah -= 204; } else if(!land) ah -= 50;\n  const ts = Math.floor(Math.min(aw / (L.w + .1), ah / (L.h + .45), 120));\n  lay.ts = ts; lay.ox = ax + Math.floor((aw - ts*L.w)/2); lay.oy = barH + Math.floor((ah - ts*(L.h + .45))/2 + ts*.4);")
R("function showScreen(id){ ['#start', '#levels'].forEach(s => $(s).classList.toggle('hidden', s !== id));","function showScreen(id){ ['#start', '#levels'].forEach(s => $(s).classList.toggle('hidden', s !== id)); document.body.classList.toggle('jugando', !id); escenario(id); if(id === '#start') renderWho();")
R("function buildGrid(){",'''// el lugar de fondo: el patio con cajas en el menú, el mundo del nivel mientras se juega
function escenario(id){
  const pr = P.theme === 'princess'; $('#velo').className = id === '#start' ? 'suave' : id ? '' : 'nada';
  if(id || !L) PIEL.escena({bg:pr ? 'menu_princesa' : 'menu_caja', ancla:.7, gente:[{s:pr ? 'princesa' : 'obrero', x0:.06, x1:.94, y:.93, yp:.955, h:.24, hp:.15, v:.055}, {s:'huesito', x0:.05, x1:.95, y:.955, yp:.975, h:.13, hp:.085, v:.075}]});
  else { const sg = LEVELS[Math.min(L.i + 1, LEVELS.length - 1)] && MUNDOS[Math.min(5, cajasDe(Math.min(L.i + 1, LEVELS.length - 1))) - 1]; PIEL.escena({bg:'t_' + mundo()}); if(!pr) PIEL.img('piel/img/t_' + sg + (H > W ? '_p' : '_l') + '.webp'); }
}
function renderWho(){
  const ids = Object.keys(P.jug);
  $('#who').innerHTML = ids.map(id => { const j = P.jug[id], st = Object.values(id === P.yo ? P.stars : j.stars || {}).reduce((a, b) => a + b, 0); return `<button class="wb${id === P.yo ? ' on' : ''}" data-jug="${id}"><span class="av">${j.av}</span><span class="nm" data-pfl-skip></span><small>⭐ ${st}</small></button>`; }).join('') + (ids.length < 8 ? '<button class="wb add" data-jug=""><span class="av">➕</span><span class="nm">Nuevo</span></button>' : '');
  document.querySelectorAll('#who .wb').forEach(b => { const j = P.jug[b.dataset.jug]; if(j) b.querySelector('.nm').textContent = j.name; b.onclick = () => { sfx('click'); if(!j) return abrirJugador(); if(editando){ editando = false; return abrirJugador(b.dataset.jug); } elegir(b.dataset.jug); }; });
  $('#bEdit').classList.toggle('hidden', !ids.length); $('#bEdit').classList.toggle('on', editando); $('#bPlay').textContent = ids.length ? '▶ Jugar' : '➕ Crear jugador';
}
let editando = false, edId = null, edAv = AVS[0];
function abrirJugador(id){
  edId = id || null; const j = id && P.jug[id]; edAv = j ? j.av : AVS[Math.floor(Math.random()*AVS.length)];
  $('#newpTitle').textContent = j ? 'Editar jugador' : 'Nuevo jugador'; $('#newName').value = j ? j.name : ''; document.querySelectorAll('.soloEd').forEach(b => b.classList.toggle('hidden', !j));
  $('#avs').innerHTML = AVS.map(a => `<button class="avb${a === edAv ? ' on' : ''}">${a}</button>`).join('');
  document.querySelectorAll('#avs .avb').forEach((b, i) => b.onclick = () => { edAv = AVS[i]; document.querySelectorAll('#avs .avb').forEach(x => x.classList.toggle('on', x === b)); sfx('click'); });
  openModal('#newp');
}
function guardarJugador(){
  const name = ($('#newName').value.trim() || 'Jugador').slice(0, 12);
  if(edId){ Object.assign(P.jug[edId], {name, av:edAv}); save(); }
  else { const id = 'j' + Math.random().toString(36).slice(2, 8), primero = !Object.keys(P.jug).length; P.jug[id] = {name, av:edAv, best:-1, stars:{}, cur:0, save:null};
    if(primero){ P.yo = id; save(); } else elegir(id); }   // el primero se queda con lo que ya estaba jugado en este aparato
  closeModal('#newp'); editando = false; renderWho(); buildGrid();
}
let seguro = 0;
function borrarJugador(todo){
  if(performance.now() - seguro > 3000){ seguro = performance.now(); toast(todo ? 'Tocá otra vez para borrarlo (se pierden sus estrellas)' : 'Tocá otra vez para que empiece de cero', 2800); return; }
  seguro = 0; const id = edId; if(todo) delete P.jug[id]; else Object.assign(P.jug[id], {best:-1, stars:{}, cur:0, save:null});
  if(P.yo === id){ P.yo = null; const o = todo ? Object.keys(P.jug)[0] : id; P.best = -1; P.stars = {}; P.cur = 0; P.save = null; G = null; if(o) elegir(o); }
  save(); closeModal('#newp'); editando = false; renderWho(); buildGrid();
}

function buildGrid(){''')
R("s.textContent = `${'📦🎁'[0] && (P.theme==='princess'?'🎁':'📦').repeat(nb)}  ${nb} ${P.theme==='princess' ? (nb>1?'regalos':'regalo') : (nb>1?'cajas':'caja')}`;","s.innerHTML = `${(P.theme==='princess'?'🎁':'📦').repeat(nb)} <span>${P.theme==='princess' ? nb + ' ' + (nb>1?'regalos':'regalo') : NOMBRES[Math.min(5, nb)-1]}</span>`;")
R("$('#logo').textContent = P.theme === 'princess' ? '🎁' : '📦';","logoIdioma();")
R("function applyPrefs(){","function logoIdioma(){ $('#logo').src = 'piel/img/' + (P.theme === 'princess' ? 'reg_' : 'caj_') + (PFL.main() === 'en' ? 'en' : 'es') + '.webp'; }\nPFL.on(logoIdioma);\nfunction applyPrefs(){")
R("  layout(); buildGrid();\n}","  layout(); buildGrid(); renderWho(); precarga(); escenario(['#start','#levels'].find(s => !$(s).classList.contains('hidden')) || null);\n}")
R("? '#ffd3e8' : '#1d2540';","? '#5d1f78' : '#1a1044';")
R("$('#bPlay').onclick = () => { showScreen(null);","$('#bEdit').onclick = () => { editando = !editando; renderWho(); if(editando) toast('Tocá un jugador para cambiarlo'); };\n$('#newName').addEventListener('keydown', e => { e.stopPropagation(); if(e.key === 'Enter') guardarJugador(); });\n$('#bPlay').onclick = () => { if(!P.yo || !P.jug[P.yo]) return abrirJugador(); showScreen(null);")
R("  if(a === 'home'){","  if(a === 'savePlayer') guardarJugador();\n  if(a === 'resetPlayer') borrarJugador(false);\n  if(a === 'deletePlayer') borrarJugador(true);\n  if(a === 'closePlayer') closeModal('#newp');\n  if(a === 'home'){")
R("for(const m of ['#settings', '#pause'])","for(const m of ['#newp', '#settings', '#pause'])")
R("function startGame(i, resume){","function startGame(i, resume){ showScreen(null); ")
R("  G.dead = deadBoxes();\n  layout(); updateBar();\n","  G.dead = deadBoxes();\n  layout(); updateBar(); if(document.body.classList.contains('jugando')) escenario(null);\n")
# ---- sonido grabado
i=s.index("/* ================= AUDIO (todo sintetizado, sin archivos) ================= */"); j=s.index("/* ================= INICIO ================= */")
s=s[:i]+'''/* ================= AUDIO (música, efectos y ambientes grabados: ver piel/CREDITOS.md) ================= */
const A = {ctx:null};
PIEL.efectos = ['paso1','paso2','empuja','llega','choque','deshacer','uy','pista','toque','gana','aplauso','confeti','brillo'];
PIEL.sfxOn = () => P.sfx; PIEL.musOn = () => P.track !== 'off';
function unlockAudio(){ const nuevo = !A.ctx; A.ctx = PIEL.ac(); if(!nuevo || !A.ctx) return; setVolumes(); startMusic(); for(const k in P.amb) if(P.amb[k]) setAmbient(k, true); }
function setVolumes(){ PIEL.volumen(P.vol * .5); if(A.amb) A.amb.gain.value = P.vol * 1.3; }
let pie = 0;
function sfx(n){
  switch(n){
    case 'step': PIEL.toca(++pie % 2 ? 'paso1' : 'paso2', .22, .95 + Math.random()*.12); break;
    case 'push': PIEL.toca('empuja', .5, .92 + Math.random()*.16); break;
    case 'goal': PIEL.toca('empuja', .3); PIEL.toca('llega', .5); break;
    case 'bump': PIEL.toca('choque', .5); break;
    case 'undo': PIEL.toca('deshacer', .5); break;
    case 'oops': PIEL.toca('uy', .55); break;
    case 'hint': PIEL.toca('pista', .5); break;
    case 'click': PIEL.toca('toque', .5); break;
    case 'win': PIEL.toca('gana', .7); PIEL.toca('confeti', .45, 1, .15); PIEL.toca('aplauso', .5, 1, .35); break;
  }
}
function startMusic(){ PIEL.musica(P.track === 'off' ? null : P.track); }
/* ---- ambientes grabados, en loop y mezclables ---- */
const AMB = {};
function setAmbient(name, on){
  if(!A.ctx) return; const C = A.ctx;
  if(!A.amb){ A.amb = C.createGain(); A.amb.connect(C.destination); setVolumes(); }
  if(AMB[name]){ const a = AMB[name]; delete AMB[name]; a.fin = true; if(a.s){ a.g.gain.setTargetAtTime(0, C.currentTime, .3); setTimeout(() => { try{ a.s.stop(); }catch(e){} a.g.disconnect(); }, 1500); } }
  if(!on) return; const a = AMB[name] = {};
  fetch('piel/amb/' + name + '.mp3').then(r => r.arrayBuffer()).then(b => new Promise((ok, no) => C.decodeAudioData(b, ok, no))).then(d => { if(a.fin) return;
    a.s = C.createBufferSource(); a.g = C.createGain(); a.g.gain.value = 0; a.g.gain.setTargetAtTime(1, C.currentTime, .6); a.s.buffer = d; a.s.loop = true; a.s.connect(a.g); a.g.connect(A.amb); a.s.start(); }).catch(() => {});
}

'''+s[j:]
R("document.addEventListener('visibilitychange', () => { if(document.hidden){ A.ctx && A.ctx.suspend(); } else { A.ctx && A.ctx.resume(); if(G) wake(); } });","document.addEventListener('visibilitychange', () => { if(document.hidden){ A.ctx && A.ctx.suspend(); } else if(G) wake(); });")
R("applyPrefs(); showScreen('#start');","if(P.yo && !P.jug[P.yo]) P.yo = null; if(!P.yo && Object.keys(P.jug)[0]) elegir(Object.keys(P.jug)[0]);\nif(HUB) document.body.classList.add('conhub0');\napplyPrefs(); showScreen('#start');\nPIEL.zona = () => [...document.querySelectorAll('.modal:not(.hidden)')].pop() || document.querySelector('.screen:not(.hidden)') || document.body;")
s=s.replace('👣','👟')
open(f,'w').write(s)
d='/home/claude/cajitas/pf-lang-dict.js'; q=open(d).read()
if '¿Quién juega?' not in q:
    i=q.index('{',q.index('PFL_DICT'))+1; q=q[:i]+"""
  '¿Quién juega?': 'Who\\'s playing?', 'Nuevo': 'New', 'Nuevo jugador': 'New player', 'Editar jugador': 'Edit player', 'Editar': 'Edit', 'Crear jugador': 'Create player', '¡Listo!': 'Done!', 'Nombre': 'Name', 'Tu nombre': 'Your name',
  'Reiniciar su progreso': 'Reset their progress', 'Borrar jugador': 'Delete player', 'Cancelar': 'Cancel', 'Tocá un jugador para cambiarlo': 'Tap a player to change them',
  'Tocá otra vez para borrarlo (se pierden sus estrellas)': 'Tap again to delete (their stars will be lost)', 'Tocá otra vez para que empiece de cero': 'Tap again to start from zero',
  'La granja': 'The farm', 'El bosque': 'The forest', 'El depósito': 'The warehouse', 'La nieve': 'The snow', 'El castillo': 'The castle',"""+q[i:]; open(d,'w').write(q)
