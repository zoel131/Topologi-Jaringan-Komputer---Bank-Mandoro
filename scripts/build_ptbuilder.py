#!/usr/bin/env python3
"""Generate PTBuilder / Packet Tracer Script Engine JS & Connection Table.

Reads:
  - data/topology_snapshot.json (189 BM-* devices, 216 wired links)
  - data/branches.json
  - configs/BM-*.txt (39 IOS/ASA config files)

Writes:
  - scripts/ptbuilder_topology.js
  - scripts/ptbuilder_push_configs.js
  - TABEL-TOPOLOGI-DAN-KONEKSI.md
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = ROOT_DIR / "data" / "topology_snapshot.json"
BRANCHES_PATH = ROOT_DIR / "data" / "branches.json"
CONFIGS_DIR = ROOT_DIR / "configs"

OUT_TOPO_JS = ROOT_DIR / "scripts" / "ptbuilder_topology.js"
OUT_PUSH_JS = ROOT_DIR / "scripts" / "ptbuilder_push_configs.js"
OUT_TABLE_MD = ROOT_DIR / "TABEL-TOPOLOGI-DAN-KONEKSI.md"

STATIC_HOST_META: dict[str, tuple[str, str, str, str]] = {
    "BM-PUSAT-SRV-DHCPDNS": ("10.0.100.10", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-CORE": ("10.0.100.20", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-DB": ("10.0.100.21", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-ATMSW": ("10.0.100.30", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-MAIL": ("10.0.100.31", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-FILE": ("10.0.100.32", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-SYSLOG": ("10.0.100.33", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-BACKUP": ("10.0.100.34", "255.255.255.0", "10.0.100.1", "10.0.100.10"),
    "BM-PUSAT-SRV-WEB": ("10.0.150.10", "255.255.255.0", "10.0.150.1", "10.0.100.10"),
    "BM-PUSAT-NVR1": ("10.0.50.10", "255.255.255.0", "10.0.50.1", "10.0.100.10"),
    "BM-EXT-SRV-BIFAST": ("172.16.100.10", "255.255.255.0", "172.16.100.1", "0.0.0.0"),
    "BM-EXT-NASABAH": ("192.0.2.10", "255.255.255.0", "192.0.2.1", "0.0.0.0"),
    "BM-SLM-NVR1": ("10.1.50.10", "255.255.255.0", "10.1.50.1", "10.0.100.10"),
    "BM-BTL-NVR1": ("10.2.50.10", "255.255.255.0", "10.2.50.1", "10.0.100.10"),
    "BM-GK-NVR1": ("10.3.50.10", "255.255.255.0", "10.3.50.1", "10.0.100.10"),
    "BM-KP-NVR1": ("10.4.50.10", "255.255.255.0", "10.4.50.1", "10.0.100.10"),
    "BM-YK-NVR1": ("10.5.50.10", "255.255.255.0", "10.5.50.1", "10.0.100.10"),
}

CABLE_LABEL_MAP = {
    "straight": "Copper Straight-Through",
    "cross": "Copper Cross-Over",
    "serial": "Serial DCE",
    "fiber": "Fiber",
}

SITE_ORDER = [
    ("BM-EXT-", "Eksternal (ISP, Nasabah Internet, Interbank)"),
    ("BM-PUSAT-", "Kantor Pusat Yogyakarta (10.0.0.0/16)"),
    ("BM-SLM-", "Cabang Sleman (10.1.0.0/16)"),
    ("BM-BTL-", "Cabang Bantul (10.2.0.0/16)"),
    ("BM-GK-", "Cabang Gunungkidul (10.3.0.0/16)"),
    ("BM-KP-", "Cabang Kulon Progo (10.4.0.0/16)"),
    ("BM-YK-", "Cabang Kota Yogyakarta (10.5.0.0/16)"),
]


def site_group_key(name: str) -> tuple[int, str]:
    for idx, (prefix, _) in enumerate(SITE_ORDER):
        if name.startswith(prefix):
            return (idx, name)
    return (99, name)


def build_modules_spec(devices: list[dict]) -> list[dict]:
    """Return ordered hardware module actions matching the live PT topology."""
    modules: list[dict] = []
    for d in devices:
        name = d["name"]
        model = d["model"]
        extra_ports = d.get("extra_ports") or []
        if model == "2911":
            # Every router carrying Serial0/x/x ports uses HWIC-2T in the matching WIC slot
            slots = sorted({p.replace("Serial", "").rsplit("/", 1)[0] for p in extra_ports if p.startswith("Serial")})
            for slot in slots:
                modules.append({"device": name, "action": "add_wic", "slot": slot, "module": "HWIC-2T"})
        elif model == "7960":
            modules.append({"device": name, "action": "add_power", "slot": "0/0", "type": 11, "module": "IP_PHONE_POWER_ADAPTER"})
        elif model == "Laptop-PT":
            modules.append({"device": name, "action": "swap_wifi", "slot": "0", "type": 9, "module": "PT-LAPTOP-NM-1W"})
    return modules


def build_notes_spec(branches: list[dict]) -> list[dict]:
    notes = [
        {"x": 40, "y": 5, "text": "EKSTERNAL: ISP Public (203.0.113.0/24) & Interbank (172.16.100.0/24)"},
        {"x": 40, "y": 115, "text": "KANTOR PUSAT BANK MANDORO YOGYAKARTA (10.0.0.0/16) | CORE + DMZ + DATA CENTER"},
    ]
    for b in branches:
        ox, oy = b["canvas_offset"]
        notes.append(
            {
                "x": ox + 60,
                "y": oy + 675,
                "text": (
                    f"CABANG {b['branch_code']} - {b['branch_name'].upper()} (10.{b['net_octet']}.0.0/16) | "
                    f"WAN1 {b['wan_primary_net']}/30 ({b['pusat_r1_port']}) | "
                    f"WAN2 {b['wan_backup_net']}/30 ({b['pusat_r2_port']})"
                ),
            }
        )
    return notes


def write_ptbuilder_topology_js(devices: list[dict], links: list[dict], branches: list[dict]) -> None:
    modules = build_modules_spec(devices)
    notes = build_notes_spec(branches)
    static_ips = [
        {"device": name, "ip": vals[0], "mask": vals[1], "gw": vals[2], "dns": vals[3]}
        for name, vals in sorted(STATIC_HOST_META.items())
    ]
    dhcp_hosts = [
        {
            "device": d["name"],
            "iface": "Wireless0" if d["model"] == "Laptop-PT" else ("Vlan60" if d["model"] == "7960" else "FastEthernet0"),
        }
        for d in devices
        if d["model"] in ("PC-PT", "Laptop-PT", "Printer-PT", "WiredEndDevice-PT")
        and d["name"] not in STATIC_HOST_META
    ]

    js_lines = [
        "// =============================================================================",
        "// BANK MANDORO - Packet Tracer / PTBuilder Topology & Cabling Script",
        f"// Auto-generated by scripts/build_ptbuilder.py ({len(devices)} devices, {len(links)} wired links)",
        "// Run inside Packet Tracer via MCP Builder / Script Engine, then run:",
        "//   scripts/ptbuilder_push_configs.js",
        "// =============================================================================",
        "",
        "(function () {",
        "  var net = ipc.network();",
        "  var lw = ipc.appWindow().getActiveWorkspace().getLogicalWorkspace();",
        "  var errors = [];",
        "",
        f"  var DEVICES = {json.dumps([{'name': d['name'], 'model': d['model'], 'x': d['x'], 'y': d['y']} for d in devices], separators=(',', ':'))};",
        f"  var MODULES = {json.dumps(modules, separators=(',', ':'))};",
        f"  var LINKS = {json.dumps(links, separators=(',', ':'))};",
        f"  var STATIC_IPS = {json.dumps(static_ips, separators=(',', ':'))};",
        f"  var DHCP_HOSTS = {json.dumps(dhcp_hosts, separators=(',', ':'))};",
        f"  var NOTES = {json.dumps(notes, separators=(',', ':'))};",
        "",
        "  function log(msg) {",
        "    if (typeof dprint === 'function') { dprint('[BANK-MANDORO] ' + msg); }",
        "  }",
        "",
        "  // 1. Place all 189 named devices at exact logical coordinates",
        "  for (var i = 0; i < DEVICES.length; i++) {",
        "    var item = DEVICES[i];",
        "    try {",
        "      if (!net.getDevice(item.name)) {",
        "        addDevice(item.name, item.model, item.x, item.y);",
        "      }",
        "    } catch (e) {",
        "      errors.push('addDevice ' + item.name + ': ' + e);",
        "    }",
        "  }",
        "",
        "  // 2. Install HWIC-2T router modules, 7960 power adapters, and Laptop wireless NICs",
        "  for (var m = 0; m < MODULES.length; m++) {",
        "    var mod = MODULES[m];",
        "    var dev = net.getDevice(mod.device);",
        "    if (!dev) { errors.push('Missing for module: ' + mod.device); continue; }",
        "    try {",
        "      if (mod.action === 'add_wic') {",
        "        if (typeof addModule === 'function') {",
        "          addModule(mod.device, mod.slot, mod.module);",
        "        } else {",
        "          dev.addModule(mod.slot, 10, mod.module);",
        "        }",
        "      } else if (mod.action === 'add_power') {",
        "        dev.addModule(mod.slot, mod.type, mod.module);",
        "      } else if (mod.action === 'swap_wifi') {",
        "        dev.removeModule(mod.slot);",
        "        dev.addModule(mod.slot, mod.type, mod.module);",
        "      }",
        "    } catch (e) {",
        "      errors.push('module ' + mod.device + ' ' + mod.module + ': ' + e);",
        "    }",
        "  }",
        "",
        "  // 3. Create all 216 wired links",
        "  for (var k = 0; k < LINKS.length; k++) {",
        "    var lnk = LINKS[k];",
        "    try {",
        "      addLink(lnk.d1, lnk.p1, lnk.d2, lnk.p2, lnk.type);",
        "    } catch (e) {",
        "      errors.push('addLink ' + lnk.d1 + ':' + lnk.p1 + ' <-> ' + lnk.d2 + ':' + lnk.p2 + ': ' + e);",
        "    }",
        "  }",
        "",
        "  // 4. Assign static IPs on servers, NVRs, and external test host",
        "  for (var s = 0; s < STATIC_IPS.length; s++) {",
        "    var st = STATIC_IPS[s];",
        "    try {",
        "      if (typeof configurePcIp === 'function') {",
        "        configurePcIp(st.device, { mode: 'static', ip: st.ip, mask: st.mask, gateway: st.gw, dns: st.dns });",
        "      } else {",
        "        var sdev = net.getDevice(st.device);",
        "        if (sdev) {",
        "          var sp = sdev.getPort('FastEthernet0');",
        "          if (sp) sp.setIpSubnetMask(st.ip, st.mask);",
        "          if (sdev.setDefaultGateway) sdev.setDefaultGateway(st.gw);",
        "          if (sdev.setDnsServerIp && st.dns !== '0.0.0.0') sdev.setDnsServerIp(st.dns);",
        "        }",
        "      }",
        "    } catch (e) {",
        "      errors.push('staticIp ' + st.device + ': ' + e);",
        "    }",
        "  }",
        "",
        "  // 5. Enable DHCP client mode on internal endpoints",
        "  for (var h = 0; h < DHCP_HOSTS.length; h++) {",
        "    var dh = DHCP_HOSTS[h];",
        "    try {",
        "      if (typeof configurePcIp === 'function') {",
        "        configurePcIp(dh.device, { mode: 'dhcp', interface: dh.iface });",
        "      } else {",
        "        var hdev = net.getDevice(dh.device);",
        "        var hp = hdev ? hdev.getPort(dh.iface) : null;",
        "        if (hp && hp.setDhcpClientFlag) hp.setDhcpClientFlag(true);",
        "      }",
        "    } catch (e) {",
        "      errors.push('dhcp ' + dh.device + ': ' + e);",
        "    }",
        "  }",
        "",
        "  // 6. Add canvas cluster notes",
        "  for (var n = 0; n < NOTES.length; n++) {",
        "    try {",
        "      if (lw && lw.addNote) lw.addNote(NOTES[n].x, NOTES[n].y, 0, NOTES[n].text);",
        "    } catch (e) {",
        "      errors.push('note ' + n + ': ' + e);",
        "    }",
        "  }",
        "",
        "  log('Topology done. Devices=' + DEVICES.length + ', Links=' + LINKS.length + ', Errors=' + errors.length);",
        "  if (typeof reportResult === 'function') {",
        "    reportResult(JSON.stringify({ devices: DEVICES.length, modules: MODULES.length, links: LINKS.length, errors: errors }));",
        "  }",
        "})();",
        "",
    ]
    OUT_TOPO_JS.write_text("\n".join(js_lines), encoding="utf-8")


def parse_config_commands(path: Path) -> list[str]:
    cmds: list[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped == "!":
            continue
        cmds.append(raw_line.rstrip())
    return cmds


def write_ptbuilder_push_configs_js() -> int:
    config_files = sorted(CONFIGS_DIR.glob("BM-*.txt"), key=lambda p: site_group_key(p.stem))
    payload = [{"device": p.stem, "commands": parse_config_commands(p)} for p in config_files]

    js_lines = [
        "// =============================================================================",
        "// BANK MANDORO - Packet Tracer IOS/ASA Config Push Script",
        f"// Auto-generated by scripts/build_ptbuilder.py ({len(payload)} device config files)",
        "// Optional: set TARGET_PREFIXES = ['BM-SLM-'] to push only one cluster.",
        "// =============================================================================",
        "",
        "(function () {",
        "  var TARGET_PREFIXES = []; // empty = push all 39 configured network devices",
        "  var SAVE_NVRAM = true;",
        f"  var CONFIGS = {json.dumps(payload, separators=(',', ':'))};",
        "",
        "  function matchesFilter(name) {",
        "    if (!TARGET_PREFIXES || TARGET_PREFIXES.length === 0) return true;",
        "    for (var i = 0; i < TARGET_PREFIXES.length; i++) {",
        "      if (name.indexOf(TARGET_PREFIXES[i]) === 0) return true;",
        "    }",
        "    return false;",
        "  }",
        "",
        "  var net = ipc.network();",
        "  var results = [];",
        "",
        "  for (var i = 0; i < CONFIGS.length; i++) {",
        "    var entry = CONFIGS[i];",
        "    if (!matchesFilter(entry.device)) continue;",
        "    var dev = net.getDevice(entry.device);",
        "    if (!dev) { results.push({ device: entry.device, status: 'MISSING' }); continue; }",
        "    try {",
        "      var cmds = entry.commands.slice();",
        "      if (SAVE_NVRAM) cmds.push('write memory');",
        "      if (typeof configureIosDevice === 'function') {",
        "        configureIosDevice(entry.device, cmds);",
        "        results.push({ device: entry.device, lines: cmds.length, status: 'OK' });",
        "      } else {",
        "        var cli = dev.getCommandLine();",
        "        cli.enterCommand('enable');",
        "        for (var c = 0; c < cmds.length; c++) {",
        "          cli.enterCommand(cmds[c]);",
        "        }",
        "        results.push({ device: entry.device, lines: cmds.length, status: 'SENT' });",
        "      }",
        "    } catch (e) {",
        "      results.push({ device: entry.device, status: 'ERROR: ' + e });",
        "    }",
        "  }",
        "",
        "  if (typeof reportResult === 'function') {",
        "    reportResult(JSON.stringify({ pushed: results.length, results: results }));",
        "  }",
        "})();",
        "",
    ]
    OUT_PUSH_JS.write_text("\n".join(js_lines), encoding="utf-8")
    return len(payload)


def write_topology_and_connection_table(devices: list[dict], links: list[dict]) -> None:
    grouped: dict[str, list[dict]] = {label: [] for _, label in SITE_ORDER}
    for d in sorted(devices, key=lambda x: site_group_key(x["name"])):
        placed = False
        for prefix, label in SITE_ORDER:
            if d["name"].startswith(prefix):
                grouped[label].append(d)
                placed = True
                break
        if not placed:
            grouped.setdefault("Lainnya", []).append(d)

    type_counts: dict[str, int] = {}
    for lnk in links:
        label = CABLE_LABEL_MAP.get(lnk["type"], lnk["type"])
        type_counts[label] = type_counts.get(label, 0) + 1

    lines = [
        "# Inventori Perangkat & Tabel Koneksi Port-ke-Port — BANK MANDORO",
        "",
        f"Diekspor langsung dari topologi live Packet Tracer (`data/topology_snapshot.json`):",
        f"- **Total perangkat `BM-*`:** **{len(devices)} device**",
        f"- **Total kabel terpasang:** **{len(links)} kabel** ("
        + ", ".join(f"{k}: `{v}`" for k, v in sorted(type_counts.items()))
        + ") + **12 asosiasi nirkabel (`Antenna`)** untuk 6 Access Point WiFi & laptop.",
        "- *Catatan kabel PT 8.x vs lapangan:* Uplink `DIST ↔ SW-FO/SW-BO`, `CORE ↔ Switch Akses`, dan `R1 ↔ Core/ISP` di Packet Tracer menggunakan port Copper/Gigabit/Serial (`Copper Straight-Through`, `Copper Cross-Over`, `Serial DCE`) sesuai port bawaan `2960-24TT` / `3560-24PS` / `2911`; di implementasi bank nyata, uplink antar gedung/lantai (`Gi0/1–Gi0/2`) dan link WAN menggunakan **Fiber Optic (Single/Multi-mode SFP)**.",
        "",
        "---",
        "",
        "## 1. Daftar Perangkat per Lokasi (`189` Device)",
        "",
    ]

    for _, label in SITE_ORDER:
        site_devs = grouped[label]
        lines.extend(
            [
                f"### {label} (`{len(site_devs)}` device)",
                "",
                "| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |",
                "|---:|---|---|---:|---|",
            ]
        )
        for idx, d in enumerate(site_devs, 1):
            notes = []
            if d["model"] == "2911" and d.get("extra_ports"):
                notes.append(f"{len(d['extra_ports']) // 2}x HWIC-2T")
            elif d["model"] == "7960":
                notes.append("IP_PHONE_POWER_ADAPTER")
            elif d["model"] == "Laptop-PT":
                notes.append("PT-LAPTOP-NM-1W (`Wireless0`)")
            if d["name"] in STATIC_HOST_META:
                notes.append(f"Static `{STATIC_HOST_META[d['name']][0]}`")
            note_str = ", ".join(notes) if notes else "—"
            lines.append(f"| {idx} | `{d['name']}` | `{d['model']}` | `({d['x']}, {d['y']})` | {note_str} |")
        lines.append("")

    sorted_links = sorted(links, key=lambda l: (site_group_key(l["d1"]), l["d1"], l["p1"]))
    lines.extend(
        [
            "---",
            "",
            f"## 2. Tabel Koneksi Port-ke-Port Lengkap (`{len(sorted_links)}` Kabel)",
            "",
            "| No | Perangkat A | Port A | Perangkat B | Port B | Jenis Kabel (PT) | Padanan Fisik |",
            "|---:|---|---|---|---|---|---|",
        ]
    )
    for idx, lnk in enumerate(sorted_links, 1):
        cable = CABLE_LABEL_MAP.get(lnk["type"], lnk["type"])
        phys = cable
        if lnk["type"] == "serial":
            phys = "WAN Fiber / Metro-E (Serial DCE di PT)"
        elif ("CORE" in lnk["d1"] or "DIST" in lnk["d1"] or "CORE" in lnk["d2"] or "DIST" in lnk["d2"]) and (
            lnk["p1"].startswith("Gigabit") or lnk["p2"].startswith("Gigabit")
        ):
            phys = f"{cable} (Uplink Fiber di produksi)"
        lines.append(f"| {idx} | `{lnk['d1']}` | `{lnk['p1']}` | `{lnk['d2']}` | `{lnk['p2']}` | {cable} | {phys} |")
    lines.append("")

    OUT_TABLE_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    snap = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    branches = json.loads(BRANCHES_PATH.read_text(encoding="utf-8"))["branches"]
    devices = snap["devices"]
    links = snap["links"]

    write_ptbuilder_topology_js(devices, links, branches)
    config_count = write_ptbuilder_push_configs_js()
    write_topology_and_connection_table(devices, links)

    print(
        f"Generated PTBuilder scripts & connection table: "
        f"{len(devices)} devices, {len(links)} wired links, {config_count} device configs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
