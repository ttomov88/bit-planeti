// ---------- помощни ----------
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rnd=n=>Math.floor(Math.random()*n),shuf=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a},pick=a=>a[rnd(a.length)];
const others=(a,x,n)=>shuf(a.filter(y=>y!==x)).slice(0,n);
const pad=n=>String(n).padStart(2,'0');
// ---------- запазване (тук после влиза Supabase) ----------
const KEY='bit-planeti-v1',st={stars:0,g:{},pics:[],eye:{min:30,size:2,run:null},snd:true,rate:.85,look:{c:0,h:0},mo:'auto'};
const load=()=>{try{const s=JSON.parse(localStorage.getItem(KEY));if(s)Object.assign(st,s)}catch(e){}};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
load();
if('days' in st){delete st.days;save()}// старият дневник с превръзката вече не се пази
const gs=id=>st.g[id]||(st.g[id]={lv:1,best:0,n:0,err:0});
// ---------- глас и звук ----------
let voices=[];const synth=window.speechSynthesis;
const getV=()=>{try{voices=synth?synth.getVoices():[]}catch(e){}};getV();if(synth&&synth.addEventListener)synth.addEventListener('voiceschanged',getV);
const voice=l=>voices.find(v=>v.lang.replace('_','-').toLowerCase().startsWith(l));
const LC={bg:'bg-BG',de:'de-DE',en:'en-GB'},EN=new Set(['Hello']);
// Репликата се дели на изречения; думите на латиница се казват с немския или английския глас.
const segs=(t,l='bg')=>{t=String(t).replace(/\s+/g,' ').trim();if(!t)return[];if(l!='bg')return[[l,t]];
 return t.split(/(?<=[.!?…])\s+|(?=\s(?:плюс|минус)\s\d+\?)|,\s(?=а после)/).flatMap(p=>p.split(/([A-Za-zÄÖÜäöüß]+(?: [A-Za-zÄÖÜäöüß]+)*)/)).map(p=>p.trim()).filter(p=>/[\p{L}\d]/u.test(p)).map(p=>/^[A-Za-zÄÖÜäöüß]/.test(p)?[EN.has(p)?'en':'de',p]:['bg',p.replace(/^[,:;!. ]+/,'')])};
