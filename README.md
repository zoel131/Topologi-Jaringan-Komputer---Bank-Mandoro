# BANK MANDORO — Proyek Final Jaringan Komputer 2 (Cisco Packet Tracer 8.x)

Arsitektur jaringan enterprise multi-cabang **BANK MANDORO** (**Kantor Pusat Kota Yogyakarta** + **Eksternal ISP/Interbank** + **5 Cabang DIY**: Sleman, Bantul, Gunungkidul, Kulon Progo, dan Kota Yogyakarta) dibangun untuk memenuhi seluruh syarat wajib mata kuliah *Jaringan Komputer 2* sekaligus memodelkan perangkat operasional perbankan secara realistis (`189` device `BM-*`, `216` kabel terpasang, `12` asosiasi WiFi, dan `39` file konfigurasi perangkat jaringan).

---

## 1. Struktur Direktori Proyek

| File / Folder | Fungsi |
|---|---|
| [`README.md`](README.md) | Panduan lengkap arsitektur, cara menjalankan script, import ke Packet Tracer, layout visual, & pengganti perangkat PT 8.x |
| [`LAPORAN-DAN-PANDUAN-DEMO.md`](LAPORAN-DAN-PANDUAN-DEMO.md) | Laporan lengkap (skema IP, tabel VLAN, aturan mekanis, redundansi FHRP/STP/LACP/OSPF, struktur slide presentasi, & skenario live demo) |
| [`TABEL-TOPOLOGI-DAN-KONEKSI.md`](TABEL-TOPOLOGI-DAN-KONEKSI.md) | Inventori seluruh `189` device `BM-*` (model, koordinat canvas, modul) & tabel koneksi lengkap `216` kabel port-ke-port |
| [`CHECKLIST-SYARAT-DOSEN.md`](CHECKLIST-SYARAT-DOSEN.md) | Matriks pemenuhan 7 syarat wajib dosen & bukti implementasi/verifikasi |
| [`CHECKLIST-UJI-LENGKAP.md`](CHECKLIST-UJI-LENGKAP.md) | Rekap checklist uji terpadu: Pusat + Eksternal + Sleman + 4 Cabang (`BTL`, `GK`, `KP`, `YK`) + Failover |
| [`CHECKLIST-UJI-PUSAT.md`](CHECKLIST-UJI-PUSAT.md) | Log hasil uji detail Tahap 2 (Kantor Pusat & DMZ/ASA/Eksternal) |
| [`CHECKLIST-UJI-SLEMAN.md`](CHECKLIST-UJI-SLEMAN.md) | Log hasil uji detail Tahap 3 (Cabang template Sleman + failover WAN/HSRP) |
| [`CHECKLIST-UJI-4-CABANG.md`](CHECKLIST-UJI-4-CABANG.md) | Log hasil uji detail Tahap 4 (Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta + cross-branch) |
| [`DIFF-CHECK-CABANG.md`](DIFF-CHECK-CABANG.md) | Bukti `0 logic diff` di `20/20` perbandingan konfigurasi antar cabang |
| [`BM-PUSAT-SERVERS-AND-WLC.md`](BM-PUSAT-SERVERS-AND-WLC.md) | Spesifikasi IP statik server, 12 DHCP pool, DNS records, layanan HTTP/Mail/FTP/Syslog, & WLC/AP |
| [`data/branches.json`](data/branches.json) | Sumber data tunggal (single source of truth) untuk ke-5 cabang (`SLM`, `BTL`, `GK`, `KP`, `YK`) |
| [`data/topology_snapshot.json`](data/topology_snapshot.json) | Snapshot JSON eksak topologi live (`189` device, `216` kabel) |
| [`templates/`](templates/) | 5 file template IOS cabang bervariabel (`{{BRANCH_CODE}}`, `{{NET_OCTET}}`, `{{WAN_*}}`, tanpa hardcoded Sleman) |
| [`configs/`](configs/) | **39** file konfigurasi per perangkat (`BM-EXT-*`, `BM-PUSAT-*`, `BM-{SLM,BTL,GK,KP,YK}-*`) |
| [`scripts/generate_branches.py`](scripts/generate_branches.py) | Generator 25 file konfigurasi cabang dari `data/branches.json` + `--diff-check` |
| [`scripts/build_ptbuilder.py`](scripts/build_ptbuilder.py) | Generator `ptbuilder_topology.js`, `ptbuilder_push_configs.js`, & `TABEL-TOPOLOGI-DAN-KONEKSI.md` |
| [`scripts/ptbuilder_topology.js`](scripts/ptbuilder_topology.js) | Script PT Script Engine / PTBuilder untuk menaruh `189` device, modul, `216` kabel, IP statik/DHCP, & label canvas |
| [`scripts/ptbuilder_push_configs.js`](scripts/ptbuilder_push_configs.js) | Script PT Script Engine / PTBuilder untuk push seluruh `39` konfigurasi IOS/ASA + `write memory` |
| `BANK-MANDORO-FINAL.pkt.pka` | File arsip topologi final Packet Tracer yang disimpan langsung dari sesi live *(lihat catatan `.pkt` di bawah)* |

