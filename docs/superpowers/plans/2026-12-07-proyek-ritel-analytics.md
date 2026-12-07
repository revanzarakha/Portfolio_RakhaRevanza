# Rencana Implementasi: Proyek Portofolio Analisis Penjualan dan Stok Ritel

> **Untuk pelaksana:** Gunakan `superpowers:executing-plans` untuk mengerjakan rencana ini tahap demi tahap. Setiap langkah punya kotak centang (`- [ ]`).

**Goal:** Membangun satu proyek portofolio publik yang mengolah data ritel Kaggle menjadi analisis SQL, grafik, laporan, dan dashboard Streamlit yang bisa dipertanggungjawabkan pemiliknya.

**Architecture:** Python memeriksa dan membersihkan tiga CSV mentah, lalu menulis CSV bersih. CSV bersih dimuat ke MySQL untuk menjawab 14 pertanyaan bisnis, hasilnya disimpan sebagai CSV. Python menggambar grafik dari hasil itu, dan Streamlit membaca CSV bersih serta hasil query untuk dashboard. Skrip rekonsiliasi memastikan angka pandas dan SQL tidak berbeda.

**Tech Stack:** Python 3.12, pandas, matplotlib, streamlit, SQLAlchemy, PyMySQL, python-dotenv, pytest, MySQL 8 (Laragon).

**Spec:** `D:\Portfolio_IT_Rakha\docs\superpowers\specs\2026-12-07-proyek-ritel-analytics-design.md`

## Global Constraints

- Lokasi proyek: `D:\proyek-ritel-analytics`, repositori git sendiri.
- SQL hanya boleh memakai: `SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`, `DISTINCT`, `CASE WHEN`, fungsi agregat, dan fungsi tanggal sederhana. Tanpa window function, CTE, `UNION`, atau subquery bertingkat.
- Tidak ada klaim Power BI, Tableau, Looker Studio, atau Generative AI di kode, dokumen, maupun dashboard.
- Data mentah dari Kaggle tidak di-commit. Hanya sampel 200 baris dan data olahan.
- `.env` tidak pernah di-commit. Kredensial MySQL lewat `.env`.
- Palet: warm white `#fbfaf7`, soft brown `#98643c`.
- Semua teks antarmuka dan dokumen berbahasa Indonesia, tanpa tanda pisah panjang (em dash).
- Setiap angka yang muncul di laporan dan dashboard harus berasal dari `output/results/`.
- Setiap tahap diakhiri satu pertanyaan pemahaman ke Rakha sebelum lanjut.

## Review Focus

1. **Pemisah dan encoding CSV tidak standar** (titik koma, BOM, kutip tak seimbang). Pembaca harus mendeteksi otomatis, bukan mengasumsikan koma. Test di Task 1.
2. **`units_sold` negatif adalah retur, bukan penjualan.** Kalau dijumlahkan mentah, omzet bisa turun atau tanda salah. Test di Task 2.
3. **`sku_id` ganda atau tidak dikenal** antara penjualan dan katalog. Harus dibuang dan dicatat, bukan dibiarkan membuat JOIN menggandakan baris. Test di Task 2 dan Task 3.
4. **`lead_time_days` kosong** membuat perbandingan stok dan reorder point menyesatkan. Harus dipisahkan dan dilaporkan. Test di Task 2.
5. **Angka dashboard berbeda dari angka SQL.** Dua perhitungan independen untuk metrik yang sama. Test rekonsiliasi di Task 6.

---

## Struktur File

| File | Tanggung jawab |
|---|---|
| `src/config.py` | path, nama file mentah, konstanta palet |
| `src/inspect_data.py` | profil data mentah: baris, kolom, kosong, duplikat |
| `src/clean.py` | pembersihan tiga tabel, penulisan CSV bersih |
| `src/db.py` | skema MySQL, pemuatan data, cek jumlah baris |
| `src/queries.py` | menjalankan file SQL, menyimpan hasil ke CSV |
| `src/charts.py` | grafik dari hasil query |
| `src/reconcile.py` | membandingkan agregat pandas dengan SQL |
| `sql/schema.sql` | DDL tiga tabel dan satu view |
| `sql/01_sales.sql` sampai `sql/04_inventory.sql` | pertanyaan bisnis |
| `app.py` | dashboard Streamlit |
| `tests/` | test pytest |

