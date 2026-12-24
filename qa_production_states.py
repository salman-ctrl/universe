from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('qa/production');out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 results={}
 for w,h in [(1440,900),(390,844),(375,812)]:
  c=b.new_context(viewport={'width':w,'height':h},has_touch=w<700,is_mobile=w<700)
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('window.production && v2.assetsReady');page.wait_for_timeout(900)
  page.click('#open');page.wait_for_function("v2.phase==='kerajaan' && getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=30000)
  def go(n):
   page.evaluate(f"lenis.scrollTo(document.querySelector('#c{n}'),{{immediate:true,force:true}});hydrate(document.querySelector('#c{n}'));updateProductionActivity()")
   page.wait_for_timeout(450);page.wait_for_function(f"[...document.querySelectorAll('#c{n} img')].every(i=>!i.src||i.complete)")
  def snap(n,state):page.screenshot(path=str(out/f'{w}-{n:02}-{state}.png'))
  go(3);page.evaluate('focusPortrait(1)');page.wait_for_timeout(900);snap(3,'focused');page.click('.photo-focus .p3-close')
  go(4);page.evaluate('()=>{for(let i=0;i<12;i++)bloomProduction(i)}');page.wait_for_timeout(1600);snap(4,'complete')
  go(5)
  for i in range(6):
   page.evaluate(f"setClaw(prizeHomes[{i}].x,prizeHomes[{i}].z);void grabProduction()")
   page.wait_for_function('!production.machine.busy',timeout=20000)
  # Keep the machine composition in frame after the reward text enters the layout.
  page.evaluate("lenis.scrollTo(document.querySelector('#c5'),{immediate:true,force:true})");page.wait_for_timeout(400);snap(5,'complete')
  go(6);page.evaluate('selectPotion(0)');page.wait_for_timeout(1300);snap(6,'selected');page.click('#returnPotion')
  go(7);page.evaluate('()=>{for(let i=0;i<12;i++)connectProductionStar(i)}');page.wait_for_timeout(2500);snap(7,'complete')
  go(8);page.evaluate('chargeBy(1)');page.wait_for_timeout(2000);snap(8,'open')
  go(9);page.click('#openPersonalLetter');page.wait_for_selector('.letter-open .personal-letter');page.wait_for_timeout(2000)
  paper_top=page.locator('.personal-letter').evaluate('e=>e.getBoundingClientRect().top')
  print(w,'letter_top',paper_top,'scroll',page.evaluate('scrollY'),flush=True)
  assert -20<paper_top<200,(w,paper_top)
  page.click('#skipPersonalLetter');page.wait_for_timeout(250)
  assert page.locator('.personal-letter p').all_text_contents()==page.evaluate('letter')
  # Numeric offset after the paper unfolds avoids capture during layout refresh.
  page.evaluate("()=>{let el=document.querySelector('.personal-letter'),y=0;while(el){y+=el.offsetTop;el=el.offsetParent}lenis.scrollTo(y-85,{immediate:true,force:true})}")
  page.wait_for_timeout(500);snap(9,'open');page.locator('.personal-letter').screenshot(path=str(out/f'{w}-09-letter-full.png'))
  go(10);page.click('#celebrate');page.wait_for_timeout(5500)
  page.evaluate("launchFirework(innerWidth*.28,innerHeight*.23,'heart');launchFirework(innerWidth*.66,innerHeight*.28,'ring');launchFirework(innerWidth*.5,innerHeight*.4,'heart')")
  page.wait_for_timeout(1100);snap(10,'celebration')
  if w<700:page.locator('#c10').screenshot(path=str(out/f'{w}-10-celebration-full.png'))
  page.click('#read');page.wait_for_function('app.chapter===8',timeout=15000)
  go(10);page.click('#replay');page.wait_for_function('!app.opened && document.body.classList.contains("lock")',timeout=15000)
  assert page.evaluate('production.flowers.size===0 && production.prizes.size===0 && production.starIndex===0 && !production.letterOpen && !production.celebrated')
  results[str(w)]={'errors':errors,'letter_camera_top':paper_top,'letter_exact':True,'fresh_replay':True,'screenshots':'initial and completed in directory'}
  print(w,results[str(w)],flush=True);c.close()
 b.close();(out/'states-results.json').write_text(json.dumps(results,indent=2))