// Вграденият глас: voice.json казва къде е всяка реплика в пакетите voice-N.mp3
let ac;const actx=()=>{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state=='suspended')ac.resume();return ac};
// Гласът е вътре в самата страница (най-отдолу, в <script type="text/plain">), затова нищо не се тегли отделно.
let VI=null,vErr='';const packs={},clips=new Map();
const grab=id=>new Promise((ok,no)=>{const t0=Date.now(),f=()=>{const e=document.getElementById(id);if(e&&(e.nextElementSibling||document.readyState!='loading')){const t=e.textContent;e.textContent='';ok(t)}else if(document.readyState!='loading'&&Date.now()-t0>2000)no(new Error(id));else setTimeout(f,60)};f()});
const pack=i=>packs[i]=packs[i]||grab('voice-'+i).then(s=>{const t=atob(s.trim()),u=new Uint8Array(t.length);for(let j=0;j<t.length;j++)u[j]=t.charCodeAt(j);return u.buffer}).catch(e=>{vErr='не се зареди ('+e.message+')';throw e});
const vReady=grab('voice-index').then(s=>{VI=JSON.parse(s)}).catch(e=>{vErr='не се зареди ('+e.message+')';VI={n:0,k:{}}});
const vState=()=>!st.snd?'Звукът е изключен.':vErr?'Гласът '+vErr+'.':!VI||!document.getElementById('voice-'+(VI.n-1))?'Гласът се зарежда…':ac&&ac.state!='running'?'Гласът е зареден, но браузърът спира звука. Докосни екрана.':'Гласът е зареден.';
const clip=async k=>{if(clips.has(k))return clips.get(k);const p=VI.k[k];if(!p)return null;try{const b=await pack(p[0]),a=await actx().decodeAudioData(b.slice(p[1],p[1]+p[2]));clips.set(k,a);if(clips.size>150)clips.delete(clips.keys().next().value);return a}catch(e){vErr=vErr||'не може да се пусне: '+e.message;return null}};
let vTok=0,vSrc=null,vTail=Promise.resolve();const hush=()=>{vTok++;if(vSrc)try{vSrc.stop()}catch(e){}vSrc=null;vTail=Promise.resolve();if(synth)try{synth.cancel()}catch(e){}};
const viaSynth=(t,l)=>new Promise(r=>{const v=voice(l);if(!v)return r();try{const u=new SpeechSynthesisUtterance(t);u.voice=v;u.lang=LC[l];u.rate=st.rate;u.onend=u.onerror=r;synth.speak(u)}catch(e){r()}});
const RATE={'0.7':.88,'0.85':1,'1':1.1};
const say=(t,l='bg',add)=>{if(!st.snd)return;if(!add)hush();const tok=vTok,q=segs(t,l);vTail=vTail.then(async()=>{await vReady;for(const[sl,p]of q){if(tok!=vTok)return;const a=await clip(sl+'|'+p);if(tok!=vTok)return;mouth(1);if(a)await new Promise(r=>{const s=vSrc=actx().createBufferSource();s.buffer=a;s.playbackRate.value=RATE[st.rate]||1;s.connect(ac.destination);s.onended=r;s.start()});else await viaSynth(p,sl)}if(tok==vTok)mouth(0)}).catch(()=>mouth(0))};
const mouth=on=>document.querySelectorAll('.gbar .bit,.host .bit').forEach(b=>b.classList.toggle('tk',!!on));
document.addEventListener('pointerdown',()=>{try{actx()}catch(e){}},{capture:true});
const tone=(f,t=0,d=.15,ty='triangle')=>{if(!st.snd)return;try{actx();const o=ac.createOscillator(),g=ac.createGain();o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(.14,ac.currentTime+t);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t+d);o.connect(g).connect(ac.destination);o.start(ac.currentTime+t);o.stop(ac.currentTime+t+d)}catch(e){}};
const sOk=()=>[523,659,784].forEach((f,i)=>tone(f,i*.09)),sNo=()=>tone(200,0,.2,'sine'),sPop=()=>tone(700+rnd(300),0,.08),sWin=()=>[523,659,784,1047,784,1047].forEach((f,i)=>tone(f,i*.12,.2));
const confetti=n=>{for(let i=0;i<n;i++){const c=document.createElement('i');c.className='conf';c.style.cssText=`left:${rnd(100)}%;background:${pick(['#e8452f','#ffc928','#2f9e55','#1f6fd1','#fff'])};animation-delay:${Math.random()*.5}s`;document.body.append(c);setTimeout(()=>c.remove(),2600)}};
// ---------- анимации ----------
const mot=()=>{const r=document.documentElement.classList;r.toggle('mo',st.mo=='on');r.toggle('nomo',st.mo=='off')};mot();
const still=()=>st.mo=='off'||(st.mo!='on'&&matchMedia('(prefers-reduced-motion:reduce)').matches);
const sprite=(h,x,y,s,kf,o)=>{if(still())return;const e=document.createElement('span');e.className='fx sp';e.innerHTML=h;e.style.cssText=`left:${x}px;top:${y}px;font-size:${s}px`;document.body.append(e);const a=e.animate(kf,{fill:'both',...o});a.onfinish=()=>e.remove();setTimeout(()=>e.remove(),(o.duration||0)+(o.delay||0)+500);return a};
const burst=(x,y,set,n=9,s=26)=>{for(let i=0;i<n;i++){const a=i/n*6.28+Math.random()*.5,d=50+rnd(70);sprite(pick(set),x-s/2,y-s/2,s,[{transform:'translate(0,0) scale(.2)',opacity:1},{transform:`translate(${Math.cos(a)*d}px,${Math.sin(a)*d-20}px) scale(1.1) rotate(${rnd(200)-100}deg)`,opacity:1,offset:.6},{transform:`translate(${Math.cos(a)*d*1.2}px,${Math.sin(a)*d+50}px) scale(.3)`,opacity:0}],{duration:850,easing:'ease-out'})}};
const mid=e=>{const r=e.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]};
const rain=(set,n=26)=>{for(let i=0;i<n;i++){const x=rnd(innerWidth),w=rnd(120)-60;sprite(pick(set),x,-50,24+rnd(26),[{transform:'translate(0,0) rotate(0)'},{transform:`translate(${w}px,${innerHeight*.55}px) rotate(${rnd(180)}deg)`},{transform:`translate(${-w/2}px,${innerHeight+90}px) rotate(${rnd(360)}deg)`}],{duration:1700+rnd(900),delay:rnd(700)})}};
const lift=(h,s=110)=>{const x=innerWidth/2-s/2;sprite(`<span style="display:inline-block;transform:rotate(-45deg)">${h}</span>`,x,innerHeight,s,[{transform:'translateY(0)'},{transform:'translateY(-30vh)',offset:.25},{transform:'translateY(-150vh)'}],{duration:1500,easing:'ease-in'});for(let i=0;i<16;i++)sprite(pick(['🔥','💨','✨']),x+s/2-14+rnd(30)-15,innerHeight*(.95-i*.055),28,[{transform:'scale(0)',opacity:0},{transform:'scale(1.2)',opacity:1,offset:.3},{transform:`translate(${rnd(80)-40}px,60px) scale(.2)`,opacity:0}],{duration:800,delay:250+i*60})};
const balloons=()=>{for(let i=0;i<10;i++)sprite('🎈',rnd(innerWidth-50),innerHeight+10,44+rnd(30),[{transform:'translate(0,0)'},{transform:`translate(${rnd(80)-40}px,-60vh) rotate(${rnd(24)-12}deg)`},{transform:`translate(${rnd(80)-40}px,-125vh)`}],{duration:2000+rnd(900),delay:rnd(500)})};
const party=()=>pick([()=>confetti(18),()=>burst(innerWidth/2,innerHeight*.55,['⭐','🌟','✨'],16,40),balloons,()=>rain(['⭐','✨','💫'],18)])();
const mood=k=>{const b=$('.gbar .bit')||$('.host .bit');if(!b)return;b.classList.remove('hap','sad');void b.getBoundingClientRect();b.classList.add(k);setTimeout(()=>b.classList.remove(k),1500)};
document.addEventListener('pointerdown',e=>{if(e.target.closest('canvas,#mz,select,input'))return;for(let i=0;i<7;i++){const a=i/7*6.28;sprite(`<i style="display:block;width:9px;height:9px;border-radius:50%;background:${pick(['#ffc928','#ff7a3d','#7df0e0','#e84a86'])}"></i>`,e.clientX-4,e.clientY-4,9,[{transform:'scale(1)',opacity:1},{transform:`translate(${Math.cos(a)*38}px,${Math.sin(a)*38}px) scale(.2)`,opacity:0}],{duration:420,easing:'ease-out'})}});
let zooming=0;const zoomTo=(b,k)=>{if(zooming)return;if(still())return go(k);zooming=1;const[x,y]=mid($('svg',b)),R=Math.hypot(innerWidth,innerHeight)/40,d=document.createElement('i');d.className='fx';d.style.cssText=`left:${x-40}px;top:${y-40}px;width:80px;height:80px;border-radius:50%;background:${PD[k][0]}`;document.body.append(d);sprite('🚀',innerWidth*.12,innerHeight*.86,60,[{transform:'translate(0,0) scale(1)'},{transform:`translate(${x-innerWidth*.12-30}px,${y-innerHeight*.86-30}px) scale(.3)`}],{duration:520,easing:'ease-in'});d.animate([{transform:'scale(0)'},{transform:`scale(${R*1.05})`}],{duration:430,delay:430,easing:'ease-in',fill:'both'}).onfinish=()=>{zooming=0;go(k);d.animate([{opacity:1},{opacity:0}],{duration:380,fill:'forwards'}).onfinish=()=>d.remove()}};
// ---------- рисунки ----------
const STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#f2a900" d="M12 1l3.3 7 7.7 1-5.700 5.300L18.800 22 12 18.200 5.200 22l1.500-7.700L1 9l7.700-1z"/></svg>';
const I={home:'<path d="M3 11l9-8 9 8v10h-6v-6H9v6H3z"/>',back:'<path d="M15 3L5 12l10 9 2.500-2.500L10.500 12 17.500 5.500z"/>',spk:'<path d="M3 9v6h4l6 5V4L7 9zM15.500 8a5 5 0 010 8M18 5a9 9 0 010 14" stroke="#12313f" stroke-width="2" fill-rule="evenodd"/>',par:'<path d="M12 2a5 5 0 110 10 5 5 0 010-10zM3 22c0-6 4-9 9-9s9 3 9 9z"/>'};
const ic=(n,l,id)=>`<button class="ic" id="${id}" aria-label="${l}"><svg viewBox="0 0 24 24" fill="#12313f">${I[n]}</svg></button>`;
const COL=['#ff7a3d','#2f9e55','#1f6fd1','#e84a86','#ffc928'],HATS=['','<path d="M62 30l38-34 38 34z" fill="#e8452f"/><circle cx="100" cy="-4" r="8" fill="#ffc928"/>','<path d="M50 30Q100-22 150 30z" fill="#222"/><path d="M40 28h120v8H40z" fill="#222"/><path d="M92 8h16M100 2v14" stroke="#fff" stroke-width="5"/>','<path d="M60 32V2l20 16L100-6l20 24 20-16v30z" fill="#ffc928"/>'];
const COLN=[0,8,16,30,45],HATN=[0,10,25,40];
const bit=(o={})=>{const c=COL[st.look.c];return`<svg class="bit" viewBox="0 -22 200 262" aria-hidden="true"><g class="bd">${st.look.h?'':`<path d="M100 32V10" stroke="#566" stroke-width="6"/><circle class="an" cx="100" cy="6" r="9" fill="#ffc928"/>`}
<path d="M42 150q-26 12-24 44" stroke="${c}" stroke-width="16" fill="none" stroke-linecap="round"/><path class="ar" d="M158 150q26 12 24 44" stroke="${c}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M78 196v30M122 196v30" stroke="#566" stroke-width="16"/><path d="M58 236q0-16 20-16h12v16zM142 236q0-16-20-16h-12v16z" fill="#12313f"/>
<rect x="50" y="128" width="100" height="74" rx="22" fill="${c}"/><path d="M128 128h0q22 0 22 22v30q0 22-22 22 12-36 0-74z" fill="#0002"/><rect x="72" y="146" width="56" height="36" rx="8" fill="#fffdf6"/>${o.chest?`<text x="100" y="174" font-size="26" text-anchor="middle">${o.chest}</text>`:'<path d="M80 164h9l6-10 9 20 6-10h10" stroke="#e8452f" stroke-width="4" fill="none"/>'}
<rect x="32" y="30" width="136" height="100" rx="34" fill="#f1f6f7"/><path d="M140 30q28 4 28 34v32q0 30-28 34 14-50 0-100z" fill="#c9d9dd"/><rect x="46" y="46" width="108" height="66" rx="22" fill="#12313f"/>
<g class="ey">${o.patch?'<circle cx="78" cy="76" r="15" fill="#e8452f"/><path d="M46 62l108 24" stroke="#e8452f" stroke-width="5"/>':'<circle cx="78" cy="76" r="11" fill="#7df0e0"/><circle cx="82" cy="72" r="4" fill="#fff"/>'}<circle cx="122" cy="76" r="11" fill="#7df0e0"/><circle cx="126" cy="72" r="4" fill="#fff"/></g><path class="mo" d="M84 96q16 11 32 0" stroke="#7df0e0" stroke-width="5" fill="none" stroke-linecap="round"/>${HATS[st.look.h]}</g></svg>`};
const PD={
comp:['#ff7a3d','<rect x="52" y="58" width="96" height="64" rx="8" fill="#12313f"/><rect x="60" y="66" width="80" height="48" fill="#8ef0e2"/><path d="M90 122h20v14h16v8H74v-8h16z" fill="#12313f"/><path d="M92 76l24 22-11 1 5 10-6 3-5-11-7 7z" fill="#fff" stroke="#12313f" stroke-width="3"/>'],
lang:['#e84a86','<path d="M42 62h70v44H76l-16 16v-16H42z" fill="#fff"/><path d="M92 100h66v42h-14v15l-15-15H92z" fill="#ffc928"/><text x="77" y="96" font-size="34" font-weight="900" text-anchor="middle" fill="#12313f">Я</text><text x="125" y="133" font-size="32" font-weight="900" text-anchor="middle" fill="#12313f">ä B</text>'],
math:['#ffc928','<text x="100" y="124" font-size="70" font-weight="900" text-anchor="middle" fill="#12313f">1+2</text>'],
geo:['#2f8fe0','<path d="M50 60q30-22 56-8 6 20-18 28-6 24-26 14-20-14-12-34zM112 88q30-14 44 4 2 34-24 48-18-6-14-26-14-14-6-26zM64 126q18-8 28 6-2 20-16 18-14-8-12-24z" fill="#4fc46f"/>'],
logic:['#2f9e55','<path d="M60 66h30q-6-18 10-18t10 18h30v30q18-6 18 10t-18 10v30H60z" fill="#ffc928"/><path d="M78 88h30l-10-10M112 118H82l10 10" stroke="#12313f" stroke-width="7" fill="none"/>'],
sci:['#e8452f','<path d="M88 52h24v34l30 50q4 14-10 14H68q-14 0-10-14l30-50z" fill="#fff"/><path d="M74 112h52l14 24q3 10-6 10H66q-9 0-6-10z" fill="#38c6b4"/><circle cx="92" cy="128" r="6" fill="#fff"/><circle cx="112" cy="120" r="4" fill="#fff"/>'],
eye:['#26343b','<path d="M30 74L170 66" stroke="#fff" stroke-width="7"/><path d="M50 74h46q4 38-22 38T50 74z" fill="#fff"/><circle cx="130" cy="92" r="17" fill="#fff"/><circle cx="133" cy="92" r="8" fill="#12313f"/><path d="M76 130q26 20 52-4" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'],
bit:['#8fb4bb','<path d="M60 74l24-16q16 14 32 0l24 16-14 24-10-6v52H84V92l-10 6z" fill="#fff"/><path d="M100 84l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z" fill="#e8452f"/>']};
const planet=k=>{const[c,d]=PD[k];return`<svg viewBox="0 0 200 200" aria-hidden="true"><defs><clipPath id="c${k}"><circle cx="100" cy="100" r="86"/></clipPath></defs>${k=='sci'||k=='math'?'<ellipse cx="100" cy="104" rx="99" ry="24" fill="none" stroke="#fff" stroke-width="9" transform="rotate(-14 100 104)"/>':''}<circle cx="100" cy="100" r="86" fill="${c}"/><g clip-path="url(#c${k})"><path d="M10 40q80-46 150-8" stroke="#fff5" stroke-width="16" fill="none"/><path d="M186 40a86 86 0 01-140 134q104 10 140-134z" fill="#0003"/></g><g class="pd">${d}</g>${{comp:1,geo:1,logic:1,lang:1}[k]?`<g class="orb" style="animation-duration:${7+k.length}s"><circle cx="100" cy="-4" r="${k=='geo'?13:9}" fill="${k=='geo'?'#e8edf0':'#fff3c9'}"/></g>`:''}</svg>`};
const BG=(()=>{let s='';for(let i=0;i<46;i++)s+=`<circle cx="${(i*197)%1200}" cy="${(i*83)%470}" r="${1+i%3}" fill="#fff" opacity="${.35+(i%4)*.15}"/>`;return`<svg class="bg" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g class="tw">${s}</g><path d="M0 560Q260 470 560 550T1200 520V700H0z" fill="#f08a4b"/><path d="M0 620Q340 540 700 610T1200 590V700H0z" fill="#d9632d"/><ellipse cx="930" cy="640" rx="80" ry="16" fill="#b84c1d"/><ellipse cx="620" cy="668" rx="50" ry="10" fill="#b84c1d"/></svg>`})();
// ---------- игри: общ двигател ----------
const PL=[['comp','Компютър'],['lang','Езици'],['math','Числа'],['geo','Земята'],['logic','Логика'],['sci','Наука'],['eye','Пиратско око'],['bit','Моят Бит']];
const G={};// id:{p,em,name,n,intro,play(ctx)}
let ctx=null,view='map';
const setBub=(t,l='bg',speak=true)=>{const b=$('#bubT');if(b)b.textContent=t;setBub.t=[t,l];if(speak)say(t,l)};
const top=(title,back)=>{$('#top').innerHTML=(back?ic('back','Назад','bBack'):'')+(back&&back!='map'?ic('home','Карта','bHome'):'')+`<h1>${title}</h1><div id="stars">${STAR} ${st.stars}</div>`+(back?'':ic('par','За родители','bPar'));
 if($('#bBack'))$('#bBack').onclick=()=>go(back);if($('#bHome'))$('#bHome').onclick=()=>go('map');if($('#bPar'))$('#bPar').onclick=gate};