---

### Task 0: Siapkan repositori dan gerbang dataset

**Files:**
- Create: `D:\proyek-ritel-analytics\.gitignore`
- Create: `D:\proyek-ritel-analytics\requirements.txt`
- Create: `D:\proyek-ritel-analytics\.env.example`
- Create: `D:\proyek-ritel-analytics\README.md` (kerangka)
- Create: `D:\proyek-ritel-analytics\data\raw\.gitkeep`
- Create: `D:\proyek-ritel-analytics\docs\license.md`

**Interfaces:**
- Produces: struktur folder yang dipakai semua task berikutnya.

- [ ] **Step 1: Buat folder dan repositori**

```bash
cd /d
mkdir proyek-ritel-analytics
cd proyek-ritel-analytics
git init
mkdir -p data/raw data/processed output/results output/charts src sql tests/fixtures docs
```

- [ ] **Step 2: Tulis `.gitignore`**

Isi minimal: `data/raw/*`, `!data/raw/.gitkeep`, `.env`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.venv/`.

- [ ] **Step 3: Tulis `requirements.txt`**

```
pandas==2.2.*
matplotlib==3.9.*
streamlit==1.40.*
SQLAlchemy==2.0.*
PyMySQL==1.1.*
python-dotenv==1.0.*
pytest==8.3.*
```

- [ ] **Step 4: Pasang library**

Run: `python -m pip install -r requirements.txt`
Expected: selesai tanpa error.

- [ ] **Step 5: Unduh dataset**

Unduh manual dari Kaggle `mrayyanshehzad/retail-sales-and-inventory-dataset`, letakkan tiga CSV di `data/raw/`. Kalau nama file berbeda dari dugaan, catat nama aslinya.

- [ ] **Step 6: Catat lisensi**

Tulis `docs/license.md` berisi: nama dataset, URL, nama pemilik, jenis lisensi, dan dua kalimat: boleh dipakai untuk analisis atau tidak, boleh didistribusikan ulang atau tidak.

- [ ] **Step 7: Commit**

```bash
git add .gitignore requirements.txt .env.example README.md docs/license.md
git commit -m "chore: scaffold proyek dan catat lisensi dataset"
```

---

### Task 1: Profil data mentah dan gerbang kelayakan

**Files:**
- Create: `src/config.py`
- Create: `src/inspect_data.py`
- Create: `tests/test_inspect.py`

**Interfaces:**
- Produces: `config.RAW_DIR: Path`, `config.PROCESSED_DIR: Path`, `config.RESULTS_DIR: Path`, `config.CHART_DIR: Path`, `config.RAW_FILES: dict[str, str]` dengan kunci `skus`, `sales`, `inventory`.
- Produces: `inspect_data.profile(csv_path: Path) -> dict` dengan kunci `rows`, `cols`, `columns`, `nulls` (dict kolom ke jumlah), `duplicates` (int).
- Produces: `output/profile.json`.

- [ ] **Step 1: Tulis test dengan CSV uji**

`tests/fixtures/kotor.csv` berisi 3 baris, 1 nilai kosong, dan 1 baris duplikat.

```python
def test_profile_menghitung_kosong_dan_duplikat():
    hasil = profile(Path("tests/fixtures/kotor.csv"))
    assert hasil["rows"] == 3
    assert sum(hasil["nulls"].values()) == 1
    assert hasil["duplicates"] == 1
```

- [ ] **Step 2: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_inspect.py -v`
Expected: FAIL, `profile` belum ada.

- [ ] **Step 3: Implementasikan `profile`**

Gunakan `pandas.read_csv` dengan `sep=None, engine="python"` supaya pemisah terdeteksi otomatis, dan `encoding_errors="replace"`. Hitung duplikat seluruh baris.

- [ ] **Step 4: Jalankan test, pastikan lulus**

Run: `python -m pytest tests/test_inspect.py -v`
Expected: PASS.

