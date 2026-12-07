#!/usr/bin/env python3
"""Generate comprehensive 16-slide widescreen PowerPoint deck (Presentasi-BANK-MANDORO.pptx)."""

from __future__ import annotations

import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT_DIR = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT_DIR / "data" / "topology_snapshot.json"
BRANCHES_PATH = ROOT_DIR / "data" / "branches.json"
ASSETS_DIR = ROOT_DIR / "LUARAN-DOSEN" / "assets"
OUT_PPTX = ROOT_DIR / "LUARAN-DOSEN" / "Presentasi-BANK-MANDORO.pptx"

NAVY = RGBColor(0x0B, 0x25, 0x45)
BLUE = RGBColor(0x13, 0x40, 0x74)
TEAL = RGBColor(0x0F, 0x76, 0x6E)
GOLD = RGBColor(0xD9, 0x77, 0x06)
RED = RGBColor(0xB9, 0x1C, 0x1C)
PURPLE = RGBColor(0x6D, 0x28, 0xD9)
SLATE = RGBColor(0x47, 0x55, 0x69)
DARK = RGBColor(0x0F, 0x17, 0x2A)
BG = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)

TOTAL_SLIDES = 16


def _add_bg(slide, color=BG) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_header(slide, title: str, subtitle: str, page_num: int) -> None:
    _add_bg(slide, BG)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.05))
    accent.fill.solid()
    accent.fill.fore_color.rgb = GOLD
    accent.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.1), Inches(12.2), Inches(0.8))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title
    r1.font.name = "Calibri"
    r1.font.size = Pt(21)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    r2 = p2.add_run()
    r2.text = subtitle
    r2.font.name = "Calibri"
    r2.font.size = Pt(11.2)
    r2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.13), Inches(12.23), Inches(0.3))
    ftf = ft.text_frame
    ftf.margin_top = ftf.margin_bottom = ftf.margin_left = ftf.margin_right = 0
    fp = ftf.paragraphs[0]
    fp.alignment = PP_ALIGN.RIGHT
    fr = fp.add_run()
    fr.text = f"Proyek Final Jaringan Komputer 2 · FHRP Concepts — BANK MANDORO   |   {page_num} / {TOTAL_SLIDES}"
    fr.font.name = "Calibri"
    fr.font.size = Pt(9.5)
    fr.font.color.rgb = SLATE


def _add_card(slide, x: float, y: float, w: float, h: float, title: str, lines: list[str], accent=BLUE, title_size=13.0, body_size=10.3) -> None:
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    box.adjustments[0] = 0.04
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = BORDER
    box.line.width = Pt(1.0)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.07))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    strip.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.16), Inches(y + 0.13), Inches(w - 0.32), Inches(h - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(4)
    r0 = p0.add_run()
    r0.text = title
    r0.font.name = "Calibri"
    r0.font.size = Pt(title_size)
    r0.font.bold = True
    r0.font.color.rgb = accent

    for ln in lines:
        p = tf.add_paragraph()
        p.space_after = Pt(2.8)
        r = p.add_run()
        r.text = ln
        r.font.name = "Calibri"
        r.font.size = Pt(body_size)
        r.font.color.rgb = DARK


def _add_kpi(slide, x: float, y: float, w: float, h: float, value: str, label: str, accent=BLUE) -> None:
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    box.adjustments[0] = 0.08
    box.fill.solid()
    box.fill.fore_color.rgb = accent
    box.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.1), Inches(y + 0.08), Inches(w - 0.2), Inches(h - 0.16))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = value
    r1.font.name = "Calibri"
    r1.font.size = Pt(21)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = label
    r2.font.name = "Calibri"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)


