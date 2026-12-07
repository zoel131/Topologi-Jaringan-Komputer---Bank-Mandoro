# Checklist Uji Terpadu (End-to-End) — BANK MANDORO

Dokumen ini mengonsolidasikan seluruh hasil verifikasi live dari **Tahap 2 (Pusat & Eksternal)**, **Tahap 3 (Cabang Template Sleman + Failover)**, dan **Tahap 4 (4 Cabang Baru: Bantul, Gunungkidul, Kulon Progo, Kota Yogyakarta)**.

Referensi rinci per tahap: [`CHECKLIST-UJI-PUSAT.md`](CHECKLIST-UJI-PUSAT.md) · [`CHECKLIST-UJI-SLEMAN.md`](CHECKLIST-UJI-SLEMAN.md) · [`CHECKLIST-UJI-4-CABANG.md`](CHECKLIST-UJI-4-CABANG.md)

---

## A. Kantor Pusat (`10.0.0.0/16`) & Eksternal

| No | Kategori Uji | Perangkat / Jalur | Hasil Teramati | Status |
|---:|---|---|---|---|
| 1 | EtherChannel LACP | `BM-PUSAT-CORE1` & `CORE2` (`show etherchannel summary`) | `Po1(SU) LACP Fa0/23(P) Fa0/24(P)` | [x] Lulus |
| 2 | STP Rapid-PVST | `BM-PUSAT-CORE1` (`show spanning-tree vlan 10`) | `Root ID Priority 4106` (`This bridge is the root`); `CORE2` secondary (`8192`) | [x] Lulus |
| 3 | HSRP v2 Gateway | `BM-PUSAT-CORE1/2` & `R1/R2` (`show standby brief`) | 16 SVI Active di `CORE1` / Standby di `CORE2`; Edge WAN `Gi0/1` Grp 251 Active `R1` / Standby `R2` | [x] Lulus |
| 4 | OSPF Area 0 & Routing | `CORE1/2`, `R1/R2` (`show ip ospf neighbor`, `show ip route`) | Semua neighbor `FULL`; default route ke ASA `10.0.250.4`, DMZ `10.0.150.0/24`, Interbank `172.16.100.0/24` | [x] Lulus |
| 5 | Port Security & DHCP Snooping | `SW-OPS`, `SW-CORP`, `SW-ITSEC` | Port access aktif `Secure-up` (`Max 2`, `Sticky`, `Restrict`); uplink `Gi0/1–2` `Trusted` | [x] Lulus |
| 6 | DHCP Pusat | Klien VLAN Pusat (`10..160`) | 19 klien Pusat leased termasuk WiFi `BM-PUSAT-LAP-RAPAT` (`10.0.80.54`) | [x] Lulus |
| 7 | Konektivitas Pusat + Eksternal | `PC-TELLER1 -> SRV-CORE` & DNS, `PC-CS1 -> CORE/PRT`, `CAM1 -> NVR1`, `SRV-ATMSW -> BI-FAST` | Semua sukses (ping & DNS `core.bankmandoro.co.id -> 10.0.100.20`) | [x] Lulus |
| 8 | ACL Pusat & ASA DMZ | `CS -> DIREKSI/DB`, `CAM1 -> CORE`, `LAP-RAPAT -> CORE` (deny); `LAP-RAPAT -> 10.0.150.10` & `EXT-NASABAH -> 203.0.113.10` (permit); `EXT-NASABAH -> 10.0.100.20` (deny) | Isolasi ACL & NAT ASA DMZ berjalan sesuai kebijakan | [x] Lulus |
| 9 | SSH v2 Pusat | `PC-IT1 -> 10.0.90.2` (permit) vs `PC-TELLER1 -> 10.0.90.2` (deny) | `BM-PUSAT-CORE1#` berhasil; Teller ditolak `% Connection refused by remote host` | [x] Lulus |
| 10 | VoIP CME | `BM-PUSAT-CME1#show ephone` | **13/13** IP Phone Pusat + 5 Cabang (`1001`–`1501`) berstatus `REGISTERED` (`IDLE`) | [x] Lulus |
| 11 | Failover Core Pusat | Matikan daya `BM-PUSAT-CORE1` lalu hidupkan lagi | `CORE2` ambil alih Active HSRP semua SVI; `PC-TELLER1` tetap ping `10.0.100.20`; preempt kembali saat `CORE1` menyala | [x] Lulus |
| 12 | Opsional Tambahan Pusat | `PC-DIREKSI -> CORE/MAIL`, `PRT-TELLER1 -> CORE` (ACL deny), & putus `BM-PUSAT-R1 Se0/2/1` (Interbank backup) | Belum diuji live (dapat didemokan manual saat presentasi) | [ ] Opsional / demo manual |

---

## B. Cabang Sleman (`BM-SLM-*`, `10.1.0.0/16`) & Failover

