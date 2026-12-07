# KUNCI JAWABAN & HASIL VERIFIKASI
## Drill SQL Data Analyst | Database `latihan_data_analyst`

Semua query di bawah sudah dijalankan dan diverifikasi di MySQL 8.0.30.
Gunakan file ini untuk mengecek jawabanmu setelah mencoba sendiri.

---

## TAHAP 1: FILTERING & SORTING

### Soal 01: Produk di atas Rp 20.000
```sql
SELECT id, product_name, cost_price, selling_price, stock
FROM products
WHERE selling_price > 20000
ORDER BY selling_price DESC;
```
**Hasil:** 6 produk. Teratas Beras Ramos 5kg (Rp 72.000), terbawah Sabun Mandi Cair 450ml (Rp 26.000).

### Soal 02: Transaksi PAID >= Rp 500.000
```sql
SELECT id, order_code, customer_id, order_date, total_amount, payment_status
FROM orders
WHERE payment_status = 'PAID' AND total_amount >= 500000
ORDER BY order_date DESC;
```
**Hasil:** 8 transaksi. Terbaru ORD-2026-015 (Rp 1.400.000, 26 Nov 2026).

### Soal 03: Customer Grosir/Mitra di Surabaya & Sidoarjo
```sql
SELECT id, customer_name, city, customer_type
FROM customers
WHERE city IN ('Surabaya', 'Sidoarjo')
  AND customer_type = 'Grosir/Mitra';
```
**Hasil:** 4 customer (Toko Berkah Jaya, Warung Bu Siti, Minimarket Rukun, Toko Sumber Rejeki).

---

## TAHAP 2: AGREGASI & GROUP BY

### Soal 04: Total Revenue, AOV, Jumlah Transaksi
```sql
SELECT
    COUNT(id) AS total_transaksi,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS aov_order_value
FROM orders
WHERE payment_status = 'PAID';
```
**Hasil:**
| total_transaksi | total_revenue | aov_order_value |
|---|---|---|
| 13 | 8.930.000 | 686.923,08 |

### Soal 05: Omset per Kota
```sql
SELECT
    c.city,
    COUNT(o.id) AS jumlah_order,
    SUM(o.total_amount) AS total_omset
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
WHERE o.payment_status = 'PAID'
GROUP BY c.city
ORDER BY total_omset DESC;
```
**Hasil:**
| city | jumlah_order | total_omset |
|---|---|---|
| Surabaya | 7 | 5.275.000 |
| Sidoarjo | 4 | 2.030.000 |
| Gresik | 2 | 1.625.000 |

### Soal 06: Kota dengan Omset > Rp 2.000.000 (HAVING)
```sql
SELECT
    c.city,
    COUNT(o.id) AS jumlah_order,
    SUM(o.total_amount) AS total_omset
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
WHERE o.payment_status = 'PAID'
GROUP BY c.city
HAVING SUM(o.total_amount) > 2000000
ORDER BY total_omset DESC;
```
**Hasil:** Surabaya (5.275.000) dan Sidoarjo (2.030.000). Gresik gugur karena 1.625.000.

---

## TAHAP 3: SQL JOINS

### Soal 07: Produk + Kategori + Margin
```sql
SELECT
    p.id AS product_id,
    p.product_name,
    c.category_name,
    p.cost_price,
    p.selling_price,
    (p.selling_price - p.cost_price) AS margin_rupiah,
    ROUND(((p.selling_price - p.cost_price) / p.selling_price) * 100, 2) AS margin_persen
FROM products p
INNER JOIN categories c ON p.category_id = c.id
ORDER BY margin_persen DESC;
```
**Hasil:** Margin tertinggi Paracetamol 500mg Strip (38,46%), terendah Beras Ramos 5kg (9,72%).

### Soal 08: Breakdown Item Transaksi (4 Tabel)
```sql
SELECT
    o.order_code,
    o.order_date,
    c.customer_name,
    c.customer_type,
    p.product_name,
    oi.quantity,
    oi.unit_price,
    (oi.discount_pct * 100) AS diskon_persen,
    ROUND((oi.quantity * oi.unit_price * (1 - oi.discount_pct)), 2) AS total_harga_item
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
INNER JOIN order_items oi ON oi.order_id = o.id
INNER JOIN products p ON oi.product_id = p.id
WHERE o.payment_status = 'PAID'
ORDER BY o.order_date DESC;
```
**Hasil:** 26 baris item dari 13 order PAID. Contoh: ORD-2026-015 PT Prima Logistik, Beras Ramos 16 unit diskon 10% = Rp 1.036.800.

