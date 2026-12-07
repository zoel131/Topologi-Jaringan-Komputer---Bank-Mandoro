#!/usr/bin/env python3
"""Generate 3 high-resolution architecture, live-topology, and FHRP failover diagrams."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT_DIR = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT_DIR / "data" / "topology_snapshot.json"
BRANCHES_PATH = ROOT_DIR / "data" / "branches.json"
OUT_DIR = ROOT_DIR / "LUARAN-DOSEN" / "assets"

NAVY = "#0B2545"
BLUE = "#134074"
SKY = "#2563EB"
TEAL = "#0F766E"
AMBER = "#D97706"
RED = "#DC2626"
PURPLE = "#7C3AED"
SLATE = "#334155"
BG_LIGHT = "#F8FAFC"


def _box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    fc: str = "#FFFFFF",
    ec: str = BLUE,
    tc: str = "#0F172A",
    fs: float = 8.0,
    bold: bool = True,
    lw: float = 1.4,
    radius: float = 0.8,
) -> None:
    patch = patches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.35,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=4,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2.0,
        y + h / 2.0,
        text,
        ha="center",
        va="center",
        fontsize=fs,
        fontweight="bold" if bold else "normal",
        color=tc,
        zorder=5,
        linespacing=1.22,
    )


def build_architecture_diagram() -> Path:
    fig, ax = plt.subplots(figsize=(12, 7.25), dpi=200)
    fig.patch.set_facecolor(BG_LIGHT)
    ax.set_facecolor(BG_LIGHT)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # Title banner
    ax.text(
        50,
        97.2,
        "ARSITEKTUR JARINGAN ENTERPRISE BANK MANDORO (PUSAT YOGYAKARTA + 5 CABANG DIY)",
        ha="center",
        va="center",
        fontsize=12.5,
        fontweight="bold",
        color=NAVY,
    )
    ax.text(
        50,
        94.4,
        "Hierarchical Campus Core + ASA DMZ + Dual-WAN OSPF Area 0 + FHRP (HSRP v2) + LACP + Rapid-PVST (189 Device | 216 Kabel)",
        ha="center",
        va="center",
        fontsize=8.3,
        color=SLATE,
    )

    # --- Top External Zone ---
    ext_zone = patches.FancyBboxPatch(
        (2, 81.5), 96, 10.5, boxstyle="round,pad=0.3,rounding_size=1.2", facecolor="#EEF2F6", edgecolor="#94A3B8", lw=1.2, ls="--", zorder=1
    )
    ax.add_patch(ext_zone)
    ax.text(3.2, 90.6, "ZONA EKSTERNAL (ISP & JARINGAN INTERBANK)", fontsize=7.8, fontweight="bold", color=SLATE)

    _box(ax, 4, 83.2, 16, 5.8, "BM-EXT-NASABAH\n192.0.2.10\n(Publik Internet)", fc="#FFF7ED", ec=AMBER, fs=7.5)
    _box(ax, 25, 83.2, 17, 5.8, "BM-EXT-ISP-RTR\nISP1 203.0.113.1/30\nISP2 198.51.100.1/30", fc="#FFFFFF", ec=SLATE, fs=7.2)
    _box(ax, 53, 83.2, 17, 5.8, "BM-EXT-INTERBANK\nWAN1 10.255.100.2\nWAN2 10.255.100.6", fc="#FFFFFF", ec=TEAL, fs=7.2)
    _box(ax, 74, 83.2, 22, 5.8, "BI-FAST / CardNet / ATMB\nBM-EXT-SRV-BIFAST\n172.16.100.10", fc="#ECFDF5", ec=TEAL, fs=7.3)

    ax.plot([20.4, 24.6], [86.1, 86.1], color=AMBER, lw=1.8, zorder=3)
    ax.plot([70.4, 73.6], [86.1, 86.1], color=TEAL, lw=1.8, zorder=3)

    # --- Kantor Pusat Zone ---
    pusat_zone = patches.FancyBboxPatch(
        (2, 41.5), 96, 37.5, boxstyle="round,pad=0.3,rounding_size=1.4", facecolor="#EFF6FF", edgecolor=BLUE, lw=1.5, zorder=1
    )
    ax.add_patch(pusat_zone)
    ax.text(3.2, 77.3, "KANTOR PUSAT & DATA CENTER YOGYAKARTA (10.0.0.0/16 — 46 Device | 16 VLAN | VIP HSRP .1)", fontsize=8.3, fontweight="bold", color=NAVY)

    # Edge Routers + ASA + DMZ
    _box(ax, 23, 68.5, 17.5, 6.2, "BM-PUSAT-R1 (Edge 1)\nISP1 + HSRP 251 Active (.2)\nWAN Utama 5 Cabang", fc=NAVY, ec=NAVY, tc="#FFFFFF", fs=6.5, radius=0.5)
    _box(ax, 43.5, 68.5, 18.0, 6.2, "BM-PUSAT-R2 (Edge 2)\nISP2 + HSRP 251 Standby (.3)\nWAN Backup 5 Cabang", fc="#1E3A5F", ec=NAVY, tc="#FFFFFF", fs=6.4, radius=0.5)
    _box(ax, 4.5, 68.5, 15.0, 6.2, "HSRP Edge VIP\n10.0.251.1/28\n(SW-EDGE)", fc="#FEF3C7", ec=AMBER, fs=6.8, radius=0.5)

    _box(ax, 65.0, 68.5, 14.5, 6.2, "BM-PUSAT-ASA1\n5506-X Firewall\nIn/DMZ/Out + NAT", fc="#FEF2F2", ec=RED, tc="#7F1D1D", fs=6.8, radius=0.5)
    _box(ax, 82.0, 68.5, 14.5, 6.2, "DMZ (VLAN 150)\nSRV-WEB 10.0.150.10\nNAT -> 10.0.252.10", fc="#FFF7ED", ec=AMBER, fs=6.6, radius=0.5)

    # Core Switches
    _box(ax, 21.5, 56.2, 23.5, 7.2, "BM-PUSAT-CORE1 (3560)\nSTP Root Primary (4096)\nHSRP Active (.2) | E1 m=10", fc=BLUE, ec=NAVY, tc="#FFFFFF", fs=6.6, radius=0.5)
    _box(ax, 53.0, 56.2, 23.5, 7.2, "BM-PUSAT-CORE2 (3560)\nSTP Secondary (8192)\nHSRP Standby (.3) | E1 m=50", fc="#2B5B84", ec=NAVY, tc="#FFFFFF", fs=6.6, radius=0.5)

    # LACP label between CORE1 and CORE2
    ax.plot([45.4, 52.6], [60.2, 60.2], color=PURPLE, lw=2.3, zorder=3)
    ax.plot([45.4, 52.6], [59.0, 59.0], color=PURPLE, lw=2.3, zorder=3)
    ax.text(49.0, 62.2, "LACP Po1", ha="center", fontsize=6.6, fontweight="bold", color=PURPLE)

    # CME & WLC
    _box(ax, 78.5, 56.2, 18.0, 7.2, "VoIP & Wireless Pusat\nCME1 (10.0.60.10, 13 Phone)\nWLC-2504 (10.0.90.20)", fc="#ECFDF5", ec=TEAL, fs=6.6, radius=0.5)

    # Access + Server Data Center Row inside Pusat
    _box(ax, 4.0, 43.2, 25.5, 8.2, "Access Switch Operasional\nSW-OPS | SW-CORP | SW-ITSEC\nPort-Sec + Snooping + DAI", fc="#FFFFFF", ec=BLUE, fs=6.4, radius=0.5)
    _box(ax, 31.5, 43.2, 41.0, 8.2, "Data Center VLAN 100 (SW-SRV)\nDHCP/DNS .10 | CORE .20 | DB .21 | ATMSW .30\nMAIL .31 | FILE .32 | SYSLOG .33 | BACKUP .34\nFisik: NVR1 (.50.10), CCTV, VAULT, RFID, ALARM", fc="#FFFFFF", ec=TEAL, fs=6.0, radius=0.5)
    _box(ax, 74.5, 43.2, 22.0, 8.2, "Departemen Pusat (19+ Klien)\nTeller, CS, Direksi, Kredit,\nKeuangan, HRD, IT/NOC, WiFi", fc="#FFFFFF", ec=SLATE, fs=6.3, radius=0.5)

    # Internal Pusat Connections
    ax.plot([31.2, 33.5], [83.0, 75.0], color=AMBER, lw=1.6, zorder=3)  # ISP -> R1
    ax.plot([36.0, 50.0], [83.0, 75.0], color=AMBER, lw=1.3, ls="--", zorder=3)  # ISP -> R2
    ax.plot([57.0, 35.5], [83.0, 75.0], color=TEAL, lw=1.6, zorder=3)  # Interbank -> R1
    ax.plot([61.5, 53.5], [83.0, 75.0], color=TEAL, lw=1.3, ls="--", zorder=3)  # Interbank -> R2
    ax.plot([19.9, 22.6], [71.6, 71.6], color=AMBER, lw=1.5, zorder=3)
    ax.plot([61.9, 64.6], [71.6, 71.6], color=RED, lw=1.6, zorder=3)
    ax.plot([79.9, 81.6], [71.6, 71.6], color=AMBER, lw=1.6, zorder=3)
    ax.plot([31.2, 33.5], [68.2, 63.8], color=SKY, lw=1.7, zorder=3)
    ax.plot([52.2, 60.5], [68.2, 63.8], color=SKY, lw=1.5, ls="--", zorder=3)
    ax.plot([70.0, 68.0], [68.2, 63.8], color=RED, lw=1.5, zorder=3)  # ASA -> CORE
    ax.plot([76.8, 78.2], [59.8, 59.8], color=TEAL, lw=1.5, zorder=3)
    for target_x in [16.5, 52.0]:
        ax.plot([33.0, target_x], [55.8, 51.8], color=BLUE, lw=1.3, zorder=3)
        ax.plot([64.5, target_x], [55.8, 51.8], color=BLUE, lw=1.1, ls="--", zorder=3)

    # --- WAN Links to 5 Branches ---
    ax.text(
        50,
        36.2,
        "DUAL-WAN OSPF AREA 0: Jalur Utama R1 (Solid Biru, Cost 10, 10.255.<N>.0/30)  |  Jalur Backup R2 (Putus-Putus Oranye, Cost 100, 10.255.<N>.4/30)",
        ha="center",
        va="center",
        fontsize=7.6,
        fontweight="bold",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#FEF3C7", edgecolor=AMBER, lw=1.0),
        zorder=6,
    )

    branch_meta = [
        ("SLM — Sleman", "10.1.0.0/16", "10.255.1.x", 2.0),
        ("BTL — Bantul", "10.2.0.0/16", "10.255.2.x", 21.4),
        ("GK — Gunungkidul", "10.3.0.0/16", "10.255.3.x", 40.8),
        ("KP — Kulon Progo", "10.4.0.0/16", "10.255.4.x", 60.2),
        ("YK — Kota YK", "10.5.0.0/16", "10.255.5.x", 79.6),
    ]

    for title, net_cidr, wan_net, bx in branch_meta:
        bw = 18.4
        cx = bx + bw / 2.0
        # WAN Primary (Pusat R1 left trunk exit) and Backup (Pusat R2 right trunk exit)
        ax.plot([29.0, cx - 1.2], [41.5, 30.8], color=SKY, lw=1.5, zorder=2)
        ax.plot([52.0, cx + 1.2], [41.5, 30.8], color=AMBER, lw=1.3, ls="--", zorder=2)

        card = patches.FancyBboxPatch(
            (bx, 3.0), bw, 27.5, boxstyle="round,pad=0.25,rounding_size=1.0", facecolor="#FFFFFF", edgecolor=TEAL, lw=1.3, zorder=2
        )
        ax.add_patch(card)
        _box(ax, bx + 0.8, 25.0, bw - 1.6, 4.3, f"{title}\n{net_cidr}", fc=TEAL, ec=TEAL, tc="#FFFFFF", fs=7.3)
        _box(ax, bx + 2.2, 18.8, bw - 4.4, 4.5, f"Router R1 (2911)\nWAN {wan_net}/30", fc="#F1F5F9", ec=SLATE, fs=6.8)
        _box(ax, bx + 0.8, 12.0, (bw - 2.2) / 2.0, 4.7, "DIST1\nActive .2\nSTP Root", fc="#DBEAFE", ec=BLUE, fs=6.4)
        _box(ax, bx + 1.4 + (bw - 2.2) / 2.0, 12.0, (bw - 2.2) / 2.0, 4.7, "DIST2\nStandby .3\nLACP Po1", fc="#E0E7FF", ec=BLUE, fs=6.4)
        _box(
            ax,
            bx + 0.8,
            4.2,
            bw - 1.6,
            6.0,
            "SW-FO & SW-BO (2960)\n22 End-Device (27 total)\nATM | CCTV | VoIP | WiFi",
            fc="#F8FAFC",
            ec="#64748B",
            fs=6.5,
            bold=False,
        )
        ax.plot([cx - 2.0, cx - 4.0], [18.5, 17.0], color=SKY, lw=1.1, zorder=3)
        ax.plot([cx + 2.0, cx + 4.0], [18.5, 17.0], color=SKY, lw=1.1, zorder=3)
        ax.plot([cx - 4.0, cx - 2.5], [11.7, 10.5], color=BLUE, lw=1.0, zorder=3)
        ax.plot([cx + 4.0, cx + 2.5], [11.7, 10.5], color=BLUE, lw=1.0, zorder=3)

    out_path = OUT_DIR / "diagram_topologi_arsitektur.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return out_path


def _device_style(model: str) -> tuple[str, str, int]:
    """Return (color, marker, size) for a Packet Tracer device model."""
    mapping = {
        "2911": ("#0B2545", "o", 120),
        "2811": ("#0F766E", "o", 110),
        "5506-X": ("#DC2626", "D", 120),
        "3560-24PS": ("#1D4ED8", "s", 95),
        "2960-24TT": ("#0284C7", "s", 70),
        "WLC-2504": ("#0D9488", "P", 90),
        "AccessPoint-PT": ("#059669", "^", 70),
        "Server-PT": ("#7C3AED", "H", 75),
        "Cloud-PT": ("#475569", "8", 110),
        "7960": ("#D97706", "v", 45),
        "Laptop-PT": ("#EC4899", "p", 50),
        "PC-PT": ("#334155", ".", 42),
        "Printer-PT": ("#64748B", ",", 38),
        "WiredEndDevice-PT": ("#B45309", "*", 52),
    }
    return mapping.get(model, ("#475569", "o", 45))


def build_live_pt_map() -> Path:
    snap = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    plan = json.loads((ROOT_DIR / "data" / "layout_plan.json").read_text(encoding="utf-8"))
    devices = snap["devices"]
    links = snap["links"]
    pos = {d["name"]: (d["x"], d["y"]) for d in devices}

    min_x = min(d["x"] for d in devices) - 120
    max_x = max(d["x"] for d in devices) + 150
    min_y = min(d["y"] for d in devices) - 240
    max_y = max(d["y"] for d in devices) + 140

    fig, ax = plt.subplots(figsize=(13.5, 8.2), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#F8FAFC")
    ax.set_xlim(min_x, max_x)
    ax.set_ylim(max_y, min_y)  # Inverted Y to match PT Logical Workspace
    ax.axis("off")

    mid_x = (min_x + max_x) / 2.0
    ax.text(
        mid_x,
        min_y + 55,
        "PETA TOPOLOGI LIVE CISCO PACKET TRACER — BANK MANDORO (189 DEVICE | 216 KABEL TERPASANG)",
        ha="center",
        va="center",
        fontsize=12.0,
        fontweight="bold",
        color=NAVY,
    )
    ax.text(
        mid_x,
        min_y + 115,
        "Diplot langsung sesuai koordinat kanvas terakhir di Packet Tracer (data/topology_snapshot.json)",
        ha="center",
        va="center",
        fontsize=8.3,
        color=SLATE,
    )

    edge_map = {
        "EXT": ("BM-EXT-", "#6B7280"),
        "PUSAT": ("BM-PUSAT-", "#2563EB"),
        "SLM": ("BM-SLM-", "#16A34A"),
        "BTL": ("BM-BTL-", "#CA8A04"),
        "GK": ("BM-GK-", "#EA580C"),
        "KP": ("BM-KP-", "#9333EA"),
        "YK": ("BM-YK-", "#DB2777"),
    }
    for code, (prefix, ec) in edge_map.items():
        b = plan["boxes"][code]
        xs = [d["x"] for d in devices if d["name"].startswith(prefix)]
        ys = [d["y"] for d in devices if d["name"].startswith(prefix)]
        cx = min(xs) - 70
        cy = min(ys) - 65
        cw = (max(xs) + 85) - cx
        ch = (max(ys) + 75) - cy
        rect = patches.FancyBboxPatch(
            (cx, cy), cw, ch, boxstyle="round,pad=4,rounding_size=24", facecolor=b["hex"], edgecolor=ec, lw=1.6, alpha=0.85, zorder=1
        )
        ax.add_patch(rect)
        # Put title inside top-left for wide boxes, or cleanly right-aligned in top-right where R1 isn't
        if code == "EXT":
            ax.text(cx + 22, cy + 26, b["title"], ha="left", va="center", fontsize=8.0, fontweight="bold", color=ec, zorder=2)
        elif code == "PUSAT":
            ax.text(cx + 18, cy - 26, b["title"], ha="left", va="center", fontsize=8.0, fontweight="bold", color=ec, zorder=2)
        else:
            ax.text(cx + 18, cy - 22, b["title"], ha="left", va="center", fontsize=7.8, fontweight="bold", color=ec, zorder=2)

        if code in ("SLM", "BTL", "GK", "KP", "YK"):
            vx = max(xs) - 210
            vy = max(ys) - 35
            vrect = patches.FancyBboxPatch(
                (vx, vy), 275, 100, boxstyle="round,pad=2,rounding_size=10",
                facecolor="none", edgecolor="#DC2626", lw=1.0, ls="--", zorder=2
            )
            ax.add_patch(vrect)
            ax.text(vx + 265, vy + 86, "VAULT", ha="right", va="center", fontsize=6.4, fontweight="bold", color="#DC2626", zorder=2)
        elif code == "PUSAT":
            srect = patches.FancyBboxPatch(
                (2535, 725), 520, 500, boxstyle="round,pad=2,rounding_size=12",
                facecolor="none", edgecolor="#0F766E", lw=1.1, ls="--", zorder=2
            )
            ax.add_patch(srect)
            ax.text(2550, 745, "SERVER / DATA CENTER", fontsize=6.8, fontweight="bold", color="#0F766E", zorder=2)

    # Plot all 216 wired links
    cable_style = {
        "straight": ("#2563EB", "-", 0.85, 0.55),
        "cross": ("#7C3AED", "--", 1.15, 0.80),
        "serial": ("#DC2626", "-", 1.5, 0.70),
    }
    for lnk in links:
        if lnk["d1"] not in pos or lnk["d2"] not in pos:
            continue
        x1, y1 = pos[lnk["d1"]]
        x2, y2 = pos[lnk["d2"]]
        col, ls, lw, alpha = cable_style.get(lnk["type"], ("#64748B", "-", 0.8, 0.6))
        ax.plot([x1, x2], [y1, y2], color=col, linestyle=ls, linewidth=lw, alpha=alpha, zorder=2)

    # Plot all 189 devices
    for d in devices:
        col, marker, sz = _device_style(d["model"])
        ax.scatter(d["x"], d["y"], c=col, marker=marker, s=sz * 0.75, edgecolors="#FFFFFF", linewidths=0.5, zorder=4)

    # Key node labels placed cleanly without overlapping neighbors
    key_labels = {
        "BM-EXT-ISP-RTR": ("ISP-RTR", (0, -28)),
        "BM-EXT-INTERBANK": ("INTERBANK", (0, -28)),
        "BM-EXT-NASABAH": ("NASABAH", (0, -28)),
        "BM-EXT-SRV-BIFAST": ("SRV-BIFAST", (0, -26)),
        "BM-PUSAT-R1": ("R1", (0, -28)),
        "BM-PUSAT-R2": ("R2", (0, -28)),
        "BM-PUSAT-ASA1": ("ASA1", (0, -28)),
        "BM-PUSAT-SRV-WEB": ("DMZ WEB", (0, -28)),
        "BM-PUSAT-CORE1": ("CORE1", (-75, 0)),
        "BM-PUSAT-CORE2": ("CORE2", (75, 0)),
        "BM-PUSAT-CME1": ("CME1", (-62, 0)),
        "BM-PUSAT-WLC1": ("WLC1", (62, 0)),
    }
    for branch_code in ["SLM", "BTL", "GK", "KP", "YK"]:
        key_labels[f"BM-{branch_code}-R1"] = (f"{branch_code}-R1", (85, 0))
        key_labels[f"BM-{branch_code}-DIST1"] = ("DIST1", (-70, 0))
        key_labels[f"BM-{branch_code}-DIST2"] = ("DIST2", (70, 0))
        key_labels[f"BM-{branch_code}-SW-FO"] = ("SW-FO", (-68, 0))
        key_labels[f"BM-{branch_code}-SW-BO"] = ("SW-BO", (68, 0))

    for dname, (label, (dx, dy)) in key_labels.items():
        if dname in pos:
            px, py = pos[dname]
            ax.text(
                px + dx,
                py + dy,
                label,
                fontsize=5.8,
                fontweight="bold",
                color=NAVY,
                ha="center",
                va="center",
                bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor="#CBD5E1", alpha=0.92, lw=0.6),
                zorder=6,
            )

    # Legend in empty top-left space (X: -20..1300, Y: 40..480)
    legend_handles = [
        Line2D([0], [0], color="#2563EB", lw=1.4, label="Copper Straight-Through (163)"),
        Line2D([0], [0], color="#7C3AED", lw=1.5, ls="--", label="Copper Cross-Over (41)"),
        Line2D([0], [0], color="#DC2626", lw=2.0, label="Serial DCE WAN (12)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#0B2545", markersize=7.5, label="Router 2911/2811 (10)"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="#DC2626", markersize=7.0, label="Firewall ASA 5506-X (1)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#1D4ED8", markersize=7.0, label="L3 Switch 3560 (12)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor="#0284C7", markersize=6.5, label="L2 Switch 2960 (17)"),
        Line2D([0], [0], marker="H", color="w", markerfacecolor="#7C3AED", markersize=7.0, label="Server / NVR (16)"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#059669", markersize=7.0, label="AP WiFi / WLC (7)"),
        Line2D([0], [0], marker=".", color="w", markerfacecolor="#334155", markersize=8.5, label="Endpoint / Phone / IoT (126)"),
    ]
    ax.legend(
        handles=legend_handles,
        loc="upper left",
        bbox_to_anchor=(0.01, 0.92),
        ncol=1,
        fontsize=6.6,
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor=BLUE,
        title="Legenda (189 Device, 216 Kabel)",
        title_fontsize=7.3,
    )

    out_path = OUT_DIR / "diagram_topologi_live_pt.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return out_path


def build_fhrp_failover_diagram() -> Path:
    fig, ax = plt.subplots(figsize=(11, 5.0), dpi=200)
    fig.patch.set_facecolor(BG_LIGHT)
    ax.set_facecolor(BG_LIGHT)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    ax.text(
        50,
        95.5,
        "MEKANISME REDUNDANSI FHRP (HSRP v2), RAPID-PVST, LACP & DUAL-WAN OSPF",
        ha="center",
        va="center",
        fontsize=11.5,
        fontweight="bold",
        color=NAVY,
    )
    ax.text(
        50,
        90.5,
        "Pembuktian Live Failover: HSRP Preempt Pusat & Sleman + OSPF Backup Switching (Tahap 2 & Tahap 3)",
        ha="center",
        va="center",
        fontsize=8.3,
        color=SLATE,
    )

    # Left panel: Normal state
    p1 = patches.FancyBboxPatch((2, 6), 46, 80, boxstyle="round,pad=0.3,rounding_size=1.4", facecolor="#FFFFFF", edgecolor=TEAL, lw=1.6, zorder=1)
    ax.add_patch(p1)
    ax.text(25, 82.5, "1. KONDISI NORMAL (JALUR UTAMA AKTIF)", ha="center", fontsize=9.2, fontweight="bold", color=TEAL)

    _box(ax, 15, 68, 20, 9.5, "Data Center / Edge Utama\nBM-PUSAT-R1 (WAN1)\n10.255.<N>.1/30", fc=NAVY, ec=NAVY, tc="#FFFFFF", fs=7.0, radius=0.6)
    _box(ax, 4.0, 45.5, 17.5, 11.5, "CORE1 / DIST1\nHSRP ACTIVE (.2)\nPriority 110 + Preempt\nSTP Root (4096)", fc="#DCFCE7", ec=TEAL, tc="#064E3B", fs=6.8, radius=0.6)
    _box(ax, 28.5, 45.5, 17.5, 11.5, "CORE2 / DIST2\nHSRP STANDBY (.3)\nPriority 100 + Preempt\nSTP Secondary (8192)", fc="#F1F5F9", ec=SLATE, fs=6.8, radius=0.6)
    _box(ax, 8.0, 26, 34, 8.8, "VIP Gateway FHRP: 10.<N>.<VLAN>.1\nSwitch Akses (SW-FO / SW-BO / SW-OPS)", fc="#DBEAFE", ec=BLUE, fs=7.1, radius=0.6)
    _box(ax, 6.0, 9.5, 38, 10.5, "Klien PC Teller / CS / ATM / VoIP\nTrafik Utama via DIST1 -> R1 Se0/0/0\nOSPF Cost 10 (Metric 12 ke 10.0.100.0)", fc="#ECFDF5", ec=TEAL, fs=6.9, radius=0.6)

    ax.annotate("", xy=(16, 67.4), xytext=(13.5, 57.5), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.3))
    ax.annotate("", xy=(13.5, 45.0), xytext=(20, 35.3), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.3))
    ax.annotate("", xy=(25, 25.5), xytext=(25, 20.5), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.3))
    ax.plot([22.0, 28.0], [51.5, 51.5], color=PURPLE, lw=2.0)
    ax.plot([22.0, 28.0], [50.0, 50.0], color=PURPLE, lw=2.0)
    ax.text(25.0, 54.4, "Po1\nLACP", ha="center", va="center", fontsize=6.4, fontweight="bold", color=PURPLE)

    # Right panel: Failover state
    p2 = patches.FancyBboxPatch((52, 6), 46, 80, boxstyle="round,pad=0.3,rounding_size=1.4", facecolor="#FFFFFF", edgecolor=AMBER, lw=1.6, zorder=1)
    ax.add_patch(p2)
    ax.text(75, 82.5, "2. KONDISI FAILOVER (TERVERIFIKASI LIVE)", ha="center", fontsize=9.2, fontweight="bold", color=AMBER)

    _box(ax, 54.0, 68, 19.5, 9.5, "WAN1 Se0/0/0 DOWN\n(Shutdown Test Tahap 3)\nJalur Utama Putus", fc="#FEE2E2", ec=RED, tc="#991B1B", fs=6.8, radius=0.6)
    _box(ax, 76.5, 68, 19.5, 9.5, "BM-PUSAT-R2 (WAN2)\nSe0/0/1 (10.255.<N>.5)\nOSPF Cost 100 (m=102)", fc="#FEF3C7", ec=AMBER, tc="#78350F", fs=6.8, radius=0.6)
    _box(ax, 54.5, 45.5, 17.5, 11.5, "CORE1 / DIST1 OFF\n(Power Off Test)\nPriority Hilang", fc="#FEE2E2", ec=RED, tc="#991B1B", fs=6.8, radius=0.6)
    _box(ax, 76.5, 45.5, 19.0, 11.5, "CORE2 / DIST2\nTAKEOVER ACTIVE (.3)\nMenjawab VIP .1 Otomatis\nSTP Root Sementara", fc="#FEF3C7", ec=AMBER, tc="#78350F", fs=6.7, radius=0.6)
    _box(ax, 55.5, 26, 39.0, 8.8, "VIP Gateway Tetap 10.<N>.<VLAN>.1 (Zero Reconfig Client)\nSwitch Akses Meneruskan Trafik Lewat Uplink Gi0/2", fc="#FFF7ED", ec=AMBER, fs=6.7, radius=0.6)
    _box(
        ax,
        54.0,
        8.5,
        42.0,
        12.5,
        "Hasil Uji Nyata:\n• CORE1/DIST1 Off: DIST2/CORE2 Active semua SVI, ping 3/4 (avg 21ms)\n• WAN1 Shut: OSPF pindah ke 10.255.1.5 (m=102), ping 4/4 (avg 39ms)\n• Pulih: HSRP preempt balik ke DIST1/CORE1 & WAN balik ke metric 12",
        fc="#F8FAFC",
        ec=SLATE,
        fs=6.2,
        bold=False,
        radius=0.6,
    )

    ax.annotate("", xy=(86.0, 67.4), xytext=(86.0, 57.5), arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.3))
    ax.annotate("", xy=(85.0, 45.0), xytext=(78.0, 35.3), arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.3))
    ax.annotate("", xy=(75.0, 25.5), xytext=(75.0, 21.5), arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=2.3))

    out_path = OUT_DIR / "diagram_fhrp_failover.png"
    fig.savefig(out_path, dpi=200, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return out_path


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    p1 = build_architecture_diagram()
    p2 = build_live_pt_map()
    p3 = build_fhrp_failover_diagram()
    print("Generated diagrams:")
    for p in (p1, p2, p3):
        print(f" - {p} ({p.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
