# Aset visual V2 — Bab 01 dan 02

Semua aset baru dibuat khusus dengan **built-in image_gen**, bukan diunduh dari situs stok. Tidak memakai foto pribadi sebagai input. Tidak ada hotlink gambar, watermark, atau aset pihak ketiga yang perlu atribusi. Semua sumber PNG asli tetap disimpan di direktori hasil imagegen; versi WebP teroptimasi berada di proyek ini. Konversi WebP mempertahankan alpha foreground. Aset foto Ainaya dan MP3 asli tidak disentuh.

| File lokal | Kegunaan | Ukuran maksimum |
| --- | --- | --- |
| `environments/01-invitation.webp` | Plate lingkungan taman pembuka | 1536 px |
| `environments/01-invitation-mobile.webp` | Varian unduhan mobile; framing melalui CSS | 1280 px |
| `environments/02-enchanted-kingdom.webp` | Plate istana, tebing, air terjun, jembatan, langit | 1536 px |
| `environments/02-enchanted-kingdom-mobile.webp` | Varian unduhan mobile; framing melalui CSS | 1280 px |
| `objects/luxury-envelope.webp` | Amplop bertekstur, dipisah menjadi lapisan penutup dan badan menggunakan CSS mask | 1200 px |
| `objects/satin-heart-seal.webp` | Pita dan segel, dipisah menjadi tiga lapisan animasi menggunakan CSS mask | 950 px |
| `foregrounds/cherry-blossom.webp` | Cabang sakura alpha, digunakan kiri dan kanan dengan transformasi | 1100 px |
| `foregrounds/fantasy-clouds.webp` | Awan alpha, lapisan dekat dan jauh | 1100 px |
| `foregrounds/rose-petal-vortex.webp` | Vortex kelopak dan benang cahaya emas alpha untuk transisi portal | 1200 px |

Kelopak, mutiara kecil, kupu-kupu, debu emas, cahaya shader dan portal dibuat dalam kode di `index.html`. Tidak dibutuhkan file `rose-petals.webp` atau `luxury-paper.webp` terpisah: tekstur kertas sudah berada pada gambar amplop, sementara kelopak kecil dibuat dengan CSS. Tidak ada aset wajib yang masih menunggu.

## Prompt set yang digunakan

### 01 — Lingkungan undangan

Use case: stylized-concept. Create a production cinematic environment plate for an immersive luxury romantic fantasy website, landscape 3:2 high resolution. NO TEXT, NO UI, NO letters, NO people, NO envelope. A breathtaking pearl pink and rose fantasy garden above clouds, luminous champagne sunrise spilling from the upper right, towering cherry blossom branches framing both upper corners, dense luxuriant pink roses and delicate blossoms along bottom corners, carved ivory balustrade lightly visible at bottom, soft pink silk ribbon weaving in a corner, opalescent pearls nestled in flowers. Center area contains soft detailed luminous pink mist and atmospheric depth with room for an interactive gift to be composited. Sophisticated photoreal cinematic matte painting, real fine floral detail, warm volumetric light, shallow foreground bokeh, luminous blush pink dominant everywhere with lavender distant hills, soft yet richly dimensional. Not dark burgundy. Not a flat illustration, not a toy scene. Fill entire frame with immersive scenery. No watermarks.

### 02 — Kerajaan

Use case: stylized-concept. Production cinematic fantasy environment matte painting, landscape 3:2, ultra detailed. A monumental majestic rose pink princess palace with hundreds of windows and intricate champagne golden architectural details, French fairytale gothic arches and graceful slender tall spires, built into a vast mountainous floating cliff covered in lush pink cherry blossom forests. Monumental architecture, not miniature or toy. Palace dominates center-right and reaches high into sky, magnificent scale seen from a low approaching aerial camera. Grand magical arched bridge approaching from lower left foreground, multiple distant floating mountain islands, immense waterfalls descending from the castle cliff into luminous clouds. Atmospheric mountains and pink peach champagne sunrise on left, beautiful lavender and cotton candy sky, lush cherry trees foreground edges. Full frame fantasy film realism, luxurious romantic enchanted kingdom, dramatic depth with multiple distances and detailed architectural craftsmanship. Main castle centered at 58 percent horizontal, allowing a little unobstructed soft sky at upper left for small live interface. Pink dominates entire palette. Warm gold sunrise volumetric lighting, cloud ocean, cinematic natural shadows, no dark burgundy, no text, no UI, no people, no watermark, no circular platform.

