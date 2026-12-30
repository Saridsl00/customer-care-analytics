-- butuh: stg_tickets
-- Waktu harus bertipe TIMESTAMP dan berurutan. resolved_at yang mustahil diubah menjadi NULL, barisnya tetap disimpan.
SELECT ticket_id, created_at, first_response_at, resolved_at
FROM stg_tickets
WHERE typeof(created_at) <> 'TIMESTAMP' OR created_at IS NULL
   OR first_response_at < created_at OR resolved_at < created_at
