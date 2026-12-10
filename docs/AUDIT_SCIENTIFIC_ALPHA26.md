# Audit kesiapan ilmiah SARING v0.7.8-alpha26
8 Desember 2026 | POLKESRAYA v2.1-alpha1 | Telaah oleh satu model, bukan penilaian ahli independen.

## Acuan dan batas
WHO Sodium reduction: https://www.who.int/news-room/fact-sheets/detail/sodium-reduction (diperiksa pada batch ini); guideline https://www.who.int/publications/i/item/9789241504836/. Acuan umum dewasa <2.000 mg natrium per hari; ekuivalen sekitar 5 g garam. Anak membutuhkan penyesuaian menurut kebutuhan energi. Konversi 400 mg/g garam adalah pendekatan WHO, bukan identik dengan 393 mg/g NaCl murni dalam contoh kimia. Tidak untuk terapi individual. Referensi komposisi bukan hasil lab makanan pengguna. Tidak ada validasi klaim klinis, klaim BPOM, rekomendasi medis atau substitusi garam baru.

## Audit struktur aktual
| Katalog | Jumlah | Angka | Null |
|---|---:|---:|---:|
| Referensi pangan awal | 9810 | 8837 | 973 |
| Pangan Dayak | 85 | 16 | 69 |
| Produk | 9266 | 0 | 9266 |
| Resep Dayak (terpisah) | 75 | 5 | 70 |

19.161 adalah entri pangan + produk, bukan jenis unik. 75 resep tidak termasuk angka itu. Pemeriksaan JSON: 9.970 ID unik lintas pangan dan resep; 9.266 barcode string unik. Tidak ada nilai sodium_mg negatif/nonfinite/di atas batas 100.000 pada katalog yang diperiksa. 227 nol pada katalog pangan awal tidak membuktikan nilai sebenarnya nol; jangan diganti massal, telaah sumber. Audit tidak menguji ulang seluruh nilai terhadap upstream. Rincian: DATA_AUDIT_ALPHA26.json.

## Pencocokan sumber terpilih
SOURCE_TRACE_ALPHA26.csv mencatat 21 angka natrium dari dua buku: 6 pangan dan 2 resep DOCX 2026 (pembacaan sel tabel); 10 pangan dan 3 resep PDF 2025 (teks dan pemeriksaan visual baris). Semua angka cocok dengan katalog. 12 indeks TKPI juga cocok dengan kolom natrium, diperiksa dari kode, halaman, header tabel dan render baris. Ini 33 pemeriksaan sumber, bukan 33 pangan unik atau 33 hasil lab. Sumber asli tidak dibundel; hash tercatat di JSON. Tidak menyatakan basis berat/BDD, spesies, metode analisis, pemasakan, ketepatan seluruh komponen gizi atau resep sudah diverifikasi. Basis katalog buku tetap memerlukan pemeriksaan.

## Temuan dan tindakan
| ID | Prioritas | Temuan | Tindakan |
|---|---|---|---|
| S26-01 | High | Parser lama mengambil 120 dari -120 mg dan dapat mengambil 200 dari 1 200 mg | Perbaikan parser dan tes RED/GREEN; angka eksplisit tetap harus dikonfirmasi |
| S26-02 | High | 69/85 pangan lokal dan 70/75 resep tanpa angka natrium | Pertahankan null; tidak menebak, tidak menyatakan menu lengkap |
| S26-03 | High | Wadi Betok 69 mg/100 g sumber masakan tidak mewakili seluruh wadi; profil resep Wadi Patin 1500 mg/porsi bukan angka universal | Tetap kandidat telaah; verifikasi jenis, garam, fermentasi dan basis; jangan reformulasi pengawet |
| S26-04 | High | Kanjat memakai oyong sebagai padanan; dua angka satuan penukar terpisah dari 100 g | Jangan perlakukan proxy sebagai hasil analisis spesies; periksa unit dan berat penukar |
| S26-05 | Medium | 19 entri pangan tanpa origin eksplisit: 17 identitas saja dan dua profil Belimbing Wuluh | Tetap terhubung ke referensi buku; minta asal data dari penulis |
| S26-06 | Medium | Nol sumber, BDD, kadar air, perbedaan edisi, ketepatan 823 baris bahan dan seluruh makro/mikro belum diaudit penuh | Telaah ahli menggunakan record ID; tidak mengubah angka |
| S26-07 | High | Hak redistribusi TKPI, NutriSurvey, AndraFarm, CSV produk, buku/foto belum jelas; 119 foto pending | Tetap lokal/terbatas; tidak unggah ke repo publik |
| S26-08 | High | Native IndexedDB, PWA, studi pengguna dan validasi ahli belum terlaksana | UAT di HTTPS privat/berizin, persetujuan ahli dan owner |

## Parser dan hasil uji
Parser ini hanya petunjuk dari teks, bukan OCR atau pembaca struktur label lengkap. Nilai ambigu (tanda, rentang, pemisah angka, desimal) ditahan untuk entri manual. Nilai eksplisit seperti 0 mg dan 120mg tetap dapat menjadi petunjuk. Basis, takaran saji dan identitas produk tetap wajib diverifikasi pengguna. Regex tidak menjamin dapat menafsirkan seluruh variasi label. Tidak ada perubahan rumus, data, foto, penyimpanan atau UI.
