# Checklist Uji Kantor Pusat — Tahap 2 (BANK MANDORO)

Gunakan checklist ini untuk memverifikasi seluruh fungsi jaringan Kantor Pusat di Packet Tracer sebelum melanjutkan ke Tahap 3 (Cabang Sleman).

## A. Verifikasi Layer 2, Redundansi & Routing (CLI)

| No | Perangkat | Perintah Uji | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 1 | `BM-PUSAT-CORE1` & `CORE2` | `show etherchannel summary` | `Po1(SU)` dengan member `Fa0/23(P)` dan `Fa0/24(P)` protokol `LACP` | [x] Lulus (`Po1(SU) LACP Fa0/23(P) Fa0/24(P)`) |
| 2 | `BM-PUSAT-CORE1` & `CORE2` | `show spanning-tree vlan 10` | `CORE1` menjadi Root Bridge (prio `4096`), `CORE2` Secondary (prio `8192`), mode `rapid-pvst` | [x] Lulus (`Root ID Priority 4106, This bridge is the root`) |
| 3 | `BM-PUSAT-CORE1` & `CORE2` | `show standby brief` | `CORE1` **Active** untuk semua SVI (`10..250`), `CORE2` **Standby**, VIP `.1` | [x] Lulus (16 SVI Active di CORE1 / Standby di CORE2) |
| 4 | `BM-PUSAT-R1` & `R2` | `show standby brief` | `R1 Gi0/1` **Active** (`10.0.251.1`), `R2 Gi0/1` **Standby** | [x] Lulus (`Gi0/1 Grp 251 Active local, Standby 10.0.251.3`) |
| 5 | `BM-PUSAT-CORE1/2`, `R1/2` | `show ip ospf neighbor` | Adjacency `FULL` antara `CORE1↔R1`, `CORE1↔CORE2`, `CORE2↔R2` | [x] Lulus (semua neighbor `FULL`) |
| 6 | `BM-PUSAT-CORE1` | `show ip route` | Terdapat default route `0.0.0.0/0` ke ASA (`10.0.250.4`), rute DMZ `10.0.150.0/24`, dan rute Interbank `172.16.100.0/24` | [x] Lulus |
| 7 | `SW-OPS`, `SW-CORP`, `SW-ITSEC` | `show port-security` | Port access aktif berstatus `Secure-up` dengan `Max 2`, `Sticky`, `Restrict` | [x] Lulus |
| 8 | `SW-OPS`, `SW-CORP`, `SW-ITSEC` | `show ip dhcp snooping` | DHCP snooping aktif di VLAN klien; port `Gi0/1–2` berstatus `Trusted` | [x] Lulus |
| 9 | `BM-PUSAT-CME1` | `show ephone` | IP Phone Pusat (`CS1`, `DIREKSI`, `RAPAT`) berstatus `REGISTERED` | [x] Lulus (`1001`, `1002`, `1003` REGISTERED) |

## B. Verifikasi DHCP & Konektivitas Antar-VLAN yang Diizinkan

| No | Sumber | Tujuan / Perintah | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 10 | Semua PC/Laptop/CCTV/Printer/RFID Pusat | `ipconfig` / `pt_host_ip_config` | Mendapat IP DHCP `10.0.<VLAN>.50+`, GW `.1`, DNS `10.0.100.10` | [x] Lulus (19 klien Pusat termasuk WiFi Laptop `10.0.80.54`) |
| 11 | `BM-PUSAT-PC-TELLER1` (`10.0.10.50`) | `ping 10.0.100.20` (`SRV-CORE`) & `nslookup core.bankmandoro.co.id` | Reply sukses & DNS resolve ke `10.0.100.20` | [x] Lulus |
| 12 | `BM-PUSAT-PC-CS1` (`10.0.20.50`) | `ping 10.0.100.20` (`SRV-CORE`) & `ping 10.0.70.51` (`PRT-CS1`) | Reply sukses (CS boleh ke Core Banking & Printer) | [x] Lulus |
| 13 | `BM-PUSAT-PC-DIREKSI` (`10.0.110.50`) | `ping 10.0.100.20` & `ping 10.0.100.31` | Reply sukses | [ ] Silakan uji manual bila perlu |
| 14 | `BM-PUSAT-CAM1` (`10.0.50.52`) | `ping 10.0.50.10` (`NVR1`) | Reply sukses (sesama VLAN CCTV) | [x] Lulus (4/4 reply) |
| 15 | `BM-PUSAT-SRV-ATMSW` (`10.0.100.30`) | `ping 172.16.100.10` (`BM-EXT-SRV-BIFAST`) | Reply sukses via Edge Router ke jaringan Interbank | [x] Lulus |

