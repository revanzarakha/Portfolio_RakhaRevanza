# LATIHAN SQL POLA EXCEL (CONTOH → ULANG SENDIRI)

Database: `latihan_data_analyst`
Metode: **Lihat contoh yang sudah jadi → kerjakan tugas yang mirip → cek kunci di bawah.**

Setiap level memetakan satu fungsi Excel yang kamu sudah kuasai ke padanan SQL-nya.
Jangan lompat level. Satu level paham dulu, baru naik.

---

## LEVEL 1 — WHERE = Filter Data (Excel: AutoFilter)

### CONTOH: Tampilkan produk yang stoknya di bawah 30
```sql
SELECT id, product_name, stock
FROM products
WHERE stock < 30;
```
**Hasil:** Vitamin C (25), Pasta Gigi Herbal (0).

Cara baca: `WHERE` itu sama seperti klik Filter di Excel, centang kondisi tertentu.

### TUGAS KAMU
Tampilkan produk yang stoknya **di atas 50**. Kolom: `id, product_name, stock`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT id, product_name, stock
FROM products
WHERE stock > 50;
```
Hasil: Minyak Goreng 2L (60), Kopi Kapal Api (80), Teh Botol (120), Paracetamol (100).
</details>

---

## LEVEL 2 — ORDER BY = Urutkan (Excel: Sort A-Z / Z-A)

### CONTOH: Urutkan customer berdasarkan nama A-Z
```sql
SELECT id, customer_name, city
FROM customers
ORDER BY customer_name ASC;
```
`ASC` = kecil ke besar (A-Z). `DESC` = besar ke kecil (Z-A).

### TUGAS KAMU
Urutkan produk berdasarkan **stok paling sedikit** ke paling banyak.
Kolom: `id, product_name, stock`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT id, product_name, stock
FROM products
ORDER BY stock ASC;
```
Hasil teratas: Pasta Gigi Herbal (0), Vitamin C (25), Gula Pasir (30).
</details>

---

## LEVEL 3 — COUNT = COUNTIF

### CONTOH: Berapa jumlah customer tipe Retail?
```sql
SELECT COUNT(*) AS jml
FROM customers
WHERE customer_type = 'Retail';
```
Ini persis `=COUNTIF(D:D;"Retail")` di Excel.

### TUGAS KAMU
Hitung berapa order yang statusnya **CANCELLED**. Beri nama kolom `jml`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT COUNT(*) AS jml
FROM orders
WHERE payment_status = 'CANCELLED';
```
Hasil: 1 order.
</details>

---

## LEVEL 4 — SUM = SUMIF

### CONTOH: Total belanja customer id 1 (hanya yang PAID)
```sql
SELECT SUM(total_amount) AS total
FROM orders
WHERE customer_id = 1
  AND payment_status = 'PAID';
```
Padanan `=SUMIFS(total; customer_id; 1; status; "PAID")`.

### TUGAS KAMU
Hitung total belanja **customer id 5** yang statusnya **PAID**. Kolom `total`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT SUM(total_amount) AS total
FROM orders
WHERE customer_id = 5
  AND payment_status = 'PAID';
```
Hasil: 2.600.000.
</details>

---

## LEVEL 5 — SUM + 2 Kondisi = SUMIFS

### CONTOH: Total order PAID milik customer 2
```sql
SELECT SUM(total_amount) AS total
FROM orders
WHERE payment_status = 'PAID'
  AND customer_id = 2;
```
Dua kondisi sekaligus. Di Excel ini `SUMIFS` dengan dua kriteria.

### TUGAS KAMU
Hitung total semua order **PAID** yang nilainya **di atas Rp 1.000.000**. Kolom `total`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT SUM(total_amount) AS total
FROM orders
WHERE payment_status = 'PAID'
  AND total_amount > 1000000;
```
Hasil: 4.100.000 (dari 3 order besar).
</details>

---

## LEVEL 6 — GROUP BY = Pivot Table (Baris)

### CONTOH: Jumlah customer per kota
```sql
SELECT city, COUNT(*) AS jml_customer
FROM customers
GROUP BY city;
```
`GROUP BY` = tarik kolom ke **Rows** di Pivot Table. `COUNT` = isi **Values**.

### TUGAS KAMU
Hitung jumlah produk per kategori. Kolom: `category_id, jml_produk`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT category_id, COUNT(*) AS jml_produk
FROM products
GROUP BY category_id;
```
Hasil: tiap kategori (1,2,3,4) berisi 3 produk.
</details>

---

## LEVEL 7 — GROUP BY + SUM/AVG = Pivot Values

### CONTOH: Total stok per kategori
```sql
SELECT category_id, SUM(stock) AS total_stok
FROM products
GROUP BY category_id;
```
Sama seperti Pivot: kategori jadi baris, stok di-Sum.

### TUGAS KAMU
Hitung **rata-rata harga jual** (`selling_price`) per kategori.
Kolom: `category_id, rata_harga`. Bulatkan 2 desimal pakai `ROUND(...,2)`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT category_id, ROUND(AVG(selling_price), 2) AS rata_harga
FROM products
GROUP BY category_id;
```
Hasil: kategori 1 = 41.166,67 | 2 = 13.000 | 3 = 33.500 | 4 = 24.833,33.
</details>

---

## LEVEL 8 — HAVING = Filter Hasil Pivot

### CONTOH: Kategori dengan total stok di atas 100
```sql
SELECT category_id, SUM(stock) AS total_stok
FROM products
GROUP BY category_id
HAVING SUM(stock) > 100;
```
**Penting:** `WHERE` menyaring baris mentah. `HAVING` menyaring hasil agregat.
Kalau kamu tulis `WHERE SUM(stock) > 100` akan error.

### TUGAS KAMU
Tampilkan kota yang jumlah customernya **3 atau lebih**.
Kolom: `city, jml`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT city, COUNT(*) AS jml
FROM customers
GROUP BY city
HAVING COUNT(*) >= 3;
```
Hasil: Surabaya (5), Sidoarjo (3). Gresik (2) gugur.
</details>

