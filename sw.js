// 앱 설치용 최소 서비스 워커: 항상 네트워크에서 최신 파일을 가져옵니다(저장/캐시 없음).
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', function (e) { e.respondWith(fetch(e.request)); });
