-- ==============================================================================
-- DRILL SQL DATA ANALYST (PORTFOLIO & INTERVIEW PREP)
-- Database: `latihan_data_analyst` (Terpisah dari web pharmacy)
-- Target: Lotte Grosir, BSI Surabaya, Bank Mandiri, FinTech
-- Engine: MySQL 8.0 (Laragon)
-- ==============================================================================

USE latihan_data_analyst;

-- ------------------------------------------------------------------------------
-- TAHAP 1: FILTERING, SORTING & BASIC CONDITIONS
-- ------------------------------------------------------------------------------

-- Soal 01: Tampilkan daftar produk yang harganya di atas Rp 20.000, 
-- urutkan dari harga jual termahal ke termurah.
SELECT id, product_name, cost_price, selling_price, stock
FROM products
WHERE selling_price > 20000
ORDER BY selling_price DESC;

-- Soal 02: Tampilkan transaksi yang statusnya 'PAID' dan total belanjanya >= Rp 500.000,
-- urutkan dari tanggal transaksi terbaru.
SELECT id, order_code, customer_id, order_date, total_amount, payment_status
FROM orders
WHERE payment_status = 'PAID' AND total_amount >= 500000
ORDER BY order_date DESC;

-- Soal 03: Tampilkan semua customer yang berdomisili di Surabaya atau Sidoarjo
-- dan tipe pelanggannya adalah 'Grosir/Mitra'.
SELECT id, customer_name, city, customer_type
FROM customers
WHERE city IN ('Surabaya', 'Sidoarjo') 
  AND customer_type = 'Grosir/Mitra';


-- ------------------------------------------------------------------------------
-- TAHAP 2: AGREGASI, METRIK BISNIS & GROUP BY
-- ------------------------------------------------------------------------------

-- Soal 04: Hitung Total Revenue (GMV), Rata-rata Nilai Order (AOV), 
-- dan Total Transaksi untuk order yang berstatus 'PAID'.
SELECT 
    COUNT(id) AS total_transaksi,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS aov_order_value
FROM orders
WHERE payment_status = 'PAID';

-- Soal 05: Hitung total omset penjualan per kota customer (City Breakdown).
-- Urutkan dari kota dengan omset terbesar.
SELECT 
    c.city,
    COUNT(o.id) AS jumlah_order,
    SUM(o.total_amount) AS total_omset
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id
WHERE o.payment_status = 'PAID'
GROUP BY c.city
ORDER BY total_omset DESC;

-- Soal 06 (HAVING): Cari kota yang memiliki total omset di atas Rp 2.000.000.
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


-- ------------------------------------------------------------------------------
-- TAHAP 3: SQL JOINS (RELASI TABEL - MATERI WAJIB TES USER)
-- ------------------------------------------------------------------------------

-- Soal 07 (INNER JOIN): Gabungkan produk dengan kategori.
-- Tampilkan nama produk, kategori, harga modal, harga jual, dan margin keuntungan (profit).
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

-- Soal 08 (MULTI-TABLE JOIN): Breakdown transaksi lengkap per baris item.
-- Tampilkan: Kode Order, Tanggal, Nama Customer, Tipe Customer, Nama Produk, Qty, Harga Satuan, Diskon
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

-- Soal 09 (LEFT JOIN): Cari produk yang belum pernah terjual sama sekali di transaksi PAID.
SELECT 
    p.id AS product_id,
    p.product_name,
    p.stock,
    COUNT(oi.id) AS total_kali_dipesan
FROM products p
LEFT JOIN order_items oi ON p.id = oi.product_id
GROUP BY p.id, p.product_name, p.stock
HAVING total_kali_dipesan = 0;


-- ------------------------------------------------------------------------------
-- TAHAP 4: CASE BISNIS RETAIL & BANKING
-- ------------------------------------------------------------------------------

-- Soal 10 (Customer Lifetime Value & Tiering): 
-- Klasifikasikan total kontribusi belanja tiap customer ke dalam 3 tier:
--   - Belanja > Rp 2.000.000  -> 'Tier 1 - Platinum'
--   - Belanja Rp 1.000.000 s/d Rp 2.000.000 -> 'Tier 2 - Gold'
--   - Belanja < Rp 1.000.000  -> 'Tier 3 - Silver'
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

-- Soal 11 (Window Function - DENSE_RANK): 
-- Buat ranking produk paling laku (berdasarkan total quantity terjual) di tiap kategori.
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
