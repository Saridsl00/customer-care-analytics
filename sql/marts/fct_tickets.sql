-- Mengambil tarif biaya pelayanan
WITH tarif AS (
    SELECT
        MAX(CAST(cost_idr AS INTEGER))
            FILTER (WHERE item = 'agen') AS agen,

        MAX(CAST(cost_idr AS INTEGER))
            FILTER (WHERE item = 'bot') AS bot,

        MAX(CAST(cost_idr AS INTEGER))
            FILTER (WHERE item = 'phone') AS phone

    FROM raw_cost_rates
)

SELECT
    t.*,

    CAST(t.created_at AS DATE) AS ticket_date,

    -- First Response Time dalam menit
    epoch(t.first_response_at - t.created_at)
        / 60 AS frt_min,

    -- Resolution Time dalam jam
    epoch(t.resolved_at - t.created_at)
        / 3600 AS resolution_hours,

    -- Pemeriksaan kontak ulang dalam 7 hari
    EXISTS (
        SELECT 1
        FROM stg_tickets n
        WHERE n.customer_id = t.customer_id

        AND n.order_id IS NOT DISTINCT FROM t.order_id

        AND n.created_at > t.created_at

        AND n.created_at <=
            t.created_at + INTERVAL '7 days'
    ) AS is_repeat_7d,

    -- Kelayakan perhitungan FCR
    t.created_at + INTERVAL '7 days'
        < TIMESTAMP '2026-07-01 00:00:00'
        AS fcr_eligible,

    -- Informasi keterlambatan pesanan
    COALESCE(o.is_late, FALSE) AS is_late_order,

    o.is_late IS NOT NULL AS lateness_known,

    o.status AS order_status,

    o.courier,

    -- Skor kepuasan pelanggan
    s.csat_score,

    -- Perhitungan biaya pelayanan
    CASE
        WHEN t.handled_by = 'bot'
            THEN r.bot

        WHEN t.handled_by = 'agen'
            THEN (t.handle_time_sec / 60.0)
            * (
                r.agen +
                CASE
                    WHEN t.channel = 'phone'
                    THEN r.phone
                    ELSE 0
                END
            )
    END AS cost_idr

FROM stg_tickets t

LEFT JOIN stg_orders o
    ON o.order_id = t.order_id

LEFT JOIN stg_csat s
    ON s.ticket_id = t.ticket_id

CROSS JOIN tarif r;