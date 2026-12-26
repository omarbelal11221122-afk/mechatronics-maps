// keeps the site on the device: pages open from the saved copy, and a newer copy is fetched when there is internet
const C='maps-1',CORE=['./','index.html','app.css','app.js','config.js','data/index.json','f/plex-400-1.woff2','f/plex-400-2.woff2','f/plex-500-1.woff2','f/plex-500-2.woff2','f/plex-700-1.woff2','f/plex-700-2.woff2'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET'||u.origin!==location.origin)return;
 const save=r=>{if(r.ok){const x=r.clone();caches.open(C).then(c=>c.put(q,x))}return r},old=()=>caches.match(q,{ignoreSearch:true});
 // fonts, equations and pictures never change under the same name; everything else asks the site first, with the saved copy behind it
 if(/\/(f|k|data\/img)\//.test(u.pathname)){e.respondWith(old().then(r=>r||fetch(q).then(save)));return}
 const f=fetch(q).then(save);e.respondWith(Promise.race([f,new Promise((_,n)=>setTimeout(n,4000))]).catch(()=>old().then(r=>r||f).catch(()=>q.mode==='navigate'?caches.match('index.html'):Response.error())));
});
