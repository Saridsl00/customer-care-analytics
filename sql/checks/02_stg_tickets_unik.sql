-- butuh: stg_tickets
-- Ekspor ganda harus sudah dibuang.
SELECT ticket_id, count(*) FROM stg_tickets GROUP BY 1 HAVING count(*) > 1
