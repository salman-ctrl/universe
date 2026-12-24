from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8')
s=s.replace('--wave:${i*.13}s','--wave:${i*.13}s;--flowerHue:${i<6?i*2:(i-6)*3-20}deg;--flowerScale:${[1,.96,1.06,.94,1.04,.98,.9,1.08,.97,1.02,.93,1.1][i]}')
needle="${objectImage('claw-head','claw-head claw-finger claw-right')}</div>"
s=s.replace(needle,"${objectImage('claw-head','claw-head claw-finger claw-right')}${objectImage('claw-head','claw-head claw-finger claw-center')}</div>",1)
css='''.garden-field .magic-flower{filter:drop-shadow(0 9px 7px #86587244) hue-rotate(var(--flowerHue,0deg));scale:var(--flowerScale,1)}.claw-center{clip-path:polygon(44% 40%,56% 40%,56% 100%,44% 100%);transform-origin:50% 45%}.claw-rig.closed .claw-center{transform:scaleY(.82)}'''
s=s.replace('</style>',css+'</style>',1);p.write_text(s,encoding='utf-8')
