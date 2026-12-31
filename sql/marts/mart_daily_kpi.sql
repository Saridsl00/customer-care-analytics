-- Satu baris per tanggal WIB, channel, dan jenis penanganan.
-- Untuk rentang yang lebih panjang, jumlahkan pembilang dan penyebut dulu.
SELECT
    ticket_date, channel, handled_by,
    COUNT(*) AS tickets,
    SUM(cost_idr) AS cost_idr,  -- bagi dengan tickets untuk biaya per kontak

    -- Median hanya berlaku untuk grup ini. Hitung ulang dari fct_tickets
    -- bila ingin median lintas hari, channel, atau jenis penanganan.
    MEDIAN(frt_min) AS median_frt_min,
    COUNT(frt_min) AS frt_count,
    SUM(resolution_hours) AS resolution_hours_sum,
    COUNT(resolution_hours) AS resolution_count,

    -- Bot tidak mempunyai waktu kerja agen.
    SUM(handle_time_sec) FILTER (WHERE handled_by = 'agen') AS handle_sec_sum,
    COUNT(handle_time_sec) FILTER (WHERE handled_by = 'agen') AS aht_count,

    -- Satu penyebut untuk FCR dan proporsi kontak ulang.
    COUNT(*) FILTER (WHERE fcr_eligible) AS fcr_eligible_count,
    COUNT(*) FILTER (WHERE fcr_eligible AND NOT is_repeat_7d) AS fcr_count,
    COUNT(*) FILTER (WHERE fcr_eligible AND is_repeat_7d) AS repeat_count,

    -- CSAT = jumlah skor / jumlah respons. Respons = jumlah respons / tickets.
    SUM(csat_score) AS csat_sum,
    COUNT(csat_score) AS csat_count
FROM fct_tickets
GROUP BY ticket_date, channel, handled_by;
