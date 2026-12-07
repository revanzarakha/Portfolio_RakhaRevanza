# Desain: Proyek Portofolio Analisis Penjualan dan Stok Ritel

Tanggal: 7 Desember 2026
Status: menunggu persetujuan

## 1. Ringkasan

Satu proyek portofolio mandiri yang mengolah data ritel publik (Kaggle) untuk menjawab pertanyaan bisnis penjualan dan stok, lalu menyajikannya dalam laporan dan dashboard Streamlit.

Tujuannya bukan menggantikan pengalaman kerja, melainkan menutup celah relevansi: memberi bukti bahwa Rakha bisa mengerjakan tugas inti posisi analis data dan administrasi gudang, meski pengalaman formalnya di bidang lain.

## 2. Kenapa proyek ini dibuat

Rakha melamar posisi Data Analyst, Business Analyst, dan admin gudang. Pengalaman formalnya hanya magang administratif 6 bulan di Satpol PP, tidak berhubungan dengan data. Yang hilang bukan durasi pengalaman, melainkan bukti kemampuan teknis yang relevan.

Sasaran yang diinginkan: rekruter berpikir "pengalaman lapangannya kurang, tapi layak dicoba karena project-nya relevan dan bisa dipertanggungjawabkan".

## 3. Sasaran pembaca portofolio

| Pembaca | Yang ingin mereka lihat |
|---|---|
| Rekruter Data Analyst | SQL, pembersihan data, analisis, visualisasi, kesimpulan |
| Rekruter Business Analyst | cara menerjemahkan pertanyaan bisnis jadi analisis |
| Rekruter admin gudang | pemahaman stok, titik pemesanan ulang, lead time, kedisiplinan dokumentasi |
| Pewawancara teknis | keputusan yang bisa dijelaskan, bukan hasil hafalan |

Prioritas: **Data Analyst utama, admin gudang pendukung**. Kalau waktu menipis, yang dipotong adalah kedalaman sisi gudang, bukan analisis penjualan. Sisi gudang tetap ada, minimal satu bagian berisi status stok dan prioritas restock.

## 4. Goals

1. Menghasilkan satu proyek yang bisa diceritakan 10 menit tanpa gugup.
2. Menggunakan SQL dan Excel/Sheets yang sudah dikuasai, ditambah Python untuk pembersihan dan grafik.
3. Menambah satu dashboard Streamlit yang bisa dibuka lewat tautan.
4. Semua angka bisa diverifikasi ulang oleh orang lain.
5. Rakha memahami setiap baris kode yang dipakai.

## 5. Non-goals

1. Bukan pengganti pengalaman kerja. Di CV masuk bagian Proyek, bukan Pengalaman.
2. Bukan proyek machine learning. Tidak ada prediksi, klasifikasi, atau model.
3. Bukan dashboard perusahaan sungguhan. Datanya publik, dan itu dinyatakan terbuka.
4. Bukan proyek berkelanjutan. Setelah selesai, tidak perlu dirawat.

## 6. Anti-goals (kalau terjadi, berarti gagal)

1. Dashboard cantik dengan angka yang tidak bisa dijelaskan.
2. Kode yang tidak bisa dijalankan ulang oleh orang lain.
3. Klaim alat yang tidak dipakai. Tidak ada Power BI, Tableau, Looker Studio, atau Generative AI.
4. Data yang dipalsukan agar grafiknya terlihat menarik.
5. Proyek yang menghabiskan waktu belajar SKD.

## 7. Batasan

| Batasan | Konsekuensi |
|---|---|
| Data publik Kaggle, lisensi harus dicek sebelum dipakai | kalau lisensi tidak jelas, ganti dataset |
| Tanpa Power BI, Tableau, Looker Studio, Generative AI | visualisasi memakai matplotlib dan Streamlit |
| Batasan SQL | hanya yang bisa dijelaskan Rakha: WHERE, JOIN, GROUP BY, HAVING, ORDER BY, LIMIT, DISTINCT, CASE WHEN. Tanpa window function, tanpa CTE, tanpa UNION. Kalau sebuah pertanyaan menuntut itu, pertanyaannya diganti |
| MySQL lokal dari Laragon | dashboard tidak boleh bergantung pada MySQL saat online |
| Kredensial database di `.env` | `.env` tidak pernah di-commit |
| Waktu belajar SKD tetap jalan | 45 menit TIU per hari sebelum kerja proyek |
| Palet warna mengikuti portofolio | warm white dan soft brown |

