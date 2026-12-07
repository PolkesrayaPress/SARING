# Sumber database SARING

Katalog `2026-12-05.2` adalah snapshot referensi natrium, bukan hasil pengujian laboratorium SARING. Nilai tidak diketahui tetap `null`; nol FDA dapat merupakan pembulatan. Referensi Kanada dan AS tidak otomatis cocok dengan produk atau resep Indonesia. Konfirmasikan identitas, jenis pengolahan, basis dan porsi.

| Sumber | Record | Natrium diketahui | Keterangan |
|---|---:|---:|---|
| Referensi awal SARING | 33 | 22 | FDA sayur mentah, komposisi kimia dan entri belum terverifikasi |
| Canadian Nutrient File 2026 | 5.993 | 5.950 | Nutrient 307, mg per 100 g BDD |
| USDA Foundation Foods 2026-10-29 | 424 | 378 | Nutrient 1093, mg per 100 g |
| FDA buah dan hasil laut | 41 | 41 | Konversi tabel per sajian menjadi per 100 g, pembulatan sumber dipertahankan |
| TKPI 2020 | 1.066 | 589 | 477 null; kandidat telaah |
| NutriSurvey Indonesia | 1.105 | 1.007 | 98 null; kandidat telaah |
| AndraFarm TKPI 2019 | 1.148 | 850 | 298 null; kandidat telaah |
| Total | 9.810 | 8.837 | 973 nilai kosong; bukan jumlah jenis pangan unik |

## Atribusi dan ketentuan

