from pathlib import Path
import re
p=Path('index.html');s=p.read_text(encoding='utf-8')
css=Path('production-style.tmp').read_text(encoding='utf-8')
js=Path('production-script.tmp').read_text(encoding='utf-8')
js=js.replace('class="crystal-lock hold"','class="crystal-lock"').replace("$$('[data-p3-srcset]',section).forEach(()=>{});",'')
css+='''\n.machine-console-mask{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;clip-path:inset(55% 0 29%);z-index:10;pointer-events:none}.production-chapter .missing-object:after{content:attr(data-missing-label);position:absolute;inset:10%;display:grid;place-content:center;text-align:center;font:italic 16px Cormorant Garamond;background:radial-gradient(ellipse,#ffe5ed,#edb1d0);border:1px solid #f5d89a66;border-radius:40%;color:#864867}#c10.production-chapter .stage{height:100%;max-width:none}#c9 .letter-opening-tools .p3-hint{transition:opacity .5s}.letter-open .letter-opening-tools{display:none}\n'''
s=s.replace('</style>',css+'\n</style>',1)
s=s.replace('<script type="module">','<script id="production-chapters">\n'+js+'\n</script>\n<script type="module">',1)
# Only retire the old primitive models for chapters being redesigned.
start=s.index('{const e=scene(3,10,.5)');end=s.index('kingdom(scene(9,mobile?15:12.5),true);',start)+len('kingdom(scene(9,mobile?15:12.5),true);')
s=s[:start]+s[end:]
needle='const ray=new T.Raycaster,mouse=new T.Vector2;'
effects='''
for(let index=2;index<=9;index++){const e=scene(index,9,0);e.s.fog=null;e.g.clear();e.s.traverse(o=>{if(o.isPoints){o.material.opacity=index===6||index===9?.65:index===8?0:.12;o.material.size=index===6?.035:.025}});const material=new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{time:{value:0},energy:{value:.05},seed:{value:index}},vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 vUv;uniform float time;uniform float energy;uniform float seed;void main(){vec2 p=vUv-vec2(.7+sin(seed)*.15,.9);float angle=atan(p.x,p.y);float ray=pow(max(0.,sin(angle*14.+sin(time*.12)*.12)),14.);float glow=exp(-length(p)*2.4);float alpha=ray*glow*(.025+energy*.07);gl_FragColor=vec4(1.,.83,.7,alpha);}`});if(index!==8)e.s.add(new T.Mesh(new T.PlaneGeometry(2,2),material));e.animate=t=>{material.uniforms.time.value=t;material.uniforms.energy.value=index===3?production.flowers.size/12:index===5?(production.potion===null?.05:1):index===7?production.charge:index===9?(production.celebrated?1:.1):.1}}
'''
s=s.replace(needle,effects+'\n'+needle,1)
s=s.replace('function burst(n=70){','function burst(n=70){if(window.production&&app.chapter>=2)return;',1)
s=s.replace('function emit(x,y){if(reduced)return;','function emit(x,y){if((window.production&&app.chapter>=2)||reduced)return;',1)
s=s.replace('requestAnimationFrame(function animate(t){requestAnimationFrame(animate);','requestAnimationFrame(function animate(t){requestAnimationFrame(animate);if(window.production&&app.chapter>=2)return;',1)
s=s.replace("document.addEventListener('keydown',e=>{if(app.chapter!==4", "document.addEventListener('keydown',e=>{if(window.production&&app.chapter>=2)return;if(app.chapter!==4",1)
s=s.replace('function reveal(){if(letterStarted)return;', 'function reveal(){if(window.production)return;if(letterStarted)return;',1)
p.write_text(s,encoding='utf-8');print('Production built',len(s),'characters')
