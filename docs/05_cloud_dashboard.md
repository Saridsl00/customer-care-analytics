# Cloud dan dashboard

## BigQuery

Pilihan awal adalah BigQuery sandbox, yang bisa dipakai tanpa kartu kredit. Sandbox punya batasan, misalnya masa berlaku tabel dan perintah yang didukung, jadi baca ketentuan terbaru di dokumentasi Google Cloud sebelum mulai.

1. Buat project dan dataset, misalnya `customer_care`.
2. Muat 6 CSV dengan **semua kolom bertipe STRING**, sama seperti lapisan `raw_` di pipeline lokal.
3. Pindahkan model SQL-mu. Sebagian sintaks DuckDB dan BigQuery berbeda, terutama fungsi tanggal dan `* REPLACE`. Catat perbedaannya.
4. Pastikan jumlah baris dan total biaya `fct_tickets` sama dengan versi lokal.

Jangan meng-commit file kredensial service account.

Jadwal di `.github/workflows/pipeline.yml` hanya membangun ulang tabel dari CSV yang tetap. Nilainya ada di pengecekan otomatis, bukan data baru. Jelaskan seperti itu bila ditanya. Tantangan tambahan: jadikan pemuatan ke BigQuery sebagai langkah di workflow.

## Dashboard

Gunakan Looker Studio, atau Tableau Public bila memilih Tableau. Pembacanya adalah Head of Customer Care saat rapat mingguan.

**Halaman 1, kondisi minggu ini:** tiket, contact rate, median FRT, FCR, CSAT beserta response rate, dan cost per contact. Masing-masing dibandingkan dengan periode sebelumnya, disertai tren.

**Halaman 2, penyebab:** contact rate menurut kurir dan wilayah, CSAT menurut FRT dan waktu kontak, serta bot dibanding agen per kategori.

Cek sebelum dibagikan:

- Setiap judul grafik menyatakan isi grafiknya dengan jelas
- Rasio dihitung dari total pembilang dan penyebut, bukan rata-rata persentase
- FCR periode terakhir diberi tanda karena pengamatannya belum lengkap
- Ada filter tanggal dan channel, serta catatan definisi KPI
- Tertulis bahwa datanya sintetis
