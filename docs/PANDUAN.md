# Panduan SARING

## 1. Tujuan
SARING membantu pengguna mengenali dan mengelola konsumsi natrium secara preventif melalui analisis label, database pangan, penghitungan porsi, perbandingan pangan, dan simulasi resep.

## 2. Alur penggunaan cepat
1. Buka website SARING.
2. Database utama dimuat otomatis (9.810 record). Impor tambahan hanya opsional.
3. Pilih mode analisis yang paling sesuai.
4. Konfirmasi nama pangan, porsi, basis, dan sumber angka.
5. Gunakan hidden sodium detector bila ada komposisi.
6. Lanjutkan ke pembanding, reformulasi, atau anggaran natrium.
7. Simpan di diary / family / research bila perlu.

## 3. Hosting yang direkomendasikan
- GitHub Pages
- Cloudflare Pages
- InfinityFree (alternatif tambahan, perlu uji cache dan path statis)

## 4. Privasi
Data disimpan lokal di browser. Hindari menyimpan data identitas sensitif.

## 5. Pembaruan alpha8
Lihat README.md di root untuk GitHub Pages, backup, cache dan rollback. Pada menu Database pangan periksa indikator 9.810 / 9.810.


## 6. Langkah per modul

| Modul | Petunjuk | Pemeriksaan hasil |
|---|---|---|
| NutriVision | Pilih objek, unggah foto opsional, masukkan teks label atau JSON AI, isi nilai dan basis, konfirmasi. | Pastikan natrium, takaran, komposisi dan jumlah sesuai label; hidangan tanpa resep tidak dihitung dari foto saja. |
| Natrium tersembunyi | Tempel komposisi. | Deteksi keberadaan senyawa, bukan kuantitasnya. |
| Kalkulator | Isi nilai referensi, basis dan jumlah yang sesuai satuan. | Contoh 380 mg/sajian × 2 = 760 mg. |
| Database | Tunggu indikator 9.810 / 9.810. Cari `rice`, `chicken`, atau nama/kode pangan. Buka Food Intelligence Engine untuk pemilihan dan porsi. | Periksa identitas pangan, sumber, berat bersih, dan status telaah. |
| Bandingkan | Isi dua nilai dengan basis sebanding. | Jangan membandingkan per 100 g dengan per sajian tanpa normalisasi. |
| Reformulasi | Masukkan bahan, jumlah sebelum/sesudah, porsi resep. | Periksa semua sumber natrium; total tidak diketahui bila ada bahan tak bernilai. |
| Anggaran | Isi natrium yang telah tercatat dan rencana konsumsi. | Acuan umum dewasa kurang dari 2.000 mg, bukan rekomendasi individual. |
| Umami | Cari bumbu/rempah. | Pilih ide cita rasa, bukan jaminan penurunan natrium. |
| Catatan | Isi tanggal, nama, natrium, sumber. | Nilai kosong tetap belum diketahui; hapus hanya dengan konfirmasi. |
| Literasi | Jawab 30 soal benar/salah dan periksa jawaban; tulis refleksi teach-back. | Skor dan penjelasan muncul; bukan alat ukur penelitian tervalidasi. |
| Keluarga | Tambah target kebiasaan dan tandai keterlaksanaan. | Target dapat dihapus setelah konfirmasi. |
| Riset | Masukkan kode acak dan skor pre/post 0–100. Ekspor CSV/JSON jika diperlukan. | Jangan gunakan identitas peserta; skor tidak otomatis berasal dari kuis. |

## 7. Pemecahan masalah
- Font belum Montserrat: pastikan koneksi internet dan akses ke Google Fonts tersedia; saat offline font sistem tetap digunakan.
- Katalog belum lengkap: muat ulang dengan internet, periksa semua file `assets/datasets` ada pada hosting.
- Tampilan lama: tutup semua tab SARING, buka kembali. Bila perlu bersihkan cache service worker saja, jangan hapus IndexedDB.
- Foto tidak terbaca: masukkan teks label atau gunakan AI eksternal dengan persetujuan dan tanpa informasi pribadi.
- Backup: menu Sumber, privasi & backup; simpan JSON di lokasi aman. Restore mengganti catatan lokal setelah konfirmasi.
- Ganti domain/perangkat: ekspor dari origin lama, lalu impor backup pada origin baru. Database bawaan tidak perlu dipindahkan.

## 8. Batas ilmiah
Data CNF/USDA/FDA adalah referensi, bukan hasil laboratorium produk pengguna. Data TKPI, AndraFarm dan NutriSurvey masih kandidat telaah; sudah dibundel untuk uji lokal/terbatas, bukan untuk redistribusi publik yang belum diperiksa.

TKPI, NutriSurvey, AndraFarm tersedia dengan status telaah. Angka belum terverifikasi tidak diisikan otomatis. Hak redistribusi belum dipastikan.
