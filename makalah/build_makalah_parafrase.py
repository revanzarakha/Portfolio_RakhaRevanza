import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"D:\Portfolio_IT_Rakha\makalah_pes_parafrase.md"
ABS = r"D:\Portfolio_IT_Rakha\abstrak_parafrase.md"
OUT = r"D:\Makalah_Wabah_Pes_Jawa_WHO-4_parafrase.docx"

FONT = "Times New Roman"

doc = Document()

# ---------- page setup ----------
sec = doc.sections[0]
sec.page_width = Cm(21)
sec.page_height = Cm(29.7)
for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
    setattr(sec, m, Cm(3))
sec.different_first_page_header_footer = True

# ---------- base style ----------
normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(12)
normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
pf = normal.paragraph_format
pf.line_spacing = 1.5
pf.space_before = Pt(0)
pf.space_after = Pt(6)

def set_run(run, size=12, bold=False, italic=False):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic

def smart(t):
    t = re.sub(r'"([^"\n]*)"', "“\\1”", t)
    t = re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "\u2019", t)
    t = re.sub(r"(?<=[A-Za-z])'(?=[\s,.;:)])", "\u2019", t)
    return t

def add_runs(par, text, size=12, bold=False, italic=False):
    """Handle **bold** and *italic* inline markers."""
    parts = re.split(r"(\*\*.*?\*\*|\*.*?\*)", text)
    for part in parts:
        if not part:
            continue
        b, i, t = bold, italic, part
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            b, t = True, part[2:-2]
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            i, t = True, part[1:-1]
        r = par.add_run(t)
        set_run(r, size=size, bold=b, italic=i)

def para(text="", size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         first_indent=Cm(1.25), before=0, after=0, spacing=1.5, keep=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = spacing
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.first_line_indent = first_indent
    p.paragraph_format.keep_with_next = keep
    if text:
        add_runs(p, smart(text), size=size, bold=bold, italic=italic)
    return p

def heading(text, level=1, page_break=False):
    p = doc.add_paragraph()
    p.paragraph_format.page_break_before = page_break
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.keep_with_next = True
    if level == 1:
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        add_runs(p, smart(text), size=13, bold=True)
    else:
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        add_runs(p, smart(text), size=12, bold=True)
    p.paragraph_format.line_spacing = 1.15
    return p

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def set_cell_margins(table, top=40, bottom=40, left=100, right=100):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)

def add_page_number_footer():
    footer = sec.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    set_run(run, size=10)
    fldChar1 = OxmlElement("w:fldChar"); fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve"); instrText.text = " PAGE "
    fldChar2 = OxmlElement("w:fldChar"); fldChar2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = "1"
    fldChar3 = OxmlElement("w:fldChar"); fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)
    run._r.append(t); run._r.append(fldChar3)

# ---------- cover ----------
def center(text="", size=12, bold=False, italic=False, before=0, after=6, spacing=1.15):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = spacing
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if text:
        add_runs(p, smart(text), size=size, bold=bold, italic=italic)
    return p

center("TUGAS MAKALAH INDIVIDUAL", size=14, bold=True, before=12, after=2)
center("Mata Kuliah: Diplomasi Budaya", size=12, after=2)
center("Topik WHO-4: Sejarah Wabah dan Respons Internasional", size=11, italic=True, after=30)

center("PES DI JAWA 1911–1916:", size=16, bold=True, after=0, spacing=1.15)
center("RESPONS KOLONIAL, PERBANDINGAN DENGAN", size=13, bold=True, after=0, spacing=1.15)
center("INDIA BRITANIA, DAN PELAJARAN BAGI", size=13, bold=True, after=0, spacing=1.15)
center("DIPLOMASI KESEHATAN INDONESIA", size=13, bold=True, after=36, spacing=1.15)

center("Disusun oleh:", size=12, after=8)
for line in ("[Nama Mahasiswa]", "[NIM]", "[Program Studi]", "[Fakultas/Universitas]"):
    center(line, size=12, after=2)
center("", after=18)
center("Dosen Pengampu:", size=12, after=2)
center("[Nama Dosen Pengampu]", size=12, after=36)

