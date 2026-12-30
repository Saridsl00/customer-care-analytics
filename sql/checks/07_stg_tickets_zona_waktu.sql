-- butuh: stg_tickets
-- Semua waktu harus WIB. Periode data WIB: 2025-07-01 00:00 sampai 2026-06-30 23:59. Kontak malam (22-06 WIB) sekitar 20% di setiap channel.
SELECT channel, avg(CASE WHEN hour(created_at) >= 22 OR hour(created_at) < 6 THEN 1 ELSE 0 END) AS porsi_malam
FROM stg_tickets GROUP BY 1 HAVING porsi_malam NOT BETWEEN 0.15 AND 0.25
