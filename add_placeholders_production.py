from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8');more=Path('placeholders_production.tmp').read_text()
needle='renderRig();\n\n</script>'
assert needle in s
s=s.replace(needle,more+'\n'+needle,1)
css='''.photo-missing:after{content:'Ainaya ♡';position:absolute;inset:12%;display:grid;place-content:center;background:radial-gradient(ellipse,#ffe1ec,#efbbd3);color:#93516e;font:italic 27px Cormorant Garamond;z-index:0}'''
s=s.replace('</style>',css+'</style>',1);p.write_text(s,encoding='utf-8')