def _add_table(slide, x: float, y: float, w: float, h: float, headers: list[str], rows: list[list[str]], col_widths: list[float], font_pt=9.8) -> None:
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    table = tbl_shape.table
    for j, cw in enumerate(col_widths):
        table.columns[j].width = Inches(cw)

    for j, h_text in enumerate(headers):
        cell = table.cell(0, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = "Calibri"
        r.font.size = Pt(font_pt)
        r.font.bold = True
        r.font.color.rgb = WHITE

    for i, rdata in enumerate(rows):
        bg_col = RGBColor(0xF1, 0xF5, 0xF9) if i % 2 == 1 else WHITE
        for j, val in enumerate(rdata):
            cell = table.cell(i + 1, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_col
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = "Calibri"
            r.font.size = Pt(font_pt)
            r.font.color.rgb = DARK
            if j == 0:
                r.font.bold = True


def _notes(slide, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text


def main() -> int:
    snap = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    branches = json.loads(BRANCHES_PATH.read_text(encoding="utf-8"))["branches"]
    dev_count = len(snap["devices"])
    link_count = len(snap["links"])

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: COVER ---
    s1 = prs.slides.add_slide(blank)
    _add_bg(s1, NAVY)
    band = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5.35), Inches(13.333), Inches(0.08))
    band.fill.solid()
    band.fill.fore_color.rgb = GOLD
    band.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.9), Inches(1.05), Inches(11.5), Inches(4.1))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.space_after = Pt(14)
    r0 = p0.add_run()
    r0.text = "PROYEK AKHIR JARINGAN KOMPUTER 2 · FHRP CONCEPTS"
    r0.font.name = "Calibri"
    r0.font.size = Pt(14)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0x5E, 0xEA, 0xD4)

    p1 = tf.add_paragraph()
    p1.space_after = Pt(14)
    r1 = p1.add_run()
    r1.text = "INFRASTRUKTUR JARINGAN ENTERPRISE\n“BANK MANDORO”"
    r1.font.name = "Calibri"
    r1.font.size = Pt(36)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    r2 = p2.add_run()
    r2.text = (
        "Bedah Lengkap Kantor Pusat Yogyakarta (Data Center, Core L3, ASA DMZ, VoIP CME, WLC)\n"
        "Hingga 5 Kantor Cabang DIY (Sleman, Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta)"
    )
    r2.font.name = "Calibri"
    r2.font.size = Pt(15.5)
    r2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    meta = s1.shapes.add_textbox(Inches(0.9), Inches(5.65), Inches(11.5), Inches(1.4))
    mtf = meta.text_frame
    mtf.word_wrap = True
    mp = mtf.paragraphs[0]
    mr = mp.add_run()
    mr.text = "Penyusun: [Isi Nama / NIM / Kelas]    |    Dosen Pengampu: [Isi Nama Dosen]\n7 Desember 2026 — Yogyakarta   |   Cisco Packet Tracer 8.x"
    mr.font.name = "Calibri"
    mr.font.size = Pt(13)
    mr.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    _notes(s1, "Salam pembuka. Perkenalkan proyek akhir BANK MANDORO: infrastruktur perbankan multi-cabang dari Kantor Pusat Yogyakarta hingga 5 Cabang DIY.")

    # --- SLIDE 2: KONTEKS & 7 SYARAT DOSEN ---
    s2 = prs.slides.add_slide(blank)
    _add_header(s2, "Konteks Proyek & Pemenuhan 7 Syarat Wajib Dosen", "Skala enterprise perbankan realistis dengan seluruh perangkat operasional dan redundansi berlapis", 2)
    _add_kpi(s2, 0.55, 1.22, 2.3, 1.0, str(dev_count), "Total Device BM-*", NAVY)
    _add_kpi(s2, 3.03, 1.22, 2.3, 1.0, f"{link_count} + 12", "Kabel + Link WiFi", BLUE)
    _add_kpi(s2, 5.51, 1.22, 2.3, 1.0, "18 + Native", "Segmentasi VLAN", TEAL)
    _add_kpi(s2, 7.99, 1.22, 2.3, 1.0, "39 File", "Config IOS & ASA", GOLD)
    _add_kpi(s2, 10.47, 1.22, 2.3, 1.0, "0 Logic Diff", "20/20 Branch Diff-Check", RGBColor(0x15, 0x80, 0x3D))

    _add_table(
        s2,
        0.55,
        2.44,
        12.22,
        4.45,
        ["No", "Syarat Wajib Dosen", "Implementasi BANK MANDORO", "Verifikasi"],
        [
            ["1", "VLAN per Departemen + Inter-VLAN", "18 VLAN aktif + Native 99; routing SVI pada CORE1/2 (Pusat) & DIST1/2 (5 Cabang)", "Lulus (Pusat + 5 Cabang)"],
            ["2", "Redundansi L2: Rapid-PVST + LACP", "rapid-pvst (Root 4096/8192), portfast + bpduguard, EtherChannel Po1 LACP active", "Lulus (Po1 SU & Root 4106)"],
            ["3", "Redundansi Gateway: HSRP (FHRP)", "HSRP v2 preempt (.1 VIP, .2 Active Pri 110, .3 Standby Pri 100) di semua SVI + Edge", "Lulus (Failover & Preempt)"],
            ["4", "Keamanan LAN: Port-Sec, Snooping, DAI", "Max 2 sticky restrict, DHCP Snooping + DAI (trust di Gi0/1-2), unused port shutdown", "Lulus (Secure-up, 0 viol)"],
            ["5", "DHCP + Akses Manajemen SSH", "DHCP Server Pusat (.100.10) + DHCP lokal Router Cabang (Opt 150) + SSH v2 ACL 99", "Lulus (IT/NOC OK, Teller deny)"],
            ["6", "Skema IP Terdokumentasi Mekanis", "10.<N>.<VLAN>.0/24 + WAN /30 dari 10.255.<N>.0; generator Python 0 logic diff", "Lulus (20/20 PASS)"],
            ["7", "Output Lengkap", "Arsip PT rapi + Laporan DOCX/PDF + Tabel Koneksi + PPTX 16 slide + Naskah Demo", "Siap Dikumpulkan"],
        ],
        [0.55, 3.2, 6.27, 2.2],
        font_pt=10.2,
    )
    _notes(s2, "Jelaskan 5 KPI proyek lalu garis bawahi bahwa ke-7 syarat wajib dosen telah terimplementasi dan teruji live.")

    # --- SLIDE 3: JUSTIFIKASI PEMILIHAN PERANGKAT ---
    s3 = prs.slides.add_slide(blank)
    _add_header(s3, "Justifikasi Pemilihan Perangkat (Router, Firewall, Switch, Wireless)", "Setiap model Packet Tracer dipilih berdasarkan kapabilitas port, slot modul, L2/L3, dan keamanan bank", 3)
    _add_table(
        s3,
        0.55,
        1.18,
        12.23,
        5.75,
        ["Perangkat / Model PT", "Unit", "Dipasang di Mana", "Alasan Pemilihan & Kapabilitas Teknis"],
        [
            ["Cisco 2911 + HWIC-2T", "9", "PUSAT-R1/R2 (3x HWIC), 5 Branch R1 (1x), ISP-RTR, INTERBANK", "3 port Gigabit (ISP/LAN/Transit) + hingga 3 slot HWIC-2T (6 serial di Pusat untuk 5 cabang + Interbank). Mendukung OSPF, NAT, HSRP, & IOS DHCP Server lokal."],
            ["Cisco 2811 ISR", "1", "BM-PUSAT-CME1 (10.0.60.10)", "Satu-satunya router di PT 8.x dengan fitur lengkap Call Manager Express (telephony-service) untuk registrasi 13 IP Phone 7960 via WAN & Option 150."],
            ["Cisco ASA 5506-X", "1", "BM-PUSAT-ASA1", "8 port Gigabit L3 independen dengan 3 zona keamanan sejati (inside 100, dmz 50, outside 0), Stateful Inspection, Static NAT DMZ, & ACL ketat."],
            ["Cisco 3560-24PS (L3)", "12", "CORE1/2 (Pusat) & DIST1/2 (5 Cabang)", "Switch Layer 3 wire-speed untuk SVI Inter-VLAN Routing, HSRP v2 preempt, Rapid-PVST Root, LACP Po1, Extended ACL per VLAN, & DHCP Relay."],
            ["Cisco 2960-24TT (L2)", "17", "6 Switch Pusat, SW-IB, 10 Switch Cabang (SW-FO/BO)", "24 port akses + 2 Gigabit uplink dual-homing ke 2 switch L3. Mendukung Voice VLAN 60, Port Security (max 2 sticky), DHCP Snooping, DAI, PortFast + BPDU Guard."],
            ["WLC-2504 & AP-PT", "1 + 6", "WLC1 (Pusat) + AP1 (Rapat) + 5 AP-GUEST", "WLC mengelola WiFi Korporat; AP-GUEST cabang mengisolasi tamu di VLAN 80 dengan MAC Allow-List per laptop cabang."],
            ["7960 & Endpoint Bank", "13 + 120", "Phone, Server-PT (16), PC, Printer, IoT", "7960 (+ Power Adapter) untuk VoIP; Server-PT untuk DC/DMZ/NVR; PC/Printer/WiredEndDevice untuk Teller, CS, ATM/CDM, Antrean, TV, CCTV, RFID Vault, Alarm, Panic."],
        ],
        [2.35, 0.85, 2.95, 6.08],
        font_pt=9.4,
    )
    _notes(s3, "Slide kunci bila dosen bertanya 'Kenapa pilih model ini?': tekankan slot 3x HWIC-2T pada 2911, CME pada 2811, 3-zona pada ASA 5506-X, dan L3 SVI/HSRP pada 3560 vs port access security pada 2960.")

    # --- SLIDE 4: ARSITEKTUR TOPOLOGI ---
    s4 = prs.slides.add_slide(blank)
    _add_header(s4, "Arsitektur Topologi End-to-End BANK MANDORO", "Desain hierarkis: Eksternal -> Edge/ASA DMZ -> Core Redundan -> Dual-WAN OSPF -> 5 Cabang DIY", 4)
    s4.shapes.add_picture(str(ASSETS_DIR / "diagram_topologi_arsitektur.png"), Inches(0.55), Inches(1.18), width=Inches(10.0))
    _add_card(
        s4,
        10.75,
        1.25,
        2.05,
        5.65,
        "Ringkasan Zona",
        [
            "• Eksternal (8): ISP1/2, Nasabah, BI-FAST, CardNet, ATMB.",
            "• Pusat (46): R1/R2, ASA1 DMZ, CORE1/2, CME1, WLC1, 6 Switch, 9 Server, CCTV/Vault.",
            "• 5 Cabang (5x27): R1 + DIST1/2 + SW-FO/BO, ATM/CDM, VoIP, CCTV, Guest WiFi.",
        ],
        accent=TEAL,
        title_size=12.5,
        body_size=10.2,
    )
    _notes(s4, "Tunjukkan gambaran makro dari zona Eksternal di atas, Kantor Pusat di tengah, dan 5 Cabang terhubung lewat Dual-WAN R1/R2.")

    # --- SLIDE 5: PETA TOPOLOGI LIVE PT RAPI (7 KOTAK WARNA) ---
    s5 = prs.slides.add_slide(blank)
    _add_header(s5, "Peta Topologi Live Packet Tracer Rapi — 7 Kotak Warna", "189 Device & 216 Kabel ditata dalam 7 blok warna dengan 0 tumpukan dan jalur terstruktur", 5)
    s5.shapes.add_picture(str(ASSETS_DIR / "diagram_topologi_live_pt.png"), Inches(1.65), Inches(1.12), height=Inches(5.95))
    _notes(s5, "Gambar ini diplot langsung dari koordinat terakhir file Packet Tracer yang baru dirapikan (data/topology_snapshot.json).")

    # --- SLIDE 6: BEDAH DETAIL KANTOR PUSAT & ZONA EKSTERNAL ---
    s6 = prs.slides.add_slide(blank)
    _add_header(s6, "Bedah Detail Kantor Pusat (46 Device) & Zona Eksternal (8 Device)", "Susunan top-down di Pusat (Edge/ASA/DMZ -> Core -> Access -> End Device) + Server Farm di kanan", 6)
    _add_card(
        s6,
        0.55,
        1.18,
        5.95,
        1.75,
        "Zona Eksternal — 8 Device (Atas Tengah)",
        [
            "• Sisi Kiri (Internet): BM-EXT-NASABAH (192.0.2.10) -> BM-EXT-ISP-RTR (ISP1 203.0.113.0/30 & ISP2 198.51.100.0/30).",
            "• Sisi Kanan (Interbank): BM-EXT-INTERBANK (WAN 10.255.100.0/30 & .4/30) -> SW-IB -> SRV-BIFAST (172.16.100.10), Cloud BI-FAST, CardNet, ATM Bersama.",
        ],
        accent=SLATE,
        title_size=12.5,
        body_size=9.8,
    )
    _add_card(
        s6,
        6.83,
        1.18,
        5.95,
        1.75,
        "Blok Server Farm / Data Center — 11 Device (Sisi Kanan Pusat)",
        [
            "• Distribusi: BM-PUSAT-SW-SRV (2960 dual-uplink ke CORE1/2), CME1 (10.0.60.10), WLC1 (10.0.90.20).",
            "• 8 Server VLAN 100: DHCPDNS (.10), CORE (.20), DB (.21), ATMSW (.30), MAIL (.31), FILE (.32), SYSLOG (.33), BACKUP (.34).",
        ],
        accent=TEAL,
        title_size=12.5,
        body_size=9.8,
    )
    _add_table(
        s6,
        0.55,
        3.1,
        12.23,
        3.82,
        ["Blok Kantor Pusat (35 Dev Lainnya)", "Jumlah", "Perangkat & Endpoint di Dalamnya", "VLAN & Peran"],
        [
            ["1. Edge, ASA, & DMZ", "6 dev", "BM-PUSAT-R1, R2 (2911), SW-EDGE (2960), ASA1 (5506-X), SW-DMZ (2960), SRV-WEB (10.0.150.10)", "HSRP Grp 251 (Outside), ASA 3-Zona, & Web Banking DMZ"],
            ["2. Core Layer", "2 dev", "BM-PUSAT-CORE1 (STP Root 4096, Active .2) & CORE2 (Secondary 8192, Standby .3) + LACP Po1", "Inter-VLAN 16 SVI, HSRP v2, OSPF, Extended ACL"],
            ["3. Operasional (SW-OPS)", "8 dev", "SW-OPS + PC-TELLER1/2, PC-CS1/2, PH-CS1 (7960), PRT-TELLER1, PRT-CS1", "VLAN 10 Teller, 20 CS, 60 VoIP, 70 Printer"],
            ["4. Korporat (SW-CORP)", "10 dev", "SW-CORP + PC-DIREKSI, KREDIT1, KEU1, HRD1, PH-DIREKSI, PRT-DIREKSI, PH-RAPAT, AP1, LAP-RAPAT", "VLAN 30, 60, 70, 80 WiFi Rapat, 110, 130, 140"],
            ["5. IT/NOC & Security (SW-ITSEC)", "9 dev", "SW-ITSEC + PC-IT1/2, NVR1 (10.0.50.10), CAM1/2, RFID1, ALARM1, PANIC1", "VLAN 120 Admin SSH & VLAN 50/160 Security Fisik"],
        ],
        [2.75, 0.85, 5.55, 3.08],
        font_pt=9.6,
    )
    _notes(s6, "Jelaskan anatomi 46 perangkat di Kantor Pusat dan bagaimana Server Farm dipisah rapi di blok kanan sementara akses dikelompokkan per peran.")

    # --- SLIDE 7: BEDAH DETAIL ISI TIAP CABANG (27 DEVICE) ---
    s7 = prs.slides.add_slide(blank)
    _add_header(s7, "Bedah Detail Isi Tiap Kantor Cabang (27 Device Seragam × 5 Cabang)", "Struktur grid identik di Sleman (10.1), Bantul (10.2), Gunungkidul (10.3), Kulon Progo (10.4), & Kota YK (10.5)", 7)
    _add_card(
        s7,
        0.55,
        1.18,
        12.23,
        1.28,
        "Lapisan Atas Cabang (3 Device Inti — Sama di Ke-5 Cabang)",
        [
            "• BM-<CAB>-R1 (2911 + 1x HWIC-2T): Dual-WAN OSPF ke PUSAT-R1 (Se0/0/0 cost 10) & PUSAT-R2 (Se0/0/1 cost 100) + IOS DHCP Server lokal (Option 150 -> 10.0.60.10).",
            "• BM-<CAB>-DIST1 & DIST2 (3560-24PS sejajar + LACP Po1): 10 SVI VLAN (10..90), HSRP v2 (.1 VIP, .2 Active, .3 Standby), STP Root 4096/8192, Extended ACL.",
        ],
        accent=NAVY,
        title_size=12.5,
        body_size=9.9,
    )
    _add_card(
        s7,
        0.55,
        2.62,
        5.95,
        4.3,
        "Sisi Kiri — Front Office / SW-FO (1 + 11 Device)",
        [
            "• BM-<CAB>-SW-FO (2960): uplink ganda Gi0/1-2 ke DIST1/DIST2.",
            "• Baris 1 (Grid 125x88 px): PC-TELLER1 (VLAN 10), PC-CS1 (VLAN 20), PH-CS1 (7960 VoIP 60), PRT-STRUK1 (VLAN 70).",
            "• Baris 2: PRT-CS1 (VLAN 70), ANTREAN1 & TV1 (VLAN 20), AP-GUEST (VLAN 80, MAC Allow-List).",
            "• Baris 3: ATM1 & CDM1 (VLAN 85 — hanya diizinkan ACL ke Server ATM Switch 10.0.100.30) + LAP-GUEST (Wireless0, hanya ke DMZ Web).",
        ],
        accent=TEAL,
        title_size=13.0,
        body_size=10.0,
    )
    _add_card(
        s7,
        6.83,
        2.62,
        5.95,
        2.85,
        "Sisi Kanan — Back Office & Security / SW-BO (1 + 9 Device)",
        [
            "• BM-<CAB>-SW-BO (2960): uplink ganda Gi0/1-2 ke DIST1/DIST2.",
            "• Baris 1: PC-KACAB (VLAN 40), PC-KREDIT1 (VLAN 30), PC-OPS1 (VLAN 10), PRT-BO1 (VLAN 70).",
            "• Baris 2: PH-BO1 (7960 VoIP 60), CAM1 (VLAN 50), NVR1 (Statis 10.<N>.50.10), ALARM1 (VLAN 50).",
            "• Baris 3: PANIC1 (VLAN 50, tombol darurat cabang).",
        ],
        accent=BLUE,
        title_size=13.0,
        body_size=9.9,
    )
    _add_card(
        s7,
        6.83,
        5.62,
        5.95,
        1.3,
        "Blok Terpisah VAULT / Brankas (2 Device — Tanpa WiFi)",
        [
            "• BM-<CAB>-VAULT-CAM & VAULT-RFID (VLAN 50 di SW-BO): dikelompokkan khusus dengan border merah putus-putus, tanpa akses WiFi/server inti.",
        ],
        accent=RED,
        title_size=12.5,
        body_size=9.8,
    )
    _notes(s7, "Slide ini merinci setiap peran dari 27 perangkat di tiap cabang agar dosen melihat mengapa topologi disebut realistis seperti bank sungguhan.")

    # --- SLIDE 8: ALUR TRANSAKSI END-TO-END ---
    s8 = prs.slides.add_slide(blank)
    _add_header(s8, "Alur Paket & Transaksi End-to-End (Pusat <-> Cabang <-> Eksternal)", "Bagaimana trafik operasional, ATM, nasabah internet, dan telepon VoIP berjalan melintasi jaringan", 8)
    _add_card(
        s8,
        0.55,
        1.25,
        5.95,
        2.7,
        "1. Teller / CS Cabang -> Core Banking Pusat",
        [
            "• PC-TELLER1 (10.<N>.10.x) -> SW-FO (Port-Sec + DAI check).",
            "• Menuju Gateway VIP HSRP (.1) di DIST1 Active -> R1.",
            "• Melewati WAN Utama Se0/0/0 (OSPF cost 10) -> PUSAT-R1.",
            "• CORE1 -> SW-SRV -> BM-PUSAT-SRV-CORE (10.0.100.20).",
        ],
        accent=BLUE,
        title_size=13.0,
        body_size=10.3,
    )
    _add_card(
        s8,
        6.83,
        1.25,
        5.95,
        2.7,
        "2. ATM / CDM Cabang -> ATM Switch -> BI-FAST",
        [
            "• ATM1 (10.<N>.85.x) masuk ke SVI VLAN 85 dengan ACL-VLAN85-ATM.",
            "• ACL hanya mengizinkan ke 10.0.100.30 (akses ke .100.20 diblokir!).",
            "• Dari SRV-ATMSW diteruskan ke R1 Se0/2/1 -> BM-EXT-INTERBANK.",
            "• Mencapai jaringan eksternal BI-FAST / CardNet (172.16.100.10).",
        ],
        accent=TEAL,
        title_size=13.0,
        body_size=10.3,
    )
    _add_card(
        s8,
        0.55,
        4.15,
        5.95,
        2.7,
        "3. Nasabah Internet & Tamu WiFi -> Web DMZ",
        [
            "• Publik (192.0.2.10) membuka http://203.0.113.10 -> NAT di R1.",
            "• ASA Outside (OUTSIDE-IN permit TCP 80/443 saja) -> Static NAT ke 10.0.150.10.",
            "• Tamu WiFi Cabang (VLAN 80) juga hanya boleh DNS & HTTP/HTTPS DMZ 10.0.150.10.",
            "• Ping/akses ke Core Server 10.0.100.20 diblokir baik dari luar maupun Guest.",
        ],
        accent=RED,
        title_size=13.0,
        body_size=10.3,
    )
    _add_card(
        s8,
        6.83,
        4.15,
        5.95,
        2.7,
        "4. Registrasi & Panggilan VoIP Cabang (CME)",
        [
            "• IP Phone 7960 terpasang di switchport voice vlan 60.",
            "• Mendapat IP DHCP lokal dari Router Cabang + Option 150 = 10.0.60.10.",
            "• Mengirim paket SCCP melintasi WAN menuju BM-PUSAT-CME1.",
            "• Terverifikasi 13/13 IP Phone (1001–1501) REGISTERED & siap dial antar cabang.",
        ],
        accent=GOLD,
        title_size=13.0,
        body_size=10.3,
    )
    _notes(s8, "Jelaskan 4 alur paket nyata ini untuk memperlihatkan bahwa setiap subnet, VLAN, ACL, NAT, dan WAN bekerja sebagai satu sistem terpadu.")

    # --- SLIDE 9: SKEMA IP & 18 VLAN + ATURAN MEKANIS ---
    s9 = prs.slides.add_slide(blank)
    _add_header(s9, "Skema Alamat IP, 18 VLAN, & Aturan Penurunan Mekanis", "Desain konsisten agar seluruh cabang dapat digandakan secara otomatis tanpa perubahan logika", 9)
    _add_card(
        s9,
        0.55,
        1.22,
        5.55,
        2.5,
        "Formula Penurunan Mekanis Cabang ke-N",
        [
            "• Blok Lokasi (/16): 10.<N>.0.0/16  (N=0 Pusat, 1 SLM, 2 BTL, 3 GK, 4 KP, 5 YK)",
            "• Subnet VLAN (/24): 10.<N>.<VLAN>.0/24  |  DHCP Start: .50",
            "• Gateway HSRP v2: .1 VIP  |  .2 Active (Pri 110)  |  .3 Standby (Pri 100)",
            "• WAN Utama (R1): 10.255.<N>.0/30 (cost 10) | Backup (R2): .4/30 (cost 100)",
        ],
        accent=NAVY,
        title_size=13,
        body_size=10.4,
    )
    _add_card(
        s9,
        6.3,
        1.22,
        6.48,
        2.5,
        "VLAN Cabang (11) & Tambahan Pusat (8)",
        [
            "• Cabang + Pusat: 10 Teller | 20 CS | 30 Kredit | 50 CCTV | 60 VoIP | 70 Printer | 80 Guest | 85 ATM/CDM | 90 Mgmt | 99 Native",
            "• Khusus Cabang: 40 Kepala Cabang (KACAB)",
            "• Khusus Pusat: 100 Server Data Center | 110 Direksi | 120 IT/NOC | 130 Keuangan | 140 HRD | 150 DMZ Web | 160 RFID/Alarm | 250 Transit ASA",
        ],
        accent=TEAL,
        title_size=13,
        body_size=10.4,
    )
    _add_table(
        s9,
        0.55,
        3.92,
        12.23,
        2.95,
        ["Lokasi", "Oktet", "Blok LAN", "WAN Utama (R1, Cost 10)", "WAN Backup (R2, Cost 100)", "Port Pusat"],
        [
            ["Kantor Pusat", "N=0", "10.0.0.0/16", "Transit 10.255.0.0/30 (R1)", "Transit 10.255.0.4/30 (R2)", "Gi0/1 <-> Gi0/2"],
            *[[f"{b['branch_name']} ({b['branch_code']})", f"N={b['net_octet']}", f"10.{b['net_octet']}.0.0/16", f"{b['wan_primary_net']}/30 ({b['wan_primary_ip']})", f"{b['wan_backup_net']}/30 ({b['wan_backup_ip']})", b["pusat_r1_port"]] for b in branches],
        ],
        [2.2, 0.9, 1.75, 2.65, 2.65, 2.08],
        font_pt=10.0,
    )
    _notes(s9, "Tekankan aturan oktet-2 sebagai nomor lokasi dan blok WAN /30 berurutan sehingga siap diduplikasi oleh skrip Python.")

    # --- SLIDE 10: FHRP HSRP v2 + RAPID-PVST + LACP ---
    s10 = prs.slides.add_slide(blank)
    _add_header(s10, "Konsep FHRP (HSRP v2), Rapid-PVST, & EtherChannel LACP", "Menghilangkan single point of failure pada L2 trunking maupun Default Gateway L3", 10)
    s10.shapes.add_picture(str(ASSETS_DIR / "diagram_fhrp_failover.png"), Inches(0.55), Inches(1.2), width=Inches(12.22))
    _notes(s10, "Inti materi FHRP Concepts: HSRP v2 Active .2 (Priority 110 + preempt), Standby .3 (Priority 100), VIP .1, berpasangan dengan Rapid-PVST dan LACP Po1.")

    # --- SLIDE 11: DUAL-WAN OSPF & BUKTI UJI FAILOVER ---
    s11 = prs.slides.add_slide(blank)
    _add_header(s11, "Routing Dual-WAN OSPF Area 0 & Hasil Simulasi Failover Live", "Jalur simetris (E1 metric 10 vs 50 di Pusat, WAN cost 10 vs 100) dengan konvergensi otomatis", 11)
    _add_card(
        s11,
        0.55,
        1.28,
        3.9,
        5.55,
        "1. Failover Core Pusat (HSRP)",
        [
            "• Skenario: Matikan daya BM-PUSAT-CORE1.",
            "• Dampak: BM-PUSAT-CORE2 mengambil alih status Active untuk seluruh 16 SVI.",
            "• Hasil Uji: PC-TELLER1 tetap dapat ping Core Banking 10.0.100.20.",
            "• Pemulihan: Saat CORE1 menyala lagi, HSRP preempt mengembalikan status Active ke CORE1.",
        ],
        accent=NAVY,
        title_size=14,
        body_size=11.0,
    )
    _add_card(
        s11,
        4.72,
        1.28,
        3.9,
        5.55,
        "2. Failover WAN Cabang (OSPF)",
        [
            "• Skenario: Shutdown Serial0/0/0 (WAN Utama) pada BM-SLM-R1.",
            "• Dampak: Rute ke 10.0.100.0/24 berpindah otomatis ke Serial0/0/1 (10.255.1.5, metric 102).",
            "• Hasil Uji: Ping BM-SLM-PC-TELLER1 -> 10.0.100.20 sukses 4/4 (avg 39 ms).",
            "• Pemulihan: no shutdown mengembalikan rute ke Se0/0/0 (metric 12).",
        ],
        accent=TEAL,
        title_size=14,
        body_size=11.0,
    )
    _add_card(
        s11,
        8.89,
        1.28,
        3.9,
        5.55,
        "3. Failover L3 Distribusi Cabang",
        [
            "• Skenario: Matikan daya BM-SLM-DIST1.",
            "• Dampak: BM-SLM-DIST2 langsung Active untuk semua 10 SVI dan menjadi STP Root sementara.",
            "• Hasil Uji: Ping PC-TELLER1 -> 10.0.100.20 tetap sukses 3/4 (avg 21 ms).",
            "• Pemulihan: DIST1 menyala -> preempt Active, Po1(SU), OSPF FULL, ping 4/4 (avg 93 ms).",
        ],
        accent=GOLD,
        title_size=14,
        body_size=11.0,
    )
    _notes(s11, "Semua 3 simulasi failover telah diuji langsung dan hasilnya konsisten dengan desain.")

    # --- SLIDE 12: KEAMANAN BERLAPIS ---
    s12 = prs.slides.add_slide(blank)
    _add_header(s12, "Keamanan Berlapis: LAN Security, ACL Zona, & Firewall ASA DMZ", "Pertahanan berlapis dari port access switch hingga perimeter firewall bank", 12)
    _add_card(
        s12,
        0.55,
        1.28,
        5.95,
        2.7,
        "Keamanan Switch Akses & Manajemen (Layer 2 + VTY)",
        [
            "• Port Security: maximum 2, mac-address sticky, violation restrict.",
            "• DHCP Snooping + Dynamic ARP Inspection (DAI): trust hanya di Gi0/1–Gi0/2.",
            "• Rapid-PVST PortFast + BPDU Guard di port akses; port tak terpakai shutdown.",
            "• SSH v2 (RSA 1024, login local) + ACL 99 (hanya IT/NOC & VLAN 90 Mgmt).",
        ],
        accent=NAVY,
        title_size=13.5,
        body_size=10.5,
    )
    _add_card(
        s12,
        6.83,
        1.28,
        5.95,
        2.7,
        "Firewall Cisco ASA 5506-X & Zona DMZ",
        [
            "• Zona: inside (sec 100), dmz (sec 50, 10.0.150.0/24), outside (sec 0).",
            "• Static NAT DMZ: 10.0.150.10 (SRV-WEB) <-> 10.0.252.10 -> publik 203.0.113.10.",
            "• OUTSIDE-IN: hanya mengizinkan TCP 80/443 ke Web DMZ; ping ke 10.0.100.20 diblokir.",
            "• DMZ-IN: mencegah server DMZ menginisiasi koneksi ke jaringan internal Data Center.",
        ],
        accent=RED,
        title_size=13.5,
        body_size=10.5,
    )
    _add_table(
        s12,
        0.55,
        4.2,
        12.23,
        2.65,
        ["ACL / Kebijakan", "Tujuan Diizinkan", "Tujuan Diblokir (Teruji Unreachable)", "Hasil Uji Live"],
        [
            ["ACL-VLAN20-CS", "Core Banking (.100.20), DNS (.100.10), Printer (VLAN 70)", "Direksi (.110), Keuangan (.130), IT (.120), SRV-DB (.100.21)", "Lulus (Pusat + 5 Cabang)"],
            ["ACL-VLAN85-ATM", "Hanya Server ATM Switch (10.0.100.30)", "Core Banking (.100.20), LAN User, & Server Lain", "Lulus (Pusat + 5 Cabang)"],
            ["ACL-VLAN50-CCTV / 70-PRT", "Sesama VLAN CCTV (NVR) / LAN lokal", "Seluruh Server Inti Data Center (10.0.100.0/24)", "Lulus (0/4 Unreachable)"],
            ["ACL-VLAN80-GUEST", "DNS (.100.10) & HTTP/HTTPS DMZ Web (10.0.150.10)", "Seluruh Jaringan Internal Bank (10.0.0.0/8)", "Lulus (HTTP OK, Ping Deny)"],
        ],
        [2.5, 4.1, 3.7, 1.93],
        font_pt=9.8,
    )
    _notes(s12, "Bahas mekanisme DAI+Snooping+Port-Sec, lalu tunjukkan hasil test ACL dan ASA.")

    # --- SLIDE 13: LAYANAN ENTERPRISE (DHCP, DNS, VOIP) ---
    s13 = prs.slides.add_slide(blank)
    _add_header(s13, "Layanan Enterprise: DHCP, DNS, Data Center, & VoIP Terpusat (CME)", "Otomatisasi IP klien dan layanan suara terpusat antar kantor cabang melalui WAN", 13)
    _add_card(
        s13,
        0.55,
        1.28,
        5.95,
        5.55,
        "DHCP Hierarkis, DNS, & 8 Server Data Center",
        [
            "• Kantor Pusat (BM-PUSAT-SRV-DHCPDNS 10.0.100.10):",
            "  - Melayani 12 DHCP pool Pusat via ip helper-address pada SVI CORE1/2.",
            "  - DNS A Records aktif untuk core, db, ebanking, atmsw, mail, file, syslog, dns (.bankmandoro.co.id).",
            "• Kantor Cabang (IOS DHCP Server di masing-masing BM-*-R1):",
            "  - Excluded .1–.49 agar VIP/HSRP/NVR aman; DHCP pool VLAN 10..85 + Option 150 (10.0.60.10).",
            "  - Terverifikasi 21/21 end-device per cabang mendapat IP sesuai VLAN masing-masing.",
        ],
        accent=BLUE,
        title_size=13.5,
        body_size=10.6,
    )
    _add_card(
        s13,
        6.83,
        1.28,
        5.95,
        5.55,
        "VoIP Call Manager Express (BM-PUSAT-CME1)",
        [
            "• Router CME Pusat (2811) di 10.0.60.10 dengan telephony-service max-ephones 24.",
            "• Switch cabang & Pusat memasang switchport voice vlan 60 + power adapter pada 13 unit IP Phone 7960.",
            "• Registrasi otomatis via WAN dengan DHCP Option 150 -> 10.0.60.10.",
            "• Hasil Verifikasi BM-PUSAT-CME1#show ephone:",
            "  - 13/13 IP Phone (ephone-1..13, DN 1001–1501) berstatus REGISTERED.",
            "  - Mencakup 3 unit Pusat + masing-masing 2 unit di SLM, BTL, GK, KP, dan YK.",
        ],
        accent=TEAL,
        title_size=13.5,
        body_size=10.6,
    )
    _notes(s13, "Soroti bahwa DHCP cabang lokal tetap berjalan bila WAN putus sementara, sedangkan CME terpusat melayani seluruh 13 telepon.")

    # --- SLIDE 14: AUTOMASI PYTHON & PTBUILDER JS ---
    s14 = prs.slides.add_slide(blank)
    _add_header(s14, "Automasi Template Cabang (0 Logic Diff) & PTBuilder JS", "Pengembangan cepat, bebas human-error, dan dapat direproduksi otomatis di Packet Tracer", 14)
    _add_card(
        s14,
        0.55,
        1.28,
        5.95,
        5.55,
        "1. Template Engine Cabang (generate_branches.py)",
        [
            "• Sumber data tunggal: data/branches.json + 5 template terparameterisasi (templates/BM-BRANCH-*.tmpl).",
            "• Menghasilkan 25 file config cabang (SLM, BTL, GK, KP, YK) tanpa edit manual.",
            "• Pengujian --diff-check:",
            "  - SLM 5/5 role identik per byte dengan baseline lulus uji Tahap 3.",
            "  - BTL, GK, KP, YK (20 perbandingan): 0 logic diff -> PASS 100%.",
        ],
        accent=TEAL,
        title_size=13.5,
        body_size=10.6,
    )
    _add_card(
        s14,
        6.83,
        1.28,
        5.95,
        5.55,
        "2. Script Reproduksi PT & Tata Letak (build_ptbuilder.py)",
        [
            "• Snapshot JSON live (data/topology_snapshot.json) + koordinat tata letak 7 kotak (data/layout_plan.json).",
            "• Menghasilkan 2 skrip JS siap pakai:",
            "  1) scripts/ptbuilder_topology.js — menaruh 189 device, modul HWIC-2T/Power/WiFi, 216 kabel, IP statik & DHCP.",
            "  2) scripts/ptbuilder_push_configs.js — push 39 file konfigurasi CLI + write memory.",
            "• Serta TABEL-TOPOLOGI-DAN-KONEKSI.md dan gambar latar bg-kotak-bank-mandoro.png.",
        ],
        accent=NAVY,
        title_size=13.5,
        body_size=10.6,
    )
    _notes(s14, "Jelaskan bagaimana otomasi Python menjamin konsistensi 5 cabang tanpa copy-paste manual.")

    # --- SLIDE 15: REKAP PENGUJIAN 5 CABANG & VERIFIKASI PASCA-PERAPIAN ---
    s15 = prs.slides.add_slide(blank)
    _add_header(s15, "Rekap Uji 5 Cabang, Lintas Cabang, & Verifikasi Pasca-Perapian", "Seluruh cabang lulus kontrol plane, keamanan, VoIP, lintas cabang, & tetap konek setelah kanvas dirapikan", 15)
    _add_table(
        s15,
        0.55,
        1.2,
        12.23,
        4.15,
        ["Parameter Uji", "SLM (10.1)", "BTL (10.2)", "GK (10.3)", "KP (10.4)", "YK (10.5)"],
        [
            ["LACP Po1, STP Root 4106, 10 SVI HSRP", "Lulus", "Lulus", "Lulus", "Lulus", "Lulus"],
            ["OSPF 4 Neighbor FULL & Rute Pusat", "Metric 12/21", "Metric 12/21", "Metric 12/21", "Metric 12/21", "Metric 12/21"],
            ["DHCP + NVR Statik End-Device", "21/21 Lulus", "21/21 Lulus", "21/21 Lulus", "21/21 Lulus", "21/21 Lulus"],
            ["VoIP CME (show ephone REGISTERED)", "1004, 1101", "1102, 1201", "1202, 1301", "1302, 1402", "1401, 1501"],
            ["ATM -> .100.30 (Permit) vs .20 (Deny)", "4/4 / Unreach", "3/4 / Unreach", "3/4 / Unreach", "3/4 / Unreach", "4/4 / Unreach"],
            ["Guest HTTP DMZ & Ping Core Deny", "HTTP OK / Deny", "HTTP OK / Deny", "HTTP OK / Deny", "HTTP OK / Deny", "HTTP OK / Deny"],
            ["SSH IT/NOC (Permit) vs Teller (Deny)", "DIST1# / Refused", "DIST1# / Refused", "DIST1# / Refused", "DIST1# / Refused", "DIST1# / Refused"],
            ["Ping Pasca-Perapian ke 10.0.100.20", "1/4 (58ms)*", "3/4 (avg 138ms)", "2/4 (avg 389ms)", "3/4 (avg 764ms)", "1/3 (6410ms)"],
        ],
        [3.73, 1.7, 1.7, 1.7, 1.7, 1.7],
        font_pt=9.6,
    )
    _add_card(
        s15,
        0.55,
        5.5,
        12.23,
        1.42,
        "Audit Integritas Tata Letak, Lintas Cabang, & Catatan Jalur",
        [
            "• Audit Sebelum vs Sesudah Perapian: 189 BM-* (197 total PT) & 216 kabel + 12 WiFi tetap sama persis (0 out-of-bounds, 0 overlaps).",
            "• Uji Lintas Cabang: BM-BTL-PC-TELLER1 -> ping 10.5.10.54 (BM-YK-PC-TELLER1) = 4/4 Reply (0% loss, avg 47 ms). *SLM melewati backup R2 karena Se0/0/0 R1 terdeteksi down saat .pka dibuka.",
        ],
        accent=TEAL,
        title_size=12.0,
        body_size=9.8,
    )
    _notes(s15, "Tunjukkan hasil uji fungsional lengkap plus uji ping terbaru setelah kanvas dirapikan.")

    # --- SLIDE 16: SKENARIO DEMO & PENUTUP ---
    s16 = prs.slides.add_slide(blank)
    _add_header(s16, "Skenario Live Demo Dosen (10–15 Menit) & Penutup", "Urutan demonstrasi terstruktur pada topologi live Cisco Packet Tracer", 16)
    _add_table(
        s16,
        0.55,
        1.22,
        12.23,
        4.35,
        ["Tahap", "Fokus Demonstrasi", "Perintah / Aksi di Packet Tracer", "Bukti yang Ditunjukkan"],
        [
            ["1", "L2 Redundancy & FHRP (HSRP)", "CORE1/2 atau SLM-DIST1/2: show etherchannel summary, show spanning-tree vlan 10, show standby brief", "Po1(SU) LACP, Root 4106, Active/Standby VIP .1"],
            ["2", "Failover Gateway FHRP (Live)", "Matikan daya BM-SLM-DIST1 saat PC-TELLER1 ping -t 10.0.100.20 -> hidupkan lagi", "DIST2 ambil alih Active semua SVI, lalu preempt kembali"],
            ["3", "Failover Dual-WAN OSPF", "BM-SLM-R1: shutdown Se0/0/0 -> show ip route 10.0.100.0 -> no shutdown", "Rute pindah otomatis ke 10.255.1.5 (metric 102) & pulih"],
            ["4", "Keamanan LAN & SSH v2", "SW-FO: show port-security & show ip dhcp snooping; tes SSH PC-IT1 vs PC-TELLER1", "Secure-up, snooping binding, IT/NOC masuk / Teller refused"],
            ["5", "ACL Zona & ASA DMZ", "ATM1 -> .100.30 vs .20; LAP-GUEST HTTP 10.0.150.10; EXT-NASABAH -> 203.0.113.10", "Zero-trust ACL + akses portal publik DMZ lewat ASA NAT"],
            ["6", "VoIP, Cross-Branch, & Python", "CME1: show ephone; ping BTL->YK; terminal: generate_branches.py --diff-check", "13/13 Phone REGISTERED, ping 4/4, 0 logic diff"],
        ],
        [0.7, 2.7, 5.1, 3.73],
        font_pt=9.7,
    )
    _add_card(
        s16,
        0.55,
        5.72,
        12.23,
        1.2,
        "Terima Kasih — Siap Tanya Jawab & Live Demo",
        [
            "Seluruh file proyek (arsip PT, Laporan DOCX/PDF, Presentasi 16 Slide, Naskah Demo, 39 Config, & Skrip Python/PTBuilder JS) siap di folder LUARAN-DOSEN.",
        ],
        accent=NAVY,
        title_size=14.0,
        body_size=10.8,
    )
    _notes(s16, "Akhiri dengan mempersilakan dosen memilih tahap demo yang ingin dilihat terlebih dahulu.")

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"PowerPoint presentation saved: {OUT_PPTX} ({OUT_PPTX.stat().st_size} bytes, {len(prs.slides)} slides)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
