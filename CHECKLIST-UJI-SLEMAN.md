# Checklist Uji Cabang Sleman — Tahap 3 (BANK MANDORO)

Template cabang diuji melalui **Cabang Sleman (`BM-SLM-*`, `10.1.0.0/16`)**. Semua temuan dan perbaikan wajib diterapkan di `templates/`, lalu di-render ulang ke `configs/BM-SLM-*.txt`.

## A. Verifikasi Layer 2, Redundansi & Routing (CLI)

| No | Perangkat | Perintah Uji | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 1 | `BM-SLM-DIST1` & `DIST2` | `show spanning-tree vlan 10` | `DIST1` Root Bridge (prio `4096`), `DIST2` Secondary (`8192`), mode `rapid-pvst` | [x] Lulus (`DIST1` Root Priority `4106`, mode `rapid-pvst`) |
| 2 | `BM-SLM-DIST1` & `DIST2` | `show etherchannel summary` | `Po1(SU)` dengan member `Fa0/23(P)` dan `Fa0/24(P)` protokol `LACP` | [x] Lulus (`Po1(SU) LACP Fa0/23(P) Fa0/24(P)` di `DIST1` & `DIST2`) |
| 3 | `BM-SLM-DIST1` & `DIST2` | `show standby brief` | `DIST1` **Active** untuk semua 10 SVI (`10..90`), `DIST2` **Standby**, VIP `.1` | [x] Lulus (10 SVI `Active` di `DIST1` / `Standby` di `DIST2`) |
| 4 | `BM-SLM-R1` | `show ip ospf neighbor` | Neighbor `FULL` ke `BM-PUSAT-R1`, `BM-PUSAT-R2`, `DIST1`, dan `DIST2` | [x] Lulus (4 neighbor `FULL`: `10.0.254.11`, `10.0.254.12`, `10.1.254.2`, `10.1.254.3`) |
| 5 | `BM-SLM-R1` | `show ip route` | Rute ke Pusat (`10.0.100.0/24`, `10.0.150.0/24`) lewat `Se0/0/0` (`10.255.1.1`, cost 10) | [x] Lulus (`10.0.100.0` metric `12` & `10.0.150.0` metric `21` via `10.255.1.1` `Se0/0/0`) |
| 6 | `BM-SLM-SW-FO` & `SW-BO` | `show port-security` | Port access aktif berstatus `Secure-up` (`Max 2`, `Sticky`, `Restrict`) | [x] Lulus |
| 7 | `BM-SLM-SW-FO` & `SW-BO` | `show ip dhcp snooping` | Snooping aktif di semua VLAN klien; uplink `Gi0/1–2` berstatus `Trusted` | [x] Lulus |
| 8 | `BM-PUSAT-CME1` | `show ephone` | IP Phone Sleman (`PH-CS1`, `PH-BO1`) berstatus `REGISTERED` via WAN + Option 150 | [x] Lulus (`10.1.60.50` ext `1101` & `10.1.60.52` ext `1004` REGISTERED) |

## B. Verifikasi DHCP & Konektivitas (Sleman & Sleman ↔ Pusat)

| No | Sumber | Tujuan / Perintah | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 9 | Seluruh 9 VLAN Klien Sleman (`10,20,30,40,50,60,70,80,85`) | `ipconfig` / `show ip dhcp binding` | Semua host mendapat IP DHCP `10.1.<VLAN>.50+`, GW `.1`, DNS `10.0.100.10` | [x] Lulus (seluruh 9 VLAN terdistribusi DHCP + `NVR1` statis `10.1.50.10`) |
| 10 | `BM-SLM-PC-TELLER1` (`10.1.10.53`) | `ping 10.1.40.53` (`PC-KACAB`) & `ping 10.0.100.20` (`SRV-CORE`) | Reply sukses antar VLAN Sleman & lintas WAN ke Core Banking Pusat | [x] Lulus (4/4 avg `406ms` & 4/4 avg `243ms`) |
| 11 | `BM-SLM-PC-TELLER1` (`10.1.10.53`) | `nslookup core.bankmandoro.co.id` | DNS resolve ke `10.0.100.20` via `10.0.100.10` | [x] Lulus (`10.0.100.20`) |
| 12 | `BM-SLM-PC-CS1` (`10.1.20.52`) | `ping 10.0.100.20`, browser `http://10.0.100.20`, & `ping 10.1.70.56` (`PRT-CS1`) | Reply sukses ke Core Banking & Printer lokal | [x] Lulus (`10.0.100.20` 4/4 avg `163ms`, `http://10.0.100.20` OK, `10.1.70.56` 4/4 avg `309ms`) |
| 13 | `BM-SLM-ATM1` (`10.1.85.55`) | `ping 10.0.100.30` (`SRV-ATMSW`) | Reply sukses ke Server ATM Switch Pusat | [x] Lulus (4/4 avg `411ms`) |
| 14 | `BM-SLM-CAM1` (`10.1.50.52`) | `ping 10.1.50.10` (`NVR1`) | Reply sukses ke NVR Sleman | [x] Lulus (4/4 reply) |
| 15 | `BM-SLM-LAP-GUEST` (`10.1.80.52`) | Browser `http://10.0.150.10` (Web Banking DMZ) | **SUKSES** menampilkan portal Web Banking DMZ | [x] Lulus (`Bank Mandoro - Internet Banking`, 206 bytes) |

