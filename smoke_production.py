from pathlib import Path
p=Path('index.html');s=p.read_text(encoding='utf-8');s=s.replace('g.gain.value=.025;s.connect(f)',"g.gain.value=.025*(window.production?.active?(music?.volume??0):1);s.connect(f)",1);p.write_text(s,encoding='utf-8')