---

## 2. Langkah Menjalankan Script Python

Persyaratan: **Python 3.10+** (tanpa paket eksternal/pip).

1. **Generate ulang 25 file config cabang & verifikasi `0 logic diff`:**
   ```bash
   python scripts/generate_branches.py --diff-check
   ```
   Output yang diharapkan:
   - `Generated 25 branch config files from 5 templates.`
   - `SLM byte-identical check: 5/5 roles matched existing files.`
   - `PASS (0 logic diff)` untuk seluruh `20` perbandingan (`BTL`, `GK`, `KP`, `YK` vs `SLM`) dan memperbarui [`DIFF-CHECK-CABANG.md`](DIFF-CHECK-CABANG.md).

2. **Regenerasi script PTBuilder JS & tabel koneksi dari snapshot JSON + configs:**
   ```bash
   python scripts/build_ptbuilder.py
   ```
   Output yang diharapkan:
   - Memperbarui [`scripts/ptbuilder_topology.js`](scripts/ptbuilder_topology.js), [`scripts/ptbuilder_push_configs.js`](scripts/ptbuilder_push_configs.js), dan [`TABEL-TOPOLOGI-DAN-KONEKSI.md`](TABEL-TOPOLOGI-DAN-KONEKSI.md).

> **Aturan Maintenance:** Jangan pernah mengedit `configs/BM-{SLM,BTL,GK,KP,YK}-*.txt` secara manual. Bila ada perbaikan, edit file di `templates/`, lalu jalankan `generate_branches.py --diff-check` dan `build_ptbuilder.py`.

---

## 3. Cara Membuka / Import ke Cisco Packet Tracer 8.x

### Opsi A — Buka File Hasil Live Build Langsung
1. Buka file `BANK-MANDORO-FINAL.pkt.pka` di Cisco Packet Tracer 8.x.
2. *(Catatan penting jika PT terbuka dalam mode Activity Wizard):* File `BANK-MANDORO-FINAL.pkt.pka` (`756.952` byte) tersimpan otomatis dengan ekstensi `.pkt.pka` karena ekstensi MCP Control Center bekerja dari konteks Activity Wizard. Untuk menghasilkan file `.pkt` murni siap kumpul ke dosen, buka menu **Extensions -> Activity Wizard -> Exit** (atau klik **File -> Save As -> pilih tipe Packet Tracer File (`*.pkt`)**) dan simpan sebagai `BANK-MANDORO-FINAL.pkt`.
3. Karena canvas 189 perangkat berdimensi lebar, gunakan **Fit to Workspace** atau tekan **`Ctrl + Alt + R`** / toolbar zoom out untuk melihat seluruh cluster, lalu lakukan screenshot via **File -> Print** atau **Snipping Tool** *(bridge screenshot MCP sebelumnya timeout pada ukuran gambar kanvas penuh 189 device)*.

