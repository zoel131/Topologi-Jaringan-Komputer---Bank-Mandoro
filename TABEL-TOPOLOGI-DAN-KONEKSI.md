# Inventori Perangkat & Tabel Koneksi Port-ke-Port — BANK MANDORO

Diekspor langsung dari topologi live Packet Tracer (`data/topology_snapshot.json`):
- **Total perangkat `BM-*`:** **189 device**
- **Total kabel terpasang:** **216 kabel** (Copper Cross-Over: `41`, Copper Straight-Through: `163`, Serial DCE: `12`) + **12 asosiasi nirkabel (`Antenna`)** untuk 6 Access Point WiFi & laptop.
- *Catatan kabel PT 8.x vs lapangan:* Uplink `DIST ↔ SW-FO/SW-BO`, `CORE ↔ Switch Akses`, dan `R1 ↔ Core/ISP` di Packet Tracer menggunakan port Copper/Gigabit/Serial (`Copper Straight-Through`, `Copper Cross-Over`, `Serial DCE`) sesuai port bawaan `2960-24TT` / `3560-24PS` / `2911`; di implementasi bank nyata, uplink antar gedung/lantai (`Gi0/1–Gi0/2`) dan link WAN menggunakan **Fiber Optic (Single/Multi-mode SFP)**.

---

## 1. Daftar Perangkat per Lokasi (`189` Device)

### Eksternal (ISP, Nasabah Internet, Interbank) (`8` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-EXT-ATMBERSAMA` | `Cloud-PT` | `(1350, 111)` | — |
| 2 | `BM-EXT-BIFAST` | `Cloud-PT` | `(1530, 36)` | — |
| 3 | `BM-EXT-CARDNET` | `Cloud-PT` | `(1530, 111)` | — |
| 4 | `BM-EXT-INTERBANK` | `2911` | `(857, 45)` | 1x HWIC-2T |
| 5 | `BM-EXT-ISP-RTR` | `2911` | `(297, 45)` | — |
| 6 | `BM-EXT-NASABAH` | `PC-PT` | `(67, 42)` | Static `192.0.2.10` |
| 7 | `BM-EXT-SRV-BIFAST` | `Server-PT` | `(1348, 24)` | Static `172.16.100.10` |
| 8 | `BM-EXT-SW-IB` | `2960-24TT` | `(1106, 48)` | — |

### Kantor Pusat Yogyakarta (10.0.0.0/16) (`46` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-PUSAT-ALARM1` | `WiredEndDevice-PT` | `(1569, 511)` | — |
| 2 | `BM-PUSAT-AP1` | `AccessPoint-PT` | `(954, 509)` | — |
| 3 | `BM-PUSAT-ASA1` | `5506-X` | `(597, 219)` | — |
| 4 | `BM-PUSAT-CAM1` | `PC-PT` | `(1267, 502)` | — |
| 5 | `BM-PUSAT-CAM2` | `PC-PT` | `(1347, 502)` | — |
| 6 | `BM-PUSAT-CME1` | `2811` | `(1037, 195)` | — |
| 7 | `BM-PUSAT-CORE1` | `3560-24PS` | `(314, 307)` | — |
| 8 | `BM-PUSAT-CORE2` | `3560-24PS` | `(584, 307)` | — |
| 9 | `BM-PUSAT-LAP-RAPAT` | `Laptop-PT` | `(972, 576)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-PUSAT-NVR1` | `Server-PT` | `(1418, 494)` | Static `10.0.50.10` |
| 11 | `BM-PUSAT-PANIC1` | `WiredEndDevice-PT` | `(1659, 511)` | — |
| 12 | `BM-PUSAT-PC-CS1` | `PC-PT` | `(187, 502)` | — |
| 13 | `BM-PUSAT-PC-CS2` | `PC-PT` | `(262, 502)` | — |
| 14 | `BM-PUSAT-PC-DIREKSI` | `PC-PT` | `(457, 502)` | — |
| 15 | `BM-PUSAT-PC-HRD1` | `PC-PT` | `(832, 502)` | — |
| 16 | `BM-PUSAT-PC-IT1` | `PC-PT` | `(1097, 502)` | — |
| 17 | `BM-PUSAT-PC-IT2` | `PC-PT` | `(1177, 502)` | — |
| 18 | `BM-PUSAT-PC-KEU1` | `PC-PT` | `(757, 502)` | — |
| 19 | `BM-PUSAT-PC-KREDIT1` | `PC-PT` | `(682, 502)` | — |
| 20 | `BM-PUSAT-PC-TELLER1` | `PC-PT` | `(37, 502)` | — |
| 21 | `BM-PUSAT-PC-TELLER2` | `PC-PT` | `(112, 502)` | — |
| 22 | `BM-PUSAT-PH-CS1` | `7960` | `(334, 500)` | IP_PHONE_POWER_ADAPTER |
| 23 | `BM-PUSAT-PH-DIREKSI` | `7960` | `(529, 500)` | IP_PHONE_POWER_ADAPTER |
| 24 | `BM-PUSAT-PH-RAPAT` | `7960` | `(904, 500)` | IP_PHONE_POWER_ADAPTER |
| 25 | `BM-PUSAT-PRT-CS1` | `Printer-PT` | `(217, 584)` | — |
| 26 | `BM-PUSAT-PRT-DIREKSI` | `Printer-PT` | `(597, 509)` | — |
| 27 | `BM-PUSAT-PRT-TELLER1` | `Printer-PT` | `(67, 584)` | — |
| 28 | `BM-PUSAT-R1` | `2911` | `(217, 160)` | 3x HWIC-2T |
| 29 | `BM-PUSAT-R2` | `2911` | `(437, 160)` | 3x HWIC-2T |
| 30 | `BM-PUSAT-RFID1` | `WiredEndDevice-PT` | `(1479, 511)` | — |
| 31 | `BM-PUSAT-SRV-ATMSW` | `Server-PT` | `(1738, 184)` | Static `10.0.100.30` |
| 32 | `BM-PUSAT-SRV-BACKUP` | `Server-PT` | `(1738, 304)` | Static `10.0.100.34` |
| 33 | `BM-PUSAT-SRV-CORE` | `Server-PT` | `(1478, 184)` | Static `10.0.100.20` |
| 34 | `BM-PUSAT-SRV-DB` | `Server-PT` | `(1608, 184)` | Static `10.0.100.21` |
| 35 | `BM-PUSAT-SRV-DHCPDNS` | `Server-PT` | `(1348, 184)` | Static `10.0.100.10` |
| 36 | `BM-PUSAT-SRV-FILE` | `Server-PT` | `(1478, 304)` | Static `10.0.100.32` |
| 37 | `BM-PUSAT-SRV-MAIL` | `Server-PT` | `(1348, 304)` | Static `10.0.100.31` |
| 38 | `BM-PUSAT-SRV-SYSLOG` | `Server-PT` | `(1608, 304)` | Static `10.0.100.33` |
| 39 | `BM-PUSAT-SRV-WEB` | `Server-PT` | `(718, 119)` | Static `10.0.150.10` |
| 40 | `BM-PUSAT-SW-CORP` | `2960-24TT` | `(646, 423)` | — |
| 41 | `BM-PUSAT-SW-DMZ` | `2960-24TT` | `(586, 133)` | — |
| 42 | `BM-PUSAT-SW-EDGE` | `2960-24TT` | `(316, 233)` | — |
| 43 | `BM-PUSAT-SW-ITSEC` | `2960-24TT` | `(1186, 423)` | — |
| 44 | `BM-PUSAT-SW-OPS` | `2960-24TT` | `(166, 423)` | — |
| 45 | `BM-PUSAT-SW-SRV` | `2960-24TT` | `(1026, 298)` | — |
| 46 | `BM-PUSAT-WLC1` | `WLC-2504` | `(1186, 199)` | — |

