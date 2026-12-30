import duckdb

# Menghubungkan Python dengan database DuckDB
con = duckdb.connect("data/warehouse.duckdb", read_only=True)

# Menampilkan seluruh tabel
print("=== DAFTAR TABEL ===")
print(con.execute("SHOW TABLES").df())

# Menampilkan struktur tabel tiket
print("\n=== STRUKTUR TABEL TIKET ===")
print(con.execute("""
    DESCRIBE raw_tickets
""").df())

# Menampilkan 5 data pertama
print("\n=== CONTOH DATA TIKET ===")
print(con.execute("""
    SELECT *
    FROM raw_tickets
    LIMIT 5
""").df().to_string())

# Menghitung jumlah data dan ID unik
print("\n=== PEMERIKSAAN DUPLIKAT ===")
print(con.execute("""
    SELECT
        COUNT(*) AS total_data,
        COUNT(DISTINCT ticket_id) AS tiket_unik,
        COUNT(*) - COUNT(DISTINCT ticket_id) AS kelebihan_baris
    FROM raw_tickets
""").df())

# Memeriksa variasi channel
print("\n=== VARIASI CHANNEL ===")
print(con.execute("""
    SELECT
        channel,
        COUNT(*) AS jumlah
    FROM raw_tickets
    GROUP BY channel
    ORDER BY jumlah DESC
""").df())

# 6. Memeriksa data duplikat identik
print("\n=== DUPLIKAT IDENTIK ===")
print(con.execute("""
    SELECT
        (SELECT COUNT(*) FROM raw_tickets) AS total_data,
        COUNT(*) AS data_unik,
        (SELECT COUNT(*) FROM raw_tickets) - COUNT(*) AS duplikat_identik
    FROM (
        SELECT DISTINCT *
        FROM raw_tickets
    ) AS tiket_unik
""").df())

# 7. Memeriksa tiket pengujian internal
print("\n=== TIKET PENGUJIAN INTERNAL ===")
print(con.execute("""
    SELECT COUNT(DISTINCT ticket_id) AS jumlah_tiket_test
    FROM raw_tickets
    WHERE customer_id LIKE 'TEST%'
""").df())

# 8. Memeriksa data kosong
print("\n=== PEMERIKSAAN MISSING VALUES ===")
print(con.execute("""
    SELECT
        COUNT(*) - COUNT(ticket_id) AS kosong_ticket_id,
        COUNT(*) - COUNT(customer_id) AS kosong_customer_id,
        COUNT(*) - COUNT(order_id) AS kosong_order_id,
        COUNT(*) - COUNT(channel) AS kosong_channel,
        COUNT(*) - COUNT(created_at) AS kosong_created_at,
        COUNT(*) - COUNT(first_response_at) AS kosong_response,
        COUNT(*) - COUNT(resolved_at) AS kosong_resolved,
        COUNT(*) - COUNT(agent_id) AS kosong_agent,
        COUNT(*) - COUNT(handle_time_sec) AS kosong_handle_time
    FROM raw_tickets
""").df().T)

# 9. Memeriksa zona waktu
print("\n=== PEMERIKSAAN ZONA WAKTU ===")
print(con.execute("""
    SELECT
        CASE
            WHEN created_at LIKE '%Z' THEN 'UTC'
            WHEN created_at IS NULL THEN 'Kosong'
            ELSE 'WIB'
        END AS zona_waktu,
        COUNT(*) AS jumlah
    FROM raw_tickets
    GROUP BY zona_waktu
""").df())

# 10. Memeriksa jenis penanganan tiket
print("\n=== PENANGANAN TIKET ===")
print(con.execute("""
    SELECT
        handled_by,
        COUNT(*) AS jumlah_tiket,
        COUNT(*) - COUNT(agent_id) AS tanpa_agent,
        COUNT(*) - COUNT(handle_time_sec) AS tanpa_handle_time
    FROM raw_tickets
    GROUP BY handled_by
""").df())

# 11. Memeriksa kategori keluhan pelanggan
print("\n=== KATEGORI KELUHAN ===")
print(con.execute("""
    SELECT
        agent_category,
        COUNT(*) AS jumlah_tiket
    FROM raw_tickets
    GROUP BY agent_category
    ORDER BY jumlah_tiket DESC
""").df())

# Menutup koneksi database
con.close()