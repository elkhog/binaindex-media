# usage: python3 shot.py A A2 W   (run after gen.py; writes A.png, A2.png, W.png here)
import asyncio,sys,os
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__))
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
    for n in sys.argv[1:]:
      await pg.goto('file://'+os.path.join(D,n+'.html')); await pg.wait_for_timeout(600)
      await pg.screenshot(path=os.path.join(D,n+'.png'),clip={'x':0,'y':0,'width':1080,'height':1350})
    await b.close()
asyncio.run(m())