## 8. Pendekatan yang dipertimbangkan

| Opsi | Isi | Trade-off | Keputusan |
|---|---|---|---|
| A | Python untuk olah data dan grafik, SQL untuk analisis | Python bermakna, tanpa dashboard | tidak dipilih |
| B | A ditambah dashboard Streamlit | paling terlihat, kerja paling banyak | **dipilih** |
| C | Python hanya untuk grafik | paling cepat, sinyal Python lemah | tidak dipilih |

Alasan memilih B: Rakha sudah punya SQL dan Excel. Yang belum ada buktinya adalah Python dan visualisasi. Dashboard memberi dua hal sekaligus: skill Python yang nyata dan artefak yang bisa dilihat tanpa mengunduh file.

Risiko B adalah waktu dan kedalaman. Mitigasinya ada di bagian 10.

## 9. Bentuk proyek

### Data

Dataset Kaggle "Robins Inventory and sales" (`lifnindanishj`), tiga file:

| File | Isi | Baris |
|---|---|---|
| `product_table.csv` | katalog produk, kategori, harga pokok, harga jual, **titik pesan ulang** | 2.786 |
| `inventory_table.csv` | stok per batch, tanggal pesan dan tanggal terima, jumlah rusak dan terbuang | 4.154 |
| `sales_table.csv` | transaksi penjualan harian beserta diskon, pajak, dan metode bayar | 1.032.655 |

Lisensi **CC0 1.0 Public Domain**. Boleh dipakai, diubah, dan disebarkan ulang tanpa syarat.

### Kenapa dataset ini, bukan yang direncanakan semula

Dataset pertama yang dipilih, "Retail Sales & Inventory Dataset" (`mrayyanshehzad`), gagal di gerbang lisensi. Lisensinya **CC BY-ND 4.0**, yang melarang menyebarkan versi yang sudah diubah. Seluruh proyek ini justru membersihkan dan menurunkan data, dan dashboard-nya publik. Memakainya berarti melanggar lisensi.

Dua kandidat pengganti diperiksa dan ditolak:

| Dataset | Lisensi | Alasan ditolak |
|---|---|---|
| Inventory Optimization for Retail (`suvroo`) | MIT | tiga berkasnya hampir tidak punya produk dan toko yang sama, irisan ketiganya nol, sehingga tidak bisa digabung |
| Retail Store Inventory Forecasting (`anirudhchauhan`) | CC0 | strukturnya bagus, tetapi tidak punya titik pesan ulang dan tidak punya data batch, sehingga sisi gudang hilang |

Dataset yang akhirnya dipakai lolos tiga syarat: lisensi permisif, punya data penjualan dan stok yang saling terhubung, dan punya titik pesan ulang.

Konsekuensinya, data ini **tidak** punya nilai kosong, duplikat, atau label kategori berantakan seperti dataset pertama. Cerita pembersihan data bergeser: bukan membersihkan baris rusak, melainkan memeriksa apakah angka di dalamnya saling cocok. Justru di situ ditemukan dua masalah nyata, yaitu kolom status stok yang tidak sejalan dengan angka stok, dan lead time yang bernilai nol di seluruh batch.

Lisensi diverifikasi di tahap 0 sebelum apa pun dikerjakan. Dua hal yang dicek: boleh dipakai untuk analisis, dan boleh didistribusikan ulang.

Aturan data di repositori:

| Data | Di-commit? | Alasan |
|---|---|---|
| File mentah dari Kaggle | tidak | berkas penjualan 120 MB, menjaga repo tetap ringan |
| Data bersih penuh | ya, dalam bentuk `.csv.gz` | lisensi CC0 mengizinkan. Bentuk terkompresi menurunkan 106 MB menjadi 28 MB |
| Hasil query (CSV) | ya | ini karya sendiri, bukan data mentah |
| Grafik (PNG) | ya | karya sendiri |

