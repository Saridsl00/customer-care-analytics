-- butuh: stg_csat
-- Satu baris per tiket.
SELECT ticket_id, count(*) FROM stg_csat GROUP BY 1 HAVING count(*) > 1
