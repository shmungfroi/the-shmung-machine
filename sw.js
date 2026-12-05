// Shmung Machine service worker: EXP 0.3.34 Corrections (B10, "newest when online").
// Online: always fetch the newest version from the network first, and keep a copy.
// Offline: fall back to the last good copy, so the app still opens.
// This app's caches from other versions are cleared when this version takes over.
const CACHE = "shmung-EXP-0.3.34-Corrections";
const CORE = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "icon-192.png",
  "icon-512.png",
  "icon-maskable-512.png",
  "apple-touch-icon.png",
  "fonts/Outfit-Regular.ttf",
  "fonts/Outfit-Bold.ttf",
  "fonts/PoiretOne-Regular.ttf"
];

// a stored copy must not remember that it came through a redirect, or a page could not be opened from it
const clean = res => res && res.redirected ? res.blob().then(b => new Response(b, { status: res.status, statusText: res.statusText, headers: res.headers })) : Promise.resolve(res);

self.addEventListener("install", e => {
  self.skipWaiting();
  // Best effort: a missing file must never stop the new version installing.
  e.waitUntil(caches.open(CACHE).then(cache => Promise.all(CORE.map(url =>
    fetch(url, { cache: "no-cache" }).then(res => { if (res.ok) return clean(res).then(c => cache.put(url, c)); }).catch(() => {})
  ))));
});

self.addEventListener("activate", e => e.waitUntil(
  caches.keys()
    // only this app's own old caches: other apps on the same web address keep theirs
    .then(keys => Promise.all(keys.filter(k => k.startsWith("shmung-") && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim())
));

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  // Only this app's own files (the preview/ copy has its own service worker).
  const scope = new URL(self.registration.scope);
  if (!url.pathname.startsWith(scope.pathname) || url.pathname.startsWith(scope.pathname + "preview/")) return;
  // a navigation request cannot be re-made with options, so it is rebuilt from its address
  const fresh = req.mode === "navigate" ? new Request(req.url, { cache: "no-cache", credentials: "same-origin" }) : new Request(req, { cache: "no-cache" });
  e.respondWith(
    fetch(fresh)
      .then(res => {
        // a host that redirects (for example /index.html to /): a navigation may not be answered with a redirected
        // response, so send the browser to the final address instead (that address is then fetched and kept as usual)
        if (req.mode === "navigate" && res.redirected) return Response.redirect(res.url, 302);
        if (res.ok && res.type === "basic") {
          const copy = res.clone();
          caches.open(CACHE).then(cache => cache.put(req, copy)).catch(() => {});
        }
        return res;
      })
      .catch(() => caches.open(CACHE).then(cache =>
        cache.match(req, { ignoreSearch: true }).then(hit => hit ||
          (req.mode === "navigate" ? cache.match("index.html").then(i => i || cache.match("./")) : undefined)
        ).then(hit => hit ? clean(hit) : Response.error())
      ))
  );
});