### Soal 09: Produk Tidak Pernah Terjual (LEFT JOIN)
```sql
SELECT
    p.id AS product_id,
    p.product_name,
    p.stock,
    COUNT(oi.id) AS total_kali_dipesan
FROM products p
LEFT JOIN order_items oi ON p.id = oi.product_id
GROUP BY p.id, p.product_name, p.stock
HAVING total_kali_dipesan = 0;
```
**Hasil:** 2 produk: Shampoo Anti Ketombe 160ml dan Pasta Gigi Herbal 190g (stok 0).

---

## TAHAP 4: CASE BISNIS & WINDOW FUNCTION

### Soal 10: Customer Tiering (CASE WHEN)
```sql
SELECT
    c.id AS customer_id,
    c.customer_name,
    c.city,
    c.customer_type,
    COALESCE(SUM(o.total_amount), 0) AS total_spend,
    COUNT(o.id) AS frekuensi_order,
    CASE
        WHEN SUM(o.total_amount) > 2000000 THEN 'Tier 1 - Platinum'
        WHEN SUM(o.total_amount) BETWEEN 1000000 AND 2000000 THEN 'Tier 2 - Gold'
        ELSE 'Tier 3 - Silver'
    END AS tier_customer
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id AND o.payment_status = 'PAID'
GROUP BY c.id, c.customer_name, c.city, c.customer_type
ORDER BY total_spend DESC;
```
**Hasil:**
| customer | total_spend | tier |
|---|---|---|
| PT Prima Logistik | 2.600.000 | Tier 1 - Platinum |
| Toko Berkah Jaya | 1.670.000 | Tier 2 - Gold |
| Koperasi Sejahtera | 1.500.000 | Tier 2 - Gold |
| Minimarket Rukun | 1.130.000 | Tier 2 - Gold |
| Warung Bu Siti | 900.000 | Tier 3 - Silver |

### Soal 11: Ranking Produk Terlaris per Kategori (DENSE_RANK)
```sql
SELECT
    c.category_name,
    p.product_name,
    SUM(oi.quantity) AS total_unit_terjual,
    DENSE_RANK() OVER (
        PARTITION BY c.id
        ORDER BY SUM(oi.quantity) DESC
    ) AS rank_penjualan_per_kategori
FROM order_items oi
INNER JOIN products p ON oi.product_id = p.id
INNER JOIN categories c ON p.category_id = c.id
INNER JOIN orders o ON oi.order_id = o.id
WHERE o.payment_status = 'PAID'
GROUP BY c.id, c.category_name, p.id, p.product_name;
```
**Hasil:**
| Kategori | Produk | Unit | Rank |
|---|---|---|---|
| Sembako & Pangan | Beras Ramos 5kg | 69 | 1 |
| Sembako & Pangan | Minyak Goreng 2L | 50 | 2 |
| Sembako & Pangan | Gula Pasir 1kg | 6 | 3 |
| Minuman & Snack | Teh Botol Kotak 250ml | 75 | 1 |
| Minuman & Snack | Kopi Kapal Api 165g | 40 | 2 |
| Minuman & Snack | Susu UHT Full Cream 1L | 17 | 3 |
| Kesehatan & Farmasi | Vitamin C 500mg 30s | 11 | 1 |
| Kesehatan & Farmasi | Paracetamol 500mg Strip | 7 | 2 |
| Kesehatan & Farmasi | Minyak Kayu Putih 120ml | 6 | 3 |
| Personal Care | Sabun Mandi Cair 450ml | 1 | 1 |

Catatan: Pasta Gigi Herbal dan Shampoo Anti Ketombe tidak masuk ranking karena belum pernah terjual di order PAID.

---

## CATATAN TEKNIS UNTUK INTERVIEW

1. **WHERE vs HAVING:** `WHERE` menyaring baris sebelum agregasi. `HAVING` menyaring hasil agregasi (setelah `GROUP BY`). Soal 06 wajib pakai `HAVING`.
2. **INNER JOIN vs LEFT JOIN:** `INNER JOIN` membuang baris tanpa pasangan. `LEFT JOIN` mempertahankan semua baris tabel kiri, sehingga produk tanpa penjualan tetap muncul dengan nilai `NULL` (Soal 09).
3. **COALESCE:** Mengubah `NULL` menjadi 0 agar perhitungan total tidak error (Soal 10).
4. **DENSE_RANK vs ROW_NUMBER:** `DENSE_RANK` memberi peringkat sama untuk nilai seri tanpa melompati nomor. `ROW_NUMBER` selalu unik 1,2,3 meski nilainya sama.
5. **Margin %:** Rumus `(harga_jual - harga_modal) / harga_jual`, bukan dibagi harga modal. Ini standar margin bisnis ritel.
