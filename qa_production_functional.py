from playwright.sync_api import sync_playwright
from pathlib import Path
import json,hashlib
out=Path('qa/production');out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 existing=out/'functional-results.json'
 results=json.loads(existing.read_text()) if existing.exists() else {}
 for w,h in [(1440,900)]:
  ctx=b.new_context(viewport={'width':w,'height':h},has_touch=w<700,is_mobile=w<700)
  page=ctx.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('window.production && v2.assetsReady');page.wait_for_timeout(800)
  page.click('#open');page.wait_for_function("v2.phase==='kerajaan' && getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=30000)
  page.wait_for_function('music.currentTime>0');page.click('#music');assert page.evaluate('music.muted');page.click('#music');assert not page.evaluate('music.muted')
  page.locator('input[type=range]').evaluate("e=>{e.value='.27';e.dispatchEvent(new Event('input',{bubbles:true}))}");assert abs(page.evaluate('music.volume')-.27)<.001
  def chapter(n):
   page.evaluate(f"lenis.scrollTo(document.querySelector('#c{n}'),{{immediate:true,force:true}});hydrate(document.querySelector('#c{n}'));updateProductionActivity()")
   page.wait_for_timeout(300)
   page.wait_for_function(f"[...document.querySelectorAll('#c{n} img')].every(i=>!i.src||i.complete)")
  def snap(n,state):page.screenshot(path=str(out/f'{w}-{n:02}-{state}.png'))
  chapter(3)
  # Pointer drag is exercised, then all eight portraits are opened and captions compared.
  rr=page.locator('.portrait-rail').bounding_box();page.mouse.move(rr['x']+rr['width']*.75,rr['y']+rr['height']*.5);page.mouse.down();page.mouse.move(rr['x']+rr['width']*.25,rr['y']+rr['height']*.5,steps=12);page.mouse.up();assert page.evaluate('rail.scrollLeft')>0
  for i in range(8):
   page.locator('[data-portrait]').nth(i).scroll_into_view_if_needed();r=page.locator('[data-portrait]').nth(i).bounding_box();page.mouse.click(r['x']+r['width']/2,r['y']+r['height']/2)
   page.wait_for_selector('.photo-focus.open');assert page.locator('.focus-message .p3-cinematic-text').inner_text()==page.evaluate(f'captions[{i}]')
   if i==1:snap(3,'focused')
   page.click('.photo-focus .p3-close')
  chapter(4)
  for i in range(12):
   r=page.locator('[data-bloom]').nth(i).bounding_box();page.mouse.click(r['x']+r['width']/2,r['y']+r['height']/2);assert page.locator('#flowerMessage').inner_text()==page.evaluate(f'flowers[{i}]')
  assert page.evaluate('production.flowers.size===12');page.wait_for_timeout(1200);snap(4,'complete')
  chapter(5)
  # Both keyboard movement and glass pointer coordinates are used.
  page.keyboard.press('ArrowRight');assert page.evaluate('production.machine.x')>0
  for i in range(6):
   page.locator('.claw-machine').scroll_into_view_if_needed();page.wait_for_timeout(150)
   r=page.locator('.machine-drag').bounding_box();home=page.evaluate(f'prizeHomes[{i}]');x=r['x']+(home['x']+1)/2*r['width'];y=r['y']+(home['z']+1)/2*r['height'];page.mouse.move(x,y);page.mouse.down();page.mouse.up()
   assert abs(page.evaluate('production.machine.x')-home['x'])<.05
   br=page.locator('#grab').bounding_box();page.mouse.click(br['x']+br['width']/2,br['y']+br['height']/2);page.wait_for_function('!production.machine.busy',timeout=20000)
   assert page.evaluate('production.machine.lastSelected')==i
   assert page.locator('#prizeMessage').inner_text()==page.evaluate(f'prizes[{i}]')
  assert page.evaluate('production.prizes.size===6');snap(5,'complete')
  chapter(6)
  for i in range(6):
   page.locator('[data-bottle]').nth(i).click();assert page.locator('.potion-reading p').inner_text()==page.evaluate(f'potionText[{i}]');page.wait_for_timeout(800)
   if i==0:snap(6,'selected')
   page.click('#returnPotion');page.wait_for_timeout(850)
  chapter(7)
  if w==1440:
   for i in range(12):
    r=page.locator('.constellation-star').nth(i).bounding_box();page.mouse.click(r['x']+r['width']/2,r['y']+r['height']/2)
  else:
   # Real touch drag travels through every node using the rendered SVG transform.
   points=page.evaluate("heartPoints.map(([x,y])=>{const m=document.querySelector('.constellation-board svg').getScreenCTM();return {x:x*m.a+y*m.c+m.e,y:x*m.b+y*m.d+m.f}})")
   cdp=ctx.new_cdp_session(page);cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[points[0]]})
   for pt in points[1:]:cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pt]});page.wait_for_timeout(65)
   cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  assert page.evaluate('production.starIndex===12');page.wait_for_timeout(2200);snap(7,'complete')
  chapter(8);page.locator('#hold').hover();page.mouse.down();page.wait_for_timeout(850);page.mouse.up();stored=page.evaluate('production.charge');assert 0<stored<1;page.wait_for_timeout(350);assert page.evaluate('production.charge')>=stored
  page.locator('#hold').hover();page.mouse.down();page.wait_for_function('production.chestOpen',timeout=8000);page.mouse.up();page.wait_for_timeout(1600);snap(8,'open')
  chapter(9);assert not page.evaluate('production.letterOpen');page.click('#openPersonalLetter');page.wait_for_function('production.letterOpen');page.wait_for_selector('.letter-open .personal-letter');page.wait_for_timeout(1700);assert page.locator('.personal-letter p.revealed').count()>0;page.click('#skipPersonalLetter');assert page.evaluate('production.letterComplete');assert page.locator('.personal-letter p').all_text_contents()==page.evaluate('letter')
  page.evaluate("lenis.scrollTo(document.querySelector('.personal-letter'),{immediate:true,force:true,offset:-80})");page.wait_for_timeout(700);snap(9,'open');page.locator('#letterHeart').click();assert page.locator('.letter-heart-note').inner_text()
  chapter(10);page.click('#celebrate');page.wait_for_timeout(6500);assert page.evaluate('production.celebrated && production.fireworks.explosions>0 && production.fireworks.heartBursts>0');snap(10,'celebration')
  before=page.evaluate('production.fireworks.launched');page.mouse.click(w*.8,h*.3);page.wait_for_timeout(100);assert page.evaluate('production.fireworks.launched')>before
  assert page.locator('.final-romance blockquote').inner_text()==page.evaluate('preservedFinalQuote')
  page.click('#read');page.wait_for_function('app.chapter===8',timeout=15000);chapter(10);page.click('#replay');page.wait_for_function('!app.opened && document.body.classList.contains("lock")',timeout=15000);assert not page.locator('#open').is_disabled()
  results[str(w)]={'errors':errs,'portraits':8,'flowers':12,'prizes':6,'potions':6,'stars':12,'hold_resume':True,'letter_exact':True,'fireworks':True,'replay':True}
  print(w,results[str(w)],flush=True);ctx.close()
 b.close();(out/'functional-results.json').write_text(json.dumps(results,indent=2))
