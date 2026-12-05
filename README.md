<p align="center"><img src="assets/icon-192.png" alt="Logo SARING" width="112"></p>

# SARING | Saring Sebelum Memilih

**Aplikasi edukasi gizi preventif untuk membantu masyarakat lebih bijak mengonsumsi garam dan natrium.**

**Versi:** `0.4.7-alpha11` · **Status:** Alpha Candidate · **Akses:** Gratis · **Katalog:** 9.810 record

SARING membantu masyarakat memeriksa informasi gizi pada kemasan, mengenali sumber natrium tersembunyi, mencari informasi pangan, menghitung jumlah natrium sesuai porsi, membandingkan pilihan makanan, serta mencoba mengurangi garam dalam masakan. Aplikasi ini gratis, nonkomersial, dan tidak memerlukan akun.

SARING ditujukan untuk masyarakat umum, keluarga, mahasiswa, pendidik, dan pendamping kegiatan literasi gizi. Aplikasi ini bukan alat diagnosis, terapi, atau pengganti penilaian tenaga kesehatan.

> **Status paket:** v0.4.7-alpha11, kandidat uji lokal/terbatas. Seluruh katalog sudah dibundel, tetapi hak redistribusi TKPI, NutriSurvey dan AndraFarm belum dipastikan. Jangan memublikasikan paket lengkap melalui repository atau website publik sebelum ketentuan sumber dipenuhi. Status gratis tidak dengan sendirinya memberikan hak redistribusi.

## Isi README

