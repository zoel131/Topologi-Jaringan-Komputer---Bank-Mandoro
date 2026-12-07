# Panduan Demo Langsung — Proyek Jaringan BANK MANDORO

Panduan ini disusun untuk membantu presenter menjalankan demonstrasi langsung (*live demo*) jaringan **BANK MANDORO** pada **Cisco Packet Tracer 8.x** menggunakan berkas `LUARAN-DOSEN/BANK-MANDORO-FINAL-RAPI.pkt.pka` dengan durasi ideal **8–10 menit**.

> **Persiapan Sebelum Demo (2 Menit Sebelum Mulai):**
> 1. Buka `BANK-MANDORO-FINAL-RAPI.pkt.pka` di Cisco Packet Tracer.
> 2. Tekan tombol **Fast Forward Time** (`Alt+D`) 2–3 kali agar seluruh STP, LACP, HSRP, dan OSPF konvergen.
> 3. Periksa cepat `BM-PUSAT-R1# show ip interface brief` — pastikan `Serial0/0/0` berstatus `up/up` (jika `up/down`, lakukan `shut` lalu `no shut` pada `BM-PUSAT-R1 Se0/0/0` dan `BM-SLM-R1 Se0/0/0`).
> 4. Kredensial akses perangkat: `username admin` / password SSH `MandoroSSH!2026` / enable secret `MandoroAdm!2026`.

---

## Urutan Demonstrasi (6 Tahap Terstruktur)

### Tahap 1 — Verifikasi Control Plane L2 & L3 (EtherChannel, STP, HSRP, OSPF)
**Perangkat:** `BM-PUSAT-CORE1` dan `BM-SLM-DIST1`

| Perintah Cisco IOS | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| `show etherchannel summary` | `Po1(SU)` dengan protokol `LACP` dan anggota `Fa0/23(P) Fa0/24(P)` | "Dua kabel fisik antar-switch core/distribusi digabung menjadi satu jalur logis LACP 200 Mbps Full-Duplex tanpa diblokir STP." |
| `show spanning-tree vlan 10` | `Root ID Priority 4106` (`This bridge is the root`) | "CORE1 di Pusat dan DIST1 di setiap cabang diset sebagai Root Bridge Primary (4096) agar jalur Layer 2 selalu searah dengan HSRP Active." |
| `show standby brief` | Seluruh SVI berstatus `Active` di Primary (VIP `.1`), `Standby` di Secondary | "HSRP v2 menyediakan gateway virtual `.1`. Jika CORE1 atau DIST1 mati, perangkat Standby langsung mengambil alih." |
| `show ip ospf neighbor` | Seluruh neighbor berstatus `FULL` | "OSPF Area 0 menghubungkan Kantor Pusat dengan kelima cabang secara dinamis melalui jalur WAN utama dan cadangan." |

---

### Tahap 2 — Layanan DHCP & Konektivitas End-to-End (Pusat, Cabang, Lintas Cabang)
**Perangkat:** `BM-SLM-PC-TELLER1`, `BM-BTL-PC-TELLER1`, `BM-PUSAT-SRV-ATMSW`

| Perintah (Desktop -> Command Prompt) | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| `ipconfig` (pada `BM-SLM-PC-TELLER1`) | IP `10.1.10.50+`, Mask `/24`, Gateway `10.1.10.1`, DNS `10.0.100.10` | "Setiap klien cabang otomatis mendapat IP dari IOS DHCP Router cabang via DHCP Relay, dengan rentang `.1–.49` dicadangkan untuk perangkat statis." |
| `ping 10.0.100.20` (dari `BM-SLM-PC-TELLER1`) | `Reply from 10.0.100.20` (`4/4` sukses) | "Teller Cabang Sleman terhubung langsung ke Server Core Banking di Data Center Kantor Pusat." |
| `nslookup core.bankmandoro.co.id` | `Address: 10.0.100.20` | "Resolusi DNS terpusat pada `BM-PUSAT-SRV-DHCPDNS` bekerja lintas WAN." |
| `ping 10.5.10.54` (dari `BM-BTL-PC-TELLER1`) | `Reply from 10.5.10.54` (`4/4` sukses) | "Komunikasi lintas cabang Bantul ke Kota Yogyakarta berjalan mulus melalui Hub Kantor Pusat." |

---

### Tahap 3 — Isolasi Extended ACL Antar-VLAN & Firewall Perimeter ASA 5506-X DMZ
**Perangkat:** `BM-SLM-ATM1`, `BM-SLM-LAP-GUEST`, `BM-EXT-PC-NASABAH`, `BM-PUSAT-ASA1`

