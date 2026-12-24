# Run from the project root.
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,re
original=Path('index.v1-backup.html').read_text(encoding='utf-8');current=Path('index.html').read_text(encoding='utf-8')
assert original[original.index('const captions='):original.index('const stage=')]==current[current.index('const captions='):current.index('const stage=')]
start='{const e=scene(3';end='kingdom(scene(9,mobile?15:12.5),true);'
assert original[original.index(start):original.index(end)+len(end)]==current[current.index(start):current.index(end)+len(end)]
results={'V1_messages_and_3D_chapters_03_10':'source-identical'}
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
 for mode in ['normal','reduced','no-webgl']:
  c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce' if mode=='reduced' else 'no-preference')
  if mode=='no-webgl':c.add_init_script("const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(t.includes('webgl'))return null;return get.call(this,t,...a)}")
  page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady');page.wait_for_timeout(1300)
  page.tap('#open');page.wait_for_function("v2.phase==='kerajaan' && !document.body.classList.contains('lock')",timeout=30000)
  if mode!='reduced':page.wait_for_function("getComputedStyle(document.querySelector('.v2-portal')).visibility==='hidden'",timeout=30000)
  page.wait_for_function('music.currentTime>0 && music.volume>.35',timeout=20000)
  page.tap('#music');assert page.evaluate('music.muted');page.tap('#music');assert not page.evaluate('music.muted')
  assert page.evaluate('document.querySelector("#c2").getBoundingClientRect().top')<10
  page.evaluate("if(lenis)lenis.scrollTo(document.querySelector('#c10'),{immediate:true,force:true});else document.querySelector('#c10').scrollIntoView({behavior:'instant'})")
  page.click('#read');page.wait_for_function('app.chapter===8',timeout=15000)
  page.evaluate("if(lenis)lenis.scrollTo(document.querySelector('#c10'),{immediate:true,force:true});else document.querySelector('#c10').scrollIntoView({behavior:'instant'})")
  page.click('#replay');page.wait_for_function('!app.opened && document.body.classList.contains("lock")',timeout=15000)
  assert not page.locator('#open').is_disabled()
  if mode=='no-webgl':assert page.evaluate('!app.webgl')
  results[mode]={'errors':errors,'opening':'completed naturally','audio':'playback/mute/volume checked','return_letter':'passed','replay':'passed','webgl':page.evaluate('app.webgl')}
  print(mode,results[mode],flush=True);c.close()
 b.close()
Path('qa/v2/functional.json').write_text(json.dumps(results,indent=2))