- [Mulai menggunakan SARING](#mulai-menggunakan-saring)
- [Dua belas modul](#dua-belas-modul)
- [Analisis foto dan label](#analisis-foto-dan-label)
- [Database pangan bawaan](#database-pangan-bawaan)
- [Desain dan aksesibilitas](#desain-dan-aksesibilitas)
- [Panduan dan FAQ](#panduan-dan-faq)
- [Instalasi untuk pengelola](#instalasi-untuk-pengelola)
- [Struktur repository](#struktur-repository)
- [Pengujian dan status rilis](#pengujian-dan-status-rilis)
- [Pembaruan dan pemulihan](#pembaruan-dan-pemulihan)
- [Privasi dan batasan](#privasi-dan-batasan)
- [Pengembang](#pengembang)

## Mulai menggunakan SARING

1. Buka alamat website SARING yang disediakan pengelola melalui browser. Tidak perlu membuat akun.
2. Pilih menu **Periksa foto & label** jika memiliki kemasan makanan atau minuman. Jika sudah mengetahui nama bahan dan beratnya, pilih **Daftar pangan** atau **Hitung natrium**.
3. Periksa nama pangan, jumlah yang dimakan, satuan, dan sumber angka natrium sebelum menghitung. Apabila angka belum diketahui, biarkan kosong; jangan mengisinya dengan nol atau angka perkiraan tanpa dasar.
4. Gunakan **Bandingkan makanan**, **Kurangi garam resep**, atau **Rencana natrium harian** untuk membantu merencanakan pilihan berikutnya.
5. Simpan catatan bila diperlukan. Gunakan menu **Panduan penggunaan** untuk petunjuk langkah demi langkah.

Database bawaan dimuat otomatis pada pembukaan website. Pengguna tidak perlu mengimpor sembilan file JSON secara manual. Koneksi internet diperlukan untuk pemuatan awal dari hosting. Penggunaan offline bergantung pada keberhasilan penyimpanan aset oleh service worker; fungsi AI eksternal dan pemuatan font dari internet tidak dijamin tersedia offline.

## Dua belas modul

Nama berikut mengikuti menu antarmuka versi alpha11.

| No. | Menu | Kegunaan |
|---|---|---|
| 01 | Periksa foto & label | Menampilkan foto, membaca teks jika didukung, memasukkan informasi label dan memeriksa data hasil AI opsional. |
| 02 | Natrium tersembunyi | Mengenali istilah pada komposisi, misalnya garam, kecap, kaldu atau MSG; bukan mengukur kadar natrium setiap bahan. |
| 03 | Hitung natrium | Menghitung natrium sesuai angka referensi dan jumlah yang dikonsumsi. |
| 04 | Daftar pangan | Mencari referensi multisumber serta membuka fitur Hitung bahan dan porsi (Food Intelligence Engine). |
| 05 | Bandingkan makanan | Membandingkan pilihan pangan pada dasar pengukuran yang sebanding. |
| 06 | Kurangi garam resep | Menyimulasikan perubahan takaran bahan dan natrium resep. |
| 07 | Rencana natrium harian | Memperkirakan tambahan dan total asupan berdasarkan data yang dimasukkan. |
| 08 | Bumbu & rempah | Mengenali alternatif cita rasa melalui bahan bumbu dan rempah. |
| 09 | Catatan makan | Menyimpan catatan konsumsi pada perangkat pengguna. |
| 10 | Belajar & kuis gizi | Menjawab 30 soal benar/salah dengan penjelasan dan latihan ceritakan kembali. |
| 11 | Kebiasaan sehat keluarga | Membuat dan memantau target kebiasaan sederhana di rumah. |
| 12 | Evaluasi edukasi | Mencatat skor tes awal dan akhir menggunakan kode nonidentitas, melihat rekap, serta mengekspor CSV/JSON. |

Fitur tambahan: panduan penggunaan, 20 pertanyaan umum (FAQ), mode terang/gelap, cadangan dan pemulihan catatan, serta impor dataset tambahan opsional untuk pengelola.

### Contoh perhitungan

Jika label mencantumkan 500 mg natrium per 100 gram, maka 50 gram pangan mengandung 250 mg natrium berdasarkan angka label tersebut. Pastikan jumlah yang dimakan dan dasar pengukuran sesuai. Perbandingan per sajian tidak boleh disamakan dengan per 100 gram tanpa penyesuaian yang benar.

## Analisis foto dan label

Menu Periksa foto & label menyediakan enam pilihan: pangan kemasan, minuman kemasan, makanan siap konsumsi, bahan mentah, bumbu dan penyedap, serta resep lengkap. Pengguna dapat memilih maksimal enam foto JPG, PNG atau WebP, masing-masing maksimal 10 MB.

- **Input langsung:** ketik informasi label atau daftar bahan, cari angka natrium dari teks, kemudian periksa dan konfirmasi hasilnya.
- **Pembacaan teks foto (OCR):** tersedia jika browser mendukung `TextDetector` atau aset Tesseract lokal yang kompatibel sudah disediakan. Paket ini hanya menyertakan [catatan vendor OCR](vendor/README.txt), bukan library, worker, WASM atau data bahasa Tesseract. OCR belum teruji sebagai fitur siap pakai lintas perangkat.
- **Bantuan AI opsional:** salin instruksi AI dari aplikasi, gunakan layanan AI pilihan pengguna secara terpisah, dan masukkan hasil JSON sesuai kontrak SARING atau `santap-label-2`. Periksa seluruh hasil sebelum digunakan. Tidak ada API AI berbayar yang wajib dihubungkan ke SARING.

Foto hidangan tidak cukup untuk menentukan kadar natrium, berat porsi atau bumbu tersembunyi secara pasti. SARING belum memiliki model pengenal hidangan otomatis yang berjalan mandiri di browser. Gunakan data label, pencocokan pangan dan porsi yang dikonfirmasi pengguna.

### Hubungan dengan NutriBestie dan SANTAP

NutriBestie merupakan rujukan pengetahuan pangan dan pola ekstraksi informasi visual. SANTAP merupakan rujukan workflow aplikasi dan kontrak data label. SARING berdiri sendiri dengan mesin kalkulasi natrium dan fungsi pencegahan; pengguna tidak harus menjalankan NutriBestie atau SANTAP untuk memakai fitur dasar. Paket ini tidak menyertakan aplikasi SANTAP atau paket skills NutriBestie secara utuh.

## Database pangan bawaan

**Snapshot katalog: 2026-12-05.2.** Sebanyak 9.810 record referensi dari tujuh kelompok sumber disimpan dalam sembilan file JSON di dalam paket.

| Sumber | Record | Nilai natrium tersedia | Belum diketahui | Status |
|---|---:|---:|---:|---|
| Referensi awal SARING | 33 | 22 | 11 | Referensi awal |
| Canadian Nutrient File 2026 | 5.993 | 5.950 | 43 | Referensi Kanada |
| USDA Foundation Foods, 29 Oktober 2026 | 424 | 378 | 46 | Referensi AS |
| FDA buah dan hasil laut | 41 | 41 | 0 | Referensi AS |
| TKPI 2020 | 1.066 | 589 | 477 | Kandidat telaah |
| NutriSurvey Indonesia | 1.105 | 1.007 | 98 | Kandidat telaah |
| AndraFarm TKPI 2019 | 1.148 | 850 | 298 | Kandidat telaah |
| **Total** | **9.810** | **8.837** | **973** | **Lintas sumber** |

Jumlah tersebut bukan jumlah jenis pangan unik. Pangan yang sama dapat tercatat pada beberapa sumber. Nilai yang tersedia tidak berarti semuanya sudah tervalidasi ilmiah. Katalog berfokus pada referensi natrium, bukan seluruh zat gizi dari database asli. Open Food Facts belum dibundel.

### Cara kerja katalog

- `catalog.js` memuat data dasar dan delapan bagian tambahan, memeriksa jumlah record serta struktur data, lalu menggabungkannya untuk pencarian. Jika salah satu bagian tambahan gagal, aplikasi memberi peringatan dan memakai 33 record dasar apabila bagian dasar berhasil dimuat.
- `food-intelligence.js` membantu pencarian nama/kode, pemilihan sumber, penghitungan berat bersih melalui BDD (bagian yang dapat dimakan), referensi porsi dan penghitungan beberapa bahan. Porsi harus dikonfirmasi, bukan ditebak dari foto.
- TKPI, NutriSurvey dan AndraFarm tersedia untuk pencarian serta telaah. Data bertanda kandidat tidak digunakan secara otomatis dalam kalkulasi. Konflik identitas pangan, konversi sumber historis dan nilai yang belum pasti tetap perlu diperiksa.
- Nilai kosong dipertahankan sebagai `null`, bukan nol. Apabila bahan belum diketahui nilainya, subtotal yang diketahui tidak dianggap sebagai total lengkap.
- Data tambahan yang pernah diimpor tetap disimpan di perangkat. Jika ID-nya sama dengan katalog bawaan, hasil pencarian mengutamakan data bawaan tanpa menghapus catatan impor lama.

Baca [DATA_SOURCES.md](DATA_SOURCES.md) untuk atribusi, ketentuan penggunaan, batas validitas dan sumber asli. Data CNF berasal dari Health Canada; SARING bukan produk resmi atau bentuk dukungan Health Canada. Referensi luar negeri tidak otomatis mewakili semua pangan Indonesia.

## Desain dan aksesibilitas

Alpha11 mempertahankan desain aplikasi, navigasi berupa tombol berikon, gradasi, aksen ilustrasi gizi, dan footer tiga kolom dengan kredit pengembang. Perubahan utamanya adalah perbaikan kontras pada kedua tema, khususnya hero, kartu statistik, navigasi, formulir, tabel, hasil, panduan dan FAQ. Warna aktif menandai menu yang sedang dibuka.

| Warna | Kode HEX | Peran visual |
|---|---|---|
| Biru petrol | `#244855` | Identitas utama, panel dan footer |
| Koral | `#E64833` | Aksen dan penekanan visual |
| Terakota | `#874F41` | Aksen hangat dan variasi panel |
| Sage | `#90AEAD` | Warna pendukung dan gradasi |
| Krem | `#FBE9D0` | Latar terang dan aksen pada panel gelap |

Warna turunan digunakan untuk menjaga keterbacaan. Font utama Montserrat bobot 400–800 dimuat dari Google Fonts; jika tidak tersedia, font sistem menjadi cadangan. Tidak ada file font lokal di paket. Mode gelap merupakan default pengguna baru dan preferensi tema disimpan pada browser.

## Panduan dan FAQ

Panduan masyarakat terdiri dari 15 bagian dan 75 langkah, mencakup seluruh modul, penghitungan bahan dan porsi, pemulihan catatan serta pemecahan masalah. Petunjuk teknis pemasangan hosting ditempatkan di README, bukan dalam panduan masyarakat.

- [Panduan lengkap penggunaan](docs/PANDUAN.md)
- [20 pertanyaan umum dan jawabannya](docs/FAQ.md)
- [Catatan sumber pangan](DATA_SOURCES.md)
- [Riwayat versi](CHANGELOG.md)

## Instalasi untuk pengelola

### 1. Pengujian lokal atau terbatas (disarankan saat ini)

Ekstrak seluruh isi ZIP ke folder yang dilayani server HTTP lokal atau hosting uji dengan akses terbatas yang sah. Buka alamat server melalui browser, bukan dengan membuka `index.html` melalui `file://`, karena aplikasi menggunakan JavaScript modules dan pemuatan JSON. Gunakan HTTPS pada hosting; `localhost` umumnya dapat dipakai untuk pengujian service worker. Server statis yang sudah tersedia dapat digunakan tanpa proses build atau instalasi dependensi aplikasi.

Pastikan seluruh struktur folder tetap utuh. `index.html`, `app.js`, `catalog.js`, `style.css`, `sw.js` dan folder `assets/` harus berada pada tingkat root yang sama seperti isi ZIP. Buka menu **04 Daftar pangan** dan pastikan 9.810 dari 9.810 data bawaan berhasil dimuat. Coba pencarian `rice`, `chicken`, `nasi`, atau `terasi` dan periksa penanda sumber.

### 2. GitHub Pages (setelah izin publikasi terpenuhi)

> Paket lengkap ini belum dinyatakan layak untuk redistribusi publik. Repository privat tidak otomatis menjamin website GitHub Pages juga privat. Pastikan akses dan ketentuan penggunaan dataset terlebih dahulu.

1. Siapkan repository SARING yang berwenang digunakan. Ekstrak ZIP di komputer.
2. Pilih **Add file → Upload files**. Unggah seluruh isi paket ke root, termasuk `README.md`, `.nojekyll` dan subfolder `assets/`. Jangan mengunggah ZIP saja atau menghilangkan struktur subfolder.
3. Commit ke branch `main` jika itu branch yang digunakan repository.
4. Buka **Settings → Pages**, pilih **Deploy from a branch**, kemudian branch `main` dan folder `/ (root)`. Simpan.
5. Buka URL yang ditampilkan oleh GitHub setelah deployment berhasil. Contoh pola: `https://USERNAME.github.io/saring/` (bukan URL SARING yang telah diverifikasi).
6. Periksa versi, katalog dan tampilan kedua tema. Lakukan pengujian fungsi dasar sebelum memperluas akses.

### 3. Hosting alternatif

| Platform | Cara pemasangan yang diusulkan |
|---|---|
| Cloudflare Pages | Direct Upload atau integrasi GitHub; untuk proyek statis gunakan konfigurasi tanpa framework/build, direktori keluaran berisi root website. |
| InfinityFree | Ekstrak ZIP lalu unggah isi website ke web root domain, biasanya `htdocs`. Periksa HTTPS, tipe MIME JavaScript/JSON dan batas aset. |

Ketentuan akses dan redistribusi yang sama berlaku pada kedua alternatif. Kompatibilitas aktual ketiga hosting belum diuji pada alpha11. Tidak diperlukan PHP, MySQL, npm, akun pengguna SARING, atau API AI berbayar untuk menjalankan website statis.

## Struktur repository

```text
.
├── index.html                 # shell, navigasi dan footer
├── app.js                     # tampilan dan interaksi 12 modul
├── core.js                    # validasi dan kalkulasi natrium
├── catalog.js                 # pemuatan katalog multisumber
├── food-intelligence.js       # identitas pangan, porsi dan BDD
├── converter.js              # konversi CSV/JSON lokal opsional
├── santap-adapter.js          # adapter santap-label-2
├── help-content.js            # panduan dan FAQ dalam aplikasi
├── style.css                  # tema dan kontras
├── manifest.webmanifest       # metadata PWA
├── sw.js                      # service worker dan cache
├── assets/
│   ├── foods.json             # 33 referensi awal
│   ├── datasets/              # delapan file JSON tambahan
│   ├── icon.svg
│   ├── icon-192.png
│   └── icon-512.png
├── vendor/README.txt         # catatan OCR; aset belum dibundel
├── tests/                    # delapan file tes Node.js
├── docs/                     # panduan, checkpoint dan bukti tes
├── package.json               # konfigurasi ESM dan tes developer
├── DATA_SOURCES.md
├── CHANGELOG.md
├── README.md
└── .nojekyll
```

Total isi paket: 62 file. Seluruh file data individual berukuran di bawah 1 MB. Aplikasi menggunakan HTML, CSS, JavaScript ES Modules, JSON, IndexedDB dan Service Worker, tanpa build step atau backend wajib.

## Pengujian dan status rilis

Kerangka engineering: POLKESRAYA AI ENGINEERING | Chat Edition **v2.0-alpha3** untuk batch alpha11. Versi aplikasi dan versi kerangka kerja merupakan dua hal berbeda.

Hasil yang tercatat pada paket alpha11:

| Pemeriksaan | Hasil terdokumentasi |
|---|---|
| Tes unit dan regresi Node.js | 59/59 PASS |
| Kontras komponen representatif, mode terang | 258/258 PASS |
| Kontras komponen representatif, mode gelap | 258/258 PASS |
| Rasio minimum pada sampel kontras | 4,602:1 (target 4,5:1) |
| Sintaks file JavaScript root | 8/8 PASS |
| Preservasi sembilan aset dataset | 9.810 record, identik dengan baseline alpha10 |
| Render aplikasi penuh | BLOCKED / belum diuji penuh pada kandidat |
| Hosting aktual, upgrade cache PWA, interaksi pengguna | NOT_RUN |
| Validasi ilmiah independen dan hak redistribusi | Belum selesai |

Pengujian kontras menggunakan Chromium pada fixture HTML representatif dengan stylesheet aktual, pada lebar 1440, 768 dan 390 piksel. Angka 516 merupakan jumlah pemeriksaan elemen, tema dan viewport, bukan jumlah komponen unik atau bukti kepatuhan WCAG menyeluruh. Kondisi interaksi, overlay dekoratif, isi dinamis dan tampilan website terpasang belum diuji secara menyeluruh.

Bukti: [laporan pengujian alpha11](docs/TEST_REPORT.md), [log Node.js](docs/TEST_OUTPUT_ALPHA11.txt), [hasil kontras](docs/CONTRAST_ALPHA11.json), [baseline kontras alpha10](docs/CONTRAST_ALPHA10_BASELINE.json), [manifest build](docs/BUILD_MANIFEST_ALPHA11.json), dan [checkpoint SARING](docs/SARING_PROJECT_STATE.md).

Tes pengembang bersifat opsional. Dari root paket, dengan Node.js yang mendukung `node:test` (lingkungan pengujian tercatat Node v22.16.0):

```sh
SARING_DATA_DIR=./assets/datasets node --test tests/*.test.js
```

PowerShell:

```powershell
$env:SARING_DATA_DIR='./assets/datasets'
node --test tests/*.test.js
```

Status **ALPHA CANDIDATE**, bukan STABLE. Hasil terdokumentasi tersebut berasal dari batch aplikasi alpha11, bukan pengujian ulang akibat perubahan README.

## Pembaruan dan pemulihan

1. Buka **Sumber, privasi & cadangan** dan unduh cadangan data sebelum memperbarui website.
2. Gunakan seluruh isi ZIP kandidat untuk memperbarui lingkungan uji. Pertahankan alamat website yang sama agar penyimpanan lokal tetap dapat diakses.
3. Tutup seluruh tab SARING pada alamat tersebut, buka kembali, dan muat ulang. Periksa indikator versi `v0.4.7-alpha11` dan jumlah 9.810 record bawaan.
4. Uji mode terang/gelap, menu, input formulir, pencarian pangan, panduan, FAQ, footer, dan catatan lama.
5. Jika versi lama tetap muncul, periksa cache/service worker. Jangan menghapus seluruh data situs atau IndexedDB tanpa cadangan.

Rollback: kembalikan paket `v0.4.6-alpha10` pada lingkungan uji dan perbarui cache. Pemulihan melalui file cadangan mengganti seluruh catatan lokal setelah konfirmasi. Jangan commit file backup pengguna ke repository.

## Privasi dan batasan

- Catatan konsumsi, target keluarga, skor edukasi dan dataset impor disimpan melalui IndexedDB di perangkat. Data tidak otomatis berpindah antara domain, browser atau perangkat.
- Foto digunakan sementara selama sesi aplikasi. Jika pengguna mengirimkannya sendiri ke layanan AI eksternal, kebijakan layanan tersebut berlaku.
- Google Fonts dapat menerima metadata jaringan biasa ketika font dimuat. SARING tidak mengirim catatan atau foto ke layanan font.
- File cadangan JSON tidak otomatis terenkripsi. Hindari memasukkan nama, NIK, diagnosis atau identitas peserta pada modul evaluasi edukasi. Skor kuis bukan instrumen penelitian yang telah diuji validitasnya.
- Acuan umum WHO untuk dewasa adalah kurang dari 2.000 mg natrium per hari (sekitar 5 g garam), bukan sasaran individual untuk seluruh kelompok umur dan kondisi kesehatan.
- Jangan menghitung dua kali natrium bahan tambahan yang telah tercakup pada angka natrium total produk. Hasil yang tidak lengkap tidak boleh dianggap rendah natrium.
- Gunakan rekomendasi tenaga kesehatan untuk kebutuhan diet individual, anak atau kondisi medis khusus.

Rujukan utama: [WHO Sodium Reduction](https://www.who.int/news-room/fact-sheets/detail/sodium-reduction), materi Bijak Garam PERSAGI, serta sumber yang dirinci dalam [DATA_SOURCES.md](DATA_SOURCES.md).

### Ketentuan penggunaan

SARING dikembangkan untuk penggunaan gratis dan nonkomersial. Paket ini belum menetapkan lisensi open-source khusus untuk seluruh source aplikasi. Ketentuan masing-masing dataset tetap berlaku. Atribusi sumber tidak otomatis menggantikan izin redistribusi yang diperlukan.

## Pengembang

**Dikembangkan oleh:**

Deddy Eko Heryanto, S.T. (Pranata Komputer Ahli Muda)  
Yetti Wira Citerawati SY, S.Pd., S.Gz., M.Pd. (PLP Ahli Muda)  
**Poltekkes Kemenkes Palangka Raya**

[Website institusi](https://polkesraya.ac.id) · [Jurusan Gizi](https://gizi.polkesraya.ac.id) · [Perpustakaan](https://bibliotec.polkesraya.ac.id)

*SARING v0.4.7-alpha11 · Saring Sebelum Memilih · 2026*