### Cabang Sleman (10.1.0.0/16) (`27` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-SLM-ALARM1` | `WiredEndDevice-PT` | `(1179, 1046)` | — |
| 2 | `BM-SLM-ANTREAN1` | `PC-PT` | `(437, 952)` | — |
| 3 | `BM-SLM-AP-GUEST` | `AccessPoint-PT` | `(569, 959)` | — |
| 4 | `BM-SLM-ATM1` | `PC-PT` | `(117, 1037)` | — |
| 5 | `BM-SLM-CAM1` | `PC-PT` | `(1137, 952)` | — |
| 6 | `BM-SLM-CDM1` | `PC-PT` | `(237, 1037)` | — |
| 7 | `BM-SLM-DIST1` | `3560-24PS` | `(224, 762)` | — |
| 8 | `BM-SLM-DIST2` | `3560-24PS` | `(424, 762)` | — |
| 9 | `BM-SLM-LAP-GUEST` | `Laptop-PT` | `(587, 1036)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-SLM-NVR1` | `Server-PT` | `(1208, 944)` | Static `10.1.50.10` |
| 11 | `BM-SLM-PANIC1` | `WiredEndDevice-PT` | `(1279, 1046)` | — |
| 12 | `BM-SLM-PC-CS1` | `PC-PT` | `(117, 952)` | — |
| 13 | `BM-SLM-PC-KACAB` | `PC-PT` | `(737, 952)` | — |
| 14 | `BM-SLM-PC-KREDIT1` | `PC-PT` | `(817, 952)` | — |
| 15 | `BM-SLM-PC-OPS1` | `PC-PT` | `(897, 952)` | — |
| 16 | `BM-SLM-PC-TELLER1` | `PC-PT` | `(37, 952)` | — |
| 17 | `BM-SLM-PH-BO1` | `7960` | `(1054, 950)` | IP_PHONE_POWER_ADAPTER |
| 18 | `BM-SLM-PH-CS1` | `7960` | `(194, 950)` | IP_PHONE_POWER_ADAPTER |
| 19 | `BM-SLM-PRT-BO1` | `Printer-PT` | `(967, 959)` | — |
| 20 | `BM-SLM-PRT-CS1` | `Printer-PT` | `(347, 959)` | — |
| 21 | `BM-SLM-PRT-STRUK1` | `Printer-PT` | `(267, 959)` | — |
| 22 | `BM-SLM-R1` | `2911` | `(337, 685)` | 1x HWIC-2T |
| 23 | `BM-SLM-SW-BO` | `2960-24TT` | `(846, 863)` | — |
| 24 | `BM-SLM-SW-FO` | `2960-24TT` | `(186, 863)` | — |
| 25 | `BM-SLM-TV1` | `WiredEndDevice-PT` | `(479, 961)` | — |
| 26 | `BM-SLM-VAULT-CAM` | `PC-PT` | `(1297, 952)` | — |
| 27 | `BM-SLM-VAULT-RFID` | `WiredEndDevice-PT` | `(1339, 961)` | — |