- [ ] **Step 5: Profil ketiga file asli**

Run: `python -m src.inspect_data`
Expected: `output/profile.json` berisi tiga entri sesuai `config.RAW_FILES`.

- [ ] **Step 6: Gerbang kelayakan**

Rakha membaca `output/profile.json` lalu menjawab tiga hal: apakah ada kolom tanggal, apakah ada variasi penjualan yang wajar, apakah ada data stok. Kalau salah satu tidak ada, ganti dataset di titik ini.

- [ ] **Step 7: Commit**

```bash
git add src/config.py src/inspect_data.py tests/ output/profile.json
git commit -m "feat: profil data mentah dan gerbang kelayakan"
```

---

### Task 2: Pembersihan data

**Files:**
- Create: `src/clean.py`
- Create: `tests/test_clean.py`
- Create: `docs/data_quality_notes.md`
- Produces: `data/processed/skus.csv`, `data/processed/sales.csv`, `data/processed/inventory.csv`

**Interfaces:**
- Produces: `clean.load_raw() -> dict[str, DataFrame]`
- Produces: `clean.clean_skus(df) -> DataFrame`
- Produces: `clean.clean_sales(df, valid_skus: set) -> DataFrame`
- Produces: `clean.clean_inventory(df, valid_skus: set) -> DataFrame`
- Produces: `clean.write_processed(skus, sales, inventory) -> None`

- [ ] **Step 1: Tulis test invarian**

```python
def test_sales_tidak_punya_sku_asing():
    assert set(sales["sku_id"]) <= set(skus["sku_id"])

def test_sales_tidak_duplikat_tanggal_sku():
    assert not sales.duplicated(["date", "sku_id"]).any()

def test_retur_tetap_negatif_dan_ditandai():
    assert (sales["units_sold"] < 0).sum() == sales["is_return"].sum()

def test_kategori_tidak_ada_yang_kosong():
    assert skus["category"].isna().sum() == 0

def test_inventory_lead_time_kosong_dipisah():
    assert inventory["lead_time_days"].isna().sum() == lead_time_kosong
```

- [ ] **Step 2: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_clean.py -v`
Expected: FAIL, fungsi belum ada.

- [ ] **Step 3: Implementasikan pembersihan**

Aturan yang mengikat:
1. `sku_id` dan kategori dirapikan spasi dan kapitalisasinya.
2. Baris penjualan dengan `sku_id` di luar katalog dibuang dan dihitung.
3. Duplikat `(date, sku_id)` dihapus, jumlahnya dicatat.
4. Kolom baru `is_return = units_sold < 0`. Retur tidak dibuang.
5. `lead_time_days` kosong diisi median per kategori, tetapi jumlah aslinya dicatat.

- [ ] **Step 4: Jalankan test, pastikan lulus**

Run: `python -m pytest tests/test_clean.py -v`
Expected: PASS.

- [ ] **Step 5: Tulis CSV bersih dan catatan kualitas data**

Run: `python -m src.clean`
Expected: tiga CSV di `data/processed/`, dan `docs/data_quality_notes.md` berisi jumlah baris dibuang, duplikat, retur, dan nilai kosong per kolom.

- [ ] **Step 6: Commit**

```bash
git add src/clean.py tests/ data/processed/ docs/data_quality_notes.md
git commit -m "feat: bersihkan data dan catat kualitas data"
```

---

### Task 3: Skema MySQL dan pemuatan data

**Files:**
- Create: `sql/schema.sql`
- Create: `src/db.py`
- Create: `tests/test_db.py`

**Interfaces:**
- Produces: `db.get_engine() -> Engine` membaca `DATABASE_URL` dari `.env`.
- Produces: `db.create_schema(engine, path: Path) -> None`
- Produces: `db.load_processed(engine, folder: Path) -> dict[str, int]` mengembalikan jumlah baris per tabel.
- Produces: tabel `skus`, `sales`, `inventory`, dan view `v_stock_status`.

- [ ] **Step 1: Tulis `sql/schema.sql`**

Tiga tabel dengan kunci primer `(date, sku_id)` untuk `sales` dan `inventory`, serta `sku_id` untuk `skus`. View `v_stock_status` menggabungkan inventory dan skus, berisi kolom `sku_id`, `category`, `on_hand_units`, `reorder_point`, `lead_time_days`, dan `status` dengan `CASE WHEN` bernilai `Kosong`, `Di bawah titik pesan`, atau `Aman`.

- [ ] **Step 2: Tulis test jumlah baris**

```python
def test_jumlah_baris_sama_dengan_csv():
    assert counts["sales"] == len(pd.read_csv(PROCESSED / "sales.csv"))
