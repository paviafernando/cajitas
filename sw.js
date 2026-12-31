// Cajitas sin internet: guarda todo el juego la primera vez. (Generado: V cambia sola cuando cambia algo de piel/)
const V = 'adcd7aaedf', C = 'cajitas-' + V;
const BASE = ["/", "/pf-lang.js", "/pf-lang-dict.js", "/manifest.webmanifest", "/icon-192.png", "/icon-512.png"];
const PIEL = ["amb/fogata.mp3", "amb/grillos.mp3", "amb/lluvia.mp3", "amb/mar.mp3", "amb/pajaros.mp3", "arte.js", "emoji.ttf", "fonts/LICENSE-fredoka.txt", "fonts/LICENSE-luckiest-guy.txt", "fonts/fredoka-500.woff2", "fonts/fredoka-600.woff2", "fonts/fredoka-700.woff2", "fonts/luckiest-guy.woff2", "img/b_caja.webp", "img/b_caja_ok.webp", "img/b_reg1.webp", "img/b_reg2.webp", "img/b_reg3.webp", "img/b_reg_ok.webp", "img/caj_en.webp", "img/caj_es.webp", "img/f_bosque0.webp", "img/f_bosque1.webp", "img/f_castillo0.webp", "img/f_castillo1.webp", "img/f_deposito0.webp", "img/f_deposito1.webp", "img/f_granja0.webp", "img/f_granja1.webp", "img/f_nieve0.webp", "img/f_nieve1.webp", "img/f_princesa0.webp", "img/f_princesa1.webp", "img/g_normal.webp", "img/g_princesa.webp", "img/huesito.webp", "img/menu_caja_l.webp", "img/menu_caja_p.webp", "img/menu_princesa_l.webp", "img/menu_princesa_p.webp", "img/obrero.webp", "img/oveja.webp", "img/princesa.webp", "img/reg_en.webp", "img/reg_es.webp", "img/t_bosque_l.webp", "img/t_bosque_p.webp", "img/t_castillo_l.webp", "img/t_castillo_p.webp", "img/t_deposito_l.webp", "img/t_deposito_p.webp", "img/t_granja_l.webp", "img/t_granja_p.webp", "img/t_nieve_l.webp", "img/t_nieve_p.webp", "img/t_princesa_l.webp", "img/t_princesa_p.webp", "img/w_bosque0.webp", "img/w_bosque1.webp", "img/w_castillo0.webp", "img/w_castillo1.webp", "img/w_deposito0.webp", "img/w_deposito1.webp", "img/w_granja0.webp", "img/w_granja1.webp", "img/w_nieve0.webp", "img/w_nieve1.webp", "img/w_princesa0.webp", "img/w_princesa1.webp", "music/aventura.mp3", "music/cajita.mp3", "music/calma.mp3", "music/vals.mp3", "piel.css", "piel.js", "sfx/aplauso.mp3", "sfx/brillo.mp3", "sfx/choque.mp3", "sfx/confeti.mp3", "sfx/deshacer.mp3", "sfx/empuja.mp3", "sfx/gana.mp3", "sfx/llega.mp3", "sfx/paso1.mp3", "sfx/paso2.mp3", "sfx/pista.mp3", "sfx/toque.mp3", "sfx/uy.mp3"];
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
    if (!/cdn\.jsdelivr\.net/.test(u.host)) return;
    e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((r) => save(req, r)))); return;
  }
  // dibujos, voces y música: primero lo guardado (no cambian dentro de una versión)
  if (/^\/piel\/.*\.(webp|png|mp3|ttf|woff2)$/.test(u.pathname)) { e.respondWith(caches.open(C).then((c) => c.match(u.pathname)).then((hit) => hit || fetch(req).then((r) => save(u.pathname, r)))); return; }
  const key = req.mode === 'navigate' ? '/' : req;
  e.respondWith(fetch(req).then((r) => save(key, r)).catch(async () => (await caches.match(key, { ignoreSearch: true })) || Response.error()));
});