| Perintah / Metode | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| `ping 10.0.100.30` (dari `BM-SLM-ATM1`) | `Reply from 10.0.100.30` (sukses) | "Mesin ATM hanya diizinkan menghubungi Server ATM Switching (`10.0.100.30`)." |
| `ping 10.0.100.20` (dari `BM-SLM-ATM1`) | `Destination host unreachable` (ditolak) | "ACL-VLAN85-ATM langsung memblokir upaya akses dari mesin ATM menuju Core Banking." |
| `ping 10.0.100.20` lalu buka Web Browser `http://10.0.150.10` (dari `BM-SLM-LAP-GUEST`) | Ping ditolak; halaman `Bank Mandoro - Internet Banking` terbuka | "WiFi tamu terisolasi total dari jaringan internal `10.0.0.0/8`, namun tetap bisa membuka portal Web DMZ." |
| Web Browser `http://203.0.113.10` (dari `BM-EXT-PC-NASABAH`) & `show xlate` di `BM-PUSAT-ASA1` | Portal Web terbuka; terlihat translasi Static NAT DMZ; ping ke `10.0.100.20` ditolak | "Cisco ASA 5506-X mempublikasikan Web DMZ secara aman lewat Static NAT sambil memblokir total akses dari Internet ke Data Center." |

---

### Tahap 4 — Hardening Akses Manajemen (SSH v2 + ACL 99) & Keamanan Layer 2
**Perangkat:** `BM-PUSAT-PC-IT1`, `BM-PUSAT-PC-TELLER1`, `BM-SLM-SW-FO`

| Perintah | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| `ssh -l admin 10.0.90.2` (dari `BM-PUSAT-PC-IT1`) | Berhasil login hingga prompt `BM-PUSAT-CORE1#` | "Admin IT/NOC (`VLAN 120`) dapat mengelola seluruh 39 perangkat secara terenkripsi menggunakan SSH v2." |
| `ssh -l admin 10.0.90.2` (dari `BM-PUSAT-PC-TELLER1`) | `% Connection refused by remote host` | "Akses manajemen dari VLAN operasional Teller otomatis ditolak oleh `access-class 99 in`." |
| `show port-security` & `show ip dhcp snooping` (di `BM-SLM-SW-FO`) | Port akses `Secure-up` (`Max 2`, `Restrict`); uplink `Gi0/1–2` `Trusted` | "Port Security mencegah perangkat liar di meja operasional, sementara DHCP Snooping dan DAI melindungi dari Rogue DHCP dan ARP spoofing." |

---

### Tahap 5 — Layanan VoIP Terpusat (Cisco CallManager Express)
**Perangkat:** `BM-PUSAT-CME1`

| Perintah Cisco IOS | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| `show ephone` | **13/13** IP Phone Pusat & 5 Cabang (`1001`–`1501`) berstatus `REGISTERED` | "Satu server CME 2811 di Kantor Pusat melayani registrasi seluruh IP Phone di Pusat dan 5 cabang melalui Voice VLAN 60 dan DHCP Option 150." |

---

### Tahap 6 — Simulasi Live Failover (Dual-WAN OSPF & Gateway HSRP L3)
**Perangkat:** `BM-SLM-R1`, `BM-SLM-DIST1`, `BM-SLM-DIST2`, `BM-SLM-PC-TELLER1`

| Langkah & Perintah | Output yang Harus Diperlihatkan | Penjelasan Singkat untuk Presenter |
|---|---|---|
| **6A. Failover WAN:** Pada `BM-SLM-R1`:<br>`conf t` → `int s0/0/0` → `shutdown` | `show ip route 10.0.100.0` berpindah ke `10.255.1.5` (`Serial0/0/1`, metric `102`); `ping 10.0.100.20` tetap `Reply` | "Saat link WAN utama ke PUSAT-R1 putus, OSPF otomatis mengalihkan trafik cabang ke jalur WAN backup melalui PUSAT-R2." |
| **Pemulihan WAN:** `no shutdown` pada `s0/0/0` | Rute otomatis kembali ke `10.255.1.1` (`Serial0/0/0`, metric `12`) | "Begitu link utama pulih, trafik kembali ke jalur prioritas cost 10 secara otomatis." |
| **6B. Failover Gateway L3:** Klik `BM-SLM-DIST1` → tab **Physical** → matikan sakelar daya | Pada `BM-SLM-DIST2# show standby brief`, seluruh 10 SVI berubah menjadi `Active`; ping dari `BM-SLM-PC-TELLER1` ke `10.0.100.20` tetap tersambung | "Walaupun switch distribusi utama mati total, `DIST2` mengambil alih peran Active HSRP dalam hitungan detik sehingga transaksi cabang tidak terhenti." |
| **Pemulihan L3:** Nyalakan kembali `BM-SLM-DIST1` | `DIST1` kembali mengambil alih `Active` (`preempt`) dan `Po1(SU)` aktif kembali | "Fitur `standby preempt` mengembalikan topologi ke kondisi normal tanpa intervensi manual admin." |