const bubble=t=>`<div class="bub"><span id="bubT" aria-live="polite">${t}</span>${ic('spk','Чуй пак','bSpk')}</div>`;
const bindSpk=()=>{const b=$('#bSpk');if(b)b.onclick=()=>{const r=ctx&&ctx.rep;r?r():say(...(setBub.t||['']));setTimeout(()=>{const v=vState(),q=$('#bubT');if(q&&v!='Гласът е зареден.')q.textContent=v},900)}};
const leave=()=>{if(ctx){ctx.off.forEach(f=>f());ctx=null}hush();$$('.over,.sp,.conf').forEach(o=>o.remove())};
function go(v){leave();view=v;window.scrollTo(0,0);
 if(v=='map')map();else if(v=='par')parent();else if(v=='bit')wardrobe();else if(G[v])start(v);else if(PD[v])planetView(v);else{view='map';map()}}
function map(){top('Бит и планетите');$('#view').innerHTML=`<div class="map">${BG}<i class="sh" style="right:6%;top:6%"></i><i class="sh" style="right:38%;top:2%;animation-delay:3.500s"></i><i class="sh" style="right:-4%;top:34%;animation-delay:6s"></i><svg class="ufo" viewBox="0 0 120 70" aria-hidden="true"><path d="M36 34a24 26 0 0148 0z" fill="#a8f3e8"/><circle cx="60" cy="26" r="8" fill="#2f9e55"/><path d="M57 25h1M63 25h1" stroke="#12313f" stroke-width="4" stroke-linecap="round"/><ellipse cx="60" cy="42" rx="52" ry="15" fill="#e84a86"/><path d="M10 46q50 22 100 0-14 14-50 14T10 46z" fill="#0003"/><circle cx="28" cy="43" r="5" fill="#ffc928"/><circle cx="60" cy="48" r="5" fill="#ffc928"/><circle cx="92" cy="43" r="5" fill="#ffc928"/></svg><div class="pls">${PL.map(([k,n])=>`<button class="pl" data-k="${k}">${planet(k)}${n}</button>`).join('')}</div><div class="host">${bit()}${bubble('')}</div></div>`;
 setBub('Здравей! Аз съм Бит. Избери планета!');$$('.pl').forEach((b,i)=>{$('svg',b).style.animationDelay=-i*.9+'s';b.onclick=()=>{sPop();zoomTo(b,b.dataset.k)}});bindSpk()}
