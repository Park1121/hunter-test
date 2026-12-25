/* Step Up: SOLO: Offline-Start. Immer zuerst das Netz, damit Updates sofort ankommen. */
const CACHE='huntertest-v141a';
self.addEventListener('install',e=>{
  self.skipWaiting();
  /* Kern sofort sichern, damit die App auch direkt nach einem Update offline startet */
  e.waitUntil(caches.open(CACHE).then(c=>Promise.all(['./','index.html','lang-en.js','lang-ko.js'].map(f=>fetch(f,{cache:'no-cache'}).then(r=>r.ok?c.put(f,r):0).catch(()=>{})))));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&/^huntertest-/.test(k)).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch',e=>{
  const r=e.request;
  if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.origin!==location.origin)return;
  /* Programmdateien immer beim Server nachfragen, sonst liefert der Browser bis zu 10 Minuten die alte Version */
  const code=r.mode==='navigate'||/\.(html|js|webmanifest)$/.test(u.pathname);
  e.respondWith(
    (code?fetch(r.url,{cache:'no-cache'}):fetch(r)).then(res=>{
      if(res&&res.status===200){const c=res.clone();caches.open(CACHE).then(ch=>ch.put(r,c)).catch(()=>{})}
      return res;
    }).catch(()=>caches.match(r).then(m=>m||(r.mode==='navigate'?caches.match('index.html'):undefined)))
  );
});
