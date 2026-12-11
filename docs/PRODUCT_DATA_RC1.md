# SARING RC1 | data produk tambahan
Tidak ada data baru dari situs eksternal dalam paket. Katalog awal 9.266 entri, 1.551 teks komposisi, 0 angka natrium. CSV asal memiliki barcode, product_name, brands, categories, nutriscore_grade, ingredients_text, tanpa kolom nutriments. Teks bahan belum diverifikasi. Jangan gunakan skor atau bahan untuk menebak angka. OFF sendiri memiliki ingredients_text dan sodium_100g (gram per 100 g/mL, periksa basis metadata; konversi ke mg kali 1000), serta data per sajian. Pastikan kondisi produk. Null bukan nol. Jangan samakan berat garam dengan Garam (Natrium) dalam mg. Pisahkan data ODbL dengan data berlisensi lain, dokumentasikan atribusi dan share-alike jika berlaku. Jangan distribusikan data yang izinnya belum diketahui.

## Sumber (penelusuran 11 Desember 2026)
- https://www.nilaigizi.id/ — produk lokal, komposisi pada sejumlah produk, izin/bulk belum dikonfirmasi.
- https://gizipedia.id/products — katalog 248 menurut hasil indeks saat pemeriksaan, izin dan isi lengkap belum dikonfirmasi.
- https://cekbpom.pom.go.id/produk-pangan-olahan — pencarian registrasi/komposisi, bukan sumber angka natrium yang dijamin.
- https://fdc.nal.usda.gov/download-datasets/ — pilih Branded Foods, bukan Foundation. CC0/public domain; market_country dan barcode, periksa sodium mg dan kondisi. https://fdc.nal.usda.gov/GBFPD_Documentation/ .
- https://shelfpedia.com/id-id/data/ — 555 produk pada snapshot 1 Nov 2026, turunan OFF, ODbL, bukan tambahan independen. https://shelfpedia.com/id-id/sumber-dan-lisensi/ .
- https://www.fatsecret.co.id/kalori-gizi/ — rujukan manual, API/storage tergantung perjanjian, https://platform.fatsecret.com/api-editions .
- https://resolvetosavelives.org/healthier-food/global-nutrition-database/ndb/indonesia/ — 3.850 produk studi IPB (2019–20), minta data tingkat produk dan izin.
- https://www.cisdi.org/riset-dan-publikasi/publikasi/studi-nutrient-profile-models — studi >8.000 produk Indonesia 2026; akses mentah/izin belum tersedia. Mintel adalah sumber komersial terpisah.

## Input lokal
Pada Cari produk kemasan > Telaah data label tambahan, pilih JSON (<=5 MB, <=5.000 baris). Template kosong disediakan. Contoh struktur berikut SINTETIS, jangan diimpor sebagai data nyata. Satu barcode per file, UPC/EAN yang ekuivalen ditolak. Status izin adalah deklarasi penyusun, bukan konfirmasi legal. Source bisa referensi foto kemasan atau URL sumber yang sah, tanpa informasi pribadi. Format:
```json
{"schema_version":"1.0","records":[{"barcode":"0089686010947","name":"Contoh sintetis, bukan produk asli","brand":"","ingredients":"","sodium_mg":null,"basis":"serving","product_state":"as_sold","serving_size":null,"serving_unit":null,"source_type":"label_photo","source":"referensi foto yang diperiksa","source_date":"2026-12-11","permission":"personal_review","confirmed":true}]}
```
Basis: serving/package/100g/100ml. product_state: as_sold/as_prepared. Sodium: angka mg nonnegatif atau null; jangan menggunakan string, persen AKG atau gram garam. serving_size: angka positif atau null; serving_unit g/ml atau null jika ukuran null. Source_type label_photo/manufacturer/licensed_dataset. Permission personal_review/permission_confirmed/open_license. Confirmed true hanya setelah mencocokkan sumber, barcode, formulasi, basis dan satuan. Ingredients kosong berarti belum tersedia. Gunakan file terpisah untuk versi formulasi berbeda; jangan menimpa diam-diam. Tidak ada persistensi, merge, transfer catatan makan atau upload. File yang gagal satu baris ditolak seluruhnya. Pencarian nama/merek maksimal 30, barcode valid persis/padanan UPC/EAN. Hasil hanya telaah sementara.