const HI={comp:'Тук учим какво е компютър и как да го управляваме.',lang:'Тук говорим, четем и пишем на три езика.',math:'Тук броим, смятаме и пазаруваме.',geo:'Тук пътуваме из България и по света.',logic:'Тук мислим като програмисти.',sci:'Тук откриваме как работи светът.',eye:'Ахой, пирате! Сложи превръзката и пусни кораба.'};
const stars3=n=>`<span class="st">${[1,2,3].map(i=>`<span class="${i<=n?'':'off'}">${STAR}</span>`).join('')}</span>`;
function planetView(k){top(PL.find(p=>p[0]==k)[1],'map');
 $('#view').innerHTML=`<div class="gbar">${bit({patch:k=='eye'})}${bubble('')}</div>${k=='eye'?'<div id="ship"></div>':''}<div class="games">${Object.entries(G).filter(([i,g])=>g.p==k).map(([i,g])=>`<button class="game" data-g="${i}"><span class="em">${g.em}</span><b>${g.name}</b>${stars3(gs(i).best)}</button>`).join('')}</div>`;
 setBub(HI[k]);$$('.game').forEach((b,i)=>{b.style.animationDelay=i*.06+'s';$('.em',b).style.animationDelay=-i*.5+'s'});$$('.game').forEach(b=>b.onclick=()=>{sPop();go(b.dataset.g)});bindSpk();if(k=='eye')ship()}