Batas 100 MB per berkas yang diberlakukan GitHub membuat `sales.csv` (106 MB) tidak bisa di-commit apa adanya. Bentuk `.csv.gz` dibaca pandas tanpa pengaturan tambahan.

Kalau suatu saat lisensi berubah atau dashboard perlu tampil tanpa data penuh, dashboard tetap bisa menampilkan ringkasan dari `output/results/` saja. Cara mengunduh data asli ditulis di README.

### Alur kerja

```
CSV mentah
  -> Python: periksa, bersihkan, validasi
  -> CSV bersih
  -> MySQL: tabel, view, 12 sampai 15 query bisnis
  -> Python: grafik dari hasil query
  -> Laporan satu halaman
  -> Streamlit: dashboard interaktif dari CSV bersih
```

Dashboard sengaja membaca CSV hasil olahan, bukan MySQL. Alasannya, Streamlit Cloud tidak bisa menjangkau database lokal.

### Satu sumber kebenaran untuk angka

Ada dua jenis angka di dashboard, dan sumbernya harus jelas:

| Jenis angka | Sumber | Sifat |
|---|---|---|
| Temuan utama (total omset, jumlah SKU di bawah reorder point, dan sejenisnya) | CSV hasil query SQL di `output/results/` | dibaca apa adanya, tidak dihitung ulang |
| Angka untuk filter interaktif (misal pilih kategori lalu lihat tren) | data bersih di `data/processed/` | dihitung pandas saat itu |

Aturannya: angka yang muncul di laporan dan di dashboard untuk temuan yang sama harus berasal dari file hasil query yang sama. Untuk menjaganya, ada skrip `src/reconcile.py` yang membandingkan agregat pandas dengan agregat SQL dan menampilkan selisih. Kalau selisih bukan nol, ada yang salah dan tidak boleh dilanjutkan.

### Hasil yang diserahkan

| Artefak | Isi |
|---|---|
| Repositori publik | kode, SQL, data bersih, catatan |
| `README.md` | cara menjalankan ulang dari nol |
| `docs/data_dictionary.md` | arti setiap kolom |
| `docs/data_quality_notes.md` | masalah data yang ditemukan dan cara menanganinya |
| `docs/temuan.md` | 3 temuan dan 3 rekomendasi |
| `sql/` | skema dan seluruh query bisnis |
| `output/charts/` | grafik hasil |
| Dashboard Streamlit | tautan hidup |
| Lembar tanya jawab | 10 pertanyaan interview dan jawabannya |

## 10. Cara agar proyek bisa dipertanggungjawabkan

Ini bagian terpenting. Proyek yang tidak bisa dijelaskan lebih berbahaya daripada tidak punya proyek.

| Aturan | Alasan |
|---|---|
| Dikerjakan bertahap, satu tahap per sesi | supaya ada waktu memahami |
| Setiap tahap dijelaskan sebelum dijalankan | Rakha harus tahu kenapa, bukan cuma apa |
| Rakha menjalankan sendiri perintahnya | tangan harus pernah menyentuh |
| Setiap tahap diakhiri satu pertanyaan pemahaman | memastikan bukan sekadar menyalin |
| Commit dilakukan Rakha, dengan pesan sendiri | jejak kontribusi nyata |
| Lembar tanya jawab diisi di akhir | persiapan interview |

Kalau di tengah jalan Rakha tidak bisa menjelaskan satu bagian, bagian itu diulang. Tidak dilanjutkan.

## 11. Struktur folder

```
proyek-ritel-analytics/
  README.md
  requirements.txt
  .env.example
  data/
    raw/          (file Kaggle, tidak di-commit)
    processed/    (hasil bersih, di-commit)
  src/
    inspect.py
    clean.py
    load_mysql.py
    query.py
    charts.py
  sql/
    schema.sql
    business_questions.sql
  output/
    results/      (CSV hasil query)
    charts/       (PNG)
  docs/
    data_dictionary.md
    data_quality_notes.md
    temuan.md
    tanya_jawab.md
  app.py          (Streamlit)
```

