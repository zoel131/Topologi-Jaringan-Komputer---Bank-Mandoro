# -*- coding: utf-8 -*-
"""
Generator Laporan Final Akademik Proyek Jaringan Komputer - BANK MANDORO
Sesuai struktur baku:
  - Halaman Sampul + Ringkasan Audit Proyek (Tahap 1)
  - BAB I   : Pendahuluan
  - BAB II  : Perancangan Jaringan
  - BAB III : Implementasi dan Konfigurasi (12 sub-bab, masing-masing 5 poin wajib)
  - BAB IV  : Pengujian dan Hasil (tabel 7 kolom, pisah Terverifikasi vs BELUM DIVERIFIKASI)
  - BAB V   : Penutup
  - LAMPIRAN: Topologi, Tabel IP, Tabel VLAN, Daftar Perangkat, Indeks Konfigurasi,
              Status Screenshot Pengujian, dan Dokumentasi Tambahan
Output: LUARAN-DOSEN/Laporan-Final-Proyek-BANK-MANDORO.docx
"""
import os
import glob
import json
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

BASE = r"C:\Users\Asus\.gemini\antigravity\scratch\bank-mandoro"
OUT_DOCX = os.path.join(BASE, "LUARAN-DOSEN", "Laporan-Final-Proyek-BANK-MANDORO.docx")
ASSETS = os.path.join(BASE, "LUARAN-DOSEN", "assets")

FONT_MAIN = "Times New Roman"
FONT_CODE = "Courier New"

NAVY = RGBColor(0x00, 0x00, 0x00)
BLUE = RGBColor(0x11, 0x11, 0x11)
DARK = RGBColor(0x00, 0x00, 0x00)
MUTED = RGBColor(0x44, 0x44, 0x44)
GREEN = RGBColor(0x00, 0x00, 0x00)
AMBER = RGBColor(0x22, 0x22, 0x22)
NAVY_HEX = "000000"
HDR_BG = "E8E8E8"
LIGHT_BG = "F5F5F5"
ALT_ROW = "FAFAFA"
CODE_BG = "F6F6F6"
WARN_BG = "EFEFEF"
BORDER_HEX = "888888"


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color=BORDER_HEX):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="10" w:space="0" w:color="000000"/>'
        f'<w:bottom w:val="single" w:sz="10" w:space="0" w:color="000000"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Laporan Final Proyek Jaringan Komputer — BANK MANDORO  |  Halaman ")
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = MUTED
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    p._p.append(fld)
    r2 = p.add_run(" dari ")
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = MUTED
    fld2 = OxmlElement("w:fldSimple")
    fld2.set(qn("w:instr"), "NUMPAGES")
    p._p.append(fld2)


def add_header(section):
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("BANK MANDORO — Laporan Final Arsitektur, Implementasi & Pengujian Jaringan")
    r.font.name = FONT_MAIN
    r.font.size = Pt(9.5)
    r.font.italic = True
    r.font.color.rgb = MUTED


def add_bab_heading(doc, bab_label, title):
    doc.add_page_break()
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(4)
    p1.paragraph_format.space_after = Pt(2)
    p1.paragraph_format.keep_with_next = True
    r1 = p1.add_run(bab_label)
    r1.bold = True
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(14)
    r1.font.color.rgb = NAVY

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(12)
    p2.paragraph_format.keep_with_next = True
    r2 = p2.add_run(title.upper())
    r2.bold = True
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(14)
    r2.font.color.rgb = NAVY
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="6" w:color="000000"/></w:pBdr>'
    )
    p2._p.get_or_add_pPr().append(pBdr)


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT_MAIN
    r.font.size = Pt(12.5)
    r.font.color.rgb = BLUE
    return p


def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT_MAIN
    r.font.size = Pt(12)
    r.font.color.rgb = NAVY
    return p


def add_p(doc, text, bold_prefix=None, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.35
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = FONT_MAIN
        rb.font.size = Pt(12)
        rb.font.color.rgb = DARK
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(12)
    r.font.color.rgb = DARK
    return p


def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = FONT_MAIN
        rb.font.size = Pt(11.5)
        rb.font.color.rgb = DARK
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(11.5)
    r.font.color.rgb = DARK
    return p


def add_callout(doc, title, body, bg=LIGHT_BG, border_col="222222"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, LIGHT_BG)
    set_cell_margins(cell, top=90, bottom=90, left=140, right=120)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="000000"/>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f"</w:tcBorders>"
        )
    )
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.2
    rt = p.add_run(title + "\n")
    rt.bold = True
    rt.font.name = FONT_MAIN
    rt.font.size = Pt(11)
    rt.font.color.rgb = DARK
    rb = p.add_run(body)
    rb.font.name = FONT_MAIN
    rb.font.size = Pt(10.5)
    rb.font.color.rgb = DARK
    prevent_row_split(tbl.rows[0])
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_code_block(doc, code_text, caption=None):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(4)
        pc.paragraph_format.space_after = Pt(2)
        pc.paragraph_format.keep_with_next = True
        rc = pc.add_run(caption)
        rc.bold = True
        rc.italic = True
        rc.font.name = FONT_MAIN
        rc.font.size = Pt(10)
        rc.font.color.rgb = MUTED

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, CODE_BG)
    set_cell_margins(cell, top=70, bottom=70, left=110, right=110)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="12" w:space="0" w:color="333333"/>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{BORDER_HEX}"/>'
            f"</w:tcBorders>"
        )
    )
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.08
    r = p.add_run(code_text.strip())
    r.font.name = FONT_CODE
    r.font.size = Pt(8.5)
    r.font.color.rgb = DARK
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_table(doc, headers, rows, col_widths=None, font_size=9.5):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)

    # Skala proporsional lebar kolom agar pas dengan margin akademik (lebar konten 15.5 cm)
    scaled_widths = None
    if col_widths:
        total_w = sum(col_widths)
        scale = 15.5 / total_w if total_w > 0 else 1.0
        scaled_widths = [w * scale for w in col_widths]

    hdr_row = tbl.rows[0]
    set_repeat_header(hdr_row)
    prevent_row_split(hdr_row)
    for i, h in enumerate(headers):
        cell = hdr_row.cells[i]
        set_cell_bg(cell, HDR_BG)
        set_cell_margins(cell, top=75, bottom=75, left=75, right=75)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size)
        r.font.color.rgb = DARK
        if scaled_widths and i < len(scaled_widths):
            cell.width = Cm(scaled_widths[i])

    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        prevent_row_split(row)
        bg = ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            text_val = str(val)
            if "BELUM DIVERIFIKASI" in text_val:
                set_cell_bg(cell, WARN_BG)
            else:
                set_cell_bg(cell, bg)
            set_cell_margins(cell, top=55, bottom=55, left=75, right=75)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(text_val)
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            if "TERVERIFIKASI" in text_val or text_val == "LULUS":
                r.bold = True
                r.font.color.rgb = DARK
            elif "BELUM DIVERIFIKASI" in text_val:
                r.bold = True
                r.italic = True
                r.font.color.rgb = DARK
            else:
                r.font.color.rgb = DARK
            if scaled_widths and c_idx < len(scaled_widths):
                cell.width = Cm(scaled_widths[c_idx])

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(5)
    return tbl


def add_figure(doc, filename, caption, width_inches=5.8):
    path = os.path.join(ASSETS, filename)
    if not os.path.exists(path):
        add_callout(doc, "Catatan Gambar", f"File gambar {filename} tidak ditemukan (BELUM DIVERIFIKASI).")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Inches(width_inches))

    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_after = Pt(8)
    rc = pc.add_run(caption)
    rc.italic = True
    rc.font.name = FONT_MAIN
    rc.font.size = Pt(10)
    rc.font.color.rgb = MUTED


def add_config_section(doc, number_title, tujuan, perangkat, ios_caption, ios_code, penjelasan_list, verifikasi_list):
    """Helper wajib BAB III: selalu memuat 5 sub-poin baku."""
    add_h2(doc, number_title)
    add_p(doc, tujuan, bold_prefix="1. Tujuan Konfigurasi: ")
    add_p(doc, perangkat, bold_prefix="2. Perangkat Penerapan: ")
    add_p(doc, "Cuplikan konfigurasi aktual dari berkas konfigurasi Cisco IOS/ASA proyek:", bold_prefix="3. Konfigurasi Cisco IOS Aktual: ", space_after=2)
    add_code_block(doc, ios_code, caption=ios_caption)
    add_p(doc, "", bold_prefix="4. Penjelasan Perintah Penting:", space_after=2)
    for cmd, desc in penjelasan_list:
        add_bullet(doc, desc, bold_prefix=f"{cmd}: ")
    add_p(doc, "", bold_prefix="5. Cara Memverifikasi Konfigurasi:", space_after=2)
    for v_cmd, v_exp in verifikasi_list:
        add_bullet(doc, v_exp, bold_prefix=f"{v_cmd} — ")


