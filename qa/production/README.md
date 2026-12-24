# Ainaya's Enchanted Universe — produksi Bab 03–10

Preview lokal: **http://localhost:8000**. Dari akar proyek jalankan `python -m http.server 8000` jika server belum aktif. Untuk hosting statis, aplikasi memakai `index.html` dan folder `assets`; tidak membutuhkan build, backend, atau API key.

## Status implementasi

Delapan bab telah didesain ulang dengan lingkungan sinematik original, objek bertekstur terpisah, Pointer Events, CSS 3D, GSAP/ScrollTrigger, shader Three.js pada renderer bersama, dan efek Canvas. Seluruh kode aplikasi tetap inline di `index.html`.

Backup versi yang disetujui: `index.approved-01-02-backup.html`. Backup V1 sebelumnya juga tetap tersedia. CSS pembuka yang disetujui dipertahankan sebagai prefix identik, dan blok JavaScript V2 Bab 01–02 dibandingkan langsung dengan backup dan identik. Aset pembuka tidak diregenerasi atau ditimpa. Data caption, dua belas pesan bunga, enam hadiah, enam ramuan, dan surat pribadi juga dibandingkan dengan sumber sebelumnya dan identik.

| Bab | Lingkungan dan objek | Interaksi utama |
| --- | --- | --- |
| 03 | Galeri taman kerajaan, bingkai emas berornamen | Drag/swipe delapan potret, tilt, fokus, caption unik, tutup fokus |
| 04 | Kebun botani penuh layar; enam spesies dalam dua belas variasi | Kuncup berubah menjadi bunga, kunjungi ulang pesan, counter, transformasi taman dan kupu-kupu saat lengkap |
| 05 | Arcade candy-pink; kabinet, kabel, kepala/jari capit, dan hadiah terpisah | Mouse, keyboard, tuas, dan sentuhan; pilihan hadiah berdasarkan jarak x/z; turun, menjepit, mengangkat, mengirim; enam koleksi dan pesan |
| 06 | Apotek pink-lavender; enam bentuk botol kaca berbeda | Botol maju dari rak, tutup terbuka, cahaya/partikel berbeda, baca pesan dalam ruangan, kembalikan ke rak |
| 07 | Nebula pink-lavender, bulan, planet, bintang | Drag atau tap berurutan; jejak energi, rasi hati, bintang membentuk AINAYA, meteor, pesan lengkap |
| 08 | Ruang harta rose-gold; peti bertekstur dan kunci kristal | Tahan atau ketuk; energi tersimpan saat dilepas; tutup terbuka, hati melayang, pesan harapan |
| 09 | Ruang menulis ivory-blush yang tenang | Buka segel/lipatan sendiri; surat asli muncul bertahap; tampilkan seluruh surat; hati interaktif |
| 10 | Versi malam dari istana Bab 02 | Rayakan dirimu; roket dan ledakan Canvas, pola hati/cincin/radial, klik langit, foto, nama dan pesan akhir, ulang dan kembali membaca |

## Screenshot aktual — sebelum interaksi

| Bab | 1440 × 900 | 390 × 844 | 375 × 812 |
| --- | --- | --- | --- |
| 01 — regresi pembuka | [Lihat](1440-01-approved.png) | [Lihat](390-01-approved.png) | [Lihat](375-01-approved.png) |
| 02 — regresi kerajaan | [Lihat](1440-02-approved.png) | [Lihat](390-02-approved.png) | [Lihat](375-02-approved.png) |
| 03 | [Lihat](1440-03-initial.png) | [Lihat](390-03-initial.png) | [Lihat](375-03-initial.png) |
| 04 | [Lihat](1440-04-initial.png) | [Lihat](390-04-initial.png) | [Lihat](375-04-initial.png) |
| 05 | [Lihat](1440-05-initial.png) | [Lihat](390-05-initial.png) | [Lihat](375-05-initial.png) |
| 06 | [Lihat](1440-06-initial.png) | [Lihat](390-06-initial.png) | [Lihat](375-06-initial.png) |
| 07 | [Lihat](1440-07-initial.png) | [Lihat](390-07-initial.png) | [Lihat](375-07-initial.png) |
| 08 | [Lihat](1440-08-initial.png) | [Lihat](390-08-initial.png) | [Lihat](375-08-initial.png) |
| 09 | [Lihat](1440-09-initial.png) | [Lihat](390-09-initial.png) | [Lihat](375-09-initial.png) |
| 10 | [Lihat](1440-10-initial.png) | [Lihat](390-10-initial.png) | [Lihat](375-10-initial.png) |

