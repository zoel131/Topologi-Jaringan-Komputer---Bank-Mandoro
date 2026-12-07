# Panduan Layanan Server & Wireless Kantor Pusat BANK MANDORO

Dokumen ini melengkapi konfigurasi perangkat jaringan di folder `configs/` untuk seluruh server, layanan, dan perangkat nirkabel di **Kantor Pusat (`10.0.0.0/16`)**.

## 1. Alamat Statik Server & Infrastruktur

| Perangkat | Model PT | VLAN | IP Address | Subnet Mask | Gateway | DNS Server |
|---|---|---:|---|---|---|---|
| `BM-PUSAT-SRV-DHCPDNS` | `Server-PT` | 100 | `10.0.100.10` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-CORE` | `Server-PT` | 100 | `10.0.100.20` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-DB` | `Server-PT` | 100 | `10.0.100.21` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-ATMSW` | `Server-PT` | 100 | `10.0.100.30` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-MAIL` | `Server-PT` | 100 | `10.0.100.31` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-FILE` | `Server-PT` | 100 | `10.0.100.32` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-SYSLOG` | `Server-PT` | 100 | `10.0.100.33` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-BACKUP` | `Server-PT` | 100 | `10.0.100.34` | `255.255.255.0` | `10.0.100.1` | `10.0.100.10` |
| `BM-PUSAT-SRV-WEB` | `Server-PT` | 150 (DMZ) | `10.0.150.10` | `255.255.255.0` | `10.0.150.1` | `10.0.100.10` |
| `BM-PUSAT-NVR1` | `Server-PT` | 50 | `10.0.50.10` | `255.255.255.0` | `10.0.50.1` | `10.0.100.10` |
| `BM-EXT-SRV-BIFAST` | `Server-PT` | Eksternal | `172.16.100.10` | `255.255.255.0` | `172.16.100.1` | — |
| `BM-EXT-NASABAH` | `PC-PT` | Eksternal | `192.0.2.10` | `255.255.255.0` | `192.0.2.1` | — |

## 2. DHCP Pool pada `BM-PUSAT-SRV-DHCPDNS` (`10.0.100.10`)

Seluruh pool menggunakan Mask `255.255.255.0`, DNS `10.0.100.10`, Start IP `.50`, dan Max Users `150` (`.50–.199`):

| Nama Pool | Gateway | Start IP | TFTP Server (Option 150) | Keterangan |
|---|---|---|---|---|
| `PUSAT-VLAN10-TELLER` | `10.0.10.1` | `10.0.10.50` | — | PC Teller & Operasional |
| `PUSAT-VLAN20-CS` | `10.0.20.1` | `10.0.20.50` | `10.0.60.10` | PC CS & port data IP Phone CS |
| `PUSAT-VLAN30-KREDIT` | `10.0.30.1` | `10.0.30.50` | — | PC Kredit / Marketing |
| `PUSAT-VLAN50-CCTV` | `10.0.50.1` | `10.0.50.50` | — | IP Camera |
| `PUSAT-VLAN60-VOIP` | `10.0.60.1` | `10.0.60.50` | `10.0.60.10` | IP Phone 7960 (registrasi ke CME1) |
| `PUSAT-VLAN70-PRINTER` | `10.0.70.1` | `10.0.70.50` | — | Printer jaringan |
| `PUSAT-VLAN80-GUEST` | `10.0.80.1` | `10.0.80.50` | — | WiFi Ruang Rapat / Guest |
| `PUSAT-VLAN110-DIREKSI` | `10.0.110.1` | `10.0.110.50` | `10.0.60.10` | PC Direksi & port data IP Phone |
| `PUSAT-VLAN120-ITNOC` | `10.0.120.1` | `10.0.120.50` | — | PC Admin IT / NOC |
| `PUSAT-VLAN130-KEU` | `10.0.130.1` | `10.0.130.50` | — | PC Keuangan |
| `PUSAT-VLAN140-HRD` | `10.0.140.1` | `10.0.140.50` | — | PC HRD |
| `PUSAT-VLAN160-SEC` | `10.0.160.1` | `10.0.160.50` | — | RFID, Alarm/Sensor, Panic Button |

> **Catatan PT 8.x:** Untuk pool VoIP (`VLAN 60`), isian `TFTP Server = 10.0.60.10` dapat diatur di tab **Services > DHCP** pada GUI `BM-PUSAT-SRV-DHCPDNS` apabila API script PT belum mengisi field TFTP.

## 3. DNS Records (`BM-PUSAT-SRV-DHCPDNS`)

| Hostname | Type | IP Address |
|---|---|---|
| `core.bankmandoro.co.id` | A | `10.0.100.20` |
| `db.bankmandoro.co.id` | A | `10.0.100.21` |
| `ebanking.bankmandoro.co.id` | A | `10.0.150.10` |
| `atmsw.bankmandoro.co.id` | A | `10.0.100.30` |
| `mail.bankmandoro.co.id` | A | `10.0.100.31` |
| `file.bankmandoro.co.id` | A | `10.0.100.32` |
| `syslog.bankmandoro.co.id` | A | `10.0.100.33` |
| `dns.bankmandoro.co.id` | A | `10.0.100.10` |

## 4. Layanan Aplikasi Server Lainnya

- **`BM-PUSAT-SRV-WEB` (`10.0.150.10`)**: HTTP/HTTPS ON, halaman `index.html` Portal Internet/Mobile Banking Bank Mandoro. Diakses dari luar melalui IP publik `203.0.113.10` (NAT via `BM-PUSAT-R1` → `BM-PUSAT-ASA1` → DMZ).
- **`BM-PUSAT-SRV-CORE` (`10.0.100.20`)**: HTTP/HTTPS ON, portal aplikasi Core Banking internal.
- **`BM-PUSAT-SRV-MAIL` (`10.0.100.31`)**: SMTP & POP3 ON, domain `bankmandoro.co.id`, akun uji `teller` & `cs`.
- **`BM-PUSAT-SRV-FILE` (`10.0.100.32`)**: FTP ON, akun `backup` / `admin` untuk arsip konfigurasi.
- **`BM-PUSAT-SRV-SYSLOG` (`10.0.100.33`)**: Syslog ON, menerima log dari seluruh router dan multilayer switch (`logging host 10.0.100.33`).

## 5. Wireless LAN Controller (`BM-PUSAT-WLC1`) & AP Ruang Rapat

- `BM-PUSAT-WLC1` (`WLC-2504`) terhubung ke `BM-PUSAT-SW-SRV Fa0/10` (Trunk VLAN 80, 90, 110; Native 90).
  - **Konfigurasi GUI WLC (Management > Interfaces):** Management IP `10.0.90.20/24`, Gateway `10.0.90.1`, VLAN `0` (untagged native 90); WLAN `Mandoro-Guest` pada interface VLAN `80`.
- `BM-PUSAT-AP1` (`AccessPoint-PT`) terhubung ke `BM-PUSAT-SW-CORP Fa0/13` (Access VLAN 80) agar laptop di Ruang Rapat (`BM-PUSAT-LAP-RAPAT`) langsung mendapat IP DHCP VLAN 80 (`10.0.80.x`) secara stabil di Packet Tracer.
