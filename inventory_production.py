from pathlib import Path
import json,hashlib
root=Path('assets');new=list((root/'production').glob('*.webp'))+list((root/'environments').glob('0[3-9]-*.webp'))+list((root/'environments').glob('10-*.webp'))
new=sorted(set(new));entries=[]
for p in new:
 entries.append({'file':p.as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(root/'production/inventory.json').write_text(json.dumps(entries,indent=2))
old=[p for p in root.rglob('*') if p.is_file() and p.suffix in ['.jpeg','.mp3','.webp'] and p not in new]
protected=[{'file':p.as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(old)]
Path('qa/production/protected-assets.json').write_text(json.dumps(protected,indent=2))
sources=json.loads((root/'production/sources.json').read_text())
lines=['# Inventaris aset produksi — Bab 03–10','','Dibuat dengan **built-in image_gen**, mengikuti alur aset Bab 01–02 yang disetujui. Tidak ada foto pribadi yang digunakan sebagai input generasi. Versi malam memakai gambar istana Bab 02 sebagai referensi arsitektur; file aslinya tidak ditulis ulang. Tidak menggunakan hotlink atau gambar stok pihak ketiga.','','## File lokal','','| File | Ukuran |','| --- | --- |']
for e in entries:lines.append(f"| `{e['file']}` | {round(e['bytes']/1024)} KiB |")
lines+=['',f"Total: {len(entries)} WebP, {sum(e['bytes'] for e in entries)/1024/1024:.2f} MiB. Gambar lingkungan memiliki versi responsif; tidak semuanya diunduh sekaligus. Petal, pupil lampu, kunci kristal, jejak bintang, dan kembang api merupakan kode interaktif, bukan video.",'','## Lapisan dan keadaan','','- Lingkungan 03–10: plate sinematik terpisah dari objek utama.','- Bunga: enam spesies, masing-masing aset kuncup dan mekar, digunakan sebagai dua belas variasi warna, ukuran, dan kemiringan.','- Mesin capit: kabinet, lapisan penutup konsol, kabel, kepala dan tiga jari, enam hadiah, serta kontrol memiliki lapisan terpisah. Pilihan hadiah berdasarkan jarak koordinat x dan kedalaman z.','- Ramuan: enam siluet kaca, badan dan tutup dipisah melalui clip mask; setiap botol memakai warna dan partikel berbeda.','- Peti: badan dan tutup bertekstur dipisah melalui clip mask, dengan interior bercahaya dan kunci SVG mandiri.','- Surat: tekstur kertas, panel lipatan, pita/segel, dan seluruh teks HTML terpisah.','- Finale: perubahan malam mempertahankan identitas istana; roket dan ledakan dianimasikan langsung di Canvas.','','## Sumber dan prompt generasi lengkap','','PNG sumber generasi dicatat pada `sources.json`; file WebP final dalam proyek dapat dipakai tanpa ketergantungan terhadap direktori cache tersebut. Optimasi menggunakan WebP dan pembagian sprite atlas tiga kolom × dua baris, mempertahankan alpha.']
for item in sources:lines+=['',f"### {item['key']}",'',item['prompt']]
lines+=['','## Aset yang dipertahankan','','Foto `assets/ainaya-01.jpeg` sampai `assets/ainaya-08.jpeg` dan `assets/photograph.mp3` tetap asli. Semua aset visual Bab 01–02 yang disetujui juga tetap pada file semula. Daftar hash perlindungan disimpan pada `qa/production/protected-assets.json`.','','## Batas teknis','','Lingkungan memakai matte painting dengan gerak 2.5D. Objek bertekstur memakai komposit lapisan dan transformasi CSS 3D, bukan model 3D yang dapat dilihat bebas dari semua sudut. Gerakan, pengambilan hadiah, pengisian energi, koneksi bintang, dan kembang api tetap dihitung langsung oleh JavaScript. Tidak ada rekaman video yang menggantikan interaksi.']
(root/'PRODUCTION-ASSETS.md').write_text('\n'.join(lines),encoding='utf-8')
p=Path('index.html');s=p.read_text(encoding='utf-8');s=s.replace("if(P.chapter!==9)return;const startX=","if(P.chapter!==9||rockets.length>=(innerWidth<700?12:24))return;const startX=")
s=s.replace("const count=innerWidth<700?64:110;for(let i=0;i<count;i++)", "const count=innerWidth<700?64:110,limit=innerWidth<700?650:1400;for(let i=0;i<count&&particles.length<limit;i++)")
p.write_text(s,encoding='utf-8')
print(len(entries),'new WebP files;',round(sum(e['bytes'] for e in entries)/1024/1024,2),'MiB;',len(protected),'protected assets')
