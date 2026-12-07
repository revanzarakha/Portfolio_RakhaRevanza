import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = openpyxl.Workbook()

# Sheet 1: LATIHAN
ws = wb.active
ws.title = "Latihan Rumus"
ws.views.sheetView[0].showGridLines = True

font_title = Font(name="Calibri", size=14, bold=True, color="30271F")
font_sub = Font(name="Calibri", size=10, italic=True, color="776D63")
font_sec_hdr = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
font_tbl_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=10, bold=True, color="30271F")
font_regular = Font(name="Calibri", size=10, color="30271F")
font_formula = Font(name="Consolas", size=9.5, color="79502F")
font_keterangan = Font(name="Calibri", size=9, italic=True, color="555555")

fill_brown = PatternFill(start_color="98643C", end_color="98643C", fill_type="solid")
fill_dark_brown = PatternFill(start_color="79502F", end_color="79502F", fill_type="solid")
fill_beige = PatternFill(start_color="F1E9DF", end_color="F1E9DF", fill_type="solid")
fill_zebra = PatternFill(start_color="FBFAF7", end_color="FBFAF7", fill_type="solid")
fill_input = PatternFill(start_color="E8F5E9", end_color="E8F5E9", fill_type="solid") # Hijau muda untuk sel latihan

thin_border_side = Side(border_style="thin", color="D6C8B9")
cell_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
fmt_rupiah = '"Rp" #,##0'

# Title
ws["B2"] = "LATIHAN FORMULA EXCEL DATA ANALYST (10 DATA TRANSAKSI)"
ws["B2"].font = font_title
ws["B3"] = "Dataset: Penjualan Ritel | Regional: Titik Koma (;) | Putaran 1 (Dasar), Putaran 2 (Variasi), Putaran 3 (Menengah)"
ws["B3"].font = font_sub

