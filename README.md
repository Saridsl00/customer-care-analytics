# Customer Care Analytics: starter project

Kamu adalah data analyst baru di **Lapaku**, sebuah e-commerce fiktif. Biaya customer care harus turun, tetapi kepuasan pelanggan justru melemah. Tugasmu mencari penyebabnya, membuat dashboard pemantauan, dan memberi rekomendasi yang bisa dijalankan.

Semua data di sini **sintetis**. Tidak ada pelanggan, agen, atau perusahaan sungguhan.

## Mulai

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python pipeline/run.py
```

Hasil pertama yang benar: 6 tabel `raw_`, 1 tabel `stg_csat`, 1 cek LULUS, dan 9 cek BELUM. Pekerjaanmu adalah membuat sisanya menjadi LULUS, lalu menjawab pertanyaan bisnisnya.

## Urutan baca

1. [Brief bisnis](docs/01_brief.md)
2. [Kamus data dan definisi KPI](docs/02_kamus_data.md)
3. [Milestone sampai 29 Januari 2027](docs/03_milestone.md)
4. [Cloud dan dashboard](docs/05_cloud_dashboard.md), mulai tahap 4
5. [Modul LLM](docs/04_modul_llm.md), bonus setelah tahap 4

## Isi folder

| Folder | Isi | Siapa yang mengisi |
|---|---|---|
| `data/raw/` | 6 CSV mentah. Jangan diedit | Sudah ada |
| `sql/staging/`, `sql/marts/` | Transformasi SQL | Kamu. `stg_csat.sql` adalah contoh |
| `sql/checks/` | 10 cek kualitas data | Sudah ada, boleh ditambah |
| `pipeline/run.py` | Menjalankan SQL dan cek | Sudah ada |
| `notebooks/` | Analisis Python | Kamu |
| `llm/` | Skrip sampel dan evaluasi | Bonus. Skrip klasifikasinya kamu yang tulis |
| `templates/` | Kerangka studi kasus dan README portfolio | Kamu isi di tahap 5 |

## Kaitan dengan lowongan Data Analyst, Customer Care

| Yang diminta | Bukti dari project ini |
|---|---|
| SQL, spreadsheet, Python | Model SQL, simulasi biaya di spreadsheet, notebook analisis |
| Dashboard BI | Dashboard Looker Studio atau Tableau Public |
| Pipeline di cloud | Tabel di BigQuery dan pipeline terjadwal di GitHub Actions |
| Analisis mendalam, segmentasi, faktor pendorong | Jawaban atas pertanyaan bisnis 1-4 |
| Insight mandiri dan storytelling | Studi kasus 2 halaman dan presentasi 10 menit |
| Pengetahuan praktis LLM | Bonus: klasifikasi pesan dengan evaluasi terukur |
| Pemahaman KPI customer care | Definisi FRT, AHT, FCR, CSAT, dan cost per contact |

Syarat pengalaman minimal 2 tahun tidak bisa digantikan oleh project. Tulis project ini sebagai project, bukan sebagai pengalaman kerja di Lapaku.

## Aturan main

- Boleh memakai AI untuk membantu. Syaratnya, kamu bisa menjelaskan setiap query dan keputusan tanpa membuka AI.
- Catat keputusan dan asumsi di `docs/log_keputusan.md` sejak tahap 1. Ini bahan terbaikmu saat interview.
- Commit kecil dan rutin.
