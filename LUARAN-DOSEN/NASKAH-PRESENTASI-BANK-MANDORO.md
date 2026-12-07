# Naskah Presentasi & Panduan Tanya-Jawab Dosen — BANK MANDORO

Dokumen pendamping [`Presentasi-BANK-MANDORO.pptx`](Presentasi-BANK-MANDORO.pptx) (16 slide) untuk presentasi proyek akhir mata kuliah **Jaringan Komputer 2 · FHRP Concepts**.

---

## Bagian 1 — Naskah Bicara Per Slide (Estimasi 10–12 Menit)

- **Slide 1 — Cover:**
  *"Selamat pagi/siang Bapak/Ibu Dosen dan teman-teman. Hari ini kami mempresentasikan proyek akhir Jaringan Komputer 2 dengan studi kasus perbankan **BANK MANDORO**, yang menghubungkan Kantor Pusat Yogyakarta beserta Data Center dan DMZ ke 5 Kantor Cabang di seluruh DIY."*
- **Slide 2 — Konteks & 7 Syarat Wajib Dosen:**
  *"Secara total topologi ini memiliki **189 perangkat** bernama `BM-*` dengan **216 kabel fisik** plus **12 link WiFi**, terbagi ke dalam **18 VLAN aktif plus Native VLAN 99**, dan **39 file konfigurasi** IOS/ASA. Seluruh 7 syarat wajib dosen — mulai dari VLAN, Rapid-PVST + LACP, HSRP v2, Port Security + Snooping + DAI, DHCP + SSH, skema IP terdokumentasi mekanis (`0 logic diff`), hingga luaran lengkap — sudah terpenuhi dan diuji langsung."*
- **Slide 3 — Justifikasi Pemilihan Perangkat:**
  *"Mengapa kami memilih model-model ini di Packet Tracer? Pertama, **Cisco 2911** dipilih untuk Router Edge Pusat dan Cabang karena memiliki 3 port Gigabit plus 3 slot HWIC (`HWIC-2T`) yang memungkinkan `PUSAT-R1/R2` menampung 6 link Serial untuk 5 cabang sekaligus + link Interbank. Kedua, **Cisco 2811** dipakai khusus sebagai **CME (`BM-PUSAT-CME1`)** karena satu-satunya router di Packet Tracer 8.x yang mendukung `telephony-service` untuk VoIP SCCP. Ketiga, **Cisco ASA 5506-X** dipilih sebagai firewall perimeter 3-zona (`inside`, `dmz`, `outside`) dengan Static NAT & inspeksi stateful. Keempat, **Catalyst 3560-24PS** sebagai switch L3 Core/Distribution untuk SVI Inter-VLAN, HSRP v2, Rapid-PVST Root, & LACP, sementara **Catalyst 2960-24TT** di lapisan akses mengamankan port user lewat Port Security, DHCP Snooping, DAI, dan Voice VLAN 60."*
- **Slide 4 — Arsitektur Topologi End-to-End:**
  *"Secara logis jaringan dibagi tiga zona besar: Zona Eksternal di atas (ISP1/ISP2 + Nasabah Internet + BI-FAST/CardNet/ATM Bersama), Kantor Pusat Yogyakarta di tengah, dan 5 Cabang DIY di bawah yang terhubung lewat jalur Dual-WAN OSPF — jalur utama lewat `PUSAT-R1` dengan OSPF cost `10`, dan backup lewat `PUSAT-R2` dengan cost `100`."*
- **Slide 5 — Peta Topologi Live PT (7 Kotak Warna):**
  *"Ini adalah peta koordinat live dari Packet Tracer setelah kami rapikan ke dalam 7 kotak warna dengan jarak antar kotak minimal `160 px`, `0` ikon bertumpuk, dan semua 189 perangkat tetap tersambung utuh."*
- **Slide 6 — Bedah Detail Kantor Pusat (`46` Device) & Eksternal (`8` Device):**
  *"Di Zona Eksternal sisi kiri ada `BM-EXT-NASABAH` (`192.0.2.10`) dan `ISP-RTR`, sisi kanan ada `INTERBANK`, Switch Interbank, Server `BI-FAST` (`172.16.100.10`), serta Cloud BI-FAST, CardNet, dan ATM Bersama. Di Kantor Pusat (`46` perangkat), susunannya dari atas ke bawah: Router Edge + ASA DMZ, lalu `CORE1/CORE2` sejajar terhubung LACP `Po1`, lalu 3 switch akses departemen (`SW-OPS` untuk Teller/CS, `SW-CORP` untuk Direksi/Kredit/Keuangan/HRD/WiFi Rapat, `SW-ITSEC` untuk Admin IT/NOC & Keamanan Gedung). Di sisi kanan terpisah ada blok **Server Farm / Data Center** berisi `SW-SRV`, `CME1`, `WLC1`, dan 8 server inti VLAN 100."*