**Canadian Nutrient File, Health Canada, 2026.** [Dataset](https://open.canada.ca/data/en/dataset/1b6139bd-ed7e-4043-bc28-ff00e10f3109). Copyright Guidelines for the Canadian Nutrient File, database structure and file content description 2026, p. 25: database dapat digunakan untuk tujuan komersial dan nonkomersial tanpa izin tambahan; nilai zat gizi tidak boleh dimodifikasi (konversi porsi diperbolehkan). SARING mengemas subset natrium dengan nama dan kode sumber; 5.993 nilai diperiksa ulang terhadap arsip CSV asli dan tidak ada perbedaan numerik. CNF disediakan sebagaimana adanya, tanpa jaminan termasuk keakuratan, kelayakan niaga atau kesesuaian tujuan tertentu. SARING bukan versi resmi CNF, bukan afiliasi atau dukungan Health Canada. CNF adalah referensi, bukan nasihat medis.

**USDA FoodData Central, Foundation Foods** ([data](https://fdc.nal.usda.gov/download-datasets/), [ketentuan](https://fdc.nal.usda.gov/api-guide/)). Data FDC berada dalam public domain. 

**U.S. FDA** ([sayur](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/nutrition-information-raw-vegetables), [buah](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/raw-fruits-poster-text-version-accessible-version), [hasil laut](https://www.fda.gov/food/nutrition-food-labeling-and-critical-foods/nutrition-information-cooked-seafood-purchased-raw), [kebijakan](https://www.fda.gov/about-fda/about-website/website-policies)). Data pemerintah AS yang tidak dinyatakan sebaliknya tersedia untuk penggunaan ulang. Konversi per 100 g oleh SARING, bukan label resmi FDA. Nama/ID, sumber, basis, status dan catatan disimpan per record. Tidak ada klaim dukungan regulator.

## Dataset Indonesia untuk telaah
- TKPI 2020: [Kemenkes](https://repository.kemkes.go.id/book/668), hasil rekonsiliasi unggahan batch 0.3. Hanya 589 angka cocok konservatif; 477 nilai ditahan/null. Identitas dan kode antar sumber tidak otomatis ekuivalen.
- NutriSurvey: [database negara](https://www.nutrisurvey.de/databases.htm) dan [ketentuan program](https://www.nutrisurvey.de/nbs.htm). Pemetaan biner belum dikonfirmasi melalui ekspor native; 98 nol ambigu tetap null. Program gratis nonkomersial tidak dengan sendirinya memberikan hak redistribusi dataset.
- AndraFarm: [tabel TKPI](https://m.andrafarm.com/_andra.php?_i=daftar-tkpi). Atribusi per record. Akses situs untuk pemeriksaan ulang ketentuan pada batch ini tidak berhasil. Sumber primer belum diverifikasi.
Ketiga snapshot data dipertahankan byte-for-byte dari batch sebelumnya. Katalog review dapat ditelusuri, namun nilai kandidat tidak dipakai otomatis oleh kalkulator, resep, atau Food Intelligence Engine. Paket ini untuk uji lokal/terbatas; hak redistribusi belum dipastikan. Jangan publikasikan dataset ini sebelum haknya jelas. Open Food Facts dan registry seluruh zat gizi belum dibundel.

## Katalog produk kemasan (alpha13)

Sumber: `produk_indonesia.csv`, unggahan pengguna. 9.266 baris dengan barcode unik sebagai string, 8.856 nama tersedia, 1.551 komposisi tersedia, 7.715 tanpa komposisi; seluruh angka natrium tidak tersedia. Katalog tidak digabungkan dengan 9.810 referensi natrium. Asal upstream (termasuk kemungkinan Open Food Facts), versi asli, ketentuan penggunaan dan hak redistribusi belum terkonfirmasi. Tidak semua entri adalah pangan, dan barcode belum diperiksa checksum GTIN. Nama dan komposisi dipilih dari entri bahasa Indonesia, main, Inggris atau bahasa lain yang tersedia; tag HTML dibuang, spasi dinormalisasi; tidak mengarang terjemahan. Nutri-Score tidak digunakan untuk menentukan kadar natrium. Deteksi istilah komposisi bersifat indikatif, bukan pengukuran jumlah. `assets/products/manifest.json` mencatat SHA-256 CSV dan sepuluh bagian JSON. Converter `tools/convert_products.py` menggunakan CSV asli pengguna. Paket lokal saja, tidak untuk publikasi sampai hak dataset dipastikan.

## Alpha18: katalog Dayak
- Warisan Pangan Dayak Kalimantan Tengah: 51 Resep dan Profil Gizi (Yetti Wira Citerawati SY dan Anisa Silvianti, naskah 2026), Bab III–IV.
- Dari Huma ke Dapur: Filosofi dan Cita Rasa Masakan Khas Dayak Kalimantan Tengah (penulis sama, Polkesraya Press, 2025, E-ISBN 978-623-89899-0-4), Bab resep dan bahan lokal.
- 85 entri pangan (68 profil, 17 identitas); 75 entri contoh resep; varian edisi disimpan terpisah. Tabel/halaman dan basis sumber disimpan pada record. Nilai gizi adalah angka yang dilaporkan sumber, tidak diverifikasi ilmiah; padanan dan data kosong dipertahankan. Tidak menyalin narasi buku atau mengimpor dokumen asli ke aplikasi. Izin redistribusi belum dikonfirmasi.

## Alpha21: indeks rujukan TKPI terpilih
`local-intelligence.js` memuat 12 baris yang disalin dari PDF unggahan `TKPI Final 30April2018 Katalog.pdf`, diperiksa terhadap kolom NATRIUM (mg per 100 g BDD) pada hasil render halaman. Tidak dimasukkan kembali ke katalog utama untuk menghindari duplikasi, tidak mengganti angka buku, tidak dipakai otomatis. Lihat `docs/AUDIT_PANGAN_LOKAL_ALPHA21.md`. Hak redistribusi masih perlu dipastikan.

## Alpha22: Metadata atlas visual
Foto hanya aset edukasi terpisah. Tidak menambah atau mengubah nilai natrium maupun profil gizi; identitas berdasarkan judul/keterangan dokumen. Hak publikasi belum dikonfirmasi.
