# Log Keputusan Data Analytics

## Project Customer Care Analytics - Lapaku

Tanggal: 30 Desember 2026

Tahap: Eksplorasi Data dan Persiapan Data Cleaning

## 1. Tujuan

Melakukan eksplorasi terhadap data mentah untuk
mengidentifikasi permasalahan kualitas data sebelum
melakukan transformasi dan perhitungan KPI.

## 2. Hasil Eksplorasi Data

### 2.1 Duplikasi Data

Temuan:
Dari 18.759 baris data tiket, terdapat 18.538
baris unik dan 221 baris duplikat identik.

Keputusan:
Menghapus duplikat menggunakan SELECT DISTINCT
pada tahap staging.

Alasan:
Menghindari perhitungan ganda terhadap volume
tiket dan biaya pelayanan.

### 2.2 Tiket Pengujian Internal

Temuan:
Terdapat 110 tiket unik dengan customer_id
berawalan TEST.

Keputusan:
Mengeluarkan tiket pengujian internal menggunakan
WHERE customer_id NOT LIKE 'TEST%'.

Alasan:
Menjaga agar hasil analisis mencerminkan
aktivitas pelanggan sebenarnya.

### 2.3 Ketidakkonsistenan Channel

Temuan:
Terdapat 10 variasi penulisan channel yang
mewakili empat jenis saluran komunikasi.

Keputusan:

| Data Asli | Standardisasi |
|---|---|
| chat, Chat, live_chat | chat |
| whatsapp, WhatsApp, WA | whatsapp |
| phone, telepon | phone |
| email, Email | email |

Alasan:
Menghindari fragmentasi kategori dalam proses
agregasi dan visualisasi data.

### 2.4 Perbedaan Zona Waktu

Temuan:
Terdapat 16.379 baris dengan waktu pembuatan
WIB dan 2.380 baris dengan waktu UTC.

Keputusan:
Mengonversi waktu UTC menjadi WIB dengan
menambahkan tujuh jam. Waktu yang sudah
menggunakan WIB dipertahankan.

Alasan:
Menjaga konsistensi analisis berdasarkan
tanggal dan jam pelayanan.

### 2.5 Ketidaksesuaian Tipe Data

Temuan:
Seluruh kolom pada raw_tickets dibaca
sebagai VARCHAR oleh pipeline awal.

Keputusan:

- created_at menjadi TIMESTAMP.
- first_response_at menjadi TIMESTAMP.
- resolved_at menjadi TIMESTAMP.
- handle_time_sec menjadi INTEGER.

Alasan:
Memungkinkan perhitungan durasi pelayanan
dan KPI secara tepat.

### 2.6 Missing Values pada Order ID

Temuan:
Terdapat 1.378 baris tanpa order_id.

Keputusan:
Mempertahankan nilai NULL.

Alasan:
Berdasarkan kamus data, pelanggan dapat
menghubungi customer care untuk permasalahan
yang tidak berkaitan dengan pesanan.

### 2.7 Missing Values pada Resolved At

Temuan:
Terdapat 327 baris tanpa waktu penyelesaian.

Keputusan:
Mempertahankan nilai NULL dan tidak
menggantikannya dengan angka nol.

Alasan:
Waktu penyelesaian yang tidak diketahui
tidak dapat dianggap sebagai durasi nol.

### 2.8 Missing Values pada Data Chatbot

Temuan:
Seluruh 4.226 baris tiket chatbot tidak
memiliki agent_id dan handle_time_sec.

Keputusan:
Mempertahankan nilai NULL pada kedua kolom
untuk tiket chatbot.

Alasan:
Sesuai dengan definisi data bahwa chatbot
tidak memiliki identitas agen manusia
dan waktu kerja agen.

### 2.9 Tiket Agen Tanpa Agent ID

Temuan:
Terdapat 110 baris tiket dengan handled_by
bernilai agen tetapi agent_id kosong.

Keputusan sementara:
Melakukan pemeriksaan lanjutan untuk
mengetahui keterkaitannya dengan tiket
pengujian internal.