function start(id){const g=G[id];top(g.name,g.p);$('#view').innerHTML=`<div class="gbar">${bit({patch:g.p=='eye'})}${bubble('')}<div class="dots">${'<i></i>'.repeat(g.n)}</div></div><div id="stage"></div>`;
 const c=ctx={id,g,lv:gs(id).lv,i:0,err:0,off:[],used:[],stage:$('#stage'),busy:false,rep:null,
  on(t,e,f,o){t.addEventListener(e,f,o);c.off.push(()=>t.removeEventListener(e,f,o))},
  later(f,ms){const t=setTimeout(()=>{if(ctx===c)f()},ms);c.off.push(()=>clearTimeout(t))},
  every(f,ms){const t=setInterval(f,ms);c.off.push(()=>clearInterval(t));return t},
  uniq(a,f=x=>x){let p=a.filter(x=>!c.used.includes(f(x)));if(!p.length){c.used=[];p=a}const x=pick(p);c.used.push(f(x));return x},
  tell(t,l){c.rep=null;setBub(t,l)},
  bad(m){c.err++;sNo();mood('sad');if(m)setBub(m)},
  ok(m,ms=1300){if(c.busy)return;c.busy=true;sOk();mood('hap');party();setBub(m||pick(['Браво!','Точно така!','Супер!','Страхотно!']));$$('.dots i').forEach((d,i)=>d.classList.toggle('on',i<=c.i));c.later(()=>{c.i++;c.i<g.n?c.round():finish(c)},Math.max(ms,m?1500+m.length*45:0))},
  round(){c.busy=false;c.rep=null;c.roundOff&&c.roundOff.forEach(f=>f());c.roundOff=[];c.stage.innerHTML='';g.play(c)},
  key(f){const h=e=>{if(!e.repeat&&!c.busy)f(e)};document.addEventListener('keydown',h);const o=()=>document.removeEventListener('keydown',h);c.off.push(o);c.roundOff.push(o)}};
 if(g.p!='eye'){const[a,b]={comp:['#fff0e6','#ffd3ba'],lang:['#fff0f6','#ffc9dd'],math:['#fff8dc','#ffe48a'],geo:['#e6f4ff','#b5dcf7'],logic:['#ebf8ee','#b9e4c3'],sci:['#fff0ec','#ffc8bd']}[g.p],hl=`<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 160' preserveAspectRatio='none'><path d='M0 90Q280-10 620 80T1200 50V160H0z' fill='${b}' opacity='.55'/><path d='M0 120Q340 60 700 118T1200 104V160H0z' fill='${b}'/></svg>`;c.stage.classList.add('sc');c.stage.style.background=`url("data:image/svg+xml,${encodeURIComponent(hl).replace(/'/g,'%27')}") bottom/100% 130px no-repeat,linear-gradient(${b},${a} 45%)`}
 bindSpk();c.round()}
