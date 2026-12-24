from pathlib import Path
from PIL import Image
import json
root=Path('assets/production'); items=json.loads((root/'sources.json').read_text())
inventory=[]
for item in items:
 key=item['key'];im=Image.open(item['source'])
 if key[:2].isdigit():
  out=Path('assets/environments')/(key+'.webp');im.thumbnail((1536,1536));im.save(out,quality=87,method=6)
  im.thumbnail((1280,1280));im.save(out.with_name(key+'-mobile.webp'),quality=84,method=6);inventory.append(str(out))
 elif key in ['flowers-open','flowers-buds','prize-sheet','potion-sheet']:
  for i in range(6):
   w,h=im.size;cell=im.crop((i%3*w//3,i//3*h//2,(i%3+1)*w//3,(i//3+1)*h//2));cell.thumbnail((430,430))
   prefix={'prize-sheet':'prize','potion-sheet':'potion'}.get(key,key)
   out=root/(prefix+'-'+str(i+1)+'.webp');cell.save(out,quality=87,method=6);inventory.append(str(out))
 else:
  im.thumbnail((1100,1300));out=root/(key+'.webp');im.save(out,quality=88,method=6);inventory.append(str(out))
 print(key,im.size,im.mode,flush=True)
(root/'inventory.json').write_text(json.dumps([{'file':p,'bytes':Path(p).stat().st_size} for p in inventory],indent=2))
print('Saved',len(inventory),'files')