Alasan:
Menghindari penghapusan data valid
tanpa bukti yang memadai.

## 3. Rencana Berikutnya

- Memvalidasi urutan waktu pelayanan.
- Memeriksa tiket agen tanpa agent_id.
- Membuat tabel stg_tickets.
- Melakukan standardisasi dan pembersihan data.
- Menjalankan pengujian kualitas data.

## 4. Catatan

Seluruh jumlah missing values dan distribusi
channel merupakan hasil eksplorasi data mentah
sebelum proses data cleaning.

Data mentah tidak dimodifikasi.
Seluruh transformasi dilakukan pada tahap staging.

## 5. Hasil Validasi dan Implementasi Data Cleaning

Tanggal: 30 Desember 2026

### 5.1 Validasi Agent ID Kosong

Berdasarkan pemeriksaan lanjutan, seluruh 110 tiket
yang ditangani agen tetapi tidak memiliki agent_id
merupakan tiket pengujian internal.

Keputusan:
Mengeluarkan tiket tersebut berdasarkan customer_id
yang berawalan TEST.

### 5.2 Anomali Waktu Penyelesaian

Temuan:
Terdapat 105 tiket pelanggan unik dengan waktu
penyelesaian lebih awal daripada waktu pembuatan.

Keputusan:
Mengubah resolved_at yang tidak valid menjadi NULL
tanpa menghapus baris tiket.

Alasan:
Menghindari durasi penyelesaian negatif serta
mempertahankan keakuratan volume tiket.

### 5.3 Hasil Transformasi Data

| Keterangan | Jumlah |
|---|---:|
| Data tiket awal | 18.759 |
| Duplikat identik | 221 |
| Tiket pengujian internal | 110 |
| Data tiket setelah cleaning | 18.428 |
| Anomali waktu penyelesaian | 105 |

### 5.4 Hasil Pengujian Pipeline

- Total pengecekan: 10
- Lulus: 7
- Gagal: 0
- Belum dapat diperiksa: 3

Seluruh pengecekan yang tersedia untuk stg_csat
dan stg_tickets telah berhasil dilewati.

Tiga pengecekan berikutnya menunggu implementasi
fct_tickets dan mart_daily_kpi.

## 6. Pesanan, tabel fakta dan KPI harian (31 Desember 2026)

- Dari 48.000 pesanan unik, 4.422 dari 46.121 pesanan selesai terlambat (9,59%). Status keterlambatan 1.436 pesanan dibatalkan dan 443 masih dikirim dibiarkan NULL di staging. Untuk membandingkan tepat waktu dengan terlambat di tabel fakta, gunakan hanya lateness_known = TRUE karena cek 09 mensyaratkan is_late_order terisi.
- LEFT JOIN menjaga tiket tanpa pesanan atau survei. Tabel fakta memiliki 18.428 ID tiket unik. Tarif bot dihitung per tiket, tarif agen per menit proporsional terhadap detik kerja, dengan tambahan untuk telepon. Biaya dibulatkan saat ditampilkan.
- Kontak ulang dihitung untuk pelanggan dan pesanan sama setelah tiket awal sampai tepat tujuh hari kemudian. Pesanan kosong dikelompokkan per pelanggan. Data berakhir 30 Juni 2026 WIB sehingga 398 tiket tidak punya tujuh hari observasi penuh. Tiket tersebut tetap dihitung untuk volume. FCR memakai 14.810 dari 18.030 tiket yang memenuhi syarat (82,14%).
- CSAT 4,06/5 bersumber dari 4.707 respons valid untuk 18.428 tiket (25,54%). Pelanggan yang tidak merespons belum tentu memiliki pengalaman serupa.
- Mart merangkum tiket per tanggal WIB, channel dan jenis penanganan. Untuk FCR, CSAT dan AHT lintas grup, jumlahkan pembilang dan penyebut sebelum membagi. Median FRT lintas grup dihitung ulang dari tabel fakta. Contact rate dihitung berdasarkan pesanan unik dengan tiket dibagi seluruh pesanan, termasuk pesanan tanpa tiket di penyebut.