## C. Verifikasi Kebijakan ACL & SSH

| No | Sumber | Tujuan / Aksi | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 16 | `BM-SLM-PC-CS1` (`10.1.20.52`) | `ping 10.1.40.53` (`PC-KACAB`), `ping 10.0.110.50` (`PUSAT-PC-DIREKSI`), `ping 10.0.100.21` (`SRV-DB`) | **GAGAL / Unreachable** (diblokir `ACL-VLAN20-CS`) | [x] Lulus (semua 0/4, `Reply from 10.1.20.2: Destination host unreachable`) |
| 17 | `BM-SLM-ATM1` (`10.1.85.55`) | `ping 10.0.100.20` (`SRV-CORE`) & `ping 10.1.10.53` (`PC-TELLER1`) | **GAGAL / Unreachable** (ATM hanya boleh ke `10.0.100.30`) | [x] Lulus (semua 0/4, `Reply from 10.1.85.2: Destination host unreachable`) |
| 18 | `BM-SLM-CAM1` (`10.1.50.52`) | `ping 10.0.100.20` (`SRV-CORE`) | **GAGAL / Unreachable** (diblokir `ACL-VLAN50-CCTV`) | [x] Lulus (0/4, `Reply from 10.1.50.2: Destination host unreachable`) |
| 19 | `BM-SLM-LAP-GUEST` (`10.1.80.52`) | `ping 10.0.100.20` & `ping 10.1.10.53` (`PC-TELLER1`) | **GAGAL / Unreachable** (Guest diblokir dari seluruh LAN/Core) | [x] Lulus (semua 0/4, `Reply from 10.1.80.2: Destination host unreachable`) |
| 20 | `BM-PUSAT-PC-IT1` (`10.0.120.52`) | `ssh -l admin 10.1.90.2` (`BM-SLM-DIST1`) | **SUKSES** login SSH v2 dari IT/NOC Pusat | [x] Lulus (`BM-SLM-DIST1#`) |
| 21 | `BM-SLM-PC-TELLER1` (`10.1.10.53`) | `ssh -l admin 10.1.90.2` (`BM-SLM-DIST1`) | **GAGAL / Refused** (diblokir `access-class 99`) | [x] Lulus (`% Connection refused by remote host`) |

## D. Simulasi Failover Cabang Sleman

| No | Skenario | Langkah Uji | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 22 | Failover WAN Utama → Backup | `shutdown` `Serial0/0/0` pada `BM-SLM-R1` | OSPF memindahkan rute `10.0.100.0/24` ke `10.255.1.5` (`Se0/0/1` via `BM-PUSAT-R2`); `BM-SLM-PC-TELLER1` tetap bisa `ping 10.0.100.20`. Kembalikan `no shutdown` → rute balik ke `Se0/0/0`. | [x] Lulus (failover ke `10.255.1.5` metric `102`, ping 4/4 avg `39ms`; restore kembali ke `10.255.1.1` metric `12`) |
| 23 | Failover L3 Distribusi (HSRP + STP) | Matikan daya `BM-SLM-DIST1` | `BM-SLM-DIST2` mengambil alih **Active** semua SVI; `PC-TELLER1` tetap bisa `ping 10.0.100.20`. Hidupkan lagi `DIST1` → `preempt` kembali ke `DIST1`. | [x] Lulus (`DIST2` Active 10 SVI, ping 3/4 avg `21ms`; `DIST1` on → preempt `Active`, `Po1(SU)`, OSPF `FULL`, ping 4/4 avg `93ms`) |
