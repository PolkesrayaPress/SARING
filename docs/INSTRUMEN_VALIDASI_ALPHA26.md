# Instrumen telaah ahli gizi dan UAT SARING
Versi target 0.7.8-alpha26 | Draf kosong, belum diuji validitas dan reliabilitas, tidak menyatakan persetujuan ahli.

## A. Telaah konten oleh ahli
Pemeriksa menggunakan kode R01, R02 dst., kompetensi yang relevan dicatat secara terpisah. Skala relevansi 1 tidak relevan, 2 perlu revisi besar, 3 relevan dengan revisi kecil, 4 relevan. Selain skor, jawab benar/salah/tidak dapat dipastikan untuk ketepatan ilmiah. Setiap kesalahan berdampak keselamatan atau angka wajib ditutup sebelum penggunaan publik; skor tinggi tidak meniadakan temuan kritis.

| ID | Aspek yang ditelaah | Skor 1–4 | Ketepatan | Bukti/koreksi |
|---|---|---|---|---|
| V01 | Acuan WHO dewasa, batas <2000 mg dan konteks bukan terapi | | | |
| V02 | Perbedaan garam, natrium, NaCl dan MSG | | | |
| V03 | Basis per 100 g BDD, per 100 mL, per sajian | | | |
| V04 | Identitas spesies, kondisi mentah/olah dan alias Dayak | | | |
| V05 | Kesesuaian angka natrium dengan tabel dan edisi sumber | | | |
| V06 | Nilai kosong berbeda dari nol, sumber proxy tidak dianggap pasti | | | |
| V07 | Perhitungan BDD tanpa pengurangan ganda | | | |
| V08 | Perhitungan natrium dan konversi takaran | | | |
| V09 | Simulasi resep dan kontribusi bahan, tidak menghitung dua kali | | | |
| V10 | Pengawetan/fermentasi tidak diberi saran pengurangan pengawet | | | |
| V11 | Porsi dari penimbangan, bukan tebakan foto | | | |
| V12 | Rencana makan tidak dianggap konsumsi aktual | | | |
| V13 | Kelengkapan dan ketidakpastian subtotal | | | |
| V14 | Bahasa edukasi, peringatan dan batasan medis | | | |
| V15 | Kesesuaian foto, keterangan dan hak publikasi | | | |

Form telaah per record: ID; sumber/edisi; halaman/tabel/kode; nama dan spesies; pengolahan; angka dan satuan; basis dan BDD; pembanding; metode analisis bila tersedia; temuan; keputusan (diterima/revisi/tahan); alasan; tanggal. Prioritaskan 33 baris SOURCE_TRACE_ALPHA26.csv, 69 pangan tanpa angka, 70 resep tanpa angka, proxy dan wadi. Tidak memaksakan pengisian null. Catat keputusan ahli pada file terpisah, jangan mengganti JSON tanpa persetujuan dan regresi.

Usulan 3–5 ahli yang kompetensinya sesuai (komposisi pangan, gizi masyarakat, pangan lokal dan pengolahan). I-CVI = jumlah ahli memberi 3/4 dibagi jumlah penilai valid. S-CVI/Ave = rata-rata I-CVI. Laporkan n dan data hilang per butir; kriteria penerimaan ditetapkan sebelum studi dan disetujui pembimbing, bukan setelah melihat skor. Ukuran panel kecil membatasi interpretasi. Tidak menghitung CVI sekarang karena belum ada data.

## B. UAT pengguna awam (data sintetis, pada HTTPS privat)
| ID | Tugas | Hasil yang diharapkan | Aktual/waktu/bantuan | Status |
|---|---|---|---|---|
| U01 | Temukan kepanjangan SARING dan batas penggunaan | Paham bukan diagnosis | | |
| U02 | Masukkan label 380 mg/saji, makan 2 sajian | 760 mg setelah konfirmasi | | |
| U03 | Masukkan 1 200 mg sebagai teks label | Petunjuk ditahan; cek label dan entri manual | | |
| U04 | Cari kalakai dan umbut rotan | Sumber dan kondisi dibedakan, tidak otomatis mengisi kandidat | | |
| U05 | Hitung berat 150 g, BDD 80%, natrium 250 mg/100g | 300 mg; tidak menerapkan BDD kembali | | |
| U06 | Coba simulasi resep dengan satu angka kosong | Tidak ada persentase pengurangan pasti | | |
| U07 | Pilih porsi pribadi sintetis, simpan, reload | Berat/foto tersimpan native; tidak menebak natrium | | |
| U08 | Buat menu pada tanggal tertentu | Menu bukan konsumsi; angka kosong ditahan | | |
| U09 | Ekspor cadangan, hapus data uji, pulihkan | Data uji kembali tanpa kehilangan catatan porsi/menu | | |
| U10 | Mode terang/gelap, navigasi keyboard dan layar sempit | Teks terbaca, kontrol dapat digunakan | | |
| U11 | Uji offline/reload PWA dan versi cache | Perilaku terdokumentasi; foto atlas mungkin tidak tersedia offline | | |
| U12 | Coba resep pengawetan yang ditahan | Tidak mengubah garam pengawet otomatis | | |

Isi berhasil mandiri/berhasil dengan bantuan/gagal; catat kesalahan, waktu detik, perangkat, browser, versi, hash dan catatan. Gunakan peserta dewasa, data sintetis, tanpa identitas atau rekam medis. Tidak melakukan penghapusan pada data produksi. Minta persetujuan peserta bila penelitian; ikuti prosedur etik institusi yang berlaku.

## C. Rencana evaluasi edukasi
Tujuan awal: keterpahaman label, perhitungan porsi, kemampuan mengenali ketidakpastian, bukan perubahan tekanan darah atau outcome klinis. Desain pilot pre/post dengan kode acak; instrumen 30 soal existing ditelaah isi dan tingkat kesulitan sebelum dipakai. Tentukan populasi, rekrutmen, sampel dan analisis dengan pembimbing; catat paparan edukasi, bantuan, data hilang dan potensi efek latihan. Laporkan skor pre/post, perubahan berpasangan dan interval ketidakpastian bila sesuai. N-Gain opsional: (post-pre)/(100-pre); tidak terdefinisi bila pre=100; laporkan jumlah kasus tersebut, jangan paksa nol. Pilot tanpa kontrol tidak membuktikan kausalitas. Tidak ada data peserta, skor, CVI, reliabilitas atau hasil studi dalam rilis ini.

## D. Gerbang rilis
Ahli menyetujui konten dan temuan keselamatan tertutup; pemilik memastikan hak data/foto; UAT native termasuk upgrade/backup/rollback lulus; dokumentasi selaras; pemilik memberikan persetujuan publikasi terpisah. Sampai itu, ALPHA CANDIDATE uji lokal/terbatas. Review ahli belum dilakukan.
