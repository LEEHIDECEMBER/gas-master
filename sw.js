// 오프라인 실행용 서비스 워커. 앱을 고쳐 올릴 때마다 CACHE 숫자를 올리기
const CACHE='gas-master-v1';
const CORE=['./','index.html','data.json','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
 const r=e.request;if(r.method!=='GET')return;
 const u=new URL(r.url);
 // 앱 화면·문제 파일: 새 버전 먼저(네트워크 우선), 안 되면 저장해 둔 것
 if(u.origin===location.origin&&(r.mode==='navigate'||/\/(index\.html|data\.json)?$/.test(u.pathname)||u.pathname.endsWith('data.json'))){
  e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(CACHE).then(ca=>ca.put(r,c));return res}).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return}
 // 그 밖(아이콘, 글꼴): 저장해 둔 것 먼저
 if(u.origin===location.origin||/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const c=res.clone();caches.open(CACHE).then(ca=>ca.put(r,c))}return res})))}
});
