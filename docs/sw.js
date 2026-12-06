const CACHE_NAME = "akvp-calendar-v1";
const PRECACHE_URLS = [
  "./",
  "./index.html",
  "./studio.css",
  "./manifest.json",
  "./vendor/astronomy.browser.min.js",
  "./data/panchangam_2027.js",
  "./js/panchangam.js",
  "./js/icons.js",
  "./js/effects.js",
  "./js/storage.js",
  "./js/renderer.js",
  "./js/app.js",
  "./assets/ganesha.png",
  "./assets/krishna.png",
  "./assets/lakshmi.png",
  "./assets/lamp.png",
  "./assets/murugan.png",
  "./assets/nandi.png",
  "./assets/perumal.png",
  "./assets/pongal.png",
  "./assets/shiva.png",
  "./assets/banner_framed/banner_framed_1.png",
  "./assets/banner_framed/banner_framed_2.png",
  "./assets/banner_framed/banner_framed_3.png",
  "./assets/banner_framed/banner_framed_4.png",
  "./assets/banner_framed/banner_framed_5.png",
  "./assets/banner_framed/banner_framed_6.png",
  "./assets/banner_framed/banner_framed_7.png"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(PRECACHE_URLS)).catch(() => {})
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) return cached;
      return fetch(event.request).then((resp) => {
        if (resp && resp.status === 200) {
          const copy = resp.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
        }
        return resp;
      }).catch(() => cached);
    })
  );
});
