import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    src=open('/home/claude/app/index.html').read().replace("const boot=","window.T={go,G,st,gs,tick,get c(){return ctx}};const boot=");open('/tmp/test.html','w').write(src)
    for touch in(False,True):
      c=await b.new_context(viewport={'width':820,'height':1000} if touch else {'width':1100,'height':760},has_touch=touch);pg=await c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.set_default_timeout(6000)
      await pg.route('http*://**',lambda r:r.abort());await pg.goto('file:///tmp/test.html')
      E=pg.evaluate
      async def go(v,l=1): await E('([v,l])=>{T.gs(v).lv=l;T.go(v)}',[v,l]);await pg.wait_for_timeout(80)
      async def busy(n,i): 
        r=await E('T.c?T.c.busy:"x"'); print(touch,n,i,'OK' if r is True else 'FAIL '+str(r))
      async def rd(i):
        if await E('T.c.busy'): await pg.wait_for_function('!T.c.busy',timeout=9000)
        await E('i=>{T.c.i=i;T.c.round()}',i);await pg.wait_for_timeout(60)
      async def clk(s): await (pg.tap(s) if touch else pg.click(s))
      async def raw(l):
        await pg.wait_for_timeout(450)
        B=await l.bounding_box()
        for _ in(0,1): await pg.touchscreen.tap(B['x']+B['width']/2,B['y']+B['height']/2)
      async def mvto(a,t):
        if touch: await clk(a);await clk(t);return
        A=await pg.locator(a).bounding_box();B=await pg.locator(t).bounding_box()
        await pg.mouse.move(A['x']+A['width']/2,A['y']+A['height']/2);await pg.mouse.down();await pg.mouse.move(B['x']+B['width']/2,B['y']+B['height']/2,steps=6);await pg.mouse.up()
      await go('build')
      for i,ks in enumerate([['mon','box','key','mou'],['cpu','ram','dsk','psu']]):
        await rd(i)
        for k in ks: await mvto(f'.row [data-k={k}]',f'.slot[data-k={k}]')
        await busy('build',i)
      await go('mouse')
      for _ in range(8): await pg.locator('#ar button').first.dispatch_event('click')
      await busy('mouse',0);await rd(1)
      for i in range(3):
        l=pg.locator('#stage .opt').nth(i)
        if touch: await raw(l)
        else: await l.dblclick()
      await busy('mouse',1);await rd(2)
      for i in range(3): await mvto(f'.fd[data-i="{i}"]',f'.an[data-i="{i}"]')
      await busy('mouse',2);await rd(3);await clk('#cat');await busy('mouse',3)
      await go('keys')
      for i,ks in enumerate([['Space'],['ArrowRight']*3+['ArrowUp']*2,['Backspace']*2,['Enter']]):
        await rd(i)
        for k in ks: await pg.keyboard.press(k)
        await busy('keys',i)
      await go('desk');d=[]
      async def dc(s):
        if touch: await raw(pg.locator(s).first)
        else: await pg.dblclick(s)
      await dc('#d0');bb=await pg.locator('.win canvas').bounding_box();await pg.wait_for_timeout(400)
      await pg.mouse.move(bb['x']+30,bb['y']+30);await pg.mouse.down();await pg.mouse.move(bb['x']+200,bb['y']+150,steps=30);await pg.mouse.up()
      await clk('#sv');await clk('.win header button');await dc('#d1');await pg.wait_for_timeout(500);await dc('.pc');await busy('desk',0);await pg.wait_for_timeout(300);await pg.screenshot(path=f'/tmp/p_desk{int(touch)}.png')
      await go('hs');x=await E("({t:document.querySelector('#it b').textContent,a:!!document.querySelector('#it .app')})");await mvto('#it','.bas[data-v="%d"]'%(0 if x['a'] else 1));await busy('hs',0)
      await go('trace');bb=await pg.locator('canvas').bounding_box();await pg.mouse.move(bb['x']+60,bb['y']+8);await pg.mouse.down()
      for r in range(14):
        y=bb['y']+bb['height']*(r+.5)/14;await pg.mouse.move(bb['x']+(5 if r%2 else bb['width']-5),y,steps=12)
        await pg.mouse.move(bb['x']+(5 if r%2 else bb['width']-5),y+bb['height']/14)
      await pg.mouse.up();await pg.screenshot(path='/tmp/tr.png');print('trace i',await E('[T.c.i,T.c.busy,T.c.err]'))
      await go('dots')
      n=await pg.locator('.dt').count()
      for i in range(n): await pg.locator(f'.dt[data-i="{i}"]').dispatch_event('pointerdown')
      await busy('dots',0)
      await go('maze');D=['ArrowRight','ArrowDown','ArrowLeft','ArrowUp'];h=0
      pos=lambda:E("document.querySelector('#me').getAttribute('x')+','+document.querySelector('#me').getAttribute('y')")
      for _ in range(150):
        if await E('T.c.busy'):break
        for t in(1,0,3,2):
          q=await pos();k=(h+t)%4;await pg.keyboard.press(D[k])
          if await pos()!=q: h=k;break
      await busy('maze',0)
      await go('robot');nm=await E("document.querySelector('#bubT').textContent");m={'танц':'Танци','свир':'Музика','рис':'Рисуване','летя':'Полет','смят':'Смятане'};n=[v for k,v in m.items() if k in nm][0];await clk(f'[data-n={n}]');await clk('#run');await busy('robot',0)
      # пълна игра до финал
      await go('safe')
      for i in range(7):
        await clk('[data-a=m]');await pg.wait_for_function('!T.c.busy||document.querySelector(".over")',timeout=9000)
      print('finish',await pg.locator('.over').count(),await E('[T.st.stars,T.gs("safe").lv]'))
      await clk('#oNext')
      await E("T.go('eye')");await clk('#shG');await E('T.st.eye.run.left=1.5');await pg.wait_for_timeout(2600);print('timer',await E('[T.st.eye.run,JSON.stringify(T.st.days)]'),await pg.locator('.over h2').all_inner_texts());await clk('.over .btn')
      await E("T.go('map')");await clk('#bPar');q=await pg.inner_text('.over p');a,z=[int(s) for s in q.replace('?','').replace('Колко е','').split('×')];await pg.fill('#gI',str(a*z));await clk('#gO');print('parent',await pg.locator('.par').count())
      await pg.reload();print('persist',await E('T.st.stars'),errs)
    c=await b.new_context(viewport={'width':390,'height':760});pg=await c.new_page();await pg.goto('file:///tmp/test.html')
    for v in('bgmap','world'):
      await pg.evaluate('v=>{T.gs(v).lv=1;T.go(v)}',v);await pg.wait_for_timeout(200);await pg.screenshot(path=f'/tmp/q_{v}.png')
    await pg.set_viewport_size({'width':1100,'height':760});await pg.evaluate("T.go('world')");await pg.screenshot(path='/tmp/q_zw.png');await pg.evaluate("T.go('bgmap')");await pg.screenshot(path='/tmp/q_zz.png')
    await b.close()
asyncio.run(main())
