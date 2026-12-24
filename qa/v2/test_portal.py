# Run from the project root.
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 results={}
 for w,h in [(1440,900),(390,844),(375,812)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<700,is_mobile=w<700)
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady');page.wait_for_timeout(1200)
  page.click('#open');page.evaluate('()=>{v2.opening.pause().seek(4.8)}');page.wait_for_timeout(150)
  page.screenshot(path=f'qa/v2/{w}-03-portal.png')
  page.evaluate('()=>{v2.opening.play()}');page.wait_for_function("getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=25000)
  assert page.evaluate("Math.abs(document.querySelector('#c2').getBoundingClientRect().top)<10")
  page.locator('input[type=range]').evaluate("el=>{el.value='.2';el.dispatchEvent(new Event('input',{bubbles:true}))}")
  assert abs(page.evaluate('music.volume')-.2)<.01
  assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
  results[str(w)]={'errors':errors,'portal_to_kingdom':'passed','volume_input':'passed'}
  print(w,results[str(w)],flush=True);c.close()
 b.close()
 Path('qa/v2/final-check.json').write_text(json.dumps(results,indent=2))
