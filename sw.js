// Работа без интернет. Само файловете на играта, нищо друго не се тегли и нищо не се изпраща.
const C='bit-planeti',BASE=['./','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/apple-touch-icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(BASE.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const voice=u=>/\/voice-[a-z]+-\d+\.js$/.test(u.pathname);
// Гласът: адресът съдържа отпечатък (?h=…), затова веднъж изтеглен файл не остарява.
const vGet=async r=>{const c=await caches.open(C),m=await c.match(r);if(m)return m;const n=await fetch(r);if(n.ok)try{await c.put(r,n.clone())}catch(_){}return n}; // при пълна памет файлът пак се ползва, само не се запазва
// Страницата: първо от мрежата, за да идват новите игри; ако до 4 секунди няма отговор – запазената.
const page=async(r,key)=>{const c=await caches.open(C),net=fetch(r).then(async n=>{if(n.ok)try{await c.put(key,n.clone())}catch(_){}return n}),old=await c.match(key);if(!old)return net;const slow=new Promise(ok=>setTimeout(ok,4000,old));return Promise.race([net.then(n=>n.ok?n:old,()=>old),slow])};
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!='GET'||u.origin!=location.origin||!u.href.startsWith(registration.scope))return;
 if(voice(u))return e.respondWith(vGet(r));
 const p=u.href.slice(registration.scope.length).split(/[?#]/)[0];if(r.mode=='navigate'){if(p==''||p=='index.html')e.respondWith(page(r,'./'))}else if(BASE.includes(p))e.respondWith(page(r,p))});
// {all:[…адреси на гласа в тази версия], want:[…тези за избрания език]}: маха старите, тегли липсващите и съобщава колко са готови.
let run=0;self.addEventListener('message',e=>{const{all,want}=e.data||{};if(!all)return;const me=++run,tell=(n,t,bad)=>e.source&&e.source.postMessage({n,t,bad});
 e.waitUntil((async()=>{const c=await caches.open(C),A=new Set(all.map(f=>new URL(f,registration.scope).href));for(const k of await c.keys())if(voice(new URL(k.url))&&!A.has(k.url))await c.delete(k);
  let n=0;for(const f of want){if(me!=run)return;try{const q=new Request(new URL(f,registration.scope));await vGet(q);if(!await c.match(q))throw 0;tell(++n,want.length)}catch(_){return tell(n,want.length,1)}}})())});
