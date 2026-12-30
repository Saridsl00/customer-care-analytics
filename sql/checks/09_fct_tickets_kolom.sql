-- butuh: fct_tickets
-- Nilai dasar masuk akal dan kolom wajib tersedia.
SELECT ticket_id, frt_min, resolution_hours, is_repeat_7d, is_late_order, csat_score, cost_idr
FROM fct_tickets
WHERE frt_min < 0 OR resolution_hours < 0 OR is_repeat_7d IS NULL OR is_late_order IS NULL OR cost_idr IS NULL OR cost_idr <= 0
