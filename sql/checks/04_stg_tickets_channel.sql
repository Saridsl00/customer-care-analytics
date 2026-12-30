-- butuh: stg_tickets
-- Hanya empat nama channel baku.
SELECT DISTINCT channel FROM stg_tickets WHERE channel IS NULL OR channel NOT IN ('chat', 'whatsapp', 'email', 'phone')
