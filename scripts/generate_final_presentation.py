# -*- coding: utf-8 -*-
"""
Generator Presentasi Final Proyek Jaringan Komputer — BANK MANDORO (12 Slide Baku)
Rasio 16:9 (13.333 x 7.5 in), Tema Modern Minimalis: Navy (#0F2547), Biru (#1D4E89), Putih, Aksen Cyan (#00B4D8)
Seluruh data 100% konsisten dengan Laporan Final & hasil audit workspace (189 perangkat, 216 kabel + 12 WiFi, 39 config).
Output: LUARAN-DOSEN/Presentasi-Final-BANK-MANDORO.pptx
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = r"C:\Users\Asus\.gemini\antigravity\scratch\bank-mandoro"
ASSETS = os.path.join(BASE, "LUARAN-DOSEN", "assets")
OUT_PPTX = os.path.join(BASE, "LUARAN-DOSEN", "Presentasi-Final-BANK-MANDORO.pptx")

# Palet Warna: Navy, Biru, Putih, Aksen Cyan
NAVY = RGBColor(0x0F, 0x25, 0x47)
NAVY_DARK = RGBColor(0x09, 0x18, 0x30)
BLUE = RGBColor(0x1D, 0x4E, 0x89)
CYAN = RGBColor(0x00, 0xB4, 0xD8)
CYAN_LIGHT = RGBColor(0xE6, 0xF7, 0xFB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BG_LIGHT = RGBColor(0xF5, 0xF8, 0xFC)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xD0, 0xDC, 0xEA)
TEXT_DARK = RGBColor(0x1A, 0x23, 0x32)
TEXT_MUTED = RGBColor(0x52, 0x60, 0x75)
CODE_BG = RGBColor(0x10, 0x1E, 0x33)
CODE_TXT = RGBColor(0xE2, 0xF1, 0xFF)
GREEN = RGBColor(0x12, 0x7A, 0x48)
AMBER = RGBColor(0xB4, 0x69, 0x0E)
AMBER_BG = RGBColor(0xFF, 0xF6, 0xE5)

FONT = "Segoe UI"
FONT_CODE = "Consolas"


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color, border_color=None, border_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    if rounded:
        try:
            shp.adjustments[0] = 0.06
        except Exception:
            pass
    return shp


def add_textbox(slide, left, top, width, height, text, font_size=14, bold=False, italic=False,
                color=TEXT_DARK, align=PP_ALIGN.LEFT, font_name=FONT):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb


def add_bullets(slide, left, top, width, height, items, font_size=13.5, color=TEXT_DARK, space_after=8):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        if isinstance(item, tuple):
            lead, body = item
            r0 = p.add_run()
            r0.text = "▸ "
            r0.font.name = FONT
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = CYAN
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = FONT
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = color
        else:
            r0 = p.add_run()
            r0.text = "▸ "
            r0.font.name = FONT
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = CYAN
            r1 = p.add_run()
            r1.text = item
            r1.font.name = FONT
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = color
    return tb


def add_header_bar(slide, slide_num, title, subtitle):
    set_slide_bg(slide, BG_LIGHT)
    # Top navy bar
    add_rect(slide, 0, 0, 13.333, 1.05, NAVY)
    # Cyan accent strip
    add_rect(slide, 0, 1.05, 13.333, 0.06, CYAN)
    # Title & subtitle
    add_textbox(slide, 0.55, 0.14, 10.8, 0.48, title, font_size=24, bold=True, color=WHITE)
    add_textbox(slide, 0.55, 0.62, 10.8, 0.34, subtitle, font_size=12, color=RGBColor(0xB8, 0xD4, 0xEE))
    # Slide badge
    badge = add_rect(slide, 12.15, 0.25, 0.72, 0.52, BLUE, rounded=True)
    tf = badge.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = f"{slide_num}/12"
    r.font.name = FONT
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = CYAN
    # Footer
    add_textbox(slide, 0.55, 7.14, 9.0, 0.28,
                "BANK MANDORO — Presentasi Final Proyek Jaringan Komputer Enterprise Multi-Cabang",
                font_size=9.5, color=TEXT_MUTED)
    add_textbox(slide, 10.2, 7.14, 2.6, 0.28,
                "Cisco Packet Tracer 8.x", font_size=9.5, color=TEXT_MUTED, align=PP_ALIGN.RIGHT)


def add_card(slide, left, top, width, height, title=None, accent=CYAN):
    add_rect(slide, left, top, width, height, CARD_BG, border_color=BORDER, border_pt=1.0, rounded=True)
    add_rect(slide, left, top, width, 0.07, accent)
    if title:
        add_textbox(slide, left + 0.18, top + 0.14, width - 0.36, 0.38, title,
                    font_size=15, bold=True, color=NAVY)


def add_code_card(slide, left, top, width, height, title, code_text, font_size=10.5):
    add_rect(slide, left, top, width, height, CODE_BG, border_color=BLUE, border_pt=1.0, rounded=True)
    add_rect(slide, left, top, width, 0.36, BLUE)
    add_textbox(slide, left + 0.14, top + 0.05, width - 0.28, 0.28, title,
                font_size=11, bold=True, color=WHITE)
    add_textbox(slide, left + 0.14, top + 0.42, width - 0.28, height - 0.48, code_text.strip(),
                font_size=font_size, color=CODE_TXT, font_name=FONT_CODE)


def add_styled_table(slide, left, top, width, height, headers, rows, col_widths=None, font_size=10.5):
    tbl_shape = slide.shapes.add_table(1 + len(rows), len(headers),
                                       Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    if col_widths:
        for i, w in enumerate(col_widths):
            tbl.columns[i].width = Inches(w)

    # Header
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h
        r.font.name = FONT
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    # Rows
    for r_idx, row_data in enumerate(rows):
        bg = RGBColor(0xF0, 0xF5, 0xFB) if r_idx % 2 == 1 else WHITE
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c_idx)
            text_val = str(val)
            cell.fill.solid()
            if "BELUM DIVERIFIKASI" in text_val:
                cell.fill.fore_color.rgb = AMBER_BG
            else:
                cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = text_val
            r.font.name = FONT
            r.font.size = Pt(font_size)
            if "TERVERIFIKASI" in text_val or "LULUS" in text_val:
                r.font.bold = True
                r.font.color.rgb = GREEN
            elif "BELUM DIVERIFIKASI" in text_val:
                r.font.bold = True
                r.font.color.rgb = AMBER
            else:
                r.font.color.rgb = TEXT_DARK
    return tbl


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: COVER
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1, NAVY)
    # Geometric accents
    add_rect(s1, 0, 0, 0.28, 7.5, CYAN)
    add_rect(s1, 9.5, 0, 3.833, 7.5, NAVY_DARK)
    add_rect(s1, 9.5, 0, 0.06, 7.5, BLUE)

    # Category pill
    pill = add_rect(s1, 0.85, 0.85, 4.9, 0.46, BLUE, rounded=True)
    tf = pill.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "INSTITUSI PERBANKAN ENTERPRISE MULTI-CABANG"
    r.font.name = FONT
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = CYAN

    add_textbox(s1, 0.85, 1.55, 8.3, 1.9,
                "PERANCANGAN, IMPLEMENTASI,\nDAN PENGUJIAN JARINGAN\nBANK MANDORO",
                font_size=36, bold=True, color=WHITE)
    add_textbox(s1, 0.85, 3.65, 8.2, 0.9,
                "1 Kantor Pusat & Data Center (Yogyakarta) + 5 Kantor Cabang DIY\n"
                "(Sleman, Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta) + Zona Eksternal",
                font_size=15, color=RGBColor(0xC5, 0xDC, 0xF2))

    # Info kelompok (siap edit, tidak mengarang)
    add_rect(s1, 0.85, 4.9, 8.0, 1.9, BLUE, border_color=CYAN, border_pt=1.0, rounded=True)
    add_textbox(s1, 1.1, 5.05, 7.5, 1.6,
                "Mata Kuliah     :  [Isi Nama Mata Kuliah — Jaringan Komputer]\n"
                "Kelompok        :  [Isi Nama Kelompok]\n"
                "Anggota         :  [Isi Nama & NIM Anggota Tim]\n"
                "Platform Uji    :  Cisco Packet Tracer 8.x  |  Yogyakarta, 2026",
                font_size=13.5, color=WHITE)

    # Right stats panel
    stats = [
        ("189", "Total Perangkat BM-*"),
        ("216 + 12", "Kabel Wired + WiFi"),
        ("39", "Config CLI IOS & ASA"),
        ("19", "VLAN Tersegmentasi"),
    ]
    for i, (num, lbl) in enumerate(stats):
        y = 1.15 + i * 1.45
        add_rect(s1, 9.95, y, 2.95, 1.15, BLUE, border_color=CYAN, border_pt=0.8, rounded=True)
        add_textbox(s1, 10.1, y + 0.1, 2.65, 0.55, num, font_size=28, bold=True, color=CYAN, align=PP_ALIGN.CENTER)
        add_textbox(s1, 10.1, y + 0.68, 2.65, 0.35, lbl, font_size=11.5, color=WHITE, align=PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 2: LATAR BELAKANG DAN TUJUAN
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header_bar(s2, 2, "Latar Belakang dan Tujuan Proyek",
                   "Menjawab tantangan ketersediaan tinggi, isolasi zona sensitif, dan skalabilitas multi-cabang perbankan")

    add_card(s2, 0.55, 1.38, 5.95, 5.5, "Permasalahan yang Diselesaikan", accent=CYAN)
    add_bullets(s2, 0.78, 1.98, 5.5, 4.65, [
        ("Single Point of Failure:", "Kegagalan satu switch core, gateway, atau jalur WAN dapat melumpuhkan transaksi cabang secara instan."),
        ("Risiko Kebocoran Akses:", "Trafik publik (ATM/CDM, WiFi Guest, Internet) berisiko menyentuh Core Banking & Database jika tanpa isolasi ketat."),
        ("Ancaman Layer 2 Internal:", "Rogue switch, MAC flooding, rogue DHCP, dan ARP spoofing mengancam integritas meja operasional."),
        ("Skalabilitas Manual Rentan Error:", "Penambahan 5 cabang tanpa standar IP dan template otomatis rawan salah konfigurasi."),
    ], font_size=13.5, space_after=14)

    add_card(s2, 6.83, 1.38, 5.95, 5.5, "Tujuan Implementasi BANK MANDORO", accent=BLUE)
    add_bullets(s2, 7.06, 1.98, 5.5, 4.65, [
        ("Arsitektur Hierarkis Terstandar:", "Membangun 1 Kantor Pusat/DC, 5 Cabang DIY, dan 1 Zona Eksternal (189 perangkat BM-*)."),
        ("Redundansi Berlapis (High Availability):", "Menerapkan Rapid-PVST, LACP Po1, HSRP v2, dan OSPF Dual-WAN untuk failover otomatis."),
        ("Keamanan Defense-in-Depth:", "Kombinasi ASA 5506-X 3-zona, Extended ACL, SSH v2 + ACL 99, Port Security, DHCP Snooping, dan DAI."),
        ("Replika Cabang Konsisten:", "Skema IP 10.<SITE_ID>.<VLAN>.0/24 & generator Python menghasilkan 0 logic diff pada 4 cabang baru."),
    ], font_size=13.5, space_after=14)

    # =========================================================================
    # SLIDE 3: KEBUTUHAN DAN ARSITEKTUR
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header_bar(s3, 3, "Kebutuhan Organisasi dan Arsitektur Jaringan",
                   "Enterprise Campus Hierarkis + Hub-and-Spoke Dual-WAN untuk operasional perbankan DIY")

    # 3 Architecture Layer Cards
    layers = [
        ("Kantor Pusat & Data Center (Hub)", NAVY, [
            ("Peran:", "Pusat transaksi Core Banking, DB, ATM Switch, VoIP CME, DMZ Web, & DNS/DHCP."),
            ("Perangkat Inti:", "2 Edge Router (2911), 1 ASA 5506-X, 2 Core L3 (3560), 1 CME (2811), 6 Access Switch, WLC 2504."),
            ("Skala:", "46 perangkat BM-* dengan 17 VLAN aktif (10.0.0.0/16)."),
        ]),
        ("5 Kantor Cabang DIY (Spoke)", BLUE, [
            ("Lokasi:", "Sleman (Template), Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta."),
            ("Pola Standar:", "1 WAN Router (2911), 2 Dist L3 (3560), 2 Access Switch (FO & BO), 1 AP, 1 NVR."),
            ("Skala:", "27 perangkat/cabang (total 135) dengan 11 VLAN identik (10.1–10.5.0.0/16)."),
        ]),
        ("Zona Eksternal (ISP & Interbank)", CYAN, [
            ("Konektivitas:", "Dual link ke ISP (Internet & Web DMZ) serta Dual link ke Interbank BI-FAST."),
            ("Perangkat:", "BM-EXT-ISP-RTR, BM-EXT-INTERBANK, SW-IB, Server BI-FAST, Server ISP Web, PC Nasabah."),
            ("Skala:", "8 perangkat BM-* (203.0.113.0/24 & 172.16.100.0/24)."),
        ]),
    ]
    for i, (ttl, acc, items) in enumerate(layers):
        x = 0.55 + i * 4.18
        add_card(s3, x, 1.38, 3.92, 3.75, ttl, accent=acc)
        add_bullets(s3, x + 0.16, 1.98, 3.6, 3.05, items, font_size=12, space_after=10)

    # Bottom summary bar: Segmentasi & Inventaris
    add_card(s3, 0.55, 5.35, 12.23, 1.55, "Ringkasan Komposisi 189 Perangkat Terverifikasi (data/topology_snapshot.json)", accent=NAVY)
    add_textbox(s3, 0.78, 5.9, 11.8, 0.85,
                "Router 2911: 9  |  VoIP CME 2811: 1  |  Firewall ASA 5506-X: 1  |  Switch L3 3560-24PS: 12  |  Switch L2 2960-24TT: 17\n"
                "WLC-2504: 1  |  AccessPoint-PT: 6  |  Server-PT: 16  |  Cloud-PT: 3  |  End-Device: 123 (63 PC, 23 Wired, 18 Printer, 13 IP Phone, 6 Laptop)",
                font_size=12.5, bold=True, color=BLUE)

    # =========================================================================
    # SLIDE 4: TOPOLOGI UTAMA
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header_bar(s4, 4, "Topologi Utama BANK MANDORO",
                   "Diagram arsitektur asli dan tata letak 7 kotak pada Cisco Packet Tracer (BANK-MANDORO-FINAL-RAPI.pkt.pka)")

    # Left: Architecture diagram, Right: Live PT 7-box map
    p_arch = os.path.join(ASSETS, "diagram_topologi_arsitektur.png")
    p_live = os.path.join(ASSETS, "diagram_topologi_live_pt.png")

    add_card(s4, 0.45, 1.32, 6.1, 4.55, "Diagram Arsitektur Logis & Alur WAN/DMZ", accent=BLUE)
    if os.path.exists(p_arch):
        s4.shapes.add_picture(p_arch, Inches(0.58), Inches(1.85), width=Inches(5.84))

    add_card(s4, 6.78, 1.32, 6.1, 4.55, "Peta Kanvas Live Packet Tracer (7 Kotak Zona)", accent=CYAN)
    if os.path.exists(p_live):
        s4.shapes.add_picture(p_live, Inches(6.91), Inches(1.85), width=Inches(5.84))

    # Bottom key callouts
    add_rect(s4, 0.45, 6.02, 12.43, 0.96, NAVY, rounded=True)
    add_textbox(s4, 0.65, 6.12, 12.0, 0.78,
                "Label & Fungsi Utama:  [CORE1/2 & DIST1/2] Inter-VLAN SVI, HSRP v2, OSPF, ACL, LACP Po1  •  "
                "[PUSAT-R1/R2 & Cabang R1] Dual-WAN Serial OSPF (Cost 10/100) & DHCP Cabang\n"
                "[ASA1 5506-X] Firewall 3-Zona (Inside/DMZ/Outside) & NAT  •  [SW-OPS/CORP/ITSEC/SRV/FO/BO] VLAN Access, Trunk Native 99, Port-Sec, DHCP Snooping, DAI",
                font_size=11, color=WHITE)

    # =========================================================================
    # SLIDE 5: TABEL IP DAN VLAN
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header_bar(s5, 5, "Perencanaan IP Address, Subnet, dan VLAN",
                   "Skema mekanis 10.<SITE_ID>.<VLAN_ID>.0/24  |  Gateway VIP HSRP .1  |  SVI .2/.3  |  Statis .10–.49  |  DHCP .50+")

    # Left table: VLAN & Departemen
    add_textbox(s5, 0.55, 1.25, 6.6, 0.32, "Segmentasi VLAN Utama (19 ID VLAN Terstandar)", font_size=13, bold=True, color=NAVY)
    add_styled_table(
        s5, 0.55, 1.62, 6.75, 5.25,
        ["VLAN", "Nama / Departemen", "Subnet Pola", "Gateway", "Kebijakan"],
        [
            ["10", "TELLER", "10.x.10.0/24", ".1 (HSRP)", "Akses Core & DNS"],
            ["20", "CS", "10.x.20.0/24", ".1 (HSRP)", "ACL: Deny DB/Direksi"],
            ["30 / 40", "KREDIT / KACAB*", "10.x.30–40.0/24", ".1 (HSRP)", "Operasional & Branch Mgr"],
            ["50 / 70", "CCTV / PRINTER", "10.x.50,70.0/24", ".1 (HSRP)", "ACL: Deny Server DC"],
            ["60", "VOIP (CME 2811)", "10.x.60.0/24", ".1 (HSRP)", "Option 150 -> 10.0.60.10"],
            ["80", "WIFI_GUEST", "10.x.80.0/24", ".1 (HSRP)", "Isolasi total; hanya DMZ/Net"],
            ["85", "ATM_CDM", "10.x.85.0/24", ".1 (HSRP)", "Hanya ke ATMSW .100.30"],
            ["90 / 99", "MGMT / NATIVE", "10.x.90.0/24", ".1 (HSRP)", "SSH ACL 99 / Trunk Native"],
            ["100–160", "SERVER, DIR, IT, KEU, HRD, DMZ", "10.0.100–160.0/24", ".1 (HSRP)", "Khusus Kantor Pusat & DC"],
        ],
        col_widths=[0.95, 1.85, 1.45, 0.95, 1.55],
        font_size=9.5,
    )

    # Right table: Alokasi per Situs & WAN
    add_textbox(s5, 7.55, 1.25, 5.3, 0.32, "Blok IP Situs & Link WAN P2P (/30)", font_size=13, bold=True, color=NAVY)
    add_styled_table(
        s5, 7.55, 1.62, 5.25, 3.65,
        ["Situs", "Blok LAN", "WAN Utama", "WAN Backup"],
        [
            ["Pusat (0)", "10.0.0.0/16", "10.255.0.0/30", "10.255.0.4/30"],
            ["Sleman (1)", "10.1.0.0/16", "10.255.1.0/30", "10.255.1.4/30"],
            ["Bantul (2)", "10.2.0.0/16", "10.255.2.0/30", "10.255.2.4/30"],
            ["G.Kidul (3)", "10.3.0.0/16", "10.255.3.0/30", "10.255.3.4/30"],
            ["K.Progo (4)", "10.4.0.0/16", "10.255.4.0/30", "10.255.4.4/30"],
            ["Kota YK (5)", "10.5.0.0/16", "10.255.5.0/30", "10.255.5.4/30"],
        ],
        col_widths=[1.25, 1.3, 1.35, 1.35],
        font_size=9.5,
    )

    add_card(s5, 7.55, 5.45, 5.25, 1.42, "IP Server Kunci & Eksternal", accent=CYAN)
    add_textbox(s5, 7.72, 5.95, 4.95, 0.85,
                "DHCP/DNS: 10.0.100.10  •  Core Banking: 10.0.100.20\n"
                "DB: .100.21  •  ATMSW: .100.30  •  Syslog: .100.33\n"
                "DMZ Web: 10.0.150.10 (NAT 203.0.113.10)  •  BI-FAST: 172.16.100.10",
                font_size=10, color=TEXT_DARK)

    # =========================================================================
    # SLIDE 6: IMPLEMENTASI DAN KONFIGURASI
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header_bar(s6, 6, "Implementasi dan Konfigurasi Inti Cisco IOS",
                   "Cuplikan aktual dari berkas configs/BM-PUSAT-CORE1.txt & BM-SLM-R1.txt (39 perangkat terkonfigurasi)")

    add_code_card(
        s6, 0.55, 1.35, 6.0, 2.65,
        "1. VLAN, Trunk Native 99 & Inter-VLAN Routing (28 Switch / 12 L3)",
        """ip routing
