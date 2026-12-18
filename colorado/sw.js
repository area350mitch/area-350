/* Keeps the game and the map pieces you already visited on this phone, so they open with no signal. */
const APP = 'app-14', MAP = 'map-1', LIMIT = 3500;
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(APP).then(c => c.addAll(['./', 'index.html', 'engine.js', 'world.js', 'game.js', 'life.js', 'more.js', 'places.json', 'room.js', 'sky.js', 'suit.js', 'suit.bin', 'suit.jpg', 'feel.js', 'maps.js', 'truck.js', 'truck2.bin', 'decals.jpg', 'wheel1.png', 'wheel8.png', 'story.js', 'towns.js', 'realms.js', 'truck.bin', 'inside.bin']))); });
self.addEventListener('activate', e => e.waitUntil(Promise.all([self.clients.claim(), caches.keys().then(l => Promise.all(l.filter(k => k !== APP && k !== MAP).map(k => caches.delete(k))))])));
const LIVE = /open-meteo|osrm|photon|nominatim/; let n = 0;
async function trim() { const c = await caches.open(MAP), k = await c.keys(); for (const q of k.slice(0, Math.max(0, k.length-LIMIT))) await c.delete(q); }
self.addEventListener('fetch', e => { const u = new URL(e.request.url); if (e.request.method !== 'GET' || LIVE.test(u.hostname)) return;
  if (u.origin === location.origin) return e.respondWith(fetch(e.request).then(r => { if (r.ok) { const q = r.clone(); e.waitUntil(caches.open(APP).then(c => c.put(e.request, q))); } return r; }).catch(() => caches.match(e.request, { ignoreSearch: true }))); // newest first, saved copy when offline
  if (!/\/\d+\/\d+\/\d+|exportImage|bbox/i.test(u.href)) return e.respondWith(fetch(e.request).then(r => { if (r.ok) { const q = r.clone(); e.waitUntil(caches.open(MAP).then(c => c.put(e.request, q))); } return r; }).catch(() => caches.match(e.request)));
  e.respondWith(caches.open(MAP).then(async c => { const hit = await c.match(e.request); if (hit) return hit; const r = await fetch(e.request); if (r.ok && r.type !== 'opaque') { e.waitUntil(c.put(e.request, r.clone()).then(() => { if (++n%200 === 0) return trim(); }).catch(() => {})); } return r; })); });
