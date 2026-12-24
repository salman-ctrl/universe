# Run from the project root.
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True)
 page=b.new_page(viewport={'width':844,'height':390},reduced_motion='reduce');page.goto('http://localhost:8000',wait_until='networkidle');page.wait_for_function('v2.assetsReady');page.wait_for_timeout(800)
 r=page.locator('#open').bounding_box();assert r['y']>=0 and r['y']+r['height']<=390
 assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
 page.screenshot(path='qa/v2/844-landscape.png');page.click('#open');page.wait_for_function("v2.phase==='kerajaan'")
 print('Landscape 844x390: visible invitation button, no overflow, opening passed')
 b.close()