function finish(c){const n=c.g.n,s=gs(c.id),r=c.err<=1?3:c.err<=n?2:1;s.n++;s.err+=c.err;s.best=Math.max(s.best,r);const up=c.err<=1&&s.lv<3;if(up)s.lv++;else if(c.err>n*1.5&&s.lv>1)s.lv--;st.stars+=r;save();sWin();confetti(50);$('#stars').innerHTML=STAR+' '+st.stars;
 const o=document.createElement('div');o.className='over';o.innerHTML=`<div><div style="width:130px;animation:dance .8s 4">${bit()}</div><h2 style="font-size:34px">${r==3?'Невероятно!':r==2?'Много добре!':'Успя!'}</h2><div class="st" style="zoom:2.2">${stars3(r)}</div>${up?'<p>Следващия път ще е малко по-трудно!</p>':''}<div class="row"><button class="btn w" id="oAgain">Още веднъж</button><button class="btn" id="oNext">Друга игра</button></div></div>`;document.body.append(o);
 const id=c.id;say('Браво! Спечели '+(r==1?'една звезда':r+' звезди'));$('#oAgain').onclick=()=>go(id);$('#oNext').onclick=()=>go(G[id].p);$('#oNext').focus();const[tx,ty]=mid($('#stars'));for(let i=0;i<r;i++){const x=innerWidth/2+(i-1)*60,y=innerHeight*.5;sprite(STAR.replace('<svg','<svg width="56" height="56"'),x-28,y-28,56,[{transform:'scale(0)'},{transform:'scale(1.6) rotate(140deg)',offset:.35},{transform:`translate(${tx-x}px,${ty-y}px) scale(.4) rotate(720deg)`}],{duration:1300,delay:500+i*260,easing:'ease-in-out'})}balloons()}
