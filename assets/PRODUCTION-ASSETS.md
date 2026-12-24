# Inventaris aset produksi — Bab 03–10

Dibuat dengan **built-in image_gen**, mengikuti alur aset Bab 01–02 yang disetujui. Tidak ada foto pribadi yang digunakan sebagai input generasi. Versi malam memakai gambar istana Bab 02 sebagai referensi arsitektur; file aslinya tidak ditulis ulang. Tidak menggunakan hotlink atau gambar stok pihak ketiga.

## File lokal

| File | Ukuran |
| --- | --- |
| `assets/environments/03-portrait-garden-mobile.webp` | 262 KiB |
| `assets/environments/03-portrait-garden.webp` | 411 KiB |
| `assets/environments/04-magical-flower-garden-mobile.webp` | 345 KiB |
| `assets/environments/04-magical-flower-garden.webp` | 558 KiB |
| `assets/environments/05-pink-arcade-mobile.webp` | 153 KiB |
| `assets/environments/05-pink-arcade.webp` | 245 KiB |
| `assets/environments/06-potion-room-mobile.webp` | 250 KiB |
| `assets/environments/06-potion-room.webp` | 386 KiB |
| `assets/environments/07-celestial-universe-mobile.webp` | 131 KiB |
| `assets/environments/07-celestial-universe.webp` | 215 KiB |
| `assets/environments/08-treasure-chamber-mobile.webp` | 223 KiB |
| `assets/environments/08-treasure-chamber.webp` | 371 KiB |
| `assets/environments/09-romantic-letter-mobile.webp` | 114 KiB |
| `assets/environments/09-romantic-letter.webp` | 175 KiB |
| `assets/environments/10-kingdom-night-mobile.webp` | 255 KiB |
| `assets/environments/10-kingdom-night.webp` | 401 KiB |
| `assets/production/claw-cabinet.webp` | 162 KiB |
| `assets/production/claw-head.webp` | 123 KiB |
| `assets/production/flowers-buds-1.webp` | 37 KiB |
| `assets/production/flowers-buds-2.webp` | 30 KiB |
| `assets/production/flowers-buds-3.webp` | 36 KiB |
| `assets/production/flowers-buds-4.webp` | 32 KiB |
| `assets/production/flowers-buds-5.webp` | 34 KiB |
| `assets/production/flowers-buds-6.webp` | 33 KiB |
| `assets/production/flowers-open-1.webp` | 56 KiB |
| `assets/production/flowers-open-2.webp` | 52 KiB |
| `assets/production/flowers-open-3.webp` | 59 KiB |
| `assets/production/flowers-open-4.webp` | 56 KiB |
| `assets/production/flowers-open-5.webp` | 62 KiB |
| `assets/production/flowers-open-6.webp` | 58 KiB |
| `assets/production/letter-paper.webp` | 255 KiB |
| `assets/production/ornate-frame.webp` | 278 KiB |
| `assets/production/potion-1.webp` | 60 KiB |
| `assets/production/potion-2.webp` | 56 KiB |
| `assets/production/potion-3.webp` | 48 KiB |
| `assets/production/potion-4.webp` | 55 KiB |
| `assets/production/potion-5.webp` | 65 KiB |
| `assets/production/potion-6.webp` | 58 KiB |
| `assets/production/prize-1.webp` | 71 KiB |
| `assets/production/prize-2.webp` | 81 KiB |
| `assets/production/prize-3.webp` | 69 KiB |
| `assets/production/prize-4.webp` | 63 KiB |
| `assets/production/prize-5.webp` | 65 KiB |
| `assets/production/prize-6.webp` | 69 KiB |
| `assets/production/treasure-chest.webp` | 270 KiB |

Total: 45 WebP, 6.73 MiB. Gambar lingkungan memiliki versi responsif; tidak semuanya diunduh sekaligus. Petal, pupil lampu, kunci kristal, jejak bintang, dan kembang api merupakan kode interaktif, bukan video.

## Lapisan dan keadaan

- Lingkungan 03–10: plate sinematik terpisah dari objek utama.
- Bunga: enam spesies, masing-masing aset kuncup dan mekar, digunakan sebagai dua belas variasi warna, ukuran, dan kemiringan.
- Mesin capit: kabinet, lapisan penutup konsol, kabel, kepala dan tiga jari, enam hadiah, serta kontrol memiliki lapisan terpisah. Pilihan hadiah berdasarkan jarak koordinat x dan kedalaman z.
- Ramuan: enam siluet kaca, badan dan tutup dipisah melalui clip mask; setiap botol memakai warna dan partikel berbeda.
- Peti: badan dan tutup bertekstur dipisah melalui clip mask, dengan interior bercahaya dan kunci SVG mandiri.
- Surat: tekstur kertas, panel lipatan, pita/segel, dan seluruh teks HTML terpisah.
- Finale: perubahan malam mempertahankan identitas istana; roket dan ledakan dianimasikan langsung di Canvas.

