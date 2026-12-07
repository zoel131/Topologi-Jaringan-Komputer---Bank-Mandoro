# Checklist Verifikasi Live — 4 Cabang Baru BANK MANDORO (Tahap 4)

Cabang yang digandakan secara otomatis melalui [`scripts/generate_branches.py`](scripts/generate_branches.py) dan [`data/branches.json`](data/branches.json):
- **BTL** — Bantul (`10.2.x.x`, WAN `Serial0/0/1` pada Pusat R1/R2)
- **GK** — Gunungkidul (`10.3.x.x`, WAN `Serial0/1/0` pada Pusat R1/R2)
- **KP** — Kulon Progo (`10.4.x.x`, WAN `Serial0/1/1` pada Pusat R1/R2)
- **YK** — Kota Yogyakarta (`10.5.x.x`, WAN `Serial0/2/0` pada Pusat R1/R2)

---

## 1. Template Generation & Diff-Check (vs Cabang Sleman)
- [x] Generator menghasilkan **25 file config** cabang dari 5 template (`R1`, `DIST1`, `DIST2`, `SW-FO`, `SW-BO`) tanpa edit manual.
- [x] `SLM` **5/5** role byte-identical terhadap config baseline Sleman.
- [x] `BTL`, `GK`, `KP`, `YK` (`20/20` perbandingan di [`DIFF-CHECK-CABANG.md`](DIFF-CHECK-CABANG.md)): **`logic_diff = 0` (`PASS`)**.

---

## 2. Deployment & L2/L3 Control Plane di Packet Tracer (`189` device `BM-*`)
- [x] **Device & Kabel:** `108` device cabang baru (`27` per cabang), `124` link (`31` per cabang), modul `HWIC-2T`, `IP_PHONE_POWER_ADAPTER` (`8/8`), `PT-LAPTOP-NM-1W` (`4/4`), dan serial WAN `BM-PUSAT-R1` / `BM-PUSAT-R2` (`no shutdown` + `write memory`).
- [x] **Push Config IOS:** `20/20` switch & router cabang berhasil di-deploy dengan `0` error dan disimpan ke NVRAM.
- [x] **EtherChannel LACP (`Po1(SU)`):** Terverifikasi pada `BM-{BTL,GK,KP,YK}-DIST1` dan `BM-{BTL,GK,KP,YK}-DIST2`.
- [x] **HSRP (10 SVI per cabang: VLAN 10, 20, 30, 40, 50, 60, 70, 80, 85, 90):** `DIST1` `Active` (`Pri 110 P`, `.N.x.2`) dan `DIST2` `Standby` (`Pri 100 P`, `.N.x.3`).
- [x] **Spanning Tree (`VLAN 10`):** `BM-{BTL,GK,KP,YK}-DIST1` menjadi Root Bridge (`Priority 4106`).
- [x] **OSPF Area 0:** `BM-{BTL,GK,KP,YK}-R1` memiliki `4/4` neighbor `FULL` (`DIST1`, `DIST2`, `BM-PUSAT-R1`, `BM-PUSAT-R2`); rute ke `10.0.100.0/24` (metric `12`) dan `10.0.150.0/24` (metric `21`) via `Serial0/0/0`.

---

## 3. Alamat IP End-Device (DHCP & NVR Static `21/21` per Cabang)

| Cabang | Total Leased | Sampel IP Terverifikasi |
|---|---|---|
| **BTL** (`10.2.x.x`) | **21/21** | `PC-TELLER1=10.2.10.50`, `PC-CS1=10.2.20.50`, `NVR1=10.2.50.10` (static), `PH-CS1=10.2.60.50`, `PH-BO1=10.2.60.52`, `LAP-GUEST=10.2.80.50`, `ATM1=10.2.85.51`, `CDM1=10.2.85.56` |
| **GK** (`10.3.x.x`) | **21/21** | `PC-TELLER1=10.3.10.50`, `PC-CS1=10.3.20.51`, `NVR1=10.3.50.10` (static), `PH-BO1=10.3.60.51`, `PH-CS1=10.3.60.52`, `LAP-GUEST=10.3.80.50`, `ATM1=10.3.85.50`, `CDM1=10.3.85.52` |
| **KP** (`10.4.x.x`) | **21/21** | `PC-TELLER1=10.4.10.54`, `PC-CS1=10.4.20.50`, `TV1=10.4.20.60`, `ANTREAN1=10.4.20.62`, `NVR1=10.4.50.10` (static), `PH-CS1=10.4.60.52`, `PH-BO1=10.4.60.53`, `LAP-GUEST=10.4.80.51`, `ATM1=10.4.85.54` |
| **YK** (`10.5.x.x`) | **21/21** | `PC-TELLER1=10.5.10.54`, `PC-CS1=10.5.20.57`, `NVR1=10.5.50.10` (static), `PH-CS1=10.5.60.51` (`CME 10.5.60.50`), `PH-BO1=10.5.60.52`, `LAP-GUEST=10.5.80.50`, `ATM1=10.5.85.52`, `CDM1=10.5.85.55` |

