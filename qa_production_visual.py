from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('qa/production');out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 results={}
 for w,h in [(1440,900),(390,844),(375,812)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<700,is_mobile=w<700)
  page=c.new_page();errors=[];missing=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('response',lambda r:missing.append(r.url) if r.status>=400 else None)
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_timeout(1000)
  print(w,'loaded',page.evaluate('({production:!!window.production,webgl:app.webgl,loaded})'),errors,flush=True)
  page.screenshot(path=str(out/f'{w}-01-approved.png'))
  page.click('#open');page.wait_for_function("v2.phase==='kerajaan' && getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=30000)
  page.screenshot(path=str(out/f'{w}-02-approved.png'))
  for i in range(3,11):
   page.evaluate(f"lenis.scrollTo(document.querySelector('#c{i}'),{{immediate:true,force:true}});hydrate(document.querySelector('#c{i}'))")
   page.wait_for_timeout(400)
   page.wait_for_function(f"[...document.querySelectorAll('#c{i} img')].every(i=>!i.src || i.complete)",timeout=15000)
   page.screenshot(path=str(out/f'{w}-{i:02}-initial.png'))
   overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')
   print(w,i,'overflow',overflow,'errors',errors,flush=True)
   assert not overflow,(w,i)
  results[str(w)]={'errors':errors,'missing':missing,'chapters':page.locator('.chapter').count()}
  c.close()
 b.close()
 (out/'visual-results.json').write_text(json.dumps(results,indent=2))
