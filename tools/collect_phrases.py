import asyncio,json
from playwright.async_api import async_playwright
J=r'''async()=>{const R=new Map(),add=(t,l,g)=>{for(const[a,b]of T.segs(t,l)){const k=a+'|'+b;if(!R.has(k))R.set(k,g)}};let cur='map';window.__cap=(t,l)=>add(t,l,cur);T.st.mo='off';T.st.snd=true;
for(const v of ['map','comp','lang','math','geo','logic','sci','eye','bit'])T.go(v);
const eq=['comp','lang','math','geo','logic','sci','eye'];
for(const id in T.G)for(const lv of[1,2,3]){cur=id;const N=['trace','world','bgmap','find','dots'].includes(id)?60:id=='desk'||id=='solar'?4:id=='mem'||id=='maze'||id=='prog'?6:130;
 for(let r=0;r<N;r++){T.gs(id).lv=lv;T.go(id);const c=T.c;c.i=r%c.g.n;c.round();const s=c.stage;if(c.rep)c.rep();
  let bs=[...s.querySelectorAll('.opt,.wbtn,.key,[data-a],[data-n],[data-t],.bz,#go,#k1,#pw')];bs=bs.sort(()=>Math.random()-.5);for(const b of bs){if(c.busy)break;try{b.onclick?b.onclick({}):b.click()}catch(e){}}
  if(r%25==0)await new Promise(r=>setTimeout(r,0))}}
return [...R]}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=await b.new_page()
    s=open('/home/claude/app/index.html').read()
    s=s.replace("const boot=","window.T={go,G,st,gs,segs,data:{W,PART,SAFE,FT,SE,BO,TW,SY,CO,SH,AN,PO,CT,AM,CN,FL,FF,SP,TASK,HS,AP,TR,DT,HI},get c(){return ctx}};const boot=")
    s=s.replace("if(!st.snd)return;if(!add)hush();","window.__cap&&__cap(t,l);if(window.__cap)return;if(!st.snd)return;if(!add)hush();")
    s=s.replace("setBub.t=[t,l];","setBub.t=[t,l];window.__cap&&__cap(t,l);")
    open('/tmp/cap.html','w').write(s)
    pg.on('pageerror',lambda e:print('ERR',e))
    await pg.route('http*://**',lambda r:r.abort());await pg.goto('file:///tmp/cap.html')
    r=await pg.evaluate(J);
    # изброими реплики, които случайността може да пропусне
    x=await pg.evaluate(r'''()=>{const o=[],D=T.data,a=(t,l,g)=>T.segs(t,l).forEach(([p,q])=>o.push([p+'|'+q,g]));
for(const m of['Браво!','Точно така!','Супер!','Страхотно!','Почти! Опитай пак.','Браво! Спечели една звезда','Браво! Спечели 2 звезди','Браво! Спечели 3 звезди'])a(m,'bg','map');
a('Корабът пристигна! Времето с превръзката свърши. Кажи на мама или татко. Печелиш 5 звезди!','bg','eye');a('Почивка за окото Погледни през прозореца и намери най-далечното нещо.','bg','eye');a('Здравей, аз съм Бит!','bg','map');a('Hallo, ich bin Bit!','de','map');a('Hello, I am Bit!','en','map');
for(const k in D.HI)a(D.HI[k],'bg',k);for(const k in D.PART){a(D.PART[k][1]+' Готово!','bg','build');a('Тук е мястото за: '+D.PART[k][0]+'. Опитай другаде.','bg','build')}
for(const q of D.SAFE){a(q[1]+' Какво ще направиш?','bg','safe');a('Винаги може да попиташ. '+q[3],'bg','safe')}a('Добре е да затвориш, но кажи и на мама или татко.','bg','safe');a('Няма страшно, това е безопасно. Опитай пак.','bg','safe');
for(const q of['Отвори „Рисуване“ с двоен клик.','Нарисувай нещо!','Натисни „Запази“, за да не се изгуби рисунката.','Затвори прозореца с червеното хиксче.','Рисунката е в папката. Отвори я с двоен клик.','Ето я! Отвори рисунката с двоен клик.','Чакай! Първо нарисувай и запази.','В кошчето отиват нещата, които не ни трябват. Сега е празно.','Първо нарисувай нещо.','Още малко по-бързо: клик-клик!','Отвори, нарисува, запази, затвори и намери. Истински компютърен майстор!'])a(q,'bg','desk');
for(const q of['Браво! Това се казва клик.','Ти знаеш двойния клик!','То не яде това. Опитай с друга храна.','Това се казва влачене. Браво!','Намери я! Това се казва скролване.'])a(q,'bg','mouse');
for(const q of['Излетя! Интервалът прави празно място между думите.','Стигна! Стрелките ни движат.','Точно! Този клавиш трие последната буква.','Отвори се! Този клавиш значи: готово, давай!'])a(q,'bg','keys');
a('Ура! Частите, които пипаме, се казват хардуер. А програмите вътре са софтуер.','bg','build');a('Инсталирам…','bg','robot');a('Готово! Сега пусни програмата.','bg','robot');a('Вече мога! Без програма роботът не знае какво да прави.','bg','robot');D.AP.forEach(q=>a(`Тази програма ${q[2]}. Трябва ни друга.`,'bg','robot'));
D.HS.forEach(q=>a(q[1]+(q[2]?'':', апликация')+'. Къде да отиде?','bg','hs'));for(const q of['Помисли: можеш ли да го хванеш с ръка?','Това е апликация. Тя живее вътре в компютъра.','Да! Това е хардуер.','Да! Това е софтуер.'])a(q,'bg','hs');
D.SY.flat().forEach(q=>{q[1].split('-').forEach(z=>a(z,'bg','syl'));a('Браво! '+q[1].replace(/-/g,'')+'.','bg','syl')});a('Коя сричка е следваща?','bg','syl');a('Коя сричка е първа?','bg','syl');
D.AN.forEach(q=>D.PO.forEach(p=>a(`${q[1]} е ${p} кутията.`,'bg','sent')));
D.CO.forEach(q=>D.SH.forEach(z=>{a(`Натисни ${q[0]} ${z[0]}.`,'bg','cmd');a(`Натисни големия ${q[1]} ${z[0]}.`,'bg','cmd');a(`Натисни малкия ${q[1]} ${z[0]}.`,'bg','cmd');a(`Натисни първо ${q[0]} ${z[0]}, а после ${q[0]} ${z[0]}.`,'bg','cmd')}));
D.W.forEach(q=>{a(q[1],'bg','type');a('Браво! '+q[1]+'.','bg','type');a(q[3],'de','art');a(q[2]+' '+q[3],'de','de');a(q[4],'en','en');a(`${q[2]} ${q[3]} е ${q[1]}.`,'bg','de');a(`${q[4]} е ${q[1]}.`,'bg','en')});a('Клавиатурата пише на латиница. Помоли мама или татко да я сменят, или натисни буквите на екрана.','bg','type');a('Не е тази. Опитай друга къща.','bg','art');
D.TR[0].concat(D.TR[1]).forEach(q=>a(q.toLowerCase(),'bg','trace'));D.TR[2].forEach(q=>a(q,'de','trace'));a('Опитай да стоиш върху буквата.','bg','trace');
D.TW.forEach(q=>{a(q[1].toLowerCase(),q[4],'twin');a(`Да! Тук буквата звучи ${q[3]}.`,'bg','twin')});
for(let n=1;n<=20;n++){a(`Колко е ${n} плюс ${n}?`,'bg','sum');a(`Колко е ${n} минус ${n}?`,'bg','sum');a(`Да, ${n}!`,'bg','sum');if(n>2){a(`Сложи ${n} кристала в ракетата.`,'bg','rocket');a(`${n} кристала. Излитаме!`,'bg','rocket')}if(n<11)a(`Сложи 10 плюс ${n} кристала в ракетата.`,'bg','rocket');a(`Това струва ${n+1} евро. Сложи точно толкова пари.`,'bg','shop')}
for(let n=0;n<=25;n++){a(`Сега са ${n}. Трябват още.`,'bg','rocket');a(`Сега са ${n}. Малко са много, махни няколко.`,'bg','rocket')}a('Сега е 1. Трябват още.','bg','rocket');for(let n=0;n<=60;n++)a(`Дал си ${n} евро. Трябват още.`,'bg','shop');a('Това е повече, вземи си нещо обратно.','bg','shop');a('Точно! Благодаря за покупката.','bg','shop');
for(let h=1;h<=12;h++){a(h==1?'Да, един часът.':`Да, ${h} часа.`,'bg','clock');for(const m of[15,30,45])a(`Да, ${h} ${h==1?'час':'часа'} и ${m} минути.`,'bg','clock')}for(let n=1;n<100;n++)a(`Да, ${n}!`,'bg','more');
for(const k in D.CT){a(`Къде е ${k}? ${D.CT[k][2]} Това е ${k}. Търсим ${k}.`,'bg','bgmap')}for(const k in D.CN)a(`Това е ${k}. Опитай друг континент.`,'bg','world');for(const q of D.AM){const v=/кула|Бълг/.test(q[1])?'се намира':'живее';a(`Къде ${v} ${/^Б|^Ай/.test(q[1])?q[1]:q[1].toLowerCase()}? ${q[1]} ${v} в ${q[2]}.`,'bg','world')}
for(const f in D.FL)a(`Кое е знамето на ${f}? Това е знамето на ${f}. Да! ${f}. ${D.FF[f]||''}`,'bg','flag');
for(const q of['Стигнах! Ти написа истинска програма.','Спрях по средата. Добави още стрелки.','Бум! Ударих се. Поправи програмата.'])a(q,'bg','prog');a('Намери всички!','bg','mem');
D.SP.forEach(q=>{a(q[0],'bg','solar');a(`Следващата започва с ${q[0].slice(0,1)}…`,'bg','solar');a(`Следващата започва с ${q[0].slice(0,3)}…`,'bg','solar')});a('Ние живеем на третата планета: Земя!','bg','solar');
D.FT.forEach(q=>a(`${q[1]}: плува или потъва? ${q[1]} ${q[2]?'плува':'потъва'}. ${q[3]}`,'bg','float'));D.SE.forEach(q=>a(q[1]+'. Кой сезон е?','bg','season'));
D.BO.forEach(q=>{a(q[0],'bg','body');a(q[1],'de','body');a(q[2],'en','body');a(`${q[1]} и ${q[2]} значи ${q[0]}.`,'bg','body');[q[0],q[1],q[2]].forEach(w=>a(`Това е ${q[0]}. Търсим ${w}.`,'bg','body'))});
D.DT.forEach(q=>a('Това е… '+q[0].toLowerCase()+'!','bg','dots'));for(let n=1;n<=10;n++)a(`Търси числото ${n}.`,'bg','dots');for(let n=1;n<=5;n++)a(`Още ${n}!`,'bg','find');a('Орлово око! Прилича, но не е. Вгледай се. Съкровището е наше!','bg','find');a('Събирай звезди и ме облечи!','bg','map');
return o}''')
    d=dict(r)
    miss=[k for k,_ in x if k not in d]
    for k,g in x:d.setdefault(k,g)
    json.dump(d,open('/home/claude/tts/phr.json','w'),ensure_ascii=False,indent=0)
    print(len(r),len(d),sum(len(k) for k in d));print([k for k in d if k.startswith('de')][:70]);print([k for k in d if k.startswith('en')]);print([k for k in d if k.startswith('bg') and __import__('re').search('[A-Za-z|0-9€]',k[3:])][:60]);xs={k for k,_ in x};print('only captured',[k for k in d if k not in xs])
    await b.close()
asyncio.run(main())
