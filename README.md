<p align="center"><img src="assets/icon-192.png" alt="Logo SARING" width="96"></p>

# SARING | Saring Sebelum Memilih

**Aplikasi gizi preventif gratis dan nonkomersial** · v0.4.7-alpha11 · Progressive Web App (PWA)

SARING membantu pengguna mengenali natrium dari label, komposisi, pangan, minuman, bumbu dan resep sebelum memilih atau mengonsumsi makanan. Aplikasi mandiri ini mengadaptasi pendekatan ekstraksi NutriBestie dan kontrak data SANTAP, tanpa mewajibkan keduanya dijalankan bersamaan. Dibangun dalam kerangka POLKESRAYA AI ENGINEERING | Chat Edition v2.0-alpha2.

## Pengembang

**Dikembangkan oleh:**

Deddy Eko Heryanto, S.T. (Pranata Komputer Ahli Muda)  
Yetti Wira Citerawati SY, S.Pd., S.Gz., M.Pd. (PLP Ahli Muda)  
Poltekkes Kemenkes Palangka Raya

## Fitur

| Modul | Kegunaan |
|---|---|
| 01 NutriVision | Enam mode analisis, preview foto, input teks, impor JSON AI, konfirmasi |
| 02 Hidden Sodium Detector | Identifikasi sumber natrium dari komposisi |
| 03 Sodium Calculator | Kalkulasi berdasarkan basis dan jumlah konsumsi |
| 04 Food Intelligence Database | Katalog multisumber otomatis, pencarian dan Food Intelligence Engine (porsi, BDD, bahan) |
| 05 Smart Food Compare | Perbandingan nilai pada basis sama |
| 06 Smart Recipe Reformulator | Simulasi perubahan bahan resep |
| 07 Daily Sodium Budget | Proyeksi asupan berdasarkan data tercatat |
| 08 Umami & Spice Explorer | Edukasi pilihan bumbu dan rempah |
| 09 Preventive Food Diary | Catatan konsumsi lokal |
| 10 Nutrition Literacy Center | 30 soal benar/salah dan teach-back |
| 11 Family Prevention Program | Target kebiasaan keluarga |
| 12 Research & Educator Center | Rekap skor dan ekspor CSV/JSON nonidentitas |

Panduan, FAQ, mode terang/gelap, dan backup lokal dipertahankan. Desain menggunakan biru tua, kuning, krem dan biru abu-abu; footer mengikuti struktur SANTAP. Mode gelap adalah default pengguna baru, preferensi lama tetap berlaku. OCR langsung memerlukan dukungan browser atau aset vendor lokal yang belum disertakan; identifikasi foto hidangan masih membutuhkan AI eksternal pilihan pengguna. Tidak ada API AI berbayar yang wajib dipakai.

## Database bawaan, tanpa impor manual

**Paket penuh untuk uji lokal/terbatas; bukan izin redistribusi publik.**

**9.810 record referensi** dimuat otomatis dari sembilan file JSON lokal website: 33 referensi awal, 5.993 Canadian Nutrient File, 424 USDA Foundation Foods, 41 FDA, 1.066 TKPI, 1.105 NutriSurvey, dan 1.148 AndraFarm. Dari jumlah itu, 973 record tidak memiliki nilai natrium. File berukuran masing-masing kurang dari 1 MB. Pada kunjungan pertama diperlukan koneksi untuk memuat website; cache PWA dirancang menyimpan semua bagian untuk pemakaian offline setelah service worker berhasil dipasang. Jika suatu bagian gagal, aplikasi menampilkan peringatan dan kembali ke 33 record dasar jika tersedia. Muat ulang setelah koneksi pulih.

