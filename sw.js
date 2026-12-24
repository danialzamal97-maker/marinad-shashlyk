const V='marinad-3dde9e1f82',F=["./", "manifest.webmanifest", "marinad.jpg", "icon-192.png", "icon-512.png", "rubik-cyrillic-ext-wght-normal.woff2", "rubik-cyrillic-wght-normal.woff2", "rubik-latin-wght-normal.woff2"];
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('marinad-')&&x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
// Бет: алдымен интернеттен (баға жаңа болсын), болмаса сақталғаны. Қалғаны: сақталғаннан.
addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 e.respondWith(r.mode==='navigate'?fetch(r).catch(()=>caches.match('./')):caches.match(r).then(x=>x||fetch(r)))});