- **Slide 7 — Bedah Detail Isi Tiap Cabang (`27` Device Seragam):**
  *"Setiap cabang memiliki struktur seragam `27` device: di atas Router `R1` + `DIST1/DIST2` sejajar ber-LACP dan HSRP; di kiri `SW-FO` melayani 11 perangkat Front Office (Teller, CS, IP Phone CS, Printer Struk/CS, Antrean, TV, AP + Laptop Guest, serta ATM dan CDM); di kanan `SW-BO` melayani Back Office (Kepala Cabang, Kredit, Ops, Printer BO, IP Phone BO, Kamera CCTV, NVR statis `.50.10`, Alarm, Panic Button), dan khusus pojok kanan bawah dipisahkan blok **VAULT** untuk `VAULT-CAM` dan `VAULT-RFID` tanpa akses WiFi."*
- **Slide 8 — Alur Transaksi End-to-End:**
  *"Terdapat 4 alur utama: (1) Teller/CS ke `SRV-CORE 10.0.100.20` lewat WAN utama; (2) ATM/CDM VLAN 85 yang dikunci ACL hanya ke `SRV-ATMSW 10.0.100.30` lalu ke `BI-FAST`; (3) Nasabah publik (`203.0.113.10`) maupun Guest WiFi (VLAN 80) hanya boleh ke Web DMZ `10.0.150.10`; (4) IP Phone 7960 di Voice VLAN 60 mengambil Option 150 dan teregistrasi ke `CME1 10.0.60.10`."*
- **Slide 9 — Skema IP, 18 VLAN, & Aturan Mekanis:**
  *"Seluruh pengalamatan memakai rumus mekanis `10.<N>.<VLAN>.0/24` di mana `N=0` Pusat dan `N=1..5` cabang, gateway HSRP selalu `.1` (VIP), `.2` Active, `.3` Standby, serta link WAN `/30` berurutan di `10.255.<N>.0/30` dan `.4/30`."*
- **Slide 10 — FHRP (HSRP v2), Rapid-PVST, & LACP:**
  *"Fokus mata kuliah FHRP Concepts ada di sini: `CORE1`/`DIST1` memegang HSRP Active (Priority `110`, `preempt`) dan STP Root (`4096`), sementara `CORE2`/`DIST2` sebagai Standby (Priority `100`, `preempt`) dan STP Secondary (`8192`) yang dihubungkan oleh trunk LACP `Po1` agar tidak terjadi loop namun tetap redundan."*
- **Slide 11 — Routing Dual-WAN OSPF & 3 Simulasi Failover:**
  *"Kami menguji 3 skenario failover langsung: (1) mematikan daya `PUSAT-CORE1`, `CORE2` langsung mengambil alih Active 16 SVI; (2) men-shutdown `Se0/0/0` `SLM-R1`, rute OSPF pindah ke `Se0/0/1` (`10.255.1.5`, metric `102`) dan kembali ke metric `12` saat dipulihkan; (3) mematikan daya `SLM-DIST1`, `DIST2` mengambil alih 10 SVI lalu `preempt` kembali saat `DIST1` dinyalakan."*
- **Slide 12 — Keamanan Berlapis:**
  *"Setiap port akses dilindungi Port Security (`max 2 sticky restrict`), DHCP Snooping, DAI, PortFast + BPDU Guard, sementara manajemen SSH v2 dibatasi `ACL 99` hanya dari IT/NOC dan VLAN 90. Antar VLAN dibatasi ACL ketat dan firewall ASA menjaga zona DMZ."*
- **Slide 13 — Layanan Enterprise (DHCP, DNS, Data Center, VoIP):**
  *"Pusat memakai server DHCP/DNS terdedikasi dengan 12 pool + `ip helper-address`, sedangkan tiap cabang memakai IOS DHCP Server lokal di `R1` agar klien tetap dapat IP bila WAN terputus. Seluruh **13/13 IP Phone 7960** (`1001–1501`) terverifikasi `REGISTERED` di `BM-PUSAT-CME1`."*
- **Slide 14 — Automasi Python (`0 Logic Diff`) & PTBuilder JS:**
  *"Ke-25 file config cabang dihasilkan otomatis dari 1 JSON dan 5 template oleh `generate_branches.py` dengan bukti `--diff-check` `20/20` perbandingan = `0 logic diff`. Kami juga mengekspor skrip JS PTBuilder dan tabel koneksi `216` kabel."*
- **Slide 15 — Rekap Uji 5 Cabang & Pasca-Perapian:**
  *"Seluruh 5 cabang lulus kontrol plane, DHCP `21/21`, ACL, HTTP DMZ, SSH, VoIP, uji lintas cabang `BTL -> YK` (`4/4` reply), dan pasca-perapian kanvas ke-5 cabang kembali teruji ping ke `10.0.100.20`."*
- **Slide 16 — Skenario Demo & Penutup:**
  *"Demikian presentasi kami, silakan jika Bapak/Ibu Dosen ingin melanjutkan ke sesi tanya-jawab atau memilih tahap demo langsung di Packet Tracer."*

---

## Bagian 2 — Bank Pertanyaan & Jawaban Dosen (Terkait Desain & Pemilihan Perangkat)

