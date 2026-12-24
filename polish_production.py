from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8')
needle="$('.focus-portrait').style.setProperty('--ratio',String(ratios[i]*.8/.76));"
s=s.replace(needle,needle+"const focusRatio=ratios[i]*.8/.76,focusWidth=Math.min(innerWidth*(innerWidth<700?.88:.48),innerWidth<700?400:600,innerHeight*(innerWidth<700?.54:.76)*focusRatio);$('.focus-portrait').style.width=focusWidth+'px';$('.focus-portrait').style.height=(focusWidth/focusRatio)+'px';")
css='''
.photo-focus{background:#f9d6e6b8;backdrop-filter:blur(9px)}.production-chapter .constellation-name{opacity:0!important}.machine-joystick{left:24.5%;top:50%}.chest-inside{top:42%;height:10%;border-radius:50%;background:radial-gradient(ellipse,#fff9c9,#f4c49d 55%,#ba8193);box-shadow:0 0 35px #fff0bf66}.treasure-open .chest-glow{background:radial-gradient(ellipse at 50% 43%,#fff7bed9,#ffe4b44d 24%,transparent 58%)}
'''
s=s.replace('</style>',css+'</style>',1);p.write_text(s,encoding='utf-8')