Repositori terpisah dari situs portofolio, supaya terlihat sebagai proyek, bukan folder di dalam website. Situs portofolio hanya menautkan. Lokasinya `D:\proyek-ritel-analytics`, dan dokumen desain ini disalin ke `docs/superpowers/specs/` di dalamnya.

## 12. Rencana bertahap

| Tahap | Isi | Perkiraan |
|---|---|---|
| 0 | Siapkan library, unduh dataset, cek lisensi pakai dan redistribusi. Kalau gagal, cari dataset stok pengganti | 2 jam |
| 1 | Periksa data: jumlah baris, kolom, nilai kosong, duplikat. **Gerbang kelayakan:** pastikan ada cukup pola untuk 3 temuan. Kalau tidak, ganti dataset di titik ini, jangan lanjut | 2 jam |
| 2 | Bersihkan data dan tulis catatan kualitas data | 4 jam |
| 3 | Rancang skema MySQL dan impor data bersih | 2 jam |
| 4 | Tulis 12 sampai 15 query bisnis dan verifikasi angkanya | 5 jam |
| 5 | Buat grafik dengan matplotlib | 3 jam |
| 6 | Bangun dashboard Streamlit | 6 jam |
| 7 | Tulis laporan, README, data dictionary | 3 jam |
| 8 | Publikasikan, tautkan ke portofolio, susun tanya jawab | 2 jam |

Total sekitar 29 jam. Pada 1 jam per hari, sekitar 4 minggu. Pada 1,5 jam per hari, sekitar 3 minggu.

## 13. Risiko dan mitigasi

| Risiko | Mitigasi |
|---|---|
| Dataset tidak bisa diunduh, lisensinya tidak jelas, atau tidak ada pola | verifikasi di tahap 0 dan gerbang kelayakan di tahap 1. Cadangan berupa dataset stok lain, bukan data transaksi saja |
| Impor CSV ke MySQL gagal karena encoding atau tipe data | selesaikan di tahap 3, jangan lanjut sebelum bersih |
| Terlalu banyak waktu habis di Streamlit | dashboard dibuat setelah analisis dan grafik selesai |
| Angka tidak cocok antar file | setiap temuan diverifikasi manual sebagian |
| Waktu belajar SKD tersita | TIU 45 menit lebih dulu, proyek setelahnya |
| Rakha tidak bisa menjelaskan kode | satu pertanyaan pemahaman di akhir tiap tahap |

## 14. Definisi selesai

1. Repositori publik bisa dijalankan ulang dari nol mengikuti README.
2. Dashboard bisa dibuka lewat tautan publik.
3. Ada 12 sampai 15 query bisnis dengan hasil yang sudah diverifikasi.
4. Ada 3 temuan dan 3 rekomendasi yang masuk akal secara bisnis. Temuan boleh berasal dari penjualan, stok, atau kualitas data, asal bisa dijelaskan dampaknya bagi bisnis.
5. Data dictionary dan catatan kualitas data lengkap.
6. Rakha bisa menjelaskan setiap tahap tanpa melihat catatan.
7. Proyek tertaut dari situs portofolio dan CV.

## 15. Yang diserahkan ke pelaksana

1. Pemilihan grafik yang tepat untuk tiap temuan.
2. Susunan layout dashboard.
3. Penamaan kolom dan file yang konsisten.
4. Tingkat pembersihan data yang memadai, tidak berlebihan.
5. Isi lembar tanya jawab.

## 16. Keputusan setelah review desain

