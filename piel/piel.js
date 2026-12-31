/* piel.js — la "piel" común de los juegos de PF Juegos (Cajitas, Palabra secreta, Rosco viajero…):
 * emojis en 3D (tipografía propia), escenarios con personajes animados, música y efectos grabados,
 * narrador grabado en vez de la voz del navegador, y números del control en los botones.
 * Se carga ANTES de pf-lang.js. Sin ?. ni ?? ni flechas, para los navegadores viejos de las teles. */
(function () {
  'use strict';
  var P = window.PIEL = {}, B = 'piel/', D = document, H = D.documentElement;
  var QS = {}; try { new URLSearchParams(location.search).forEach(function (v, k) { QS[k] = v; }); } catch (e) {}

  /* ---------- Emojis 3D: sólo si el navegador sabe dibujar la tipografía ---------- */
  function hayColor() {
    var c = D.createElement('canvas'); c.width = c.height = 40; var x = c.getContext('2d'); x.font = '28px PFE'; x.fillText('\uD83D\uDD0A', 2, 30);
    var d = x.getImageData(0, 0, 40, 40).data, n = 0; for (var i = 0; i < d.length; i += 4) if (d[i + 3] > 40 && (Math.abs(d[i] - d[i + 1]) > 12 || Math.abs(d[i] - d[i + 2]) > 12)) n++; return n > 25;
  }
  try { D.fonts.load('28px PFE', '\uD83D\uDD0A').then(function () { try { if (hayColor()) H.classList.add('e3d'); } catch (e) {} P.lista = true; }, function () {}); } catch (e) {}

  /* ---------- Sonido ---------- */
  var AC = null, BUF = {}, ME = null, cur = null, quiero = null, hablando = false;
  P.sfxOn = function () { return true; }; P.musOn = function () { return true; }; P.vozOn = function () { return true; }; P.volMus = .3; P.efectos = [];
  function carga(n) { if (BUF[n]) return; BUF[n] = 1; fetch(B + 'sfx/' + n + '.mp3').then(function (r) { return r.arrayBuffer(); }).then(function (b) { return new Promise(function (ok, ko) { AC.decodeAudioData(b, ok, ko); }); }).then(function (d) { BUF[n] = d; }).catch(function () { delete BUF[n]; }); }
  P.sesion = function (t) { try { if (navigator.audioSession) navigator.audioSession.type = t || 'playback'; } catch (e) {} };
  P.ac = function () { try { if (!AC) { P.sesion(); AC = new (window.AudioContext || window.webkitAudioContext)(); } if (AC.state === 'suspended') AC.resume(); } catch (e) {} if (AC) P.efectos.forEach(carga); if (AC && quiero) P.musica(quiero); return AC; };
  function despierta() { try { if (AC && AC.state !== 'running') AC.resume(); } catch (e) {} }
  P.toca = function (n, vol, rate, cuando) { despierta(); if (!P.sfxOn() || !AC || !BUF[n] || BUF[n] === 1) return; try { var s = AC.createBufferSource(), g = AC.createGain(); s.buffer = BUF[n]; s.playbackRate.value = rate || 1; g.gain.value = vol == null ? .5 : vol; s.connect(g); g.connect(AC.destination); s.start(AC.currentTime + (cuando || 0)); } catch (e) {} };
  function vol() { if (ME) ME.volume = Math.max(0, Math.min(1, P.volMus * (hablando ? .3 : 1))); }
  P.volumen = function (v) { P.volMus = v; vol(); };
  P.musica = function (n) { // un solo reproductor: en iPhone queda habilitado con el primer toque
    quiero = n; if (!AC) return; if (!n || !P.musOn() || D.hidden) { if (ME) ME.pause(); cur = null; return; } if (n === cur && ME && !ME.paused) return;
    if (!ME) { ME = new Audio(); ME.loop = true; } if (cur !== n) ME.src = B + 'music/' + n + '.mp3'; cur = n; vol(); var p = ME.play(); if (p && p.catch) p.catch(function () { cur = null; });
  };
  D.addEventListener('pointerdown', function () { P.ac(); }, true); D.addEventListener('keydown', function () { P.ac(); }, true);
  D.addEventListener('visibilitychange', function () { if (D.hidden) { if (ME) ME.pause(); cur = null; } else if (AC) { AC.resume(); P.musica(quiero); } });

  /* ---------- Narrador: reemplaza a speechSynthesis cuando la frase (o una parte) está grabada ---------- */
  var SS = window.speechSynthesis, nat = SS && SS.speak ? SS.speak.bind(SS) : null, natC = SS && SS.cancel ? SS.cancel.bind(SS) : null, cola = [], suena = null, turno = 0, PK = {};
  if (!SS) {
    try { SS = { getVoices: function () { return []; }, speaking: false, pending: false, paused: false, pause: function () {}, resume: function () {}, addEventListener: function () {} }; Object.defineProperty(window, 'speechSynthesis', { value: SS, configurable: true }); } catch (e) {}
    if (!window.SpeechSynthesisUtterance) window.SpeechSynthesisUtterance = function (t) { this.text = t || ''; this.lang = ''; this.rate = 1; this.pitch = 1; this.volume = 1; };
  }
  function lim(t) { return String(t).toLowerCase().replace(/[¡!¿?.,;:…"“”()«»—–]/g, ' ').replace(/\s+/g, ' ').trim(); }
  function voces(l) { return (window.VOZ || {})[l] || {}; }
  // corta la frase en pedazos grabados y pedazos para la voz del navegador (los nombres, por ejemplo)
  function trozos(t, l) {
    var V = voces(l), full = lim(t); if (!full) return []; if (V[full]) return [{ c: V[full] }];
    var w = full.split(' '), raw = String(t).match(/[^\s¡!¿?.,;:…"“”()«»—–]+[!?.,;:…"”)»]*/g) || [], out = [], i = 0; if (raw.length !== w.length) raw = w;
    while (i < w.length) {
      var j = w.length, hit = null; for (; j > i; j--) { hit = V[w.slice(i, j).join(' ')]; if (hit) break; }
      if (hit) { out.push({ c: hit, w: raw.slice(i, j), n: j - i }); i = j; } else { var u = out[out.length - 1]; if (u && u.t) u.t += ' ' + raw[i]; else out.push({ t: raw[i] }); i++; }
    }
    // si quedan partes sin grabar, las palabras sueltas van con la misma voz que ellas (no se corta "Turno · de · Emi")
    if (out.some(function (x) { return x.t; })) { var o2 = []; out.forEach(function (x) { var t = x.t || (x.n < 2 ? x.w.join(' ') : ''), u = o2[o2.length - 1]; if (!t) o2.push(x); else if (u && u.t) u.t += ' ' + t; else o2.push({ t: t }); }); return o2; }
    return out;
  }
  P.grabada = function (t, l) { var s = trozos(t, l); return s.length > 0 && s.every(function (x) { return x.c; }); };
  function pack(p) { if (!PK[p]) PK[p] = fetch(B + 'voz/' + p + '.mp3').then(function (r) { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(function () { delete PK[p]; return null; }); return PK[p]; }
  P.precarga = function (ps) { ps.forEach(pack); };
  function clip(x, id, cb, seco, vel) {
    var tarde = false, tm = setTimeout(function () { if (id === turno) { tarde = true; seco(); } }, 1300); // si todavía está bajando, esta vez habla el navegador
    pack(x[0]).then(function (b) {
      clearTimeout(tm); if (tarde || id !== turno) return; if (!b || !AC) return seco();
      AC.decodeAudioData(b.slice(x[1], x[1] + x[2]), function (d) { if (id !== turno) return; var s = AC.createBufferSource(), g = AC.createGain(); g.gain.value = 1.25; s.buffer = d; s.playbackRate.value = vel || 1; s.connect(g); g.connect(AC.destination); suena = s; s.onended = function () { if (id === turno) cb(); }; s.start(); }, seco);
    });
  }
  function nativo(txt, u, id, cb) {
    if (!nat) return cb(); var c = new SpeechSynthesisUtterance(txt), ok = false, fin = function () { if (!ok) { ok = true; if (id === turno) cb(); } }; c.lang = u.lang || 'es-AR'; if (u.voice) c.voice = u.voice; c.rate = u.rate; c.pitch = u.pitch; c.volume = u.volume; c.onend = fin; c.onerror = fin; nat(c); setTimeout(fin, 2500 + txt.length * 110);
  }
  function sigue() {
    if (!cola.length) { hablando = false; vol(); return; }
    hablando = true; vol(); var it = cola[0], id = turno, k = 0;
    (function nx() {
      if (id !== turno) return; if (k >= it.s.length) { cola.shift(); try { if (it.u.onend) it.u.onend({ utterance: it.u }); } catch (e) {} if (id === turno) setTimeout(function () { if (id === turno) sigue(); }, 60); return; }
      var s = it.s[k++]; if (s.t) return nativo(s.t, it.u, id, nx); clip(s.c, id, nx, function () { nativo(it.u.text, it.u, id, function () { k = it.s.length; nx(); }); }, 1 + ((it.u.rate || 1) - 1) * .6);
    })();
  }
  function habla(u) {
    despierta();
    var l = (u.lang || 'es').slice(0, 2) === 'en' ? 'en' : 'es', s = u.text && u.volume !== 0 && AC && AC.state === 'running' ? trozos(u.text, l) : [];
    if (!s.some(function (x) { return x.c; })) { if (!cola.length) { if (nat) return nat(u); setTimeout(function () { if (u.onend) u.onend({}); }, 400 + String(u.text).length * 45); return; } s = [{ t: u.text }]; }
    cola.push({ u: u, s: s }); if (cola.length === 1) sigue();
  }
  function calla() { turno++; cola = []; if (suena) { try { suena.onended = null; suena.stop(); } catch (e) {} suena = null; } hablando = false; vol(); if (natC) natC(); }
  try { SS.speak = habla; SS.cancel = calla; } catch (e) {}

  /* ---------- Escenario: fondo pintado + personajes que caminan ---------- */
  var cv = null, cx = null, W = 0, Hh = 0, dpr = 1, esc = null, IM = {}, act = [], anda = false, t0 = 0;
  function img(src) { var i = IM[src]; if (!i) { i = IM[src] = new Image(); i.src = src; } return i; }
  P.img = img; P.listo = function (i) { return i && i.complete && i.naturalWidth > 0; };
  function mide() { if (!cv) return; dpr = Math.min(window.devicePixelRatio || 1, 2); W = innerWidth; Hh = innerHeight; cv.width = W * dpr; cv.height = Hh * dpr; }
  P.escena = function (e) { // {bg:'menu', gente:[{s:'obrero', x0,x1, y, h, v}]}
    if (!cv) { cv = D.createElement('canvas'); cv.id = 'escena'; D.body.insertBefore(cv, D.body.firstChild); cx = cv.getContext('2d'); mide(); addEventListener('resize', mide); }
    esc = e; act = e && e.gente ? e.gente.map(function (g) { var a = {}; for (var k in g) a[k] = g[k]; a.x = g.x != null ? g.x : g.x0 + Math.random() * (g.x1 - g.x0); a.d = a.d || (Math.random() < .5 ? -1 : 1); a.e = 0; return a; }) : [];
    if (!anda) { anda = true; requestAnimationFrame(cuadro); }
  };
  P.cuadro = function (hoja, a, i, x, X, Y, alto, flip) { // dibuja un cuadro de una hoja de personajes, parado en X,Y
    var m = (window.ARTE_PIEL || {})[hoja], im = img(B + 'img/' + hoja + '.webp'); if (!m || !P.listo(im)) return false; var L = m.a[a] || m.a.i, f = L[i % L.length], k = alto / (m.alto || m.h); x.save(); x.translate(X, Y); if (flip) x.scale(-1, 1); x.drawImage(im, (f % m.cols) * m.w, Math.floor(f / m.cols) * m.h, m.w, m.h, -m.ax * k, -m.ay * k, m.w * k, m.h * k); x.restore(); return true;
  };
  function cuadro(t) {
    requestAnimationFrame(cuadro); if (!esc || D.hidden || t - t0 < 30) return; var dt = Math.min(.1, (t - t0) / 1000); t0 = t; cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var v = Hh > W, im = img(B + 'img/' + esc.bg + (v ? '_p' : '_l') + '.webp'); if (!P.listo(im)) return; var k = Math.max(W / im.naturalWidth, Hh / im.naturalHeight), w = im.naturalWidth * k, h = im.naturalHeight * k, ox = (W - w) / 2, oy = (Hh - h) * (esc.ancla == null ? .5 : esc.ancla); cx.drawImage(im, ox, oy, w, h);
    if (esc.antes) esc.antes(cx, W, Hh, t, dt, { ox: ox, oy: oy, w: w, h: h, v: v });
    act.sort(function (a, b) { return a.y - b.y; }).forEach(function (a) {
      if (a.q > 0) { a.q -= dt; } else { a.x += a.d * a.v * dt; if (a.x > a.x1) { a.d = -1; } if (a.x < a.x0) { a.d = 1; } if (Math.random() < dt * .12) a.q = 1 + Math.random() * 2.5; }
      var y = v && a.yp != null ? a.yp : a.y, al = (v && a.hp ? a.hp : a.h) * h, X = ox + (v ? .5 + (a.x - .5) * 1.1 : a.x) * w, Y = oy + y * h; cx.fillStyle = 'rgba(20,10,40,.22)'; cx.beginPath(); cx.ellipse(X, Y, al * .26, al * .055, 0, 0, 7); cx.fill();
      P.cuadro(a.s, a.q > 0 ? 'i' : 'w', Math.floor(t / (a.q > 0 ? 420 : 125)), cx, X, Y, al, a.d < 0);
    });
    if (esc.despues) esc.despues(cx, W, Hh, t, dt, { ox: ox, oy: oy, w: w, h: h, v: v });
  }

  /* ---------- Números del control de la tele en cada botón (regla 4b) ---------- */
  var tvk = QS.tv != null || QS.hub != null, buf = '', bufT = 0;
  function marca() { if (tvk && !H.classList.contains('tvk')) { H.classList.add('tvk'); if (P.alMarcar) P.alMarcar(); } } marca();
  function vis(e) { if (e.disabled || !e.offsetParent) return false; var r = e.getBoundingClientRect(); return r.width > 4 && r.height > 4 && getComputedStyle(e).visibility !== 'hidden'; }
  P.zona = function () { return D.body; };
  function pone(b, v) { if (b.getAttribute('data-num') === v) return; b.setAttribute('data-num', v); if (getComputedStyle(b).position === 'static') b.style.position = 'relative'; }
  function numera() {
    if (!tvk) return; var z = P.zona(); if (!z) return; var l = [].slice.call(z.querySelectorAll('button')).filter(vis), big = l.filter(function (b) { return b.classList.contains('big') || b.classList.contains('primary'); })[0], fijo = l.filter(function (b) { return b.getAttribute('data-fijo') != null; }), res = l.filter(function (b) { return b !== big; }), two = res.length > 9, old = D.querySelectorAll('[data-num]'), i;
    if (fijo.length) { for (i = 0; i < old.length; i++) if (fijo.indexOf(old[i]) < 0) old[i].removeAttribute('data-num'); fijo.forEach(function (b) { pone(b, b.getAttribute('data-fijo')); }); return; } // pantallas con números elegidos a mano
    for (i = 0; i < old.length; i++) if (l.indexOf(old[i]) < 0) old[i].removeAttribute('data-num'); if (big) pone(big, '0');
    res.forEach(function (b, n) { var v = String(two ? n + 11 : n + 1); pone(b, v); });
  }
  setInterval(numera, 350);
  function aprieta(n) { var b = D.querySelector('[data-num="' + n + '"]'); if (b) { b.click(); setTimeout(numera, 60); return true; } return false; }
  addEventListener('keydown', function (e) {
    var k = e.keyCode, n = k >= 48 && k <= 57 ? k - 48 : k >= 96 && k <= 105 ? k - 96 : -1; if (n < 0 || e.ctrlKey || e.altKey || e.metaKey || /INPUT|TEXTAREA|SELECT/.test((e.target || {}).nodeName || '')) return; if (!tvk) { tvk = true; marca(); numera(); }
    e.preventDefault(); e.stopPropagation(); if (P.numero && P.numero(n, e)) { buf = ''; return; } clearTimeout(bufT); buf += n; if (buf.length === 1 && n > 0 && D.querySelector('[data-num="' + buf + '1"],[data-num^="' + buf + '"]') && !D.querySelector('[data-num="' + buf + '"]')) { bufT = setTimeout(function () { buf = ''; }, 1600); return; } aprieta(buf); buf = '';
  }, true);
})();
