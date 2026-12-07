import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# Sheet 1: DATA & LATIHAN
ws1 = wb.active
ws1.title = "Latihan Rumus"
ws1.views.sheetView[0].showGridLines = True

# Palet Rakha: Beige / Warm Earth tones
font_title = Font(name="Calibri", size=15, bold=True, color="30271F")
font_sub = Font(name="Calibri", size=10, italic=True, color="776D63")
font_sec_hdr = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
font_tbl_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
font_bold = Font(name="Calibri", size=10, bold=True, color="30271F")
font_regular = Font(name="Calibri", size=10, color="30271F")
font_formula = Font(name="Consolas", size=9.5, color="79502F")
font_keterangan = Font(name="Calibri", size=9.5, italic=True, color="555555")

fill_brown = PatternFill(start_color="98643C", end_color="98643C", fill_type="solid")
fill_dark_brown = PatternFill(start_color="79502F", end_color="79502F", fill_type="solid")
fill_beige = PatternFill(start_color="F1E9DF", end_color="F1E9DF", fill_type="solid")
fill_zebra = PatternFill(start_color="FBFAF7", end_color="FBFAF7", fill_type="solid")
fill_yellow = PatternFill(start_color="FFF3CD", end_color="FFF3CD", fill_type="solid")

thin_border_side = Side(border_style="thin", color="D6C8B9")
cell_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
thick_bottom = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=Side(border_style="medium", color="79502F"))

# Title
ws1["B2"] = "LATIHAN FORMULA EXCEL DATA ANALYST (10 TRANSAKSI)"
ws1["B2"].font = font_title
ws1["B3"] = "Fokus: SUM, AVERAGE, COUNT, COUNTA, COUNTIF, SUMIF, AVERAGEIF, SUMIFS, XLOOKUP, IF"
ws1["B3"].font = font_sub