## Screenshot aktual — fokus dan keadaan selesai

| Bab | 1440 × 900 | 390 × 844 | 375 × 812 |
| --- | --- | --- | --- |
| 03 — potret difokuskan | [Lihat](1440-03-focused.png) | [Lihat](390-03-focused.png) | [Lihat](375-03-focused.png) |
| 04 — 12 bunga mekar | [Lihat](1440-04-complete.png) | [Lihat](390-04-complete.png) | [Lihat](375-04-complete.png) |
| 05 — enam hadiah dikoleksi | [Lihat](1440-05-complete.png) | [Lihat](390-05-complete.png) | [Lihat](375-05-complete.png) |
| 06 — botol terbuka | [Lihat](1440-06-selected.png) | [Lihat](390-06-selected.png) | [Lihat](375-06-selected.png) |
| 07 — rasi lengkap | [Lihat](1440-07-complete.png) | [Lihat](390-07-complete.png) | [Lihat](375-07-complete.png) |
| 08 — peti terbuka | [Lihat](1440-08-open.png) | [Lihat](390-08-open.png) | [Lihat](375-08-open.png) |
| 09 — posisi baca | [Lihat](1440-09-open.png) | [Lihat](390-09-open.png) | [Lihat](375-09-open.png) |
| 10 — perayaan | [Lihat](1440-10-celebration.png) | [Lihat](390-10-celebration.png) | [Lihat](375-10-celebration.png) |

Surat penuh: [desktop](1440-09-letter-full.png), [390](390-09-letter-full.png), [375](375-09-letter-full.png). Finale penuh: [390](390-10-celebration-full.png), [375](375-10-celebration-full.png). Foto hilang: [fallback](missing-photograph.png).

## Pengujian yang benar-benar dijalankan

Browser: Chrome melalui Playwright, desktop dan emulasi sentuh mobile. Pengujian WebGL memakai renderer software untuk kompatibilitas headless.

- Ketiga viewport memuat sepuluh bab, tanpa error JavaScript dan tanpa overflow horizontal.
- Pembukaan Bab 01 berjalan alami sampai portal selesai; Bab 02, navigasi, playback kontinu, mute/unmute dan slider volume diperiksa.
- Delapan potret dan seluruh caption dibandingkan; drag rail dan fokus/tutup dijalankan. Rasio gambar asli dipertahankan dengan frame yang menyesuaikan, tanpa bidang hitam.
- Semua dua belas bunga dipilih; setiap pesan dibandingkan dengan array sumber; counter dan kelas completion diverifikasi.
- Capit digerakkan dengan keyboard serta koordinat kaca. Keenam posisi hadiah dipilih satu per satu dan hasil `lastSelected` dibandingkan dengan hadiah terdekat yang diharapkan. Keenam pesan dan koleksi diperiksa.
- Semua enam botol membuka pesan yang berbeda, lalu kembali ke rak.
- Rasi diselesaikan dengan tapping desktop dan drag sentuh mobile menggunakan koordinat SVG yang dirender; seluruh dua belas koneksi dan nama selesai diperiksa.
- Peti diisi sebagian, dilepas, lalu diteruskan; energi tidak berkurang. Alternatif ketukan juga diuji.
- Surat dibuka, reveal bertahap diamati, lalu skip dipakai. Semua delapan paragraf dibandingkan dengan array surat asli. Kamera baca terukur sekitar 85 px dari atas layar pada ketiga viewport.
- Finale mencatat roket yang diluncurkan, ledakan, dan ledakan hati; klik langit menambah roket. Screenshot menangkap efek Canvas aktual, bukan gambar kembang api statis atau confetti.
- Kembali ke surat dan replay diperiksa. Replay mengembalikan undangan ke keadaan tertutup dan mereset penemuan Bab 03–10, tanpa membuat instans musik baru.
- Uji sentuh langsung CDP menjalankan swipe galeri, drag capit, drag rasi, dan tahan kunci kristal. Selama drag capit, posisi scroll halaman tidak berubah.
- Reduced motion, WebGL yang sengaja dinonaktifkan, kehilangan/pemulihan konteks WebGL, aset baru yang diblokir, dan foto asli yang diblokir diuji tanpa error JavaScript.

