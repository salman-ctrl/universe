from playwright.sync_api import sync_playwright
from pathlib import Path
import json,hashlib
base=Path('index.approved-01-02-backup.html').read_text(encoding='utf-8');now=Path('index.html').read_text(encoding='utf-8');start='// V2 only replaces the two opening chapters.'
assert now.split('<style>',1)[1].startswith(base.split('<style>',1)[1].split('</style>',1)[0])
assert now[now.index(start):now.index('</script>',now.index(start))]==base[base.index(start):base.index('</script>',base.index(start))]
for a in json.loads(Path('qa/production/protected-assets.json').read_text()):assert hashlib.sha256(Path(a['file']).read_bytes()).hexdigest()==a['sha256']
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady');page.wait_for_timeout(800);page.tap('#open');page.wait_for_function("v2.phase==='kerajaan' && getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'")
 for i in [2,3,4,5,6,7,8,9,0,1]:
  page.locator('nav a').nth(i).tap();page.wait_for_function(f'app.chapter==={i}',timeout=12000)
 page.locator('nav a').nth(9).tap();page.wait_for_function('production.chapter===9');page.tap('#celebrate');page.wait_for_timeout(1200)
 page.evaluate("()=>{for(let i=0;i<100;i++)launchFirework(innerWidth*.5,innerHeight*.25,'heart')}")
 assert page.evaluate('production.fxRockets.length<=12')
 page.wait_for_timeout(2500);assert page.evaluate('production.fxParticles.length<=650')
 assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
 print('Final nav, asset integrity, approved opening source, firework limits:',errors,flush=True)
 Path('qa/production/smoke-results.json').write_text(json.dumps({'errors':errors,'ten_navigation_links':True,'protected_assets':18,'approved_opening_source':'unchanged','rocket_cap':12,'particle_cap':650},indent=2))
 b.close()
