# RINGKASAN SQL — 1 HALAMAN (BUAT ULANG BESOK)

Database: `latihan_data_analyst`

---

## 1. URUTAN PERINTAH (hafal ini dulu)

```
SELECT → FROM → INNER JOIN → ON → WHERE → GROUP BY → HAVING → ORDER BY
```

---

## 2. TANDA DASAR

| Tanda | Arti |
|---|---|
| `SELECT` | kolom apa yang ditampilkan |
| `FROM` | tabel mana |
| `WHERE` | saring baris (sebelum kelompok) |
| `GROUP BY` | kelompokkan (seperti Pivot Rows) |
| `HAVING` | saring hasil kelompok (setelah dihitung) |
| `ORDER BY` | urutkan (ASC = naik, DESC = turun) |
| `;` | akhir perintah |

**Aturan kutip:**
- Angka → tanpa kutip: `stock > 50`
- Teks → kutip satu: `city = 'Surabaya'`

---

## 3. FUNGSI HITUNG (agregat)

| Fungsi | Arti | Excel |
|---|---|---|
| `COUNT(*)` | hitung banyak baris | COUNT |
| `SUM(kolom)` | jumlahkan nilai | SUM |
| `AVG(kolom)` | rata-rata | AVERAGE |
| `ROUND(x, 2)` | bulatkan 2 desimal | Decrease Decimal |

---

## 4. JOIN (VLOOKUP)

**Logic:** "carikan nama untuk nomor ini" — tempel kolom dari tabel lain lewat nomor yang sama.

```sql
FROM order_items oi
INNER JOIN products p ON oi.product_id = p.id
```

- `oi` / `p` = nama panggilan (alias), bebas.
- `ON` = jembatan. Pola selalu: **`xxx_id` = `id`**.

**Daftar jembatan:**
| Dari | Kolom | Ke | Kolom |
|---|---|---|---|
| `orders` | `customer_id` | `customers` | `id` |
| `products` | `category_id` | `categories` | `id` |
| `order_items` | `product_id` | `products` | `id` |
| `order_items` | `order_id` | `orders` | `id` |

**Cek setelah JOIN:**
1. Jumlah baris masuk akal?
2. Isi datanya logis? (Gula Pasir harus di Sembako)

**Ingat:** `INNER JOIN` salah jembatan **tidak error**, tapi data bohong.

---

## 5. CONTOH QUERY SIAP PAKAI

### Filter + urut
```sql
SELECT id, product_name, stock
FROM products
WHERE stock > 50
ORDER BY stock ASC;
```

### Hitung (COUNTIF)
```sql
SELECT COUNT(*) AS jml
FROM orders
WHERE payment_status = 'CANCELLED';
```

### Jumlah nilai (SUMIFS)
```sql
SELECT SUM(total_amount) AS total
FROM orders
WHERE payment_status = 'PAID'
  AND total_amount > 1000000;
```

### Pivot (GROUP BY)
```sql
SELECT category_id, COUNT(*) AS jml_produk
FROM products
GROUP BY category_id;
```

### Pivot + rata-rata
```sql
SELECT category_id, ROUND(AVG(selling_price), 2) AS rata_harga
FROM products
GROUP BY category_id;
```

### Saring hasil pivot (HAVING)
```sql
SELECT city, COUNT(*) AS jml
FROM customers
GROUP BY city
HAVING COUNT(*) >= 3;
```

### VLOOKUP (JOIN)
```sql
SELECT p.product_name, c.category_name
FROM products p
INNER JOIN categories c ON p.category_id = c.id;
```

### Pivot 2 tabel (JOIN + GROUP BY)
```sql
SELECT c.city, COUNT(o.id) AS jml_order
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
GROUP BY c.city;
```

### IF bertingkat (CASE WHEN)
```sql
SELECT order_code, total_amount,
    CASE
        WHEN total_amount > 1000000 THEN 'Besar'
        WHEN total_amount >= 500000 THEN 'Sedang'
        ELSE 'Kecil'
    END AS skala
FROM orders;
```

### Ranking per grup (DENSE_RANK)
```sql
SELECT p.product_name, c.category_name, p.selling_price,
    DENSE_RANK() OVER (
        PARTITION BY p.category_id
        ORDER BY p.selling_price DESC
    ) AS rank_harga
FROM products p
INNER JOIN categories c ON p.category_id = c.id;
```

---

## 6. KESALAHAN YANG PERNAH DIALAMI (jangan diulang)

| Kesalahan | Penyebab | Perbaikan |
|---|---|---|
| `WHERE <50` | kolom hilang | `WHERE stock < 50` |
| hasil kebalik | `<` vs `>` | cek arah tanda |
| `FROM customer` | nama tabel kurang `s` | `customers` |
| `GROUP BY category` | kurang `_id` | `category_id` |
| `HAVING SUM(city >= 3)` | SUM untuk teks, tanda di dalam | `HAVING COUNT(*) >= 3` |
| `ON o.order_code = c.customer_name` | jembatan salah | `ON o.customer_id = c.id` |
| `ON p.id = c.id` | jembatan salah | `ON p.category_id = c.id` |
| hasil JOIN cuma 4 baris | jembatan salah, sisanya dibuang | cek `ON` |

---

## 7. LATIHAN ULANG BESOK (30 menit)

Kerjakan tanpa lihat kunci, lalu cocokkan:

1. Produk stok di atas 50, urut stok naik.
2. Hitung order yang PAID.
3. Total belanja customer_id 5 (PAID).
4. Jumlah produk per kategori.
5. Rata-rata harga per kategori.
6. Kota dengan jumlah customer >= 3.
7. Nama produk + nama kategori (JOIN).
8. Kode order + nama customer (JOIN).
9. Jumlah order per kota (JOIN + GROUP BY).
10. Label skala order (CASE WHEN).
11. Ranking harga produk per kategori (DENSE_RANK).

Kunci lengkap: `kunci_jawaban_sql.md`
Versi bertahap: `latihan_sql_pola_excel.md`