### Cabang Bantul (10.2.0.0/16) (`27` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-BTL-ALARM1` | `WiredEndDevice-PT` | `(2658, 1037)` | — |
| 2 | `BM-BTL-ANTREAN1` | `PC-PT` | `(1954, 934)` | — |
| 3 | `BM-BTL-AP-GUEST` | `AccessPoint-PT` | `(2058, 948)` | — |
| 4 | `BM-BTL-ATM1` | `PC-PT` | `(1634, 1019)` | — |
| 5 | `BM-BTL-CAM1` | `PC-PT` | `(2654, 934)` | — |
| 6 | `BM-BTL-CDM1` | `PC-PT` | `(1754, 1019)` | — |
| 7 | `BM-BTL-DIST1` | `3560-24PS` | `(1728, 744)` | — |
| 8 | `BM-BTL-DIST2` | `3560-24PS` | `(1928, 744)` | — |
| 9 | `BM-BTL-LAP-GUEST` | `Laptop-PT` | `(2094, 1017)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-BTL-NVR1` | `Server-PT` | `(2716, 918)` | Static `10.2.50.10` |
| 11 | `BM-BTL-PANIC1` | `WiredEndDevice-PT` | `(2758, 1037)` | — |
| 12 | `BM-BTL-PC-CS1` | `PC-PT` | `(1634, 934)` | — |
| 13 | `BM-BTL-PC-KACAB` | `PC-PT` | `(2254, 934)` | — |
| 14 | `BM-BTL-PC-KREDIT1` | `PC-PT` | `(2334, 934)` | — |
| 15 | `BM-BTL-PC-OPS1` | `PC-PT` | `(2414, 934)` | — |
| 16 | `BM-BTL-PC-TELLER1` | `PC-PT` | `(1554, 934)` | — |
| 17 | `BM-BTL-PH-BO1` | `7960` | `(2568, 930)` | IP_PHONE_POWER_ADAPTER |
| 18 | `BM-BTL-PH-CS1` | `7960` | `(1708, 930)` | IP_PHONE_POWER_ADAPTER |
| 19 | `BM-BTL-PRT-BO1` | `Printer-PT` | `(2474, 948)` | — |
| 20 | `BM-BTL-PRT-CS1` | `Printer-PT` | `(1854, 948)` | — |
| 21 | `BM-BTL-PRT-STRUK1` | `Printer-PT` | `(1774, 948)` | — |
| 22 | `BM-BTL-R1` | `2911` | `(1854, 670)` | 1x HWIC-2T |
| 23 | `BM-BTL-SW-BO` | `2960-24TT` | `(2352, 851)` | — |
| 24 | `BM-BTL-SW-FO` | `2960-24TT` | `(1692, 851)` | — |
| 25 | `BM-BTL-TV1` | `WiredEndDevice-PT` | `(1958, 952)` | — |
| 26 | `BM-BTL-VAULT-CAM` | `PC-PT` | `(2814, 934)` | — |
| 27 | `BM-BTL-VAULT-RFID` | `WiredEndDevice-PT` | `(2818, 952)` | — |

### Cabang Gunungkidul (10.3.0.0/16) (`27` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-GK-ALARM1` | `WiredEndDevice-PT` | `(1118, 1537)` | — |
| 2 | `BM-GK-ANTREAN1` | `PC-PT` | `(414, 1434)` | — |
| 3 | `BM-GK-AP-GUEST` | `AccessPoint-PT` | `(518, 1448)` | — |
| 4 | `BM-GK-ATM1` | `PC-PT` | `(94, 1519)` | — |
| 5 | `BM-GK-CAM1` | `PC-PT` | `(1114, 1434)` | — |
| 6 | `BM-GK-CDM1` | `PC-PT` | `(214, 1519)` | — |
| 7 | `BM-GK-DIST1` | `3560-24PS` | `(188, 1244)` | — |
| 8 | `BM-GK-DIST2` | `3560-24PS` | `(388, 1244)` | — |
| 9 | `BM-GK-LAP-GUEST` | `Laptop-PT` | `(554, 1517)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-GK-NVR1` | `Server-PT` | `(1176, 1418)` | Static `10.3.50.10` |
| 11 | `BM-GK-PANIC1` | `WiredEndDevice-PT` | `(1218, 1537)` | — |
| 12 | `BM-GK-PC-CS1` | `PC-PT` | `(94, 1434)` | — |
| 13 | `BM-GK-PC-KACAB` | `PC-PT` | `(714, 1434)` | — |
| 14 | `BM-GK-PC-KREDIT1` | `PC-PT` | `(794, 1434)` | — |
| 15 | `BM-GK-PC-OPS1` | `PC-PT` | `(874, 1434)` | — |
| 16 | `BM-GK-PC-TELLER1` | `PC-PT` | `(14, 1434)` | — |
| 17 | `BM-GK-PH-BO1` | `7960` | `(1028, 1430)` | IP_PHONE_POWER_ADAPTER |
| 18 | `BM-GK-PH-CS1` | `7960` | `(168, 1430)` | IP_PHONE_POWER_ADAPTER |
| 19 | `BM-GK-PRT-BO1` | `Printer-PT` | `(934, 1448)` | — |
| 20 | `BM-GK-PRT-CS1` | `Printer-PT` | `(314, 1448)` | — |
| 21 | `BM-GK-PRT-STRUK1` | `Printer-PT` | `(234, 1448)` | — |
| 22 | `BM-GK-R1` | `2911` | `(314, 1170)` | 1x HWIC-2T |
| 23 | `BM-GK-SW-BO` | `2960-24TT` | `(812, 1351)` | — |
| 24 | `BM-GK-SW-FO` | `2960-24TT` | `(152, 1351)` | — |
| 25 | `BM-GK-TV1` | `WiredEndDevice-PT` | `(418, 1452)` | — |
| 26 | `BM-GK-VAULT-CAM` | `PC-PT` | `(1274, 1434)` | — |
| 27 | `BM-GK-VAULT-RFID` | `WiredEndDevice-PT` | `(1278, 1452)` | — |