Dataset bawaan tidak disalin ke IndexedDB. Data pribadi, catatan dan dataset impor opsional tersimpan lokal. ID impor lama yang sama dengan bawaan tetap disimpan, tetapi hasil pencarian memakai referensi bawaan dan tidak menggandakannya. Gunakan ID baru untuk data yang benar-benar berbeda. Katalog adalah referensi, bukan pengukuran hidangan; dataset Indonesia berstatus telaah sudah dibundel untuk pengujian lokal/terbatas; nilainya tidak digunakan otomatis dalam kalkulasi. Hak redistribusi belum dipastikan; jangan unggah paket lengkap ke repository publik sebelum ketentuan sumber jelas. Lihat [DATA_SOURCES.md](DATA_SOURCES.md).

## Instalasi GitHub Pages (tanpa CLI)

**Langkah GitHub Pages di bawah ini hanya berlaku setelah hak redistribusi ketiga dataset telaah dipastikan. Untuk saat ini gunakan server HTTP lokal atau lingkungan uji dengan akses terbatas. Repo privat tidak otomatis membuat Pages privat.**

1. Buat repository GitHub baru, misalnya `saring`. Untuk GitHub Pages pada GitHub Free, gunakan repository publik; pastikan semua berkas layak dipublikasikan.
2. Ekstrak ZIP **SARING-v0.4.7-alpha11-GitHub-Lengkap-Uji-Lokal**. Pilih **Add file → Upload files** dan unggah seluruh isi folder hasil ekstraksi ke root repository, bukan ZIP-nya. Pastikan `index.html`, `README.md`, `catalog.js`, folder `assets/` beserta `assets/datasets/`, serta file lainnya terlihat di repository.
3. Commit ke branch `main`. Buka **Settings → Pages**, pilih **Deploy from a branch**, branch `main`, folder `/ (root)`, klik **Save**.
4. Setelah GitHub Pages selesai membangun, buka alamat yang ditampilkan pada Settings → Pages. Contoh pola alamat: `https://USERNAME.github.io/saring/`. Ini bukan alamat deployment yang sudah dibuat.
5. Buka **04 Daftar pangan**. Periksa indikator `9.810 / 9.810 data bawaan` dan coba pencarian `rice`, `chicken`, `soy sauce` (nama CNF/USDA terutama bahasa Inggris). Tidak perlu mengunggah JSON melalui aplikasi.

GitHub Pages melayani file statis: tidak memerlukan PHP, MySQL, npm, token maupun backend. Jangan commit backup, credential atau data peserta.

## Hosting alternatif

- **Cloudflare Pages**: unggah ZIP lengkap melalui Direct Upload, atau hubungkan repo GitHub (framework None, tidak ada build command, output root). Ikuti UI dan kuota layanan.
- **InfinityFree**: ekstrak ZIP, unggah seluruh isi ke `htdocs` domain yang dipilih, gunakan HTTPS. Cek izin/tipe MIME dan batas ukuran aset. Kompatibilitas aktual ketiga hosting belum diuji pada kandidat ini.

## Struktur repository

```text
saring/
  index.html             # shell aplikasi
  app.js                 # navigasi dan interaksi
  core.js                # mesin natrium dan validasi
  food-intelligence.js   # identitas, porsi dan BDD
  catalog.js             # pemuatan dan merge database bawaan
  converter.js           # konversi data lokal opsional
  santap-adapter.js      # adapter JSON santap-label-2
  style.css              # tema terang/gelap
  sw.js                  # cache PWA versi kandidat
  manifest.webmanifest
  assets/
    foods.json
    datasets/            # delapan bagian tambahan
    icon.svg
    icon-192.png
    icon-512.png
  vendor/
  README.md
  DATA_SOURCES.md
```

Paket tunggal ini juga memuat `tests/`, `package.json`, `docs/`, `.nojekyll`, dan `CHANGELOG.md`. Tidak ada build step.

## Pembaruan dan rollback