def build_report():
    doc = Document()

    # Konfigurasi halaman A4 (Margin standar akademik kampus: Kiri 3.0 cm, Atas/Bawah/Kanan 2.5 cm)
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.5)
    section.different_first_page_header_footer = True
    add_header(section)
    add_page_number_footer(section)

    normal = doc.styles["Normal"]
    normal.font.name = FONT_MAIN
    normal.font.size = Pt(12)
    normal.font.color.rgb = DARK

    # =========================================================================
    # HALAMAN SAMPUL (COVER)
    # =========================================================================
    for _ in range(3):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("LAPORAN FINAL PROYEK JARINGAN KOMPUTER")
    r.bold = True
    r.font.name = FONT_MAIN
    r.font.size = Pt(14)
    r.font.color.rgb = DARK

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("PERANCANGAN, IMPLEMENTASI, DAN PENGUJIAN\nJARINGAN ENTERPRISE MULTI-CABANG\nBANK MANDORO")
    r.bold = True
    r.font.name = FONT_MAIN
    r.font.size = Pt(18)
    r.font.color.rgb = DARK

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(
        "1 Kantor Pusat & Data Center (Kota Yogyakarta) + 5 Kantor Cabang DIY\n"
        "(Sleman, Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta) + Zona Eksternal ISP & Interbank\n"
        "Berbasis Cisco Packet Tracer 8.x"
    )
    r.font.name = FONT_MAIN
    r.font.size = Pt(11.5)
    r.font.color.rgb = MUTED

    add_table(
        doc,
        ["Atribut Proyek", "Nilai Terverifikasi dari Audit Workspace"],
        [
            ["Nama Proyek / Organisasi", "BANK MANDORO (Institusi Perbankan Enterprise Multi-Cabang)"],
            ["Cakupan Lokasi", "1 Kantor Pusat (Kota Yogyakarta), 5 Cabang DIY (SLM, BTL, GK, KP, YK), 1 Zona Eksternal"],
            ["Total Perangkat Jaringan & Host", "189 perangkat BM-* (197 total objek PT termasuk 8 Power Distribution Device)"],
            ["Total Koneksi Jaringan", "216 tautan kabel (wired) + 12 asosiasi nirkabel (WiFi)"],
            ["Total Berkas Konfigurasi CLI", "39 berkas konfigurasi aktual (38 Cisco IOS + 1 Cisco ASA 5506-X) di folder configs/"],
            ["Platform Simulasi & Berkas", "Cisco Packet Tracer 8.x — BANK-MANDORO-FINAL-RAPI.pkt.pka (2,23 MB)"],
            ["Metode Dokumentasi", "Audit langsung atas seluruh konfigurasi, snapshot topologi, dan checklist pengujian live"],
        ],
        col_widths=[6.0, 10.6],
        font_size=9.5,
    )

    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Disusun sebagai Laporan Akhir & Dokumentasi Teknis Proyek Jaringan Komputer\nYogyakarta, 2026")
    r.font.name = FONT_MAIN
    r.font.size = Pt(11.5)
    r.font.color.rgb = DARK

    # =========================================================================
    # RINGKASAN HASIL AUDIT PROYEK (TAHAP 1)
    # =========================================================================
    doc.add_page_break()
    add_h2(doc, "RINGKASAN HASIL AUDIT PROYEK (TAHAP 1)")
    add_p(
        doc,
        "Sebelum penyusunan laporan final, dilakukan audit menyeluruh terhadap seluruh 123 berkas di direktori proyek "
        "bank-mandoro, meliputi 39 berkas konfigurasi Cisco IOS/ASA (configs/BM-*.txt), snapshot topologi "
        "(data/topology_snapshot.json), berkas Packet Tracer (.pka), skrip otomasi (scripts/), dan dokumen hasil "
        "pengujian live (CHECKLIST-UJI-PUSAT.md, CHECKLIST-UJI-SLEMAN.md, CHECKLIST-UJI-4-CABANG.md, "
        "CHECKLIST-UJI-LENGKAP.md, DIFF-CHECK-CABANG.md). Prinsip utama audit adalah tidak mengarang perangkat, "
        "IP, konfigurasi, maupun hasil uji yang tidak memiliki bukti nyata."
    )

    add_table(
        doc,
        ["Aspek Audit", "Temuan Factual di Workspace", "Status Audit"],
        [
            ["Kategori Organisasi", "Perbankan Enterprise Multi-Cabang (BANK MANDORO: 1 Pusat + 5 Cabang DIY + Zona Eksternal)", "TERVERIFIKASI"],
            ["Inventaris Perangkat & Link", "189 perangkat BM-* (39 perangkat CLI terkonfigurasi, 1 switch unmanaged BM-EXT-SW-IB, 1 WLC-2504, 16 Server-PT, 6 AccessPoint-PT, 3 Cloud-PT, 123 end-device: 63 PC, 23 WiredEndDevice, 18 Printer, 13 IP Phone 7960, 6 Laptop) dengan 216 kabel + 12 WiFi", "TERVERIFIKASI"],
            ["Fitur L2/L3 & Keamanan", "VLAN (28 switch), Trunk Native 99 (26 switch), Inter-VLAN Routing (12 L3 switch), Rapid-PVST (28), PortFast (16), BPDU Guard (15), LACP Po1 (12), HSRP v2 (14), DHCP Server/Relay (5 router + 12 relay + Server Pusat), SSH v2 (38 IOS + 1 ASA), ACL 99 VTY (36), Port Security (15), DHCP Snooping (14), DAI (13), Extended ACL (12), OSPF Area 0 (19), Voice VLAN (12) + CME (1), ASA 5506-X NAT/DMZ (1), Syslog (20)", "TERVERIFIKASI"],
            ["Konsistensi Template 5 Cabang", "Template diff-check 20/20 berkas konfigurasi 4 cabang baru (BTL, GK, KP, YK) terhadap Sleman menghasilkan 0 logic diff", "TERVERIFIKASI"],
            ["Berkas Packet Tracer (.pkt)", "Tersedia BANK-MANDORO-FINAL-RAPI.pkt.pka dan BANK-MANDORO-FINAL.pkt.pka (mode Activity Wizard); belum diekspor menjadi berkas .pkt murni di disk", "BELUM DIVERIFIKASI (.pkt murni)"],
            ["Screenshot Hasil Uji CLI/Ping", "Di folder LUARAN-DOSEN/assets/ tersedia 4 gambar diagram arsitektur/topologi/failover; belum tersedia tangkapan layar (screenshot) CLI/ping terpisah di disk", "BELUM DIVERIFIKASI"],
            ["Pengujian Opsional & Serangan Aktif", "Ping PC-DIREKSI, uji deny PRT-TELLER1, failover Interbank R1 Se0/2/1, simulasi pelanggaran Port Security (>2 MAC) & ARP spoofing DAI, serta uji kirim Mail/FTP/Syslog end-to-end", "BELUM DIVERIFIKASI"],
        ],
        col_widths=[4.2, 9.2, 3.2],
        font_size=8.6,
    )

    # =========================================================================
    # BAB I: PENDAHULUAN
    # =========================================================================
    add_bab_heading(doc, "BAB I", "Pendahuluan")

    add_h2(doc, "1.1 Latar Belakang")
    add_p(
        doc,
        "Institusi perbankan modern mengandalkan infrastruktur jaringan komputer yang selalu tersedia (high availability), "
        "tersegmentasi ketat, dan terlindungi dari ancaman internal maupun eksternal. Setiap gangguan pada jalur komunikasi "
        "antar-cabang, kegagalan gateway lokal, atau kebocoran akses dari zona publik menuju sistem Core Banking dan "
        "database nasabah dapat mengakibatkan terhentinya layanan transaksi, kerugian finansial, serta pelanggaran regulasi "
        "keamanan informasi perbankan."
    )
    add_p(
        doc,
        "Proyek ini merancang, mengimplementasikan, dan menguji infrastruktur jaringan enterprise untuk BANK MANDORO "
        "yang terdiri atas 1 Kantor Pusat sekaligus Data Center di Kota Yogyakarta, 5 Kantor Cabang di Daerah Istimewa "
        "Yogyakarta (Sleman, Bantul, Gunungkidul, Kulon Progo, dan Kota Yogyakarta), serta 1 Zona Eksternal yang "
        "merepresentasikan konektivitas Internet (ISP) dan jaringan antar-bank (Interbank BI-FAST / ATM Bersama). "
        "Seluruh rancangan direalisasikan secara penuh dalam simulator Cisco Packet Tracer 8.x menggunakan pendekatan "
        "arsitektur hierarkis, redundansi berlapis (L2, L3, dan Dual-WAN), serta pertahanan keamanan berlapis (defense-in-depth)."
    )

    add_h2(doc, "1.2 Rumusan Masalah")
    add_bullet(doc, "Bagaimana merancang topologi jaringan enterprise multi-cabang yang terstruktur, scalable, dan seragam antara Kantor Pusat dan 5 Kantor Cabang?")
    add_bullet(doc, "Bagaimana menerapkan segmentasi VLAN, perencanaan IP Address, dan routing dinamis OSPF agar seluruh departemen dan cabang saling terhubung secara terukur?")
    add_bullet(doc, "Bagaimana menjamin ketersediaan tinggi (high availability) pada Layer 2, Layer 3 gateway, dan jalur WAN menggunakan Rapid-PVST, LACP EtherChannel, HSRP v2, serta Dual-WAN OSPF?")
    add_bullet(doc, "Bagaimana mengamankan jaringan perbankan dari akses tidak sah melalui kombinasi Port Security, DHCP Snooping, Dynamic ARP Inspection (DAI), Extended ACL per zona, SSH v2 terbatas, dan Firewall ASA 5506-X 3-zona?")
    add_bullet(doc, "Bagaimana memverifikasi kinerja konektivitas, isolasi keamanan, dan mekanisme failover secara objektif serta mendokumentasikannya secara akurat?")

    add_h2(doc, "1.3 Tujuan Proyek")
    add_bullet(doc, "Membangun topologi lengkap BANK MANDORO di Cisco Packet Tracer mencakup 189 perangkat BM-* dan 216 tautan kabel serta 12 koneksi nirkabel.")
    add_bullet(doc, "Mengonfigurasi 39 perangkat jaringan aktif (router, multilayer switch, access switch, firewall ASA, dan server VoIP CME) menggunakan skema IP deterministik berbasis ID situs.")
    add_bullet(doc, "Mengimplementasikan redundansi penuh (LACP, Rapid-PVST, HSRP v2, Dual-WAN OSPF) serta layanan enterprise (DHCP, DNS, HTTP/DMZ, ATM Switching, VoIP, WiFi).")
    add_bullet(doc, "Menguji dan mendokumentasikan hasil verifikasi secara transparan dengan memisahkan skenario yang telah terverifikasi live dan yang masih menjadi rencana pengujian.")

    add_h2(doc, "1.4 Manfaat Proyek")
    add_bullet(doc, "Menjadi cetak biru (blueprint) teknis jaringan perbankan multi-cabang yang siap direplikasi untuk pembukaan cabang baru dengan metode template otomatis.", bold_prefix="Manfaat Praktis: ")
    add_bullet(doc, "Memperkuat kompetensi perancangan jaringan enterprise Cisco mencakup switching L2/L3, routing OSPF, FHRP, firewall perimeter ASA, dan keamanan akses.", bold_prefix="Manfaat Akademis: ")
    add_bullet(doc, "Menyediakan dokumentasi audit-ready yang memetakan setiap perangkat, subnet, kebijakan ACL, dan hasil pengujian secara terverifikasi.", bold_prefix="Manfaat Dokumentasi: ")

    add_h2(doc, "1.5 Ruang Lingkup Implementasi")
    add_bullet(doc, "Lingkungan simulasi menggunakan Cisco Packet Tracer 8.x dengan berkas utama BANK-MANDORO-FINAL-RAPI.pkt.pka.")
    add_bullet(doc, "Cakupan jaringan meliputi Kantor Pusat (10.0.0.0/16), 5 Cabang DIY (10.1.0.0/16 s.d. 10.5.0.0/16), link WAN Serial P2P (10.255.x.x/30), dan Zona Eksternal (ISP 203.0.113.0/24, Interbank 172.16.100.0/24).")
    add_bullet(doc, "Tidak mencakup enkripsi IPsec VPN pada link WAN maupun integrasi perangkat fisik nyata; seluruh pengujian dilakukan pada lingkungan simulasi Packet Tracer.")

    # =========================================================================
    # BAB II: PERANCANGAN JARINGAN
    # =========================================================================
    add_bab_heading(doc, "BAB II", "Perancangan Jaringan")

    add_h2(doc, "2.1 Profil dan Kebutuhan Organisasi")
    add_p(
        doc,
        "BANK MANDORO beroperasi sebagai bank regional di Daerah Istimewa Yogyakarta dengan 1 Kantor Pusat & Data Center "
        "di Kota Yogyakarta serta 5 Kantor Cabang yang melayani nasabah di seluruh kabupaten/kota DIY. Karakteristik "
        "operasional perbankan menuntut pemisahan tegas antara jaringan operasional teller/CS, perangkat publik seperti "
        "ATM/CDM dan WiFi tamu, perangkat keamanan fisik (CCTV/NVR dan Access Control), serta zona kritis Data Center "
        "dan manajemen IT/NOC."
    )

    add_h2(doc, "2.2 Analisis Kebutuhan Jaringan")
    add_table(
        doc,
        ["Kategori Kebutuhan", "Spesifikasi Teknis yang Dirancang", "Implementasi di BANK MANDORO"],
        [
            ["Segmentasi Logis", "Pemisahan broadcast domain per departemen & tingkat sensitivitas data", "19 ID VLAN terstandar (17 VLAN di Pusat, 11 VLAN di setiap Cabang)"],
            ["Redundansi L2 & L3", "Zero single point of failure pada core/distribusi dan gateway klien", "Dual Core/Dist Switch, LACP Po1 (2x100 Mbps), Rapid-PVST Root/Secondary, HSRP v2"],
            ["Redundansi WAN", "Failover otomatis jika jalur WAN utama ke Kantor Pusat terputus", "Dual-WAN Serial per cabang: Utama (OSPF cost 10 -> PUSAT-R1) & Backup (cost 100 -> PUSAT-R2)"],
            ["Keamanan Perimeter", "Pemisahan zona Inside, DMZ (Web Internet Banking), dan Outside (ISP)", "Cisco ASA 5506-X (security-level 100/50/0), Static NAT DMZ & PAT Inside, ACL OUTSIDE-IN/DMZ-IN"],
            ["Keamanan Akses L2/L3", "Pencegahan rogue switch, MAC flooding, rogue DHCP, ARP spoofing, akses ilegal", "PortFast + BPDU Guard, Port Security, DHCP Snooping, DAI, Extended ACL per SVI, SSH v2 + ACL 99"],
            ["Layanan Enterprise", "Otomasi IP, resolusi nama, VoIP, ATM Switching, WiFi, monitoring", "DHCP Server Pusat + IOS DHCP Cabang, DNS, HTTP/DMZ, CME VoIP 2811, WLC 2504, Syslog"],
            ["Skalabilitas Cabang", "Penambahan cabang baru tanpa kesalahan konfigurasi manual", "Skema IP mekanis 10.<SITE_ID>.<VLAN>.0/24 + generator template Python (0 logic diff)"],
        ],
        col_widths=[3.4, 5.8, 7.4],
        font_size=8.6,
    )

    add_h2(doc, "2.3 Penjelasan Topologi dan Arsitektur Jaringan")
    add_p(
        doc,
        "Jaringan BANK MANDORO menerapkan arsitektur hierarkis Enterprise Campus dan Hub-and-Spoke Dual-WAN. "
        "Kantor Pusat bertindak sebagai Hub sekaligus Data Center dengan pasangan Core Switch Layer 3 "
        "(BM-PUSAT-CORE1 & BM-PUSAT-CORE2), pasangan WAN/Edge Router (BM-PUSAT-R1 & BM-PUSAT-R2), serta "
        "Firewall Perimeter (BM-PUSAT-ASA1). Setiap Kantor Cabang bertindak sebagai Spoke dengan pola standar "
        "Collapsed Core/Distribution: 1 WAN Router (BM-<KODE>-R1), 2 Distribution Switch Layer 3 (DIST1 & DIST2), "
        "dan 2 Access Switch Layer 2 (SW-FO untuk Front Office dan SW-BO untuk Back Office)."
    )
    add_p(
        doc,
        "Pada kanvas Cisco Packet Tracer (BANK-MANDORO-FINAL-RAPI.pkt.pka), seluruh 189 perangkat dikelompokkan "
        "secara visual ke dalam 7 kotak warna (bounding box) agar mudah dipresentasikan: (1) Zona Eksternal ISP & Interbank, "
        "(2) Kantor Pusat & Data Center, serta (3–7) lima kotak Kantor Cabang DIY (Sleman, Bantul, Gunungkidul, Kulon Progo, "
        "dan Kota Yogyakarta)."
    )

    add_figure(doc, "diagram_topologi_arsitektur.png", "Gambar 2.1 Diagram Arsitektur Jaringan Enterprise BANK MANDORO (Pusat, Eksternal, dan 5 Cabang DIY)", width_inches=5.8)
    add_figure(doc, "diagram_topologi_live_pt.png", "Gambar 2.2 Peta Tata Letak 7 Kotak Topologi Live pada Cisco Packet Tracer (189 Perangkat, 216 Kabel)", width_inches=5.8)

    add_h2(doc, "2.4 Fungsi dan Justifikasi Setiap Perangkat")
    add_table(
        doc,
        ["Perangkat / Model", "Jumlah", "Peran dalam Topologi", "Justifikasi Pemilihan Perangkat"],
        [
            ["Cisco 2911 + HWIC-2T", "9 unit", "2 Router Edge/WAN Pusat (R1/R2), 5 Router WAN Cabang, 2 Router Eksternal (ISP & Interbank)", "Mendukung slot HWIC-2T (Serial WAN P2P), 3x GigabitEthernet, OSPF, HSRP, dan IOS DHCP Server lokal cabang."],
            ["Cisco 2811", "1 unit", "BM-PUSAT-CME1 (CallManager Express VoIP Pusat & 5 Cabang)", "Model router di Packet Tracer yang mendukung fitur telephony-service (CME) untuk registrasi seluruh IP Phone 7960."],
            ["Cisco ASA 5506-X", "1 unit", "BM-PUSAT-ASA1 (Perimeter Firewall 3-Zona: Inside, DMZ, Outside)", "Menyediakan stateful inspection, pembagian security-level (100/50/0), Static NAT DMZ, dan Dynamic PAT untuk trafik Internet."],
            ["Cisco Catalyst 3560-24PS", "12 unit", "2 Core L3 Pusat (CORE1/2) + 10 Distribution L3 Cabang (5x DIST1/2)", "Switch Multilayer dengan dukungan ip routing, SVI, HSRP v2, OSPF, Extended ACL, LACP, dan PoE untuk jalur akses."],
            ["Cisco Catalyst 2960-24TT", "17 unit", "6 Access Switch Pusat (OPS, CORP, ITSEC, SRV, DMZ, EDGE), 10 Access Switch Cabang (5x FO/BO), 1 Switch Interbank (EXT-SW-IB)", "Switch akses L2 ekonomis dengan dukungan 802.1Q trunk, Voice VLAN, Rapid-PVST, PortFast/BPDU Guard, Port Security, DHCP Snooping, dan DAI."],
            ["Cisco WLC 2504 & AccessPoint-PT", "1 WLC + 6 AP", "Kontroler WiFi terpusat di Pusat + 1 AP Pusat + 5 AP Cabang (WiFi Guest/Rapat)", "Memisahkan SSID WiFi korporat/rapat dengan WiFi tamu (VLAN 80) serta mempermudah manajemen nirkabel."],
            ["Server-PT", "16 unit", "8 Server Data Center Pusat (DHCP/DNS, Core, DB, ATM Switch, Mail, FTP, Syslog, NVR), 1 Web DMZ, 2 Server Eksternal (BI-FAST, ISP Web), dan 5 NVR Cabang", "Memisahkan fungsi layanan kritikal di Pusat serta menyediakan perekaman CCTV lokal di setiap cabang agar tidak membebani jalur WAN."],
            ["Cloud-PT", "3 unit", "Representasi awan jaringan WAN/Internet/Interbank pada kanvas topologi", "Memvisualisasikan segmen penyedia layanan eksternal pada topologi."],
            ["End-Device (63 PC, 23 WiredEndDevice, 18 Printer, 13 IP Phone 7960, 6 Laptop)", "123 unit", "Workstation operasional (Teller, CS, Kredit, Kacab, Direksi, IT/NOC, Keuangan, HRD), ATM/CDM, CCTV, IP Phone, Printer, dan WiFi Guest", "Merepresentasikan beban kerja realistis setiap departemen perbankan di Kantor Pusat maupun 5 Cabang."],
        ],
        col_widths=[3.5, 1.8, 5.2, 6.1],
        font_size=8.3,
    )

    add_h2(doc, "2.5 Pembagian Departemen dan VLAN")
    add_p(
        doc,
        "BANK MANDORO menerapkan 19 ID VLAN terstandar. Kantor Pusat menggunakan 17 VLAN (termasuk VLAN khusus "
        "Data Center, Direksi, IT/NOC, Keuangan, HRD, Access Control, dan Transit ASA), sedangkan setiap Kantor Cabang "
        "menggunakan 11 VLAN operasional yang identik (termasuk VLAN 40 Kepala Cabang)."
    )
    add_table(
        doc,
        ["VLAN ID", "Nama VLAN", "Cakupan Lokasi", "Departemen / Fungsi", "Kebijakan Akses Utama"],
        [
            ["10", "TELLER", "Pusat & 5 Cabang", "Workstation Teller transaksi tunai", "Akses Core Banking, DNS, Printer, VoIP"],
            ["20", "CS", "Pusat & 5 Cabang", "Customer Service & layanan nasabah", "ACL ketat: permit Core/DNS/Printer; deny Direksi, DB, IT/NOC"],
            ["30", "KREDIT_MKT", "Pusat & 5 Cabang", "Analis Kredit & Marketing", "Akses aplikasi operasional & Core Banking"],
            ["40", "KACAB", "5 Cabang saja", "Kepala Cabang (Branch Manager)", "Akses penuh operasional cabang & laporan ke Pusat"],
            ["50", "CCTV", "Pusat & 5 Cabang", "IP Camera & NVR lokal", "ACL ketat: hanya trafik lokal VLAN 50 & monitoring IT/NOC; deny Server DC"],
            ["60", "VOIP", "Pusat & 5 Cabang", "Cisco IP Phone 7960 & Server CME", "Voice VLAN terpisah; registrasi SCCP port 2000 ke 10.0.60.10"],
            ["70", "PRINTER", "Pusat & 5 Cabang", "Printer Struk Teller & Printer CS", "ACL ketat: deny akses keluar menuju VLAN 100 Server DC"],
            ["80", "WIFI_GUEST", "Pusat & 5 Cabang", "WiFi Tamu / Ruang Rapat", "ACL isolasi total dari 10.0.0.0/8; hanya permit DNS, Web DMZ, & Internet"],
            ["85", "ATM_CDM", "Pusat & 5 Cabang", "Mesin ATM / CDM (PCI-DSS zone)", "ACL super ketat: hanya permit ke Server ATM Switch (10.0.100.30)"],
            ["90", "MANAGEMENT", "Pusat & 5 Cabang", "IP Manajemen SVI Switch & PC IT Cabang", "Sumber sah akses SSH v2 (diizinkan oleh ACL 99)"],
            ["99", "NATIVE", "Pusat & 5 Cabang", "Native VLAN khusus trunk 802.1Q", "Tidak digunakan untuk host; mitigasi serangan VLAN Hopping"],
            ["100", "SERVER", "Pusat saja", "Data Center (DHCP/DNS, Core, DB, ATM, Mail, FTP, Syslog)", "Zona kritis berkeamanan tinggi; IP statis .10 s.d. .33"],
            ["110", "DIREKSI", "Pusat saja", "Ruang Direksi & Eksekutif", "Diblokir dari akses CS/Guest/CCTV/ATM"],
            ["120", "IT_NOC", "Pusat saja", "Admin IT & Network Operations Center", "Zona manajemen utama yang diizinkan SSH ke seluruh 39 perangkat"],
            ["130", "KEUANGAN", "Pusat saja", "Divisi Keuangan & Akuntansi", "Akses operasional keuangan; terlindung dari VLAN 20 CS"],
            ["140", "HRD", "Pusat saja", "Divisi Sumber Daya Manusia", "Akses operasional HRD"],
            ["150", "DMZ", "Pusat (ASA1 Gi1/2)", "Web Server Internet Banking (10.0.150.10)", "Zona semi-publik di belakang ASA (security-level 50)"],
            ["160", "ACCESS_ALARM", "Pusat saja", "Sistem Access Control & Alarm Brankas", "Terpisah dari jaringan pengguna umum"],
            ["250", "TRANSIT_ASA_IN", "Pusat saja", "Transit L3 Core1/2 <-> ASA1 Inside", "Subnet /28 (10.0.250.0/28) dengan HSRP VIP 10.0.250.1"],
        ],
        col_widths=[1.4, 2.7, 2.7, 4.4, 5.4],
        font_size=8.0,
    )

    add_h2(doc, "2.6 Perencanaan IP Address dan Subnetting")
    add_p(
        doc,
        "BANK MANDORO menggunakan blok alamat privat RFC 1918 kelas A (10.0.0.0/8) dengan aturan penurunan mekanis "
        "yang sangat terstruktur: 10.<SITE_ID>.<VLAN_ID>.0/24. Oktet kedua membedakan lokasi (0 = Pusat, 1 = Sleman, "
        "2 = Bantul, 3 = Gunungkidul, 4 = Kulon Progo, 5 = Kota Yogyakarta), sedangkan oktet ketiga selalu sama "
        "dengan nomor VLAN. Pola ini menghilangkan ambiguitas saat troubleshooting dan memungkinkan otomasi penuh "
        "via skrip generator."
    )
    add_table(
        doc,
        ["Site ID", "Kode", "Lokasi", "Blok LAN (/16)", "WAN Utama (R1 Se0/0/0)", "WAN Backup (R1 Se0/0/1)", "Transit L3 Lokal"],
        [
            ["0", "PUSAT", "Kantor Pusat Yogyakarta", "10.0.0.0/16", "10.255.0.0/30 (CORE1-R1)", "10.255.0.4/30 (CORE2-R2)", "10.0.250.0/28 (ASA In), 10.0.251.0/28 (ASA Out)"],
            ["1", "SLM", "Cabang Sleman", "10.1.0.0/16", "10.255.1.0/30 (.1 <-> .2)", "10.255.1.4/30 (.5 <-> .6)", "10.1.250.0/30 & .4/30"],
            ["2", "BTL", "Cabang Bantul", "10.2.0.0/16", "10.255.2.0/30 (.1 <-> .2)", "10.255.2.4/30 (.5 <-> .6)", "10.2.250.0/30 & .4/30"],
            ["3", "GK", "Cabang Gunungkidul", "10.3.0.0/16", "10.255.3.0/30 (.1 <-> .2)", "10.255.3.4/30 (.5 <-> .6)", "10.3.250.0/30 & .4/30"],
            ["4", "KP", "Cabang Kulon Progo", "10.4.0.0/16", "10.255.4.0/30 (.1 <-> .2)", "10.255.4.4/30 (.5 <-> .6)", "10.4.250.0/30 & .4/30"],
            ["5", "YK", "Cabang Kota Yogyakarta", "10.5.0.0/16", "10.255.5.0/30 (.1 <-> .2)", "10.255.5.4/30 (.5 <-> .6)", "10.5.250.0/30 & .4/30"],
            ["EXT", "EXT", "ISP & Interbank", "203.0.113.0/24 & 172.16.100.0/24", "198.51.100.0/30 (ISP1) & .4/30 (ISP2)", "172.16.255.0/30 (IB1) & .4/30 (IB2)", "NAT Publik Web DMZ: 203.0.113.10 -> 10.0.252.10 -> 10.0.150.10"],
        ],
        col_widths=[1.1, 1.3, 2.8, 2.6, 3.0, 2.9, 2.9],
        font_size=7.9,
    )
    add_p(
        doc,
        "Konvensi oktet keempat pada setiap VLAN /24: .1 untuk HSRP Virtual IP (default gateway klien), .2 untuk "
        "SVI Core1/Dist1 (Active), .3 untuk SVI Core2/Dist2 (Standby), .10–.49 dicadangkan untuk perangkat statis "
        "(server, NVR, manajemen switch), dan .50–.254 dialokasikan dinamis oleh DHCP."
    )

    add_h2(doc, "2.7 Rancangan Redundansi dan Keamanan Jaringan")
    add_p(
        doc,
        "Redundansi dirancang tanpa celah tunggal pada tiga lapisan: (1) Layer 2 menggunakan Dual-Uplink dari setiap "
        "Access Switch ke Core1/Core2 (atau Dist1/Dist2), digabungkan dengan LACP EtherChannel (Port-Channel 1) "
        "berkapasitas 200 Mbps Full-Duplex dan Rapid-PVST (Priority 4096 pada Primary, 8192 pada Secondary); "
        "(2) Layer 3 menggunakan HSRP v2 (Priority 110 + Preempt pada Primary, Priority 100 pada Secondary) untuk "
        "16 SVI Pusat, 10 SVI per Cabang, dan Edge WAN Group 251 (PUSAT-R1/R2); (3) WAN menggunakan Dual-Serial "
        "OSPF Area 0 dengan manipulasi cost (10 vs 100) sehingga kegagalan jalur utama otomatis dialihkan ke jalur backup."
    )
    add_figure(doc, "diagram_fhrp_failover.png", "Gambar 2.3 Mekanisme Redundansi HSRP v2, LACP, Rapid-PVST, dan Dual-WAN OSPF BANK MANDORO", width_inches=5.8)

    add_p(
        doc,
        "Keamanan diterapkan berlapis (defense-in-depth): Perimeter dijaga oleh ASA 5506-X; antar-VLAN disaring oleh "
        "5 Extended ACL per situs (VLAN 20 CS, VLAN 50 CCTV, VLAN 70 Printer, VLAN 80 Guest, VLAN 85 ATM); "
        "akses manajemen dibatasi hanya SSH v2 dengan ACL 99 (dari VLAN 120 IT/NOC dan VLAN 90 Management); "
        "serta port akses diamankan oleh Port Security (max 2, sticky, restrict), DHCP Snooping, DAI, BPDU Guard, "
        "dan shutdown pada seluruh port tidak terpakai."
    )

    # =========================================================================
    # BAB III: IMPLEMENTASI DAN KONFIGURASI (12 SUB-BAB, MASING-MASING 5 POIN WAJIB)
    # =========================================================================
    add_bab_heading(doc, "BAB III", "Implementasi dan Konfigurasi")
    add_p(
        doc,
        "Bab ini mendokumentasikan implementasi aktual seluruh fitur jaringan BANK MANDORO berdasarkan 39 berkas "
        "konfigurasi yang diaudit langsung dari direktori configs/. Setiap fitur dijelaskan mengikuti lima komponen "
        "wajib: tujuan konfigurasi, perangkat penerapan, cuplikan konfigurasi Cisco IOS/ASA aktual, penjelasan "
        "perintah penting, dan metode verifikasi."
    )

    # 3.1 Perangkat & Pengkabelan
    add_config_section(
        doc,
        "3.1 Implementasi Perangkat Jaringan dan Pengkabelan",
        "Membangun fondasi fisik dan identitas dasar seluruh perangkat jaringan (hostname, enkripsi sandi, banner peringatan hukum, interface loopback, dan penonaktifan port yang tidak digunakan) agar setiap perangkat teridentifikasi konsisten dan siap diintegrasikan ke topologi.",
        "Seluruh 39 perangkat CLI terkonfigurasi: 2 Router Eksternal (BM-EXT-ISP-RTR, BM-EXT-INTERBANK), 12 perangkat Pusat (BM-PUSAT-R1/R2, ASA1, CORE1/2, CME1, SW-OPS/CORP/ITSEC/SRV/DMZ/EDGE), dan 25 perangkat Cabang (5 situs x R1, DIST1/2, SW-FO/BO). Total 216 kabel fisik (straight-through, crossover, serial DCE/DTE) dan 12 asosiasi WiFi.",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 6–116)",
        """hostname BM-PUSAT-CORE1
service password-encryption
enable secret MandoroAdm!2026
banner motd # PERINGATAN: Akses terbatas hanya untuk Admin IT/NOC BANK MANDORO. #
!
interface Loopback0
 ip address 10.0.254.1 255.255.255.255
!
interface range FastEthernet0/4 - 22
 description UNUSED
 shutdown""",
        [
            ("hostname <NAMA>", "Menetapkan identitas unik perangkat mengikuti standar penamaan BM-<LOKASI>-<PERAN>."),
            ("service password-encryption & enable secret", "Mengenkripsi sandi teks biasa dan melindungi mode privileged EXEC dengan hash MD5/Type 5."),
            ("banner motd", "Menampilkan peringatan hukum akses terbatas sebelum sesi login dimulai."),
            ("interface Loopback0", "Menyediakan alamat IP stabil (/32) sebagai Router-ID OSPF yang tidak pernah down selama perangkat hidup."),
            ("interface range ... shutdown", "Menutup secara administratif seluruh port yang tidak digunakan (diterapkan di seluruh 39 perangkat CLI) guna mencegah akses fisik ilegal."),
        ],
        [
            ("show ip interface brief", "Memastikan interface aktif berstatus up/up dan port tidak terpakai berstatus administratively down/down."),
            ("show cdp neighbors", "Memverifikasi keterhubungan fisik kabel antar-switch dan router sesuai tabel koneksi."),
        ],
    )

    # 3.2 VLAN
    add_config_section(
        doc,
        "3.2 Konfigurasi VLAN",
        "Memisahkan broadcast domain per departemen dan tingkat keamanan (Teller, CS, Kredit, Kacab, CCTV, VoIP, Printer, WiFi Guest, ATM/CDM, Management, Native, Server DC, Direksi, IT/NOC, Keuangan, HRD, Access Alarm, Transit ASA) agar lalu lintas sensitif terisolasi di Layer 2.",
        "Diterapkan pada seluruh 28 switch terkonfigurasi: 2 Core L3 Pusat (BM-PUSAT-CORE1/2), 6 Access Switch Pusat (SW-OPS, CORP, ITSEC, SRV, DMZ, EDGE), 10 Distribution L3 Cabang (BM-{SLM,BTL,GK,KP,YK}-DIST1/2), dan 10 Access Switch Cabang (SW-FO/BO). Switch BM-EXT-SW-IB di zona Interbank dibiarkan unmanaged/default.",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 20–54) & configs/BM-SLM-SW-FO.txt (baris 68–109)",
        """vlan 10
 name TELLER
vlan 20
 name CS
vlan 60
 name VOIP
vlan 85
 name ATM_CDM
vlan 90
 name MANAGEMENT
vlan 99
 name NATIVE
vlan 100
 name SERVER
! --- Contoh port access & voice di BM-SLM-SW-FO ---
interface FastEthernet0/6
 description IP-PHONE-CS-1
 switchport mode access
 switchport access vlan 20
 switchport voice vlan 60""",
        [
            ("vlan <ID> / name <NAMA>", "Membuat database VLAN lokal pada switch beserta nama deskriptif yang seragam di seluruh situs."),
            ("switchport mode access", "Memaksa port bekerja pada mode access sehingga tidak bernegosiasi menjadi trunk (mencegah serangan DTP)."),
            ("switchport access vlan <ID>", "Menempatkan host data ke dalam VLAN departemen yang sesuai."),
            ("switchport voice vlan 60", "Mengalokasikan VLAN suara khusus (VLAN 60) bagi IP Phone Cisco 7960 secara bersamaan dengan VLAN data (diterapkan di 12 access switch)."),
        ],
        [
            ("show vlan brief", "Memastikan seluruh ID VLAN berstatus active dan setiap port access terpetakan ke VLAN yang benar."),
            ("show interfaces switchport", "Memverifikasi mode administratif, access VLAN, dan voice VLAN pada port tertentu."),
        ],
    )

    # 3.3 Trunk
    add_config_section(
        doc,
        "3.3 Konfigurasi Trunk (802.1Q dan Native VLAN 99)",
        "Mengalirkan lalu lintas banyak VLAN secara bersamaan melalui satu tautan fisik antar-switch (Access ke Distribution/Core dan antar Core/Distribution) dengan memindahkan Native VLAN dari default VLAN 1 ke VLAN 99 untuk mencegah VLAN Hopping.",
        "Diterapkan pada 26 switch ber-trunk: BM-PUSAT-CORE1/2, BM-PUSAT-SW-OPS/CORP/ITSEC/SRV, serta seluruh 10 DIST1/2 dan 10 SW-FO/BO pada 5 cabang. (BM-PUSAT-SW-DMZ dan SW-EDGE hanya melayani satu VLAN tunggal sehingga tidak memerlukan trunk).",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 81–86) & configs/BM-SLM-SW-FO.txt (baris 51–57)",
        """! --- Pada Switch L3 Catalyst 3560 (BM-PUSAT-CORE1) ---
interface GigabitEthernet0/2
 description TRUNK-KE-SW-SRV-Gi0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
 no shutdown
! --- Pada Switch L2 Catalyst 2960 (BM-SLM-SW-FO) ---
interface GigabitEthernet0/1
 description TRUNK-KE-SLM-DIST1-Gi0/2
 switchport mode trunk
 switchport trunk native vlan 99
 no shutdown""",
        [
            ("switchport trunk encapsulation dot1q", "Menetapkan standar penandaan frame IEEE 802.1Q (wajib pada Catalyst 3560 sebelum mengaktifkan mode trunk)."),
            ("switchport mode trunk", "Mengaktifkan interface sebagai jalur trunk permanen."),
            ("switchport trunk native vlan 99", "Mengubah VLAN tanpa tag (untagged) ke VLAN 99 yang tidak berisi host pengguna guna mitigasi serangan double-tagging / VLAN Hopping."),
        ],
        [
            ("show interfaces trunk", "Memastikan mode on, enkapsulasi 802.1q, status trunking, Native VLAN 99, dan daftar VLAN yang diizinkan aktif."),
        ],
    )

    # 3.4 Inter-VLAN Routing
    add_config_section(
        doc,
        "3.4 Inter-VLAN Routing (SVI Multilayer Switch)",
        "Memungkinkan komunikasi antar-VLAN yang berbeda secara berkecepatan hardware (wire-speed) menggunakan Switch Virtual Interface (SVI) pada Multilayer Switch tanpa bottleneck Router-on-a-Stick.",
        "Diterapkan pada 12 Multilayer Switch Catalyst 3560-24PS: BM-PUSAT-CORE1/2 (masing-masing 16 SVI) dan 10 Distribution Switch cabang BM-{SLM,BTL,GK,KP,YK}-DIST1/2 (masing-masing 10 SVI).",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 17, 169–177, 263–270)",
        """ip routing
!
interface Vlan10
 description GW-TELLER
 ip address 10.0.10.2 255.255.255.0
 no shutdown
!
interface Vlan100
 description GW-SERVER-DC
 ip address 10.0.100.2 255.255.255.0
 no shutdown""",
        [
            ("ip routing", "Mengaktifkan kapabilitas routing Layer 3 pada switch Catalyst 3560."),
            ("interface Vlan<ID>", "Membuat interface virtual Layer 3 (SVI) sebagai gerbang perutean untuk VLAN terkait."),
            ("ip address <IP> <MASK>", "Menetapkan IP fisik switch (.2 pada Primary, .3 pada Secondary) sebagai antarmuka routing antar-VLAN."),
        ],
        [
            ("show ip route connected", "Memastikan seluruh subnet SVI terdaftar sebagai rute Directly Connected (C)."),
            ("show ip interface brief", "Memastikan seluruh interface Vlan<ID> berstatus up/up."),
        ],
    )

    # 3.5 STP
    add_config_section(
        doc,
        "3.5 Spanning Tree Protocol (Rapid-PVST, Root Priority, PortFast, BPDU Guard)",
        "Mencegah terjadinya Layer 2 switching loop pada topologi dual-uplink yang redundan, mempercepat waktu konvergensi (Rapid-PVST), serta memastikan jalur root bridge selaras dengan HSRP Active sambil melindungi port akses dari rogue switch.",
        "Rapid-PVST diterapkan pada seluruh 28 switch terkonfigurasi. Root Primary (priority 4096) pada BM-PUSAT-CORE1 dan 5x DIST1; Root Secondary (priority 8192) pada BM-PUSAT-CORE2 dan 5x DIST2. PortFast aktif pada 16 Access Switch (SW-OPS/CORP/ITSEC/SRV/DMZ/EDGE + 10 branch SW-FO/BO); BPDU Guard aktif pada 15 Access Switch (semua kecuali SW-EDGE yang terhubung ke router/ASA).",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 18, 56) & configs/BM-SLM-SW-FO.txt (baris 17, 68–73)",
        """! --- Pada CORE1 / DIST1 (Root Primary) ---
spanning-tree mode rapid-pvst
spanning-tree vlan 10,20,30,50,60,70,80,85,90,99,100,110,120,130,140,160,250 priority 4096
! --- Pada Access Switch (contoh BM-SLM-SW-FO) ---
spanning-tree mode rapid-pvst
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable""",
        [
            ("spanning-tree mode rapid-pvst", "Mengaktifkan Rapid Per-VLAN Spanning Tree (IEEE 802.1w) dengan konvergensi hitungan detik."),
            ("spanning-tree vlan ... priority 4096", "Menetapkan CORE1/DIST1 secara deterministik sebagai Root Bridge (priority 8192 pada CORE2/DIST2 sebagai cadangan)."),
            ("spanning-tree portfast", "Melewati fase listening/learning pada port end-device agar klien segera memperoleh IP DHCP."),
            ("spanning-tree bpduguard enable", "Mematikan port (err-disabled) secara otomatis jika menerima BPDU dari switch tidak sah pada port pengguna."),
        ],
        [
            ("show spanning-tree vlan 10", "Memverifikasi Root ID Priority 4106 (4096+10) dan status This bridge is the root pada CORE1/DIST1."),
            ("show spanning-tree summary", "Memastikan mode rapid-pvst aktif serta jumlah port forwarding dan blocking sesuai desain."),
        ],
    )

    # 3.6 EtherChannel
    add_config_section(
        doc,
        "3.6 EtherChannel (LACP Port-Channel 1)",
        "Menggabungkan dua tautan fisik FastEthernet antar-pasangan Core Switch (Pusat) maupun Distribution Switch (Cabang) menjadi satu tautan logis berkapasitas ganda (200 Mbps Full-Duplex) yang tidak diblokir STP serta tahan terhadap putusnya salah satu kabel.",
        "Diterapkan pada 12 Multilayer Switch (6 pasang): BM-PUSAT-CORE1 <-> CORE2 dan 5 pasang cabang BM-{SLM,BTL,GK,KP,YK}-DIST1 <-> DIST2 pada interface Fa0/23–Fa0/24.",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 59–71)",
        """interface range FastEthernet0/23 - 24
 description LACP-KE-CORE2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
 channel-group 1 mode active
 no shutdown
!
interface Port-channel1
 description PO1-CORE1-CORE2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99""",
        [
            ("channel-group 1 mode active", "Menggabungkan Fa0/23 dan Fa0/24 ke dalam Port-Channel 1 menggunakan protokol standar IEEE 802.3ad (LACP) mode aktif."),
            ("interface Port-channel1", "Mengonfigurasi parameter trunk 802.1Q dan Native VLAN 99 secara konsisten pada antarmuka logis gabungan."),
        ],
        [
            ("show etherchannel summary", "Memverifikasi status Po1(SU) (Layer 2, in-use) dengan protokol LACP serta kedua anggota Fa0/23(P) dan Fa0/24(P) berstatus bundled."),
        ],
    )

    # 3.7 HSRP
    add_config_section(
        doc,
        "3.7 HSRP v2 (Redundansi Default Gateway)",
        "Menyediakan alamat IP Virtual (VIP .1) sebagai default gateway yang selalu aktif bagi seluruh klien. Apabila switch Core1/Dist1 atau Router Edge R1 mengalami gangguan daya/link, perangkat Standby segera mengambil alih secara transparan tanpa perlu mengubah konfigurasi IP klien.",
        "Diterapkan pada 14 perangkat: BM-PUSAT-CORE1/2 (16 SVI), BM-PUSAT-R1/R2 (Edge WAN Gi0/1 Group 251 VIP 10.0.251.1), serta 10 Distribution Switch cabang BM-{SLM,BTL,GK,KP,YK}-DIST1/2 (10 SVI per cabang).",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 169–177) & configs/BM-PUSAT-R1.txt (HSRP Grp 251)",
        """! --- Pada BM-PUSAT-CORE1 (Active) ---
interface Vlan10
 description GW-TELLER
 ip address 10.0.10.2 255.255.255.0
 standby version 2
 standby 10 ip 10.0.10.1
 standby 10 priority 110
 standby 10 preempt
 no shutdown
! --- Pada BM-PUSAT-CORE2 (Standby) menggunakan IP .3 dan priority 100 ---""",
        [
            ("standby version 2", "Menggunakan HSRP versi 2 yang mendukung rentang nomor grup hingga 4095 (sehingga nomor grup dapat disamakan dengan VLAN ID) dan multicast 224.0.0.102."),
            ("standby <GRP> ip <VIP>", "Menentukan alamat gateway virtual (.1) yang digunakan oleh seluruh host pada VLAN tersebut."),
            ("standby <GRP> priority 110", "Memberikan prioritas lebih tinggi dari default (100) agar CORE1/DIST1/R1 terpilih sebagai router Active."),
            ("standby <GRP> preempt", "Memastikan perangkat Primary otomatis merebut kembali peran Active setelah pulih dari gangguan."),
        ],
        [
            ("show standby brief", "Memastikan seluruh grup berstatus Active pada Primary (CORE1/DIST1/R1) dan Standby pada Secondary (CORE2/DIST2/R2) dengan Virtual IP yang seragam."),
        ],
    )

    # 3.8 DHCP
    add_config_section(
        doc,
        "3.8 Layanan DHCP (Server Pusat, Relay Agent, dan IOS DHCP Cabang)",
        "Mengotomatiskan distribusi alamat IP, subnet mask, default gateway, DNS Server (10.0.100.10), dan TFTP Server VoIP (Option 150 -> 10.0.60.10) untuk seluruh klien di Kantor Pusat maupun 5 Kantor Cabang sehingga mencegah konflik IP manual.",
        "Kantor Pusat menggunakan server terdedikasi BM-PUSAT-SRV-DHCPDNS (10.0.100.10, 12 GUI pool) dengan DHCP Relay (ip helper-address 10.0.100.10) pada BM-PUSAT-CORE1/2. Setiap Kantor Cabang menggunakan IOS DHCP Server lokal pada 5 Router Cabang (BM-{SLM,BTL,GK,KP,YK}-R1, masing-masing 9 pool) dengan DHCP Relay (ip helper-address 10.<ID>.250.1) pada 10 Distribution Switch cabang (DIST1/2).",
        "Cuplikan aktual dari configs/BM-SLM-R1.txt (baris 49–90) & configs/BM-PUSAT-CORE1.txt (baris 172)",
        """! --- Relay Agent pada SVI (BM-PUSAT-CORE1) ---
interface Vlan10
 ip helper-address 10.0.100.10
! --- IOS DHCP Server Lokal Cabang (BM-SLM-R1) ---
ip dhcp excluded-address 10.1.10.1 10.1.10.49
ip dhcp excluded-address 10.1.60.1 10.1.60.49
!
ip dhcp pool SLM-VLAN10-TELLER
 network 10.1.10.0 255.255.255.0
 default-router 10.1.10.1
 dns-server 10.0.100.10
!
ip dhcp pool SLM-VLAN60-VOIP
 network 10.1.60.0 255.255.255.0
 default-router 10.1.60.1
 dns-server 10.0.100.10
 option 150 ip 10.0.60.10""",
        [
            ("ip helper-address <SERVER_IP>", "Mengubah broadcast DHCP Discover dari klien menjadi paket unicast menuju server DHCP di subnet lain."),
            ("ip dhcp excluded-address .1 .49", "Mencadangkan 49 alamat pertama pada setiap VLAN agar tidak bentrok dengan HSRP VIP, SVI, server statis, dan NVR."),
            ("ip dhcp pool / network / default-router / dns-server", "Mendefinisikan rentang IP, gateway virtual HSRP, dan DNS Pusat (10.0.100.10)."),
            ("option 150 ip 10.0.60.10", "Memberi tahu IP Phone Cisco 7960 alamat server CallManager Express (BM-PUSAT-CME1) untuk registrasi ekstensi otomatis."),
        ],
        [
            ("show ip dhcp binding", "Memeriksa daftar klien yang berhasil memperoleh sewa IP pada router cabang."),
            ("ipconfig (pada PC klien)", "Memastikan IP address berada pada rentang .50+ dengan gateway dan DNS yang benar."),
        ],
    )

    # 3.9 SSH
    add_config_section(
        doc,
        "3.9 Akses Manajemen SSH v2 dan Pembatasan VTY (ACL 99)",
        "Mengamankan akses administrasi jarak jauh menggunakan protokol terenkripsi SSH versi 2, menonaktifkan Telnet yang tidak aman, serta membatasi sumber login hanya dari subnet IT/NOC Pusat (10.0.120.0/24) dan VLAN 90 Management.",
        "SSH v2 diterapkan pada seluruh 38 perangkat Cisco IOS (plus konfigurasi SSH khusus ASA pada BM-PUSAT-ASA1). Pembatasan VTY access-class 99 diterapkan pada seluruh 36 perangkat Cisco IOS internal (kecuali 2 router eksternal BM-EXT-ISP-RTR dan BM-EXT-INTERBANK).",
        "Cuplikan aktual dari configs/BM-PUSAT-CORE1.txt (baris 12–15, 348–370)",
        """ip domain-name bankmandoro.co.id
username admin privilege 15 secret MandoroSSH!2026
crypto key generate rsa general-keys modulus 1024
ip ssh version 2
!
access-list 99 permit 10.0.120.0 0.0.0.255
access-list 99 permit 10.0.90.0 0.0.0.255
access-list 99 permit 10.1.90.0 0.0.0.255
access-list 99 permit 10.2.90.0 0.0.0.255
access-list 99 permit 10.3.90.0 0.0.0.255
access-list 99 permit 10.4.90.0 0.0.0.255
access-list 99 permit 10.5.90.0 0.0.0.255
access-list 99 deny any
!
line vty 0 4
 access-class 99 in
 login local
 transport input ssh""",
        [
            ("crypto key generate rsa ... modulus 1024 & ip ssh version 2", "Membangkitkan pasangan kunci kriptografi RSA 1024-bit yang menjadi syarat wajib SSH v2."),
            ("username admin privilege 15 secret ...", "Membuat akun lokal terenkripsi untuk otentikasi sesi SSH."),
            ("access-list 99 & access-class 99 in", "Menyaring koneksi VTY masuk sehingga host selain subnet IT/NOC dan Management langsung ditolak."),
            ("transport input ssh", "Menonaktifkan sepenuhnya protokol Telnet plaintext pada jalur VTY."),
        ],
        [
            ("show ip ssh", "Memastikan SSH Enabled - version 2.0 aktif pada perangkat."),
            ("ssh -l admin <IP_TARGET>", "Menguji keberhasilan login dari PC IT/NOC (harus berhasil) dan penolakan dari PC Teller (harus Connection refused)."),
        ],
    )

    # 3.10 Port Security
    add_config_section(
        doc,
        "3.10 Port Security pada Access Switch",
        "Membatasi jumlah perangkat fisik (alamat MAC) yang boleh terhubung pada setiap port akses pengguna guna mencegah serangan MAC flooding maupun pemasangan perangkat asing tanpa izin di meja teller, CS, atau ruang operasional.",
        "Diterapkan pada 15 Access Switch: 5 Access Switch Pusat (BM-PUSAT-SW-OPS, SW-CORP, SW-ITSEC, SW-SRV, SW-DMZ) serta seluruh 10 Access Switch Cabang (BM-{SLM,BTL,GK,KP,YK}-SW-FO dan SW-BO). Tidak diterapkan pada SW-EDGE karena merupakan switch transit router/firewall.",
        "Cuplikan aktual dari configs/BM-SLM-SW-FO.txt (baris 68–78)",
        """interface FastEthernet0/1
 description PC-TELLER-1
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 no shutdown""",
        [
            ("switchport port-security", "Mengaktifkan proteksi keamanan MAC pada port mode access."),
            ("switchport port-security maximum 2", "Mengizinkan maksimal 2 alamat MAC per port (mengakomodasi kombinasi 1 PC + 1 IP Phone atau 1 perangkat + transisi)."),
            ("switchport port-security mac-address sticky", "Mempelajari alamat MAC host sah secara dinamis dan menyimpannya ke dalam running-config."),
            ("switchport port-security violation restrict", "Menjatuhkan (drop) frame dari MAC tidak sah dan menambah counter pelanggaran tanpa mematikan port secara permanen agar layanan perbankan tidak terhenti total oleh kesalahan teknis ringan."),
        ],
        [
            ("show port-security", "Menampilkan ringkasan seluruh port ber-Port Security beserta batas MaxSecureAddr, CurrentAddr, dan SecurityViolation."),
            ("show port-security interface Fa0/1", "Memastikan Port Status: Secure-up dan Violation Mode: Restrict."),
        ],
    )

    # 3.11 DHCP Snooping
    add_config_section(
        doc,
        "3.11 DHCP Snooping",
        "Mencegah serangan Rogue DHCP Server dan DHCP Starvation dengan cara memblokir pesan DHCP Offer/Ack dari seluruh port pengguna (untrusted) dan hanya mengizinkannya melalui port uplink menuju switch Core/Distribution (trusted).",
        "Diterapkan pada 14 Access Switch internal: 4 Access Switch Pusat (BM-PUSAT-SW-OPS, SW-CORP, SW-ITSEC, SW-SRV) serta seluruh 10 Access Switch Cabang (SW-FO dan SW-BO pada 5 cabang). Tidak diterapkan pada SW-DMZ (server DMZ ber-IP statis) dan SW-EDGE.",
        "Cuplikan aktual dari configs/BM-SLM-SW-FO.txt (baris 19–21, 51–65)",
        """ip dhcp snooping
no ip dhcp snooping information option
ip dhcp snooping vlan 10,20,60,70,80,85
!
interface GigabitEthernet0/1
 description TRUNK-KE-SLM-DIST1-Gi0/2
 switchport mode trunk
 switchport trunk native vlan 99
 ip dhcp snooping trust
!
interface GigabitEthernet0/2
 description TRUNK-KE-SLM-DIST2-Gi0/2
 switchport mode trunk
 switchport trunk native vlan 99
 ip dhcp snooping trust""",
        [
            ("ip dhcp snooping", "Mengaktifkan fitur DHCP Snooping secara global pada switch."),
            ("no ip dhcp snooping information option", "Menonaktifkan penyisipan Option 82 agar paket DHCP tidak ditolak oleh DHCP Relay/Server pada lingkungan Packet Tracer."),
            ("ip dhcp snooping vlan ...", "Menentukan daftar VLAN klien yang diawasi dan dicatat ke dalam DHCP Snooping Binding Database."),
            ("ip dhcp snooping trust", "Menandai port uplink Gi0/1 dan Gi0/2 sebagai jalur tepercaya untuk pesan respons dari server DHCP sah."),
        ],
        [
            ("show ip dhcp snooping", "Memastikan DHCP Snooping aktif pada VLAN target dan hanya port Gi0/1–Gi0/2 yang berstatus Trusted."),
            ("show ip dhcp snooping binding", "Melihat tabel pemetaan dinamis MAC-to-IP-to-Port yang digunakan pula oleh fitur DAI."),
        ],
    )

    # 3.12 Fitur Keamanan & Enterprise Tambahan
    add_config_section(
        doc,
        "3.12 Fitur Keamanan dan Enterprise Tambahan (DAI, Extended ACL, ASA 5506-X, OSPF Dual-WAN, VoIP CME, Syslog)",
        "Melengkapi pertahanan jaringan perbankan secara menyeluruh: mencegah ARP spoofing (DAI), mengisolasi lalu lintas sensitif antar-VLAN (Extended ACL), melindungi perimeter DMZ/Internet (ASA 5506-X), menyediakan routing dinamis failover Dual-WAN (OSPF Area 0), komunikasi suara terpusat (VoIP CME), serta pencatatan log terpusat (Syslog).",
        "DAI diterapkan pada 13 Access Switch klien (SW-OPS/CORP/ITSEC + 10 branch SW-FO/BO); Extended ACL pada 12 L3 Switch (CORE1/2 + 10 branch DIST1/2); Firewall ASA pada BM-PUSAT-ASA1; OSPF Area 0 pada 19 perangkat (CORE1/2, PUSAT-R1/R2, 5 branch R1, 10 branch DIST1/2); VoIP CME pada BM-PUSAT-CME1; Syslog (logging host 10.0.100.33) pada 20 perangkat L3/router.",
        "Cuplikan aktual dari configs/BM-SLM-SW-FO.txt, configs/BM-PUSAT-CORE1.txt, configs/BM-PUSAT-ASA1.txt, configs/BM-SLM-R1.txt, dan configs/BM-PUSAT-CME1.txt",
        """! --- 1. Dynamic ARP Inspection (BM-SLM-SW-FO) ---
ip arp inspection vlan 10,20,60,70,80,85
interface GigabitEthernet0/1
 ip arp inspection trust
! --- 2. Extended ACL Isolasi ATM (BM-PUSAT-CORE1) ---
ip access-list extended ACL-VLAN85-ATM
 permit udp any host 224.0.0.102 eq 1985
 permit udp any any eq bootps
 permit ip 10.0.85.0 0.0.0.255 host 10.0.100.30
 permit icmp 10.0.85.0 0.0.0.255 host 10.0.85.1
 deny ip any any
! --- 3. Firewall Perimeter 3-Zona & NAT (BM-PUSAT-ASA1) ---
object network WEB-DMZ
 host 10.0.150.10
 nat (dmz,outside) static 10.0.252.10
object network INSIDE-NET
 subnet 10.0.0.0 255.0.0.0
 nat (inside,outside) dynamic interface
access-list OUTSIDE-IN extended permit tcp any host 10.0.150.10 eq www
access-list OUTSIDE-IN extended deny ip any any
access-group OUTSIDE-IN in interface outside
! --- 4. OSPF Dual-WAN Failover (BM-SLM-R1) ---
interface Serial0/0/0
 ip ospf cost 10
interface Serial0/0/1
 ip ospf cost 100
router ospf 1
 router-id 10.1.254.1
 network 10.255.1.0 0.0.0.3 area 0
 network 10.255.1.4 0.0.0.3 area 0
! --- 5. VoIP CME & Syslog (BM-PUSAT-CME1) ---
telephony-service
 max-ephones 24
 max-dn 24
 ip source-address 10.0.60.10 port 2000
 auto assign 1 to 24
logging host 10.0.100.33""",
        [
            ("ip arp inspection vlan ... & trust", "Memvalidasi setiap paket ARP terhadap tabel DHCP Snooping Binding untuk memblokir serangan Man-in-the-Middle (ARP spoofing)."),
            ("ip access-list extended ACL-VLAN*", "Menegakkan prinsip least privilege antar-VLAN (misal: ATM hanya boleh ke Server ATM Switch 10.0.100.30; tetap mengizinkan HSRP 224.0.0.102:1985 & DHCP bootps)."),
            ("nat (dmz,outside) static & access-group OUTSIDE-IN", "Mempublikasikan Web Internet Banking secara aman tanpa mengekspos subnet internal Data Center."),
            ("ip ospf cost 10 vs 100", "Mengarahkan seluruh trafik cabang melalui WAN Utama (PUSAT-R1) saat normal dan otomatis berpindah ke WAN Backup (PUSAT-R2) saat jalur utama terputus."),
            ("telephony-service & logging host 10.0.100.33", "Meregistrasi 13 IP Phone lintas Pusat & 5 Cabang serta mengirim log sistem perangkat ke server Syslog pusat."),
        ],
        [
            ("show ip arp inspection / show access-lists", "Memeriksa status DAI aktif dan hit-count aturan permit/deny pada Extended ACL."),
            ("show xlate / show conn (pada ASA1)", "Memverifikasi translasi NAT aktif dan koneksi stateful melewati firewall."),
            ("show ip ospf neighbor & show ip route ospf", "Memastikan seluruh adjacency OSPF berstatus FULL dan rute memilih cost terkecil."),
            ("show ephone (pada BM-PUSAT-CME1)", "Memverifikasi seluruh 13 IP Phone berstatus REGISTERED."),
        ],
    )

    # =========================================================================
    # BAB IV: PENGUJIAN DAN HASIL (TABEL 7 KOLOM WAJIB)
    # =========================================================================
    add_bab_heading(doc, "BAB IV", "Pengujian dan Hasil")
    add_p(
        doc,
        "Bab ini menyajikan hasil pengujian jaringan BANK MANDORO secara objektif berdasarkan catatan verifikasi "
        "live yang terdokumentasi di CHECKLIST-UJI-PUSAT.md, CHECKLIST-UJI-SLEMAN.md, CHECKLIST-UJI-4-CABANG.md, "
        "CHECKLIST-UJI-LENGKAP.md, dan DIFF-CHECK-CABANG.md. Seluruh skenario yang belum diuji secara langsung "
        "atau belum memiliki tangkapan layar (screenshot) CLI ditandai secara tegas sebagai BELUM DIVERIFIKASI "
        "(Rencana Pengujian)."
    )

    add_callout(
        doc,
        "Catatan Audit Bukti Pengujian",
        "Seluruh item berstatus TERVERIFIKASI (LULUS) didasarkan pada hasil eksekusi CLI dan uji ping/HTTP live pada "
        "Cisco Packet Tracer yang dicatat dalam berkas CHECKLIST-UJI-*.md. Namun, berkas gambar screenshot terminal CLI "
        "tidak tersimpan terpisah di direktori proyek (yang tersedia di LUARAN-DOSEN/assets/ adalah 4 gambar diagram "
        "arsitektur/topologi/failover). Hal ini dicatat transparan pada kolom Bukti Pengujian dan Lampiran F.",
        bg=WARN_BG,
        border_col="D97706",
    )

    test_headers = [
        "No",
        "Skenario Pengujian",
        "Perintah / Metode",
        "Hasil yang Diharapkan",
        "Hasil Aktual",
        "Status",
        "Bukti Pengujian",
    ]
    test_rows = [
        [
            "1",
            "Konektivitas Antarperangkat & Data Center (Pusat, 5 Cabang, Lintas Cabang, Interbank)",
            "ping 10.0.100.20, nslookup core.bankmandoro.co.id, ping 172.16.100.10 (BI-FAST), ping BTL->YK (10.5.10.54)",
            "Seluruh ping reply sukses dan DNS me-resolve core.bankmandoro.co.id ke 10.0.100.20",
            "PC-TELLER1 Pusat & 5 Cabang ping 10.0.100.20 sukses; DNS OK; SRV-ATMSW->BI-FAST sukses; BTL->YK 4/4 reply (0% loss, avg 47ms)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.7, B.3, C.5, C.10); screenshot CLI: BELUM DIVERIFIKASI",
        ],
        [
            "2",
            "Komunikasi Antar-VLAN & Isolasi Kebijakan Extended ACL (CS, CCTV, ATM, WiFi Guest)",
            "ping antar-VLAN (Teller->Kacab, CS->Core/Printer, ATM->ATMSW, CAM->NVR) dan uji akses terlarang (CS->DB/Direksi, ATM->Core, Guest->Core)",
            "Trafik sah sukses; trafik terlarang ditolak (Destination host unreachable / timed out)",
            "Seluruh jalur sah sukses (4/4 reply); CS->DB/Direksi, ATM->Core, CAM->Core, dan Guest->Core berhasil ditolak di Pusat & 5 Cabang; Guest->HTTP DMZ 10.0.150.10 sukses",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.8, B.3–B.4, C.6–C.8)",
        ],
        [
            "3",
            "Layanan DHCP (Server Pusat + Relay & IOS DHCP 5 Cabang) + NVR Statis",
            "DHCP request pada PC/Laptop/IP Phone & verifikasi alamat IP (ipconfig)",
            "Seluruh klien memperoleh IP dinamis rentang .50+, gateway HSRP .1, dan DNS 10.0.100.10",
            "19 klien Pusat leased (termasuk WiFi LAP-RAPAT 10.0.80.54); 5 Cabang masing-masing 21/21 end-device leased + NVR statis .50.10",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.6, B.2, C.3)",
        ],
        [
            "4",
            "Akses Manajemen SSH v2 & Pembatasan ACL 99",
            "ssh -l admin <SVI_VLAN90> dari PC-IT1 (VLAN 90/120) vs PC-TELLER1 (VLAN 10)",
            "PC-IT1 berhasil masuk prompt switch (#); PC-TELLER1 ditolak oleh ACL 99",
            "PC-IT1 berhasil masuk BM-PUSAT-CORE1# dan BM-{SLM,BTL,GK,KP,YK}-DIST1#; PC-TELLER1 ditolak (% Connection refused by remote host)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.9, B.4, C.9)",
        ],
        [
            "5",
            "STP Rapid-PVST & Redundansi Layer 2",
            "show spanning-tree vlan 10 pada CORE1/2 dan DIST1/2 seluruh situs",
            "Mode rapid-pvst aktif; CORE1/DIST1 menjadi Root Bridge (Priority 4106); CORE2/DIST2 Secondary (8192)",
            "Root ID Priority 4106 (This bridge is the root) terkonfirmasi pada BM-PUSAT-CORE1 dan seluruh 5x DIST1 cabang",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.2, B.1, C.2)",
        ],
        [
            "6",
            "EtherChannel LACP (Port-Channel 1)",
            "show etherchannel summary pada CORE1/2 dan 10 DIST1/2",
            "Po1 berstatus (SU) dengan protokol LACP dan anggota Fa0/23(P) & Fa0/24(P)",
            "Po1(SU) LACP Fa0/23(P) Fa0/24(P) terverifikasi aktif di Pusat dan seluruh 5 Cabang",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.1, B.1, C.2)",
        ],
        [
            "7",
            "HSRP v2 & Redundansi Default Gateway",
            "show standby brief pada CORE1/2, PUSAT-R1/R2, dan 10 DIST1/2",
            "Semua SVI Active di Primary (CORE1/DIST1) & Standby di Secondary; Edge WAN Grp 251 Active di R1",
            "16 SVI Pusat, 10 SVI per Cabang (5 cabang), dan Edge WAN Grp 251 seluruhnya Active/Standby sesuai desain",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.3, B.1, C.2)",
        ],
        [
            "8",
            "Port Security (Verifikasi Status Aktif)",
            "show port-security pada SW-OPS, SW-CORP, SW-ITSEC, dan SW-FO/BO",
            "Port access aktif berstatus Secure-up (Max 2, Sticky, Restrict)",
            "Seluruh port access aktif terkonfirmasi Secure-up dengan batas Max 2, Sticky, dan mode Restrict",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.5, B.1) & configs/BM-*-SW-*.txt",
        ],
        [
            "9",
            "DHCP Snooping (Verifikasi Status Aktif & Trust Uplink)",
            "show ip dhcp snooping pada Access Switch Pusat & Cabang",
            "DHCP Snooping aktif pada VLAN klien; uplink Gi0/1–Gi0/2 berstatus Trusted",
            "Status aktif pada VLAN klien dan uplink Gi0/1–Gi0/2 Trusted terverifikasi di Pusat & Sleman; identik di 4 cabang (0 logic diff)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.5, B.1) & DIFF-CHECK-CABANG.md",
        ],
        [
            "10",
            "Simulasi Kegagalan Perangkat L3 Core/Distribusi (Power Off CORE1 & SLM-DIST1)",
            "Matikan daya BM-PUSAT-CORE1 dan BM-SLM-DIST1, lakukan ping kontinu ke 10.0.100.20, lalu nyalakan kembali",
            "CORE2/DIST2 mengambil alih Active HSRP, ping tetap tersambung; saat menyala kembali Primary melakukan preempt",
            "Failover Core Pusat & Distribusi Sleman sukses (SLM-DIST2 ambil alih 10 SVI, ping 3/4 avg 21ms; DIST1 on kembali -> preempt Active, Po1(SU), OSPF FULL, ping 4/4)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.11, B.6)",
        ],
        [
            "11",
            "Simulasi Kegagalan Link WAN Utama (Shutdown SLM-R1 Se0/0/0)",
            "shutdown pada BM-SLM-R1 Se0/0/0, cek show ip route & ping 10.0.100.20, lalu no shutdown",
            "Rute 10.0.100.0/24 pindah dari Se0/0/0 (cost 10) ke Se0/0/1 (cost 100); kembali ke utama saat dipulihkan",
            "Rute pindah ke 10.255.1.5 (Se0/0/1, metric 102), ping 4/4 (avg 39ms); no shutdown kembali ke 10.255.1.1 (Se0/0/0, metric 12)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (B.5)",
        ],
        [
            "12",
            "Firewall ASA 5506-X DMZ/NAT & Layanan VoIP CME",
            "HTTP dari EXT-NASABAH ke 203.0.113.10 (permit) vs ping 10.0.100.20 (deny); show ephone di BM-PUSAT-CME1",
            "Web DMZ dapat diakses dari luar, Data Center diblokir; seluruh 13 IP Phone REGISTERED",
            "NAT & ACL ASA DMZ berjalan sesuai kebijakan; 13/13 IP Phone Pusat & 5 Cabang (1001–1501) berstatus REGISTERED (IDLE)",
            "TERVERIFIKASI (LULUS)",
            "Log live CHECKLIST-UJI-LENGKAP.md (A.8, A.10, B.3, C.4)",
        ],
        [
            "13",
            "Simulasi Pelanggaran Aktif Port Security (>2 MAC) & Serangan ARP Spoofing (DAI)",
            "Menghubungkan perangkat ke-3 pada port akses untuk memicu SecurityViolation > 0; mengirim ARP palsu untuk memicu drop DAI",
            "Counter SecurityViolation bertambah & frame diblokir; paket ARP tidak valid di-drop oleh DAI",
            "Konfigurasi aktif terverifikasi, tetapi simulasi injeksi serangan aktif belum dijalankan",
            "BELUM DIVERIFIKASI",
            "Rencana Pengujian (konfigurasi terverifikasi di 15 switch Port-Sec & 13 switch DAI)",
        ],
        [
            "14",
            "Uji Opsional Pusat (PC-DIREKSI, Deny PRT-TELLER1, Failover Link Interbank R1 Se0/2/1)",
            "ping PC-DIREKSI->CORE/MAIL, PRT-TELLER1->10.0.100.20, dan shutdown BM-PUSAT-R1 Se0/2/1",
            "Direksi sukses, Printer ditolak ACL-VLAN70-PRINTER, jalur Interbank pindah ke PUSAT-R2 Se0/2/1",
            "Belum dijalankan pada sesi uji live (tercatat sebagai item opsional di CHECKLIST-UJI-LENGKAP.md A.12)",
            "BELUM DIVERIFIKASI",
            "Rencana Pengujian (CHECKLIST-UJI-LENGKAP.md baris 24)",
        ],
        [
            "15",
            "Uji End-to-End Layanan GUI Server Tambahan (Mail, FTP, Syslog, WLC 2504)",
            "Kirim email antar-klien, unggah/unduh berkas FTP, cek log masuk di 10.0.100.33, dan inspeksi GUI WLC",
            "Email terkirim, FTP berhasil, pesan Syslog tercatat, dan AP terasosiasi di WLC",
            "Parameter layanan terdokumentasi di BM-PUSAT-SERVERS-AND-WLC.md, namun belum ada log pengujian transaksi end-to-end",
            "BELUM DIVERIFIKASI",
            "Rencana Pengujian (BM-PUSAT-SERVERS-AND-WLC.md)",
        ],
    ]
    add_table(doc, test_headers, test_rows, col_widths=[0.7, 2.7, 2.6, 2.6, 3.0, 2.2, 2.8], font_size=7.6)

    # =========================================================================
    # BAB V: PENUTUP
    # =========================================================================
    add_bab_heading(doc, "BAB V", "Penutup")

    add_h2(doc, "5.1 Kesimpulan")
    add_bullet(doc, "Arsitektur jaringan enterprise multi-cabang BANK MANDORO berhasil dirancang dan diimplementasikan pada Cisco Packet Tracer mencakup 1 Kantor Pusat, 5 Kantor Cabang DIY, dan 1 Zona Eksternal dengan total 189 perangkat BM-*, 216 koneksi kabel, 12 koneksi WiFi, serta 39 berkas konfigurasi CLI aktif.")
    add_bullet(doc, "Skema pengalamatan deterministik 10.<SITE_ID>.<VLAN_ID>.0/24 dan generator template Python terbukti mampu mereplikasi 4 cabang baru (Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta) dari template Sleman secara konsisten dengan hasil audit 0 logic diff pada 20/20 berkas konfigurasi.")
    add_bullet(doc, "Mekanisme redundansi berlapis (Rapid-PVST, LACP Po1, HSRP v2, dan OSPF Dual-WAN) serta pertahanan keamanan (Port Security, DHCP Snooping, DAI, Extended ACL, SSH v2 + ACL 99, dan ASA 5506-X 3-zona) telah terverifikasi berjalan sesuai rancangan pada 12 kategori pengujian utama.")

    add_h2(doc, "5.2 Evaluasi Implementasi")
    add_bullet(doc, "Aspek yang berhasil optimal: konsistensi penamaan perangkat, pemisahan VLAN yang rapi, failover L3 Core/Distribusi dan Dual-WAN yang mulus, serta keterbacaan visual kanvas 7 kotak warna pada berkas BANK-MANDORO-FINAL-RAPI.pkt.pka.")
    add_bullet(doc, "Temuan operasional yang perlu dicermati: saat berkas .pka dibuka ulang pasca-perapian kanvas, antarmuka Serial0/0/0 pada BM-PUSAT-R1 sempat teramati berstatus up/down sehingga trafik Sleman otomatis dialihkan melalui WAN backup BM-PUSAT-R2 (TTL=123, 58ms). Kejadian ini sekaligus membuktikan mekanisme failover WAN bekerja, namun kestabilan status clock rate / fisik link Serial0/0/0 tersebut perlu diperiksa kembali sebelum demonstrasi langsung.")

    add_h2(doc, "5.3 Keterbatasan Proyek")
    add_bullet(doc, "Format berkas Packet Tracer yang tersimpan saat ini masih berupa .pkt.pka (Activity Wizard) dan belum diekspor menjadi .pkt murni di disk (langkah ekspor manual telah didokumentasikan pada LUARAN-DOSEN/CARA-EXPORT-PKT.txt).")
    add_bullet(doc, "Belum tersedia kumpulan gambar tangkapan layar (screenshot) terminal CLI/ping secara terpisah untuk masing-masing skenario pengujian; bukti pengujian saat ini bersumber dari catatan verifikasi live (CHECKLIST-UJI-*.md).")
    add_bullet(doc, "Beberapa pengujian lanjutan (simulasi serangan aktif Port Security >2 MAC & ARP spoofing DAI, failover link Interbank R1 Se0/2/1, serta uji kirim Mail/FTP/Syslog) masih berstatus BELUM DIVERIFIKASI.")
    add_bullet(doc, "Keterbatasan simulator Cisco Packet Tracer tidak mendukung fitur enterprise lanjutan tertentu seperti BGP penuh antar-ISP, IPsec VTI/DMVPN lengkap, atau RADIUS/TACACS+ AAA eksternal dengan kebijakan per-perintah.")

    add_h2(doc, "5.4 Saran Pengembangan")
    add_bullet(doc, "Menambahkan enkripsi IPsec Site-to-Site VPN atau DMVPN di atas link WAN cabang menuju Kantor Pusat untuk melindungi kerahasiaan data transaksi nasabah saat melintasi jaringan operator.")
    add_bullet(doc, "Mengimplementasikan otentikasi terpusat berbasis TACACS+ / RADIUS (AAA) agar pengelolaan akun admin dan pencatatan jejak audit perintah (command accounting) tidak lagi bergantung pada database lokal perangkat.")
    add_bullet(doc, "Melakukan ekspor berkas .pkt murni serta melengkapi dokumentasi dengan screenshot terminal CLI untuk seluruh skenario uji (termasuk 3 skenario BELUM DIVERIFIKASI pada Tabel BAB IV) menjelang sidang/presentasi akhir.")

    # =========================================================================
    # LAMPIRAN
    # =========================================================================
    add_bab_heading(doc, "LAMPIRAN", "Dokumentasi Teknis Pendukung")

    # Lampiran A
    add_h2(doc, "Lampiran A: Ringkasan Topologi 7 Kotak Visual Packet Tracer")
    add_table(
        doc,
        ["Kotak", "Zona / Lokasi", "Kode", "Jumlah Perangkat BM-*", "Keterangan Utama"],
        [
            ["1", "Zona Eksternal (ISP & Interbank)", "EXT", "8 perangkat", "BM-EXT-ISP-RTR, BM-EXT-INTERBANK, BM-EXT-SW-IB, Server BI-FAST, Server ISP Web, PC Nasabah, Cloud-PT"],
            ["2", "Kantor Pusat & Data Center", "PUSAT", "46 perangkat", "R1/R2, ASA1, CORE1/2, CME1, 6 Access Switch, WLC 2504, 9 Server DC/DMZ, 1 AP, dan End-Device operasional"],
            ["3", "Cabang Sleman (Template)", "SLM", "27 perangkat", "R1, DIST1/2, SW-FO/BO, 1 AP, 1 NVR, dan 20 End-Device (Teller, CS, Kredit, Kacab, IT, ATM, CCTV, VoIP, Printer, Guest)"],
            ["4", "Cabang Bantul", "BTL", "27 perangkat", "Replika identik template Sleman (Site ID 2, 10.2.0.0/16)"],
            ["5", "Cabang Gunungkidul", "GK", "27 perangkat", "Replika identik template Sleman (Site ID 3, 10.3.0.0/16)"],
            ["6", "Cabang Kulon Progo", "KP", "27 perangkat", "Replika identik template Sleman (Site ID 4, 10.4.0.0/16)"],
            ["7", "Cabang Kota Yogyakarta", "YK", "27 perangkat", "Replika identik template Sleman (Site ID 5, 10.5.0.0/16)"],
        ],
        col_widths=[1.2, 4.2, 1.5, 3.0, 6.7],
        font_size=8.3,
    )

    # Lampiran B
    add_h2(doc, "Lampiran B: Tabel IP Address Server Statis & Perangkat Kritis")
    add_table(
        doc,
        ["Perangkat", "Lokasi", "VLAN / Interface", "IP Address", "Gateway / Peran"],
        [
            ["BM-PUSAT-SRV-DHCPDNS", "Pusat (DC)", "VLAN 100", "10.0.100.10/24", "10.0.100.1 — DHCP & DNS Utama"],
            ["BM-PUSAT-SRV-CORE", "Pusat (DC)", "VLAN 100", "10.0.100.20/24", "10.0.100.1 — Core Banking (core.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-DB", "Pusat (DC)", "VLAN 100", "10.0.100.21/24", "10.0.100.1 — Database Nasabah"],
            ["BM-PUSAT-SRV-ATMSW", "Pusat (DC)", "VLAN 100", "10.0.100.30/24", "10.0.100.1 — ATM Switching (ke BI-FAST)"],
            ["BM-PUSAT-SRV-MAIL", "Pusat (DC)", "VLAN 100", "10.0.100.31/24", "10.0.100.1 — Mail Server Internal"],
            ["BM-PUSAT-SRV-FTP", "Pusat (DC)", "VLAN 100", "10.0.100.32/24", "10.0.100.1 — FTP & Backup Config"],
            ["BM-PUSAT-SRV-SYSLOG", "Pusat (DC)", "VLAN 100", "10.0.100.33/24", "10.0.100.1 — Syslog Server Terpusat"],
            ["BM-PUSAT-CME1", "Pusat", "VLAN 60 (Fa0/0)", "10.0.60.10/24", "10.0.60.1 — CallManager Express VoIP"],
            ["BM-PUSAT-SRV-WEBDMZ", "Pusat (DMZ)", "VLAN 150 (DMZ)", "10.0.150.10/24", "10.0.150.1 (ASA1) — NAT Publik 203.0.113.10"],
            ["BM-PUSAT-ASA1", "Pusat", "In / DMZ / Out", "10.0.250.4 / 10.0.150.1 / 10.0.251.4", "Firewall Perimeter 3-Zona"],
            ["BM-EXT-SRV-BIFAST", "Eksternal", "Interbank LAN", "172.16.100.10/24", "172.16.100.1 — Gateway BI-FAST / ATM Bersama"],
            ["BM-EXT-SRV-ISPWEB", "Eksternal", "ISP Public LAN", "203.0.113.20/24", "203.0.113.1 — Simulasi Web Internet"],
            ["BM-{SLM..YK}-NVR1", "5 Cabang", "VLAN 50", "10.<1..5>.50.10/24", "10.<1..5>.50.1 — Perekam CCTV Lokal Cabang"],
        ],
        col_widths=[3.6, 2.0, 2.5, 3.5, 5.0],
        font_size=8.0,
    )

    # Lampiran C
    add_h2(doc, "Lampiran C: Referensi Tabel VLAN Lengkap")
    add_p(
        doc,
        "Daftar lengkap 19 ID VLAN (VLAN 10, 20, 30, 40, 50, 60, 70, 80, 85, 90, 99, 100, 110, 120, 130, 140, 150, 160, "
        "dan 250) beserta departemen dan kebijakan aksesnya telah disajikan secara lengkap pada Tabel di Sub-bab 2.5 "
        "dan tervalidasi pada seluruh 28 berkas konfigurasi switch di direktori configs/."
    )

    # Lampiran D
    add_h2(doc, "Lampiran D: Ringkasan Daftar 189 Perangkat (Audit data/topology_snapshot.json)")
    snap_path = os.path.join(BASE, "data", "topology_snapshot.json")
    if os.path.exists(snap_path):
        snap = json.load(open(snap_path, encoding="utf-8"))
        type_counts = {}
        for d in snap.get("devices", []):
            m = d.get("model") or d.get("type") or "Unknown"
            type_counts[m] = type_counts.get(m, 0) + 1
        dev_rows = [[k, str(v)] for k, v in sorted(type_counts.items(), key=lambda x: (-x[1], x[0]))]
        dev_rows.append(["TOTAL PERANGKAT BM-*", str(len(snap.get("devices", [])))])
        add_table(doc, ["Model / Tipe Perangkat di Packet Tracer", "Jumlah Unit"], dev_rows, col_widths=[12.0, 4.6], font_size=8.4)
    add_p(
        doc,
        "Daftar lengkap seluruh 189 perangkat beserta 216 baris pemetaan port-ke-port kabel tersedia secara rinci "
        "pada berkas TABEL-TOPOLOGI-DAN-KONEKSI.md di direktori proyek."
    )

    # Lampiran E
    add_h2(doc, "Lampiran E: Indeks 39 Berkas Konfigurasi Perangkat (configs/)")
    cfg_files = sorted(glob.glob(os.path.join(BASE, "configs", "BM-*.txt")))
    cfg_rows = []
    for idx, fpath in enumerate(cfg_files, 1):
        fname = os.path.basename(fpath)
        dev = fname.replace(".txt", "")
        lines = sum(1 for _ in open(fpath, encoding="utf-8", errors="ignore"))
        zona = "Eksternal" if dev.startswith("BM-EXT-") else ("Kantor Pusat" if dev.startswith("BM-PUSAT-") else f"Cabang {dev.split('-')[1]}")
        cfg_rows.append([str(idx), dev, zona, f"configs/{fname}", f"{lines} baris"])
    add_table(doc, ["No", "Nama Perangkat", "Zona", "Lokasi Berkas", "Ukuran"], cfg_rows, col_widths=[1.0, 3.8, 2.8, 6.2, 2.8], font_size=7.8)

    # Lampiran F
    add_h2(doc, "Lampiran F: Status Screenshot Hasil Pengujian")
    add_callout(
        doc,
        "STATUS: BELUM DIVERIFIKASI (Belum Tersedia Screenshot Terminal CLI / Ping)",
        "Berdasarkan audit menyeluruh terhadap direktori proyek bank-mandoro, terdapat 4 berkas gambar PNG di "
        "LUARAN-DOSEN/assets/ (diagram_topologi_arsitektur.png, diagram_topologi_live_pt.png, diagram_fhrp_failover.png, "
        "dan bg-kotak-bank-mandoro.png). Belum terdapat tangkapan layar (screenshot) jendela CLI maupun hasil ping/HTTP "
        "dari Cisco Packet Tracer yang disimpan sebagai berkas gambar terpisah. Untuk melengkapi lampiran ini sebelum "
        "pengumpulan akhir, mahasiswa disarankan mengambil screenshot langsung pada Packet Tracer untuk: "
        "(1) show etherchannel summary, (2) show spanning-tree vlan 10, (3) show standby brief, (4) show ip ospf neighbor, "
        "(5) show port-security & show ip dhcp snooping, (6) ping lintas cabang & akses HTTP DMZ, serta (7) pengujian failover.",
        bg=WARN_BG,
        border_col="D97706",
    )

    # Lampiran G
    add_h2(doc, "Lampiran G: Dokumentasi Tambahan dan Skrip Otomasi Proyek")
    add_table(
        doc,
        ["Berkas Dokumentasi / Skrip", "Fungsi Utama"],
        [
            ["README.md & RENCANA-DESAIN-BANK-MANDORO.md", "Ringkasan proyek, panduan operasional, dan spesifikasi desain awal"],
            ["TABEL-TOPOLOGI-DAN-KONEKSI.md", "Inventaris penuh 189 perangkat dan 216 tautan port-ke-port"],
            ["BM-PUSAT-SERVERS-AND-WLC.md", "Dokumentasi konfigurasi GUI Server-PT (DHCP/DNS/HTTP/Mail/FTP/Syslog) dan WLC 2504"],
            ["CHECKLIST-UJI-LENGKAP.md (serta PUSAT, SLEMAN, 4-CABANG)", "Rekaman hasil verifikasi live seluruh tahap pembangunan"],
            ["DIFF-CHECK-CABANG.md", "Bukti audit konsistensi template 20/20 berkas cabang (0 logic diff)"],
            ["scripts/generate_branches.py", "Skrip Python generator otomatis konfigurasi 4 cabang baru dari template Sleman"],
            ["LUARAN-DOSEN/Presentasi-BANK-MANDORO.pptx & NASKAH-PRESENTASI-BANK-MANDORO.md", "Materi salindia presentasi (16 slide) beserta naskah panduan pemaparan"],
            ["LUARAN-DOSEN/CARA-EXPORT-PKT.txt", "Panduan ekspor berkas .pkt murni dari mode Activity Wizard (.pkt.pka)"],
        ],
        col_widths=[6.6, 10.0],
        font_size=8.3,
    )

    os.makedirs(os.path.dirname(OUT_DOCX), exist_ok=True)
    doc.save(OUT_DOCX)
    print(f"SAVED_DOCX: {OUT_DOCX} ({os.path.getsize(OUT_DOCX)} bytes)")


if __name__ == "__main__":
    build_report()