```

- [ ] **Step 3: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_db.py -v`
Expected: FAIL, `db` belum ada.

- [ ] **Step 4: Implementasikan `db.py`**

Gunakan `SQLAlchemy` dan `pandas.to_sql(if_exists="append")` setelah skema dibuat. `create_schema` menjalankan isi `schema.sql` dengan `text()`.

- [ ] **Step 5: Jalankan test, pastikan lulus**

Run: `python -m pytest tests/test_db.py -v`
Expected: PASS, jumlah baris cocok.

- [ ] **Step 6: Commit**

```bash
git add sql/schema.sql src/db.py tests/test_db.py
git commit -m "feat: skema MySQL dan pemuatan data bersih"
```

---

### Task 4: 14 pertanyaan bisnis

**Files:**
- Create: `sql/01_sales.sql`, `sql/02_products.sql`, `sql/03_customers_waktu.sql`, `sql/04_inventory.sql`
- Create: `src/queries.py`
- Create: `tests/test_queries.py`

**Interfaces:**
- Produces: `queries.run_all(engine, sql_dir: Path, out_dir: Path) -> dict[str, DataFrame]`
- Format file SQL: setiap query dipisah baris `-- name: <nama_query>`.
- Produces: `output/results/<nama_query>.csv`.

**Daftar query yang wajib ada (14):**

| Nama | Pertanyaan |
|---|---|
| `omzet_per_bulan` | total omzet tiap bulan |
| `omzet_per_kategori` | kategori penyumbang omzet terbesar |
| `top10_produk_omzet` | 10 produk dengan omzet tertinggi |
| `efek_promo` | omzet hari promo dibanding hari biasa |
| `pola_hari` | omzet per hari dalam seminggu |
| `retur_per_kategori` | rasio retur per kategori |
| `kategori_tanpa_penjualan` | kategori yang tidak pernah terjual |
| `sku_di_bawah_reorder` | SKU dengan stok di bawah titik pesan ulang |
| `risiko_kosong` | SKU di bawah reorder point dengan lead time terpanjang |
| `overstock` | SKU dengan stok jauh di atas kebutuhan |
| `lead_time_per_kategori` | rata-rata lead time per kategori |
| `nilai_stok_per_kategori` | nilai stok (stok kali harga) per kategori |
| `hari_persediaan` | perkiraan hari persediaan tiap SKU dari rata-rata penjualan |
| `penjualan_tinggi_stok_rendah` | SKU laris tetapi stoknya tipis |

- [ ] **Step 1: Tulis test bentuk hasil**

```python
def test_semua_query_menghasilkan_baris():
    hasil = queries.run_all(engine, SQL_DIR, tmp_path)
    assert len(hasil) == 14
    for nama, df in hasil.items():
        assert len(df) > 0, nama
        assert df.columns.is_unique, nama
```