---

## LEVEL 9 — INNER JOIN = VLOOKUP

### CONTOH: Nama produk + nama kategorinya
```sql
SELECT p.product_name, c.category_name
FROM products p
INNER JOIN categories c ON p.category_id = c.id;
```
Ini padanan **VLOOKUP**: ambil nama kategori dari tabel lain berdasarkan `category_id`.
`p` dan `c` cuma nama pendek (alias) supaya tidak capek nulis.

### TUGAS KAMU
Tampilkan `order_code` beserta `customer_name` pemiliknya.
Gabung tabel `orders` dengan `customers`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT o.order_code, c.customer_name
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id;
```
Hasil: tiap kode order berpasangan dengan nama customernya.
</details>

---

## LEVEL 10 — JOIN + GROUP BY = Pivot dengan Data 2 Tabel

### CONTOH: Total omset per tipe customer
```sql
SELECT c.customer_type, SUM(o.total_amount) AS omset
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
WHERE o.payment_status = 'PAID'
GROUP BY c.customer_type;
```
Ambil data dari 2 tabel, lalu di-Pivot. Ini pola paling sering muncul di tes kerja.

### TUGAS KAMU
Hitung **jumlah order** per kota customer.
Kolom: `city, jml_order`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT c.city, COUNT(o.id) AS jml_order
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
GROUP BY c.city;
```
Hasil: Surabaya (8), Sidoarjo (5), Gresik (2).
</details>

---

## LEVEL 11 — CASE WHEN = IF Bertingkat

### CONTOH: Labeli status stok
```sql
SELECT product_name, stock,
    CASE
        WHEN stock = 0 THEN 'Habis'
        WHEN stock < 40 THEN 'Rendah'
        ELSE 'Aman'
    END AS status_stok
FROM products;
```
Padanan `=IF(stock=0;"Habis";IF(stock<40;"Rendah";"Aman"))`.
Urutan penting: kondisi paling spesifik ditaruh atas.

### TUGAS KAMU
Labeli skala order:
- `total_amount` > 1.000.000 → 'Besar'
- 500.000 sampai 1.000.000 → 'Sedang'
- di bawah 500.000 → 'Kecil'

Kolom: `order_code, total_amount, skala_order`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT order_code, total_amount,
    CASE
        WHEN total_amount > 1000000 THEN 'Besar'
        WHEN total_amount >= 500000 THEN 'Sedang'
        ELSE 'Kecil'
    END AS skala_order
FROM orders;
```
Hasil: ORD-005/009/015 = Besar, ORD-001/002/008/012/014 = Sedang, sisanya Kecil.
</details>

---

## LEVEL 12 — DENSE_RANK = Ranking per Grup

### CONTOH: Ranking harga produk di tiap kategori
```sql
SELECT p.product_name, c.category_name, p.selling_price,
    DENSE_RANK() OVER (
        PARTITION BY p.category_id
        ORDER BY p.selling_price DESC
    ) AS rank_harga
FROM products p
INNER JOIN categories c ON p.category_id = c.id;
```
`PARTITION BY` = bagi jadi grup (seperti grup di Pivot).
`ORDER BY ... DESC` = yang tertinggi dapat rank 1.
`DENSE_RANK` = nilai seri dapat rank sama, nomor tidak melompat.

### TUGAS KAMU
Ranking customer berdasarkan total belanja PAID (seluruh customer, bukan per grup).
Kolom: `customer_name, total_belanja, rank_belanja`.

<details>
<summary>Klik untuk lihat kunci</summary>

```sql
SELECT c.customer_name, SUM(o.total_amount) AS total_belanja,
    DENSE_RANK() OVER (ORDER BY SUM(o.total_amount) DESC) AS rank_belanja
FROM customers c
INNER JOIN orders o ON c.id = o.customer_id
WHERE o.payment_status = 'PAID'
GROUP BY c.id, c.customer_name;
```
Hasil: PT Prima Logistik rank 1 (2.600.000), Toko Berkah Jaya rank 2 (1.670.000), dst.
</details>

---

## PETA CEPAT EXCEL → SQL

| Excel | SQL |
|---|---|
| AutoFilter | `WHERE` |
| Sort A-Z / Z-A | `ORDER BY ... ASC / DESC` |
| COUNTIF | `SELECT COUNT(*) ... WHERE` |
| SUMIF | `SELECT SUM(...) ... WHERE` |
| SUMIFS (2+ kriteria) | `WHERE kondisi1 AND kondisi2` |
| Pivot Rows | `GROUP BY` |
| Pivot Values (Sum/Avg) | `SUM()` / `AVG()` |
| Filter hasil Pivot | `HAVING` |
| VLOOKUP | `INNER JOIN` |
| IF bertingkat | `CASE WHEN ... THEN ... END` |
| Ranking per grup | `DENSE_RANK() OVER (PARTITION BY ...)` |

---

## ATURAN LATIHAN (biar tidak blind test)

1. **Baca contoh dulu sampai paham**, jangan langsung buka kunci.
2. **Tugas selalu mirip contoh**, cuma beda kolom/kondisi. Kalau macet, lihat contoh lagi, bukan kunci.
3. **Kunci baru dibuka setelah kamu nulis query sendiri** dan jalankan di phpMyAdmin.
4. Kalau hasilmu beda dari kunci, cek 3 hal: nama kolom, operator (`>` vs `>=`), dan ejaan string (`'PAID'` harus pakai kutip satu).
5. Satu level selesai dan benar → baru naik level.