## Sumber dan prompt generasi lengkap

PNG sumber generasi dicatat pada `sources.json`; file WebP final dalam proyek dapat dipakai tanpa ketergantungan terhadap direktori cache tersebut. Optimasi menggunakan WebP dan pembagian sprite atlas tiga kolom × dua baris, mempertahankan alpha.

### 03-portrait-garden

Use case: stylized-concept. Cinematic environment plate, landscape 3:2, highly detailed photoreal fantasy-film matte painting. A magnificent royal pink garden portrait gallery at golden sunset, graceful champagne gold architectural arches receding into depth, blush pink marble colonnade and garden walkway, luxuriant pink roses, sakura trees and hanging pearls and fairy lights, draped pink satin ribbon overhead. Rich pearl pink, rose pink, champagne light, lavender distance. Beautiful foreground flowers on lower corners, atmospheric clouds, sunlit dimensional surfaces. Keep central gallery walkway visually open for independently composited live photographs in frames; DO NOT include any paintings, portraits, frames, people, letters, text, UI, watermarks. Immersive full-frame environment, not miniature, no burgundy, no flat low-poly shapes. Match a luxurious pink enchanted princess kingdom.

### 04-magical-flower-garden

Use case: stylized-concept. Cinematic full-screen magical botanical garden environment, landscape 3:2 ultra detailed realistic fantasy-film matte painting. Monumental lush rose garden in pearl pink, cotton candy, rose pink and lavender with a glowing pale stone path winding toward an ornate golden conservatory in distance, arching cherry blossom trees, crystal flower clusters near garden edges, deep layers of fine foliage, low soft pink mist and golden sunbeams. Large lush foreground rose leaves and flowers at far left and right. Central lower garden beds leave gently lit mossy open spaces for twelve independent interactive flower sprites. No main hero flower in the middle, no circular platform, no toy miniature. Rich environmental depth, romantic warm sunlight, magical luminous garden, no dark burgundy. No people, no text, no buttons, no watermark.

### 05-pink-arcade

Use case: stylized-concept. Luxurious candy pink fantasy arcade interior, cinematic landscape 3:2 photoreal film environment. Rounded rose pink architecture, polished reflective pink marble floor, elegant warm heart-shaped neon lights with subtle bloom, gold and chrome inlays, star decorations, distant plush toy shelves on side walls, glowing pearl glass ceiling. The middle/right foreground is an empty clean softly lit floor area to composite a large independently interactive claw machine. No claw machine in the central area, no hanging claw, no readable signs, no text, no UI, no people. Rich sophisticated feminine playful interior, not childish cheap cartoon, no low poly, pink dominates with lavender shadows, golden warm atmospheric illumination.

### 06-potion-room

Use case: stylized-concept. Luxurious magical apothecary interior, cinematic landscape 3:2 photoreal fantasy film matte painting. Pink and lavender royal room with ornate champagne gold and dark rose wood shelves curving into depth, magical books and distant decorative glassware at outer edges, hanging lavender crystals, glowing rose gold lanterns, tiny roses, high arched windows and soft warm sunset shafts. Two spacious clear display ledges across the lower middle at 55 and 78 percent height for six separate interactive potion bottle assets; keep these foreground shelves empty. Rich material detail, iridescent reflections, intricate joinery, romantic enchanted luxury, bright pink and warm lavender atmosphere, no burgundy plain background, no people, no text, no UI, no main hero bottles permanently baked into the central foreground.

### 07-celestial-universe

Use case: stylized-concept. Breathtaking cinematic celestial universe environment, landscape 3:2 high-detail fantasy film matte painting. Rich luminous pink and lavender nebula with dimensional wisps and layered cotton candy cosmic clouds, a magnificent opalescent moon on upper right with delicate craters and rose rimlight, distant small ringed planet upper left, thousands of fine convincing points of starlight, deep lavender and rose gradients, glowing gold cosmic dust. Keep middle open for a live heart constellation overlay. Immense cosmic depth, elegant romantic astronomy fantasy, no empty flat dark background, pink dominates, no burgundy, no humans, no names, no letters, no preconnected heart constellation, no UI, no text, no watermarks.

### 08-treasure-chamber