## C. Verifikasi Kebijakan ACL, Firewall ASA DMZ & SSH

| No | Sumber | Tujuan / Aksi | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 16 | `BM-PUSAT-PC-CS1` (`10.0.20.50`) | `ping 10.0.110.50` (`PC-DIREKSI`) & `ping 10.0.100.21` (`SRV-DB`) | **GAGAL / Destination host unreachable** (diblokir `ACL-VLAN20-CS`) | [x] Lulus (0/4, diblokir `10.0.20.2`) |
| 17 | `BM-PUSAT-CAM1` (`10.0.50.52`) | `ping 10.0.100.20` (`SRV-CORE`) | **GAGAL / Destination host unreachable** (diblokir `ACL-VLAN50-CCTV`) | [x] Lulus (0/4, diblokir `10.0.50.2`) |
| 18 | `BM-PUSAT-PRT-TELLER1` (`10.0.70.50`) | `ping 10.0.100.20` (`SRV-CORE`) | **GAGAL / Destination host unreachable** (diblokir `ACL-VLAN70-PRINTER`) | [ ] Silakan uji manual bila perlu |
| 19 | `BM-PUSAT-LAP-RAPAT` (`10.0.80.54`) | `ping 10.0.100.20` (`SRV-CORE`) | **GAGAL / Destination host unreachable** (diblokir `ACL-VLAN80-GUEST`) | [x] Lulus (0/4, diblokir `10.0.80.2`) |
| 20 | `BM-PUSAT-LAP-RAPAT` (`10.0.80.54`) | Browser ke `http://10.0.150.10` (DMZ Web Banking) | **SUKSES** (halaman Web Banking muncul) | [x] Lulus |
| 21 | `BM-EXT-NASABAH` (`192.0.2.10`) | Browser ke `http://203.0.113.10` | **SUKSES** (NAT R1 → `10.0.252.10` → ASA DMZ `10.0.150.10`) | [x] Lulus |
| 22 | `BM-EXT-NASABAH` (`192.0.2.10`) | `ping 10.0.100.20` | **GAGAL** (diblokir `OUTSIDE-IN` pada ASA) | [x] Lulus (0/4) |
| 23 | `BM-PUSAT-PC-IT1` (`10.0.120.52`) | `ssh -l admin 10.0.90.2` (`CORE1`) | **SUKSES** login SSH v2 dengan user `admin` | [x] Lulus (`BM-PUSAT-CORE1#`) |
| 24 | `BM-PUSAT-PC-TELLER1` (`10.0.10.50`) | `ssh -l admin 10.0.90.2` (`CORE1`) | **GAGAL / Refused** (diblokir `access-class 99` di VTY) | [x] Lulus (`% Connection refused by remote host`) |

## D. Simulasi Failover Kantor Pusat

| No | Skenario | Langkah Uji | Hasil yang Diharapkan | Status |
|---:|---|---|---|---|
| 25 | Failover Core Switch (HSRP + STP) | Matikan daya `BM-PUSAT-CORE1` | `BM-PUSAT-CORE2` menjadi **Active** untuk semua SVI; `PC-TELLER1` tetap bisa `ping 10.0.100.20`; hidupkan kembali `CORE1` → `preempt` mengembalikan Active ke `CORE1`. | [x] Lulus |
| 26 | Failover Link Interbank | Putus link `BM-PUSAT-R1 Se0/2/1` | Rute Interbank berpindah ke jalur backup `BM-PUSAT-R2 Se0/2/1`. | [ ] Silakan uji manual bila perlu |