- [ ] **Step 2: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_queries.py -v`
Expected: FAIL, `queries` belum ada.

- [ ] **Step 3: Tulis empat file SQL**

Semua memakai konstruksi yang diizinkan. `hari_persediaan` dihitung dengan `JOIN` dan `GROUP BY`, lalu pembagian di `SELECT`. Untuk peringkat, gunakan `ORDER BY ... LIMIT`, bukan window function.

- [ ] **Step 4: Implementasikan `queries.py`**

Pisahkan isi file dengan penanda `-- name:`. Jalankan tiap potongan, simpan ke CSV dengan `index=False`.

- [ ] **Step 5: Jalankan test dan verifikasi manual**

Run: `python -m pytest tests/test_queries.py -v`
Expected: PASS, 14 hasil.
Lalu hitung manual satu query (misal omzet satu bulan) dan cocokkan angkanya.

- [ ] **Step 6: Commit**

```bash
git add sql/ src/queries.py tests/test_queries.py output/results/
git commit -m "feat: 14 pertanyaan bisnis dan hasil query"
```

---

### Task 5: Grafik

**Files:**
- Create: `src/charts.py`
- Create: `tests/test_charts.py`

**Interfaces:**
- Produces: `charts.make_all(results_dir: Path, out_dir: Path) -> list[Path]`
- Lima grafik: tren omzet bulanan (garis), omzet per kategori (batang), top 10 produk (batang horizontal), status stok per kategori (batang bertumpuk), dan lead time per kategori (batang).

- [ ] **Step 1: Tulis test jumlah dan ukuran berkas**

```python
def test_menghasilkan_lima_png(tmp_path):
    paths = charts.make_all(RESULTS_DIR, tmp_path)
    assert len(paths) == 5
    assert all(p.suffix == ".png" and p.stat().st_size > 5000 for p in paths)
```

- [ ] **Step 2: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_charts.py -v`
Expected: FAIL.

- [ ] **Step 3: Implementasikan grafik**

Gunakan `matplotlib` dengan palet `#fbfaf7` untuk latar dan `#98643c` untuk seri utama. Setiap grafik punya judul dan label sumbu berbahasa Indonesia. Simpan `dpi=150`.

- [ ] **Step 4: Jalankan test, pastikan lulus**

Run: `python -m pytest tests/test_charts.py -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/charts.py tests/test_charts.py output/charts/
git commit -m "feat: lima grafik hasil analisis"
```

---

### Task 6: Rekonsiliasi angka

**Files:**
- Create: `src/reconcile.py`
- Create: `tests/test_reconcile.py`

**Interfaces:**
- Produces: `reconcile.compare(results: dict[str, DataFrame], processed: dict[str, DataFrame]) -> DataFrame` dengan kolom `metrik`, `nilai_sql`, `nilai_pandas`, `selisih`.
- Metrik yang dibandingkan: total omzet, jumlah baris penjualan, total unit terjual bersih, dan jumlah SKU di bawah reorder point.

- [ ] **Step 1: Tulis test selisih nol**

```python
def test_tidak_ada_selisih():
    df = reconcile.compare(results, processed)
    assert (df["selisih"].abs() < 1e-6).all()
```

- [ ] **Step 2: Jalankan test, pastikan gagal**

Run: `python -m pytest tests/test_reconcile.py -v`
Expected: FAIL.

- [ ] **Step 3: Implementasikan `reconcile.py`**

Hitung ulang keempat metrik dengan pandas dari data bersih, bandingkan dengan hasil SQL. Jangan membulatkan sebelum membandingkan. Cetak tabel ke layar.

- [ ] **Step 4: Jalankan test, pastikan lulus**

Run: `python -m pytest tests/test_reconcile.py -v`
Expected: PASS. Kalau gagal, perbaiki sumber selisih, jangan melonggarkan toleransi.

- [ ] **Step 5: Commit**

```bash
git add src/reconcile.py tests/test_reconcile.py
git commit -m "feat: rekonsiliasi angka pandas dan SQL"
```

---

### Task 7: Dashboard Streamlit

**Files:**
- Create: `app.py`
- Create: `.streamlit/config.toml`

**Interfaces:**
- Consumes: `data/processed/*.csv` untuk filter, `output/results/*.csv` untuk temuan.
- Produces: aplikasi dengan tiga tab: Ringkasan, Penjualan, Stok.

- [ ] **Step 1: Tulis konfigurasi tema**

`.streamlit/config.toml` dengan `backgroundColor = "#fbfaf7"` dan `primaryColor = "#98643c"`.

- [ ] **Step 2: Bangun tiga tab**

Tab Ringkasan menampilkan empat angka utama dari `output/results/`. Tab Penjualan punya filter kategori dan menampilkan tren bulanan. Tab Stok menampilkan tabel SKU di bawah reorder point, diurutkan dari risiko terbesar.