### 03 — Amplop

Use case: product-mockup. Single isolated luxurious blush pink invitation envelope, back side facing camera, perfectly straight front elevation, centered horizontally, landscape 3:2 composition. Genuine transparent background. Envelope rectangular width 90 percent of image, height 65 percent, corners minimally rounded, fine handmade cotton paper fibers, exquisite delicate embossed rose floral filigree around the outer edges and corners, fine champagne gold foil double border. Closed triangular pointed flap from top corners down to central lower point, very realistic layered paper folds, soft pink highlights and ambient occlusion. Fine gold foil along flap triangular edge. No seal, no ribbon, no text, no monogram, no objects around it, no hands. Leave flap center clear for a separate wax seal. Beautiful expensive bespoke handmade stationery photographed in warm champagne studio light. Rich tactile material detail, fine craft, soft realistic dimensional edges, not plastic, not low-poly, not a simple vector. Transparent background required. No watermark.

### 04 — Pita dan segel

Use case: product-mockup. Isolated romantic gift decoration on genuine transparent background, front view. A beautiful small champagne gold heart shaped wax seal with detailed irregular wax edges and embossed tiny rose relief in center, sitting at the knot of a luxurious rose pink satin ribbon bow. Two graceful soft satin loops extend horizontally left and right from seal, long delicate ribbon tails curl down and outward. Ultra realistic macro luxury product photography, fabric weave, subtle silk highlights, fine detailed molded golden wax. Wide horizontal balanced composition. Entire object visible, no envelope, no box, no background, no text, no watermark. Object centered fills 85 percent of image, real alpha transparency.

### 05 — Cabang sakura

Use case: stylized-concept. Isolated cinematic cherry blossom foreground branch on genuine transparent background. A graceful curving woody branch entering from the upper left corner stretching diagonally toward lower right, lush clusters of extremely detailed pale pink and rose pink sakura flowers, translucent delicate petals, golden stamens, sparse tiny leaves and a few loose floating petals. Asymmetric organic arrangement that can frame the upper left edge of a fantasy film shot without obstructing center. Photoreal luxury fantasy, warm champagne rim lighting through petals, beautiful soft depth of field only at far edges. Branch fills frame diagonal, no vase, no ground, no other background, no text, no watermark. Actual alpha transparency.

### 06 — Awan

Use case: stylized-concept. A wide horizontal bank of luminous cotton candy clouds, fluffy photoreal volumetric billowing clouds in pearl pink and champagne ivory tones. Single isolated cloud formation with wispy translucent edges fading to actual alpha transparency, genuine transparent background everywhere around the clouds. Beautiful warm golden sunlight coming from upper left, pink shadow detail, fantasy film quality, rich dimensional soft cloud texture. Cloud occupies bottom two thirds of wide landscape image with irregular silhouette. No sky background, no objects, no text, no watermark.

## Batas pendekatan

Istana dan lembah adalah cinematic matte painting, dengan gerakan kamera 2.5D, bukan model istana yang dapat dikelilingi bebas. Air terjun memiliki gerakan shimmer ber-mask di atas plate; bukan simulasi fluida. Amplop adalah komposit gambar bertekstur dengan lipatan CSS 3D yang terpisah. Three.js menambahkan shader cahaya dan partikel melalui renderer bersama; tampilan utama tetap tersedia tanpa WebGL.

### 07 — Vortex portal

Use case: stylized-concept. A cinematic magical portal vortex foreground overlay on genuine transparent background, wide landscape 3:2. An exquisite swirling oval wreath made of hundreds of realistic rose pink petals, delicate cherry blossoms, fine champagne gold dust trails and luminous soft gold threads of magic. Oval centered; center must be completely empty alpha transparent so a fantasy kingdom can be composited through it. Irregular organic swirling strands and scattered detailed petals occupy outer perimeter, soft glowing gold edges and pink highlights, rich dimensional depth, realistic translucent petals, beautiful photographic fantasy-film visual effects, warm romantic magic, not neon, not a hard solid geometric circle, not a flat drawing. The entire wreath must fit in frame with a little margin. No text, no people, no background, no black rectangle, no watermark. Actual transparent alpha.
