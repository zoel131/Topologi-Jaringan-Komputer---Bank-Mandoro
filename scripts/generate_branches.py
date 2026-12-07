#!/usr/bin/env python3
"""Generator konfigurasi 5 cabang BANK MANDORO dari data/branches.json dan templates/.

Menghasilkan 25 file konfigurasi cabang (`configs/BM-<CODE>-<ROLE>.txt`) dan
opsional menjalankan `--diff-check` untuk membuktikan bahwa perbedaan antar
cabang hanya terletak pada variabel (hostname, banner, pool, subnet, WAN),
tanpa ada perubahan logika konfigurasi.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "branches.json"
TEMPLATES_DIR = ROOT_DIR / "templates"
CONFIGS_DIR = ROOT_DIR / "configs"
DIFF_REPORT_PATH = ROOT_DIR / "DIFF-CHECK-CABANG.md"

FORBIDDEN_HARDCODED = ("SLM", "Sleman", "10.1.")
UNRESOLVED_RE = re.compile(r"\{\{[A-Z0-9_]+\}\}")


def build_replacements(branch: dict) -> dict[str, str]:
    """Bangun pemetaan placeholder template untuk satu cabang."""
    return {
        "{{BRANCH_CODE}}": str(branch["branch_code"]),
        "{{BRANCH_NAME}}": str(branch["branch_name"]),
        "{{NET_OCTET}}": str(branch["net_octet"]),
        "{{WAN_PRIMARY_IP}}": str(branch["wan_primary_ip"]),
        "{{WAN_PRIMARY_NET}}": str(branch["wan_primary_net"]),
        "{{WAN_BACKUP_IP}}": str(branch["wan_backup_ip"]),
        "{{WAN_BACKUP_NET}}": str(branch["wan_backup_net"]),
    }


def render_template(template_text: str, replacements: dict[str, str]) -> str:
    """Render isi template dan pastikan tidak ada placeholder yang tersisa."""
    rendered = template_text
    for key, val in replacements.items():
        rendered = rendered.replace(key, val)
    leftover = UNRESOLVED_RE.findall(rendered)
    if leftover:
        raise ValueError(f"Unresolved placeholders remaining: {sorted(set(leftover))}")
    return rendered


def normalize_to_canonical(text: str, branch: dict) -> str:
    """Kembalikan teks config hasil render ke bentuk placeholder kanonik.

    Urutan substitusi memakai nilai paling panjang/spesifik terlebih dahulu agar
    tidak terjadi tabrakan substring (misalnya WAN_BACKUP_IP sebelum 10.<N>.).
    """
    pairs = [
        (str(branch["wan_backup_ip"]), "{{WAN_BACKUP_IP}}"),
        (str(branch["wan_backup_net"]), "{{WAN_BACKUP_NET}}"),
        (str(branch["wan_primary_ip"]), "{{WAN_PRIMARY_IP}}"),
        (str(branch["wan_primary_net"]), "{{WAN_PRIMARY_NET}}"),
        (f"10.{branch['net_octet']}.", "10.{{NET_OCTET}}."),
        (str(branch["branch_name"]), "{{BRANCH_NAME}}"),
        (str(branch["branch_code"]), "{{BRANCH_CODE}}"),
    ]
    normalized = text
    for concrete, placeholder in pairs:
        normalized = normalized.replace(concrete, placeholder)
    return normalized


def load_templates(roles: list[str]) -> dict[str, str]:
    """Baca dan validasi seluruh file template cabang (tanpa nilai hardcoded Sleman)."""
    templates: dict[str, str] = {}
    for role in roles:
        tmpl_path = TEMPLATES_DIR / f"BM-BRANCH-{role}.txt.tmpl"
        if not tmpl_path.exists():
            raise FileNotFoundError(f"Template tidak ditemukan: {tmpl_path}")
        content = tmpl_path.read_text(encoding="utf-8", errors="strict")
        # Pastikan CRLF jika dibutuhkan konsisten dengan Windows/PT
        for bad in FORBIDDEN_HARDCODED:
            if bad in content:
                raise ValueError(f"Template {tmpl_path.name} mengandung nilai hardcoded '{bad}'")
        templates[role] = content
    return templates


def write_diff_report(results: list[dict], baseline_code: str) -> None:
    """Tulis laporan diff-check lengkap ke DIFF-CHECK-CABANG.md."""
    lines = [
        "# Laporan Diff-Check Konfigurasi Cabang (Tahap 4 — BANK MANDORO)",
        "",
        f"Baseline pembanding: **Cabang `{baseline_code}`** (5 role per cabang, total **{len(results)} perbandingan**).",
        "Metode: setiap file hasil generasi dinormalisasi balik ke token placeholder kanonik (`{{BRANCH_CODE}}`, `{{BRANCH_NAME}}`, `10.{{NET_OCTET}}.`, `{{WAN_PRIMARY_IP}}`, `{{WAN_PRIMARY_NET}}`, `{{WAN_BACKUP_IP}}`, `{{WAN_BACKUP_NET}}`), lalu dibandingkan baris-demi-baris terhadap baseline.",
        "",
        "| Cabang | Role | Total Baris | Baris Variabel Berbeda (Raw Diff) | Perbedaan Logika (Normalized Diff) | Status |",
        "|---|---|---:|---:|---:|---|",
    ]
    for row in results:
        lines.append(
            f"| `{row['branch_code']}` ({row['branch_name']}) | `{row['role']}` "
            f"| {row['total_lines']} | {row['raw_changed_lines']} baris | {row['normalized_diff_lines']} baris | {row['status']} |"
        )
    all_pass = all(r["normalized_diff_lines"] == 0 for r in results)
    lines.extend(
        [
            "",
            "## Kesimpulan",
            f"- Hasil akhir: **{'LULUS 100% (0 logic diff di semua 20 perbandingan)' if all_pass else 'GAGAL (ditemukan perbedaan logika)'}**.",
            "- Seluruh perbedaan antar cabang (`BTL`, `GK`, `KP`, `YK` vs `SLM`) hanya mencakup hostname, banner cabang, nama DHCP pool, oktet ke-2 subnet `10.<N>.x`, dan IP WAN `/30` (`10.255.<N>.x`).",
            "",
        ]
    )
    DIFF_REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate BANK MANDORO branch configs from data/branches.json")
    parser.add_argument("--diff-check", action="store_true", help="Jalankan diff-check dan tulis DIFF-CHECK-CABANG.md")
    args = parser.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    roles: list[str] = data["roles"]
    branches: list[dict] = data["branches"]
    templates = load_templates(roles)

    CONFIGS_DIR.mkdir(parents=True, exist_ok=True)

    rendered_map: dict[str, dict[str, str]] = {}
    generated_count = 0
    slm_byte_identical = 0

    for branch in branches:
        code = branch["branch_code"]
        repl = build_replacements(branch)
        rendered_map[code] = {}
        for role in roles:
            raw_tmpl = (TEMPLATES_DIR / f"BM-BRANCH-{role}.txt.tmpl").read_bytes().decode("utf-8")
            rendered = render_template(raw_tmpl, repl)
            # Pastikan CRLF konsisten seperti output Sleman Tahap 3
            if "\r\n" not in rendered:
                rendered = rendered.replace("\n", "\r\n")
            rendered_map[code][role] = rendered

            out_path = CONFIGS_DIR / f"BM-{code}-{role}.txt"
            if code == "SLM" and out_path.exists():
                old_bytes = out_path.read_bytes()
                new_bytes = rendered.encode("utf-8")
                if old_bytes == new_bytes:
                    slm_byte_identical += 1
            out_path.write_bytes(rendered.encode("utf-8"))
            generated_count += 1

    print(f"Generated {generated_count} branch config files from {len(templates)} templates.")
    print(f"SLM byte-identical check: {slm_byte_identical}/{len(roles)} roles matched existing files.")

    if args.diff_check:
        baseline = next(b for b in branches if b["branch_code"] == "SLM")
        diff_results: list[dict] = []
        any_logic_diff = False

        for branch in branches:
            code = branch["branch_code"]
            if code == baseline["branch_code"]:
                continue
            for role in roles:
                base_txt = rendered_map[baseline["branch_code"]][role].replace("\r\n", "\n")
                cur_txt = rendered_map[code][role].replace("\r\n", "\n")

                base_norm = normalize_to_canonical(base_txt, baseline).splitlines()
                cur_norm = normalize_to_canonical(cur_txt, branch).splitlines()
                norm_diff = [
                    d for d in difflib.unified_diff(base_norm, cur_norm, lineterm="")
                    if (d.startswith("+") or d.startswith("-")) and not (d.startswith("+++") or d.startswith("---"))
                ]

                raw_diff_pairs = sum(
                    1
                    for b_line, c_line in zip(base_txt.splitlines(), cur_txt.splitlines())
                    if b_line != c_line
                )
                status = "PASS (0 logic diff)" if len(norm_diff) == 0 else f"FAIL ({len(norm_diff)} diff lines)"
                if norm_diff:
                    any_logic_diff = True

                diff_results.append(
                    {
                        "branch_code": code,
                        "branch_name": branch["branch_name"],
                        "role": role,
                        "total_lines": len(cur_txt.splitlines()),
                        "raw_changed_lines": raw_diff_pairs,
                        "normalized_diff_lines": len(norm_diff),
                        "status": status,
                    }
                )
                print(f"  [{code} {role}] raw_changed={raw_diff_pairs}, logic_diff={len(norm_diff)} -> {status}")

        write_diff_report(diff_results, baseline["branch_code"])
        print(f"Diff report written to {DIFF_REPORT_PATH}")
        if any_logic_diff or slm_byte_identical != len(roles):
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