- [ ] **Step 3: Jalankan lokal**

Run: `streamlit run app.py`
Expected: terbuka di browser, ketiga tab tampil, filter mengubah grafik.

- [ ] **Step 4: Cocokkan angka dengan hasil query**

Buka `output/results/omzet_per_kategori.csv`, bandingkan dengan angka di tab Ringkasan. Harus identik.

- [ ] **Step 5: Commit**

```bash
git add app.py .streamlit/config.toml
git commit -m "feat: dashboard Streamlit tiga tab"
```

---

### Task 8: Dokumentasi dan publikasi

**Files:**
- Create: `README.md` (lengkap)
- Create: `docs/data_dictionary.md`
- Create: `docs/temuan.md`

**Interfaces:**
- Consumes: semua hasil dari task sebelumnya.

- [ ] **Step 1: Tulis `docs/data_dictionary.md`**

Satu baris per kolom di ketiga tabel: nama, tipe, arti, dan apakah boleh kosong.

- [ ] **Step 2: Tulis `docs/temuan.md`**

Tiga temuan dan tiga rekomendasi. Tiap temuan wajib menyebut angka, file sumbernya di `output/results/`, dan dampak bisnisnya. Temuan boleh soal penjualan, stok, atau kualitas data.

- [ ] **Step 3: Tulis `README.md`**

Berisi: tujuan proyek, sumber data dan lisensi, cara menjalankan dari nol, struktur folder, daftar 14 pertanyaan, dan tautan dashboard.

- [ ] **Step 4: Uji jalan ulang dari nol**

Hapus database, jalankan urutan perintah di README dari awal. Expected: semua langkah berhasil tanpa pengetahuan tambahan.

- [ ] **Step 5: Publikasikan dashboard**

Deploy ke Streamlit Community Cloud dari repositori GitHub. Expected: tautan publik bisa dibuka di ponsel.

- [ ] **Step 6: Tautkan ke portofolio**

Tambahkan kartu proyek di `D:\Portfolio_IT_Rakha\projects.html` dan satu baris di CV. Sebutkan peran: proyek mandiri, data publik.

- [ ] **Step 7: Commit**

```bash
git add README.md docs/
git commit -m "docs: README, data dictionary, dan temuan"
```

---

### Task 9: Lembar tanya jawab

**Files:**
- Create: `docs/tanya_jawab.md`

**Interfaces:**
- Consumes: seluruh keputusan di task sebelumnya.

- [ ] **Step 1: Tulis 10 pertanyaan**

Wajib mencakup: kenapa data publik, kenapa memilih 14 pertanyaan itu, bagaimana menangani retur, bagaimana menangani data kosong, kenapa memakai MySQL dan bukan Excel saja, apa temuan terpenting, apa yang akan dilakukan berbeda, bagaimana memastikan angka benar, apa keterbatasan analisis, dan apa langkah berikutnya.

- [ ] **Step 2: Jawab dengan kata sendiri**

Setiap jawaban maksimal 5 kalimat, menyebut file atau angka konkret.

- [ ] **Step 3: Uji lisan**

Rakha menjawab 10 pertanyaan tanpa melihat catatan. Yang tidak bisa dijawab, ditandai dan diulang.

- [ ] **Step 4: Commit**

```bash
git add docs/tanya_jawab.md
git commit -m "docs: lembar tanya jawab interview"
```

---

## Verifikasi Akhir

- [ ] `python -m pytest tests/ -v` semua lulus.
- [ ] `python -m src.reconcile` menunjukkan selisih nol untuk keempat metrik.
- [ ] Dashboard publik bisa dibuka dan angkanya sama dengan `output/results/`.
- [ ] Repositori bisa dijalankan ulang dari nol mengikuti README.
- [ ] Tidak ada file data mentah, `.env`, atau kredensial di repositori.
- [ ] Tidak ada klaim Power BI, Tableau, Looker Studio, atau Generative AI.
- [ ] Rakha bisa menjelaskan setiap tahap tanpa catatan.
