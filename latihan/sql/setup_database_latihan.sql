DROP DATABASE IF EXISTS `latihan.product`;
CREATE DATABASE IF NOT EXISTS `latihan_data_analyst`;
USE `latihan_data_analyst`;

SET FOREIGN_KEY_CHECKS = 0;

-- 1. TABEL KATEGORI
DROP TABLE IF EXISTS `categories`;
CREATE TABLE `categories` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `category_name` VARCHAR(50) NOT NULL
);

INSERT INTO `categories` (`id`, `category_name`) VALUES
(1, 'Sembako & Pangan'),
(2, 'Minuman & Snack'),
(3, 'Kesehatan & Farmasi'),
(4, 'Personal Care');

-- 2. TABEL PRODUK
DROP TABLE IF EXISTS `products`;
CREATE TABLE `products` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `product_name` VARCHAR(100) NOT NULL,
    `category_id` INT NOT NULL,
    `cost_price` DECIMAL(12,2) NOT NULL,
    `selling_price` DECIMAL(12,2) NOT NULL,
    `stock` INT NOT NULL,
    FOREIGN KEY (`category_id`) REFERENCES `categories`(`id`)
);

INSERT INTO `products` (`id`, `product_name`, `category_id`, `cost_price`, `selling_price`, `stock`) VALUES
(1, 'Beras Ramos 5kg', 1, 65000, 72000, 45),
(2, 'Minyak Goreng 2L', 1, 31000, 34500, 60),
(3, 'Gula Pasir 1kg', 1, 14500, 17000, 30),
(4, 'Kopi Kapal Api Special 165g', 2, 12000, 15000, 80),
(5, 'Susu UHT Full Cream 1L', 2, 16500, 20000, 40),
(6, 'Teh Botol Kotak 250ml', 2, 3200, 4000, 120),
(7, 'Paracetamol 500mg Strip', 3, 4000, 6500, 100),
(8, 'Vitamin C 500mg 30s', 3, 35000, 48000, 25),
(9, 'Minyak Kayu Putih 120ml', 3, 38000, 46000, 35),
(10, 'Sabun Mandi Cair 450ml', 4, 21000, 26000, 50),
(11, 'Shampoo Anti Ketombe 160ml', 4, 23000, 29000, 35),
(12, 'Pasta Gigi Herbal 190g', 4, 15000, 19500, 0);

-- 3. TABEL CUSTOMERS
DROP TABLE IF EXISTS `customers`;
CREATE TABLE `customers` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `customer_name` VARCHAR(100) NOT NULL,
    `city` VARCHAR(50) NOT NULL,
    `customer_type` ENUM('Retail', 'Grosir/Mitra', 'Corporate') NOT NULL
);

INSERT INTO `customers` (`id`, `customer_name`, `city`, `customer_type`) VALUES
(1, 'Toko Berkah Jaya', 'Surabaya', 'Grosir/Mitra'),
(2, 'Warung Bu Siti', 'Sidoarjo', 'Grosir/Mitra'),
(3, 'Budi Santoso', 'Surabaya', 'Retail'),
(4, 'Dewi Lestari', 'Gresik', 'Retail'),
(5, 'PT Prima Logistik', 'Surabaya', 'Corporate'),
(6, 'Minimarket Rukun', 'Sidoarjo', 'Grosir/Mitra'),
(7, 'Ahmad Fauzi', 'Surabaya', 'Retail'),
(8, 'Koperasi Sejahtera', 'Gresik', 'Corporate'),
(9, 'Siti Rahmawati', 'Sidoarjo', 'Retail'),
(10, 'Toko Sumber Rejeki', 'Surabaya', 'Grosir/Mitra');

-- 4. TABEL TRANSAKSI
DROP TABLE IF EXISTS `orders`;
CREATE TABLE `orders` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `order_code` VARCHAR(20) UNIQUE NOT NULL,
    `customer_id` INT NOT NULL,
    `order_date` DATE NOT NULL,
    `total_amount` DECIMAL(12,2) NOT NULL,
    `payment_status` ENUM('PAID', 'PENDING', 'CANCELLED') NOT NULL,
    FOREIGN KEY (`customer_id`) REFERENCES `customers`(`id`)
);