Ekspor backup melalui **Sumber, privasi dan cadangan** sebelum pembaruan. Ganti semua file aplikasi dengan isi paket lengkap baru, jangan hanya mengganti `foods.json`. Tutup semua tab SARING di origin tersebut, buka kembali dan muat ulang agar service worker baru aktif. Bila versi masih lama, hapus cache service worker melalui DevTools (jangan hapus IndexedDB/site data tanpa backup). Pastikan indikator versi alpha11 dan jumlah database muncul. Jika gagal, unggah kembali paket alpha10 dan ulangi pembaruan cache; jangan menghapus catatan lokal. Backup lama dengan ID yang kini ada di database bawaan tetap dapat dipulihkan setelah konfirmasi; duplikat disembunyikan, tidak dihapus.

## Tipografi

Montserrat (bobot 400–800) dipanggil melalui Google Fonts pada perangkat yang terhubung internet. Tidak ada file font yang dibundel. Jika layanan eksternal tidak tersedia atau offline, browser memakai font sistem; fungsi aplikasi tidak bergantung pada layanan font. Permintaan font dapat mengungkap alamat IP dan metadata jaringan biasa ke penyedia font, bukan foto atau catatan konsumsi.

## Privasi dan batas ilmiah

SARING bukan alat diagnosis, terapi atau rekam medis. Acuan umum WHO dewasa adalah kurang dari 2.000 mg natrium/hari, bukan target individual. Foto tidak memastikan kadar natrium; angka harus bersumber dari label/referensi dan dikonfirmasi. Data tidak diketahui bukan nol. Jangan menghitung natrium bahan tambahan sekali lagi jika sudah tercakup dalam label total. Anak dan kondisi yang membutuhkan diet khusus memerlukan arahan tenaga kesehatan. Backup JSON tidak terenkripsi otomatis. Layanan AI eksternal memiliki kebijakan sendiri.

## Status pengembangan

**ALPHA CANDIDATE**. Tes unit/regresi dan validasi data dijalankan dalam Node.js; pengujian hosting dan validasi ilmiah independen belum tuntas. Aplikasi gratis untuk penggunaan edukasi; status izin penggunaan dataset berbeda-beda sebagaimana [catatan sumber](DATA_SOURCES.md). Tidak ada lisensi open-source khusus yang ditetapkan oleh pemilik pada batch ini. Repo publik tidak otomatis memberikan hak tanpa batas atas seluruh source atau dataset.

Sumber institusi: [Poltekkes Kemenkes Palangka Raya](https://polkesraya.ac.id) · [Perpustakaan](https://bibliotec.polkesraya.ac.id).

### Pengujian developer (opsional)

Pada paket lengkap, jalankan Node.js yang mendukung `node:test`: `SARING_DATA_DIR=./assets/datasets node --test tests/*.test.js` (shell POSIX). Pada PowerShell, gunakan `$env:SARING_DATA_DIR='./assets/datasets'; node --test tests/*.test.js`. Ini bukan syarat instalasi pengguna. Bukti kandidat terbaru tersedia di `docs/TEST_OUTPUT_ALPHA11.txt` dan `docs/CONTRAST_ALPHA11.json`. Tes browser lokal pada alpha5 diblokir `ERR_BLOCKED_BY_ADMINISTRATOR`; pengujian browser alpha9 kembali diblokir; lakukan smoke test pada hosting uji sebelum rilis.

## Pembaruan antarmuka alpha9

Palet dan Montserrat tetap. Navigasi berupa tombol berikon dengan pengelompokan warna. Panduan publik 15 bagian dan 75 langkah, 20 FAQ, serta 30 soal. Petunjuk hosting hanya dalam README. Tombol Pengembang di header dihapus pada alpha10; nama dan tautan tetap di footer. Menu tambah data opsional tetap tersedia di Daftar pangan. Lihat [Panduan pengguna](docs/PANDUAN.md) dan [FAQ](docs/FAQ.md).


## Palet tema
- #244855
- #E64833
- #874F41
- #90AEAD
- #FBE9D0


## Alpha11
Perbaikan kontras dua tema, terutama hero, kartu statistik, formulir, panduan dan FAQ. Palet, database dan fungsi tetap. Paket uji lokal; izin redistribusi dataset tetap mengikuti DATA_SOURCES.md.
