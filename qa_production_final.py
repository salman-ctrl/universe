from playwright.sync_api import sync_playwright
from pathlib import Path
import json,hashlib
out=Path('qa/production');results={}
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 for mode in ['keyboard-context','missing-photographs']:
  c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
  if mode=='missing-photographs':c.route('**/assets/ainaya-*.jpeg',lambda r:r.fulfill(status=404,body=''))
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady && window.production');page.wait_for_timeout(800);page.tap('#open');page.wait_for_function("v2.phase==='kerajaan'")
  def go(n):
   page.evaluate(f"lenis?lenis.scrollTo(document.querySelector('#c{n}'),{{immediate:true,force:true}}):document.querySelector('#c{n}').scrollIntoView({{behavior:'instant'}});hydrate(document.querySelector('#c{n}'));updateProductionActivity()")
   page.wait_for_timeout(300)
  go(3)
  if mode=='missing-photographs':
   page.evaluate('focusPortrait(0)');page.wait_for_timeout(600);assert page.locator('.focus-portrait').evaluate("e=>e.classList.contains('photo-missing')");page.screenshot(path=str(out/'missing-photograph.png'));page.click('.photo-focus .p3-close')
  go(5);page.evaluate('document.activeElement.blur()');page.keyboard.press('ArrowRight');page.keyboard.press('ArrowDown');assert page.evaluate('production.machine.x>0 && production.machine.z>0');page.keyboard.press('Space');page.wait_for_function('!production.machine.busy');assert page.evaluate('production.prizes.size')==1
  if mode=='keyboard-context':
   page.evaluate("window.productionTestContext=document.querySelector('#world').getContext('webgl2').getExtension('WEBGL_lose_context');productionTestContext.loseContext()")
   page.wait_for_function('!app.webgl');go(6);page.locator('[data-bottle]').nth(4).tap();assert page.locator('.potion-reading p').inner_text()==page.evaluate('potionText[4]');page.locator('#returnPotion').tap()
   page.evaluate('productionTestContext.restoreContext()');page.wait_for_function('app.webgl')
  go(8)
  for _ in range(4):page.locator('#tapCharge').tap()
  assert page.evaluate('production.chestOpen')
  go(9);page.locator('#skipPersonalLetter').tap();page.wait_for_function('production.letterComplete');page.wait_for_timeout(500);assert page.locator('.personal-letter p').all_text_contents()==page.evaluate('letter')
  go(10);page.locator('#celebrate').tap();assert page.evaluate('production.celebrated');page.click('#replay');page.wait_for_function('!app.opened && document.body.classList.contains("lock")')
  assert page.evaluate('production.flowers.size===0 && production.prizes.size===0 && production.starIndex===0 && !production.chestOpen && !production.letterOpen && !production.celebrated')
  results[mode]={'errors':errors,'keyboard_move_and_grab':'passed','tap_charge':'passed','fresh_replay':'passed','letter_exact':'passed'}
  print(mode,results[mode],flush=True);c.close()
 b.close()
(out/'final-results.json').write_text(json.dumps(results,indent=2))