vlan 10
 name TELLER
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
interface Vlan10
 ip address 10.0.10.2 255.255.255.0
 ip helper-address 10.0.100.10""",
        font_size=10.2,
    )

    add_code_card(
        s6, 6.78, 1.35, 6.0, 2.65,
        "2. Layanan DHCP Pusat (Relay) & IOS DHCP Cabang + VoIP Option 150",
        """! --- Pada 5 Router Cabang (contoh BM-SLM-R1) ---
ip dhcp excluded-address 10.1.60.1 10.1.60.49
ip dhcp pool SLM-VLAN60-VOIP
 network 10.1.60.0 255.255.255.0
 default-router 10.1.60.1
 dns-server 10.0.100.10
 option 150 ip 10.0.60.10
! --- Pusat: Server 10.0.100.10 (12 pool) + Relay di CORE1/2 ---""",
        font_size=10.2,
    )

    add_code_card(
        s6, 0.55, 4.2, 6.0, 2.72,
        "3. Manajemen SSH v2 + ACL 99 (38 IOS + 1 ASA / 36 ACL 99)",
        """ip domain-name bankmandoro.co.id
username admin privilege 15 secret MandoroSSH!2026
crypto key generate rsa general-keys modulus 1024
ip ssh version 2
access-list 99 permit 10.0.120.0 0.0.0.255
access-list 99 permit 10.0.90.0 0.0.0.255
access-list 99 deny any
line vty 0 4
 access-class 99 in
 login local
 transport input ssh""",
        font_size=10.0,
    )

    add_card(s6, 6.78, 4.2, 6.0, 2.72, "4. VoIP CME & Otomasi Replikasi 5 Cabang", accent=CYAN)
    add_bullets(s6, 6.98, 4.78, 5.6, 2.05, [
        ("VoIP CME (BM-PUSAT-CME1):", "telephony-service (max 24 ephone, source 10.0.60.10:2000) melayani 13 IP Phone Pusat & 5 Cabang."),
        ("OSPF Area 0 (19 Perangkat):", "Routing dinamis penuh antara Pusat, 5 Cabang, dan redistribusi rute statis ke ASA DMZ."),
        ("Template Generator Python:", "scripts/generate_branches.py menghasilkan 20 berkas cabang (BTL, GK, KP, YK) dengan 0 logic diff."),
    ], font_size=12, space_after=9)

    # =========================================================================
    # SLIDE 7: REDUNDANSI JARINGAN
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header_bar(s7, 7, "Redundansi Jaringan (High Availability)",
                   "Perlindungan berlapis pada Layer 2, Layer 3 Gateway, dan jalur WAN agar layanan bank tanpa henti")

    p_fhrp = os.path.join(ASSETS, "diagram_fhrp_failover.png")
    add_card(s7, 0.55, 1.35, 6.35, 5.55, "Ilustrasi Mekanisme Redundansi & Failover", accent=BLUE)
    if os.path.exists(p_fhrp):
        s7.shapes.add_picture(p_fhrp, Inches(0.72), Inches(1.95), width=Inches(6.0))

    add_card(s7, 7.15, 1.35, 5.63, 2.65, "Mekanisme Redundansi Terpasang", accent=CYAN)
    add_bullets(s7, 7.35, 1.9, 5.25, 2.0, [
        ("Rapid-PVST (28 Switch):", "CORE1/DIST1 Root Primary (4096), CORE2/DIST2 Secondary (8192); konvergensi cepat."),
        ("LACP EtherChannel (12 L3):", "Po1(SU) menggabungkan Fa0/23–24 (200 Mbps FD) antar CORE1–2 & DIST1–2."),
        ("HSRP v2 (14 Perangkat):", "Active Priority 110 + Preempt pada Primary, Standby 100 pada Secondary (VIP .1)."),
        ("Dual-WAN OSPF:", "Se0/0/0 Utama (cost 10 -> PUSAT-R1) & Se0/0/1 Backup (cost 100 -> PUSAT-R2)."),
    ], font_size=11.5, space_after=6)

    add_card(s7, 7.15, 4.18, 5.63, 2.72, "Skenario Kegagalan yang Teruji Live", accent=NAVY)
    add_bullets(s7, 7.35, 4.74, 5.25, 2.05, [
        ("Kegagalan Gateway L3 (CORE1 / SLM-DIST1 Off):", "CORE2/DIST2 otomatis ambil alih Active HSRP seluruh SVI; ping ke 10.0.100.20 tetap berjalan; preempt saat pulih."),
        ("Kegagalan Link WAN (SLM-R1 Se0/0/0 Shutdown):", "Rute 10.0.100.0/24 pindah dari metric 12 ke 102 (Se0/0/1), ping 4/4 (avg 39ms); kembali ke utama saat no shutdown."),
    ], font_size=12, space_after=10)

    # =========================================================================
    # SLIDE 8: KEAMANAN JARINGAN
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header_bar(s8, 8, "Keamanan Jaringan (Defense-in-Depth)",
                   "Pertahanan berlapis dari perimeter Internet hingga port fisik meja operasional")

    sec_cards = [
        ("1. Perimeter Firewall ASA 5506-X", NAVY, [
            ("3 Zona Keamanan:", "Inside (100), DMZ (50), Outside (0)."),
            ("NAT & PAT:", "Static NAT Web DMZ (10.0.150.10 <-> 10.0.252.10) & Dynamic PAT Inside."),
            ("ACL Perimeter:", "OUTSIDE-IN hanya izinkan HTTP/HTTPS ke Web DMZ; Data Center diblokir total."),
        ]),
        ("2. Segmentasi Extended ACL (12 L3)", BLUE, [
            ("VLAN 85 ATM:", "Hanya boleh ke Server ATM Switch (10.0.100.30)."),
            ("VLAN 80 WiFi Guest:", "Deny seluruh 10.0.0.0/8; hanya DNS, Web DMZ, & Internet."),
            ("VLAN 20 CS, 50 CCTV, 70 Printer:", "Blokir akses ke DB, Direksi, IT/NOC, dan Server DC."),
        ]),
        ("3. Keamanan Akses L2 (15 Switch)", CYAN, [
            ("Port Security (15):", "maximum 2, mac-address sticky, violation restrict."),
            ("DHCP Snooping (14):", "Uplink Gi0/1–2 Trusted; cegah Rogue DHCP."),
            ("DAI (13) & BPDU Guard (15):", "Validasi ARP binding & blokir Rogue Switch."),
        ]),
        ("4. Hardening Perangkat (39 CLI)", NAVY, [
            ("SSH v2 Only (38 IOS + 1 ASA):", "Telnet dinonaktifkan total; RSA 1024-bit."),
            ("ACL 99 VTY (36):", "Login hanya dari IT/NOC (10.0.120.0/24) & VLAN 90."),
            ("Unused Port & Syslog:", "Seluruh port tak terpakai shutdown (39); Syslog -> 10.0.100.33 (20)."),
        ]),
    ]
    positions = [(0.55, 1.35), (6.78, 1.35), (0.55, 4.22), (6.78, 4.22)]
    for (ttl, acc, items), (x, y) in zip(sec_cards, positions):
        add_card(s8, x, y, 6.0, 2.68, ttl, accent=acc)
        add_bullets(s8, x + 0.18, y + 0.56, 5.65, 2.02, items, font_size=12, space_after=8)

    # =========================================================================
    # SLIDE 9: HASIL PENGUJIAN
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header_bar(s9, 9, "Hasil Pengujian dan Verifikasi",
                   "12 skenario utama TERVERIFIKASI (LULUS) di CHECKLIST-UJI-LENGKAP.md  |  3 skenario lanjutan BELUM DIVERIFIKASI")

    add_styled_table(
        s9, 0.55, 1.32, 12.23, 4.82,
        ["No", "Skenario Pengujian", "Hasil Aktual Teramati", "Status", "Bukti"],
        [
            ["1", "Konektivitas Pusat, 5 Cabang, BI-FAST, Lintas Cabang", "Ping Core .100.20, DNS OK; BTL->YK 4/4 (avg 47ms); ATMSW->BI-FAST OK", "TERVERIFIKASI (LULUS)", "Checklist Live*"],
            ["2", "Isolasi ACL Antar-VLAN & ASA 5506-X DMZ", "CS->DB, ATM->Core, Guest->Core ditolak; EXT->Web DMZ 203.0.113.10 OK", "TERVERIFIKASI (LULUS)", "Checklist Live*"],
            ["3", "DHCP Server Pusat + Relay & IOS DHCP 5 Cabang", "19 klien Pusat & 5x21 klien cabang leased (.50+) + NVR statis .50.10", "TERVERIFIKASI (LULUS)", "Checklist Live*"],
            ["4", "SSH v2 + ACL 99 & VoIP CME (show ephone)", "PC-IT1 sukses SSH; PC-TELLER1 ditolak; 13/13 IP Phone REGISTERED", "TERVERIFIKASI (LULUS)", "Checklist Live*"],
            ["5", "LACP Po1, Rapid-PVST, HSRP v2, Port-Sec, Snooping", "Po1(SU), Root 4106, HSRP Active/Standby, Secure-up & Trusted aktif", "TERVERIFIKASI (LULUS)", "Checklist & Diff 0"],
            ["6", "Failover L3 (CORE1 & SLM-DIST1 Off) & WAN (Se0/0/0)", "Standby ambil alih Active & preempt; WAN pindah Se0/0/1 (metric 102)", "TERVERIFIKASI (LULUS)", "Checklist Live*"],
            ["7", "Simulasi Pelanggaran Port-Sec (>2 MAC) & ARP Spoof DAI", "Konfigurasi aktif terverifikasi, namun injeksi serangan belum diuji", "BELUM DIVERIFIKASI", "Rencana Uji"],
            ["8", "Uji Opsional Pusat (Direksi, Printer, Failover IB) & Mail/FTP", "Belum dijalankan pada sesi uji live (tersedia untuk demo manual)", "BELUM DIVERIFIKASI", "Rencana Uji"],
        ],
        col_widths=[0.55, 3.65, 4.45, 2.05, 1.53],
        font_size=9.5,
    )

    add_rect(s9, 0.55, 6.26, 12.23, 0.72, AMBER_BG, border_color=AMBER, border_pt=1.0, rounded=True)
    add_textbox(s9, 0.72, 6.34, 11.9, 0.56,
                "*Catatan Transparansi Audit Bukti: Seluruh status TERVERIFIKASI bersumber dari log eksekusi live pada CHECKLIST-UJI-LENGKAP.md & "
                "DIFF-CHECK-CABANG.md. Berkas gambar screenshot terminal CLI/ping terpisah saat ini berstatus BELUM DIVERIFIKASI (hanya tersedia 4 diagram PNG).",
                font_size=10.2, bold=True, color=AMBER)

    # =========================================================================
    # SLIDE 10: SIMULASI DEMO
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header_bar(s10, 10, "Alur Simulasi Demo Langsung (Packet Tracer)",
                   "Urutan demonstrasi terstruktur ±10 menit menggunakan berkas BANK-MANDORO-FINAL-RAPI.pkt.pka")

    steps = [
        ("01", "Control Plane L2/L3", "show etherchannel summary, show spanning-tree vlan 10, show standby brief, show ip ospf neighbor di CORE1 & SLM-DIST1."),
        ("02", "DHCP & Konektivitas", "ipconfig klien cabang, ping PC-TELLER1 -> 10.0.100.20, nslookup core.bankmandoro.co.id, & ping lintas cabang BTL -> YK."),
        ("03", "Isolasi ACL & DMZ", "Uji deny ATM1 -> 10.0.100.20 vs permit -> 10.0.100.30; uji deny LAP-GUEST -> Core vs permit http://10.0.150.10."),
        ("04", "SSH v2 & Keamanan L2", "ssh -l admin 10.0.90.2 dari PC-IT1 (sukses) vs PC-TELLER1 (ditolak); show port-security & show ip dhcp snooping."),
        ("05", "Layanan VoIP CME", "Jalankan show ephone di BM-PUSAT-CME1 untuk menampilkan 13/13 IP Phone Pusat & 5 Cabang berstatus REGISTERED."),
        ("06", "Live Failover WAN & L3", "Shutdown SLM-R1 Se0/0/0 (cek rute pindah ke Se0/0/1) & matikan SLM-DIST1 (DIST2 ambil alih HSRP Active tanpa putus)."),
    ]
    for idx, (num, ttl, desc) in enumerate(steps):
        col = idx % 3
        row = idx // 3
        x = 0.55 + col * 4.18
        y = 1.4 + row * 2.75
        add_card(s10, x, y, 3.92, 2.45, accent=CYAN if row == 0 else BLUE)
        badge = add_rect(s10, x + 0.18, y + 0.22, 0.58, 0.44, NAVY, rounded=True)
        tf = badge.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = num
        r.font.name = FONT
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = CYAN
        add_textbox(s10, x + 0.88, y + 0.24, 2.85, 0.4, ttl, font_size=14.5, bold=True, color=NAVY)
        add_textbox(s10, x + 0.18, y + 0.82, 3.56, 1.48, desc, font_size=11.8, color=TEXT_DARK)

    # =========================================================================
    # SLIDE 11: EVALUASI DAN KESIMPULAN
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header_bar(s11, 11, "Evaluasi, Keterbatasan, dan Kesimpulan",
                   "Penilaian objektif implementasi BANK MANDORO serta arah pengembangan lanjutan")

    add_card(s11, 0.55, 1.38, 3.92, 5.5, "Berhasil Diterapkan", accent=GREEN)
    add_bullets(s11, 0.72, 1.98, 3.58, 4.7, [
        ("Skala Enterprise Penuh:", "189 perangkat, 216 kabel, 12 WiFi, 39 config CLI aktif & rapi dalam 7 kotak."),
        ("Replika 0 Logic Diff:", "4 cabang baru identik dengan template Sleman via skrip Python."),
        ("Redundansi & Keamanan:", "Failover L3 & Dual-WAN, isolasi ACL/ASA, SSH v2, dan 13 VoIP terverifikasi."),
    ], font_size=12.5, space_after=12)

    add_card(s11, 4.71, 1.38, 3.92, 5.5, "Keterbatasan Proyek", accent=AMBER)
    add_bullets(s11, 4.88, 1.98, 3.58, 4.7, [
        ("Berkas .pkt Murni:", "Tersimpan dalam .pkt.pka (perlu ekspor manual via Activity Wizard)."),
        ("Bukti Screenshot CLI:", "Belum ada screenshot terminal terpisah (berstatus BELUM DIVERIFIKASI)."),
        ("Uji Lanjutan & Temuan WAN:", "3 skenario opsional/serangan aktif belum diuji; cek status fisik R1 Se0/0/0 sebelum demo."),
    ], font_size=12.5, space_after=12)

    add_card(s11, 8.87, 1.38, 3.92, 5.5, "Pengembangan Selanjutnya", accent=CYAN)
    add_bullets(s11, 9.04, 1.98, 3.58, 4.7, [
        ("Enkripsi WAN (IPsec/DMVPN):", "Melindungi data transaksi antar-cabang di atas jaringan publik."),
        ("AAA Terpusat (TACACS+/RADIUS):", "Otentikasi admin & audit perintah terpusat pengganti akun lokal."),
        ("Kelengkapan Bukti Akhir:", "Ekspor .pkt murni dan lengkapi screenshot CLI seluruh 15 skenario uji."),
    ], font_size=12.5, space_after=12)

    # =========================================================================
    # SLIDE 12: PENUTUP
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    set_slide_bg(s12, NAVY)
    add_rect(s12, 0, 0, 13.333, 0.14, CYAN)
    add_rect(s12, 0, 7.36, 13.333, 0.14, CYAN)

    add_textbox(s12, 1.0, 2.0, 11.333, 1.1, "TERIMA KASIH",
                font_size=48, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_rect(s12, 5.4, 3.2, 2.533, 0.08, CYAN)
    add_textbox(s12, 1.5, 3.55, 10.333, 0.85,
                "Sesi Tanya Jawab & Demonstrasi Langsung\nProyek Jaringan Enterprise Multi-Cabang — BANK MANDORO",
                font_size=20, color=RGBColor(0xC5, 0xDC, 0xF2), align=PP_ALIGN.CENTER)

    add_rect(s12, 2.8, 4.95, 7.733, 1.15, BLUE, border_color=CYAN, border_pt=1.0, rounded=True)
    add_textbox(s12, 3.0, 5.12, 7.333, 0.85,
                "1 Kantor Pusat  •  5 Cabang DIY  •  189 Perangkat  •  216 Kabel  •  39 Konfigurasi CLI\n"
                "Siap untuk Demo Langsung di Cisco Packet Tracer 8.x",
                font_size=13.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"SAVED_PPTX: {OUT_PPTX} ({os.path.getsize(OUT_PPTX)} bytes, {len(prs.slides)} slides)")


if __name__ == "__main__":
    build_presentation()
