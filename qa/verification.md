# Verifikasi Ainaya's Enchanted Universe

Aplikasi berada seluruhnya di `index.html`. Folder `assets` asli tidak diubah.

## Aset

Foto 01–08 masing-masing menggunakan `assets/ainaya-01.jpeg` sampai `assets/ainaya-08.jpeg`, sesuai urutan asli. Musik menggunakan `assets/photograph.mp3`. Tidak ada foto yang diunggah ke layanan eksternal.

## Pengujian yang dijalankan

Chrome melalui Playwright, server Python lokal pada port 8000.

- Pemuatan delapan foto, metadata audio, CDN, serta model Three.js berhasil; sepuluh bab tersedia.
- Tidak ditemukan error JavaScript pada sesi fungsional.
- Semua dua belas bunga ditemukan, dan keenam ramuan membuka dialog unik.
- Mesin capit mengirim keenam hadiah; kontrol keyboard arah juga diuji.
- Dua belas bintang dapat disambungkan; versi sentuh juga diselesaikan.
- Tahan peti sampai terbuka dan tampilkan seluruh surat berhasil.
- Audio mulai setelah interaksi, fade menuju 40%, loop, serta mute/unmute diuji.
- Tombol kembali membaca surat dan ulang ke undangan tertutup diuji.
- Tidak ada overflow horizontal pada 1440×900, 1280×720, 390×844, 375×812, dan 360×800.
- Konteks sentuh 390×844, reduced motion, WebGL tidak tersedia, serta aset yang sengaja diblokir diuji tanpa error JavaScript.
- Kehilangan konteks WebGL dan pemulihannya diuji menggunakan WEBGL_lose_context.
- Screenshot desktop dan mobile disimpan dalam folder ini untuk inspeksi visual. Beberapa menangkap animasi yang sedang berlangsung.

## Menjalankan

Dari folder proyek: `python -m http.server 8000`, kemudian buka http://localhost:8000.

## Optimasi dan batas verifikasi

Satu renderer dengan viewport/scissor yang hanya menggambar panggung terlihat. Geometri/material dibagi pakai, bintang memakai buffer points, jumlah partikel dan DPR dibatasi, render berhenti saat tab tersembunyi, dan reduced motion mengurangi animasi. Rendering ponsel dibatasi untuk mengurangi beban GPU.

Tidak ada pengukuran FPS pada perangkat fisik atau pengujian Safari/iOS asli. Model memakai gaya miniatur prosedural, dengan interaksi terarah dan pengambilan hadiah yang selalu berhasil; bukan simulasi fisika benda bebas. Cahaya menggunakan material emissive dan sprite additive, bukan pipeline bloom postprocessing. Dependensi CDN dan Google Fonts memerlukan internet. Audio diverifikasi status playback melalui browser; keluaran speaker perangkat pengguna tidak dapat diverifikasi.
