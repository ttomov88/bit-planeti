"""Рисува иконите от самия Бит в страницата (без коледна шапка)."""
import asyncio,pathlib
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome');s=(R/'index.html').read_text().replace("const boot=","window.T={bit,st};const boot=");t=pathlib.Path('/tmp/icon.html');t.write_text(s)
    pg=await b.new_page(viewport={'width':512,'height':512});await pg.clock.set_fixed_time('2026-06-01T10:00:00');await pg.goto('file:///tmp/icon.html');await pg.wait_for_timeout(300);B=await pg.evaluate("T.bit()")
    (R/'icons').mkdir(exist_ok=True)
    for f,n,k,r in(('icon-512',512,1,.22),('icon-192',192,1,.22),('icon-maskable-512',512,.8,0),('apple-touch-icon',180,.92,0)):
      pg=await b.new_page(viewport={'width':n,'height':n});css=await pg.evaluate("1")
      w=n*k
      await pg.set_content(f'''<style>body{{margin:0;background:none}}#i{{position:relative;width:{n}px;height:{n}px;overflow:hidden;border-radius:{n*r}px;background:radial-gradient(circle at 50% 35%,#35b6c4,#14708a 55%,#0c4a63)}}#i>*{{position:absolute}}.bit{{width:{w*.98}px;left:{n/2-w*.49}px;top:{n/2-w*.45}px}}</style><div id=i><svg viewBox="0 0 100 100" style="inset:0"><g fill="#fff"><circle cx="14" cy="22" r="1.2"/><circle cx="86" cy="50" r="1"/><circle cx="9" cy="54" r=".9"/><circle cx="70" cy="9" r="1"/></g><circle cx="85" cy="19" r="8" fill="#ffc928"/><ellipse cx="85" cy="19" rx="14" ry="3.4" fill="none" stroke="#fff" stroke-width="1.8" transform="rotate(-18 85 19)"/><path d="M0 84Q50 68 100 84V100H0Z" fill="#f08a45"/></svg>{B}</div>''')
      await pg.screenshot(path=str(R/f'icons/{f}.png'),omit_background=True)
    await b.close()
asyncio.run(main())
