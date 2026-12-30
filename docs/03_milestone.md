# Milestone: 29 Desember 2026 sampai 29 Januari 2027

Boleh mulai kapan saja sejak 29 Desember. Presentasi akhir hari **Jumat, 29 Januari**. Perkiraan beban 12-15 jam per minggu.

| Tahap | Tanggal | Pekerjaan | Selesai bila |
|---|---|---|---|
| 1 | 29 Des - 8 Jan | Jalankan starter, buat repo GitHub, periksa data mentah, mulai `docs/log_keputusan.md` dan `stg_tickets` | **Demo santai Jumat 8 Jan**, 15 menit: tunjukkan sudah sampai mana dan apa yang membingungkan. Tidak harus ada yang selesai |
| 2 | Sampai 13 Jan | `stg_tickets`, `stg_orders`, `fct_tickets`, `mart_daily_kpi`, lalu aktifkan `--strict` di GitHub Actions | Ada catatan minimal 6 masalah data, 10 cek LULUS, workflow hijau |
| 3 | 14-19 Jan | Analisis pertanyaan 1-4 di notebook | Tiap pertanyaan punya satu grafik utama, satu kalimat kesimpulan, dan satu keterbatasan |
| 4 | 20-26 Jan | Muat ke BigQuery, buat dashboard, buat simulasi biaya di spreadsheet, mulai mencicil studi kasus | Angka dashboard sama dengan `fct_tickets`, asumsi biaya ada di sel terpisah |
| 5 | 27-29 Jan | Studi kasus, README portfolio, presentasi akhir | Draf selesai Rabu 27 Jan, presentasi Jumat 29 Jan |

Kalau sudah mencoba sendiri sekitar satu jam dan masih buntu, langsung tanya mentor. Tidak perlu menunggu demo.

## Prioritas

**Wajib:** 10 cek data, pertanyaan 1-4, dashboard, dan studi kasus.

**Bonus:** pertanyaan 5 dan [modul LLM](04_modul_llm.md). Kerjakan hanya setelah tahap 4 selesai, atau lanjutkan sendiri setelah magang. LLM adalah nilai tambah di lowongan, bukan syarat wajib.

**Kalau terlambat,** potong dengan urutan ini: halaman 2 dashboard, lalu BigQuery (hubungkan dashboard ke ekspor CSV). Jangan memotong studi kasus. Kalau BigQuery dipotong, jangan cantumkan pengalaman cloud dari project ini.

## Petunjuk analisis

- **Pertanyaan 1:** bandingkan contact rate per pesanan, bukan jumlah tiket saja. Pecah menurut waktu dan atribut pesanan.
- **Pertanyaan 2:** periksa bentuk hubungannya, tidak harus garis lurus. Coba regresi sederhana untuk mengontrol beberapa faktor sekaligus.
- **Pertanyaan 3:** apakah metrik yang dipakai tim produk sudah cukup? Apa yang terjadi pada pelanggan setelah tiketnya ditutup?
- **Pertanyaan 4:** apakah kedua site menangani jenis tiket yang sama? Bila mengerjakan bonus, ulangi dengan kategori hasil klasifikasimu.

## Sebelum hari terakhir

- Repo, dashboard, dan project cloud memakai **akun pribadi**, supaya tetap bisa dibuka setelah magang selesai
- Link portfolio dicoba dari jendela penyamaran (incognito)
- Tidak ada API key atau file kredensial di repo
