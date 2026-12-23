/* Soarcast service worker: cache the full app shell so the app opens offline,
   and keep the last live responses from the forecast sources as a fallback.
   Saved per-site forecasts themselves are kept by the page in IndexedDB. */
const SHELL_CACHE = 'soarcast-shell-v10';
const DATA_CACHE = 'soarcast-data-v10';
const ICON_VERSION = 'v=8';
const SHELL = [
  './',
  './index.html',
  './manifest.webmanifest',
  './manifest.webmanifest?' + ICON_VERSION,
  './icons/favicon.svg',
  './icons/favicon.svg?' + ICON_VERSION,
  './icons/favicon-16.png',
  './icons/favicon-16.png?' + ICON_VERSION,
  './icons/favicon-32.png',
  './icons/favicon-32.png?' + ICON_VERSION,
  './icons/apple-touch-icon.png',
  './icons/apple-touch-icon.png?' + ICON_VERSION,
  './icons/icon-192.png',
  './icons/icon-192.png?' + ICON_VERSION,
  './icons/icon-512.png',
  './icons/icon-512.png?' + ICON_VERSION,
  './icons/icon-512-maskable.png',
  './icons/icon-512-maskable.png?' + ICON_VERSION
];

const API_HOSTS = [
  'api.open-meteo.com',
  'ensemble-api.open-meteo.com',
  'api.weather.gov',
  'mesonet.agron.iastate.edu',
  'aviationweather.gov'
];

// View counting (GoatCounter) is never cached or intercepted.
const STATS_HOSTS = ['gc.zgo.at', 'soarcast.goatcounter.com'];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(SHELL_CACHE)
      .then(cache => cache.addAll(SHELL.map(u => new Request(u, { cache: 'reload' }))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== SHELL_CACHE && k !== DATA_CACHE).map(k => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

function isApi(url) {
  return API_HOSTS.includes(url.hostname);
}

function fromCacheResponse(cached) {
  const headers = new Headers(cached.headers);
  headers.set('X-Soarcast-From-Cache', '1');
  return new Response(cached.body, {
    status: cached.status,
    statusText: cached.statusText,
    headers
  });
}

async function networkFirst(request, cacheName) {
  const cache = await caches.open(cacheName);
  try {
    const fresh = await fetch(request);
    if (fresh && fresh.ok) cache.put(request, fresh.clone()).catch(() => {});
    return fresh;
  } catch (err) {
    const cached = await cache.match(request);
    if (cached) return fromCacheResponse(cached);
    throw err;
  }
}

async function cacheFirst(request) {
  const cache = await caches.open(SHELL_CACHE);
  // Prefer the exact URL, including cache-busting query strings such as ?v=8,
  // so a new icon version is not served from an older unversioned cache entry.
  const exact = await cache.match(request);
  if (exact) return exact;
  const cached = await cache.match(request, { ignoreSearch: true });
  if (cached) return cached;
  const fresh = await fetch(request);
  if (fresh && fresh.ok) cache.put(request, fresh.clone()).catch(() => {});
  return fresh;
}

async function navigateNetworkFirst(request) {
  const cache = await caches.open(SHELL_CACHE);
  try {
    const fresh = await fetch(request);
    if (fresh && fresh.ok) {
      const copy = fresh.clone();
      cache.put('./index.html', copy).catch(() => {});
    }
    return fresh;
  } catch (err) {
    const cached = (await cache.match('./index.html')) || (await cache.match('./'));
    if (cached) return cached;
    return new Response('<!doctype html><meta name="viewport" content="width=device-width"><title>Soarcast</title><body style="background:#0a111b;color:#fff;font-family:sans-serif;padding:24px"><h1>Soarcast</h1><p>Soarcast is offline and has not been saved on this device yet. Open it once with a connection.</p>', {
      status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' }
    });
  }
}

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (STATS_HOSTS.includes(url.hostname)) return;

  if (request.mode === 'navigate') {
    event.respondWith(navigateNetworkFirst(request));
    return;
  }

  if (isApi(url)) {
    event.respondWith(networkFirst(request, DATA_CACHE));
    return;
  }

  if (url.origin === self.location.origin) {
    if (url.pathname.endsWith('sw.js')) {
      event.respondWith(networkFirst(request, SHELL_CACHE));
      return;
    }
    event.respondWith(cacheFirst(request));
  }
});
