import asyncio,sys
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1350})
    for n in sys.argv[1:]:
      await pg.goto(f'file://./{n}.html'); await pg.wait_for_timeout(600)
      await pg.screenshot(path=f'./{n}.png',clip={'x':0,'y':0,'width':1080,'height':1350})
    await b.close()
asyncio.run(m())
