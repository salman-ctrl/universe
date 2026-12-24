# Benchmark visual V2 — Bab 01 dan 02

Preview lokal: **http://localhost:8000**. Jalankan dari akar proyek dengan `python -m http.server 8000` jika server belum berjalan.

## Cakupan dan backup

Seluruh aplikasi tetap di `index.html`. Versi sebelumnya disimpan utuh pada `index.v1-backup.html`. Perubahan desain hanya untuk Bab 01, Bab 02, dan layar pemuatan pembuka. Foto dan MP3 asli tidak diubah.

Data seluruh caption, pesan, surat, dan blok konstruksi 3D Bab 03–10 dibandingkan langsung dengan backup dan identik. Regresi browser juga menjalankan dua belas bunga, enam dialog ramuan, rasi lengkap, dan satu pengambilan hadiah. Tidak ada desain ulang Bab 03–10. Satu perbaikan audio global menghentikan tween fade ketika pengguna mengubah slider, supaya fade tidak menimpa volume pilihannya.

## Screenshot browser aktual

Screenshot tahap pembukaan dan portal diambil dengan timeline dijeda pada titik tertentu agar tahap yang singkat dapat diperiksa. Urutan pembukaan juga diuji secara terpisah sampai selesai secara alami, tanpa seek.

| Ukuran | Undangan awal | Amplop terbuka | Portal | Kerajaan awal | Perjalanan gulir |
| --- | --- | --- | --- | --- | --- |
| 1440 × 900 | [Lihat](1440-01-invitation.png) | [Lihat](1440-02-opening.png) | [Lihat](1440-03-portal.png) | [Lihat](1440-04-kingdom.png) | [Lihat](1440-05-journey.png) |
| 390 × 844 | [Lihat](390-01-invitation.png) | [Lihat](390-02-opening.png) | [Lihat](390-03-portal.png) | [Lihat](390-04-kingdom.png) | [Lihat](390-05-journey.png) |
| 375 × 812 | [Lihat](375-01-invitation.png) | [Lihat](375-02-opening.png) | [Lihat](375-03-portal.png) | [Lihat](375-04-kingdom.png) | [Lihat](375-05-journey.png) |

## Hasil QA visual

- Palet pembuka dan kerajaan kini didominasi pearl pink, blossom pink, dan cahaya champagne. Burgundy digunakan kembali saat transisi keluar menuju Bab 03 V1.
- Amplop menjadi objek besar dengan tekstur kertas, embos bunga, lipatan terpisah, pita satin, dan segel hati. Cincin V1 di sekitar amplop dihapus.
- Desktop memakai komposisi asimetris: teks kiri, hadiah besar kanan. Ponsel memakai susunan vertikal tersendiri dan amplop tetap terlihat utuh.
- Istana memenuhi lingkungan, dengan detail arsitektur, tebing, jembatan, hutan bunga, dan air terjun. Tidak ada kastel kecil di atas alas bundar pada Bab 02.
- Kedalaman berasal dari plate lingkungan, awan transparan dekat/jauh, cabang foreground, partikel, kupu-kupu, shader cahaya, dan kecepatan gerak gulir yang berbeda.
- Inspeksi menemukan dan memperbaiki cabang yang menyentuh nama, teks sapaan yang menempel pada mobile, dan sisi gradient portal yang tampak sebagai bidang persegi.
- Tidak ditemukan mockup konsep terpisah di workspace atau lampiran chat. Perbandingan dilakukan terhadap brief V2 dan screenshot V1 lokal; bukan terhadap mockup yang tidak tersedia.

## Verifikasi fungsional

Chrome headless melalui Playwright, termasuk konteks sentuh dan renderer WebGL software:

- Semua aset visual lokal dimuat; loader menghitung aset baru.
- Tidak ditemukan error JavaScript pada ketiga viewport.
- Tidak ada overflow horizontal pada ketiga viewport, termasuk akses ke seluruh bab lama.
- Pemeriksaan tambahan landscape 844 × 390 memastikan tombol undangan terlihat, tidak ada overflow, dan pembukaan berhasil; [screenshot](844-landscape.png).
- Pita, segel, flap, surat, cahaya, vortex, dan masuk ke kerajaan diuji.
- Kamera gulir Bab 02, fade keluar ke Bab 03, navigasi bab, kembali ke surat, dan ulang ke undangan tertutup diuji.
- Playback audio dimulai setelah interaksi; loop, mute/unmute, fade volume, dan input slider diuji.
- Mode reduced motion serta konteks yang sengaja tidak menyediakan WebGL diuji. Lingkungan gambar dan interaksi tetap tersedia tanpa WebGL.
- File `results.json`, `functional.json`, dan `final-check.json` berisi hasil mesin. Pembatalan `net::ERR_ABORTED` pada permintaan metadata MP3 tercatat; playback aktual tetap berhasil. Itu bukan aset hilang.

## Aset dan sumber

[Inventaris, sumber, prompt lengkap, dan batas pendekatan](../../assets/V2-ASSETS.md). Tujuh aset original dibuat dengan built-in imagegen, lalu disimpan sebagai sembilan WebP termasuk dua varian ukuran mobile. Tidak ada foto pribadi yang dikirim sebagai input generasi.

## Optimasi dan batas pengujian

Satu renderer Three.js dibagi bersama dengan bab lama, hanya menggambar panggung terlihat. Gambar WebP menggunakan alpha dan varian responsif; kelopak/partikel serta DPR dibatasi. Animasi CSS dunia pembuka berhenti saat meninggalkan dua bab ini. Shader dan loop dikurangi saat reduced motion atau tab tersembunyi. Blur layar penuh yang mahal dihapus dari portal; cahaya detail dibawa oleh gambar alpha dan gradient. Timeline pembukaan menggunakan waktu nyata agar lag rendering tidak memperpanjang penantian.

Istana menggunakan matte painting dengan gerak 2.5D, bukan lingkungan 3D bebas. Amplop memakai lapisan gambar dan CSS 3D. Air terjun dianimasikan dengan shimmer mask, bukan fluida simulasi. Tidak ada aset visual wajib yang masih hilang. FPS pada perangkat fisik serta Safari/iOS asli belum diverifikasi. CDN JavaScript dan font masih memerlukan internet; aset visual berada lokal.