INSERT INTO `orders` (`id`, `order_code`, `customer_id`, `order_date`, `total_amount`, `payment_status`) VALUES
(1, 'ORD-2026-001', 1, '2026-11-01', 750000, 'PAID'),
(2, 'ORD-2026-002', 2, '2026-11-02', 520000, 'PAID'),
(3, 'ORD-2026-003', 3, '2026-11-03', 85000, 'PAID'),
(4, 'ORD-2026-004', 4, '2026-11-03', 125000, 'PAID'),
(5, 'ORD-2026-005', 5, '2026-11-05', 1200000, 'PAID'),
(6, 'ORD-2026-006', 6, '2026-11-06', 480000, 'PAID'),
(7, 'ORD-2026-007', 7, '2026-11-07', 45000, 'PENDING'),
(8, 'ORD-2026-008', 1, '2026-11-10', 920000, 'PAID'),
(9, 'ORD-2026-009', 8, '2026-11-12', 1500000, 'PAID'),
(10, 'ORD-2026-010', 2, '2026-11-15', 380000, 'PAID'),
(11, 'ORD-2026-011', 9, '2026-11-18', 65000, 'CANCELLED'),
(12, 'ORD-2026-012', 10, '2026-11-20', 810000, 'PAID'),
(13, 'ORD-2026-013', 3, '2026-11-22', 110000, 'PAID'),
(14, 'ORD-2026-014', 6, '2026-11-25', 650000, 'PAID'),
(15, 'ORD-2026-015', 5, '2026-11-26', 1400000, 'PAID');

-- 5. TABEL DETAIL TRANSAKSI
DROP TABLE IF EXISTS `order_items`;
CREATE TABLE `order_items` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `order_id` INT NOT NULL,
    `product_id` INT NOT NULL,
    `quantity` INT NOT NULL,
    `unit_price` DECIMAL(12,2) NOT NULL,
    `discount_pct` DECIMAL(4,2) NOT NULL DEFAULT 0.00,
    FOREIGN KEY (`order_id`) REFERENCES `orders`(`id`),
    FOREIGN KEY (`product_id`) REFERENCES `products`(`id`)
);

INSERT INTO `order_items` (`order_id`, `product_id`, `quantity`, `unit_price`, `discount_pct`) VALUES
(1, 1, 10, 72000, 0.05),
(1, 4, 5, 15000, 0.00),
(2, 2, 12, 34500, 0.05),
(2, 3, 6, 17000, 0.00),
(3, 7, 5, 6500, 0.00),
(3, 9, 1, 46000, 0.00),
(4, 5, 4, 20000, 0.00),
(4, 10, 1, 26000, 0.00),
(5, 1, 15, 72000, 0.10),
(5, 5, 6, 20000, 0.05),
(6, 4, 20, 15000, 0.08),
(6, 6, 45, 4000, 0.05),
(7, 3, 2, 17000, 0.00),
(8, 2, 20, 34500, 0.10),
(8, 8, 4, 48000, 0.05),
(9, 1, 18, 72000, 0.10),
(9, 9, 5, 46000, 0.05),
(10, 4, 15, 15000, 0.05),
(10, 5, 7, 20000, 0.00),
(11, 10, 2, 26000, 0.00),
(12, 1, 10, 72000, 0.05),
(12, 2, 3, 34500, 0.00),
(13, 8, 2, 48000, 0.00),
(13, 7, 2, 6500, 0.00),
(14, 2, 15, 34500, 0.08),
(14, 6, 30, 4000, 0.05),
(15, 1, 16, 72000, 0.10),
(15, 8, 5, 48000, 0.05);

SET FOREIGN_KEY_CHECKS = 1;
