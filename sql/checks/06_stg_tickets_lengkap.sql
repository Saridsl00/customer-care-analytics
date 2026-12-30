-- butuh: stg_tickets, raw_tickets
-- Tidak ada tiket asli yang hilang saat pembersihan.
SELECT DISTINCT ticket_id FROM raw_tickets WHERE customer_id NOT LIKE 'TEST%'
EXCEPT SELECT ticket_id FROM stg_tickets