# Section 1 Header
ws1.merge_cells("B5:G5")
ws1["B5"] = "TABEL 1: DATA TRANSAKSI PENJUALAN RITEL (10 DATA)"
ws1["B5"].font = font_sec_hdr
ws1["B5"].fill = fill_dark_brown
ws1["B5"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

headers = ["ID Pesanan", "Kategori", "Kota", "Qty", "Harga Satuan (Rp)", "Total Penjualan (Rp)"]
for col_idx, h in enumerate(headers, start=2):
    cell = ws1.cell(row=6, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = cell_border
ws1.row_dimensions[6].height = 24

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
    ws1.cell(row=row_idx, column=2, value=row_data[0]).alignment = Alignment(horizontal="center")
    ws1.cell(row=row_idx, column=3, value=row_data[1]).alignment = Alignment(horizontal="center")
    ws1.cell(row=row_idx, column=4, value=row_data[2]).alignment = Alignment(horizontal="center")
    
    qty_c = ws1.cell(row=row_idx, column=5, value=row_data[3])
    qty_c.alignment = Alignment(horizontal="right")
    qty_c.number_format = "#,##0"
    
    hrg_c = ws1.cell(row=row_idx, column=6, value=row_data[4])
    hrg_c.alignment = Alignment(horizontal="right")
    hrg_c.number_format = '"Rp" #,##0'
    
    tot_c = ws1.cell(row=row_idx, column=7, value=f"=E{row_idx}*F{row_idx}")
    tot_c.alignment = Alignment(horizontal="right")
    tot_c.number_format = '"Rp" #,##0'
    
    fill = fill_zebra if row_idx % 2 == 0 else PatternFill(fill_type=None)
    for c in range(2, 8):
        cell = ws1.cell(row=row_idx, column=c)
        cell.font = font_regular
        cell.border = cell_border
        if fill.fill_type:
            cell.fill = fill
    ws1.row_dimensions[row_idx].height = 20

# Section 2: Form Latihan Rumus
ws1.merge_cells("B18:G18")
ws1["B18"] = "TABEL 2: SOAL LATIHAN & FORMULA JAWABAN EXCEL"
ws1["B18"].font = font_sec_hdr
ws1["B18"].fill = fill_dark_brown
ws1["B18"].alignment = Alignment(horizontal="left", vertical="center", indent=1)

q_headers = ["No", "Pertanyaan Bisnis / Tugas", "Fungsi Excel", "Hasil Rumus (Live Formula)", "Rumus yang Diketik (Sintaks)", "Catatan Penjelasan"]
for col_idx, h in enumerate(q_headers, start=2):
    cell = ws1.cell(row=19, column=col_idx, value=h)
    cell.font = font_tbl_hdr
    cell.fill = fill_brown
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = cell_border
ws1.row_dimensions[19].height = 24

questions = [
    (1, "Total seluruh omzet penjualan", "SUM", "=SUM(G7:G16)", "=SUM(G7:G16)", '"Rp" #,##0', "Menjumlahkan seluruh angka pada kolom Total Penjualan."),
    (2, "Rata-rata omzet per transaksi", "AVERAGE", "=AVERAGE(G7:G16)", "=AVERAGE(G7:G16)", '"Rp" #,##0', "Membagi total omzet dengan total transaksi."),
    (3, "Total seluruh kuantitas (Qty) barang terjual", "SUM", "=SUM(E7:E16)", "=SUM(E7:E16)", '#,##0 "Pcs"', "Menjumlahkan total unit produk yang dibeli pelanggan."),
    (4, "Jumlah seluruh transaksi (hitung baris teks ID)", "COUNTA", "=COUNTA(B7:B16)", "=COUNTA(B7:B16)", '0 "Transaksi"', "Menghitung sel yang berisi teks (bukan sel kosong)."),
    (5, "Berapa kali transaksi terjadi di kota Jakarta?", "COUNTIF", '=COUNTIF(D7:D16, "Jakarta")', '=COUNTIF(D7:D16, "Jakarta")', '0 "Transaksi"', "Menghitung frekuensi baris dengan syarat Kota = Jakarta."),
    (6, "Berapa total omzet khusus kategori Elektronik?", "SUMIF", '=SUMIF(C7:C16, "Elektronik", G7:G16)', '=SUMIF(range_kriteria, kriteria, range_jumlah)', '"Rp" #,##0', "Rumus: =SUMIF(C7:C16, \"Elektronik\", G7:G16)"),
    (7, "Berapa rata-rata omzet transaksi di kota Surabaya?", "AVERAGEIF", '=AVERAGEIF(D7:D16, "Surabaya", G7:G16)', '=AVERAGEIF(range_kriteria, kriteria, range_rata2)', '"Rp" #,##0', "Rumus: =AVERAGEIF(D7:D16, \"Surabaya\", G7:G16)"),
    (8, "Berapa total omzet Elektronik KHUSUS di Jakarta? (2 Syarat)", "SUMIFS", '=SUMIFS(G7:G16, C7:C16, "Elektronik", D7:D16, "Jakarta")', '=SUMIFS(sum_range, kriteria_range1, kriteria1, ...)', '"Rp" #,##0', "Di SUMIFS: range yang dijumlah ditaruh PALING DEPAN."),
    (9, "Cari Kota dari ID Pesanan 'ORD-006' (Pengganti VLOOKUP)", "XLOOKUP", '=XLOOKUP("ORD-006", B7:B16, D7:D16)', '=XLOOKUP(lookup_val, lookup_array, return_array)', '@', "Mencari data secara modern dan fleksibel ke kiri/kanan."),
    (10, "Status penjualan ORD-001 (Jika >= Rp 5.000.000 = Target Tercapai)", "IF", '=IF(G7>=5000000, "Target Tercapai", "Belum Target")', '=IF(tes_logika, nilai_jika_benar, nilai_jika_salah)', '@', "Percabangan logika bisnis untuk evaluasi performa."),
]

for idx, q in enumerate(questions, start=20):
    ws1.cell(row=idx, column=2, value=q[0]).alignment = Alignment(horizontal="center")
    ws1.cell(row=idx, column=3, value=q[1]).alignment = Alignment(horizontal="left")
    ws1.cell(row=idx, column=4, value=q[2]).alignment = Alignment(horizontal="center")
    
    # Formula cell (Hasil nyata)
    res_c = ws1.cell(row=idx, column=5, value=q[3])
    res_c.alignment = Alignment(horizontal="right")
    res_c.number_format = q[5]
    res_c.font = font_bold
    res_c.fill = fill_yellow
    
    # Teks sintaks rumus
    code_c = ws1.cell(row=idx, column=6, value=q[4])
    code_c.alignment = Alignment(horizontal="left")
    code_c.font = font_formula
    
    # Catatan
    note_c = ws1.cell(row=idx, column=7, value=q[6])
    note_c.alignment = Alignment(horizontal="left")
    note_c.font = font_keterangan
    
    for c in range(2, 8):
        ws1.cell(row=idx, column=c).border = cell_border
    ws1.row_dimensions[idx].height = 22

# Sheet 2: PANDUAN CEPAT (CHEAT SHEET)
ws2 = wb.create_sheet(title="Cheat Sheet Rumus")
ws2.views.sheetView[0].showGridLines = True

ws2["B