# Section 1 Header: TABEL TRANSAKSI
ws.merge_cells("B5:G5")
ws["B5"] = "TABEL 1: 10 BARIS DATA TRANSAKSI PENJUALAN"
ws["B5"].font = font_sec_hdr
ws["B5"].fill = fill_dark_brown
ws["B5"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

headers = ["ID Pesanan", "Kategori", "Kota", "Qty (Unit)", "Harga Satuan", "Total Penjualan"]
for col_idx, h in enumerate(headers, start=2):
    cell = ws.cell(row=6, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = cell_border
ws.row_dimensions[6].height = 24

data = [
    ("ORD-001", "Elektronik", "Jakarta", 2, 2500000),
    ("ORD-002", "Pakaian",    "Surabaya", 5,  150000),
    ("ORD-003", "Elektronik", "Bandung",  1, 4200000),
    ("ORD-004", "Makanan",    "Jakarta", 10,   50000),
    ("ORD-005", "Pakaian",    "Jakarta",  3,  200000),
    ("ORD-006", "Elektronik", "Surabaya", 2, 1800000),
    ("ORD-007", "Makanan",    "Surabaya", 8,   75000),
    ("ORD-008", "Pakaian",    "Bandung",  4,  175000),
    ("ORD-009", "Elektronik", "Jakarta",  1, 3500000),
    ("ORD-010", "Makanan",    "Bandung",  6,   60000),
]

for row_idx, row_data in enumerate(data, start=7):
    ws.cell(row=row_idx, column=2, value=row_data[0]).alignment = Alignment(horizontal="center")
    ws.cell(row=row_idx, column=3, value=row_data[1]).alignment = Alignment(horizontal="center")
    ws.cell(row=row_idx, column=4, value=row_data[2]).alignment = Alignment(horizontal="center")
    
    qty_c = ws.cell(row=row_idx, column=5, value=row_data[3])
    qty_c.alignment = Alignment(horizontal="right")
    qty_c.number_format = "#,##0"
    
    hrg_c = ws.cell(row=row_idx, column=6, value=row_data[4])
    hrg_c.alignment = Alignment(horizontal="right")
    hrg_c.number_format = fmt_rupiah
    
    tot_c = ws.cell(row=row_idx, column=7, value=f"=E{row_idx}*F{row_idx}")
    tot_c.alignment = Alignment(horizontal="right")
    tot_c.number_format = fmt_rupiah
    
    fill = fill_zebra if row_idx % 2 == 0 else PatternFill(fill_type=None)
    for c in range(2, 8):
        cell = ws.cell(row=row_idx, column=c)
        cell.font = font_regular
        cell.border = cell_border
        if fill.fill_type:
            cell.fill = fill
    ws.row_dimensions[row_idx].height = 20

# -------------------------------------------------------------
# TABEL 2: SOAL PUTARAN 1 (LATIHAN MANDIRI)
# -------------------------------------------------------------
ws.merge_cells("B18:G18")
ws["B18"] = "TABEL 2: LATIHAN PUTARAN 1 (DASAR - KETIK RUMUS DI KOLOM HIJAU)"
ws["B18"].font = font_sec_hdr
ws["B18"].fill = fill_dark_brown
ws["B18"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

q1_headers = ["No", "Tugas Analisis Bisnis (Putaran 1)", "Fungsi", "Ketik Rumus Di Sini (Kolom Latihan)", "Kunci Rumus (Titik Koma ;)", "Target Angka Benar"]
for col_idx, h in enumerate(q1_headers, start=2):
    cell = ws.cell(row=19, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = cell_border
ws.row_dimensions[19].height = 24

questions_set1 = [
    (1, "Total seluruh omzet penjualan toko", "SUM", '=SUM(G7:G16)', "Rp 19.810.000", fmt_rupiah),
    (2, "Rata-rata omzet per transaksi", "AVERAGE", '=AVERAGE(G7:G16)', "Rp 1.981.000", fmt_rupiah),
    (3, "Total seluruh unit barang (Qty) yang terjual", "SUM", '=SUM(E7:E16)', "42 Unit", '#,##0 "Unit"'),
    (4, "Jumlah transaksi tercatat (hitung baris teks ID)", "COUNTA", '=COUNTA(B7:B16)', "10 Transaksi", '0 "Transaksi"'),
    (5, "Berapa kali transaksi terjadi di kota Jakarta?", "COUNTIF", '=COUNTIF(D7:D16; "Jakarta")', "4 Transaksi", '0 "Transaksi"'),
    (6, "Berapa total omzet khusus kategori Elektronik?", "SUMIF", '=SUMIF(C7:C16; "Elektronik"; G7:G16)', "Rp 16.300.000", fmt_rupiah),
    (7, "Berapa rata-rata omzet transaksi di kota Surabaya?", "AVERAGEIF", '=AVERAGEIF(D7:D16; "Surabaya"; G7:G16)', "Rp 1.650.000", fmt_rupiah),
    (8, "Berapa omzet Elektronik KHUSUS di Jakarta? (2 Syarat)", "SUMIFS", '=SUMIFS(G7:G16; C7:C16; "Elektronik"; D7:D16; "Jakarta")', "Rp 8.500.000", fmt_rupiah),
    (9, "Cari Kota dari ID 'ORD-006' (Gunakan VLOOKUP)", "VLOOKUP", '=VLOOKUP("ORD-006"; B7:G16; 3; FALSE)', "Surabaya", 'General'),
    (10, "Status penjualan ORD-001 (Target jika >= Rp 5.000.000)", "IF", '=IF(G7>=5000000; "Target Tercapai"; "Belum Target")', "Target Tercapai", 'General'),
]

for idx, q in enumerate(questions_set1, start=20):
    ws.cell(row=idx, column=2, value=q[0]).alignment = Alignment(horizontal="center")
    ws.cell(row=idx, column=3, value=q[1]).alignment = Alignment(horizontal="left")
    ws.cell(row=idx, column=4, value=q[2]).alignment = Alignment(horizontal="center")
    
    input_c = ws.cell(row=idx, column=5)
    input_c.fill = fill_input
    input_c.number_format = q[5]
    input_c.alignment = Alignment(horizontal="right")
    
    kunci_c = ws.cell(row=idx, column=6, value=q[3])
    kunci_c.font = font_formula
    kunci_c.alignment = Alignment(horizontal="left")
    
    target_c = ws.cell(row=idx, column=7, value=q[4])
    target_c.font = font_bold
    target_c.alignment = Alignment(horizontal="center")
    
    for c in range(2, 8):
        ws.cell(row=idx, column=c).border = cell_border
    ws.row_dimensions[idx].height = 22

# -------------------------------------------------------------
# TABEL 3: SOAL PUTARAN 2 (VARIASI MANDIRI)
# -------------------------------------------------------------
ws.merge_cells("B32:G32")
ws["B32"] = "TABEL 3: LATIHAN PUTARAN 2 (VARIASI TARGET - KETIK RUMUS SENDIRI)"
ws["B32"].font = font_sec_hdr
ws["B32"].fill = fill_dark_brown
ws["B32"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

q2_headers = ["No", "Tugas Analisis Bisnis (Putaran 2)", "Fungsi", "Ketik Rumus Di Sini (Kolom Latihan)", "Petunjuk Logika Rumus", "Target Angka Benar"]
for col_idx, h in enumerate(q2_headers, start=2):
    cell = ws.cell(row=33, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = cell_border
ws.row_dimensions[33].height = 24

questions_set2 = [
    (11, "Berapa rata-rata harga satuan dari 10 transaksi?", "AVERAGE", '=AVERAGE(F7:F16)', 'AVERAGE(kolom_harga_satuan F7:F16)', fmt_rupiah, "Rp 1.271.000"),
    (12, "Berapa total unit barang (Qty) khusus di kota Surabaya?", "SUMIF", '=SUMIF(D7:D16; "Surabaya"; E7:E16)', 'Cari "Surabaya" di kolom D, jumlahkan kolom Qty (E)', '#,##0 "Unit"', "15 Unit"),
    (13, "Berapa kali transaksi terjadi untuk kategori Pakaian?", "COUNTIF", '=COUNTIF(C7:C16; "Pakaian")', 'Hitung ada berapa kata "Pakaian" di kolom C', '0 "Transaksi"', "3 Transaksi"),
    (14, "Berapa kali transaksi terjadi di kota Bandung?", "COUNTIF", '=COUNTIF(D7:D16; "Bandung")', 'Hitung ada berapa kata "Bandung" di kolom D', '0 "Transaksi"', "3 Transaksi"),
    (15, "Berapa total omzet khusus kategori Makanan?", "SUMIF", '=SUMIF(C7:C16; "Makanan"; G7:G16)', 'Cari "Makanan" di kolom C, jumlahkan kolom Total (G)', fmt_rupiah, "Rp 1.460.000"),
    (16, "Berapa rata-rata omzet transaksi khusus kategori Pakaian?", "AVERAGEIF", '=AVERAGEIF(C7:C16; "Pakaian"; G7:G16)', 'Cari "Pakaian" di kolom C, rata-ratakan kolom Total (G)', fmt_rupiah, "Rp 683.333"),
    (17, "Berapa total omzet Pakaian KHUSUS di Surabaya? (2 Syarat)", "SUMIFS", '=SUMIFS(G7:G16; C7:C16; "Pakaian"; D7:D16; "Surabaya")', 'Nominal G di depan; syarat 1: Pakaian di C; syarat 2: Surabaya di D', fmt_rupiah, "Rp 750.000"),
    (18, "Berapa total omzet Makanan KHUSUS di Jakarta? (2 Syarat)", "SUMIFS", '=SUMIFS(G7:G16; C7:C16; "Makanan"; D7:D16; "Jakarta")', 'Nominal G di depan; syarat 1: Makanan di C; syarat 2: Jakarta di D', fmt_rupiah, "Rp 500.000"),
    (19, "Cari Kategori dari ID Pesanan 'ORD-003' dengan VLOOKUP", "VLOOKUP", '=VLOOKUP("ORD-003"; B7:G16; 2; FALSE)', 'Tabel B7:G16; Kolom ke-2 adalah Kategori; 0 / FALSE', 'General', "Elektronik"),
    (20, "Status Qty ORD-004 (Jika Qty >= 5 'Borongan', selain itu 'Eceran')", "IF", '=IF(E10>=5; "Borongan"; "Eceran")', 'IF(sel_qty E10 >= 5; "Borongan"; "Eceran")', 'General', "Borongan"),
]

for idx, q in enumerate(questions_set2, start=34):
    ws.cell(row=idx, column=2, value=q[0]).alignment = Alignment(horizontal="center")
    ws.cell(row=idx, column=3, value=q[1]).alignment = Alignment(horizontal="left")
    ws.cell(row=idx, column=4, value=q[2]).alignment = Alignment(horizontal="center")
    
    input_c = ws.cell(row=idx, column=5)
    input_c.fill = fill_input
    input_c.number_format = q[5]
    input_c.alignment = Alignment(horizontal="right")
    
    hint_c = ws.cell(row=idx, column=6, value=q[4])
    hint_c.font = font_keterangan
    hint_c.alignment = Alignment(horizontal="left")
    
    target_c = ws.cell(row=idx, column=7, value=q[6])
    target_c.font = font_bold
    target_c.alignment = Alignment(horizontal="center")
    
    for c in range(2, 8):
        ws.cell(row=idx, column=c).border = cell_border
    ws.row_dimensions[idx].height = 22

# -------------------------------------------------------------
# TABEL 4: SOAL PUTARAN 3 (LEVEL MENENGAH - KASUS BISNIS NYATA)
# -------------------------------------------------------------
ws.merge_cells("B46:G46")
ws["B46"] = "TABEL 4: LATIHAN PUTARAN 3 (LEVEL MENENGAH - KASUS BISNIS NYATA)"
ws["B46"].font = font_sec_hdr
ws["B46"].fill = fill_dark_brown
ws["B46"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

q3_headers = ["No", "Tugas Analisis Bisnis (Putaran 3: Menengah)", "Fungsi", "Ketik Rumus Di Sini (Kolom Latihan)", "Petunjuk Logika Rumus", "Target Angka Benar"]
for col_idx, h in enumerate(q3_headers, start=2):
    cell = ws.cell(row=47, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = cell_border
ws.row_dimensions[47].height = 24

questions_set3 = [
    (21, "Berapa kali transaksi Elektronik terjadi di kota Jakarta? (2 Syarat Hitung Baris)", "COUNTIFS", 
     '=COUNTIFS(C7:C16; "Elektronik"; D7:D16; "Jakarta")', 
     'COUNTIFS(kolom_kategori; "Elektronik"; kolom_kota; "Jakarta")', '0 "Transaksi"', "2 Transaksi"),
    
    (22, "Berapa transaksi bernilai besar (Total Penjualan > Rp 1.000.000)?", "COUNTIF", 
     '=COUNTIF(G7:G16; ">1000000")', 
     'COUNTIF(kolom_total; ">1000000") -> operator > wajib diapit kutip dua', '0 "Transaksi"', "4 Transaksi"),
    
    (23, "Berapa total omzet dari pesanan skala borongan (Qty >= 5 unit)?", "SUMIF", 
     '=SUMIF(E7:E16; ">=5"; G7:G16)', 
     'SUMIF(kolom_qty; ">=5"; kolom_total_penjualan)', fmt_rupiah, "Rp 2.210.000"),
    
    (24, "Berapa rata-rata omzet transaksi Elektronik KHUSUS di Jakarta?", "AVERAGEIFS", 
     '=AVERAGEIFS(G7:G16; C7:C16; "Elektronik"; D7:D16; "Jakarta")', 
     'Mirip SUMIFS: Kolom nominal (G7:G16) ada di PALING DEPAN!', fmt_rupiah, "Rp 4.250.000"),
    
    (25, "Cari Harga Satuan dari ID 'ORD-008' menggunakan VLOOKUP", "VLOOKUP", 
     '=VLOOKUP("ORD-008"; B7:G16; 5; FALSE)', 
     'Tabel B7:G16; Kolom ke-5 adalah Harga Satuan; FALSE', fmt_rupiah, "Rp 175.000"),
    
    (26, "Cari Total Penjualan dari ID 'ORD-005' menggunakan VLOOKUP", "VLOOKUP", 
     '=VLOOKUP("ORD-005"; B7:G16; 6; FALSE)', 
     'Tabel B7:G16; Kolom ke-6 adalah Total Penjualan; FALSE', fmt_rupiah, "Rp 600.000"),
    
    (27, "Klasifikasi Qty ORD-002: jika >=10 'Grosir Besar', jika >=5 'Grosir Sedang', else 'Eceran'", "NESTED IF", 
     '=IF(E8>=10; "Grosir Besar"; IF(E8>=5; "Grosir Sedang"; "Eceran"))', 
     'IF bersarang: IF(syarat1; hasil1; IF(syarat2; hasil2; hasil3))', 'General', "Grosir Sedang"),
    
    (28, "Berapa selisih total omzet kota Jakarta dikurangi total omzet kota Bandung?", "KOMPARASI BISNIS", 
     '=SUMIF(D7:D16; "Jakarta"; G7:G16) - SUMIF(D7:D16; "Bandung"; G7:G16)', 
     'Gabungkan 2 rumus: SUMIF(Jakarta) dikurang (-) SUMIF(Bandung)', fmt_rupiah, "Rp 4.340.000"),
]

for idx, q in enumerate(questions_set3, start=48):
    ws.cell(row=idx, column=2, value=q[0]).alignment = Alignment(horizontal="center")
    ws.cell(row=idx, column=3, value=q[1]).alignment = Alignment(horizontal="left")
    ws.cell(row=idx, column=4, value=q[2]).alignment = Alignment(horizontal="center")
    
    input_c = ws.cell(row=idx, column=5)
    input_c.fill = fill_input
    input_c.number_format = q[5]
    input_c.alignment = Alignment(horizontal="right")
    
    hint_c = ws.cell(row=idx, column=6, value=q[4])
    hint_c.font = font_keterangan
    hint_c.alignment = Alignment(horizontal="left")
    
    target_c = ws.cell(row=idx, column=7, value=q[6])
    target_c.font = font_bold
    target_c.alignment = Alignment(horizontal="center")
    
    for c in range(2, 8):
        ws.cell(row=idx, column=c).border = cell_border
    ws.row_dimensions[idx].height = 22

# Sheet 2: Cheat Sheet
ws2 = wb.create_sheet(title="Cheat Sheet Rumus")
ws2.views.sheetView[0].showGridLines = True

ws2["B2"] = "PANDUAN CEPAT FORMULA EXCEL DATA ANALYST"
ws2["B2"].font = font_title
ws2["B3"] = "Kunci penting agar tidak tertukar posisi rumus saat tes kerja."
ws2["B3"].font = font_sub

ws2.merge_cells("B5:E5")
ws2["B5"] = "STRUKTUR DASAR RUMUS (FORMAT TITIK KOMA ;)"
ws2["B5"].font = font_sec_hdr
ws2["B5"].fill = fill_dark_brown
ws2["B5"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

cs_headers = ["Fungsi", "Kegunaan", "Bentuk Rumus (Pakai Titik Koma ;)", "Tips Penting Interview"]
for col_idx, h in enumerate(cs_headers, start=2):
    cell = ws2.cell(row=6, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = cell_border
ws2.row_dimensions[6].height = 24

cheats = [
    ("SUM", "Menjumlahkan angka", "=SUM(G7:G16)", "Bisa pakai shortcut keyboard Alt + ="),
    ("AVERAGE", "Mencari rata-rata nilai", "=AVERAGE(G7:G16)", "Sel kosong / tulisan teks otomatis diabaikan."),
    ("COUNT", "Menghitung sel BERISI ANGKA", "=COUNT(G7:G16)", "Hanya mendeteksi angka."),
    ("COUNTA", "Menghitung sel TIDAK KOSONG", "=COUNTA(B7:B16)", "Pakai ini untuk menghitung total baris ID atau nama."),
    ("COUNTIF", "Hitung baris dengan 1 syarat", '=COUNTIF(D7:D16; "Jakarta")', 'Syarat kata/teks wajib diapit tanda kutip ("...").'),
    ("COUNTIFS", "Hitung baris dengan BANYAK syarat (>= 2)", '=COUNTIFS(C7:C16; "Elektronik"; D7:D16; "Jakarta")', 'Bisa gabungkan kriteria kategori teks dan kriteria kota.'),
    ("SUMIF", "Jumlahkan dengan 1 syarat", '=SUMIF(C7:C16; "Elektronik"; G7:G16)', 'Kolom nominal yang mau dijumlahkan ada di PALING BELAKANG.'),
    ("SUMIFS", "Jumlahkan dengan BANYAK syarat (>= 2)", '=SUMIFS(G7:G16; C7:C16; "Elektronik"; D7:D16; "Jakarta")', 'PENTING: Kolom nominal (G7:G16) ditaruh di PALING DEPAN!'),
    ("AVERAGEIF", "Rata-rata dengan 1 syarat", '=AVERAGEIF(D7:D16; "Surabaya"; G7:G16)', 'Urutan rumusnya sama persis seperti SUMIF.'),
    ("AVERAGEIFS", "Rata-rata dengan BANYAK syarat (>= 2)", '=AVERAGEIFS(G7:G16; C7:C16; "Elektronik"; D7:D16; "Jakarta")', 'Kolom nominal rata-rata (G7:G16) ditaruh di PALING DEPAN!'),
    ("VLOOKUP", "Mencari data ke arah kanan", '=VLOOKUP("ORD-006"; B7:G16; 3; FALSE)', 'Kolom 1: ID, 2: Kategori, 3: Kota, 4: Qty, 5: Harga, 6: Total.'),
    ("IF", "Logika kondisi (Ya / Tidak)", '=IF(G7>=5000000; "Target"; "Belum")', 'Struktur: IF(syarat; jika benar; jika salah).'),
    ("NESTED IF", "Logika bertingkat (> 2 kondisi)", '=IF(E8>=10; "Grosir"; IF(E8>=5; "Sedang"; "Eceran"))', 'IF di dalam IF untuk mengklasifikasikan multi-level.'),
]

for idx, c in enumerate(cheats, start=7):
    ws2.cell(row=idx, column=2, value=c[0]).font = font_bold
    ws2.cell(row=idx, column=2).alignment = Alignment(horizontal="center")
    ws2.cell(row=idx, column=3, value=c[1]).font = font_regular
    ws2.cell(row=idx, column=4, value=c[2]).font = font_formula
    ws2.cell(row=idx, column=5, value=c[3]).font = font_regular
    
    fill = fill_beige if idx % 2 == 0 else PatternFill(fill_type=None)
    for col in range(2, 6):
        cell = ws2.cell(row=idx, column=col)
        cell.border = cell_border
        if fill.fill_type:
            cell.fill = fill
    ws2.row_dimensions[idx].height = 22

# Lebar Kolom
ws.column_dimensions["A"].width = 3
ws.column_dimensions["B"].width = 14
ws.column_dimensions["C"].width = 50
ws.column_dimensions["D"].width = 16
ws.column_dimensions["E"].width = 25
ws.column_dimensions["F"].width = 52
ws.column_dimensions["G"].width = 25

ws2.column_dimensions["A"].width = 3
ws2.column_dimensions["B"].width = 16
ws2.column_dimensions["C"].width = 35
ws2.column_dimensions["D"].width = 55
ws2.column_dimensions["E"].width = 52

# Simpan ke latihan/excel dan Downloads
path_repo = "D:/Portfolio_IT_Rakha/latihan/excel/Latihan_Excel_Data_Analyst_Rakha.xlsx"
path_dl = "C:/Users/ASUS/Downloads/Latihan_Excel_Data_Analyst_Rakha.xlsx"

wb.save(path_repo)
wb.save(path_dl)
print(f"File berhasil diupdate dengan Putaran 3:\n1. {path_repo}\n2. {path_dl}")
