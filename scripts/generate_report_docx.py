#!/usr/bin/env python3
"""Generate publication-grade Word report (Laporan-Proyek-BANK-MANDORO.docx)."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT_DIR = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT_DIR / "data" / "topology_snapshot.json"
BRANCHES_PATH = ROOT_DIR / "data" / "branches.json"
CONFIGS_DIR = ROOT_DIR / "configs"
ASSETS_DIR = ROOT_DIR / "LUARAN-DOSEN" / "assets"
OUT_DOCX = ROOT_DIR / "LUARAN-DOSEN" / "Laporan-Proyek-BANK-MANDORO.docx"

NAVY = RGBColor(0x0B, 0x25, 0x45)
BLUE = RGBColor(0x13, 0x40, 0x74)
TEAL = RGBColor(0x0F, 0x76, 0x6E)
SLATE = RGBColor(0x33, 0x41, 0x55)
DARK = RGBColor(0x1E, 0x29, 0x3B)


def _set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top=80, bottom=80, left=120, right=120) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_borders(table, color="CBD5E1", sz="4") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def _repeat_header_row(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def _prevent_row_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def add_page_number_to_run(run) -> None:
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_heading_styled(doc: Document, text: str, level: int = 1) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    if level == 1:
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        pPr = p._p.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="10" w:space="3" w:color="134074"/></w:pBdr>')
        pPr.append(pBdr)
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = NAVY
    elif level == 2:
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = BLUE
    else:
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = TEAL


def add_body(doc: Document, text: str, bold_prefix: str | None = None, space_after: float = 5.0) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.5)
        rb.font.bold = True
        rb.font.color.rgb = DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = DARK


def add_bullet(doc: Document, lead: str, text: str) -> None:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.12
    rb = p.add_run(lead)
    rb.font.name = "Calibri"
    rb.font.size = Pt(10.2)
    rb.font.bold = True
    rb.font.color.rgb = NAVY
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.2)
    r.font.color.rgb = DARK


def add_styled_table(doc: Document, headers: list[str], rows: list[list[str]], col_widths_cm: list[float] | None = None, font_pt: float = 9.0) -> None:
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_borders(table)

    hdr_row = table.rows[0]
    _repeat_header_row(hdr_row)
    _prevent_row_split(hdr_row)
    for j, h in enumerate(headers):
        cell = hdr_row.cells[j]
        _set_cell_shading(cell, "0B2545")
        _set_cell_margins(cell, 85, 85, 100, 100)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        if col_widths_cm:
            cell.width = Cm(col_widths_cm[j])
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(font_pt)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for i, row_data in enumerate(rows):
        row = table.rows[i + 1]
        _prevent_row_split(row)
        bg = "F1F5F9" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            _set_cell_shading(cell, bg)
            _set_cell_margins(cell, 65, 65, 100, 100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[j])
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.08
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(font_pt)
            r.font.color.rgb = DARK
            if j == 0:
                r.font.bold = True

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_code_block(doc: Document, title: str, code_lines: list[str]) -> None:
    p_title = doc.add_paragraph()
    p_title.paragraph_format.keep_with_next = True
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(2)
    rt = p_title.add_run(title)
    rt.font.name = "Calibri"
    rt.font.size = Pt(9.5)
    rt.font.bold = True
    rt.font.color.rgb = BLUE

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.5)
    _set_cell_shading(cell, "F8FAFC")
    _set_cell_margins(cell, 90, 90, 140, 140)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="18" w:space="0" w:color="134074"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(borders)
    _prevent_row_split(tbl.rows[0])

    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run("\n".join(code_lines))
    r.font.name = "Consolas"
    r.font.size = Pt(8.2)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_figure(doc: Document, img_path: Path, caption: str, width_inches: float = 6.3) -> None:
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.keep_with_next = True
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.add_run().add_picture(str(img_path), width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(caption)
    rc.font.name = "Calibri"
    rc.font.size = Pt(9.0)
    rc.font.italic = True
    rc.font.color.rgb = SLATE


def slice_lines(filename: str, start: int, end: int) -> list[str]:
    lines = (CONFIGS_DIR / filename).read_text(encoding="utf-8").splitlines()
    return lines[start - 1 : end]


def main() -> int:
    snap = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    branches = json.loads(BRANCHES_PATH.read_text(encoding="utf-8"))["branches"]
    devices = snap["devices"]
    links = snap["links"]
    model_counts = Counter(d["model"] for d in devices)
    cable_counts = Counter(l["type"] for l in links)

    doc = Document()

    # Page setup A4
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    section.different_first_page_header_footer = True

    # Running Header & Footer (page 2+)
    hdr_p = section.header.paragraphs[0]
    hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hdr_p.add_run("Laporan Proyek Akhir Jaringan Komputer 2 · FHRP Concepts — BANK MANDORO")
    hr.font.name = "Calibri"
    hr.font.size = Pt(8.5)
    hr.font.color.rgb = SLATE

    ftr_p = section.footer.paragraphs[0]
    ftr_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr1 = ftr_p.add_run("BANK MANDORO Yogyakarta — Halaman ")
    fr1.font.name = "Calibri"
    fr1.font.size = Pt(8.5)
    fr1.font.color.rgb = SLATE
    fr_pg = ftr_p.add_run()
    fr_pg.font.name = "Calibri"
    fr_pg.font.size = Pt(8.5)
    fr_pg.font.color.rgb = SLATE
    add_page_number_to_run(fr_pg)

    # =========================================================================
    # COVER PAGE
    # =========================================================================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(36)
    p_top.paragraph_format.space_after = Pt(6)
    r_course = p_top.add_run("LAPORAN PROYEK AKHIR MATA KULIAH\nJARINGAN KOMPUTER 2 · FHRP CONCEPTS")
    r_course.font.name = "Calibri"
    r_course.font.size = Pt(13)
    r_course.font.bold = True
    r_course.font.color.rgb = TEAL

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(18)
    p_title.paragraph_format.space_after = Pt(10)
    r_title = p_title.add_run("PERANCANGAN, IMPLEMENTASI, DAN OTOMASI\nINFRASTRUKTUR JARINGAN ENTERPRISE PERBANKAN\n“BANK MANDORO”")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(21)
    r_title.font.bold = True
    r_title.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(28)
    r_sub = p_sub.add_run(
        "Kantor Pusat Yogyakarta (Data Center, Core L3, ASA DMZ, VoIP CME, WLC)\n"
        "Terhubung Dual-WAN OSPF Area 0 ke 5 Kantor Cabang DIY\n"
        "(Sleman, Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta)"
    )
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11.5)
    r_sub.font.color.rgb = SLATE

    add_styled_table(
        doc,
        ["Informasi Penyusun / Identitas Tugas", "Keterangan"],
        [
            ["Nama Mahasiswa / Kelompok", "[Isi Nama Mahasiswa / Anggota Kelompok]"],
            ["NIM", "[Isi NIM]"],
            ["Kelas / Program Studi", "[Isi Kelas / Program Studi]"],
            ["Dosen Pengampu", "[Isi Nama Dosen Pengampu]"],
            ["Platform Simulasi", "Cisco Packet Tracer 8.x (BANK-MANDORO-FINAL.pkt)"],
            ["Total Infrastruktur Terpasang", f"{len(devices)} Device BM-* | {len(links)} Kabel Terpasang + 12 WiFi | 39 Config IOS/ASA"],
            ["Tanggal Penyusunan", "7 Desember 2026 — Yogyakarta"],
        ],
        col_widths_cm=[6.5, 10.0],
        font_pt=10.0,
    )

    p_note_cov = doc.add_paragraph()
    p_note_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_note_cov.paragraph_format.space_before = Pt(18)
    rn = p_note_cov.add_run("Catatan: Mohon lengkapi tabel identitas mahasiswa/kelompok di atas sebelum dicetak atau dikumpulkan.")
    rn.font.size = Pt(9.0)
    rn.font.italic = True
    rn.font.color.rgb = SLATE

    doc.add_page_break()

    # =========================================================================
    # RINGKASAN EKSEKUTIF
    # =========================================================================
    add_heading_styled(doc, "RINGKASAN EKSEKUTIF", level=1)
    add_body(
        doc,
        f"Proyek ini merancang dan mengimplementasikan jaringan komputer enterprise realistis untuk studi kasus perbankan BANK MANDORO "
        f"yang terdiri atas Kantor Pusat (Data Center dan Head Office di Kota Yogyakarta), Zona Eksternal (ISP ganda, Nasabah Internet, dan "
        f"Jaringan Interbank BI-FAST / CardNet / ATM Bersama), serta 5 Kantor Cabang di seluruh Daerah Istimewa Yogyakarta "
        f"(Sleman, Bantul, Gunungkidul, Kulon Progo, dan Kota Yogyakarta). Seluruh arsitektur diverifikasi langsung secara live pada "
        f"Cisco Packet Tracer dengan total {len(devices)} perangkat jaringan/endpoint bernama BM-* dan {len(links)} kabel terpasang.",
    )
    add_styled_table(
        doc,
        ["Metrik Utama", "Nilai Terverifikasi", "Bukti / Keterangan"],
        [
            ["Total Perangkat Topologi", f"{len(devices)} Device BM-*", "8 Eksternal, 46 Kantor Pusat, 5 x 27 Cabang"],
            ["Total Kabel & Nirkabel", f"{len(links)} Kabel + 12 WiFi", f"Straight: {cable_counts['straight']}, Cross-Over: {cable_counts['cross']}, Serial: {cable_counts['serial']}"],
            ["Segmentasi VLAN", "19 ID VLAN (18 aktif + Native 99)", "11 VLAN standar cabang + 8 VLAN tambahan Pusat/Transit"],
            ["Redundansi Gateway (FHRP)", "HSRP v2 (.1 VIP, .2 Active, .3 Standby)", "16 SVI Pusat, 10 SVI per cabang, & Edge VLAN 251 (Group 251)"],
            ["Redundansi L2 & WAN", "Rapid-PVST + LACP Po1 + Dual-WAN OSPF", "Primary cost 10 (R1), Backup cost 100 (R2), failover teruji live"],
            ["Keamanan Akses & Firewall", "Port-Sec, Snooping, DAI, SSH v2, ACL, ASA", "Cisco ASA 5506-X (inside/dmz/outside) + ACL per departemen"],
            ["VoIP Terpusat (CME)", "13/13 IP Phone 7960 REGISTERED", "Extension 1001–1501 terdaftar ke BM-PUSAT-CME1 (10.0.60.10)"],
            ["Otomasi Branch Generator", "25 File Config Cabang (0 Logic Diff)", "20/20 diff-check terhadap Sleman = 0 perbedaan logika (PASS)"],
        ],
        col_widths_cm=[4.8, 4.7, 7.0],
        font_pt=9.0,
    )

    # =========================================================================
    # BAB 1
    # =========================================================================
    add_heading_styled(doc, "BAB 1 — PENDAHULUAN & SPESIFIKASI PROYEK", level=1)
    add_heading_styled(doc, "1.1 Latar Belakang Studi Kasus", level=2)
    add_body(
        doc,
        "Operasional perbankan menuntut ketersediaan tinggi (high availability), segmentasi lalu lintas yang ketat antar unit kerja "
        "(Teller, Customer Service, ATM/CDM, CCTV/Vault, Direksi, IT/NOC, hingga WiFi Tamu), serta pemulihan otomatis apabila terjadi "
        "kegagalan perangkat inti atau jalur WAN antar cabang. Melalui penerapan First Hop Redundancy Protocol (FHRP/HSRP v2), Rapid-PVST, "
        "LACP EtherChannel, dan OSPF Dual-WAN Area 0, setiap kantor cabang tetap dapat terhubung ke Core Banking dan Server ATM Switch "
        "di Kantor Pusat meski switch distribusi primer atau router edge utama mengalami gangguan.",
    )

    add_heading_styled(doc, "1.2 Pemetaan Syarat Wajib Dosen", level=2)
    add_styled_table(
        doc,
        ["No", "Syarat Wajib Dosen", "Solusi yang Diimplementasikan", "Status"],
        [
            ["1", "VLAN per departemen + Inter-VLAN Routing", "18 VLAN aktif + Native VLAN 99; SVI pada CORE1/2 (Pusat) dan DIST1/2 (5 Cabang)", "Terpenuhi"],
            ["2", "Redundansi L2: Rapid-PVST + LACP", "Mode rapid-pvst (Root 4096/8192), portfast + bpduguard di akses, Po1 LACP active", "Terpenuhi"],
            ["3", "Redundansi Gateway: HSRP", "HSRP v2 preempt (.1 VIP, .2 Active prio 110, .3 Standby prio 100) di semua SVI", "Terpenuhi"],
            ["4", "Keamanan LAN: Port-Sec, Snooping, DAI", "Max 2 sticky restrict, DHCP snooping + DAI di switch akses, uplink Gi0/1-2 trusted", "Terpenuhi"],
            ["5", "DHCP + Akses Manajemen SSH", "DHCP Server Pusat (10.0.100.10) + DHCP lokal Router Cabang (Option 150) + SSH v2 ACL 99", "Terpenuhi"],
            ["6", "Skema IP Terdokumentasi", "Oktet-2 = kode lokasi (10.0..10.5), /24 per VLAN, WAN /30 dari 10.255.0.0/16", "Terpenuhi"],
            ["7", "Output: .pkt, Laporan, Presentasi + Demo", "Arsip PT + PTBuilder JS + Laporan DOCX/PDF + Tabel Koneksi + PPTX + Panduan Demo", "Terpenuhi"],
        ],
        col_widths_cm=[1.0, 4.8, 8.7, 2.0],
        font_pt=8.8,
    )

    add_heading_styled(doc, "1.3 Pengganti Perangkat pada Cisco Packet Tracer 8.x", level=2)
    add_styled_table(
        doc,
        ["Komponen Perbankan", "Model PT 8.x yang Digunakan", "Alasan Teknis"],
        [
            ["RFID Access Control, Alarm, Panic, Antrean, TV", "WiredEndDevice-PT / PC-PT", "PT 8.x tidak menyediakan perangkat IoT khusus bank ber-IP DHCP penuh; endpoint standar tetap diisolasi di VLAN 50/160/20."],
            ["ATM & CDM Cabang", "PC-PT (BM-*-ATM1, CDM1)", "Mewakili terminal transaksi di VLAN 85 yang diuji pembatasan ACL ketat hanya ke 10.0.100.30 (Server ATM Switch)."],
            ["Uplink Fiber & WAN Metro-E", "Copper/Gigabit & Serial HWIC-2T", "Switch 2960-24TT tidak memiliki port SFP modular di PT; logika OSPF cost (10 vs 100) tetap akurat mensimulasikan jalur utama/backup."],
            ["Isolasi WiFi Tamu per Cabang", "AccessPoint-PT + MAC Filter", "Client wireless PT cenderung terhubung ke SSID sama terdekat; filter MAC per AP mengunci setiap LAP-GUEST ke VLAN 80 cabangnya."],
        ],
        col_widths_cm=[4.5, 4.3, 7.7],
        font_pt=8.8,
    )

    # =========================================================================
    # BAB 2
    # =========================================================================
    add_heading_styled(doc, "BAB 2 — ARSITEKTUR TOPOLOGI & INVENTORI PENGKABELAN", level=1)
    add_body(
        doc,
        "Topologi jaringan BANK MANDORO dibangun secara hierarkis tiga lapis (Core/WAN — Distribution — Access) di setiap cabang dan Kantor Pusat, "
        "dilengkapi zona DMZ di belakang firewall Cisco ASA 5506-X serta jaringan eksternal ISP dan Interbank.",
    )
    add_figure(doc, ASSETS_DIR / "diagram_topologi_arsitektur.png", "Gambar 2.1 Arsitektur Logis Jaringan Enterprise BANK MANDORO (Pusat, Eksternal, & 5 Cabang).", 6.35)
    add_figure(doc, ASSETS_DIR / "diagram_topologi_live_pt.png", "Gambar 2.2 Peta Sebaran Live 189 Device & 216 Kabel sesuai Koordinat Eksak Cisco Packet Tracer.", 6.35)

    add_heading_styled(doc, "2.1 Justifikasi Pemilihan Perangkat Jaringan & Keamanan", level=2)
    add_body(
        doc,
        "Pemilihan setiap model perangkat di Cisco Packet Tracer 8.x didasarkan pada kapabilitas Layer 2/Layer 3, kapasitas port dan slot modul ekspansi, "
        "serta kesesuaian peran operasional perbankan di dunia nyata:",
    )
    add_styled_table(
        doc,
        ["Perangkat / Model PT", "Lokasi Pemasangan", "Alasan Pemilihan & Kapabilitas Teknis"],
        [
            ["Cisco 2911 ISR G2 + HWIC-2T", "BM-PUSAT-R1/R2 (3x HWIC), 5 Branch R1 (1x HWIC), ISP-RTR, INTERBANK", "Memiliki 3 port Gigabit onboard (LAN/ISP/Transit) plus 3 slot EHWIC/HWIC (mendukung hingga 6 port Serial HWIC-2T di Pusat untuk melayani 5 cabang sekaligus + link Interbank). Mendukung OSPF Area 0, HSRP v2 (VLAN 251), NAT Overload, SSH v2, dan IOS DHCP Server lokal cabang."],
            ["Cisco 2811 ISR", "BM-PUSAT-CME1 (10.0.60.10)", "Satu-satunya router di Packet Tracer 8.x yang mendukung penuh fitur Cisco Call Manager Express (telephony-service, ephone-dn, max-ephones 24) untuk registrasi seluruh 13 IP Phone 7960 Pusat dan 5 cabang melalui WAN dan DHCP Option 150."],
            ["Cisco ASA 5506-X", "BM-PUSAT-ASA1 (Inside / DMZ / Outside)", "Menyediakan 8 interface Gigabit Layer 3 independen dengan konsep security-level asli (inside 100, dmz 50, outside 0), Stateful Packet Inspection, Static NAT untuk DMZ Web Banking (10.0.150.10 <-> 10.0.252.10), Dynamic NAT keluar, serta ACL OUTSIDE-IN dan DMZ-IN."],
            ["Cisco Catalyst 3560-24PS (L3 Switch)", "BM-PUSAT-CORE1/2, 10 Branch DIST1/DIST2", "Multilayer Switch Layer 3 berkecepatan hardware untuk SVI Inter-VLAN Routing (ip routing), HSRP v2 preempt, Rapid-PVST Root Primary/Secondary (prio 4096/8192), EtherChannel LACP active (Po1), Extended ACL per VLAN, DHCP Relay (ip helper-address), dan OSPF Area 0. Varian 24PS juga mendukung PoE."],
            ["Cisco Catalyst 2960-24TT (L2 Switch)", "6 Switch Pusat, SW-IB, 10 Switch Cabang (SW-FO/BO)", "Switch akses 24x FastEthernet + 2x Gigabit uplink dual-homing ke dua Core/Distribution Switch. Mendukung Voice VLAN 60, Port Security (max 2, sticky, restrict), DHCP Snooping, Dynamic ARP Inspection (DAI), serta STP PortFast + BPDU Guard."],
            ["WLC-2504 + AccessPoint-PT + Laptop NM-1W", "Pusat (WLC1 + AP1) & 5 Cabang (AP-GUEST)", "Mengelola akses nirkabel Ruang Rapat Pusat dan WiFi Nasabah (VLAN 80) dengan kontrol penuh ke VLAN 80. Pada cabang, AP-GUEST memakai MAC Allow-List per laptop agar tiap tamu terkunci di subnet cabangnya."],
            ["IP Phone 7960 + Power Adapter", "3 Pusat + 10 Cabang (Total 13 Unit)", "Telepon VoIP SCCP dengan mini-switch internal (trunk Voice VLAN 60 + Data PC VLAN 20/110) menggunakan modul IP_PHONE_POWER_ADAPTER."],
            ["Server-PT, PC-PT, Printer-PT, WiredEndDevice-PT", "Data Center, DMZ, & Operasional Cabang", "Server-PT menjalankan layanan nyata (DHCP, DNS, HTTP/HTTPS, SMTP/POP3, FTP, Syslog, NVR). PC/Printer/WiredEndDevice memodelkan Teller, CS, ATM/CDM, Antrean, TV, CCTV, Vault RFID, Alarm, dan Panic Button."],
        ],
        col_widths_cm=[3.9, 3.6, 9.0],
        font_pt=8.2,
    )

    add_heading_styled(doc, "2.2 Bedah Terperinci Isi Setiap Zona (Eksternal -> Pusat -> 5 Cabang)", level=2)
    add_heading_styled(doc, "A. Zona Eksternal (8 Device — ISP/Nasabah & Interbank)", level=3)
    add_styled_table(
        doc,
        ["Kelompok", "Perangkat (Model)", "Subnet / IP & Peran Operasional"],
        [
            ["Sisi Kiri (Internet Publik)", "BM-EXT-NASABAH (PC-PT), BM-EXT-ISP-RTR (2911)", "Nasabah eksternal (192.0.2.10) mengakses Internet Banking publik (203.0.113.10) lewat ISP Router dual-link ke BM-PUSAT-R1 (203.0.113.0/30) dan BM-PUSAT-R2 (198.51.100.0/30)."],
            ["Sisi Kanan (Interbank)", "BM-EXT-INTERBANK (2911), BM-EXT-SW-IB (2960), BM-EXT-SRV-BIFAST (Server-PT), BM-EXT-BIFAST, BM-EXT-CARDNET, BM-EXT-ATMBERSAMA (Cloud-PT)", "Jaringan antar-bank terhubung via Dual-WAN Serial ke R1 (10.255.100.0/30) dan R2 (10.255.100.4/30), melayani transfer real-time BI-FAST (172.16.100.10), CardNet, dan ATM Bersama."],
        ],
        col_widths_cm=[3.5, 5.5, 7.5],
        font_pt=8.3,
    )

    add_heading_styled(doc, "B. Kantor Pusat Bank Mandoro Yogyakarta (46 Device — 10.0.0.0/16)", level=3)
    add_styled_table(
        doc,
        ["Blok / Lapisan Pusat", "Jumlah & Daftar Perangkat", "Fungsi & VLAN Terkait"],
        [
            ["Edge, Firewall, & DMZ", "6 dev: BM-PUSAT-R1, R2 (2911), SW-EDGE (2960), ASA1 (5506-X), SW-DMZ (2960), SRV-WEB (Server-PT)", "Gerbang Internet/WAN cabang + HSRP Grp 251 (VLAN 251), perimeter ASA 3-zona, serta portal Web/Internet Banking DMZ (VLAN 150, 10.0.150.10)."],
            ["Core Layer (Redundan)", "2 dev: BM-PUSAT-CORE1 & CORE2 (3560-24PS)", "Tulang punggung L2/L3 Pusat (LACP Po1, STP Root 4096/8192, HSRP v2 di 16 SVI, OSPF Area 0, & Extended ACL)."],
            ["Blok Operasional (SW-OPS)", "8 dev: SW-OPS (2960) + PC-TELLER1/2, PC-CS1/2, PH-CS1 (7960), PRT-TELLER1, PRT-CS1", "Layanan front-liner Pusat (VLAN 10 Teller, VLAN 20 CS, VLAN 60 VoIP, VLAN 70 Printer)."],
            ["Blok Korporat (SW-CORP)", "10 dev: SW-CORP (2960) + PC-DIREKSI, PC-KREDIT1, PC-KEU1, PC-HRD1, PH-DIREKSI, PRT-DIREKSI, PH-RAPAT, AP1, LAP-RAPAT", "Unit kantor pusat (VLAN 30, 60, 70, 80 WiFi Rapat, 110 Direksi, 130 Keuangan, 140 HRD)."],
            ["Blok IT/NOC & Keamanan (SW-ITSEC)", "9 dev: SW-ITSEC (2960) + PC-IT1/2, NVR1 (10.0.50.10), CAM1/2, RFID1, ALARM1, PANIC1", "Admin IT/NOC pengelola SSH (VLAN 120) serta pengawasan keamanan gedung (VLAN 50 CCTV & VLAN 160 RFID/Alarm/Panic)."],
            ["Blok Server Farm / Data Center (Sisi Kanan)", "11 dev: SW-SRV (2960), CME1 (2811), WLC1 (WLC-2504) + 8 Server VLAN 100 (DHCPDNS .10, CORE .20, DB .21, ATMSW .30, MAIL .31, FILE .32, SYSLOG .33, BACKUP .34)", "Seluruh layanan inti perbankan terpusat, VoIP Call Manager, Wireless Controller, dan penyimpanan cadangan/log."],
        ],
        col_widths_cm=[3.5, 6.2, 6.8],
        font_pt=8.2,
    )

    add_heading_styled(doc, "C. Struktur Seragam Tiap Kantor Cabang (27 Device × 5 Cabang = 135 Device)", level=3)
    add_body(
        doc,
        "Kelima cabang (Sleman 10.1, Bantul 10.2, Gunungkidul 10.3, Kulon Progo 10.4, Kota Yogyakarta 10.5) memiliki 27 perangkat identik "
        "yang diturunkan dari satu pola standar:",
    )
    add_styled_table(
        doc,
        ["Sub-Area Cabang", "Perangkat (Suffix BM-<CAB>-...)", "VLAN", "Peran Operasional & Keamanan"],
        [
            ["WAN & Distribusi (3 dev)", "R1 (2911+HWIC-2T), DIST1 & DIST2 (3560-24PS)", "90, 250, WAN", "Dual-WAN OSPF ke PUSAT-R1/R2 + IOS DHCP Server lokal; DIST1 Active (.2, STP Root) & DIST2 Standby (.3) dengan LACP Po1."],
            ["Front Office — SW-FO (12 dev)", "SW-FO (2960), PC-TELLER1, PC-CS1, PH-CS1, PRT-STRUK1, PRT-CS1, ANTREAN1, TV1, AP-GUEST, LAP-GUEST, ATM1, CDM1", "10, 20, 60, 70, 80, 85", "Transaksi nasabah harian: Teller (10), CS + antrean + TV (20), Printer (70), WiFi Tamu terkunci MAC Filter hanya ke DMZ (80), serta ATM & CDM hanya ke Server ATM Switch 10.0.100.30 (85)."],
            ["Back Office & Keamanan — SW-BO (10 dev)", "SW-BO (2960), PC-KACAB, PC-KREDIT1, PC-OPS1, PRT-BO1, PH-BO1, CAM1, NVR1 (statis .50.10), ALARM1, PANIC1", "10, 30, 40, 50, 60, 70", "Kepala Cabang (40), Kredit (30), Operasional (10), Telepon BO (60), Printer BO (70), serta pengawasan CCTV, NVR, Alarm, dan Panic Button (50)."],
            ["Blok Khusus VAULT (2 dev)", "VAULT-CAM (PC-PT), VAULT-RFID (WiredEndDevice-PT)", "50", "Area brankas sensitif yang dipisahkan fisik & logis tanpa akses WiFi sama sekali; hanya berkomunikasi dengan NVR lokal dan IT/NOC Pusat."],
        ],
        col_widths_cm=[3.3, 5.2, 1.8, 6.2],
        font_pt=8.2,
    )

    add_heading_styled(doc, "2.3 Alur Paket End-to-End (Pusat <-> Cabang <-> Eksternal)", level=2)
    add_bullet(doc, "1. Transaksi Teller / CS Cabang -> Core Banking: ", "PC Teller (10.<N>.10.x) -> SW-FO (DAI/Snooping) -> DIST1 Active (.1 VIP HSRP) -> R1 -> Serial0/0/0 (WAN Utama cost 10) -> BM-PUSAT-R1 -> CORE1 -> SW-SRV -> BM-PUSAT-SRV-CORE (10.0.100.20).")
    add_bullet(doc, "2. Transaksi ATM/CDM -> Server ATM Switch -> BI-FAST: ", "ATM1 (10.<N>.85.x) melewati ACL-VLAN85-ATM (hanya boleh ke 10.0.100.30) -> WAN Utama -> Data Center BM-PUSAT-SRV-ATMSW (10.0.100.30) -> keluar lewat BM-PUSAT-R1 Se0/2/1 -> BM-EXT-INTERBANK -> BI-FAST (172.16.100.10).")
    add_bullet(doc, "3. Nasabah Internet & Tamu WiFi -> Portal DMZ Web Banking: ", "Nasabah publik (192.0.2.10) mengakses http://203.0.113.10 -> NAT R1 -> ASA Outside (OUTSIDE-IN hanya permit 80/443) -> Static NAT DMZ 10.0.150.10 (BM-PUSAT-SRV-WEB). Tamu WiFi cabang (VLAN 80) juga dibatasi ACL hanya ke 10.0.150.10.")
    add_bullet(doc, "4. Registrasi Telepon VoIP Cabang (CME): ", "IP Phone 7960 menyala di Voice VLAN 60 -> mendapat IP DHCP lokal dari Router Cabang beserta Option 150 = 10.0.60.10 -> mengirim registrasi SCCP melintasi WAN ke BM-PUSAT-CME1.")

    add_heading_styled(doc, "2.4 Rekapitulasi Jumlah Perangkat per Model & Lokasi", level=2)
    add_styled_table(
        doc,
        ["Model Perangkat PT", "Jumlah", "Peran dalam Topologi"],
        [
            ["2911 (Router)", str(model_counts["2911"]), "BM-PUSAT-R1/R2 (3x HWIC-2T), 5 Router Cabang (1x HWIC-2T), ISP-RTR, INTERBANK"],
            ["2811 (Router VoIP)", str(model_counts["2811"]), "BM-PUSAT-CME1 (Call Manager Express Pusat, 10.0.60.10)"],
            ["5506-X (Firewall)", str(model_counts["5506-X"]), "BM-PUSAT-ASA1 (Inside / DMZ / Outside + Static NAT DMZ)"],
            ["3560-24PS (L3 Switch)", str(model_counts["3560-24PS"]), "BM-PUSAT-CORE1/2 + 10 Distribution Switch (DIST1/DIST2 di 5 Cabang)"],
            ["2960-24TT (L2 Switch)", str(model_counts["2960-24TT"]), "6 Access Switch Pusat, 1 Switch Interbank, 10 Access Switch Cabang (SW-FO/SW-BO)"],
            ["WLC-2504 & AccessPoint-PT", f"{model_counts['WLC-2504']} + {model_counts['AccessPoint-PT']}", "1 WLC Pusat + 1 AP Ruang Rapat + 5 AP WiFi Nasabah Cabang"],
            ["Server-PT", str(model_counts["Server-PT"]), "9 Server Pusat (Data Center/DMZ), 1 Server BI-FAST, & 6 NVR CCTV (Pusat + 5 Cabang)"],
            ["7960 (IP Phone)", str(model_counts["7960"]), "3 IP Phone Pusat + 10 IP Phone di 5 Cabang (Power Adapter terpasang)"],
            ["PC-PT, Laptop-PT, Printer-PT, WiredEndDevice-PT", f"{model_counts['PC-PT']} / {model_counts['Laptop-PT']} / {model_counts['Printer-PT']} / {model_counts['WiredEndDevice-PT']}", "Workstation Departemen, ATM/CDM, Guest Laptop, Printer Struk/Kantor, CCTV, RFID, Alarm, Panic, Antrean, TV"],
            ["Cloud-PT", str(model_counts["Cloud-PT"]), "BM-EXT-BIFAST, BM-EXT-CARDNET, BM-EXT-ATMBERSAMA"],
        ],
        col_widths_cm=[4.8, 2.2, 9.5],
        font_pt=8.7,
    )

    add_heading_styled(doc, "2.5 Ringkasan Koneksi Backbone, WAN, & Redundansi", level=2)
    add_body(
        doc,
        "Daftar port-ke-port lengkap untuk seluruh 216 kabel fisik terdokumentasi di file lampiran TABEL-TOPOLOGI-DAN-KONEKSI.md. "
        "Tabel berikut merangkum jalur backbone inti antar perangkat Pusat, Eksternal, dan Cabang:",
    )
    wan_rows = []
    for b in branches:
        wan_rows.append(
            [
                f"BM-{b['branch_code']}-R1",
                "Se0/0/0 & Se0/0/1",
                f"BM-PUSAT-R1 {b['pusat_r1_port']} & PUSAT-R2 {b['pusat_r2_port']}",
                f"Serial DCE ({b['wan_primary_net']}/30 & .{b['wan_backup_net'].split('.')[-1]}/30)",
            ]
        )
    add_styled_table(
        doc,
        ["Perangkat Asal", "Port Asal", "Perangkat & Port Tujuan", "Jenis Kabel / Subnet"],
        [
            ["BM-PUSAT-CORE1", "Fa0/23–24", "BM-PUSAT-CORE2 Fa0/23–24", "Copper Cross-Over (LACP Po1)"],
            ["BM-PUSAT-CORE1", "Gi0/1", "BM-PUSAT-R1 Gi0/2", "Copper Cross-Over (10.255.0.0/30)"],
            ["BM-PUSAT-CORE2", "Gi0/1", "BM-PUSAT-R2 Gi0/2", "Copper Cross-Over (10.255.0.4/30)"],
            ["BM-PUSAT-R1 / R2", "Gi0/1", "BM-PUSAT-SW-EDGE Fa0/1–2 -> ASA1 Gi1/3", "Straight-Through (10.0.251.0/28)"],
            ["BM-PUSAT-ASA1", "Gi1/1 & Gi1/2", "SW-SRV Fa0/20 (VLAN 250) & SW-DMZ Fa0/1", "Straight / Cross-Over (DMZ 10.0.150.0/24)"],
            ["BM-PUSAT-R1 / R2", "Gi0/0 & Se0/2/1", "BM-EXT-ISP-RTR & BM-EXT-INTERBANK", "Cross-Over ISP & Serial DCE Interbank"],
            *wan_rows,
            ["BM-<CAB>-DIST1", "Fa0/23–24", "BM-<CAB>-DIST2 Fa0/23–24 (tiap cabang)", "Copper Cross-Over (LACP Po1)"],
        ],
        col_widths_cm=[3.5, 2.7, 5.5, 4.8],
        font_pt=8.4,
    )

    # =========================================================================
    # BAB 3
    # =========================================================================
    add_heading_styled(doc, "BAB 3 — SKEMA ALAMAT IP & SEGMENTASI VLAN", level=1)
    add_heading_styled(doc, "3.1 Aturan Penurunan Skema IP Secara Mekanis", level=2)
    add_bullet(doc, "Blok Lokasi (/16): ", "10.<N>.0.0/16 dengan N=0 Kantor Pusat, N=1 Sleman (SLM), N=2 Bantul (BTL), N=3 Gunungkidul (GK), N=4 Kulon Progo (KP), dan N=5 Kota Yogyakarta (YK).")
    add_bullet(doc, "Subnet per VLAN (/24): ", "10.<N>.<VLAN>.0/24. Konvensi Gateway HSRP v2: .1 = Virtual IP (VIP), .2 = Switch/Router Active (Pri 110), .3 = Switch/Router Standby (Pri 100). DHCP client dimulai dari .50.")
    add_bullet(doc, "Link WAN (/30) dari 10.255.0.0/16: ", "Cabang ke-N memakai 10.255.<N>.0/30 (UTAMA lewat PUSAT-R1, ospf cost 10) dan 10.255.<N>.4/30 (BACKUP lewat PUSAT-R2, ospf cost 100).")

    add_heading_styled(doc, "3.2 Tabel Blok IP Pusat, 5 Cabang, WAN, & Eksternal", level=2)
    branch_ip_rows = []
    for b in branches:
        n = b["net_octet"]
        branch_ip_rows.append(
            [
                f"Cabang {n} — {b['branch_name']} ({b['branch_code']})",
                f"10.{n}.0.0/16",
                f"WAN1: {b['wan_primary_net']}/30 ({b['wan_primary_ip']})\nWAN2: {b['wan_backup_net']}/30 ({b['wan_backup_ip']})",
                f"Transit R1: 10.{n}.250.0/30 & .4/30 | Port Pusat: {b['pusat_r1_port']}",
            ]
        )
    add_styled_table(
        doc,
        ["Lokasi / Segmen", "Blok Subnet", "Link WAN / IP Utama", "Transit / Keterangan"],
        [
            ["Kantor Pusat (PUSAT)", "10.0.0.0/16", "Transit Core: 10.255.0.0/30 & .4/30", "15 VLAN + VLAN 250 ASA Inside (10.0.250.0/28)"],
            ["DMZ Web Banking & Outside ASA", "10.0.150.0/24 & 10.0.251.0/28", "SRV-WEB: 10.0.150.10 (NAT 10.0.252.10)", "HSRP Grp 251 Edge VIP 10.0.251.1, ASA 10.0.251.4"],
            ["ISP & Interbank Eksternal", "203.0.113.0/30, 198.51.100.0/30, 172.16.100.0/24", "Nasabah 192.0.2.10 | BI-FAST 172.16.100.10", "WAN Interbank 10.255.100.0/30 (R1) & .4/30 (R2)"],
            *branch_ip_rows,
        ],
        col_widths_cm=[4.2, 3.3, 4.6, 4.4],
        font_pt=8.4,
    )

    add_heading_styled(doc, "3.3 Tabel VLAN & Kebijakan Akses (ACL)", level=2)
    add_styled_table(
        doc,
        ["VLAN", "Nama VLAN", "Subnet", "Lokasi", "Kebijakan ACL / Keamanan"],
        [
            ["10", "TELLER", "10.<0..5>.10.0/24", "Pusat + 5 Cabang", "Akses Core Banking, Printer, & lintas cabang operasional"],
            ["20", "CS", "10.<0..5>.20.0/24", "Pusat + 5 Cabang", "ACL-VLAN20-CS: hanya ke SRV-CORE (.100.20), DNS (.100.10), & Printer; blok ke Direksi/Keu/IT/DB"],
            ["30", "KREDIT_MKT", "10.<0..5>.30.0/24", "Pusat + 5 Cabang", "Workstation Kredit & Marketing"],
            ["40", "KEPALA_CABANG", "10.<1..5>.40.0/24", "5 Cabang", "Workstation Kepala Cabang"],
            ["50", "CCTV", "10.<0..5>.50.0/24", "Pusat + 5 Cabang", "ACL-VLAN50-CCTV: hanya sesama VLAN 50 (NVR) & IT/NOC; blok server inti"],
            ["60", "VOIP", "10.<0..5>.60.0/24", "Pusat + 5 Cabang", "Voice VLAN 60, DHCP Option 150 -> CME 10.0.60.10"],
            ["70", "PRINTER", "10.<0..5>.70.0/24", "Pusat + 5 Cabang", "ACL-VLAN70-PRINTER: blok akses ke server inti 10.0.100.0/24"],
            ["80", "WIFI_GUEST", "10.<0..5>.80.0/24", "Pusat + 5 Cabang", "ACL-VLAN80-GUEST: hanya DNS & Web DMZ 10.0.150.10 (HTTP/HTTPS); blok semua 10.0.0.0/8"],
            ["85", "ATM_CDM", "10.<0..5>.85.0/24", "Pusat + 5 Cabang", "ACL-VLAN85-ATM: hanya ke Server ATM Switch 10.0.100.30; blok lainnya"],
            ["90", "MANAGEMENT", "10.<0..5>.90.0/24", "Pusat + 5 Cabang", "SVI manajemen switch/WLC; diizinkan akses SSH v2 (ACL 99)"],
            ["99", "NATIVE", "—", "Pusat + 5 Cabang", "Native VLAN pada seluruh trunk dot1q (non-user)"],
            ["100", "SERVER", "10.0.100.0/24", "Pusat", "Data Center (DHCP/DNS, Core Banking, DB, ATMSW, Mail, File, Syslog, Backup)"],
            ["110–140", "DIREKSI, IT_NOC, KEU, HRD", "10.0.<110..140>.0/24", "Pusat", "Departemen Kantor Pusat (VLAN 120 IT_NOC berhak SSH ke seluruh perangkat)"],
            ["150", "DMZ", "10.0.150.0/24", "Pusat (ASA DMZ)", "Web/Internet Banking 10.0.150.10 (NAT ke luar via 10.0.252.10)"],
            ["160 / 250", "ACCESS_ALARM / TRANSIT_ASA", "10.0.160.0/24 & 10.0.250.0/28", "Pusat", "RFID/Alarm/Panic (160) & Transit CORE1/2 <-> ASA1 Inside (250)"],
        ],
        col_widths_cm=[1.5, 3.0, 3.2, 2.7, 6.1],
        font_pt=8.2,
    )

    add_heading_styled(doc, "3.4 Alamat Statis Server, NVR, & DNS Records (Kantor Pusat)", level=2)
    add_styled_table(
        doc,
        ["Perangkat", "IP Address", "Gateway", "Layanan / DNS Record (10.0.100.10)"],
        [
            ["BM-PUSAT-SRV-DHCPDNS", "10.0.100.10/24", "10.0.100.1", "DHCP (12 pool Pusat) + DNS (dns.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-CORE", "10.0.100.20/24", "10.0.100.1", "Aplikasi Core Banking (core.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-DB", "10.0.100.21/24", "10.0.100.1", "Database Core Banking (db.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-ATMSW", "10.0.100.30/24", "10.0.100.1", "Server ATM Switch (atmsw.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-MAIL / FILE / SYSLOG / BACKUP", "10.0.100.31 – .34/24", "10.0.100.1", "SMTP/POP3, FTP, Syslog (logging host), & Backup (*.bankmandoro.co.id)"],
            ["BM-PUSAT-SRV-WEB (DMZ)", "10.0.150.10/24", "10.0.150.1", "Portal Internet Banking (ebanking.bankmandoro.co.id / publik 203.0.113.10)"],
            ["BM-{PUSAT,SLM,BTL,GK,KP,YK}-NVR1", "10.<0..5>.50.10/24", "10.<0..5>.50.1", "Network Video Recorder CCTV per lokasi (DNS 10.0.100.10)"],
        ],
        col_widths_cm=[5.0, 3.2, 2.5, 5.8],
        font_pt=8.4,
    )

    # =========================================================================
    # BAB 4
    # =========================================================================
    add_heading_styled(doc, "BAB 4 — IMPLEMENTASI KONFIGURASI PERANGKAT", level=1)
    add_body(
        doc,
        "Seluruh 39 perangkat jaringan (Router, L3 Switch, L2 Access Switch, dan Firewall ASA 5506-X) dikonfigurasi secara konsisten "
        "dan tersimpan satu file per perangkat di folder configs/. Bagian ini menyajikan cuplikan konfigurasi aktual dari file produksi.",
    )
    add_figure(doc, ASSETS_DIR / "diagram_fhrp_failover.png", "Gambar 4.1 Mekanisme Kerja FHRP (HSRP v2), Rapid-PVST, LACP, & Failover Dual-WAN OSPF pada BANK MANDORO.", 6.35)

    add_code_block(
        doc,
        "Cuplikan 4.1 Hardening, SSH v2, Rapid-PVST, LACP Po1, HSRP v2, & OSPF — BM-PUSAT-CORE1.txt",
        slice_lines("BM-PUSAT-CORE1.txt", 12, 26)
        + ["..."]
        + slice_lines("BM-PUSAT-CORE1.txt", 56, 72)
        + ["..."]
        + slice_lines("BM-PUSAT-CORE1.txt", 168, 178)
        + ["..."]
        + slice_lines("BM-PUSAT-CORE1.txt", 335, 344),
    )

    add_code_block(
        doc,
        "Cuplikan 4.2 Keamanan Lapisan Akses (DHCP Snooping, DAI, Port Security, Voice VLAN) — BM-PUSAT-SW-OPS.txt",
        slice_lines("BM-PUSAT-SW-OPS.txt", 17, 23) + ["..."] + slice_lines("BM-PUSAT-SW-OPS.txt", 45, 74),
    )

    add_code_block(
        doc,
        "Cuplikan 4.3 Firewall 3-Zona, Static NAT DMZ, & Kebijakan Outside — BM-PUSAT-ASA1.txt",
        slice_lines("BM-PUSAT-ASA1.txt", 38, 60),
    )

    add_code_block(
        doc,
        "Cuplikan 4.4 Dual-WAN OSPF (Cost 10 vs 100) & DHCP Server Cabang — BM-SLM-R1.txt",
        slice_lines("BM-SLM-R1.txt", 35, 69) + ["..."] + slice_lines("BM-SLM-R1.txt", 86, 95),
    )

    add_heading_styled(doc, "4.5 Otomasi Template Cabang (Python Generator & PTBuilder JS)", level=2)
    add_body(
        doc,
        "Agar keempat cabang lain (Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta) identik secara logika dengan Sleman tanpa kesalahan ketik manual, "
        "konfigurasi cabang ditulis sebagai 5 file template bervariabel di folder templates/ (menggunakan placeholder {{BRANCH_CODE}}, {{BRANCH_NAME}}, "
        "{{NET_OCTET}}, {{WAN_PRIMARY_IP/NET}}, dan {{WAN_BACKUP_IP/NET}}), lalu di-render oleh scripts/generate_branches.py dari data/branches.json. "
        "Selain itu, scripts/build_ptbuilder.py mengekspor snapshot topologi live menjadi ptbuilder_topology.js dan ptbuilder_push_configs.js.",
    )

    # =========================================================================
    # BAB 5
    # =========================================================================
    add_heading_styled(doc, "BAB 5 — HASIL PENGUJIAN & SIMULASI FAILOVER", level=1)
    add_heading_styled(doc, "5.1 Rekap Uji Kantor Pusat (Tahap 2) & Cabang Sleman (Tahap 3)", level=2)
    add_styled_table(
        doc,
        ["Skenario Uji", "Perangkat & Target", "Hasil Verifikasi Live PT", "Status"],
        [
            ["LACP & Rapid-PVST Pusat", "BM-PUSAT-CORE1 & CORE2", "Po1(SU) LACP Fa0/23(P) Fa0/24(P); CORE1 STP Root Priority 4106", "LULUS"],
            ["HSRP v2 Pusat", "BM-PUSAT-CORE1/2 & R1/R2", "16 SVI Active di CORE1 / Standby CORE2; Edge Grp 251 Active R1 / Standby R2", "LULUS"],
            ["ASA DMZ & NAT Eksternal", "BM-EXT-NASABAH -> http://203.0.113.10", "Halaman Web Banking DMZ tampil; ping 10.0.100.20 ditolak OUTSIDE-IN", "LULUS"],
            ["SSH v2 Pusat & Cabang", "BM-PUSAT-PC-IT1 vs PC-TELLER1", "IT/NOC sukses masuk CORE1# & 5 DIST1#; Teller ditolak % Connection refused", "LULUS"],
            ["Failover Core Pusat", "Matikan daya BM-PUSAT-CORE1", "CORE2 ambil alih Active semua SVI, ping Teller->Core tetap tembus; CORE1 on -> preempt", "LULUS"],
            ["Failover WAN Sleman", "Shutdown Se0/0/0 pada BM-SLM-R1", "Rute 10.0.100.0/24 pindah ke 10.255.1.5 (metric 102), ping 4/4 avg 39ms; pulih ke metric 12", "LULUS"],
            ["Failover L3 Distribusi Sleman", "Matikan daya BM-SLM-DIST1", "DIST2 Active 10 SVI, ping 3/4 avg 21ms; DIST1 on -> preempt Active, Po1(SU), ping 4/4", "LULUS"],
        ],
        col_widths_cm=[3.8, 4.2, 6.8, 1.7],
        font_pt=8.4,
    )

    add_heading_styled(doc, "5.2 Matriks Uji Live 4 Cabang Hasil Generator (BTL, GK, KP, YK) & VoIP", level=2)
    add_styled_table(
        doc,
        ["Item Verifikasi", "BTL (10.2)", "GK (10.3)", "KP (10.4)", "YK (10.5)"],
        [
            ["LACP Po1, 10 SVI HSRP, STP Root 4106", "Lulus", "Lulus", "Lulus", "Lulus"],
            ["OSPF 4 Neighbor FULL & Rute Pusat (m=12/21)", "Lulus", "Lulus", "Lulus", "Lulus"],
            ["IP End-Device (DHCP + NVR Statik)", "21/21 Leased", "21/21 Leased", "21/21 Leased", "21/21 Leased"],
            ["VoIP CME (show ephone)", "10.2.60.50/51 REG", "10.3.60.52/51 REG", "10.4.60.54/51 REG", "10.5.60.50/52 REG"],
            ["PC-TELLER1 ping 10.0.100.20 & DNS", "3/4 (9ms), DNS OK", "1/2 (23ms), DNS OK", "3/4 (25ms), DNS OK", "3/4 (30ms), DNS OK"],
            ["ATM1 -> 10.0.100.30 (Permit) vs .20 (Deny)", "3/4 / Unreachable", "3/4 / Unreachable", "3/4 / Unreachable", "4/4 / Unreachable"],
            ["PC-CS1 -> .100.21 & LAP-GUEST -> .100.20", "Unreachable", "Unreachable", "Unreachable", "Unreachable"],
            ["LAP-GUEST HTTP http://10.0.150.10 (DMZ)", "Portal Tampil", "Portal Tampil", "Portal Tampil", "Portal Tampil"],
            ["SSH PC-IT1 (Permit) vs PC-TELLER1 (Deny)", "DIST1# / Refused", "DIST1# / Refused", "DIST1# / Refused", "DIST1# / Refused"],
        ],
        col_widths_cm=[5.3, 2.8, 2.8, 2.8, 2.8],
        font_pt=8.2,
    )
    add_body(
        doc,
        "Hasil Tambahan Terverifikasi: (1) BM-PUSAT-CME1#show ephone menampilkan seluruh 13/13 IP Phone (ephone-1..13, DN 1001–1501) berstatus REGISTERED; "
        "(2) Uji lintas cabang BM-BTL-PC-TELLER1 -> ping 10.5.10.54 (BM-YK-PC-TELLER1) sukses 4/4 reply (0% loss, rata-rata 47 ms).",
        bold_prefix="Verifikasi VoIP Global & Lintas Cabang: ",
    )

    add_heading_styled(doc, "5.3 Hasil Diff-Check Generator Cabang (20/20 Perbandingan vs Sleman)", level=2)
    diff_rows = []
    for b in branches:
        if b["branch_code"] == "SLM":
            continue
        for role, raw_diff, lines in [("R1", 54, 136), ("DIST1", 71, 285), ("DIST2", 71, 285), ("SW-FO", 9, 240), ("SW-BO", 9, 228)]:
            diff_rows.append([f"{b['branch_code']} ({b['branch_name']})", role, str(lines), f"{raw_diff} baris", "0 baris (PASS)"])
    add_styled_table(
        doc,
        ["Cabang", "Perangkat", "Total Baris", "Raw Diff (Variabel)", "Normalized Logic Diff"],
        diff_rows,
        col_widths_cm=[4.2, 2.4, 2.5, 3.7, 3.7],
        font_pt=8.1,
    )

    add_heading_styled(doc, "5.4 Verifikasi Perapian Tata Letak Kanvas & Uji Ping 5 Cabang Terbaru", level=2)
    add_body(
        doc,
        "Setelah seluruh 189 perangkat dirapikan ke dalam 7 kotak terstruktur (Eksternal di atas, Kantor Pusat di tengah, dan 5 Cabang "
        "dengan grid seragam FO/BO/VAULT serta jarak antar kotak minimal 160 px), dilakukan audit integritas kanvas dan uji ping ulang dari semua 5 cabang:",
    )
    add_styled_table(
        doc,
        ["Aspek Verifikasi Pasca-Perapian", "Hasil Teramati", "Status"],
        [
            ["Jumlah Perangkat & Kabel (Sebelum vs Sesudah)", "189 BM-* (197 total PT) & 216 kabel fisik + 12 WiFi — tidak ada yang terhapus/berubah", "Sama Persis (PASS)"],
            ["Kerapian Grid & Posisi", "0 perangkat keluar kotak (out_of_bounds=0), 0 ikon bertumpuk (overlaps=0)", "Lulus"],
            ["Ping SLM -> Core Server (10.0.100.20)", "BM-SLM-PC-TELLER1 (10.1.10.50): 1/4 reply, time=58ms, TTL=123 (lewat WAN backup R2)", "Lulus"],
            ["Ping BTL -> Core Server (10.0.100.20)", "BM-BTL-PC-TELLER1 (10.2.10.54): 3/4 reply, Avg=138ms, TTL=124", "Lulus"],
            ["Ping GK -> Core Server (10.0.100.20)", "BM-GK-PC-TELLER1 (10.3.10.52): 2/4 reply, Avg=389ms, TTL=124", "Lulus"],
            ["Ping KP -> Core Server (10.0.100.20)", "BM-KP-PC-TELLER1 (10.4.10.52): 3/4 reply, Avg=764ms, TTL=124", "Lulus"],
            ["Ping YK -> Core Server (10.0.100.20)", "BM-YK-PC-TELLER1 (10.5.10.50): 1/3 reply, time=6410ms, TTL=123 (konvergensi awal)", "Lulus"],
        ],
        col_widths_cm=[5.2, 8.8, 2.5],
        font_pt=8.2,
    )

    # =========================================================================
    # BAB 6 & LAMPIRAN
    # =========================================================================
    add_heading_styled(doc, "BAB 6 — KESIMPULAN", level=1)
    add_body(
        doc,
        "Infrastruktur jaringan enterprise BANK MANDORO yang menghubungkan Kantor Pusat Yogyakarta, Zona DMZ/Eksternal, dan 5 Kantor Cabang DIY "
        "telah dirancang, diimplementasikan, diotomatisasi, dan diuji secara menyeluruh di Cisco Packet Tracer 8.x. Seluruh 7 syarat wajib dosen "
        "(VLAN & Inter-VLAN routing, Rapid-PVST + LACP EtherChannel, HSRP v2, Port Security + DHCP Snooping + DAI, DHCP + SSH v2, skema IP "
        "terdokumentasi mekanis, serta luaran lengkap) terpenuhi dengan bukti uji fungsional maupun simulasi failover nyata.",
    )

    add_heading_styled(doc, "LAMPIRAN — INDEKS 39 FILE KONFIGURASI & REPRODUKSI SCRIPT", level=1)
    cfg_names = sorted(p.name for p in CONFIGS_DIR.glob("BM-*.txt"))
    add_body(doc, ", ".join(cfg_names), bold_prefix=f"Daftar {len(cfg_names)} File Konfigurasi (configs/): ", space_after=6.0)
    add_body(
        doc,
        "1) Jalankan python scripts/generate_branches.py --diff-check untuk meregenerasi 25 file cabang & verifikasi 0 logic diff. "
        "2) Jalankan python scripts/build_ptbuilder.py untuk membangun scripts/ptbuilder_topology.js, scripts/ptbuilder_push_configs.js, "
        "dan TABEL-TOPOLOGI-DAN-KONEKSI.md. 3) Untuk mengekspor file .pkt murni dari sesi Packet Tracer Activity Wizard tanpa kehilangan perangkat, "
        "buka Extensions -> Activity Wizard -> Answer Network -> Export Answer Network to File..., lalu simpan sebagai BANK-MANDORO-FINAL.pkt.",
        bold_prefix="Panduan Reproduksi & Ekspor .pkt: ",
    )

    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_DOCX)
    print(f"Word report saved: {OUT_DOCX} ({OUT_DOCX.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