// избор от няколко отговора
function quiz(c,{q='',t,l,opts,okMsg,badMsg,rep}){c.stage.innerHTML=`<div class="q">${q}</div><div class="opts">${opts.map((o,i)=>`<button class="opt" data-i="${i}" ${o.lab?`aria-label="${o.lab}"`:''}>${o.h}</button>`).join('')}</div>`;if(t)c.tell(t,l);if(rep){c.rep=rep;rep()}
 $$('.opt',c.stage).forEach(b=>b.onclick=()=>{if(c.busy)return;const o=opts[b.dataset.i];if(o.ok){b.classList.add('pop');b.style.background='#a9e5bd';o.fx&&o.fx(b);burst(...mid(b),['⭐','✨'],10);c.ok(okMsg)}else{b.classList.add('shake');b.disabled=true;c.bad(o.bad||badMsg||'Почти! Опитай пак.');if(rep)c.rep=rep}})}
// влачене; работи и с докосване: избери, после посочи къде
function drags(c,items,targets,drop){let sel=null;const S=e=>{items.forEach(i=>i.classList.toggle('sel',i===e));sel=e};
 const tryDrop=(it,tg)=>{if(c.busy||it.dataset.done)return;const r=drop(it,tg);S(null);if(r===false){it.classList.add('shake');setTimeout(()=>it.classList.remove('shake'),500)}else{it.dataset.done=r===true?'1':'';burst(...mid(tg),['✨','⭐','💫'],8)}};
 items.forEach(it=>{it.classList.add('drag');let x,y,mv=false,dn=false;
  it.addEventListener('pointerdown',e=>{if(it.dataset.done||c.busy)return;dn=true;mv=false;x=e.clientX;y=e.clientY;try{it.setPointerCapture(e.pointerId)}catch(_){}} );
  it.addEventListener('pointermove',e=>{if(!dn)return;const a=e.clientX-x,b=e.clientY-y;if(!mv&&Math.hypot(a,b)<8)return;mv=true;it.classList.add('mv');it.style.transform=`translate(${a}px,${b}px)`});
  const up=e=>{if(!dn)return;dn=false;it.classList.remove('mv');it.style.transform='';if(!mv)return;const tg=targets.find(t=>{const r=t.getBoundingClientRect();return e.clientX>r.left-20&&e.clientX<r.right+20&&e.clientY>r.top-20&&e.clientY<r.bottom+20});if(tg)tryDrop(it,tg)};
  it.addEventListener('pointerup',up);it.addEventListener('pointercancel',()=>{dn=false;it.classList.remove('mv');it.style.transform=''});
  it.addEventListener('click',()=>{if(mv){mv=false;return}if(!it.dataset.done)S(sel===it?null:it)})});
 targets.forEach(t=>t.addEventListener('click',()=>{if(sel)tryDrop(sel,t)}))}
const KBG=['явертъуиопшщ','асдфгхйклч','зьцжбнмю'],KLA=['qwertyuiop','asdfghjkl','zxcvbnm'];
const kbd=(rows,f)=>{const d=document.createElement('div');d.className='kb';d.innerHTML=rows.map(r=>`<div>${[...r].map(k=>`<button class="key" data-k="${k}">${k.toUpperCase()}</button>`).join('')}</div>`).join('');d.onclick=e=>{const b=e.target.closest('.key');if(b)f(b.dataset.k)};return d};
