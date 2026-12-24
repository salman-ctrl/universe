from playwright.sync_api import sync_playwright
from pathlib import Path
import re,json,hashlib
out=Path('qa/production');out.mkdir(parents=True,exist_ok=True)
a=Path('index.approved-01-02-backup.html').read_text(encoding='utf-8');s=Path('index.html').read_text(encoding='utf-8')
assert s.split('<style>',1)[1].startswith(a.split('<style>',1)[1].split('</style>',1)[0])
start='// V2 only replaces the two opening chapters.'
assert a[a.index(start):a.index('</script>',a.index(start))]==s[s.index(start):s.index('</script>',s.index(start))]
assert a[a.index('const captions='):a.index('const stage=')]==s[s.index('const captions='):s.index('const stage=')]
results={'approved_opening_css_and_script':'unchanged','approved_personal_messages':'unchanged'}
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 for mode in ['touch','reduced','no-webgl','missing-assets']:
  c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce' if mode!='touch' else 'no-preference')
  if mode=='no-webgl':c.add_init_script("const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(t.includes('webgl'))return null;return get.call(this,t,...a)}")
  if mode=='missing-assets':c.route(re.compile(r'/assets/(production/.*\.webp|environments/(0[3-9]|10)[^/]*\.webp)$'),lambda r:r.fulfill(status=404,body=''))
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady && window.production');page.wait_for_timeout(800);page.tap('#open');page.wait_for_function("v2.phase==='kerajaan' && getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=30000)
  def go(n):
   page.evaluate(f"lenis?lenis.scrollTo(document.querySelector('#c{n}'),{{immediate:true,force:true}}):document.querySelector('#c{n}').scrollIntoView({{behavior:'instant'}});hydrate(document.querySelector('#c{n}'));updateProductionActivity()")
   page.wait_for_timeout(300)
  cdp=c.new_cdp_session(page)
  def touch_drag(points):
   cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[points[0]]})
   for pt in points[1:]:cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pt]});page.wait_for_timeout(35)
   cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  go(3);r=page.locator('.portrait-rail').bounding_box();touch_drag([{'x':r['x']+r['width']*(.8-j*.05),'y':r['y']+min(r['height']*.5,250)} for j in range(10)]);assert page.evaluate('rail.scrollLeft')>0
  go(4);page.locator('[data-bloom]').nth(0).tap();assert page.evaluate('production.flowers.size')==1
  go(5);page.locator('.claw-machine').scroll_into_view_if_needed();page.wait_for_timeout(250);r=page.locator('.machine-drag').bounding_box();scroll=page.evaluate('scrollY');touch_drag([{'x':r['x']+r['width']*(.5-j*.04),'y':r['y']+r['height']*(.5-j*.03)} for j in range(9)]);assert page.evaluate('production.machine.x')<-.5;assert abs(page.evaluate('scrollY')-scroll)<3
  br=page.locator('#grab').bounding_box();page.touchscreen.tap(br['x']+br['width']/2,br['y']+br['height']/2);page.wait_for_function('!production.machine.busy',timeout=20000);assert page.evaluate('production.prizes.size')==1
  go(6);page.locator('[data-bottle]').nth(1).tap();assert page.locator('.potion-reading p').inner_text()==page.evaluate('potionText[1]');page.locator('#returnPotion').tap()
  go(7);points=page.evaluate("heartPoints.map(([x,y])=>{const m=document.querySelector('.constellation-board svg').getScreenCTM();return {x:x*m.a+y*m.c+m.e,y:x*m.b+y*m.d+m.f}})");touch_drag(points);assert page.evaluate('production.starIndex')==12
  go(8);r=page.locator('#hold').bounding_box();cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r['x']+r['width']/2,'y':r['y']+r['height']/2}]});page.wait_for_timeout(700);cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});assert page.evaluate('production.charge')>0
  for _ in range(4):
   if not page.evaluate('production.chestOpen'):page.locator('#tapCharge').tap()
  assert page.evaluate('production.chestOpen')
  go(9);page.locator('#skipPersonalLetter').tap();page.wait_for_function('production.letterComplete',timeout=10000);assert page.locator('.personal-letter p').all_text_contents()==page.evaluate('letter')
  go(10);page.locator('#celebrate').tap();assert page.evaluate('production.celebrated');page.wait_for_timeout(600);page.screenshot(path=str(out/f'{mode}-fallback.png'))
  if mode=='no-webgl':assert page.evaluate('!app.webgl')
  assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
  results[mode]={'errors':errors,'gallery_touch_drag':True,'claw_touch_drag_no_scroll':True,'constellation_touch_drag':True,'hold_and_tap':True,'letter_exact':True,'webgl':page.evaluate('app.webgl')}
  print(mode,results[mode],flush=True);c.close()
 b.close()
(out/'resilience-results.json').write_text(json.dumps(results,indent=2))