| Pertanyaan reviewer | Keputusan | Alasan |
|---|---|---|
| Apa yang dihitung sebagai temuan? | temuan boleh soal penjualan, stok, atau kualitas data, asal ada dampak bisnisnya | dataset latihan belum tentu punya pola permintaan yang kuat, jadi temuan operasional lebih jujur daripada memaksakan tren |
| Apakah dataset punya sinyal? | ada gerbang kelayakan di tahap 1 | lebih murah ganti dataset di jam ke-4 daripada di jam ke-20 |
| Sejauh mana SQL boleh dipakai? | sampai CASE WHEN, tanpa window function, CTE, dan UNION | harus bisa dijelaskan, dan pertanyaan yang menuntut itu diganti |
| Cadangan dataset | dataset Kaggle lain yang punya data stok, bukan UCI Online Retail II | Online Retail II tidak punya stok, sisi gudang akan hilang |
| Titik pemesanan ulang dihitung atau dibandingkan? | dibandingkan dengan nilai yang sudah ada di dataset | menghitung safety stock masuk ranah statistik, bertabrakan dengan non-goal dan menambah jam kerja |
| Lisensi dan redistribusi | data mentah tidak di-commit, hanya sampel dan hasil olahan | menghormati lisensi dan menjaga repo ringan |
| Sumber angka dashboard | hasil query untuk temuan, pandas untuk filter, dengan skrip rekonsiliasi | menghindari dua angka berbeda untuk hal yang sama |

Tidak ada pertanyaan yang tersisa untuk pemilik proyek. Semua di atas bisa diputuskan di tingkat pelaksana.

## 17. Revisi saat pelaksanaan

Proyek sudah dikerjakan sampai jadi di `D:\proyek-ritel-analytics`, terpisah dari situs portofolio. Bagian ini mencatat hal yang berubah dari rencana, supaya dokumen ini tidak berbohong tentang apa yang sebenarnya terjadi.

### Yang berubah

| Rencana | Kenyataan | Alasan |
|---|---|---|
| Dataset `mrayyanshehzad` | dataset `lifnindanishj` | gagal di gerbang lisensi CC BY-ND |
| Membersihkan nilai kosong dan duplikat | memeriksa apakah angka saling cocok | data pengganti tidak punya nilai kosong maupun duplikat |
| Reorder point dibandingkan dengan stok per produk | ternyata tidak ada produk di bawah ambang, lalu dipakai hari persediaan sebagai patokan kedua | perbandingan dengan reorder point saja tidak menghasilkan apa pun |
| Analisis lead time per supplier | dibuang | seluruh 4.154 batch punya lead time nol |
| Data bersih berupa `.csv` | `.csv.gz` | `sales.csv` berukuran 106 MB, melewati batas GitHub |

### 14 query yang akhirnya dipakai

| Berkas | Query |
|---|---|
| `01_sales.sql` | `omzet_per_bulan`, `omzet_per_kategori`, `top10_produk_omzet`, `pita_diskon`, `omzet_per_metode_bayar` |
| `02_products.sql` | `top10_produk_terlaris`, `margin_per_kategori`, `kategori_cakupan_penjualan` |
| `03_inventory.sql` | `sebaran_hari_persediaan`, `stok_menumpuk`, `stok_tipis`, `nilai_stok_per_kategori`, `umur_stok`, `stok_rusak_terbuang` |

### Temuan yang didapat

1. Titik pesan ulang tidak pernah memicu pesanan. Nol produk di bawah ambang, 1.341 produk justru tepat di angka ambang, dan seluruh 2.786 produk dinilai aman.
2. 577 produk punya persediaan 180 hari ke atas dan menahan 50,9 persen nilai stok. Nilai stok yang berumur di atas setahun mencapai 74,2 persen.
3. 129 produk punya persediaan di bawah 30 hari, terendah 8,7 hari, semuanya berstatus aman.
4. Potongan harga tidak terbukti menambah unit per transaksi. Hasil negatif, tetap dilaporkan.
5. Kolom `inventory_status` dari sistem asal tidak sejalan dengan angka stok, dan `lead_time_days` bernilai nol di seluruh batch.

### Status

| Tahap | Status |
|---|---|
| 0 sampai 9 | selesai, 28 test lulus, rekonsiliasi lima metrik selisih nol |
| Publikasi dashboard | belum, menunggu akun dan persetujuan pemilik |
| Tautan ke portofolio | belum, sengaja ditahan sampai pemilik paham kodenya |
| Bedah kode per fungsi | langkah berikutnya |