### Cabang Kulon Progo (10.4.0.0/16) (`27` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-KP-ALARM1` | `WiredEndDevice-PT` | `(2658, 1537)` | — |
| 2 | `BM-KP-ANTREAN1` | `PC-PT` | `(1954, 1434)` | — |
| 3 | `BM-KP-AP-GUEST` | `AccessPoint-PT` | `(2058, 1448)` | — |
| 4 | `BM-KP-ATM1` | `PC-PT` | `(1634, 1519)` | — |
| 5 | `BM-KP-CAM1` | `PC-PT` | `(2654, 1434)` | — |
| 6 | `BM-KP-CDM1` | `PC-PT` | `(1754, 1519)` | — |
| 7 | `BM-KP-DIST1` | `3560-24PS` | `(1728, 1244)` | — |
| 8 | `BM-KP-DIST2` | `3560-24PS` | `(1928, 1244)` | — |
| 9 | `BM-KP-LAP-GUEST` | `Laptop-PT` | `(2094, 1517)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-KP-NVR1` | `Server-PT` | `(2716, 1418)` | Static `10.4.50.10` |
| 11 | `BM-KP-PANIC1` | `WiredEndDevice-PT` | `(2758, 1537)` | — |
| 12 | `BM-KP-PC-CS1` | `PC-PT` | `(1634, 1434)` | — |
| 13 | `BM-KP-PC-KACAB` | `PC-PT` | `(2254, 1434)` | — |
| 14 | `BM-KP-PC-KREDIT1` | `PC-PT` | `(2334, 1434)` | — |
| 15 | `BM-KP-PC-OPS1` | `PC-PT` | `(2414, 1434)` | — |
| 16 | `BM-KP-PC-TELLER1` | `PC-PT` | `(1554, 1434)` | — |
| 17 | `BM-KP-PH-BO1` | `7960` | `(2568, 1430)` | IP_PHONE_POWER_ADAPTER |
| 18 | `BM-KP-PH-CS1` | `7960` | `(1708, 1430)` | IP_PHONE_POWER_ADAPTER |
| 19 | `BM-KP-PRT-BO1` | `Printer-PT` | `(2474, 1448)` | — |
| 20 | `BM-KP-PRT-CS1` | `Printer-PT` | `(1854, 1448)` | — |
| 21 | `BM-KP-PRT-STRUK1` | `Printer-PT` | `(1774, 1448)` | — |
| 22 | `BM-KP-R1` | `2911` | `(1854, 1170)` | 1x HWIC-2T |
| 23 | `BM-KP-SW-BO` | `2960-24TT` | `(2352, 1351)` | — |
| 24 | `BM-KP-SW-FO` | `2960-24TT` | `(1692, 1351)` | — |
| 25 | `BM-KP-TV1` | `WiredEndDevice-PT` | `(1958, 1452)` | — |
| 26 | `BM-KP-VAULT-CAM` | `PC-PT` | `(2814, 1434)` | — |
| 27 | `BM-KP-VAULT-RFID` | `WiredEndDevice-PT` | `(2818, 1452)` | — |

### Cabang Kota Yogyakarta (10.5.0.0/16) (`27` device)

| No | Nama Perangkat | Model PT | Koordinat Canvas `(X, Y)` | Keterangan / Modul / IP Statis |
|---:|---|---|---:|---|
| 1 | `BM-YK-ALARM1` | `WiredEndDevice-PT` | `(1118, 2037)` | — |
| 2 | `BM-YK-ANTREAN1` | `PC-PT` | `(414, 1934)` | — |
| 3 | `BM-YK-AP-GUEST` | `AccessPoint-PT` | `(518, 1948)` | — |
| 4 | `BM-YK-ATM1` | `PC-PT` | `(94, 2019)` | — |
| 5 | `BM-YK-CAM1` | `PC-PT` | `(1114, 1934)` | — |
| 6 | `BM-YK-CDM1` | `PC-PT` | `(214, 2019)` | — |
| 7 | `BM-YK-DIST1` | `3560-24PS` | `(188, 1744)` | — |
| 8 | `BM-YK-DIST2` | `3560-24PS` | `(388, 1744)` | — |
| 9 | `BM-YK-LAP-GUEST` | `Laptop-PT` | `(554, 2017)` | PT-LAPTOP-NM-1W (`Wireless0`) |
| 10 | `BM-YK-NVR1` | `Server-PT` | `(1176, 1918)` | Static `10.5.50.10` |
| 11 | `BM-YK-PANIC1` | `WiredEndDevice-PT` | `(1218, 2037)` | — |
| 12 | `BM-YK-PC-CS1` | `PC-PT` | `(94, 1934)` | — |
| 13 | `BM-YK-PC-KACAB` | `PC-PT` | `(714, 1934)` | — |
| 14 | `BM-YK-PC-KREDIT1` | `PC-PT` | `(794, 1934)` | — |
| 15 | `BM-YK-PC-OPS1` | `PC-PT` | `(874, 1934)` | — |
| 16 | `BM-YK-PC-TELLER1` | `PC-PT` | `(14, 1934)` | — |
| 17 | `BM-YK-PH-BO1` | `7960` | `(1028, 1930)` | IP_PHONE_POWER_ADAPTER |
| 18 | `BM-YK-PH-CS1` | `7960` | `(168, 1930)` | IP_PHONE_POWER_ADAPTER |
| 19 | `BM-YK-PRT-BO1` | `Printer-PT` | `(934, 1948)` | — |
| 20 | `BM-YK-PRT-CS1` | `Printer-PT` | `(314, 1948)` | — |
| 21 | `BM-YK-PRT-STRUK1` | `Printer-PT` | `(234, 1948)` | — |
| 22 | `BM-YK-R1` | `2911` | `(314, 1670)` | 1x HWIC-2T |
| 23 | `BM-YK-SW-BO` | `2960-24TT` | `(812, 1851)` | — |
| 24 | `BM-YK-SW-FO` | `2960-24TT` | `(152, 1851)` | — |
| 25 | `BM-YK-TV1` | `WiredEndDevice-PT` | `(418, 1952)` | — |
| 26 | `BM-YK-VAULT-CAM` | `PC-PT` | `(1274, 1934)` | — |
| 27 | `BM-YK-VAULT-RFID` | `WiredEndDevice-PT` | `(1278, 1952)` | — |

---

## 2. Tabel Koneksi Port-ke-Port Lengkap (`216` Kabel)

