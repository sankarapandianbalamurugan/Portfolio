from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for width in [1440,768,390]:
  page=b.new_page(viewport={'width':width,'height':900},device_scale_factor=1)
  page.goto('file:///mnt/data/portfolio_polish_20261130/index.html',wait_until='domcontentloaded',timeout=15000)
  page.wait_for_timeout(450)
  print('WIDTH',width,'overflow',page.evaluate('document.documentElement.scrollWidth - innerWidth'))
  for q in ['#work .project-visual','#about .about-kpi','#expertise .service-row','#contact','.site-footer']:
   x=page.locator(q).first
   print(q,'box',str(x.bounding_box())[:100], 'bg',x.evaluate('(e)=>getComputedStyle(e).backgroundColor'))
  page.screenshot(path=f'/mnt/data/portfolio_polish_20261130/check_{width}.png',full_page=True,timeout=15000)
  page.close()
 b.close()