Use case: stylized-concept. Enchanted rose gold royal treasure chamber environment, landscape 3:2 cinematic photoreal fantasy film. Elegant ivory pink vaulted palace architecture with ornate golden engravings and tall arched windows, large pink quartz crystals on side plinths, cascades of pearls and pink roses at foreground corners, rich pink satin draped across lower floor, golden warm light shafts and atmospheric magical dust. The central lower floor is clear for an independently animated large treasure chest; do NOT put a treasure chest or main heart lock in the scene. Luxurious feminine pink fantasy, intricate realistic material craftsmanship and deep environmental layers, full frame, no dark burgundy, no people, no text, no UI, no watermark.

### 09-romantic-letter

Use case: stylized-concept. A quiet intimate romantic writing alcove environment, landscape 3:2, premium cinematic realistic still life. Soft ivory and blush pink dominate, warm natural candlelight, folded pink satin fabric across a marble writing desk, roses and pearls at the outer edges, a golden quill at one side, elegant shallow window light and gentle natural shadows. The broad central desk is clear for an independently composited personal letter; no paper, letter, envelope or text in the central area. Beautiful tactile fabrics, detailed flowers, intimate sincere calm mood, softly layered depth, restrained light, not a busy fantasy explosion, no burgundy, no people, no text or watermarks.

### 10-kingdom-night

Use case: lighting-weather edit. Input image is the approved enchanted kingdom architecture reference. Create a matching NIGHT version of this exact same kingdom for a finale. Preserve the recognizable castle silhouette, tower arrangement, huge main gothic gate, gold ornament, bridge from lower left, floating islands, cliffs, waterfalls and cherry trees. Change lighting, sky and atmosphere only: luminous pink and lavender night sky with a large pearl moon in upper left, thousands of stars, warm gold illuminated windows, golden roof accents, softly glowing pink waterfalls, cloud sea catching moonlight, elegant rose pink and lavender shadows. Keep it luminous and majestic, not dark burgundy or black. No fireworks baked in (these will be animated), no text, no people, no UI, no watermark. Cinematic high detail fantasy-film matte painting.

### flowers-open

Use case: product-mockup. Production game sprite sheet on genuine alpha transparent background, exactly SIX separate full flowers arranged in THREE EQUAL COLUMNS and TWO EQUAL ROWS, no overlap between cells. Every flower centered in its own square cell and entirely inside cell with generous margins. Front slightly elevated view with short graceful stem and two leaves. Top row: lush rose pink rose, blush pink tulip, pale pink peony. Bottom row: delicate pink lily, lavender-pink translucent crystal flower, deep blossom pink dahlia. All blossoms fully open, exquisite realistic petals with golden stamens, cinematic photographic luxury fantasy quality, same warm champagne lighting and perspective, highly detailed materials, not low poly not flat vector. No vases, pots, labels, borders, text, background, watermark. Six individual objects only, transparent empty space between cells.

### flowers-buds

Use case: precise-object-edit. Input is a production sprite sheet of six flowers, arranged exactly THREE columns and TWO rows. Create a MATCHING CLOSED-BUD STATE sheet. Preserve exact canvas dimensions, grid, flower positions, stem lengths, leaves, species, colors, champagne lighting, realistic style and genuine alpha transparent background. Change only the blossoms: fold petals inward into delicate partially closed buds for each of the same six flowers. Top row rose, tulip, peony; bottom row lily, lavender crystal flower, pink dahlia. Each blossom should be closed but still recognizable and beautiful; do not move objects or add labels. Same empty transparent margins and alpha between cells. No text, no watermark.

### prize-sheet

Use case: product-mockup. Production game sprite sheet, exactly SIX individual premium fantasy arcade prizes, genuine alpha transparent background, arranged precisely THREE EQUAL COLUMNS by TWO EQUAL ROWS with generous empty margins in every cell and no overlap. Each isolated object fills about 70 percent of its square cell. Top row: beautiful plush beige teddy bear with pink satin bow, ornate gold princess crown with pink jewels, soft rose pink heart cushion with satin edge. Bottom row: blush pink gift box with gold ribbon, opalescent gold star ornament, a small pink rose bouquet tied with satin. Front slightly elevated camera view, consistent lighting, highly realistic tactile plush satin gold surfaces, cinematic luxury quality. No words, no labels, no people, no background, no watermark.

### claw-cabinet

Use case: product-mockup. A premium large candy pink arcade claw machine CABINET ONLY isolated on genuine alpha transparent background, portrait 2:3 composition, straight symmetrical front elevation camera view, no perspective side angle. Rounded sculpted pink enamel body, gold and chrome inlays, ornate warm decorative lights, beautiful heart relief decoration on top with no words, realistic polished luxury materials. Tall empty glass enclosure occupying upper 65 percent, perfectly clear transparent center opening for separate movable claw and prizes, rear wall softly blush with barely visible pink reflections. A beautiful pink control console below glass with gold joystick on left and illuminated round pink grab button on right, prize delivery compartment centered on lower cabinet at 80 percent height. Feet visible, whole machine fits in frame, fills 85 percent of frame height. NO claw, NO cable, NO prizes inside enclosure, NO words, NO text, NO labels, NO people, no watermark. Realistic cinematic product photograph, not low poly, not basic boxes.