---

## 4. Verifikasi Layanan VoIP (`BM-PUSAT-CME1#show ephone`)
- [x] **13/13** IP Phone (`ephone-1` s.d. `ephone-13`, DN `1001`–`1501`) berstatus **`REGISTERED in SCCP ver 12 and Server in ver 8`** (`IDLE`), mencakup:
  - Pusat + Sleman (`ephone-1..5`): `10.0.60.51`, `10.0.60.53`, `10.0.60.50`, `10.1.60.51`, `10.1.60.50`
  - BTL (`ephone-6,7`): `10.2.60.50`, `10.2.60.51`
  - GK (`ephone-8,9`): `10.3.60.52`, `10.3.60.51`
  - KP (`ephone-10,12`): `10.4.60.54`, `10.4.60.51`
  - YK (`ephone-11,13`): `10.5.60.50`, `10.5.60.52`

---

## 5. Matriks Smoke Test Fungsional (`BTL`, `GK`, `KP`, `YK`)

| Uji | BTL (`10.2`) | GK (`10.3`) | KP (`10.4`) | YK (`10.5`) |
|---|---|---|---|---|
| `PC-TELLER1` ping `10.0.100.20` (Core) | [x] 3/4 reply (`avg 9ms`) | [x] 1/2 reply (`23ms`, ARP + timeout 60s) | [x] 3/4 reply (`avg 25ms`) | [x] 3/4 reply (`avg 30ms`) |
| `PC-TELLER1` `nslookup core.bankmandoro.co.id` | [x] `10.0.100.20` | [x] `10.0.100.20` | [x] `10.0.100.20` | [x] `10.0.100.20` |
| `ATM1` ping `10.0.100.30` (Permit) | [x] 3/4 reply (`avg 23ms`) | [x] 3/4 reply (`avg 13ms`) | [x] 3/4 reply (`avg 15ms`) | [x] 4/4 reply (`avg 65ms`) |
| `ATM1` ping `10.0.100.20` (Deny ACL) | [x] Unreachable (`10.2.85.2`) | [x] Unreachable (`10.3.85.2`) | [x] Unreachable (`10.4.85.2`) | [x] Unreachable (`10.5.85.2`) |
| `PC-CS1` ping `10.0.100.21` (Deny ACL) | [x] Unreachable (`10.2.20.2`) | [x] Unreachable (`10.3.20.2`) | [x] Unreachable (`10.4.20.2`) | [x] Unreachable (`10.5.20.2`) |
| `LAP-GUEST` ping `10.0.100.20` (Deny ACL) | [x] Unreachable (`10.2.80.2`) | [x] Unreachable (`10.3.80.2`) | [x] Unreachable (`10.4.80.2`) | [x] Unreachable (`10.5.80.2`) |
| `LAP-GUEST` HTTP `http://10.0.150.10` (DMZ) | [x] `Bank Mandoro - Internet Banking` | [x] `Bank Mandoro - Internet Banking` | [x] `Bank Mandoro - Internet Banking` | [x] `Bank Mandoro - Internet Banking` |
| `BM-PUSAT-PC-IT1` SSH `DIST1` (`10.N.90.2`) | [x] `BM-BTL-DIST1#` | [x] `BM-GK-DIST1#` | [x] `BM-KP-DIST1#` | [x] `BM-YK-DIST1#` |
| `PC-TELLER1` SSH `DIST1` (Deny ACL 99) | [x] `% Connection refused` | [x] `% Connection refused` | [x] `% Connection refused` | [x] `% Connection refused` |

### Uji Lintas Cabang (Cross-Branch)
- [x] `BM-BTL-PC-TELLER1` -> `ping 10.5.10.54` (`BM-YK-PC-TELLER1`): **4/4 reply (`0% loss`, `Minimum=4ms, Maximum=102ms, Average=47ms`)**.
