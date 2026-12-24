const t=require('topojson-client'),fs=require('fs');
const w=require('world-atlas/land-110m.json'),c=require('world-atlas/countries-10m.json');
const land=t.feature(w,w.objects.land);const fs_=land.type=='Feature'?[land]:land.features;
let d='';for(const f of fs_){const ps=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;for(const p of ps){let off=0,pv=null;const un=p[0].map(([x,y])=>{if(pv!==null){if(x-pv>180)off-=360;else if(x-pv<-180)off+=360}pv=x;return[x+off,y]});const xm=un.map(a=>a[0]),mid=(Math.max(...xm)+Math.min(...xm))/2,sh=mid>180?-360:mid<-180?360:0;const r=un.map(([x,y])=>[x+sh,y]).map(([x,y])=>[Math.round((x+180)*2.7778),Math.round((80-Math.max(-85,Math.min(80,y)))*2.7778)]);const xs=r.map(a=>a[0]),ys=r.map(a=>a[1]);if((Math.max(...xs)-Math.min(...xs))*(Math.max(...ys)-Math.min(...ys))<40)continue;let o=[];for(const q of r)if(!o.length||o.at(-1)[0]!=q[0]||o.at(-1)[1]!=q[1])o.push(q);d+='M'+o.map(q=>q.join(' ')).join('L')+'Z'}}
const b=t.feature(c,c.objects.countries).features.find(f=>f.properties.name=='Bulgaria');
const ps=b.geometry.type=='Polygon'?[b.geometry.coordinates]:b.geometry.coordinates;const R=ps.sort((a,b)=>b[0].length-a[0].length)[0][0];
const k=Math.cos(42.7*Math.PI/180),S=600/((28.75-22.2)*k);const P=([x,y])=>[Math.round((x-22.2)*k*S+20),Math.round((44.35-y)*S+20)];
let o=[];for(const q of R.map(P))if(!o.length||Math.hypot(o.at(-1)[0]-q[0],o.at(-1)[1]-q[1])>=4)o.push(q);
const bg='M'+o.map(q=>q.join(' ')).join('L')+'Z';
const cities={София:[23.32,42.70],Пловдив:[24.75,42.15],Варна:[27.91,43.21],Бургас:[27.47,42.50],Русе:[25.95,43.85],Видин:[22.87,43.99],Благоевград:[23.09,42.02],'Стара Загора':[25.63,42.43],Мусала:[23.585,42.18],Плевен:[24.62,43.42]};
const out={};for(const n in cities)out[n]=P(cities[n]);
fs.writeFileSync('geo.json',JSON.stringify({world:d,bg,cities:out}));console.log(d.length,bg.length,JSON.stringify(out),Math.max(...o.map(q=>q[0])),Math.max(...o.map(q=>q[1])));
