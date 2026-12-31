import duckdb

con = duckdb.connect(
    "data/warehouse.duckdb",
    read_only=True
)

# Memeriksa jumlah pesanan
print("=== VALIDASI JUMLAH PESANAN ===")

print(con.execute("""
    SELECT
        COUNT(*) AS total_pesanan,
        COUNT(DISTINCT order_id) AS pesanan_unik
    FROM stg_orders
""").df())

# Memeriksa status pengiriman
print("\n=== STATUS PENGIRIMAN ===")

print(con.execute("""
    SELECT
        CASE
            WHEN is_late = TRUE THEN 'Terlambat'
            WHEN is_late = FALSE THEN 'Tepat Waktu'
            WHEN status = 'dibatalkan' THEN 'Dibatalkan'
            WHEN status = 'dikirim' THEN 'Masih Dikirim'
            ELSE 'Tidak Diketahui'
        END AS status_pengiriman,

        COUNT(*) AS jumlah

    FROM stg_orders
    GROUP BY status_pengiriman
    ORDER BY jumlah DESC
""").df())

# Menghitung persentase keterlambatan
print("\n=== PERSENTASE KETERLAMBATAN ===")

print(con.execute("""
    SELECT
        COUNT(*) AS total_selesai,
        COUNT(*) FILTER (
            WHERE is_late = TRUE
        ) AS terlambat,
        ROUND(
            100.0 * COUNT(*) FILTER (
                WHERE is_late = TRUE
            ) / NULLIF(COUNT(*), 0),
            2
        ) AS persentase_terlambat
    FROM stg_orders
    WHERE is_late IS NOT NULL
""").df())

con.close()