### Opsi B — Bangun Ulang dari Nol via Script PTBuilder / Script Engine JS
1. Buka **Blank Topology** di Cisco Packet Tracer 8.x.
2. Buka jendela **Script Engine / PTBuilder** (`Extensions > MCP BUILDER` atau environment PTBuilder yang menyediakan fungsi `addDevice`, `addModule`, `addLink`, `configurePcIp`, `configureIosDevice`).
3. Jalankan [`scripts/ptbuilder_topology.js`](scripts/ptbuilder_topology.js) untuk menaruh **189 device**, memasang modul (`HWIC-2T`, `IP_PHONE_POWER_ADAPTER`, `PT-LAPTOP-NM-1W`), memasang **216 kabel**, mengisi IP statik server/NVR, mengaktifkan DHCP client, serta meletakkan catatan cluster.
4. Jalankan [`scripts/ptbuilder_push_configs.js`](scripts/ptbuilder_push_configs.js) untuk mendorong seluruh **39 konfigurasi** ke CLI perangkat dan menyimpan (`write memory`). *(Opsional: ubah `TARGET_PREFIXES = ['BM-SLM-']` bila ingin menguji per cluster saja).*
5. Lakukan penyesuaian GUI pada Server, AP/WLC, dan Laptop WiFi sesuai [`BM-PUSAT-SERVERS-AND-WLC.md`](BM-PUSAT-SERVERS-AND-WLC.md):
   - **AP Cabang (`BM-{SLM,BTL,GK,KP,YK}-AP-GUEST`)**: aktifkan *MAC Address Filter (Allow only listed)* untuk MAC `Wireless0` masing-masing `LAP-GUEST` cabang agar tidak roaming ke AP cabang lain pada SSID `'Default'`.
   - **Server Pusat (`BM-PUSAT-SRV-DHCPDNS`, `WEB`, `CORE`, `MAIL`, `FILE`, `SYSLOG`)**: verifikasi tab **Services** (DHCP pool + Option 150 `10.0.60.10`, DNS A records, HTTP/HTTPS halaman Portal Bank Mandoro, Mail, FTP, Syslog).
   - **WLC (`BM-PUSAT-WLC1`)**: Management IP `10.0.90.20/24`, Gateway `10.0.90.1`, WLAN `Mandoro-Guest` pada VLAN `80`.

### Opsi C — Import CLI Manual Per Perangkat
1. Pasang perangkat dan kabel sesuai [`TABEL-TOPOLOGI-DAN-KONEKSI.md`](TABEL-TOPOLOGI-DAN-KONEKSI.md).
2. Buka masing-masing file di folder [`configs/`](configs/), lalu paste ke mode `enable` (atau jalankan `copy tftp running-config` / terminal CLI) diikuti `write memory`.

---

## 4. Saran Layout Visual di Packet Tracer

Topologi live ditata dalam **grid cluster geografis** agar mudah dibaca saat presentasi & demo dosen:

| Cluster | Area Koordinat Canvas `(X, Y)` | Posisi Label Judul | Isi Utama |
|---|---|---|---|
| **Eksternal (ISP & Interbank)** | `X: 67..1530, Y: 24..111` (`8` device) | `(40, 5)` | `BM-EXT-CLOUD-ISP`, `ISP-RTR`, `NASABAH`, `BIFAST`, `INTERBANK`, `SRV-BIFAST`, `CARDNET`, `ATMBERSAMA` |
| **Kantor Pusat (`BM-PUSAT-`)** | `X: 37..1738, Y: 119..584` (`46` device) | `(40, 115)` | `R1/R2`, `ASA1`, `CORE1/CORE2`, `CME1`, `WLC1`, 6 Access Switch, 9 Server, Departemen + Fisik Security |
| **Cabang 1 — Sleman (`SLM`)** | `X: 37..1339, Y: 685..1046` (`27` device) | `(60, 675)` | `R1`, `DIST1/2`, `SW-FO/BO`, 22 end-device & VoIP/WiFi/ATM |
| **Cabang 2 — Bantul (`BTL`)** | `X: 1554..2818, Y: 670..1037` (`27` device) | `(1600, 675)` | Identik dengan Sleman (`10.2.x.x`) |
| **Cabang 3 — Gunungkidul (`GK`)** | `X: 14..1278, Y: 1170..1537` (`27` device) | `(60, 1175)` | Identik dengan Sleman (`10.3.x.x`) |
| **Cabang 4 — Kulon Progo (`KP`)** | `X: 1554..2818, Y: 1170..1537` (`27` device) | `(1600, 1175)` | Identik dengan Sleman (`10.4.x.x`) |
| **Cabang 5 — Kota Yogyakarta (`YK`)** | `X: 14..1278, Y: 1670..2037` (`27` device) | `(60, 1675)` | Identik dengan Sleman (`10.5.x.x`) |