1. **Kenapa memakai Cisco `2911`, bukan `1941` atau `2901`?**
   - `2911` punya **3 port GigabitEthernet onboard** (untuk `ISP`, `Outside ASA/SW-EDGE`, dan `Core` di Pusat; serta `DIST1`, `DIST2`, dan cadangan di cabang) **ditambah 3 slot HWIC/EHWIC**. Di Kantor Pusat `R1` & `R2`, kami butuh **6 port Serial (`3 × HWIC-2T`)** untuk melayani 5 cabang sekaligus + 1 link Interbank. `1941` dan `2901` di Packet Tracer hanya punya 2 Gigabit dan slot HWIC lebih terbatas.
2. **Kenapa VoIP memakai router terpisah `2811` (`BM-PUSAT-CME1`), tidak digabung di `R1` atau `CORE1`?**
   - Di Packet Tracer 8.x, fitur **Call Manager Express (`telephony-service`, `ephone-dn`, `ephone`)** hanya tersedia di seri **2811** (bukan `2911` maupun `3560`). Memisahkannya sebagai server VoIP terdedikasi di Data Center (`10.0.60.10`) juga mengikuti praktik nyata agar beban sinyal SCCP/VoIP tidak membebani router WAN Edge.
3. **Kenapa memilih Cisco `ASA 5506-X` untuk firewall perimeter?**
   - `ASA 5506-X` di Packet Tracer memiliki **8 port Gigabit Layer 3 independen**, sehingga jauh lebih bersih memisahkan 3 zona keamanan nyata: `inside` (`security-level 100`), `dmz` (`security-level 50`), dan `outside` (`security-level 0`), mendukung Static NAT (`10.0.150.10 <-> 10.0.252.10`), Dynamic NAT keluar, dan inspeksi stateful `OUTSIDE-IN` / `DMZ-IN` (bandingkan dengan `ASA 5505` lama yang memakai VLAN switchport terbatas).
4. **Apa perbedaan peran Switch `3560-24PS` dan `2960-24TT` di desain ini?**
   - **`3560-24PS`** (Core Pusat & Distribution Cabang) berperan di **Layer 3**: `ip routing`, SVI gateway semua VLAN, **HSRP v2**, Extended ACL per VLAN, DHCP Relay (`ip helper-address`), OSPF Area 0, plus STP Root dan LACP. **`2960-24TT`** adalah murni **Layer 2 Access Switch** yang dekat ke end-device: mengaktifkan Voice VLAN `60`, Port Security (`max 2 sticky restrict`), DHCP Snooping, DAI, PortFast, BPDU Guard, dan mematikan port tak terpakai.
5. **Kenapa tiap cabang pakai `2` switch distribusi (`DIST1` & `DIST2`) padahal routernya cuma `1` (`R1`)?**
   - Pertama, syarat wajib **FHRP (HSRP)** mensyaratkan minimal 2 gateway Layer 3 per VLAN (`Active .2` & `Standby .3` berbagi VIP `.1`). Kedua, `SW-FO` dan `SW-BO` melakukan **dual-homing** (`Gi0/1` ke `DIST1`, `Gi0/2` ke `DIST2`) sehingga bila salah satu switch distribusi mati total, seluruh PC Teller, CS, ATM, dan IP Phone di kedua lantai tetap hidup lewat switch kedua.
6. **Bagaimana HSRP v2, Rapid-PVST, dan LACP bekerja bersama tanpa konflik?**
   - `DIST1` (atau `CORE1`) sengaja dijadikan **HSRP Active (`Priority 110`) sekaligus STP Root Bridge (`Priority 4096`)** untuk seluruh VLAN. Dengan menyatukan STP Root dan HSRP Active pada switch yang sama, trafik dari switch akses langsung menuju switch yang memegang VIP `.1` secara optimal (tidak memutar lewat link cross-link), sementara **LACP `Po1`** menggabungkan `Fa0/23–24` menjadi 1 link logis berbandwidth ganda antara switch primer dan sekunder.
7. **Mengapa perangkat Vault (`VAULT-CAM` & `VAULT-RFID`) dipisahkan dan dilarang pakai WiFi?**
   - Di perbankan nyata, ruang brankas (Vault) berada pada zona keamanan fisik tertinggi: gelombang WiFi rentan penyadapan/jamming dan VLAN 80 (Guest) tidak boleh pernah menyentuh jaringan internal. Oleh karena itu `VAULT-CAM` & `VAULT-RFID` menggunakan kabel langsung ke `SW-BO` (`VLAN 50`) dengan Port Security, DHCP Snooping, DAI, dan ACL pembatas ke Server Inti.
8. **Kenapa link WAN di Packet Tracer memakai Serial `HWIC-2T`, padahal di bank nyata pakai Fiber?**
   - Switch akses `2960-24TT` di PT 8.x tidak mendukung modul SFP fiber, sedangkan router `2911` di PT standar mensimulasikan link WAN antar kota via modul Serial `HWIC-2T`. Secara protokol routing (OSPF cost `10` vs `100` dan konvergensi failover), perilakunya identik dengan jalur Metro-E/Fiber utama dan backup di dunia nyata — hal ini juga kami jelaskan transparan di bab pengenalan perangkat.
