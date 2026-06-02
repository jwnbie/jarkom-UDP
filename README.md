# Advanced Multi-Client Chatroom Simulation Using User Datagram Protocol (UDP)

Proyek ini mengimplementasikan simulasi ruang obrolan multi-client real-time yang dirancang untuk memenuhi spesifikasi tugas Jaringan Komputer. Arsitektur sistem ini menggunakan model client-server connectionless yang dibangun menggunakan native socket API Python dan kapabilitas multi-threading.

## Identitas
* **Nama:** Lu'bah Al 'Aini
* **NRP:** 5024241082
* **Departemen:** Teknik Komputer
---

## Desain Arsitektur & Protokol

Rancangan sistem ini diturunkan langsung dari cetak biru topologi jaringan pada papan tulis, dengan mengimplementasikan mekanisme relai hub jaringan yang independen.

### 1. Arsitektur Backend Server (`server.py`)
Sisi backend dikendalikan oleh sebuah hub jaringan connectionless. Karena ketentuan tugas mewajibkan penggunaan protokol UDP (`socket.SOCK_DGRAM`) untuk NRP bernomor genap, server tidak melakukan mekanisme jabat tangan (handshake) yang menetap. Sebagai gantinya, server menangkap datagram masuk secara dinamis dan mengelola daftar registrasi rute manual (`clients = set()`) untuk melacak status koordinat dari setiap client yang aktif.

* **Konfigurasi IP:** Terikat pada `127.0.0.1` (localhost) untuk pengujian lingkungan lokal yang terisolasi dan aman.
* **Alokasi Port:** Terikat pada `9973`. Rentang port terdaftar ini dipilih untuk menghindari bentrok dengan port administratif bawaan sistem operasi (0–1023) serta menimpa jalur lokal standar yang sering kali telah digunakan oleh aplikasi lain.
* **Alokasi Buffer:** Ditetapkan sebesar `1024` bytes (1 KB). Batas memori yang dioptimalkan secara biner ini ($2^{10}$) meningkatkan efisiensi I/O pada tingkat kernel sistem operasi, sekaligus menyediakan ruang yang lebih dari cukup untuk transmisi datagram teks pendek secara instan.

### 2. Antarmuka Client (`chat_mclaren.py`)
Antarmuka client memodelkan simulasi sistem komunikasi radio pit-wall Formula 1 (dikonfigurasi untuk pembalap McLaren, Lando Norris dan Oscar Piastri). Untuk mencegah terjadinya pembekuan eksekusi (blocking) saat program menunggu input papan ketik dari pengguna, client memisahkan operasinya menggunakan pustaka `threading`. Fungsi penerimaan data (`receive_messages`) berjalan secara asinkron di latar belakang sebagai daemon thread, memungkinkan proses pengiriman data (`sendto`) dan penangkapan data (`recvfrom`) berlangsung secara bersamaan.

### 3. Port Jaringan (Server Statis vs Client Ephemeral)
* **Port Server (9973):** Bersifat sepenuhnya statis agar semua node client yang masuk memiliki koordinat tujuan yang pasti dan konstan.
* **Port Client (64226 & 52328):** Merupakan Port Ephemeral yang dialokasikan secara otomatis oleh kernel Sistem Operasi Windows saat runtime eksekusi untuk melacak setiap thread terminal individu yang berbagi alamat IP yang sama.

---

## Struktur Teknis Proyek

```text
jarkom-UDP/
│
├── server.py            # Hub pemrosesan dan perutean datagram UDP pusat
└── chat_mclaren.py      # Antarmuka client driver F1 asinkron multi-threaded
```
---
## Instruksi Penyebaran (Deployment)

### Fase 1: Inisialisasi Relai Pusat
Buka terminal utama Anda dan jalankan soket pendengar server:
```bash
python server.py
```
### Fase 2: Jalankan Node Client
Buka dua instance terminal terpisah (split-terminal) dan jalankan skrip antarmuka client:

Terminal Node A (Oscar Piastri):
```bash
python chat_mclaren.py
# Masukkan Nama Driver saat diminta: Oscar
```

Terminal Node B (Lando Norris):
```bash
python chat_mclaren.py
# Masukkan Nama Driver saat diminta: Lando
```
