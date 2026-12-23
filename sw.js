/* ARABLE — service worker: il sito funziona anche senza rete, dopo la prima visita.
   Prima prova la rete (così vedi sempre la versione nuova), se non c'è usa la copia salvata.
   I video della cartella media/ e /api/media non si salvano: sono grandi e solo locali. */
const CACHE = "arable-v2";
const BASE = ["./", "index.html", "style.css", "app.js", "dati.js", "icon.svg", "manifest.webmanifest",
  "icone/icon-192.png", "icone/icon-512.png", "icone/apple-touch-icon.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const r = e.request;
  if (r.method !== "GET" || r.headers.has("range")) return;
  const url = new URL(r.url);
  const locale = url.origin === location.origin;
  if (locale && (url.pathname.includes("/media/") || url.pathname.endsWith("/api/media"))) return;
  const font = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (!locale && !font) return;
  e.respondWith(
    fetch(r).then((res) => {
      if (res.ok || res.type === "opaque") { const copia = res.clone(); caches.open(CACHE).then((c) => c.put(r, copia)); }
      return res;
    }).catch(() => caches.match(r, { ignoreSearch: true }).then((m) => m || (r.mode === "navigate" ? caches.match("index.html") : Response.error())))
  );
});
