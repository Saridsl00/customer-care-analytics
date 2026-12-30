# Kamus data dan definisi KPI

## Tabel mentah

**tickets.csv**: data ekspor sistem tiket

| Kolom | Arti |
|---|---|
| `ticket_id` | ID tiket |
| `customer_id` | Pelanggan. Awalan `TEST` adalah tiket uji internal |
| `order_id` | Pesanan terkait. Kosong untuk masalah yang tidak menyangkut pesanan |
| `channel` | Channel kontak, penulisannya belum seragam |
| `created_at`, `first_response_at`, `resolved_at` | Waktu dibuat, dijawab pertama, dan selesai. Akhiran `Z` berarti UTC, tanpa akhiran berarti WIB (UTC+7) |
| `agent_id` | Kosong bila ditangani bot |
| `handled_by` | `agen` atau `bot` |
| `agent_category` | Kategori yang diisi agen atau bot |
| `handle_time_sec` | Waktu kerja agen dalam detik. Kosong untuk bot |
| `first_message` | Pesan pertama pelanggan |

**orders.csv**: `order_id`, `customer_id`, `order_ts` (WIB), `order_value_idr`, `courier`, `promised_date`, `delivered_date` (kosong bila belum sampai atau dibatalkan), `status`

**customers.csv**: `customer_id`, `signup_date`, `city`, `loyalty_tier`

**agents.csv**: `agent_id`, `site`, `shift`, `hire_date`

**csat.csv**: `ticket_id`, `score` (skala 1-5), `submitted_at` (WIB)

**cost_rates.csv**: asumsi biaya. Tarif `phone` ditambahkan di atas tarif `agen`

Data mentah ini sengaja kotor. Kamus ini tidak menyebut semua masalahnya, jadi periksa sendiri sebelum menghitung apa pun.

## Definisi KPI

| KPI | Definisi di project ini |
|---|---|
| FRT | `first_response_at - created_at`, dalam menit. Laporkan median, bukan rata-rata |
| Resolution time | `resolved_at - created_at`, dalam jam |
| AHT | Rata-rata `handle_time_sec`, hanya tiket agen |
| Kontak ulang 7 hari | Ada tiket lain dari `customer_id` dan `order_id` yang sama dalam 7 hari **setelah** tiket ini. `order_id` kosong dianggap satu kelompok per pelanggan |
| FCR | 1 dikurangi porsi kontak ulang 7 hari |
| CSAT | Rata-rata skor valid terakhir per tiket. Selalu tampilkan response rate-nya |
| Contact rate | Pesanan yang punya minimal 1 tiket / total pesanan |
| Cost per contact | Agen: menit AHT x tarif. Bot: tarif per tiket |

Pikirkan: apa yang terjadi pada FCR tiket yang dibuat di hari-hari terakhir periode data?

## Tabel yang harus kamu buat

Nama tabel dan kolom di bawah wajib sama supaya cek otomatis bisa berjalan. Kolom lain boleh ditambah.

| Tabel | Satu baris untuk | Kolom wajib |
|---|---|---|
| `stg_tickets` | satu tiket | Semua kolom `tickets.csv`, sudah bersih. Waktu bertipe TIMESTAMP dalam WIB |
| `stg_orders` | satu pesanan | Tipe data benar, ditambah `is_late` |
| `fct_tickets` | satu tiket | `ticket_id`, `frt_min`, `resolution_hours`, `is_repeat_7d`, `is_late_order`, `csat_score`, `cost_idr` |
| `mart_daily_kpi` | satu tanggal per channel per `handled_by` | `tickets`, `cost_idr`, serta pembilang dan penyebut tiap rasio |

Simpan pembilang dan penyebut, bukan hanya persentase. Rata-rata dari persentase harian akan salah ketika diagregasi di dashboard.
