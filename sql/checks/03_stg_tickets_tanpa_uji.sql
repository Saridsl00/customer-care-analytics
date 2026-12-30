-- butuh: stg_tickets
-- Tiket uji internal tidak boleh ikut dihitung.
SELECT ticket_id FROM stg_tickets WHERE customer_id LIKE 'TEST%'
