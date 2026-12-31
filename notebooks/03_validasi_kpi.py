"""Baca KPI dari fakta dan cocokkan dengan mart jika sudah dibuat."""
from pathlib import Path
import duckdb

db = Path(__file__).resolve().parents[1] / "data" / "warehouse.duckdb"
con = duckdb.connect(str(db), read_only=True)

def angka(x, digit=0):
    if x is None:
        return "N/A"
    return f"{x:,.{digit}f}".translate(str.maketrans(",.", ".,"))

def rasio(label, pembilang, penyebut):
    persen = angka(100 * pembilang / penyebut, 2) + "%" if penyebut else "N/A"
    print(f"{label}: {persen} ({angka(pembilang)} dari {angka(penyebut)})")

# Satu baris per tiket. NULL pada durasi atau skor tidak dihitung sebagai nol.
(n, unik, biaya, frt, n_frt, aht, n_aht, durasi, n_durasi,
 csat, respons, layak, ulang) = con.execute("""
    SELECT count(*), count(DISTINCT ticket_id), sum(cost_idr),
           median(frt_min), count(frt_min),
           avg(handle_time_sec) FILTER (WHERE handled_by='agen'),
           count(handle_time_sec) FILTER (WHERE handled_by='agen'),
           avg(resolution_hours), count(resolution_hours),
           avg(csat_score), count(csat_score),
           count(*) FILTER (WHERE fcr_eligible),
           count(*) FILTER (WHERE fcr_eligible AND is_repeat_7d)
    FROM fct_tickets
""").fetchone()
if not n or n != unik:
    raise ValueError("Tabel fakta kosong atau ID tiket tidak unik.")

print("=== KPI CUSTOMER CARE | Juli 2025 - Juni 2026 ===")
print(f"Tiket unik: {angka(n)}")
print(f"Median FRT: {angka(frt,2)} menit ({angka(n_frt)} tiket)")
print(f"AHT agen: {angka(aht,2)} detik ({angka(n_aht)} tiket agen)")
print(f"Rata-rata penyelesaian: {angka(durasi,2)} jam ({angka(n_durasi)} tiket)")
rasio("Kontak ulang 7 hari", ulang, layak)
rasio("FCR", layak - ulang, layak)
print(f"Tiket tanpa 7 hari pengamatan penuh: {angka(n-layak)}")
print(f"CSAT: {angka(csat,2)}/5")
rasio("Respons CSAT", respons, n)
print(f"Total biaya: Rp{angka(biaya)}")
print(f"Biaya per kontak: Rp{angka(biaya/n,2)}")

# Pesanan tanpa tiket tetap masuk penyebut. Satu pesanan dihitung sekali.
kontak, total = con.execute("""
    SELECT count(t.order_id), count(*)
    FROM stg_orders o
    LEFT JOIN (SELECT DISTINCT order_id FROM fct_tickets) t USING (order_id)
""").fetchone()
rasio("Contact rate pesanan", kontak, total)

if con.execute("SELECT count(*) FROM duckdb_tables() WHERE table_name='mart_daily_kpi'").fetchone()[0]:
    baris, tiket, uang, nilai, balasan, dasar, tuntas, kembali, detik, agen = con.execute("""
        SELECT count(*), sum(tickets), sum(cost_idr), sum(csat_sum), sum(csat_count),
               sum(fcr_eligible_count), sum(fcr_count), sum(repeat_count),
               sum(handle_sec_sum), sum(aht_count) FROM mart_daily_kpi
    """).fetchone()
    if (tiket != n or abs(uang-biaya)>0.01 or balasan != respons
        or nilai != con.execute("SELECT sum(csat_score) FROM fct_tickets").fetchone()[0]
        or (dasar, tuntas, kembali) != (layak, layak-ulang, ulang)
        or agen != n_aht or detik != con.execute(
            "SELECT sum(handle_time_sec) FROM fct_tickets WHERE handled_by='agen'"
        ).fetchone()[0]):
        raise ValueError("Total mart dan tabel fakta berbeda.")
    print(f"Rekonsiliasi LULUS: {angka(baris)} grup harian, {angka(tiket)} tiket.")
else:
    print("Mart belum dibuat. Jalankan lagi setelah menambahkan mart_daily_kpi.sql.")
con.close()
