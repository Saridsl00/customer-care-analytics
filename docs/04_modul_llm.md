# Modul LLM: klasifikasi pesan pelanggan

**Modul ini bonus.** Mulai setelah tahap 4 selesai, atau lanjutkan setelah magang.

Tujuannya bukan sekadar memanggil LLM, tetapi membuktikan apakah hasilnya lebih baik daripada kategori dari agen.

## Kategori

| Label | Pakai bila pelanggan |
|---|---|
| `status_pengiriman` | Menanyakan posisi atau keterlambatan paket |
| `refund` | Menunggu atau meminta uang kembali |
| `barang_rusak` | Menerima barang rusak, kurang, atau tidak sesuai |
| `pembayaran` | Bermasalah saat membayar atau tagihannya salah |
| `akun` | Bermasalah dengan login, verifikasi, atau data akun |
| `promo` | Bermasalah dengan voucher, poin, cashback, atau diskon |
| `pembatalan` | Ingin membatalkan pesanan |

Bila satu pesan memuat dua masalah, pilih yang disebut pertama.

## Langkah

1. **Ambil sampel:** `python llm/sample_untuk_label.py --n 210`
2. **Labeli manual** kolom `label` di `data/labels/golden_set.csv`, tanpa melihat `agent_category`. Minta teman melabeli 50 baris yang sama, lalu hitung tingkat kesepakatannya.
3. **Bagi dua:** 60 baris untuk mengembangkan prompt, 150 baris untuk pengujian akhir. Jangan mengubah prompt setelah melihat hasil uji.
4. **Samarkan data pribadi.** Beberapa pesan memuat nomor telepon. Ganti dengan `[NOMOR]` sebelum dikirim ke API mana pun.
5. **Buat dua pembanding:** `agent_category` dan aturan kata kunci sederhana.
6. **Tulis `llm/klasifikasi.py`** dengan LLM pilihanmu. Outputnya harus dibatasi ke 7 label, dan jawaban di luar label harus ditangani. Simpan API key di `.env`, jangan pernah di-commit.
7. **Evaluasi:** `python llm/evaluasi.py <golden_uji.csv> <prediksi.csv>`

## Hasil yang diminta

| Metode | Akurasi | Macro-F1 | Biaya per 1.000 tiket | Waktu per 1.000 tiket |
|---|---|---|---|---|
| Kategori agen | | | | |
| Kata kunci | | | | |
| LLM | | | | |

Tambahkan 5 contoh kesalahan LLM beserta dugaan penyebabnya, lalu putuskan apakah layak dipakai. Kalau metode kata kunci ternyata cukup baik, katakan begitu.

Pesan di dataset ini dibuat dari template, jadi lebih mudah daripada pesan asli. Tulis keterbatasan ini di studi kasus.