center("PROGRAM STUDI [ ................ ]", size=12, bold=True, after=2)
center("FAKULTAS [ ................ ]", size=12, bold=True, after=2)
center("UNIVERSITAS [ ................ ]", size=12, bold=True, after=2)
center("2026", size=12, bold=True, after=0)

# ---------- abstract ----------
abs_text = open(ABS, encoding="utf-8").read().strip()
blocks = [b.strip() for b in re.split(r"\n\s*\n", abs_text) if b.strip()]
for b in blocks:
    if b.startswith("# "):
        heading(b[2:].strip(), level=1, page_break=(b.strip() in ("# ABSTRAK", "# ABSTRACT")))
    elif b.startswith("Kata kunci:") or b.startswith("Keywords:"):
        p = para("", first_indent=Cm(0), before=10, after=0)
        label, rest = b.split(":", 1)
        r = p.add_run(label + ":"); set_run(r, size=12, bold=True)
        add_runs(p, rest, size=12, italic=False)
    else:
        p = para(b, first_indent=Cm(0), after=0, spacing=1.5)

# ---------- body ----------
body = open(SRC, encoding="utf-8").read().strip()
lines = body.split("\n")
i = 0
table_count = 0
while i < len(lines):
    line = lines[i].rstrip()
    if not line.strip():
        i += 1
        continue
    if line.startswith("# "):
        heading(line[2:].strip(), level=1, page_break=(line.strip()=="# 1. PENDAHULUAN"))
        i += 1
        continue
    if line.startswith("## "):
        heading(line[3:].strip(), level=2)
        i += 1
        continue
    if line.startswith("|"):
        # collect table block
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in row):
                rows.append(row)
            i += 1
        if not rows:
            continue
        table_count += 1
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.first_line_indent = Cm(0)
        cap.paragraph_format.space_before = Pt(6)
        cap.paragraph_format.space_after = Pt(4)
        cap.paragraph_format.keep_with_next = True
        add_runs(cap, f"Tabel {table_count}. Perbandingan Respons Pes di Jawa dan Bombay", size=10, bold=True)

        # look ahead for the source note
        j = i
        while j < len(lines) and not lines[j].strip():
            j += 1
        source = None
        if j < len(lines) and lines[j].strip().startswith("Sumber:"):
            source = lines[j].strip()
            i = j + 1

        cols = len(rows[0])
        table = doc.add_table(rows=len(rows), cols=cols)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        widths = [Cm(3.0), Cm(6.0), Cm(6.0)][:cols]
        for r_idx, row in enumerate(rows):
            for c_idx in range(cols):
                cell = table.cell(r_idx, c_idx)
                cell.width = widths[c_idx]
                cell.text = ""
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                txt = row[c_idx] if c_idx < len(row) else ""
                add_runs(p, smart(txt), size=9, bold=(r_idx == 0))
                if r_idx == 0:
                    shade(cell, "E7E6E6")
        set_cell_margins(table)
        for r_idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(OxmlElement("w:cantSplit"))
            if r_idx == 0:
                trPr.append(OxmlElement("w:tblHeader"))
        if source:
            src_row = table.add_row()
            src_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            merged = src_row.cells[0].merge(src_row.cells[-1])
            merged.width = Cm(15.0)
            merged.text = ""
            p = merged.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            add_runs(p, source, size=8.5)
        for r_idx, row in enumerate(table.rows):
            for cell in row.cells:
                for cp in cell.paragraphs:
                    cp.paragraph_format.keep_with_next = (r_idx < len(table.rows) - 1)
        continue
    if line.strip().startswith("Sumber:"):
        i += 1
        continue
    # regular paragraph
    keep = line.strip().startswith("Tabel 1 merangkum")
    para(line.strip(), keep=keep)
    i += 1

# ---------- references ----------
heading("DAFTAR PUSTAKA", level=1, page_break=True)

