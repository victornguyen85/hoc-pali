// Service worker: lưu sẵn app để dùng khi không có mạng. Đổi VERSION mỗi lần cập nhật nội dung.
// Khi đổi VERSION, đổi luôn ?v= trong index.html
const VERSION = 'pali-v29';
const FILES = ['./', 'index.html', 'style.css', 'app.js', 'speech.js', 'voice.js', 'study.js', 'pics.js', 'lecture.js', 'examples.js', 'firebase-config.js', 'account.js', 'data/semesters.json', 'data/hk1.json', 'data/hk2.json', 'data/hk3.json', 'data/pics.json', 'data/guides.json', 'data/examples.json', 'manifest.webmanifest', 'icon.svg', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  // mạng trước, lỗi mạng thì dùng bản đã lưu
  e.respondWith(fetch(e.request, { cache: 'no-cache' }).then(r => { const c = r.clone(); caches.open(VERSION).then(ca => ca.put(e.request, c)); return r; })
    .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
});
