# Laporan Diff-Check Konfigurasi Cabang (Tahap 4 — BANK MANDORO)

Baseline pembanding: **Cabang `SLM`** (5 role per cabang, total **20 perbandingan**).
Metode: setiap file hasil generasi dinormalisasi balik ke token placeholder kanonik (`{{BRANCH_CODE}}`, `{{BRANCH_NAME}}`, `10.{{NET_OCTET}}.`, `{{WAN_PRIMARY_IP}}`, `{{WAN_PRIMARY_NET}}`, `{{WAN_BACKUP_IP}}`, `{{WAN_BACKUP_NET}}`), lalu dibandingkan baris-demi-baris terhadap baseline.

| Cabang | Role | Total Baris | Baris Variabel Berbeda (Raw Diff) | Perbedaan Logika (Normalized Diff) | Status |
|---|---|---:|---:|---:|---|
| `BTL` (Bantul) | `R1` | 136 | 54 baris | 0 baris | PASS (0 logic diff) |
| `BTL` (Bantul) | `DIST1` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `BTL` (Bantul) | `DIST2` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `BTL` (Bantul) | `SW-FO` | 240 | 9 baris | 0 baris | PASS (0 logic diff) |
| `BTL` (Bantul) | `SW-BO` | 228 | 9 baris | 0 baris | PASS (0 logic diff) |
| `GK` (Gunungkidul) | `R1` | 136 | 54 baris | 0 baris | PASS (0 logic diff) |
| `GK` (Gunungkidul) | `DIST1` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `GK` (Gunungkidul) | `DIST2` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `GK` (Gunungkidul) | `SW-FO` | 240 | 9 baris | 0 baris | PASS (0 logic diff) |
| `GK` (Gunungkidul) | `SW-BO` | 228 | 9 baris | 0 baris | PASS (0 logic diff) |
| `KP` (Kulon Progo) | `R1` | 136 | 54 baris | 0 baris | PASS (0 logic diff) |
| `KP` (Kulon Progo) | `DIST1` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `KP` (Kulon Progo) | `DIST2` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `KP` (Kulon Progo) | `SW-FO` | 240 | 9 baris | 0 baris | PASS (0 logic diff) |
| `KP` (Kulon Progo) | `SW-BO` | 228 | 9 baris | 0 baris | PASS (0 logic diff) |
| `YK` (Kota Yogyakarta) | `R1` | 136 | 54 baris | 0 baris | PASS (0 logic diff) |
| `YK` (Kota Yogyakarta) | `DIST1` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `YK` (Kota Yogyakarta) | `DIST2` | 285 | 71 baris | 0 baris | PASS (0 logic diff) |
| `YK` (Kota Yogyakarta) | `SW-FO` | 240 | 9 baris | 0 baris | PASS (0 logic diff) |
| `YK` (Kota Yogyakarta) | `SW-BO` | 228 | 9 baris | 0 baris | PASS (0 logic diff) |

## Kesimpulan
- Hasil akhir: **LULUS 100% (0 logic diff di semua 20 perbandingan)**.
- Seluruh perbedaan antar cabang (`BTL`, `GK`, `KP`, `YK` vs `SLM`) hanya mencakup hostname, banner cabang, nama DHCP pool, oktet ke-2 subnet `10.<N>.x`, dan IP WAN `/30` (`10.255.<N>.x`).