### claw-head

Use case: product-mockup. Single isolated detailed mechanical arcade claw head on genuine alpha transparent background, front view, centered, full object visible. Luxurious rose gold and polished chrome mechanism, cylindrical motor housing with tiny bolts and joint details above three elegant curved chrome grabbing fingers, fingers open and separated, soft warm pink reflected highlights. No cabinet, no toys, no long cable, no background, no text, no watermark. High quality realistic product photography of a small engineered object, convincing glossy metal and mechanical construction, beautiful soft champagne lighting. Entire claw occupies 75 percent of square frame with empty transparent margin.

### potion-sheet

Use case: product-mockup. Production sprite sheet of exactly SIX distinct magical potion bottles on genuine alpha transparent background arranged THREE EQUAL COLUMNS by TWO EQUAL ROWS, every object inside its square cell, no overlap, generous 10 percent margins. All viewed straight from front with consistent warm champagne studio lighting, exquisite realistic reflective crystal glass with softly glowing liquids and ornate removable golden or cork stoppers. Each stopper at upper 15 percent of its cell, bottle body between 23 and 85 percent, all bases at same height per row. Top row: heart shaped rose pink crystal bottle; lavender crescent moon shaped glass bottle; blue opal teardrop bottle. Bottom row: gold star shaped glass bottle; blush pink flower shaped glass bottle; ruby pink faceted luxury perfume bottle. Detailed iridescent glass, gems and filigree, distinct silhouettes. No labels, no words, no backgrounds or shadows outside objects, no people, no watermark.

### treasure-chest

Use case: product-mockup. Large luxurious closed royal treasure chest isolated on genuine alpha transparent background, wide 3:2 composition, front view with just slightly elevated camera so the curved lid is visible. Full object centered and fits in frame, fills 85 percent width. Blush pink velvet and polished pink enamel, intricate champagne gold floral engravings and corner guards, many fine pearl studs, curved barrel lid whose lower seam runs horizontally across image at 46 percent height. Elegant detailed gold hinges, warm gold light delicately leaking from the seam. Do NOT include a front lock or clasp in center: leave front center clear for a separate interactive crystal heart lock. No objects outside chest, no text, no people, no watermark. Photoreal cinematic luxury prop, fine realistic craft and tactile materials, not toy, not low poly.

### ornate-frame

Use case: product-mockup. Single exquisite ornate champagne gold portrait picture frame isolated on genuine alpha transparency, front straight view, rectangular portrait orientation. Entire INNER opening is completely empty transparent alpha; no painting, no paper, no background inside opening. Fine rococo rose and leaf filigree at corners, slim elegant gold rails, pearl inlays, a delicate floral crest at top. Beautiful dimensional gilt metal detail and subtle realistic highlights, luxurious feminine romantic aesthetic. The frame surrounds a simple rectangular opening occupying 76 percent width and 80 percent height, all edges visible with 5 percent outside margin. No text, no faces, no photographs, no watermark. Highly realistic product photography of a royal picture frame.

### letter-paper

Use case: product-mockup. Single blank elegant ivory blush writing paper sheet on genuine alpha transparent background, straight front view, portrait 3:4 proportion, all corners visible. Beautiful handmade cotton parchment fibers, softly worn fine gold edges, subtle floral embossed roses only at upper corners and bottom corners, faint fold lines dividing paper, large clean ivory center for live readable personal text. Realistic luxury stationery, warm natural candlelight highlights and natural soft shadows at paper edges, quiet romantic aesthetic. No writing, no letters, no text, no pen, no seal, no ribbon, no hands, no background, no watermark.

## Aset yang dipertahankan

Foto `assets/ainaya-01.jpeg` sampai `assets/ainaya-08.jpeg` dan `assets/photograph.mp3` tetap asli. Semua aset visual Bab 01–02 yang disetujui juga tetap pada file semula. Daftar hash perlindungan disimpan pada `qa/production/protected-assets.json`.

## Batas teknis

Lingkungan memakai matte painting dengan gerak 2.5D. Objek bertekstur memakai komposit lapisan dan transformasi CSS 3D, bukan model 3D yang dapat dilihat bebas dari semua sudut. Gerakan, pengambilan hadiah, pengisian energi, koneksi bintang, dan kembang api tetap dihitung langsung oleh JavaScript. Tidak ada rekaman video yang menggantikan interaksi.