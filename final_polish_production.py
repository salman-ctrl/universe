from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8')
# Dispose only ScrollTriggers whose V1 elements were removed; approved V2 functions are untouched.
needle="if(window.gsap&&window.ScrollTrigger&&!reduced){$$('.production-chapter:not(#c9) .p3-bg')"
s=s.replace(needle,"if(window.ScrollTrigger)ScrollTrigger.getAll().forEach(t=>{if(t.trigger&&!t.trigger.isConnected)t.kill()});\n"+needle)
# Keep the skip control near the paper instead of beneath all eight paragraphs.
needle="const photoFocus=document.createElement('div');"
s=s.replace(needle,"$('.personal-letter').before($('.letter-tools-bottom'));\n"+needle,1)
s=s.replace("window.ScrollTrigger?.refresh();lenis?.resize?.()", "requestAnimationFrame(()=>{lenis?.resize?.();window.ScrollTrigger?.refresh();let target=$('.personal-letter'),position=0;while(target){position+=target.offsetTop;target=target.offsetParent}if(lenis)lenis.scrollTo(position-85,{immediate:reduced,force:true,duration:.85});else window.scrollTo({top:position-85,behavior:reduced?'instant':'smooth'})})")
s=s.replace("P.letterComplete=true;$('#skipPersonalLetter').hidden=true;return", "P.letterComplete=true;$('#c9').classList.add('letter-complete');$('#skipPersonalLetter').hidden=true;return")
s=s.replace("P.letterComplete=true;$$('.personal-letter p')", "P.letterComplete=true;$('#c9').classList.add('letter-complete');$$('.personal-letter p')")
s=s.replace("$('#c9').classList.remove('letter-open')", "$('#c9').classList.remove('letter-open','letter-complete')")
old='<div class="final-portrait"><img src="${photoSrc(0)}" alt="Ainaya Salsabila Marwah"></div>'
new='<div class="final-portrait"><img class="portrait-photo" src="${photoSrc(0)}" alt="Ainaya Salsabila Marwah">${objectImage(\'ornate-frame\',\'portrait-gilt\')}</div>'
assert old in s;s=s.replace(old,new,1)
css='''
.letter-open .letter-tools-bottom{position:sticky;top:74px;z-index:9;width:max-content;max-width:100%;min-height:44px;margin:20px auto 15px;background:#fff0e3e6;border-radius:24px;backdrop-filter:blur(6px)}.letter-complete .letter-tools-bottom{visibility:hidden;pointer-events:none}#c7 .cosmic-heading:before{content:'';position:absolute;inset:-20px -35px;background:radial-gradient(ellipse,#7b4f9a66,transparent 75%);z-index:-1;pointer-events:none}.cosmic-message{text-shadow:0 1px 12px #834f93,0 1px 4px #7c4d8d}#nameStars circle{filter:drop-shadow(0 0 2px #9a5cab)}.final-romance:before{content:'';position:absolute;inset:-25px -35px;background:radial-gradient(ellipse,#70527b88,transparent 75%);z-index:-1;pointer-events:none}.final-romance blockquote{text-shadow:0 2px 12px #512d61,0 0 25px #7e548688}.final-portrait{padding:0;border:0;background:transparent;box-shadow:none;aspect-ratio:1.85;filter:drop-shadow(0 16px 25px #40224455)}.final-portrait .portrait-photo{position:absolute;inset:10% 12%;width:76%;height:80%;object-fit:contain;z-index:1}.final-portrait .portrait-gilt{position:absolute;inset:0;width:100%;height:100%;object-fit:fill;z-index:2}
'''
s=s.replace('</style>',css+'</style>',1);p.write_text(s,encoding='utf-8')
