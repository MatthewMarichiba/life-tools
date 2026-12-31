// Offline support. Bump VERSION whenever you change any file so installed copies refresh.
const VERSION = 'v1';
const CACHE = 'utility-stable-' + VERSION;
const CORE = ['./', 'index.html', 'apps.json', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(CORE);
    // Pre-cache every app listed in apps.json so all of them work offline immediately.
    try {
      const apps = await (await fetch('apps.json', { cache: 'no-store' })).json();
      await cache.addAll(apps.flatMap(a => [a.path, a.path + 'index.html']));
      await cache.addAll(apps.flatMap(a => (a.files || []).map(f => a.path + f)));
    } catch (_) {}
    self.skipWaiting();
  })());
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k.startsWith('utility-stable-') && k !== CACHE) await caches.delete(k);
    await self.clients.claim();
  })());
});

// Cache first, fall back to network (and remember what we fetched).
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith((async () => {
    const hit = await caches.match(e.request, { ignoreSearch: true });
    if (hit) return hit;
    try {
      const res = await fetch(e.request);
      if (res.ok && new URL(e.request.url).origin === location.origin) {
        (await caches.open(CACHE)).put(e.request, res.clone());
      }
      return res;
    } catch (_) {
      return (await caches.match('index.html')) || Response.error();
    }
  })());
});
