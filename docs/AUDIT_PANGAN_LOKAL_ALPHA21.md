# Audit pangan lokal SARING alpha21 (6 Desember 2026)
## Cakupan
Pemeriksaan aktual struktur katalog alpha20: 85 entri pangan (68 profil, 17 identitas saja), 16 angka natrium termasuk dua satuan penukar, 69 tanpa angka. 75 entri resep lintas edisi, 823 baris bahan, 5 angka natrium resep, 6 template dibatasi. Tidak ada perubahan pada JSON sumber. Audit bukan telaah ulang seluruh tabel kedua buku.
## 12 rujukan terpilih
Sumber: file unggahan `TKPI Final 30April2018 Katalog.pdf`, halaman PDF berbasis 1; nomor cetak = PDF - 8. Kolom NATRIUM, mg per 100 gram bagian dapat dimakan. Nilai dicek dari teks dan gambar baris tabel. Ini pembacaan dokumen sumber, bukan uji laboratorium independen.
| Kode | Nama sesuai tabel | Natrium mg/100 g BDD | PDF/cetak | Sumber tabel |
|---|---|---:|---|---|
| DR099 | Kalakai, segar | 7 | 39/31 | KZGMI-2001 |
| DR105 | Kecombrang, segar | 47 | 39/31 | KZGPI-1990 |
| DR138 | Rebung, segar | 3 | 40/32 | KZGMI-2001 |
| DR152 | Tekokak, segar | 3 | 41/33 | DABM-1964 |
| DR155 | Terong asam, segar | 3 | 41/33 | KZGMI-2001 |
| DR165 | Umbut rotan | 8 | 41/33 | KZGMI-2001 |
| DP055 | Sayur umbut rotan | 256 | 44/36 | KZGMI-2001 |
| GR011 | Ikan baung, segar | 32 | 57/49 | KZGMI-2001 |
| GR013 | Ikan Belida, segar | 41 | 57/49 | KZGMI-2001 |
| GR053 | Ikan patin, segar | 77 | 59/51 | KZGMI-2001 |
| GR056 | Ikan saluang, segar | 51 | 59/51 | KZGMI-2001 |
| GP055 | Betok wadi, masakan | 69 | 62/54 | KZGMI-2001 |

Semua 12 baris tersedia sebagai indeks rujukan, tidak menambah jumlah 19.161 entri utama. Sebagian sudah tersedia dalam TKPI/AndraFarm lama tetapi ada perbedaan ID atau nilai kosong akibat konflik ekstraksi. Tidak merekonsiliasi otomatis versi tersebut. Nama segar, masakan, ikan asin, fermentasi dan satuan penukar tidak saling menggantikan. Contoh angka sumber 69 untuk betok wadi tidak dapat digeneralisasi. Sumber tidak memberi hak identifikasi spesies atau penilaian keamanan pangan liar.

## Penelusuran literatur eksternal (bukan nilai yang diimpor)
- Chotimah dkk. (2022), Biodiversitas 23:5367–5372, https://www.smujo.id/biodiv/article/view/9605. Abstrak menunjukkan beberapa spesies Stenochlaena di Kalimantan Tengah. Tidak digunakan untuk menyetarakan spesies atau menambah natrium.
- Petrus dkk. (2013), International Food Research Journal 20(2):933–939, https://scholar.ub.ac.id/en/publications/physicochemical-characteristics-sensory-acceptability-and-microbi/ . Abstrak melaporkan kadar garam Wadi Betok pada sampel Kalimantan Selatan bervariasi 2,39–13,68%. Bukan nilai natrium yang dapat langsung dipakai untuk masakan pengguna. Tidak ada konversi ke angka natrium, tidak ada usulan mengubah pengawetan.
- Kajian mineral Kalakai, IPB, https://repository.ipb.ac.id/handle/123456789/59804 . Kandidat telaah lanjutan; belum digunakan untuk angka baru.

## Keputusan dan antrean telaah
1. Prioritaskan identitas spesies, bagian pangan, cara olah, basis berat, satuan, metode analisis dan sumber primer. Variasi ejaan hanya untuk pencarian; kandidat referensi dipilih pengguna, bukan pencocokan nutrien otomatis. Hindari menyamakan buah cempedak dan mandai, ikan segar dan wadi, daun dan umbi singkong. Tidak menggunakan nilai segar untuk ikan asin/olahan.
2. Kaji 69 entri tanpa angka dan 70 profil resep tanpa angka. Jangan mengisi angka nol atau memindahkan nilai dari pangan mirip tanpa bukti. Prioritaskan pangan yang sering digunakan dan sumber natrium tersembunyi. Validasi ahli gizi, hak redistribusi, transkripsi lengkap, dan hosting masih terbuka.