| No | Perangkat A | Port A | Perangkat B | Port B | Jenis Kabel (PT) | Padanan Fisik |
|---:|---|---|---|---|---|---|
| 1 | `BM-EXT-INTERBANK` | `GigabitEthernet0/0` | `BM-EXT-SW-IB` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 2 | `BM-EXT-ISP-RTR` | `GigabitEthernet0/2` | `BM-EXT-NASABAH` | `FastEthernet0` | Copper Cross-Over | Copper Cross-Over |
| 3 | `BM-EXT-SW-IB` | `FastEthernet0/1` | `BM-EXT-SRV-BIFAST` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 4 | `BM-EXT-SW-IB` | `FastEthernet0/2` | `BM-EXT-BIFAST` | `Ethernet6` | Copper Straight-Through | Copper Straight-Through |
| 5 | `BM-EXT-SW-IB` | `FastEthernet0/3` | `BM-EXT-CARDNET` | `Ethernet6` | Copper Straight-Through | Copper Straight-Through |
| 6 | `BM-EXT-SW-IB` | `FastEthernet0/4` | `BM-EXT-ATMBERSAMA` | `Ethernet6` | Copper Straight-Through | Copper Straight-Through |
| 7 | `BM-PUSAT-ASA1` | `GigabitEthernet1/2` | `BM-PUSAT-SW-DMZ` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 8 | `BM-PUSAT-ASA1` | `GigabitEthernet1/3` | `BM-PUSAT-SW-EDGE` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 9 | `BM-PUSAT-CORE1` | `FastEthernet0/1` | `BM-PUSAT-SW-OPS` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 10 | `BM-PUSAT-CORE1` | `FastEthernet0/2` | `BM-PUSAT-SW-CORP` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 11 | `BM-PUSAT-CORE1` | `FastEthernet0/23` | `BM-PUSAT-CORE2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 12 | `BM-PUSAT-CORE1` | `FastEthernet0/24` | `BM-PUSAT-CORE2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 13 | `BM-PUSAT-CORE1` | `FastEthernet0/3` | `BM-PUSAT-SW-ITSEC` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 14 | `BM-PUSAT-CORE1` | `GigabitEthernet0/1` | `BM-PUSAT-R1` | `GigabitEthernet0/2` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 15 | `BM-PUSAT-CORE1` | `GigabitEthernet0/2` | `BM-PUSAT-SW-SRV` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 16 | `BM-PUSAT-CORE2` | `FastEthernet0/1` | `BM-PUSAT-SW-OPS` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 17 | `BM-PUSAT-CORE2` | `FastEthernet0/2` | `BM-PUSAT-SW-CORP` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 18 | `BM-PUSAT-CORE2` | `FastEthernet0/3` | `BM-PUSAT-SW-ITSEC` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 19 | `BM-PUSAT-CORE2` | `GigabitEthernet0/1` | `BM-PUSAT-R2` | `GigabitEthernet0/2` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 20 | `BM-PUSAT-CORE2` | `GigabitEthernet0/2` | `BM-PUSAT-SW-SRV` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 21 | `BM-PUSAT-R1` | `GigabitEthernet0/0` | `BM-EXT-ISP-RTR` | `GigabitEthernet0/0` | Copper Straight-Through | Copper Straight-Through |
| 22 | `BM-PUSAT-R1` | `Serial0/0/0` | `BM-SLM-R1` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 23 | `BM-PUSAT-R1` | `Serial0/0/1` | `BM-BTL-R1` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 24 | `BM-PUSAT-R1` | `Serial0/1/0` | `BM-GK-R1` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 25 | `BM-PUSAT-R1` | `Serial0/1/1` | `BM-KP-R1` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 26 | `BM-PUSAT-R1` | `Serial0/2/0` | `BM-YK-R1` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 27 | `BM-PUSAT-R1` | `Serial0/2/1` | `BM-EXT-INTERBANK` | `Serial0/0/0` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 28 | `BM-PUSAT-R2` | `GigabitEthernet0/0` | `BM-EXT-ISP-RTR` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 29 | `BM-PUSAT-R2` | `Serial0/0/0` | `BM-SLM-R1` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 30 | `BM-PUSAT-R2` | `Serial0/0/1` | `BM-BTL-R1` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 31 | `BM-PUSAT-R2` | `Serial0/1/0` | `BM-GK-R1` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 32 | `BM-PUSAT-R2` | `Serial0/1/1` | `BM-KP-R1` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 33 | `BM-PUSAT-R2` | `Serial0/2/0` | `BM-YK-R1` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 34 | `BM-PUSAT-R2` | `Serial0/2/1` | `BM-EXT-INTERBANK` | `Serial0/0/1` | Serial DCE | WAN Fiber / Metro-E (Serial DCE di PT) |
| 35 | `BM-PUSAT-SW-CORP` | `FastEthernet0/1` | `BM-PUSAT-PC-DIREKSI` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 36 | `BM-PUSAT-SW-CORP` | `FastEthernet0/11` | `BM-PUSAT-PRT-DIREKSI` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 37 | `BM-PUSAT-SW-CORP` | `FastEthernet0/12` | `BM-PUSAT-PH-RAPAT` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 38 | `BM-PUSAT-SW-CORP` | `FastEthernet0/13` | `BM-PUSAT-AP1` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 39 | `BM-PUSAT-SW-CORP` | `FastEthernet0/2` | `BM-PUSAT-PH-DIREKSI` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 40 | `BM-PUSAT-SW-CORP` | `FastEthernet0/3` | `BM-PUSAT-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 41 | `BM-PUSAT-SW-CORP` | `FastEthernet0/6` | `BM-PUSAT-PC-KEU1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 42 | `BM-PUSAT-SW-CORP` | `FastEthernet0/9` | `BM-PUSAT-PC-HRD1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 43 | `BM-PUSAT-SW-DMZ` | `FastEthernet0/1` | `BM-PUSAT-SRV-WEB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 44 | `BM-PUSAT-SW-EDGE` | `FastEthernet0/1` | `BM-PUSAT-R1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 45 | `BM-PUSAT-SW-EDGE` | `FastEthernet0/2` | `BM-PUSAT-R2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through |
| 46 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/1` | `BM-PUSAT-PC-IT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 47 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/12` | `BM-PUSAT-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 48 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/13` | `BM-PUSAT-RFID1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 49 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/14` | `BM-PUSAT-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 50 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/15` | `BM-PUSAT-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 51 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/2` | `BM-PUSAT-PC-IT2` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 52 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/4` | `BM-PUSAT-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 53 | `BM-PUSAT-SW-ITSEC` | `FastEthernet0/5` | `BM-PUSAT-CAM2` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 54 | `BM-PUSAT-SW-OPS` | `FastEthernet0/1` | `BM-PUSAT-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 55 | `BM-PUSAT-SW-OPS` | `FastEthernet0/11` | `BM-PUSAT-PRT-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 56 | `BM-PUSAT-SW-OPS` | `FastEthernet0/13` | `BM-PUSAT-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 57 | `BM-PUSAT-SW-OPS` | `FastEthernet0/2` | `BM-PUSAT-PC-TELLER2` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 58 | `BM-PUSAT-SW-OPS` | `FastEthernet0/5` | `BM-PUSAT-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 59 | `BM-PUSAT-SW-OPS` | `FastEthernet0/6` | `BM-PUSAT-PC-CS2` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 60 | `BM-PUSAT-SW-OPS` | `FastEthernet0/9` | `BM-PUSAT-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 61 | `BM-PUSAT-SW-SRV` | `FastEthernet0/1` | `BM-PUSAT-SRV-DHCPDNS` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 62 | `BM-PUSAT-SW-SRV` | `FastEthernet0/10` | `BM-PUSAT-WLC1` | `GigabitEthernet1` | Copper Straight-Through | Copper Straight-Through |
| 63 | `BM-PUSAT-SW-SRV` | `FastEthernet0/11` | `BM-PUSAT-ASA1` | `GigabitEthernet1/1` | Copper Straight-Through | Copper Straight-Through |
| 64 | `BM-PUSAT-SW-SRV` | `FastEthernet0/2` | `BM-PUSAT-SRV-CORE` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 65 | `BM-PUSAT-SW-SRV` | `FastEthernet0/3` | `BM-PUSAT-SRV-DB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 66 | `BM-PUSAT-SW-SRV` | `FastEthernet0/4` | `BM-PUSAT-SRV-ATMSW` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 67 | `BM-PUSAT-SW-SRV` | `FastEthernet0/5` | `BM-PUSAT-SRV-MAIL` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 68 | `BM-PUSAT-SW-SRV` | `FastEthernet0/6` | `BM-PUSAT-SRV-FILE` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 69 | `BM-PUSAT-SW-SRV` | `FastEthernet0/7` | `BM-PUSAT-SRV-SYSLOG` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 70 | `BM-PUSAT-SW-SRV` | `FastEthernet0/8` | `BM-PUSAT-SRV-BACKUP` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 71 | `BM-PUSAT-SW-SRV` | `FastEthernet0/9` | `BM-PUSAT-CME1` | `FastEthernet0/0` | Copper Straight-Through | Copper Straight-Through |
| 72 | `BM-SLM-DIST1` | `FastEthernet0/1` | `BM-SLM-SW-BO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 73 | `BM-SLM-DIST1` | `FastEthernet0/23` | `BM-SLM-DIST2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 74 | `BM-SLM-DIST1` | `FastEthernet0/24` | `BM-SLM-DIST2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 75 | `BM-SLM-DIST1` | `GigabitEthernet0/2` | `BM-SLM-SW-FO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 76 | `BM-SLM-DIST2` | `FastEthernet0/1` | `BM-SLM-SW-BO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 77 | `BM-SLM-DIST2` | `GigabitEthernet0/2` | `BM-SLM-SW-FO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 78 | `BM-SLM-R1` | `GigabitEthernet0/0` | `BM-SLM-DIST1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 79 | `BM-SLM-R1` | `GigabitEthernet0/1` | `BM-SLM-DIST2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 80 | `BM-SLM-SW-BO` | `FastEthernet0/1` | `BM-SLM-PC-KACAB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 81 | `BM-SLM-SW-BO` | `FastEthernet0/12` | `BM-SLM-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 82 | `BM-SLM-SW-BO` | `FastEthernet0/16` | `BM-SLM-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 83 | `BM-SLM-SW-BO` | `FastEthernet0/17` | `BM-SLM-VAULT-CAM` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 84 | `BM-SLM-SW-BO` | `FastEthernet0/18` | `BM-SLM-VAULT-RFID` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 85 | `BM-SLM-SW-BO` | `FastEthernet0/19` | `BM-SLM-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 86 | `BM-SLM-SW-BO` | `FastEthernet0/2` | `BM-SLM-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 87 | `BM-SLM-SW-BO` | `FastEthernet0/20` | `BM-SLM-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 88 | `BM-SLM-SW-BO` | `FastEthernet0/4` | `BM-SLM-PC-OPS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 89 | `BM-SLM-SW-BO` | `FastEthernet0/6` | `BM-SLM-PRT-BO1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 90 | `BM-SLM-SW-BO` | `FastEthernet0/8` | `BM-SLM-PH-BO1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 91 | `BM-SLM-SW-FO` | `FastEthernet0/1` | `BM-SLM-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 92 | `BM-SLM-SW-FO` | `FastEthernet0/10` | `BM-SLM-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 93 | `BM-SLM-SW-FO` | `FastEthernet0/11` | `BM-SLM-ANTREAN1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 94 | `BM-SLM-SW-FO` | `FastEthernet0/12` | `BM-SLM-TV1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 95 | `BM-SLM-SW-FO` | `FastEthernet0/13` | `BM-SLM-AP-GUEST` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 96 | `BM-SLM-SW-FO` | `FastEthernet0/14` | `BM-SLM-ATM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 97 | `BM-SLM-SW-FO` | `FastEthernet0/16` | `BM-SLM-CDM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 98 | `BM-SLM-SW-FO` | `FastEthernet0/4` | `BM-SLM-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 99 | `BM-SLM-SW-FO` | `FastEthernet0/6` | `BM-SLM-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 100 | `BM-SLM-SW-FO` | `FastEthernet0/8` | `BM-SLM-PRT-STRUK1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 101 | `BM-BTL-DIST1` | `FastEthernet0/1` | `BM-BTL-SW-BO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 102 | `BM-BTL-DIST1` | `FastEthernet0/23` | `BM-BTL-DIST2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 103 | `BM-BTL-DIST1` | `FastEthernet0/24` | `BM-BTL-DIST2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 104 | `BM-BTL-DIST1` | `GigabitEthernet0/2` | `BM-BTL-SW-FO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 105 | `BM-BTL-DIST2` | `FastEthernet0/1` | `BM-BTL-SW-BO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 106 | `BM-BTL-DIST2` | `GigabitEthernet0/2` | `BM-BTL-SW-FO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 107 | `BM-BTL-R1` | `GigabitEthernet0/0` | `BM-BTL-DIST1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 108 | `BM-BTL-R1` | `GigabitEthernet0/1` | `BM-BTL-DIST2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 109 | `BM-BTL-SW-BO` | `FastEthernet0/1` | `BM-BTL-PC-KACAB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 110 | `BM-BTL-SW-BO` | `FastEthernet0/12` | `BM-BTL-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 111 | `BM-BTL-SW-BO` | `FastEthernet0/16` | `BM-BTL-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 112 | `BM-BTL-SW-BO` | `FastEthernet0/17` | `BM-BTL-VAULT-CAM` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 113 | `BM-BTL-SW-BO` | `FastEthernet0/18` | `BM-BTL-VAULT-RFID` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 114 | `BM-BTL-SW-BO` | `FastEthernet0/19` | `BM-BTL-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 115 | `BM-BTL-SW-BO` | `FastEthernet0/2` | `BM-BTL-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 116 | `BM-BTL-SW-BO` | `FastEthernet0/20` | `BM-BTL-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 117 | `BM-BTL-SW-BO` | `FastEthernet0/4` | `BM-BTL-PC-OPS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 118 | `BM-BTL-SW-BO` | `FastEthernet0/6` | `BM-BTL-PRT-BO1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 119 | `BM-BTL-SW-BO` | `FastEthernet0/8` | `BM-BTL-PH-BO1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 120 | `BM-BTL-SW-FO` | `FastEthernet0/1` | `BM-BTL-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 121 | `BM-BTL-SW-FO` | `FastEthernet0/10` | `BM-BTL-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 122 | `BM-BTL-SW-FO` | `FastEthernet0/11` | `BM-BTL-ANTREAN1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 123 | `BM-BTL-SW-FO` | `FastEthernet0/12` | `BM-BTL-TV1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 124 | `BM-BTL-SW-FO` | `FastEthernet0/13` | `BM-BTL-AP-GUEST` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 125 | `BM-BTL-SW-FO` | `FastEthernet0/14` | `BM-BTL-ATM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 126 | `BM-BTL-SW-FO` | `FastEthernet0/16` | `BM-BTL-CDM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 127 | `BM-BTL-SW-FO` | `FastEthernet0/4` | `BM-BTL-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 128 | `BM-BTL-SW-FO` | `FastEthernet0/6` | `BM-BTL-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 129 | `BM-BTL-SW-FO` | `FastEthernet0/8` | `BM-BTL-PRT-STRUK1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 130 | `BM-GK-DIST1` | `FastEthernet0/1` | `BM-GK-SW-BO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 131 | `BM-GK-DIST1` | `FastEthernet0/23` | `BM-GK-DIST2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 132 | `BM-GK-DIST1` | `FastEthernet0/24` | `BM-GK-DIST2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 133 | `BM-GK-DIST1` | `GigabitEthernet0/2` | `BM-GK-SW-FO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 134 | `BM-GK-DIST2` | `FastEthernet0/1` | `BM-GK-SW-BO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 135 | `BM-GK-DIST2` | `GigabitEthernet0/2` | `BM-GK-SW-FO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 136 | `BM-GK-R1` | `GigabitEthernet0/0` | `BM-GK-DIST1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 137 | `BM-GK-R1` | `GigabitEthernet0/1` | `BM-GK-DIST2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 138 | `BM-GK-SW-BO` | `FastEthernet0/1` | `BM-GK-PC-KACAB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 139 | `BM-GK-SW-BO` | `FastEthernet0/12` | `BM-GK-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 140 | `BM-GK-SW-BO` | `FastEthernet0/16` | `BM-GK-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 141 | `BM-GK-SW-BO` | `FastEthernet0/17` | `BM-GK-VAULT-CAM` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 142 | `BM-GK-SW-BO` | `FastEthernet0/18` | `BM-GK-VAULT-RFID` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 143 | `BM-GK-SW-BO` | `FastEthernet0/19` | `BM-GK-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 144 | `BM-GK-SW-BO` | `FastEthernet0/2` | `BM-GK-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 145 | `BM-GK-SW-BO` | `FastEthernet0/20` | `BM-GK-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 146 | `BM-GK-SW-BO` | `FastEthernet0/4` | `BM-GK-PC-OPS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 147 | `BM-GK-SW-BO` | `FastEthernet0/6` | `BM-GK-PRT-BO1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 148 | `BM-GK-SW-BO` | `FastEthernet0/8` | `BM-GK-PH-BO1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 149 | `BM-GK-SW-FO` | `FastEthernet0/1` | `BM-GK-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 150 | `BM-GK-SW-FO` | `FastEthernet0/10` | `BM-GK-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 151 | `BM-GK-SW-FO` | `FastEthernet0/11` | `BM-GK-ANTREAN1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 152 | `BM-GK-SW-FO` | `FastEthernet0/12` | `BM-GK-TV1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 153 | `BM-GK-SW-FO` | `FastEthernet0/13` | `BM-GK-AP-GUEST` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 154 | `BM-GK-SW-FO` | `FastEthernet0/14` | `BM-GK-ATM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 155 | `BM-GK-SW-FO` | `FastEthernet0/16` | `BM-GK-CDM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 156 | `BM-GK-SW-FO` | `FastEthernet0/4` | `BM-GK-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 157 | `BM-GK-SW-FO` | `FastEthernet0/6` | `BM-GK-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 158 | `BM-GK-SW-FO` | `FastEthernet0/8` | `BM-GK-PRT-STRUK1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 159 | `BM-KP-DIST1` | `FastEthernet0/1` | `BM-KP-SW-BO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 160 | `BM-KP-DIST1` | `FastEthernet0/23` | `BM-KP-DIST2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 161 | `BM-KP-DIST1` | `FastEthernet0/24` | `BM-KP-DIST2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 162 | `BM-KP-DIST1` | `GigabitEthernet0/2` | `BM-KP-SW-FO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 163 | `BM-KP-DIST2` | `FastEthernet0/1` | `BM-KP-SW-BO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 164 | `BM-KP-DIST2` | `GigabitEthernet0/2` | `BM-KP-SW-FO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 165 | `BM-KP-R1` | `GigabitEthernet0/0` | `BM-KP-DIST1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 166 | `BM-KP-R1` | `GigabitEthernet0/1` | `BM-KP-DIST2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 167 | `BM-KP-SW-BO` | `FastEthernet0/1` | `BM-KP-PC-KACAB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 168 | `BM-KP-SW-BO` | `FastEthernet0/12` | `BM-KP-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 169 | `BM-KP-SW-BO` | `FastEthernet0/16` | `BM-KP-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 170 | `BM-KP-SW-BO` | `FastEthernet0/17` | `BM-KP-VAULT-CAM` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 171 | `BM-KP-SW-BO` | `FastEthernet0/18` | `BM-KP-VAULT-RFID` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 172 | `BM-KP-SW-BO` | `FastEthernet0/19` | `BM-KP-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 173 | `BM-KP-SW-BO` | `FastEthernet0/2` | `BM-KP-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 174 | `BM-KP-SW-BO` | `FastEthernet0/20` | `BM-KP-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 175 | `BM-KP-SW-BO` | `FastEthernet0/4` | `BM-KP-PC-OPS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 176 | `BM-KP-SW-BO` | `FastEthernet0/6` | `BM-KP-PRT-BO1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 177 | `BM-KP-SW-BO` | `FastEthernet0/8` | `BM-KP-PH-BO1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 178 | `BM-KP-SW-FO` | `FastEthernet0/1` | `BM-KP-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 179 | `BM-KP-SW-FO` | `FastEthernet0/10` | `BM-KP-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 180 | `BM-KP-SW-FO` | `FastEthernet0/11` | `BM-KP-ANTREAN1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 181 | `BM-KP-SW-FO` | `FastEthernet0/12` | `BM-KP-TV1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 182 | `BM-KP-SW-FO` | `FastEthernet0/13` | `BM-KP-AP-GUEST` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 183 | `BM-KP-SW-FO` | `FastEthernet0/14` | `BM-KP-ATM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 184 | `BM-KP-SW-FO` | `FastEthernet0/16` | `BM-KP-CDM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 185 | `BM-KP-SW-FO` | `FastEthernet0/4` | `BM-KP-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 186 | `BM-KP-SW-FO` | `FastEthernet0/6` | `BM-KP-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 187 | `BM-KP-SW-FO` | `FastEthernet0/8` | `BM-KP-PRT-STRUK1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 188 | `BM-YK-DIST1` | `FastEthernet0/1` | `BM-YK-SW-BO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 189 | `BM-YK-DIST1` | `FastEthernet0/23` | `BM-YK-DIST2` | `FastEthernet0/23` | Copper Cross-Over | Copper Cross-Over |
| 190 | `BM-YK-DIST1` | `FastEthernet0/24` | `BM-YK-DIST2` | `FastEthernet0/24` | Copper Cross-Over | Copper Cross-Over |
| 191 | `BM-YK-DIST1` | `GigabitEthernet0/2` | `BM-YK-SW-FO` | `GigabitEthernet0/1` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 192 | `BM-YK-DIST2` | `FastEthernet0/1` | `BM-YK-SW-BO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 193 | `BM-YK-DIST2` | `GigabitEthernet0/2` | `BM-YK-SW-FO` | `GigabitEthernet0/2` | Copper Cross-Over | Copper Cross-Over (Uplink Fiber di produksi) |
| 194 | `BM-YK-R1` | `GigabitEthernet0/0` | `BM-YK-DIST1` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 195 | `BM-YK-R1` | `GigabitEthernet0/1` | `BM-YK-DIST2` | `GigabitEthernet0/1` | Copper Straight-Through | Copper Straight-Through (Uplink Fiber di produksi) |
| 196 | `BM-YK-SW-BO` | `FastEthernet0/1` | `BM-YK-PC-KACAB` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 197 | `BM-YK-SW-BO` | `FastEthernet0/12` | `BM-YK-CAM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 198 | `BM-YK-SW-BO` | `FastEthernet0/16` | `BM-YK-NVR1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 199 | `BM-YK-SW-BO` | `FastEthernet0/17` | `BM-YK-VAULT-CAM` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 200 | `BM-YK-SW-BO` | `FastEthernet0/18` | `BM-YK-VAULT-RFID` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 201 | `BM-YK-SW-BO` | `FastEthernet0/19` | `BM-YK-ALARM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 202 | `BM-YK-SW-BO` | `FastEthernet0/2` | `BM-YK-PC-KREDIT1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 203 | `BM-YK-SW-BO` | `FastEthernet0/20` | `BM-YK-PANIC1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 204 | `BM-YK-SW-BO` | `FastEthernet0/4` | `BM-YK-PC-OPS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 205 | `BM-YK-SW-BO` | `FastEthernet0/6` | `BM-YK-PRT-BO1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 206 | `BM-YK-SW-BO` | `FastEthernet0/8` | `BM-YK-PH-BO1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 207 | `BM-YK-SW-FO` | `FastEthernet0/1` | `BM-YK-PC-TELLER1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 208 | `BM-YK-SW-FO` | `FastEthernet0/10` | `BM-YK-PRT-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 209 | `BM-YK-SW-FO` | `FastEthernet0/11` | `BM-YK-ANTREAN1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 210 | `BM-YK-SW-FO` | `FastEthernet0/12` | `BM-YK-TV1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 211 | `BM-YK-SW-FO` | `FastEthernet0/13` | `BM-YK-AP-GUEST` | `Port 0` | Copper Straight-Through | Copper Straight-Through |
| 212 | `BM-YK-SW-FO` | `FastEthernet0/14` | `BM-YK-ATM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 213 | `BM-YK-SW-FO` | `FastEthernet0/16` | `BM-YK-CDM1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 214 | `BM-YK-SW-FO` | `FastEthernet0/4` | `BM-YK-PC-CS1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
| 215 | `BM-YK-SW-FO` | `FastEthernet0/6` | `BM-YK-PH-CS1` | `Switch` | Copper Straight-Through | Copper Straight-Through |
| 216 | `BM-YK-SW-FO` | `FastEthernet0/8` | `BM-YK-PRT-STRUK1` | `FastEthernet0` | Copper Straight-Through | Copper Straight-Through |