refs = [
    "Arnold, D. (1993). *Colonizing the body: State medicine and epidemic disease in nineteenth-century India*. University of California Press.",
    "Caru, V. (2022, 18 November). Plague and urban policy in Bombay, 1896–1914. *Metropolitics*. https://metropolitics.org/Plague-and-Urban-Policy-in-Bombay-1896-1914.html",
    "Cull, N. J. (2008). Public diplomacy: Taxonomies and histories. *The ANNALS of the American Academy of Political and Social Science, 616*(1), 31–54. https://doi.org/10.1177/0002716207311952",
    "Ernaka, I., Emalia, I., & Pradjoko, D. (2022). A lesson from the past: The impact of the bubonic plague on Dutch East Indies' economic downturn in the 20th century. *Advances in Social Science, Education and Humanities Research, 660*, 605–611. https://doi.org/10.2991/assehr.k.220408.084",
    "Fidiyani, M. (2013). Pemberantasan wabah penyakit pes di lingkungan penduduk Praja Mangkunegaran tahun 1915–1929. *AVATARA: e-Journal Pendidikan Sejarah, 1*(1). https://ejournal.unesa.ac.id/index.php/avatara/article/view/1086",
    "Kidambi, P. (2004). “An infection of locality”: Plague, pythogenesis and the poor in Bombay, c. 1896–1905. *Urban History, 31*(2), 249–267. https://doi.org/10.1017/S0963926804002135",
    "Kickbusch, I., Silberschmidt, G., & Buss, P. (2007). Global health diplomacy: The need for new perspectives, strategic approaches and skills in global health. *Bulletin of the World Health Organization, 85*(3), 230–232. https://doi.org/10.2471/BLT.06.039222",
    "Meerwijk, M. B. (2022). *A history of plague in Java, 1911–1942*. Cornell University Press.",
    "Nye, J. S. (2008). Public diplomacy and soft power. *The ANNALS of the American Academy of Political and Social Science, 616*(1), 94–109. https://doi.org/10.1177/0002716207311699",
    "Ristiyanto, Handayani, F. D., Pakki, S. G., Mulyono, A., Hidajat, M. C., Joharina, A. S., Marchois, F., Dharmayanti, N. L. P. I., Sugihantono, A., Manguin, S., Prasetya, T. A. E., Nurmala, I., Perez, S., Garjito, T. A., Gavotte, L., & Frutos, R. (2025). Environmental changes and risk of plague epidemics in Indonesia. *PLOS Neglected Tropical Diseases, 19*(12), e0013839. https://doi.org/10.1371/journal.pntd.0013839",
    "Sarkar, A. (2014). The tie that snapped: Bubonic plague and mill labour in Bombay, 1896–1898. *International Review of Social History, 59*(2), 181–214. https://doi.org/10.1017/S0020859014000157",
    "Strong, R. P. (Ed.). (1912). *Report of the International Plague Conference held at Mukden, April 1911*. Bureau of Printing.",
    "United Nations. (2015). *Transforming our world: The 2030 agenda for sustainable development* (A/RES/70/1). https://sdgs.un.org/2030agenda",
    "World Bank. (2022, 13 November). *G20 hosts official launch of the Pandemic Fund* [Press release]. https://www.worldbank.org/en/news/press-release/2022/11/12/g20-hosts-official-launch-of-the-pandemic-fund",
    "World Health Organization. (1948). *Constitution of the World Health Organization*. https://www.who.int/about/governance/constitution",
    "World Health Organization. (2016). *International health regulations (2005)* (3rd ed.). https://www.who.int/publications/i/item/9789241580496",
    "World Health Organization. (2021). *WHO guidelines for plague management: Revised recommendations for the use of rapid diagnostic tests, fluoroquinolones for case management and personal protective equipment for prevention of post-mortem transmission*. https://iris.who.int/handle/10665/341505",
    "World Health Organization. (2024). *Manual for plague surveillance, diagnosis, prevention and control*. https://www.who.int/publications/i/item/9789240090422",
]
for ref in refs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    add_runs(p, smart(ref), size=12)

# ---------- AI note ----------
heading("CATATAN PENGGUNAAN AI", level=1)
para("Makalah ini disusun dengan bantuan asisten AI untuk pengorganisasian gagasan, penyuntingan bahasa, dan penelusuran awal sumber. Seluruh sumber yang dikutip telah diperiksa keberadaannya dan dibaca; analisis, argumen, dan pilihan sumber tetap menjadi tanggung jawab penulis. [Sesuaikan catatan ini dengan proses yang sebenarnya.]",
     size=12, first_indent=Cm(1.25), after=0)

add_page_number_footer()

doc.save(OUT)
print("Saved:", OUT)
print("Tables:", table_count)
print("Paragraphs:", len(doc.paragraphs))