**Saran Pemolesan Visual (kotak & warna di toolbar Packet Tracer `Drawing Palette`):**
- **Beri kotak latar (*Draw Rectangle*, *Fill Color*):**
  - **Biru muda:** Kantor Pusat Core & Data Center (`VLAN 100` Server).
  - **Oranye/Kuning muda:** Zona DMZ (`VLAN 150` Web Banking) & Perimeter ASA.
  - **Abu-abu:** Jaringan Eksternal (`ISP / BI-FAST / Nasabah Publik`).
  - **Hijau muda / Cyan / Ungu pastel:** Masing-masing kotak cabang (`SLM`, `BTL`, `GK`, `KP`, `YK`).
- **Tandai zona sensitif:** beri ikon/border merah tipis di area **Vault (`VAULT-CAM`, `VAULT-RFID`)** dan **ATM/CDM (`VLAN 85`)** untuk menekankan isolasi ACL saat demo.
- **Usulan Versi Ringan (bila PC/Laptop presentasi memiliki RAM <= 8 GB):**
  Topologi penuh berjalan dengan `189` device (`~3.3 GB` RAM Packet Tracer). Jika terlalu berat saat live demo:
  1. Pertahankan **seluruh** perangkat inti Pusat (`R1/R2`, `ASA1`, `CORE1/2`, `CME1`, `WLC1`, `SW-*`, server utama `DHCPDNS/CORE/DB/ATMSW/WEB`) dan cabang (`R1`, `DIST1/2`, `SW-FO/BO`).
  2. Gunakan `Pusat + 2 cabang (SLM & BTL)` atau kurangi jumlah host identik di `PC-TELLER`/`CAM`/`Printer` menjadi 1 representatif per VLAN — **semua syarat wajib dosen (VLAN, LACP, Rapid-PVST, HSRP, DAI, DHCP Snooping, Port Security, SSH, ACL, OSPF failover) tetap utuh 100%**.

---

## 5. Pengganti Perangkat & Catatan Limitasi Packet Tracer 8.x

| Kebutuhan Tugas | Representasi di PT 8.x | Penjelasan Teknis |
|---|---|---|
| Perangkat Fisik (RFID Access Control, Alarm Asap/Gerak, Panic Button, Mesin Antrean, TV Display) | `WiredEndDevice-PT` atau `PC-PT` (IP Camera memakai model sesuai ketersediaan `Server-PT`/end-device/IoT PT) | Tidak ada model bank RFID/Panic khusus dengan stack CLI L3/DHCP lengkap selain endpoint standar PT 8.x; seluruhnya tetap terisolasi di `VLAN 50/160/20` dengan DHCP Snooping & Port Security aktif. |
| ATM & CDM | `PC-PT` (`BM-*-ATM1`, `CDM1`) | Mewakili terminal ATM/CDM di `VLAN 85` yang diuji dengan ACL ketat (hanya boleh ke Server ATM Switch `10.0.100.30`). |
| Koneksi Fiber Uplink & WAN Metro-E | `Copper Straight-Through` / `Cross-Over` (`Gi0/1–Gi0/2`) & `Serial DCE` (`HWIC-2T`) | `2960-24TT` tidak memiliki slot modul SFP modular di PT, dan `2911` WAN antar router memakai `HWIC-2T` Serial DCE. Secara logika L2/L3 dan OSPF cost (`10` vs `100`) tetap merepresentasikan uplink backbone Fiber + dual-WAN backup. |
| WiFi Cabang (`AP-GUEST`) | `AccessPoint-PT` dengan *MAC Address Filter* | API client wireless PT 8.x tidak selalu mengisolasi SSID multi-cabang secara andal saat berdekatan; filter MAC per `AP-GUEST` memastikan `LAP-GUEST` setiap cabang terkunci ke AP cabangnya (`10.{1..5}.80.x`). |
| Firewall ASA 5506-X (`BM-PUSAT-ASA1`) | ASA 5506-X + Static NAT DMZ | Command `show run` / parser ASA 5506-X di PT mendukung zona `inside`/`dmz`/`outside`, `nat static`, `access-list` masuk DMZ/Outside, dan inspeksi ICMP (`policy-map global_policy`). |