Hasil mesin tersedia dalam `visual-results.json`, `functional-results.json`, `resilience-results.json`, `states-results.json`, dan `final-results.json`. Beberapa screenshot keadaan akhir disiapkan melalui fungsi interaksi yang sama untuk menjaga urutan capture; seluruh mekanik juga dijalankan terpisah melalui input browser. Tidak semua variasi ramuan dan setiap momen animasi disimpan sebagai screenshot, meskipun seluruh pesan diuji.

## Temuan QA dan perbaikan

- Mesin arcade mobile dipindah mendahului koleksi agar kabinet dan tombol utama berada dalam jangkauan layar.
- Rak botol, taman, dan rasi dipadatkan khusus portrait; bulan rasi dibingkai ulang untuk mobile.
- Teks AINAYA ganda dihapus; yang terlihat adalah titik bintang yang bergerak membentuk huruf.
- Trigger animasi V1 yang menunjuk elemen terhapus dibersihkan, dan posisi kamera surat dihitung setelah lipatan dibuka. Tombol skip ditempatkan dekat kertas.
- Kontras caption, label, surat, dan pesan akhir diperbaiki tanpa mengganti lingkungan pink dengan bidang burgundy.
- Fokus potret mempertahankan rasio asli; foto yang hilang memiliki placeholder. Peningkatan bingkai, tekstur, dan cahaya tidak mengubah file foto atau wajah.
- Replay sekarang mereset keadaan interaktif; jumlah roket dan partikel dibatasi untuk menghadapi ketukan berulang.

## Aset dan performa

[Inventaris dan prompt aset produksi](../../assets/PRODUCTION-ASSETS.md): 45 WebP baru, 6.73 MiB total pada disk, termasuk varian lingkungan responsif. Angka total bukan ukuran unduhan awal: lingkungan dan objek baru dimuat saat bab mendekati viewport, dengan satu bab berikutnya dipersiapkan. Foto dan musik asli tetap berada di jalur yang sama. [Hash aset yang dipertahankan](protected-assets.json).

Satu renderer Three.js dipakai bersama. Hanya panggung terlihat yang digambar. Bintang memakai buffer points; glow memakai shader; efek sentuh, meteor dan kembang api memakai satu loop Canvas bersama. Partikel dan roket dibatasi, DPR dibatasi, animasi bab tidak aktif dijeda, dan tab tersembunyi tidak menggambar efek mahal. Reduced motion mengurangi animasi serta mengganti kembang api bergerak dengan perubahan cahaya.

## Batas yang masih ada

- Lingkungan adalah matte painting berlapis dengan gerak 2.5D; kabinet, botol, bunga, peti, dan surat memakai sprite/lapisan bertekstur dan transformasi CSS 3D. Ini bukan dunia 3D bebas atau simulasi fisika rigid-body.
- Permainan sengaja selalu membantu memilih hadiah terdekat; tidak ada mekanik gagal yang menghukum.
- Browser fisik Android/iPhone, Safari/iOS, kualitas speaker, dan FPS pada GPU perangkat asli belum diverifikasi. Hasil di sini berasal dari browser desktop dan emulasi sentuh.
- Dependensi CDN dan Google Fonts tetap memerlukan internet. Aset visual dan audio berada lokal.
- Tidak ada aset interaktif wajib yang masih menunggu produksi.
