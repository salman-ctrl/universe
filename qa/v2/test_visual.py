# Run from the project root. Add --regression to exercise the preserved games.
from playwright.sync_api import sync_playwright
import sys
from pathlib import Path
import json
out=Path('qa/v2');out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 results={}
 for w,h in [(1440,900),(390,844),(375,812)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<700,is_mobile=w<700)
  page=c.new_page();errors=[];failed=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('requestfailed',lambda r:failed.append({'url':r.url,'reason':r.failure}))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('window.v2?.assetsReady && document.querySelector(".loader").classList.contains("done")');page.wait_for_timeout(1200)
  print(w,'loaded',page.evaluate('({webgl:app.webgl,loaded,images:v2.assetsReady})'),errors,flush=True)
  assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
  page.screenshot(path=str(out/f'{w}-01-invitation.png'))
  page.click('#open');page.evaluate('()=>{v2.opening.pause().seek(2.35)}');page.wait_for_timeout(150)
  page.screenshot(path=str(out/f'{w}-02-opening.png'))
  page.evaluate('()=>{v2.opening.seek(5.15)}');page.wait_for_timeout(150)
  page.screenshot(path=str(out/f'{w}-03-portal.png'))
  page.evaluate('()=>{v2.opening.seek(6.9,false)}');page.wait_for_timeout(600)
  page.evaluate("enterKingdom();void gsap.set('.v2-portal',{opacity:0,visibility:'hidden'})")
  page.wait_for_timeout(500);page.screenshot(path=str(out/f'{w}-04-kingdom.png'))
  assert page.evaluate('music.currentTime>0 && music.loop')
  page.click('#music');assert page.evaluate('music.muted');page.click('#music')
  page.evaluate("lenis.scrollTo(document.querySelector('#c2').offsetTop+(document.querySelector('#c2').offsetHeight-innerHeight)*.62,{immediate:true,force:true})")
  page.wait_for_timeout(500);page.screenshot(path=str(out/f'{w}-05-journey.png'))
  assert page.evaluate('v2.progress>.5')
  for i in range(3,11):
   page.evaluate(f"lenis.scrollTo(document.querySelector('#c{i}'),{{immediate:true,force:true}})")
   page.wait_for_timeout(80)
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
  if w==1440 and '--regression' in sys.argv:
   page.evaluate("lenis.scrollTo(document.querySelector('#c4'),{immediate:true,force:true})")
   for i in range(12):page.locator('[data-flower]').nth(i).click()
   assert page.evaluate('app.flowers.size')==12
   page.evaluate("lenis.scrollTo(document.querySelector('#c6'),{immediate:true,force:true})")
   for i in range(6):page.locator('[data-potion]').nth(i).click();page.click('#close')
   page.evaluate("lenis.scrollTo(document.querySelector('#c7'),{immediate:true,force:true})")
   for i in range(12):page.locator('.star').nth(i).dispatch_event('pointerdown')
   assert page.evaluate('app.stars')==12
   page.evaluate("lenis.scrollTo(document.querySelector('#c5'),{immediate:true,force:true})")
   page.click('#grab');page.wait_for_function('!busy',timeout=20000);assert page.evaluate('app.prizes.size')==1
  results[str(w)]={'errors':errors,'failed':failed,'overflow':page.evaluate('document.documentElement.scrollWidth>innerWidth')}
  print(w,results[str(w)],flush=True);c.close()
 Path('qa/v2/results.json').write_text(json.dumps(results,indent=2));b.close()