| No | Kategori Uji | Hasil Teramati | Status |
|---:|---|---|---|
| 1 | LACP, STP, HSRP, OSPF, Security | `Po1(SU)` LACP, `DIST1` STP Root Priority `4106`, 10 SVI Active/Standby, 4 neighbor OSPF `FULL`, rute Pusat via `Se0/0/0` (metric `12`/`21`), Port Security & DHCP Snooping aktif | [x] Lulus |
| 2 | DHCP 9 VLAN Klien + NVR Statik | Seluruh 9 VLAN klien leased (`10.1.<VLAN>.50+`) + `NVR1` statis `10.1.50.10` | [x] Lulus |
| 3 | Konektivitas Antar-VLAN, WAN, VoIP, HTTP DMZ | `PC-TELLER1 -> PC-KACAB` (4/4), `-> SRV-CORE` (4/4) & DNS, `PC-CS1 -> CORE/HTTP/PRT-CS1`, `ATM1 -> SRV-ATMSW` (4/4), `CAM1 -> NVR1` (4/4), `LAP-GUEST -> http://10.0.150.10` (`Bank Mandoro - Internet Banking`), VoIP `1004` & `1101` `REGISTERED` | [x] Lulus |
| 4 | ACL & SSH Sleman | `PC-CS1 -> KACAB/DIREKSI/SRV-DB` (deny), `ATM1 -> CORE/TELLER` (deny), `CAM1 -> CORE` (deny), `LAP-GUEST -> CORE/TELLER` (deny), `PC-IT1 -> SSH 10.1.90.2` (`BM-SLM-DIST1#`), `PC-TELLER1 -> SSH 10.1.90.2` (`% Connection refused`) | [x] Lulus |
| 5 | Failover WAN (`SLM-R1 Se0/0/0` shutdown) | Rute `10.0.100.0/24` pindah ke `10.255.1.5` (`Se0/0/1`, metric `102`), ping `4/4` (`avg 39ms`); `no shutdown` kembali ke `10.255.1.1` (`Se0/0/0`, metric `12`) | [x] Lulus |
| 6 | Failover L3 Distribusi (`SLM-DIST1` power off) | `SLM-DIST2` mengambil alih Active 10 SVI, ping `3/4` (`avg 21ms`); `DIST1` on kembali -> preempt Active, `Po1(SU)`, OSPF `FULL`, ping `4/4` (`avg 93ms`) | [x] Lulus |

---

## C. Empat Cabang Hasil Generator (`BTL`, `GK`, `KP`, `YK`) & Lintas Cabang

| No | Kategori Uji | Bantul (`10.2`) | Gunungkidul (`10.3`) | Kulon Progo (`10.4`) | Kota Yogyakarta (`10.5`) | Status |
|---:|---|---|---|---|---|---|
| 1 | Template Diff-Check (`20/20`) | `0 logic diff` | `0 logic diff` | `0 logic diff` | `0 logic diff` | [x] Lulus |
| 2 | L2/L3 Control Plane (`DIST1/2`, `R1`) | `Po1(SU)`, 10 SVI HSRP, STP Root `4106`, OSPF `4/4 FULL`, metric `12`/`21` | `Po1(SU)`, 10 SVI HSRP, STP Root `4106`, OSPF `4/4 FULL`, metric `12`/`21` | `Po1(SU)`, 10 SVI HSRP, STP Root `4106`, OSPF `4/4 FULL`, metric `12`/`21` | `Po1(SU)`, 10 SVI HSRP, STP Root `4106`, OSPF `4/4 FULL`, metric `12`/`21` | [x] Lulus |
| 3 | IP End-Device (DHCP + NVR) | `21/21` leased | `21/21` leased | `21/21` leased | `21/21` leased | [x] Lulus |
| 4 | VoIP CME (`show ephone`) | `10.2.60.50/51` `REGISTERED` | `10.3.60.52/51` `REGISTERED` | `10.4.60.54/51` `REGISTERED` | `10.5.60.50/52` `REGISTERED` | [x] Lulus |
| 5 | `PC-TELLER1 -> 10.0.100.20` & `nslookup` | `3/4` (`avg 9ms`), DNS OK | `1/2` (`23ms`, timeout 60s), DNS OK | `3/4` (`avg 25ms`), DNS OK | `3/4` (`avg 30ms`), DNS OK | [x] Lulus |
| 6 | `ATM1 -> 10.0.100.30` (Permit) vs `.20` (Deny) | `3/4` / Deny `10.2.85.2` | `3/4` / Deny `10.3.85.2` | `3/4` / Deny `10.4.85.2` | `4/4` / Deny `10.5.85.2` | [x] Lulus |
| 7 | `PC-CS1 -> 10.0.100.21` (Deny ACL) | Deny `10.2.20.2` | Deny `10.3.20.2` | Deny `10.4.20.2` | Deny `10.5.20.2` | [x] Lulus |
| 8 | `LAP-GUEST -> .100.20` (Deny) & `http://10.0.150.10` | Deny / Portal OK | Deny / Portal OK | Deny / Portal OK | Deny / Portal OK | [x] Lulus |
| 9 | SSH v2 (`PC-IT1` permit vs `TELLER1` deny) | `BM-BTL-DIST1#` / Refused | `BM-GK-DIST1#` / Refused | `BM-KP-DIST1#` / Refused | `BM-YK-DIST1#` / Refused | [x] Lulus |
| 10 | Lintas Cabang (`BTL -> YK`) | `BM-BTL-PC-TELLER1 -> 10.5.10.54` (`BM-YK-PC-TELLER1`): `4/4 reply` (`0% loss`, `avg 47ms`) | — | — | terhubung | [x] Lulus |
